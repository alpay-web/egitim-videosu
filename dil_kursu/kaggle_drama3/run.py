# Kaggle çekirdeği: Fish Audio Drama 3 (GGUF, audio.cpp) ile Türkçe deneme seslendirmesi.
import subprocess, os, json, time, sys, glob, shutil
W = "/kaggle/working"; T = "/tmp/d3"; os.makedirs(T, exist_ok=True)
LOG = open(f"{W}/log.txt", "a", buffering=1)
def sh(cmd, timeout=None):
    LOG.write(f"\n$ {cmd}\n"); t0 = time.time()
    p = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=timeout)
    LOG.write(p.stdout[-20000:] + f"\n[çıkış {p.returncode}, {time.time()-t0:.0f} sn]\n"); return p.returncode, p.stdout
sh("nvidia-smi; free -g; df -h /tmp /kaggle/working; nproc; nvcc --version; cmake --version | head -1")
RAW = "https://raw.githubusercontent.com/alpay-web/egitim-videosu/dil-kursu-pilot/dil_kursu"
sh(f"wget -q -O {T}/ref.wav {RAW}/ses_deneme2/ref_tr_kadin.wav && wget -q -O {T}/metin.json {RAW}/ses_deneme2/metin.json && ls -la {T}")
# 1) audio.cpp (Drama 3 dalı) derle
A = f"{T}/audio.cpp"
sh(f"cd {T} && git clone -q --depth 1 --branch drama-3-native https://github.com/JarodMica/audio.cpp && cd audio.cpp && git -c submodule.external/audio.cpp-server-frontends.url=https://github.com/0xShug0/audio.cpp-server-frontends.git submodule update --init --recursive --depth 1 2>&1 | tail -5", timeout=1200)
sh(f"sed -n 200,420p {A}/docs/models/fish_drama3.md; grep -n -i -E 'voice-ref|ref-text|prompt' {A}/docs/tts.md | head -40")
sh(f"bash {A}/scripts/build_linux.sh --help 2>&1 | head -80")
sh("ls -la /usr/local/cuda/lib64/stubs /usr/local/cuda/targets/x86_64-linux/lib/stubs 2>/dev/null | grep -i cuda; ls -la /usr/lib/x86_64-linux-gnu/libcuda* /usr/lib64-nvidia/libcuda* 2>/dev/null")
stub = next((p for p in ["/usr/local/cuda/targets/x86_64-linux/lib/stubs/libcuda.so", "/usr/local/cuda/lib64/stubs/libcuda.so", "/usr/lib/x86_64-linux-gnu/libcuda.so", "/usr/lib/x86_64-linux-gnu/libcuda.so.1"] if os.path.exists(p)), "")
LOG.write(f"cuda sürücü kütüphanesi: {stub}\n")
EK = f'-DCUDA_cuda_driver_LIBRARY={stub}' if stub else ''
os.environ["CMAKE_ARGS"] = EK
rc, _ = sh(f"cd {A} && bash scripts/build_linux.sh --backend cuda --cuda-arch 75 --model-set custom --models fish_drama3 --target audiocpp_cli --jobs $(nproc) --cmake-arg='{EK}' 2>&1 | tail -60", timeout=5400)
def cli_bul():
    for p in glob.glob(f"{A}/build*/**/audiocpp_cli", recursive=True):
        if os.path.isfile(p) and os.access(p, os.X_OK): return p
    return ""
CLI = cli_bul()
if not CLI:
    rc, _ = sh(f"cd {A} && cmake -S . -B build/el -DCMAKE_BUILD_TYPE=Release -DENGINE_ENABLE_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=75 {EK} -DAUDIOCPP_MODEL_SET=custom -DAUDIOCPP_MODELS=fish_drama3 2>&1 | tail -30 && cmake --build build/el --target audiocpp_cli -j $(nproc) 2>&1 | tail -40", timeout=5400)
    CLI = cli_bul()
LOG.write(f"CLI = {CLI}\n")
if not CLI:
    LOG.write("DERLEME BAŞARISIZ\n"); sys.exit(0)
sh(f"{CLI} --help 2>&1 | head -120")
# 2) model indir (Q3_K_S omurga + ortak dosyalar)
sh("pip -q install -U huggingface_hub hf_transfer")
from huggingface_hub import list_repo_files, snapshot_download
dosyalar = list_repo_files("Jmica/Drama-3-GGUF"); LOG.write("Depo dosyaları:\n" + "\n".join(dosyalar) + "\n")
omurga = [f for f in dosyalar if "backbone" in f]
sec = "drama-3-backbone-8bit-experts-Q3_K_S.gguf"
haric = [f for f in omurga if f != sec]
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"
yol = snapshot_download("Jmica/Drama-3-GGUF", local_dir=f"{T}/model", ignore_patterns=haric)
sh(f"ls -la {T}/model; du -sh {T}/model; free -g")
# 3) seslendir
M = json.load(open(f"{T}/metin.json", encoding="utf-8"))
os.makedirs(f"{W}/ses", exist_ok=True)
GG = f"{T}/model/{sec}"
ORT = f"--task tts --family fish_drama3 --backend cuda --model {GG} --max-tokens 1500 --seed 123 --threads 4 --session-option moe_cpu_expert_layers=12 --session-option fish_drama3.context_length=2048"
for i, s in enumerate(M["tr"], 1):
    t0 = time.time()
    rc, out = sh(f'CUDA_VISIBLE_DEVICES=0 {CLI} {ORT} --text "{s}" --out {W}/ses/tr{i:02d}_varsayilan.wav 2>&1 | tail -25', timeout=1800)
    rc, out = sh(f'CUDA_VISIBLE_DEVICES=0 {CLI} {ORT} --text "{s}" --voice-ref {T}/ref.wav --out {W}/ses/tr{i:02d}_ref.wav 2>&1 | tail -25', timeout=1800)
    if i == 2 and not glob.glob(f"{W}/ses/*.wav"):
        break
sh(f"ls -la {W}/ses")
LOG.write("BİTTİ\n")
