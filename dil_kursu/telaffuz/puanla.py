# Telaffuz adaylarını Whisper large-v3 ile puanlar (GitHub Actions, CPU)
import json, glob, os, sys, difflib, re
sys.path.insert(0, os.path.dirname(__file__)); import normal
from faster_whisper import WhisperModel
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
def yukle(f):  # av.open sürüm uyumsuzluğunu atlamak için sesi kendimiz okuyoruz
    x, sr = sf.read(f, dtype="float32")
    if x.ndim > 1: x = x.mean(1)
    return resample_poly(x, 16000, sr).astype("float32")
D = sys.argv[1]
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
TEST = json.load(open(os.path.join(os.path.dirname(__file__), "test.json"), encoding="utf-8")); out = []
def kanon(s):
    s = normal.okunus(s).lower().replace("â", "a").replace("î", "i").replace("û", "u")
    return re.sub(r"[^a-zçğıöşü ]", " ", s).split()
for k, x in enumerate(TEST, 1):
    for f in sorted(glob.glob(f"{D}/t{k:02d}_s*.wav")):
        seg, _ = m.transcribe(yukle(f), language="tr", beam_size=5)
        y = " ".join(s.text.strip() for s in seg)
        r = difflib.SequenceMatcher(None, kanon(x["orijinal"]), kanon(y)).ratio()
        out.append(dict(x, dosya=os.path.basename(f), whisper=y, puan=round(r, 3)))
        print(round(r, 2), x["anahtar"], x["aday"], "|", y, flush=True)
json.dump(out, open("telaffuz_sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
