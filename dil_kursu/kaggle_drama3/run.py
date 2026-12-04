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
# 1) audio.cpp derle
rc, _ = sh(f"cd {T} && git clone -q --depth 1 https://github.com/0xShug0/audio.cpp && cd audio.cpp && ls && ls docs docs/models 2>/dev/null | head -80", timeout=600)
sh(f"cd {T}/audio.cpp && (grep -ril drama3 docs README.md | head; cat docs/models/*drama*.md 2>/dev/null | head -200)")
rc, _ = sh(f"cd {T}/audio.cpp && bash scripts/build_linux.sh --backend cuda --cuda-arch 75 --target audiocpp_cli -j $(nproc) 2>&1 | tail -40 || bash scripts/build_linux.sh --backend cuda --cuda-arch 75 --target audiocpp_cli 2>&1 | tail -40", timeout=5400)
CLI = (glob.glob(f"{T}/audio.cpp/build*/bin/audiocpp_cli") + glob.glob(f"{T}/audio.cpp/**/audiocpp_cli", recursive=True) + [""])[0]
LOG.write(f"CLI = {CLI}\n")
if CLI: sh(f"{CLI} --help 2>&1 | head -150")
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
denemeler = [("--backend cuda", "cuda")]
for i, s in enumerate(M["tr"], 1):
    for ek in ["--voice-ref " + T + "/ref.wav", ""]:
        ad = f"tr{i:02d}" + ("_ref" if ek else "_varsayilan")
        rc, out = sh(f'{CLI} --task tts --family fish_drama3 --model {T}/model --backend cuda --text "{s}" {ek} --out {W}/ses/{ad}.wav 2>&1 | tail -30', timeout=1800)
        if i == 1 and rc != 0 and not ek:
            pass
    if i >= 3 and not glob.glob(f"{W}/ses/*.wav"):
        break
sh(f"ls -la {W}/ses")
LOG.write("BİTTİ\n")
