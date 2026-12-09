# Kaggle üretim çekirdeği: kursun tüm cümlelerini Fish Drama 3 ile seslendirir (parça parça).
# Türkçe = kadın referans kopyası (Ses 2), İngilizce erkek = Easton kopyası, İngilizce kadın = Maeve kopyası.
import subprocess, os, json, time, sys, glob, tarfile
W = "/kaggle/working"; T = "/tmp/d3"; os.makedirs(T, exist_ok=True)
BASLA = time.time(); SINIR = 9.3 * 3600          # oturumu 12 saat sınırının epey altında bitir
class _Ikili:  # günlüğü hem dosyaya hem stdout'a yaz (kaggle kernels logs ile izlenebilsin)
    def __init__(self, f): self.f = f
    def write(self, s):
        self.f.write(s)
        if "###" in s or "CLI =" in s or "BİTTİ" in s or "DERLEME" in s: print(s.strip(), flush=True)
LOG = _Ikili(open(f"{W}/log.txt", "a", buffering=1))
def sh(cmd, timeout=None, kuyruk=8000):
    LOG.write(f"\n$ {cmd}\n"); t0 = time.time()
    p = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=timeout)
    LOG.write(p.stdout[-kuyruk:] + f"\n[çıkış {p.returncode}, {time.time()-t0:.0f} sn]\n"); return p.returncode, p.stdout
REPO = "https://raw.githubusercontent.com/alpay-web/egitim-videosu/dil-kursu-pilot/dil_kursu"
REL = "https://github.com/alpay-web/egitim-videosu/releases/download"
sh("nvidia-smi -L; free -g; nproc; df -h /tmp /kaggle/working")
_P = subprocess.run(f"wget -q -O - {REPO}/uretim/parca.txt", shell=True, capture_output=True, text=True).stdout.split()
BENCH = _P[0] == "bench"
NOLAR = [2] if BENCH else [int(x) for x in _P if x.isdigit()]
for x in _P:  # "sure=6.9": kalan kotaya göre oturum süresi (saat)
    if x.startswith("sure="): SINIR = float(x[5:]) * 3600
NO = NOLAR[0]
LOG.write(f"### parça {NO}\n### parçalar {NOLAR}\n")
sh(f"cd {T} && wget -q -O ref_tr.wav {REPO}/ses_deneme2/ref_tr_kadin.wav && wget -q -O ref_E.wav {REPO}/ses_deneme2/refs/en_erkek_Easton.wav "
   f"&& wget -q -O ref_M.wav {REPO}/ses_deneme2/refs/en_kadin_Maeve.wav && wget -q -O ayar.json {REPO}/uretim/ayar.json && "
   + " && ".join(f"wget -q -O parca_{n:02d}.json {REPO}/uretim/parca_{n:02d}.json" for n in NOLAR) + " && ls -la")
AYAR = json.load(open(f"{T}/ayar.json", encoding="utf-8")); IST = [r for n in NOLAR for r in json.load(open(f"{T}/parca_{n:02d}.json", encoding="utf-8"))["istekler"]]
# 1) audio.cpp: önceki oturumda derlenmiş ikiliyi kullan, yoksa derle
A = f"{T}/audio.cpp"; EL = f"{A}/build/el"
def cli_bul():
    for p in glob.glob(f"{A}/build*/**/audiocpp_cli", recursive=True):
        if os.path.isfile(p) and os.access(p, os.X_OK): return p
    return ""
sh(f"mkdir -p {A} && cd {A} && wget -q {REL}/audiocpp-bin/audiocpp_el.tar.gz && tar xzf audiocpp_el.tar.gz && rm audiocpp_el.tar.gz; ls {EL} | head", timeout=900)
CLI = cli_bul()
if CLI:
    rc, _ = sh(f"{CLI} --help 2>&1 | head -5")
    if rc != 0: CLI = ""
