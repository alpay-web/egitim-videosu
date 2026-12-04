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
sh(f"cd {T} && git clone -q --depth 1 --branch docs/drama3-chunk-tuning https://github.com/JarodMica/audio.cpp && cd audio.cpp && git -c submodule.external/audio.cpp-server-frontends.url=https://github.com/0xShug0/audio.cpp-server-frontends.git submodule update --init --recursive --depth 1 2>&1 | tail -5", timeout=1200)
sh(f"sed -n 200,420p {A}/docs/models/fish_drama3.md; grep -n -i -E 'voice-ref|ref-text|prompt' {A}/docs/tts.md | head -40")
_, bul = sh("ldconfig -p | grep -i libcuda; find / -xdev -name 'libcuda.so*' 2>/dev/null | head -20")
adaylar = [l.split("=>")[-1].strip() for l in bul.splitlines() if "libcuda.so" in l and "=>" in l] + [l.strip() for l in bul.splitlines() if l.startswith("/") and "libcuda.so" in l]
adaylar = [p for p in adaylar if os.path.exists(p)]
adaylar.sort(key=lambda p: "stubs" in p)
stub = ""
if adaylar:
    os.makedirs(f"{T}/culib", exist_ok=True)
    stub = f"{T}/culib/libcuda.so"
    if not os.path.exists(stub): os.symlink(os.path.realpath(adaylar[0]), stub)
LOG.write(f"cuda sürücü kütüphanesi: {adaylar[:4]} -> {stub}\n")
EK = f"-DCUDA_cuda_driver_LIBRARY={stub} -DCMAKE_EXE_LINKER_FLAGS=-L{T}/culib -DCMAKE_SHARED_LINKER_FLAGS=-L{T}/culib" if stub else ""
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
TABAN = f"--family fish_drama3 --backend cuda --model {GG} --max-tokens 1500 --seed 123 --threads 4 --session-option fish_drama3.context_length=2048"
# T4 gerçekte 14.9 GB: 12 katman sığmadı (kodek için 747 MB kalmadı). Sırayla daha az GPU belleği isteyen ayarlar.
SECENEKLER = ["--session-option fish_drama3.cpu_expert_layers=16",
              "--session-option fish_drama3.cpu_expert_layers=20",
              "--session-option fish_drama3.cpu_expert_layers=24 --session-option fish_drama3.codec_backend=cpu"]
ORT = "--task tts " + TABAN + " " + SECENEKLER[0]
REF_TR = "Merhaba, ben bu kursun anlatıcısıyım. Her gün biraz pratik yaparak İngilizcenizi adım adım geliştireceğiz. Acele etmeyin; dinleyin, tekrar edin ve kendinize güvenin."
KLON = f'--task clon --voice-ref {T}/ref.wav --request-option reference_text="{REF_TR}"'
SURE = {}
def uret(ad, s, ek=""):
    t0 = time.time()
    o = ORT.replace("--task tts ", "") if "--task " in ek else ORT
    sh(f'CUDA_VISIBLE_DEVICES=0 {CLI} {o} {ek} --text "{s}" --out {W}/ses/{ad}.wav 2>&1 | tail -25', timeout=1500)
    if os.path.exists(f"{W}/ses/{ad}.wav"):
        SURE[ad] = round(time.time() - t0, 1)
        json.dump(SURE, open(f"{W}/sureler.json", "w"), indent=1)
        return True
    return False
ok = False
for sec_ in SECENEKLER:
    ORT = "--task tts " + TABAN + " " + sec_
    LOG.write(f"\n### deneme ayarı: {sec_}\n")
    if uret("tr01_varsayilan", M["tr"][0]):
        ok = True; LOG.write(f"### ÇALIŞAN AYAR: {sec_}\n"); break
if ok:
    if not uret("tr01_klon", M["tr"][0], KLON):
        KLON = KLON.replace("--task clon ", "--task tts ")
        LOG.write("### clon görevi olmadı, tts + voice-ref deneniyor\n")
        o2 = ORT.replace("--task tts ", "")
        ORT = o2
    for i, s in enumerate(M["tr"], 1):
        if i == 1 and os.path.exists(f"{W}/ses/tr01_klon.wav"): continue
        uret(f"tr{i:02d}_klon", s, KLON)
    ORT = "--task tts " + TABAN + " " + sec_
    for i, s in enumerate(M["tr"][1:], 2):
        uret(f"tr{i:02d}_varsayilan", s)
    for i, s in enumerate(M["en"], 1):
        uret(f"en{i:02d}_varsayilan", s)
for f in sorted(glob.glob(f"{W}/ses/*.wav")): sh(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}")
sh(f"ls -la {W}/ses")
LOG.write("BİTTİ\n")
