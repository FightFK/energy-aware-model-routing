# Energy-Aware Model Routing for LLM Inference

Experimental framework for studying **Energy-Aware Model Routing** for Large Language Model (LLM) inference.

The goal of this project is to investigate whether a routing mechanism can dynamically select an appropriate LLM for each input query based on query characteristics, model capability, and energy profiles, while reducing inference energy consumption and maintaining acceptable response quality and latency.

> This repository is under active development as part of a research project.

---

## Research Overview

Using the most capable model for every query may provide high response quality, but it can also result in unnecessary energy consumption.

Different queries may require different levels of model capability. Some queries may be handled adequately by smaller models, while more complex queries may require more capable models.

This project investigates the following workflow:

```text
                         ┌─────────────────────┐
                         │     User Query      │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │        Router       │
                         │                     │
                         │ Query Features      │
                         │ Model Capability    │
                         │ Energy Profile      │
                         └──────────┬──────────┘
                                    │
                                    ▼
                    ┌───────────────────────────────┐
                    │       Model Selection         │
                    └───────────────┬───────────────┘
                                    │
                    ┌───────────────┼───────────────┐
                    ▼               ▼               ▼
               ┌─────────┐     ┌─────────┐     ┌─────────┐
               │ Model A │     │ Model B │ ... │ Model N │
               └────┬────┘     └────┬────┘     └────┬────┘
                    └───────────────┬┴───────────────┘
                                    ▼
                         ┌─────────────────────┐
                         │      Response       │
                         └─────────────────────┘
```

The routing decision is evaluated in terms of:

- Response Quality
- Energy Consumption
- Latency
- Routing Accuracy / Selection Behavior

---

## Research Questions

This project investigates:

1. How do query and workload characteristics affect LLM inference energy consumption and response quality?
2. How accurately can an energy-aware router select an appropriate model using query characteristics, model capability, and energy profiles?
3. How much energy can energy-aware routing reduce compared with always using a large model while maintaining acceptable response quality?
4. What quality–energy–latency trade-offs are achieved by different routing strategies?

---

## Experimental Workflow

The experiment is organized into six main stages:

```text
Dataset / Query Preparation
            │
            ▼
Energy & Performance Profiling
            │
            ▼
Routing Strategy Design
            │
            ▼
LLM Inference
            │
            ▼
Quality / Energy / Latency Measurement
            │
            ▼
Evaluation & Statistical Analysis
```

### 1. Dataset and Query Preparation

Prepare queries representing different workloads and task characteristics.

Potential task categories include:

- Writing
- Coding
- Mathematics
- Question Answering
- Instruction Following

The final datasets and task distributions will be determined through preliminary experiments.

Each query should contain metadata where applicable, for example:

```json
{
  "query_id": "math_0001",
  "task": "math",
  "prompt": "Example prompt",
  "difficulty": null,
  "metadata": {}
}
```

---

### 2. Model Profiling

Before developing the router, every model in the candidate model pool is evaluated using the same set of queries.

For each Query × Model combination, the experiment records:

```text
Query
  │
  ├── Model A → Quality, Energy, Latency
  ├── Model B → Quality, Energy, Latency
  ├── Model C → Quality, Energy, Latency
  └── ...
```

This produces an empirical profile describing the behavior of each model under different workloads.

The final model pool will be selected after preliminary experiments.

---

### 3. Energy Measurement

The primary energy measurement boundary is defined at the **process level**.

The experiment measures energy associated with the process responsible for serving and executing the LLM during inference.

```text
Start Measurement
       │
       ▼
LLM Serving Process
       │
       ▼
LLM Inference
       │
       ▼
End Measurement
```

Where possible, an external hardware power monitor may additionally be used to measure **system/wall-level energy consumption**.

These measurements are treated separately:

```text
Process-Level Energy
        ≠
System / Wall Energy
```

System-level measurements are supplementary and should not be interpreted as energy exclusively consumed by the LLM process.

---

## Quality Evaluation

Response quality is evaluated according to the task type rather than using a single metric for all workloads.

Examples include:

| Task | Possible Quality Metric |
|---|---|
| Mathematics | Answer Accuracy / Exact Match |
| Coding | Unit Test Pass Rate / Pass@k |
| Question Answering | Exact Match / F1 |
| Instruction Following | Constraint Compliance |
| Writing | Rubric-based Evaluation / LLM-as-a-Judge |

Quality metrics may be normalized where necessary for cross-task analysis.

---

## Measurements

Each inference run should record at least:

```text
query_id
task
model_id

input_tokens
output_tokens

quality_score

energy_j
latency_ms
ttft_ms
tokens_per_second

run_id
timestamp
```

Example:

```csv
query_id,task,model_id,input_tokens,output_tokens,quality_score,energy_j,latency_ms
math_001,math,model_a,120,85,1.0,14.21,1350
math_001,math,model_b,120,91,1.0,23.82,1840
math_001,math,model_c,120,94,1.0,41.17,2610
```

---

## Energy-Aware Routing

After profiling the model pool, the collected measurements are used to determine which model is appropriate for each query.

A conceptual routing objective is:

