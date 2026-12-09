import glob, subprocess, numpy as np, soundfile as sf, sys, os
sys.path.insert(0, os.path.dirname(__file__)); from kelime_bosluk import bosluk_ekle
from faster_whisper import WhisperModel
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
SR = 24000
def oku(f):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-af", "atempo=0.85", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()
def bip():
    t = np.arange(int(0.32 * SR)) / SR
    return (0.22 * np.sin(2 * np.pi * 880 * t) * np.minimum(1, np.minimum(t, t[::-1]) / 0.03)).astype(np.float32)
D = os.path.join(os.path.dirname(__file__), "bosluk_deneme")
klip = []
for f in sorted(glob.glob(f"{D}/*.flac")):
    x = oku(f)
    from scipy.signal import resample_poly
    seg, _ = m.transcribe(resample_poly(x, 2, 3).astype(np.float32), language="en", word_timestamps=True)
    w = [(k.start, k.end) for s in seg for k in s.words]
    print(os.path.basename(f), len(w), "kelime")
    klip.append((x, w))
p = [np.zeros(int(0.4 * SR), np.float32)]
for ek in (0.0, 0.05, 0.08, 0.12):
    p += [bip(), np.zeros(int(0.6 * SR), np.float32)]
    for x, w in klip: p += [bosluk_ekle(x, SR, w, ek), np.zeros(int(0.8 * SR), np.float32)]
sf.write("bosluk_ornek.wav", np.concatenate(p), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "bosluk_ornek.wav", "-af", "loudnorm=I=-16", "-b:a", "160k", "Ingilizce_kelime_araligi_karsilastirma.mp3"], check=True)
