import os
import re
import csv
import glob

# Your result directories
baseline_dirs = ["results_1core_local_ucp", "results_1core_global_ucp"]
multicore_dirs = [
    "results_4core_local_ucp", 
    "results_8core_local_ucp",
    "results_4core_global_ucp", 
    "results_8core_global_ucp"
]

def get_clean_trace_name(raw_name):
    # Extracts just the core name (e.g., '450.soplex-92B') to guarantee matching
    name = raw_name.split('/')[-1]
    name = name.replace('.champsimtrace.xz', '').replace('.trace', '')
    return name

def parse_champsim_file(filepath):
    ipcs = {}
    traces = []
    try:
        with open(filepath, 'r', errors='ignore') as f:
            content = f.read()
            
            # Extract all trace names robustly using regex
            trace_matches = re.findall(r'([a-zA-Z0-9_.-]+\.champsimtrace\.xz)', content)
            for t in trace_matches:
                clean_t = get_clean_trace_name(t)
                if clean_t not in traces:
                    traces.append(clean_t)
            
            # Extract IPCs exclusively from the final Region of Interest (ROI)
            roi = content.split("Region of Interest Statistics")[1] if "Region of Interest Statistics" in content else content
            matches = re.findall(r'CPU (\d+) cumulative IPC:\s*([0-9.]+)', roi)
            
            for m in matches:
                ipcs[int(m[0])] = float(m[1])
                
    except Exception as e:
        pass
        
    return traces, ipcs

def main():
    baseline_ipcs = {} 

    print("Parsing 1-core baselines...")
    for b_dir in baseline_dirs:
        if not os.path.exists(b_dir):
            continue
        for file in glob.glob(os.path.join(b_dir, "*.txt")):
            traces, ipcs = parse_champsim_file(file)
            
            # Fallback: if trace isn't in the file text, extract it from the filename
            if not traces:
                clean_t = get_clean_trace_name(file)
                clean_t = clean_t.replace("result_", "").replace(".txt", "")
                traces = [clean_t]
                
            if traces and 0 in ipcs:
                baseline_ipcs[traces[0]] = ipcs[0]

    print(f"Successfully loaded {len(baseline_ipcs)} unique 1-core baselines.")
    if len(baseline_ipcs) == 0:
        print("ERROR: Still couldn't load 1-core IPCs. Check your 1-core txt files to ensure they completed successfully.")
        return

    results_data = []

    print("Calculating Weighted IPC for multi-core workloads...")
    for m_dir in multicore_dirs:
        if not os.path.exists(m_dir):
            continue
        
        policy = "local_ucp" if "local" in m_dir else "global_ucp"
        cores = 8 if "8core" in m_dir else 4

        for file in glob.glob(os.path.join(m_dir, "*.txt")):
            filename = os.path.basename(file)
            traces, ipcs = parse_champsim_file(file)
            
            if not traces or not ipcs:
                continue
            
            wipc = 0.0
            system_ipc = 0.0
            missing_baseline = False

            for cpu_id, shared_ipc in ipcs.items():
                system_ipc += shared_ipc
                if cpu_id < len(traces):
                    trace_name = traces[cpu_id]
                    if trace_name in baseline_ipcs:
                        wipc += (shared_ipc / baseline_ipcs[trace_name])
                    else:
                        missing_baseline = True
                else:
                    missing_baseline = True

            results_data.append({
                "Policy": policy,
                "Cores": cores,
                "Mix Name": filename.replace(".txt", ""),
                "System IPC (Sum)": round(system_ipc, 4),
                "Weighted IPC": round(wipc, 4) if not missing_baseline else "Missing Baseline",
                "Total Traces Executed": len(ipcs)
            })

    # Export to CSV
    csv_file = "weighted_ipc_results.csv"
    with open(csv_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["Policy", "Cores", "Mix Name", "System IPC (Sum)", "Weighted IPC", "Total Traces Executed"])
        writer.writeheader()
        writer.writerows(results_data)

    print(f"Done! Results exported successfully to '{csv_file}'.")

if __name__ == "__main__":
    main()