if not CLI:
    sh(f"rm -rf {A}; cd {T} && git clone -q --depth 1 --branch docs/drama3-chunk-tuning https://github.com/JarodMica/audio.cpp && cd audio.cpp && git -c submodule.external/audio.cpp-server-frontends.url=https://github.com/0xShug0/audio.cpp-server-frontends.git submodule update --init --recursive --depth 1 2>&1 | tail -3", timeout=1200)
    _, bul = sh("ldconfig -p | grep -i libcuda; find / -xdev -name 'libcuda.so*' 2>/dev/null | head -20")
    ad = [l.split("=>")[-1].strip() for l in bul.splitlines() if "libcuda.so" in l and "=>" in l] + [l.strip() for l in bul.splitlines() if l.startswith("/") and "libcuda.so" in l]
    ad = sorted([p for p in ad if os.path.exists(p)], key=lambda p: "stubs" in p); EK = ""
    if ad:
        os.makedirs(f"{T}/culib", exist_ok=True); stub = f"{T}/culib/libcuda.so"
        if not os.path.exists(stub): os.symlink(os.path.realpath(ad[0]), stub)
        EK = f"-DCUDA_cuda_driver_LIBRARY={stub} -DCMAKE_EXE_LINKER_FLAGS=-L{T}/culib -DCMAKE_SHARED_LINKER_FLAGS=-L{T}/culib"
    sh(f"cd {A} && cmake -S . -B build/el -DCMAKE_BUILD_TYPE=Release -DENGINE_ENABLE_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=75 {EK} -DAUDIOCPP_MODEL_SET=custom -DAUDIOCPP_MODELS=fish_drama3 2>&1 | tail -5 && cmake --build build/el --target audiocpp_cli -j $(nproc) 2>&1 | tail -10", timeout=5400)
    CLI = cli_bul()
    if CLI:  # sonraki oturumlar için derlenmiş ikiliyi sakla (nesne dosyaları hariç)
        sh(f"cd {A} && tar czf {W}/audiocpp_el.tar.gz --exclude='*.o' --exclude='CMakeFiles' build/el && ls -la {W}/audiocpp_el.tar.gz")
LOG.write(f"CLI = {CLI}\n")
if not CLI: LOG.write("DERLEME BAŞARISIZ\n"); sys.exit(0)
# 2) model
sh("pip -q install -U huggingface_hub hf_transfer 2>&1 | tail -1")
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"
from huggingface_hub import hf_hub_download
from huggingface_hub import list_repo_files, snapshot_download
SEC = "drama-3-backbone-8bit-experts-Q3_K_S.gguf"
haric = [f for f in list_repo_files("Jmica/Drama-3-GGUF") if "backbone" in f and f != SEC]
snapshot_download("Jmica/Drama-3-GGUF", local_dir=f"{T}/model", ignore_patterns=haric)
GG = f"{T}/model/{SEC}"
sh(f"ls -la {T}/model; free -g")
# 3) iki GPU'ya böl, alt partiler halinde üret (oturum kesilirse emek kaybolmasın)
REF = {"TR": f"{T}/ref_tr.wav", "E": f"{T}/ref_E.wav", "M": f"{T}/ref_M.wav"}
def istek(r):
    return {"id": r["id"], "text": r["text"], "seed": 123, "max_tokens": r["max_tokens"], "voice_ref": REF[r["v"]],
            "options": {"reference_text": AYAR["ref_metin"][r["v"]]}}
ALT = 250
if BENCH:  # hız ölçümü: aynı 24 istek, farklı ayarlar
    ornek = IST[:24]; os.makedirs(f"{W}/bench", exist_ok=True)
    TEMEL = f"{CLI} --task clon --family fish_drama3 --backend cuda --model {GG} --threads 4 --session-option fish_drama3.context_length=2048"
    AYARLAR = {
        "A_cpu20": "--session-option fish_drama3.cpu_expert_layers=20",
        "B_cpu20_perf": "--session-option fish_drama3.cpu_expert_layers=20 --session-option fish_drama3.perf_mode=cuda_perf",
        "C_disk32_perf": "--session-option fish_drama3.cpu_expert_layers=0 --session-option fish_drama3.disk_experts=true --session-option fish_drama3.expert_cache_size=32 --session-option fish_drama3.disk_expert_read_threads=4 --session-option fish_drama3.perf_mode=cuda_perf",
        "D_disk16_perf": "--session-option fish_drama3.cpu_expert_layers=0 --session-option fish_drama3.disk_experts=true --session-option fish_drama3.expert_cache_size=16 --session-option fish_drama3.disk_expert_read_threads=4 --session-option fish_drama3.perf_mode=cuda_perf",
        "E_cpu24_perf": "--session-option fish_drama3.cpu_expert_layers=24 --session-option fish_drama3.perf_mode=cuda_perf",
    }
    json.dump({"requests": [istek(r) for r in ornek]}, open(f"{T}/bench.json", "w", encoding="utf-8"), ensure_ascii=False)
    sonuc = {}
    for ad, ek in AYARLAR.items():
        c = f"{W}/bench/{ad}"; os.makedirs(c, exist_ok=True); t0 = time.time()
        rc, out = sh(f"CUDA_VISIBLE_DEVICES=0 {TEMEL} {ek} --request-sequence {T}/bench.json --out-dir {c} 2>&1 | grep -v 'CUDA graphs' | tail -15", timeout=2400)
        n = len(glob.glob(f"{c}/*.wav")); sonuc[ad] = {"sn": round(time.time() - t0), "ses": n}
        LOG.write(f"### BENCH {ad}: {n}/24 ses, {time.time()-t0:.0f} sn\n")
        subprocess.run(f"rm -rf {c}/*/", shell=True)
    # iki GPU aynı anda (en iyi disk ayarıyla)
    en = min((v["sn"], k) for k, v in sonuc.items() if v["ses"] == 24)[1] if any(v["ses"] == 24 for v in sonuc.values()) else "A_cpu20"
    t0 = time.time(); ps = []
    for g in (0, 1):
        c = f"{W}/bench/F_iki_{g}"; os.makedirs(c, exist_ok=True)
        ps.append(subprocess.Popen(f"CUDA_VISIBLE_DEVICES={g} {TEMEL.replace('--threads 4', '--threads 2')} {AYARLAR[en]} --request-sequence {T}/bench.json --out-dir {c} > {T}/f{g}.log 2>&1", shell=True))
    for p in ps: p.wait()
    n = sum(len(glob.glob(f"{W}/bench/F_iki_{g}/*.wav")) for g in (0, 1))
    LOG.write(f"### BENCH F_iki_GPU ({en}): {n}/48 ses, {time.time()-t0:.0f} sn\n")
    sh(f"tail -5 {T}/f0.log {T}/f1.log; free -g")
    LOG.write("BİTTİ\n"); sys.exit(0)
