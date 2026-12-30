import json
import os

# Exactly 21 perfectly hardcoded mixes ensuring all 50 traces are used
mixes_4core = {
    "mix1_5050_4c": ["401.bzip2-277B.champsimtrace.xz", "657.xz_s-2302B.champsimtrace.xz", "465.tonto-44B.champsimtrace.xz", "462.libquantum-1343B.champsimtrace.xz"],
    "mix2_5050_4c": ["403.gcc-16B.champsimtrace.xz", "458.sjeng-283B.champsimtrace.xz", "433.milc-274B.champsimtrace.xz", "444.namd-120B.champsimtrace.xz"],
    "mix3_5050_4c": ["605.mcf_s-1644B.champsimtrace.xz", "401.bzip2-277B.champsimtrace.xz", "444.namd-120B.champsimtrace.xz", "410.bwaves-1963B.champsimtrace.xz"],
    "mix4_5050_4c": ["401.bzip2-277B.champsimtrace.xz", "641.leela_s-1083B.champsimtrace.xz", "654.roms_s-1007B.champsimtrace.xz", "654.roms_s-1021B.champsimtrace.xz"],
    "mix5_5050_4c": ["400.perlbench-41B.champsimtrace.xz", "400.perlbench-50B.champsimtrace.xz", "437.leslie3d-273B.champsimtrace.xz", "433.milc-127B.champsimtrace.xz"],
    "mix6_5050_4c": ["456.hmmer-327B.champsimtrace.xz", "623.xalancbmk_s-700B.champsimtrace.xz", "644.nab_s-12521B.champsimtrace.xz", "433.milc-127B.champsimtrace.xz"],
    "mix7_5050_4c": ["458.sjeng-283B.champsimtrace.xz", "400.perlbench-41B.champsimtrace.xz", "459.GemsFDTD-1211B.champsimtrace.xz", "619.lbm_s-3766B.champsimtrace.xz"],
    "mix8_allcache_4c": ["403.gcc-16B.champsimtrace.xz", "400.perlbench-50B.champsimtrace.xz", "620.omnetpp_s-874B.champsimtrace.xz", "641.leela_s-1052B.champsimtrace.xz"],
    "mix9_allcache_4c": ["631.deepsjeng_s-928B.champsimtrace.xz", "400.perlbench-50B.champsimtrace.xz", "623.xalancbmk_s-700B.champsimtrace.xz", "657.xz_s-2302B.champsimtrace.xz"],
    "mix10_allcache_4c": ["641.leela_s-1083B.champsimtrace.xz", "631.deepsjeng_s-928B.champsimtrace.xz", "482.sphinx3-1522B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz"],
    "mix11_allcache_4c": ["641.leela_s-1052B.champsimtrace.xz", "403.gcc-16B.champsimtrace.xz", "473.astar-359B.champsimtrace.xz", "623.xalancbmk_s-700B.champsimtrace.xz"],
    "mix12_allcache_4c": ["631.deepsjeng_s-928B.champsimtrace.xz", "641.leela_s-1052B.champsimtrace.xz", "400.perlbench-41B.champsimtrace.xz", "605.mcf_s-1644B.champsimtrace.xz"],
    "mix13_allcache_4c": ["458.sjeng-283B.champsimtrace.xz", "623.xalancbmk_s-700B.champsimtrace.xz", "473.astar-359B.champsimtrace.xz", "605.mcf_s-665B.champsimtrace.xz"],
    "mix14_allcache_4c": ["473.astar-153B.champsimtrace.xz", "657.xz_s-3167B.champsimtrace.xz", "605.mcf_s-1644B.champsimtrace.xz", "403.gcc-16B.champsimtrace.xz"],
    "mix15_allstream_4c": ["621.wrf_s-8100B.champsimtrace.xz", "447.dealII-3B.champsimtrace.xz", "434.zeusmp-10B.champsimtrace.xz", "644.nab_s-12521B.champsimtrace.xz"],
    "mix16_allstream_4c": ["462.libquantum-1343B.champsimtrace.xz", "465.tonto-44B.champsimtrace.xz", "453.povray-576B.champsimtrace.xz", "444.namd-166B.champsimtrace.xz"],
    "mix17_allstream_4c": ["447.dealII-3B.champsimtrace.xz", "649.fotonik3d_s-1176B.champsimtrace.xz", "437.leslie3d-273B.champsimtrace.xz", "628.pop2_s-17B.champsimtrace.xz"],
    "mix18_allstream_4c": ["644.nab_s-12459B.champsimtrace.xz", "465.tonto-1914B.champsimtrace.xz", "627.cam4_s-573B.champsimtrace.xz", "654.roms_s-1007B.champsimtrace.xz"],
    "mix19_allstream_4c": ["447.dealII-3B.champsimtrace.xz", "628.pop2_s-17B.champsimtrace.xz", "621.wrf_s-8100B.champsimtrace.xz", "444.namd-120B.champsimtrace.xz"],
    "mix20_allstream_4c": ["410.bwaves-2097B.champsimtrace.xz", "654.roms_s-1021B.champsimtrace.xz", "654.roms_s-1007B.champsimtrace.xz", "453.povray-576B.champsimtrace.xz"],
    "mix21_allstream_4c": ["627.cam4_s-490B.champsimtrace.xz", "433.milc-274B.champsimtrace.xz", "627.cam4_s-573B.champsimtrace.xz", "465.tonto-1914B.champsimtrace.xz"]
}

