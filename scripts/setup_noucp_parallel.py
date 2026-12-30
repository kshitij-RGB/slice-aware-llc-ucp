import json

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

keys = list(mixes_8core.keys())

# Friend's 10 mixes split into 5 chunks (2 mixes each)
friend_keys = keys[:10]
friend_chunks = [friend_keys[0:2], friend_keys[2:4], friend_keys[4:6], friend_keys[6:8], friend_keys[8:10]]

# Your 11 mixes split into 5 chunks (3, 2, 2, 2, 2)
me_keys = keys[10:]
me_chunks = [me_keys[0:3], me_keys[3:5], me_keys[5:7], me_keys[7:9], me_keys[9:11]]

def write_scripts(chunks, prefix):
    for i, chunk in enumerate(chunks, 1):
        script_name = f"{prefix}_t{i}.sh"
        with open(script_name, "w") as f:
            f.write("#!/bin/bash\n")
            f.write("mkdir -p results_8core_no_ucp\n")
            for mix_name in chunk:
                traces = " ".join([f"dpc3_traces/{t}" for t in mixes_8core[mix_name]])
                cmd = (f"./bin/bimodal-no-no-no-no-lru-8core -warmup_instructions 20000000 "
                       f"-simulation_instructions 200000000 -traces {traces} "
                       f"> results_8core_no_ucp/result_{mix_name}.txt\n")
                f.write(cmd)

write_scripts(friend_chunks, "run_noucp_8core_friend")
write_scripts(me_chunks, "run_noucp_8core_me")

print("Generated 10 parallel bash scripts:")
print("For your friend: run_noucp_8core_friend_t1.sh to t5.sh")
print("For you: run_noucp_8core_me_t1.sh to t5.sh")
