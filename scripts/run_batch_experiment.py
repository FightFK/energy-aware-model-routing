"""Run sequential inference in monitored batches without inventing query energy.

Each record has request timestamps and no allocated energy.  Each batch stores
the component CSV files and a batch-level aggregate that explicitly includes
monitor overhead.  This is the supported full-run mode for the installed
EcoFloc version because its continuous mode does not flush data reliably.
"""
from __future__ import annotations
import argparse, json, os, random, signal, subprocess, sys, time, uuid
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
import yaml
from src.inference.ollama_client import OllamaClient
from src.measurement.ecofloc_adapter import EcoFloc
from src.measurement.energy_parser import parse_ecofloc_csv
from src.measurement.process_tracker import runner_pids, ollama_tree
from src.utils.io import append_jsonl, read_jsonl, write_json
from src.utils.features import prompt_features

def stamp(): return datetime.now(timezone.utc).isoformat()
def cleanup_user_cpu_shm(pid: int) -> str | None:
    path=Path('/dev/shm') / f'ECOFLOC_CPU_PID_{pid}'
    if not path.exists(): return None
    if path.stat().st_uid != os.getuid(): return f'stale CPU shared-memory object requires manual root cleanup: {path}'
    path.unlink(); return None
def stop_and_summarize(monitors: dict[str, subprocess.Popen], root: Path) -> dict:
    result={}
    for component,proc in monitors.items():
        try: stdout,stderr=proc.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            # Fixed-time EcoFloc collectors normally exit themselves. Give their
            # CSV writer enough time before graceful interruption.
            try:
                stdout,stderr=proc.communicate(timeout=45)
            except subprocess.TimeoutExpired:
                # EcoFloc is launched through sudo; signal the complete process
                # group so the underlying collector also receives the request.
                try: os.killpg(proc.pid, signal.SIGINT)
                except ProcessLookupError: pass
                try: stdout,stderr=proc.communicate(timeout=30)
                except subprocess.TimeoutExpired:
                    try: os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError: pass
                    stdout,stderr=proc.communicate(timeout=10)
        files=list((root/component).glob('*.csv')); samples=parse_ecofloc_csv(files[0]) if files else []
        result[component]={'returncode':proc.returncode,'stdout':stdout,'stderr':stderr,'files':[str(x) for x in files],
          'sample_count':len(samples),'energy_j':sum(x.energy_j for x in samples) if samples else None,
          'first_sample':samples[0].timestamp if samples else None,'last_sample':samples[-1].timestamp if samples else None,
          'scope':'EcoFloc PID load-based estimate; batch aggregate only'}
    return result
def main():
    p=argparse.ArgumentParser(); p.add_argument('--config',default='configs/full_batch.yaml');p.add_argument('--run-id');p.add_argument('--limit',type=int);p.add_argument('--repetitions',type=int);a=p.parse_args()
    cfg=yaml.safe_load(Path(a.config).read_text()); m=json.loads(Path('data/manifests/queries.json').read_text()); run_id=a.run_id or 'batch_'+datetime.now().strftime('%Y%m%dT%H%M%S')+'_'+uuid.uuid4().hex[:8]
    repetitions=a.repetitions or cfg['repetitions']; queries=m['queries'][:a.limit] if a.limit else m['queries']; out=Path('results/raw')/(run_id+'.jsonl')
    done={(r['query_id'],r['repetition']) for r in read_jsonl(out)}; client=OllamaClient(cfg['ollama_url'],cfg['model'],cfg['timeout_s']); client.health();client.ensure_model();client.warmup({'temperature':0,'seed':cfg['seed'],'num_predict':8})
    write_json(Path('results/raw')/(run_id+'.metadata.json'),{'run_id':run_id,'config':cfg,'manifest_checksum':m['checksum'],'started':stamp(),'process_tree':[x.to_dict() for x in ollama_tree()]})
    eco=EcoFloc(interval_ms=cfg['measurement']['interval_ms']); size=cfg['measurement']['batch_size']
    for rep in range(1,repetitions+1):
      order=list(queries); random.Random(cfg['seed']+rep).shuffle(order)
      pending=[q for q in order if (q['query_id'],rep) not in done]
      for batch_no,start in enumerate(range(0,len(pending),size),1):
        batch=pending[start:start+size]; pids=runner_pids()
        if not pids: raise RuntimeError('Ollama runner missing before batch')
        root=Path('results/energy')/run_id/f'rep_{rep:02d}'/f'batch_{batch_no:03d}'; monitors={}; pre_error=cleanup_user_cpu_shm(pids[0])
        for component in cfg['measurement']['components']:
          try: monitors[component]=subprocess.Popen(eco.command(component,pids[0],cfg['measurement']['monitor_timeout_s'],root/component,cfg['measurement'].get('use_sudo',False)),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,start_new_session=True)
          except OSError: pass
        time.sleep(cfg['measurement']['monitor_startup_s']); batch_start=stamp()
        for index,q in enumerate(batch):
          r={'experiment_id':cfg['experiment_id'],'run_id':run_id,'dataset':q['dataset'],'query_id':q['query_id'],'model':cfg['model'],'repetition':rep,'query_order':start+index,'batch_number':batch_no,'measurement_mode':'batch','measurement_status':'batch_raw_unallocated','monitored_pids':pids,'batch_start':batch_start,'request_start':stamp(),'request_end':None,'response':None,'latency_s':None,'prompt_tokens':None,'output_tokens':None,'ollama_total_duration_s':None,'ollama_load_duration_s':None,'ollama_prompt_eval_duration_s':None,'ollama_eval_duration_s':None,'cpu_process_energy_j':None,'gpu_process_energy_j':None,'ram_process_energy_j':None,'gpu_device_energy_j':None,'ollama_attributed_energy_j':None,'query_features':prompt_features(q['prompt'],q['dataset']),'error':None}
          try:
            response=client.chat(q['prompt'],{'temperature':cfg['temperature'],'num_ctx':cfg['num_ctx'],'num_predict':cfg['num_predict'],'seed':cfg['seed']},cfg['think'],cfg['keep_alive']); r.update({'response':response.response,'latency_s':response.latency_s,'prompt_tokens':response.prompt_eval_count,'output_tokens':response.eval_count,'ollama_total_duration_s':response.total_duration_s,'ollama_load_duration_s':response.load_duration_s,'ollama_prompt_eval_duration_s':response.prompt_eval_duration_s,'ollama_eval_duration_s':response.eval_duration_s,'attempt':response.attempt})
          except Exception as exc: r['error']=repr(exc)
          r['request_end']=stamp(); append_jsonl(out,r)
        summary=stop_and_summarize(monitors,root); write_json(root/'batch_summary.json',{'batch_start':batch_start,'batch_end':stamp(),'pre_monitor_error':pre_error,'components':summary,'warning':'Do not allocate or divide batch energy into per-query values.'})
    print(out)
if __name__=='__main__': main()
