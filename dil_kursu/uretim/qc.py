# Üretilen sesleri Whisper ile denetler: parça N, dilim i/n. Çıktı: qc_<N>_<i>.json
import json, glob, os, sys, re, difflib, tarfile
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "telaffuz")); import normal
from faster_whisper import WhisperModel
N, I, K, D = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
IST = {r["id"]: r for f in glob.glob(os.path.join(os.path.dirname(__file__), "parca_*.json")) for r in json.load(open(f, encoding="utf-8"))["istekler"]}
dosyalar = sorted(glob.glob(f"{D}/*.flac"))[I::K]
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
def kanon(s, dil):
    s = normal.okunus(s) if dil == "tr" else s
    if dil == "tr": s = s.replace("I", "ı").replace("İ", "i")   # Türkçe küçük harf
    s = s.lower()
    s = s.replace("â", "a").replace("î", "i").replace("û", "u").replace("’", "'")
    return re.sub(r"[^a-zçğıöşü0-9' ]", " ", s).split()
out = []
for f in dosyalar:
    iid = os.path.basename(f)[:-5]; r = IST.get(iid)
    if not r: continue
    x, sr = sf.read(f, dtype="float32")
    if x.ndim > 1: x = x.mean(1)
    sure = len(x) / sr
    dil = "tr" if r["v"] == "TR" else "en"
    seg, _ = m.transcribe(resample_poly(x, 16000, sr).astype("float32"), language=dil, beam_size=3, vad_filter=False)
    y = " ".join(s.text.strip() for s in seg)
    ka, kb = kanon(r["o"], dil), kanon(y, dil)
    p = difflib.SequenceMatcher(None, ka, kb).ratio()
    if len(ka) == 1: p = max(p, difflib.SequenceMatcher(None, ka[0], "".join(kb)).ratio())  # tek kelime: harf benzerliği
    out.append({"id": iid, "puan": round(p, 3), "sure": round(sure, 2), "krk": len(r["text"]), "whisper": y})
json.dump(out, open(f"qc_{N:02d}_{I}.json", "w", encoding="utf-8"), ensure_ascii=False)
print(len(out), "dosya; düşük puan:", sum(1 for o in out if o["puan"] < 0.8))