mixes_8core = {
    "mix1_5050_8c": ["631.deepsjeng_s-928B.champsimtrace.xz", "657.xz_s-3167B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz", "482.sphinx3-1522B.champsimtrace.xz", "619.lbm_s-3766B.champsimtrace.xz", "644.nab_s-12459B.champsimtrace.xz", "649.fotonik3d_s-1176B.champsimtrace.xz", "644.nab_s-12521B.champsimtrace.xz"],
    "mix2_5050_8c": ["657.xz_s-2302B.champsimtrace.xz", "400.perlbench-50B.champsimtrace.xz", "473.astar-153B.champsimtrace.xz", "605.mcf_s-1644B.champsimtrace.xz", "654.roms_s-1007B.champsimtrace.xz", "644.nab_s-12459B.champsimtrace.xz", "437.leslie3d-273B.champsimtrace.xz", "644.nab_s-12521B.champsimtrace.xz"],
    "mix3_5050_8c": ["458.sjeng-283B.champsimtrace.xz", "641.leela_s-1052B.champsimtrace.xz", "657.xz_s-3167B.champsimtrace.xz", "456.hmmer-327B.champsimtrace.xz", "649.fotonik3d_s-1176B.champsimtrace.xz", "621.wrf_s-8100B.champsimtrace.xz", "447.dealII-3B.champsimtrace.xz", "434.zeusmp-10B.champsimtrace.xz"],
    "mix4_5050_8c": ["657.xz_s-3167B.champsimtrace.xz", "623.xalancbmk_s-700B.champsimtrace.xz", "605.mcf_s-665B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz", "621.wrf_s-8100B.champsimtrace.xz", "619.lbm_s-3766B.champsimtrace.xz", "459.GemsFDTD-1169B.champsimtrace.xz", "454.calculix-460B.champsimtrace.xz"],
    "mix5_5050_8c": ["458.sjeng-1088B.champsimtrace.xz", "605.mcf_s-1644B.champsimtrace.xz", "473.astar-153B.champsimtrace.xz", "641.leela_s-1052B.champsimtrace.xz", "453.povray-252B.champsimtrace.xz", "410.bwaves-2097B.champsimtrace.xz", "654.roms_s-1021B.champsimtrace.xz", "628.pop2_s-17B.champsimtrace.xz"],
    "mix6_5050_8c": ["620.omnetpp_s-874B.champsimtrace.xz", "641.leela_s-1083B.champsimtrace.xz", "456.hmmer-327B.champsimtrace.xz", "458.sjeng-283B.champsimtrace.xz", "437.leslie3d-273B.champsimtrace.xz", "433.milc-127B.champsimtrace.xz", "644.nab_s-12459B.champsimtrace.xz", "410.bwaves-2097B.champsimtrace.xz"],
    "mix7_5050_8c": ["473.astar-359B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz", "458.sjeng-1088B.champsimtrace.xz", "631.deepsjeng_s-928B.champsimtrace.xz", "465.tonto-44B.champsimtrace.xz", "447.dealII-3B.champsimtrace.xz", "649.fotonik3d_s-1176B.champsimtrace.xz", "454.calculix-460B.champsimtrace.xz"],
    "mix8_allcache_8c": ["401.bzip2-277B.champsimtrace.xz", "605.mcf_s-1644B.champsimtrace.xz", "403.gcc-16B.champsimtrace.xz", "400.perlbench-50B.champsimtrace.xz", "473.astar-153B.champsimtrace.xz", "458.sjeng-283B.champsimtrace.xz", "631.deepsjeng_s-928B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz"],
    "mix9_allcache_8c": ["400.perlbench-50B.champsimtrace.xz", "623.xalancbmk_s-700B.champsimtrace.xz", "403.gcc-16B.champsimtrace.xz", "641.leela_s-1083B.champsimtrace.xz", "473.astar-153B.champsimtrace.xz", "620.omnetpp_s-874B.champsimtrace.xz", "657.xz_s-3167B.champsimtrace.xz", "657.xz_s-2302B.champsimtrace.xz"],
    "mix10_allcache_8c": ["620.omnetpp_s-874B.champsimtrace.xz", "605.mcf_s-1644B.champsimtrace.xz", "456.hmmer-327B.champsimtrace.xz", "623.xalancbmk_s-700B.champsimtrace.xz", "400.perlbench-50B.champsimtrace.xz", "473.astar-153B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz", "473.astar-359B.champsimtrace.xz"],
    "mix11_allcache_8c": ["400.perlbench-50B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz", "631.deepsjeng_s-928B.champsimtrace.xz", "473.astar-153B.champsimtrace.xz", "458.sjeng-1088B.champsimtrace.xz", "456.hmmer-327B.champsimtrace.xz", "400.perlbench-41B.champsimtrace.xz", "473.astar-359B.champsimtrace.xz"],
    "mix12_allcache_8c": ["620.omnetpp_s-874B.champsimtrace.xz", "623.xalancbmk_s-700B.champsimtrace.xz", "641.leela_s-1052B.champsimtrace.xz", "605.mcf_s-665B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz", "456.hmmer-327B.champsimtrace.xz", "400.perlbench-41B.champsimtrace.xz", "605.mcf_s-1644B.champsimtrace.xz"],
    "mix13_allcache_8c": ["458.sjeng-1088B.champsimtrace.xz", "400.perlbench-41B.champsimtrace.xz", "641.leela_s-1083B.champsimtrace.xz", "605.mcf_s-665B.champsimtrace.xz", "631.deepsjeng_s-928B.champsimtrace.xz", "657.xz_s-2302B.champsimtrace.xz", "641.leela_s-1052B.champsimtrace.xz", "456.hmmer-327B.champsimtrace.xz"],
    "mix14_allcache_8c": ["482.sphinx3-1522B.champsimtrace.xz", "620.omnetpp_s-874B.champsimtrace.xz", "400.perlbench-50B.champsimtrace.xz", "605.mcf_s-1644B.champsimtrace.xz", "641.leela_s-1052B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz", "458.sjeng-283B.champsimtrace.xz", "631.deepsjeng_s-928B.champsimtrace.xz"],
    "mix15_allstream_8c": ["410.bwaves-2097B.champsimtrace.xz", "621.wrf_s-8100B.champsimtrace.xz", "437.leslie3d-273B.champsimtrace.xz", "654.roms_s-1007B.champsimtrace.xz", "644.nab_s-12521B.champsimtrace.xz", "410.bwaves-1963B.champsimtrace.xz", "627.cam4_s-573B.champsimtrace.xz", "465.tonto-1914B.champsimtrace.xz"],
    "mix16_allstream_8c": ["654.roms_s-1007B.champsimtrace.xz", "459.GemsFDTD-1211B.champsimtrace.xz", "627.cam4_s-573B.champsimtrace.xz", "453.povray-576B.champsimtrace.xz", "649.fotonik3d_s-1176B.champsimtrace.xz", "447.dealII-3B.champsimtrace.xz", "434.zeusmp-10B.champsimtrace.xz", "465.tonto-44B.champsimtrace.xz"],
    "mix17_allstream_8c": ["465.tonto-1914B.champsimtrace.xz", "433.milc-127B.champsimtrace.xz", "462.libquantum-1343B.champsimtrace.xz", "444.namd-120B.champsimtrace.xz", "434.zeusmp-10B.champsimtrace.xz", "447.dealII-3B.champsimtrace.xz", "410.bwaves-1963B.champsimtrace.xz", "453.povray-576B.champsimtrace.xz"],
    "mix18_allstream_8c": ["436.cactusADM-1804B.champsimtrace.xz", "433.milc-274B.champsimtrace.xz", "444.namd-120B.champsimtrace.xz", "459.GemsFDTD-1169B.champsimtrace.xz", "465.tonto-44B.champsimtrace.xz", "628.pop2_s-17B.champsimtrace.xz", "465.tonto-1914B.champsimtrace.xz", "434.zeusmp-10B.champsimtrace.xz"],
    "mix19_allstream_8c": ["453.povray-576B.champsimtrace.xz", "433.milc-274B.champsimtrace.xz", "410.bwaves-2097B.champsimtrace.xz", "628.pop2_s-17B.champsimtrace.xz", "454.calculix-104B.champsimtrace.xz", "621.wrf_s-8100B.champsimtrace.xz", "644.nab_s-12459B.champsimtrace.xz", "434.zeusmp-10B.champsimtrace.xz"],
    "mix20_allstream_8c": ["465.tonto-44B.champsimtrace.xz", "644.nab_s-12459B.champsimtrace.xz", "444.namd-120B.champsimtrace.xz", "454.calculix-104B.champsimtrace.xz", "654.roms_s-1007B.champsimtrace.xz", "465.tonto-1914B.champsimtrace.xz", "433.milc-127B.champsimtrace.xz", "416.gamess-875B.champsimtrace.xz"],
    "mix21_allstream_8c": ["621.wrf_s-8100B.champsimtrace.xz", "453.povray-576B.champsimtrace.xz", "649.fotonik3d_s-1176B.champsimtrace.xz", "644.nab_s-12459B.champsimtrace.xz", "465.tonto-44B.champsimtrace.xz", "462.libquantum-1343B.champsimtrace.xz", "444.namd-120B.champsimtrace.xz", "410.bwaves-2097B.champsimtrace.xz"]
}

