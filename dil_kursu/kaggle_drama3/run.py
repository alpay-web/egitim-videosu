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
    if "--seed " in ek: o = o.replace("--seed 123 ", "")
    o = o.replace("--max-tokens 1500", f"--max-tokens {min(1500, len(s) * 3 + 80)}")  # kaçak üretimi önle
    sh(f'CUDA_VISIBLE_DEVICES=0 {CLI} {o} {ek} --text "{s}" --out {W}/ses/{ad}.wav 2>&1 | tail -25', timeout=1500)
    if os.path.exists(f"{W}/ses/{ad}.wav"):
        SURE[ad] = round(time.time() - t0, 1)
        json.dump(SURE, open(f"{W}/sureler.json", "w"), indent=1)
        return True
    return False
sh(f"wget -q -O {T}/gorev.txt {RAW}/kaggle_drama3/gorev.txt; cat {T}/gorev.txt")
GOREV = open(f"{T}/gorev.txt").read().strip() if os.path.exists(f"{T}/gorev.txt") else "refs"
if "refs" in GOREV:
    # Tur 2: başka seslerin kopyası (lisanslı yapay seslerden referans)
    sh(f"mkdir -p {T}/refs && cd {T}/refs && wget -q {RAW}/ses_deneme2/refs/refs.json && ls -la")
    REFS = json.load(open(f"{T}/refs/refs.json", encoding="utf-8"))
    ORT = "--task tts " + TABAN + " --session-option fish_drama3.cpu_expert_layers=20"
    for ad, r in REFS.items():
        sh(f"cd {T}/refs && wget -q {RAW}/ses_deneme2/refs/{ad}.wav")
        rm = r["metin"]
        ek = f'--task clon --voice-ref {T}/refs/{ad}.wav --request-option reference_text="{rm}"'
        for i, s_ in enumerate(M[r["dil"]], 1):
            if not uret(f"{ad}_{i:02d}", s_, ek) and i == 1:
                break
if "telaffuz" in GOREV:
    # Seçilen ses (Ses 2: kadın referansın kopyası) ile okunuş adaylarını üret, Whisper large-v3 ile kontrol et
    ORT = "--task tts " + TABAN + " --session-option fish_drama3.cpu_expert_layers=20"
    sh(f"wget -q -O {T}/test.json {RAW}/telaffuz/test.json && wget -q -O {T}/normal.py {RAW}/telaffuz/normal.py && wget -q -O {T}/sozluk.json {RAW}/telaffuz/sozluk.json")
    TEST = json.load(open(f"{T}/test.json", encoding="utf-8"))
    for k, x in enumerate(TEST, 1):
        for tohum in (123, 7):
            uret(f"t{k:02d}_s{tohum}", x["metin"], KLON + f" --seed {tohum}")
    sh("pip -q install faster-whisper")
    _, _g = sh("nvidia-smi -L"); WGPU = "1" if _g.count("GPU ") > 1 else "0"
    import subprocess as _sp
    kod = f"""
import json, glob, os, sys, difflib, re
sys.path.insert(0, '{T}'); import normal
from faster_whisper import WhisperModel
m = WhisperModel('large-v3', device='cuda', compute_type='float16')
TEST = json.load(open('{T}/test.json', encoding='utf-8')); out = []
def kanon(s):
    s = normal.okunus(s).lower().replace('â','a').replace('î','i').replace('û','u')
    return re.sub(r"[^a-zçğıöşü ]", " ", s).split()
for k, x in enumerate(TEST, 1):
    for f in sorted(glob.glob(f'{W}/ses/t{{k:02d}}_s*.wav')):
        seg, _ = m.transcribe(f, language='tr', beam_size=5)
        y = ' '.join(s.text.strip() for s in seg)
        r = difflib.SequenceMatcher(None, kanon(x['orijinal']), kanon(y)).ratio()
        out.append(dict(x, dosya=os.path.basename(f), whisper=y, puan=round(r, 3)))
        print(round(r,2), x['anahtar'], x['aday'], '|', y, flush=True)
json.dump(out, open('{W}/telaffuz_sonuc.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
"""
    open(f"{T}/wh.py", "w", encoding="utf-8").write(kod)
    sh(f"CUDA_VISIBLE_DEVICES={WGPU} python {T}/wh.py 2>&1 | grep -v Warning | tail -120", timeout=3600)
if "onizleme" in GOREV:
    # Tek oturumda çok istek: model bir kez yüklenir (--request-sequence)
    sh(f"wget -q -O {T}/istek.json {RAW}/onizleme/istek.json && wget -q -O {T}/ref_en.wav {RAW}/ses_deneme2/refs/en_erkek_Easton.wav")
    IST = json.load(open(f"{T}/istek.json", encoding="utf-8"))["istekler"]
    seq = []
    for r in IST:
        seq.append({"id": r["id"], "text": r["text"], "seed": r["seed"], "max_tokens": r["max_tokens"],
                    "voice_ref": f"{T}/ref.wav" if r["voice_ref"] == "REF_TR" else f"{T}/ref_en.wav",
                    "options": {"reference_text": r["reference_text"]}})
    json.dump({"requests": seq}, open(f"{T}/seq.json", "w", encoding="utf-8"), ensure_ascii=False)
    os.makedirs(f"{W}/ses", exist_ok=True)
    t0 = time.time()
    sh(f"CUDA_VISIBLE_DEVICES=0 {CLI} --task clon --family fish_drama3 --backend cuda --model {GG} --threads 4 "
       f"--session-option fish_drama3.cpu_expert_layers=20 --session-option fish_drama3.context_length=2048 "
       f"--request-sequence {T}/seq.json --out-dir {W}/ses --batch-manifest-out {W}/manifest.json --metrics 2>&1 | tail -60", timeout=7200)
    LOG.write(f"### toplu üretim {round(time.time()-t0)} sn, {len(glob.glob(W + '/ses/*.wav'))} dosya\n")
    if not glob.glob(f"{W}/ses/*.wav"):
        LOG.write("### toplu üretim olmadı, tek tek deneniyor\n")
        ORT = "--task tts " + TABAN + " --session-option fish_drama3.cpu_expert_layers=20"
        for r in IST:
            ref = f"{T}/ref.wav" if r["voice_ref"] == "REF_TR" else f"{T}/ref_en.wav"
            rt = r["reference_text"]
            uret(r["id"], r["text"], f'--task clon --voice-ref {ref} --request-option reference_text="{rt}"')
for f in sorted(glob.glob(f"{W}/ses/*.wav")): sh(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}")
sh(f"ls -la {W}/ses")
LOG.write("BİTTİ\n")
