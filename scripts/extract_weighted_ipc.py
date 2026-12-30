import os
import re
import json

def get_ipcs(filepath):
    if not os.path.exists(filepath) or os.path.getsize(filepath) == 0:
        return []
    with open(filepath, "r", errors='ignore') as f:
        content = f.read()
    
    sim_content = content
    if "Simulation Statistics" in content:
        sim_content = content.split("Simulation Statistics")[-1]
    elif "Region of Interest Statistics" in content:
        sim_content = content.split("Region of Interest Statistics")[-1]

    # ChampSim outputs individual core IPCs sequentially in the statistics block
    ipcs = re.findall(r'cumulative IPC:\s*([0-9.]+)', sim_content)
    return [float(i) for i in ipcs]

# Load the single-core baseline IPCs
single_core_ipcs = {}
for filename in os.listdir("results_1core_local_ucp"):
    if not filename.endswith(".txt"): continue
    ipcs = get_ipcs(os.path.join("results_1core_local_ucp", filename))
    if ipcs:
        trace_name = filename.replace("result_", "").replace(".txt", "")
        single_core_ipcs[trace_name] = ipcs[0]

with open("mix_configs.json", "r") as f:
    mixes = json.load(f)

print(f"{'Workload Mix':<20} | {'Config':<10} | {'Weighted IPC':<15}")
print("-" * 50)

for core_type, mix_dict in mixes.items():
    folder = f"results_{core_type}_local_ucp"
    for mix_name, traces in mix_dict.items():
        result_path = os.path.join(folder, f"result_{mix_name}.txt")
        mix_ipcs = get_ipcs(result_path)
        
        if not mix_ipcs or len(mix_ipcs) != len(traces):
            print(f"{mix_name:<20} | {core_type:<10} | Pending/Simulating")
            continue
            
        wipc = 0
        for i, trace in enumerate(traces):
            if trace in single_core_ipcs:
                wipc += (mix_ipcs[i] / single_core_ipcs[trace])
            else:
                wipc = 0
                break
        
        if wipc > 0:
            print(f"{mix_name:<20} | {core_type:<10} | {wipc:.4f}")
        else:
            print(f"{mix_name:<20} | {core_type:<10} | Missing 1-Core Base")