all_50_traces = [
    "400.perlbench-41B.champsimtrace.xz", "400.perlbench-50B.champsimtrace.xz", "401.bzip2-277B.champsimtrace.xz",
    "403.gcc-16B.champsimtrace.xz", "450.soplex-92B.champsimtrace.xz", "456.hmmer-327B.champsimtrace.xz",
    "458.sjeng-283B.champsimtrace.xz", "458.sjeng-1088B.champsimtrace.xz", "473.astar-153B.champsimtrace.xz",
    "473.astar-359B.champsimtrace.xz", "482.sphinx3-1522B.champsimtrace.xz", "605.mcf_s-665B.champsimtrace.xz",
    "605.mcf_s-1644B.champsimtrace.xz", "620.omnetpp_s-874B.champsimtrace.xz", "623.xalancbmk_s-700B.champsimtrace.xz",
    "631.deepsjeng_s-928B.champsimtrace.xz", "641.leela_s-1052B.champsimtrace.xz", "641.leela_s-1083B.champsimtrace.xz",
    "657.xz_s-2302B.champsimtrace.xz", "657.xz_s-3167B.champsimtrace.xz", "410.bwaves-1963B.champsimtrace.xz",
    "410.bwaves-2097B.champsimtrace.xz", "416.gamess-875B.champsimtrace.xz", "433.milc-127B.champsimtrace.xz",
    "433.milc-274B.champsimtrace.xz", "434.zeusmp-10B.champsimtrace.xz", "436.cactusADM-1804B.champsimtrace.xz",
    "437.leslie3d-273B.champsimtrace.xz", "444.namd-120B.champsimtrace.xz", "444.namd-166B.champsimtrace.xz",
    "447.dealII-3B.champsimtrace.xz", "453.povray-252B.champsimtrace.xz", "453.povray-576B.champsimtrace.xz",
    "454.calculix-104B.champsimtrace.xz", "454.calculix-460B.champsimtrace.xz", "459.GemsFDTD-1169B.champsimtrace.xz",
    "459.GemsFDTD-1211B.champsimtrace.xz", "462.libquantum-1343B.champsimtrace.xz", "465.tonto-44B.champsimtrace.xz",
    "465.tonto-1914B.champsimtrace.xz", "619.lbm_s-3766B.champsimtrace.xz", "621.wrf_s-8100B.champsimtrace.xz",
    "627.cam4_s-490B.champsimtrace.xz", "627.cam4_s-573B.champsimtrace.xz", "628.pop2_s-17B.champsimtrace.xz",
    "644.nab_s-12459B.champsimtrace.xz", "644.nab_s-12521B.champsimtrace.xz", "649.fotonik3d_s-1176B.champsimtrace.xz",
    "654.roms_s-1007B.champsimtrace.xz", "654.roms_s-1021B.champsimtrace.xz"
]

