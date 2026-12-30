import os
import re

# All 9 folders covering the 3 configurations and 3 policies
directories = [
    # 1-Core Folders
    "results_1core_no_ucp",
    "results_100M",              # 1-Core Global UCP
    "results_1core_local_ucp",
    
    # 4-Core Folders
    "results_4core_noucp",
    "results_4core_200M",        # 4-Core Global UCP
    "results_4core_local_ucp",
    
    # 8-Core Folders
    "results_8core_noucp",
    "results_8core_ucp_global",  # 8-Core Global UCP
    "results_8core_local_ucp"
]

print("--- DATA DUMP START ---")
for directory in directories:
    if not os.path.exists(directory):
        print(f"Directory not found: {directory}")
        continue
        
    for filename in sorted(os.listdir(directory)):
        if not filename.endswith(".txt") or os.path.getsize(os.path.join(directory, filename)) == 0:
            continue
            
        filepath = os.path.join(directory, filename)
        with open(filepath, "r", errors='ignore') as f:
            content = f.read()
            
        if "Simulation Statistics" in content:
            sim_content = content.split("Simulation Statistics")[-1]
        elif "Region of Interest Statistics" in content:
            sim_content = content.split("Region of Interest Statistics")[-1]
        else:
            sim_content = content

        ipcs = re.findall(r'cumulative IPC:\s*([0-9.]+)', sim_content)
        avg_ipc = "N/A"
        if ipcs:
            avg_ipc = f"{(sum(float(i) for i in ipcs) / len(ipcs)):.4f}"

        llc = re.search(r'LLC TOTAL\s+ACCESS:\s*(\d+)\s+HIT:\s*(\d+)', sim_content)
        hit_rate = "N/A"
        if llc:
            accesses, hits = int(llc.group(1)), int(llc.group(2))
            if accesses > 0:
                hit_rate = f"{(hits / accesses) * 100:.2f}%"

        print(f"{directory}/{filename} | IPC: {avg_ipc} | Hit Rate: {hit_rate}")
print("--- DATA DUMP END ---")