yarim = [IST, []]   # ölçüm: iki süreç aynı anda çok yavaşlıyor (bellek/disk), tek süreç daha verimli
def komut(g, dosya, cikis):
    return (f"CUDA_VISIBLE_DEVICES={g} {CLI} --task clon --family fish_drama3 --backend cuda --model {GG} --threads 4 "
            f"--session-option fish_drama3.cpu_expert_layers=0 --session-option fish_drama3.disk_experts=true "
            f"--session-option fish_drama3.expert_cache_size=16 --session-option fish_drama3.disk_expert_read_threads=4 "
            f"--session-option fish_drama3.perf_mode=cuda_perf --session-option fish_drama3.context_length=2048 "
            f"--request-sequence {dosya} --out-dir {cikis} --metrics")
os.makedirs(f"{W}/paket", exist_ok=True)
sira = [0, 0]; calisan = {}; uretilen = 0; hata = [0, 0]
def baslat(g):
    k = sira[g]; parti = yarim[g][k * ALT:(k + 1) * ALT]
    if not parti or time.time() - BASLA > SINIR: return False
    d = f"{T}/seq_{g}_{k}.json"; c = f"{T}/out_{g}_{k}"; os.makedirs(c, exist_ok=True)
    json.dump({"requests": [istek(r) for r in parti]}, open(d, "w", encoding="utf-8"), ensure_ascii=False)
    lg = open(f"{T}/cli_{g}_{k}.log", "w")
    calisan[g] = (subprocess.Popen(komut(g, d, c), shell=True, stdout=lg, stderr=subprocess.STDOUT), c, k, time.time(), len(parti))
    sira[g] += 1; return True
def paketle(g, c, k):
    global uretilen
    wavlar = sorted(glob.glob(f"{c}/*.wav"))
    for w in wavlar:  # FLAC'a çevir: yarı boyut, kayıpsız
        subprocess.run(f"ffmpeg -v error -y -i {w} -c:a flac -compression_level 5 {w[:-4]}.flac && rm {w}", shell=True)
    with tarfile.open(f"{W}/paket/p{NO:02d}_g{g}_{k:03d}.tar", "w") as tf:
        for f in glob.glob(f"{c}/*.flac"): tf.add(f, arcname=os.path.basename(f))
    uretilen += len(wavlar)
    subprocess.run(f"rm -rf {c}", shell=True)
baslat(0)
while calisan:
    time.sleep(20)
    for g in list(calisan):
        p, c, k, t0, n = calisan[g]
        if p.poll() is None: continue
        sure = time.time() - t0; m = len(glob.glob(f"{c}/*.wav"))
        LOG.write(f"### GPU{g} alt parti {k}: {m}/{n} ses, {sure:.0f} sn, çıkış {p.returncode}\n")
        if m < n: sh(f"tail -30 {T}/cli_{g}_{k}.log")
        paketle(g, c, k); del calisan[g]
        if m == 0:   # bu GPU hiç üretemedi: durdur, kalan işini (varsa) çalışan diğer GPU'ya ver
            hata[g] += 1
            if hata[g] >= 2:
                diger = 1 - g; kalan = yarim[g][sira[g] * ALT:]; yarim[g] = []
                if diger in calisan:
                    yarim[diger] = yarim[diger] + kalan
                    LOG.write(f"### GPU{g} durduruldu, {len(kalan)} istek GPU{diger}'e aktarıldı\n")
                else:
                    LOG.write(f"### GPU{g} durduruldu, diğer GPU da çalışmıyor\n")
                continue
        else:
            hata[g] = 0
        baslat(g)
LOG.write(f"### toplam {uretilen}/{len(IST)} ses, {time.time()-BASLA:.0f} sn\n")
sh(f"ls -la {W}/paket | tail -5; du -sh {W}/paket")
LOG.write("BİTTİ\n")
