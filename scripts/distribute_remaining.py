import json

# Load the combinations you generated earlier
with open("shared_mixes.json", "r") as f:
    mixes = json.load(f)

all_8core = mixes["8core"]

# Remove the ones you already finished
completed = ["mix1_5050_8c", "mix2_5050_8c", "mix11_allcache_8c"]
remaining_keys = sorted([k for k in all_8core.keys() if k not in completed])

# Split the 18 remaining simulations into chunks of 4, 4, 4, 3, 3
chunks = [
    remaining_keys[0:4],
    remaining_keys[4:8],
    remaining_keys[8:12],
    remaining_keys[12:15],
    remaining_keys[15:18]
]

# Generate the 5 bash scripts
for i, chunk in enumerate(chunks, 1):
    with open(f"run_remaining_8core_t{i}.sh", "w") as script:
        script.write("#!/bin/bash\nmkdir -p results_8core_local_ucp\n")
        for mix_name in chunk:
            traces = " ".join([f"dpc3_traces/{t}" for t in all_8core[mix_name]])
            cmd = (f"./bin/bimodal-no-no-no-no-local_ucp-8core -warmup_instructions 20000000 "
                   f"-simulation_instructions 200000000 -traces {traces} "
                   f"> results_8core_local_ucp/result_{mix_name}.txt\n")
            script.write(cmd)

print("Generated 5 balanced bash scripts for the remaining 18 simulations.")