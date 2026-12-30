# Slice-Aware Dynamic Partitioning of a Shared LLC

![C++](https://img.shields.io/badge/C++-17-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8+-yellow.svg)
![Simulator](https://img.shields.io/badge/Simulator-ChampSim-green.svg)
![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)

A microarchitectural study and C++ implementation of **Utility-Based Cache Partitioning (UCP)** on a sliced shared Last-Level Cache (LLC) using the **ChampSim** trace-driven simulator. This project evaluates **Local UCP** (independent per-slice partitioning) against **Global UCP** (holistic cross-slice aggregation) and an uncapped **No-UCP (LRU)** baseline across 1-core, 4-core, and 8-core multi-programmed workloads.

---

## 1. Motivation & Policy Mechanisms

In modern multi-core processors, uncontrolled sharing of the LLC under standard LRU replacement allows streaming applications with low temporal locality to evict useful working sets of cache-sensitive applications. **Utility-Based Cache Partitioning (UCP)** mitigates this by using Utility Monitors (UMON) / Auxiliary Tag Directories (ATD) to dynamically allocate cache ways based on marginal utility rather than raw access demand.

In sliced LLC architectures, partitioning can be enforced at two different granularities:

| Policy | Utility Monitoring | Partitioning Decision | Cross-Slice Enforcement |
| :--- | :--- | :--- | :--- |
| **No UCP (LRU)** | None | Uncapped LRU replacement | Shared competition across all ways |
| **Local UCP** | Independent per-slice UMON/ATD | Independent allocation computed per slice | Different way caps across slices |
| **Global UCP** | Global aggregation across all slices | Single core-level maximum-way cap | Uniform way cap enforced in every slice |

---

## 2. Key Findings & Experimental Results

All policies were evaluated across **92 simulations per policy** (50 single-core baselines, 21 four-core mixes, and 21 eight-core mixes) derived from 50 standard **SPEC CPU2006 / CPU2017 (DPC3)** traces.

### Overall Throughput Scaling (Local UCP vs. Global UCP)

| Configuration | Local Sys IPC | Global Sys IPC | Sys IPC Speedup | Local WIPC | Global WIPC | WIPC Speedup |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **4-Core (21 mixes)** | 3.2062 | 3.3041 | +3.02% | 3.6680 | 3.7766 | **+3.12%** |
| **8-Core (21 mixes)** | 5.5353 | 5.7567 | +4.34% | 6.4015 | 6.6541 | **+4.20%** |

*Peak per-mix WIPC speedups of Global UCP over Local UCP reached **+13.87%** on 4-core and **+13.67%** on 8-core workloads.*

### Categorized Speedup Analysis (Global UCP over Local UCP)

| Workload Category | Mixes | Cores | Avg System IPC Speedup | Avg WIPC Speedup |
| :--- | :---: | :---: | :---: | :---: |
| **50/50 Mix** *(Balanced)* | 1–7 | 4-Core | +3.68% | +3.22% |
| **50/50 Mix** *(Balanced)* | 1–7 | 8-Core | +4.89% | +4.24% |
| **All Cache** *(High Contention)* | 8–14 | 4-Core | +2.00% | +2.70% |
| **All Cache** *(High Contention)* | 8–14 | 8-Core | +5.50% | **+5.83%** |
| **All Stream** *(Low Reuse)* | 15–21 | 4-Core | +3.39% | +3.45% |
| **All Stream** *(Low Reuse)* | 15–21 | 8-Core | +2.64% | +2.53% |

### Architectural Takeaways
* **Slice-Balance Risk in Local UCP:** Because each slice in Local UCP makes independent way-allocation decisions from a smaller, localized sample of accesses, decisions can diverge across slices under heavy 8-core contention—causing uneven cache protection and lower aggregate hit rates.
* **Global UCP Scales Better Under Contention:** Pooling UMON signals globally eliminates per-slice noise, delivering the largest performance gain (**+5.83% WIPC**) in 8-core **All Cache** workloads.
* **Experimental Note:** Raw simulation logs for No UCP and Local UCP used 20M warmup + 200M simulation instructions, whereas Global UCP runs used 50M warmup + 200M simulation instructions. Aligning warmup windows and logging per-slice fairness metrics are identified as immediate next steps.

---

## 3. Repository Structure

```text
slice-aware-llc-ucp/
├── src/                  # ChampSim core simulator source files
├── inc/                  # ChampSim headers
├── replacement/          # C++ LLC replacement policies (local_ucp, global_ucp, lru)
├── branch/               # Branch predictors
├── prefetcher/           # Cache prefetchers
├── scripts/              # Python workload generators & WIPC evaluation pipeline
│   ├── setup_workloads.py
│   ├── calculate_wipc.py
│   └── extract_results.py
├── results/              # Processed CSV & Excel performance workbooks
│   ├── weighted_ipc_results.csv
│   └── ACA_Project_Master_Results.xlsx
├── docs/                 # Project report PDF, presentation slides, and charts
├── build_champsim.sh     # ChampSim build script
└── Makefile
```

*(Note: Standard SPEC/DPC3 `.champsimtrace.xz` trace files and raw `.txt` logs are excluded from Git tracking to keep the repository lightweight. Raw simulation outputs are archived under GitHub Releases.)*

---

## 4. Build & Reproduction Instructions

### Prerequisites
* Linux / WSL (Ubuntu) with `g++` (C++17) and `make`
* Python 3.8+
* Standard DPC3 / SPEC CPU traces placed in a `dpc3_traces/` directory

### Compiling ChampSim Binaries
Use `build_champsim.sh` to compile binaries for the desired replacement policy (`local_ucp`, `global_ucp`, or `lru`) and core count (`1`, `4`, or `8`):

```bash
# Build 8-core Local UCP (Slice-Aware)
./build_champsim.sh bimodal no no no no local_ucp 8

# Build 8-core Global UCP
./build_champsim.sh bimodal no no no no global_ucp 8

# Build 8-core Baseline LRU (No UCP)
./build_champsim.sh bimodal no no no no lru 8
```

### Running Workloads & Computing Weighted IPC
1. Generate the 1-core, 4-core, and 8-core execution scripts:
   ```bash
   python3 scripts/setup_workloads.py
   ```
2. Run the generated batch scripts to produce raw ChampSim output logs.
3. Parse Region of Interest (ROI) statistics and compute System IPC and Weighted IPC ($\text{WIPC} = \sum \frac{\text{IPC}_{\text{shared}}}{\text{IPC}_{\text{alone}}}$):
   ```bash
   python3 scripts/calculate_wipc.py
   ```

---

## 5. Contributors (Group G9 — ACA 2026, IIT Hyderabad)

* **Kshitij Saxena** — Local UCP C++ implementation, ChampSim integration, Python WIPC evaluation pipeline, and performance analysis
* **Rajkumar Chaudhary** — Global UCP implementation and evaluation
* **Om Pavan Koushik** — Simulation orchestration and workload analysis
* **Prajwal Bhanse** — Baseline evaluation and reporting

---

## 6. References

1. M. K. Qureshi and Y. N. Patt, *"Utility-Based Cache Partitioning: A Low-Overhead, High-Performance, Runtime Mechanism to Partition Shared Caches,"* **MICRO**, pp. 423–432, 2006.
2. Sweta, P. Priyadarshini, and B. Panda, *"Drishti: Do Not Forget Slicing While Designing Last-Level Cache Replacement Policies for Many-Core Systems,"* **MICRO**, pp. 519–532, 2025.
3. A. Navarro-Torres et al., *"BALANCER: Bandwidth Allocation and Cache Partitioning for Multicore Processors,"* **The Journal of Supercomputing**, vol. 79, pp. 10252–10276, 2023.