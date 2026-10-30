"""Continuous EcoFloc batch monitor for pilot runs.

It deliberately does not allocate a batch total to individual queries.  The
result JSONL keeps exact request timestamps so a later, documented alignment
method can use the raw timestamped EcoFloc CSV.
"""
from __future__ import annotations
import argparse, json, signal, subprocess, sys, time, uuid
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
import yaml
from src.inference.ollama_client import OllamaClient
from src.measurement.ecofloc_adapter import EcoFloc
from src.measurement.energy_parser import parse_ecofloc_csv
from src.measurement.process_tracker import runner_pids, ollama_tree
from src.utils.io import append_jsonl, write_json

def stamp() -> str: return datetime.now(timezone.utc).isoformat()
def main() -> None:
    ap=argparse.ArgumentParser(); ap.add_argument('--config',default='configs/pilot_gpu_only.yaml'); ap.add_argument('--per-dataset',type=int,default=3); ap.add_argument('--run-id'); ap.add_argument('--monitor-timeout-s',type=int,default=30)
    a=ap.parse_args(); cfg=yaml.safe_load(Path(a.config).read_text()); run_id=a.run_id or 'batch_pilot_'+datetime.now().strftime('%Y%m%dT%H%M%S')+'_'+uuid.uuid4().hex[:6]
    manifest=json.loads(Path('data/manifests/queries.json').read_text()); selected=[]
    for dataset in ('squad_v2','mbpp','gsm8k'): selected += [q for q in manifest['queries'] if q['dataset']==dataset][:a.per_dataset]
    client=OllamaClient(cfg['ollama_url'],cfg['model'],cfg['timeout_s']); client.health(); client.ensure_model(); client.warmup({'temperature':0,'seed':cfg['seed'],'num_predict':8})
    pids=runner_pids()
    if not pids: raise RuntimeError('no Ollama runner found after warm-up')
    root=Path('results/energy')/run_id/'batch_gpu'; root.mkdir(parents=True,exist_ok=True)
    # The installed EcoFloc does not flush a CSV when a continuous (-t -1)
    # collector receives SIGINT, so use a fixed window and retain its samples.
    monitor=subprocess.Popen(EcoFloc(interval_ms=cfg['measurement']['interval_ms']).command('gpu',pids[0],a.monitor_timeout_s,root,cfg['measurement'].get('use_sudo',False)),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    time.sleep(max(1.0,cfg['measurement'].get('monitor_startup_s',0.2)))
    out=Path('results/raw')/(run_id+'.jsonl'); write_json(Path('results/raw')/(run_id+'.metadata.json'),{'run_id':run_id,'mode':'batch','monitored_pids':pids,'process_tree':[x.to_dict() for x in ollama_tree()],'started':stamp(),'config':cfg,'manifest_checksum':manifest['checksum']})
    try:
      for order,q in enumerate(selected):
        record={'experiment_id':cfg['experiment_id'],'run_id':run_id,'model':cfg['model'],'dataset':q['dataset'],'query_id':q['query_id'],'repetition':1,'query_order':order,'measurement_mode':'batch','measurement_status':'batch_raw_unallocated','monitored_pids':pids,'measurement_start':None,'measurement_end':None,'request_start':stamp(),'request_end':None,'response':None,'latency_s':None,'prompt_tokens':None,'output_tokens':None,'ollama_total_duration_s':None,'ollama_load_duration_s':None,'ollama_prompt_eval_duration_s':None,'ollama_eval_duration_s':None,'cpu_process_energy_j':None,'gpu_process_energy_j':None,'ram_process_energy_j':None,'gpu_device_energy_j':None,'ollama_attributed_energy_j':None,'quality_score':None,'error':None,'raw_energy_directory':str(root)}
        try:
          r=client.chat(q['prompt'],{'temperature':cfg['temperature'],'num_ctx':cfg['num_ctx'],'num_predict':cfg['num_predict'],'seed':cfg['seed']},think=cfg['think'],keep_alive=cfg['keep_alive']); record.update({'response':r.response,'latency_s':r.latency_s,'prompt_tokens':r.prompt_eval_count,'output_tokens':r.eval_count,'ollama_total_duration_s':r.total_duration_s,'ollama_load_duration_s':r.load_duration_s,'ollama_prompt_eval_duration_s':r.prompt_eval_duration_s,'ollama_eval_duration_s':r.eval_duration_s,'attempt':r.attempt})
        except Exception as e: record['error']=repr(e)
        record['request_end']=stamp(); append_jsonl(out,record)
    finally:
      try:
        stdout,stderr=monitor.communicate(timeout=a.monitor_timeout_s * 4 + 30)
      except subprocess.TimeoutExpired:
        monitor.send_signal(signal.SIGINT); stdout,stderr=monitor.communicate(timeout=30)
      write_json(root/'monitor.json',{'returncode':monitor.returncode,'stdout':stdout,'stderr':stderr,'ended':stamp()})
      files=list(root.glob('*.csv'))
      samples=parse_ecofloc_csv(files[0]) if files else []
      write_json(root/'batch_summary.json',{
          'measurement_status':'batch_aggregate_only',
          'component':'gpu',
          'scope':'EcoFloc PID load-based estimate',
          'energy_j':sum(x.energy_j for x in samples) if samples else None,
          'sample_count':len(samples),
          'first_sample':samples[0].timestamp if samples else None,
          'last_sample':samples[-1].timestamp if samples else None,
          'warning':'This total spans monitor startup/shutdown and must not be assigned or divided into per-query energy.'})
    print(out)
if __name__=='__main__': main()