```text
Select the model with the lowest energy consumption
while satisfying an acceptable response quality requirement.
```

Formally:

\[
m^*(x)
=
\arg\min_{m \in M} E(x,m)
\]

subject to

\[
Q(x,m) \geq Q_{min}
\]

where:

- `x` = input query
- `m` = candidate model
- `M` = model pool
- `E(x,m)` = measured or estimated inference energy
- `Q(x,m)` = response quality
- `Q_min` = minimum acceptable quality

The exact routing formulation may be adjusted based on preliminary experimental results.

---

## Oracle Routing

An Oracle Router is used during offline analysis to estimate the upper-bound potential of routing.

Because profiling evaluates each query against every candidate model, the oracle can identify the lowest-energy model that satisfies the quality requirement.

Example:

| Query | Model | Quality | Energy |
|---|---|---:|---:|
| Q1 | Small | 0.45 | **8 J** |
| Q1 | Medium | 0.92 | **15 J** |
| Q1 | Large | 0.95 | 31 J |

If:

```text
Q_min = 0.90
```

the oracle selects:

```text
Q1 → Medium
```

The actual router must make its decision **without access to the ground-truth response or post-inference measurements**.

---

## Baselines

The proposed routing strategy will be compared against baseline strategies such as:

- Strong Model Only
- Small Model Only
- Random Routing
- Cost / Size-Aware Routing
- Quality-Aware Routing
- Oracle Routing
- Proposed Energy-Aware Routing

The exact baseline configuration will be finalized during the experimental design stage.

---

## Evaluation

Routing strategies will be evaluated using three primary dimensions:

### Response Quality

Measures whether routing preserves acceptable answer quality.

### Energy Consumption

Measures total inference energy consumed by each routing strategy.

A primary comparison is:

\[
EnergySaving =
\frac{E_{baseline}-E_{router}}
{E_{baseline}}
\times100
\]

### Latency

Measures the response-time impact introduced by model selection and inference.

The overall analysis focuses on the trade-off:

```text
              Quality
                 ▲
                 │
                 │
                 │
Energy ◄─────────┼─────────► Latency
```

---

## Initial Pilot Experiment

Before running the full experiment, a small pilot experiment should verify the complete measurement pipeline.

### Phase 0

```text
1 Model
   ×
10 Queries
   ×
Repeated Runs
```

Verify that the following pipeline works correctly:

```text
Query
  ↓
Start Measurement
  ↓
LLM Inference
  ↓
Response
  ↓
Stop Measurement
  ↓
Quality Evaluation
  ↓
Experiment Log
```

### Phase 1

After validating the pipeline:

```text
Multiple Models
      ×
Multiple Task Types
      ×
100–300+ Queries
      ×
Repeated Runs
```

The pilot results will be used to refine the final model pool, datasets, measurement configuration, and routing strategy.

---

## Proposed Repository Structure

```text
energy-aware-model-routing/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── configs/
│   ├── experiment.yaml
│   ├── models.yaml
│   └── datasets.yaml
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── pilot/
│
├── src/
│   ├── inference/
│   │   ├── runner.py
│   │   └── model_loader.py
│   │
│   ├── measurement/
│   │   ├── energy.py
│   │   ├── latency.py
│   │   └── monitor.py
│   │
│   ├── evaluation/
│   │   ├── quality.py
│   │   ├── math_eval.py
│   │   ├── code_eval.py
│   │   └── writing_eval.py
│   │
│   ├── features/
│   │   └── query_features.py
│   │
│   ├── routing/
│   │   ├── base.py
│   │   ├── random_router.py
│   │   ├── oracle_router.py
│   │   └── energy_router.py
│   │
│   └── utils/
│       └── logger.py
│
├── scripts/
│   ├── run_pilot.py
│   ├── run_profiling.py
│   ├── evaluate_quality.py
│   └── evaluate_routing.py
│
├── results/
│   ├── raw/
│   ├── processed/
│   ├── figures/
│   └── tables/
│
├── tests/
│
└── notebooks/
    └── exploratory_analysis.ipynb
```

---

## Reproducibility

To improve experimental reproducibility, each run should record:

- Model and model version
- Model configuration
- Quantization
- Inference parameters
- Random seed
- Hardware information
- Software/runtime version
- Dataset version
- Prompt
- Input/output token counts
- Start/end timestamps
- Energy measurement
- Latency measurement
- Generated response

Experimental configurations should be stored separately from source code whenever possible.

Example:

```yaml
experiment:
  seed: 42
  repetitions: 3

generation:
  temperature: 0
  max_new_tokens: 512

measurement:
  energy_boundary: process
  record_latency: true
  record_ttft: true
```

---

## Current Status

The project is currently in the **experimental setup and pilot profiling stage**.

Current priorities:

1. Build the inference pipeline
2. Validate energy measurement
3. Validate latency measurement
4. Implement task-specific quality evaluation
5. Run pilot profiling
6. Analyze model energy–quality trade-offs
7. Develop and evaluate routing strategies

---

## License

License information will be added before public release.

---

## Citation

Citation information will be added after publication.