# Export to JSON for teammates (they can use this directly if they have their own scripts)
with open("shared_mixes.json", "w") as f:
    json.dump({"4core": mixes_4core, "8core": mixes_8core}, f, indent=4)

# 1-Core Bash Script (All 50)
with open("run_1core.sh", "w") as f:
    f.write("#!/bin/bash\nmkdir -p results_1core_local_ucp\n")
    for trace in all_50_traces:
        cmd = (f"./bin/bimodal-no-no-no-no-local_ucp-1core -warmup_instructions 20000000 "
               f"-simulation_instructions 200000000 -traces dpc3_traces/{trace} "
               f"> results_1core_local_ucp/result_{trace}.txt\n")
        f.write(cmd)

# Helper function to generate multi-core bash scripts
def write_multicore_scripts(core_type, mixes, script1_name, script2_name):
    keys = list(mixes.keys())
    with open(script1_name, "w") as f1, open(script2_name, "w") as f2:
        f1.write(f"#!/bin/bash\nmkdir -p results_{core_type}core_local_ucp\n")
        f2.write(f"#!/bin/bash\nmkdir -p results_{core_type}core_local_ucp\n")
        
        for i, mix_name in enumerate(keys):
            traces = " ".join([f"dpc3_traces/{t}" for t in mixes[mix_name]])
            cmd = (f"./bin/bimodal-no-no-no-no-local_ucp-{core_type}core -warmup_instructions 20000000 "
                   f"-simulation_instructions 200000000 -traces {traces} "
                   f"> results_{core_type}core_local_ucp/result_{mix_name}.txt\n")
            if i < 10:
                f1.write(cmd)
            else:
                f2.write(cmd)

# 4-Core and 8-Core Bash Scripts
write_multicore_scripts(4, mixes_4core, "run_4core_p1.sh", "run_4core_p2.sh")
write_multicore_scripts(8, mixes_8core, "run_8core_p1.sh", "run_8core_p2.sh")

print("Generated 5 hardcoded bash scripts:")
print("- run_1core.sh (50 simulations)")
print("- run_4core_p1.sh (10 simulations)")
print("- run_4core_p2.sh (11 simulations)")
print("- run_8core_p1.sh (10 simulations)")
print("- run_8core_p2.sh (11 simulations)")
print("Send these scripts (or the shared_mixes.json) to your teammates.")