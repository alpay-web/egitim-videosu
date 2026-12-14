# YouTube derlemesi: Drama 3 seslerinden dersleri (ders + günlük tekrar) kurs sırasıyla birleştirir,
# en fazla 3 saatlik videolar yapar (kapak + o an çalan dersin adı) ve bölüm zaman damgalarını yazar.
# Kullanım: python derle.py <ses_dizini(flac)> <cikti_dizini> <ilk_video_no> <video_sayisi>
import gzip, hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

KOK = Path(__file__).resolve().parent.parent
# Ders olay listeleri yerelde (icerik.py + motor.py) üretilip plan.json.gz'ye yazıldı; burada kaynak verilere gerek yok.
PLAN = json.load(gzip.open(Path(__file__).with_name("plan.json.gz"), "rt", encoding="utf-8"))

SES, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
ILK, ADET = int(sys.argv[3]), int(sys.argv[4])
AYAR = json.load(open(KOK / "uretim" / "ayar.json", encoding="utf-8"))
SR = 24000; HEDEF_RMS = 10 ** (-20 / 20); SINIR = 3 * 3600
EN_TEMPO, EN_MIN = AYAR["en_tempo"], AYAR["en_tempo_min"]
SESMAP = AYAR["ses_haritasi"]
DERS = PLAN
BIRIMLER = [(sn, g) for sn in AYAR["sira"] for g in (False, True)]   # ders, sonra günlük tekrarı


def kimlik(v, c):
    return f"{v.lower()}_{hashlib.sha1(f'{v}|{c}'.encode()).hexdigest()[:12]}"


def oku(yol, tempo=1.0):
    af = ["-af", f"atempo={tempo}"] if abs(tempo - 1) > 1e-3 else []
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(yol), *af, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def kirp(x, esik=0.012, bas=0.06, son=0.10):
    nz = np.nonzero(np.abs(x) > esik)[0]
    if not len(nz): return x
    x = x[max(0, nz[0] - int(bas * SR)): nz[-1] + int(son * SR)]
    f = min(len(x) // 4, int(0.012 * SR))
    if f: x = x.copy(); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    return x


def esitle(x):
    blok = int(0.05 * SR); n = len(x) // blok
    if n == 0: return x
    e = np.sqrt((x[:n * blok].reshape(n, blok) ** 2).mean(1)); aktif = e[e > e.max() * 0.1]
    rms = np.sqrt((aktif ** 2).mean()) if len(aktif) else 1e-4
    y = x * min(4.0, HEDEF_RMS / (rms + 1e-9)); tepe = np.abs(y).max()
    return y / tepe * 0.95 if tepe > 0.95 else y


def bip():
    t = np.arange(int(0.32 * SR)) / SR
    return (0.22 * np.sin(2 * np.pi * 880 * t) * np.minimum(1, np.minimum(t, t[::-1]) / 0.03)).astype(np.float32)


def sessiz(s): return np.zeros(int(round(s * SR)), np.float32)


EKSIK = set(); CACHE = {}


YOK = {}   # önbellekteki eksik klipler: her kullanımda yeniden EKSIK'e yazılır (önbellek eksikliği gizlemesin)


def klip(v, c, tempo=1.0):
    k = (v, c, tempo)
    if k in YOK: EKSIK.add(YOK[k])
    if k not in CACHE:
        f = SES / f"{kimlik(v, c)}.flac"
        if not f.exists():
            EKSIK.add(f.name); YOK[k] = f.name; CACHE[k] = sessiz(0.5)
        else:
            CACHE[k] = esitle(kirp(oku(f, tempo)))
    return CACHE[k]


def birim_sesi(sn, gunluk):
    ev = DERS[sn]["gunluk" if gunluk else "ders"]
    if ev is None: return None
    p, son = [], 0.0
    for x in ev:
        if x[0] == "T":
            cs = x[1]
            for j, c in enumerate(cs):
                a = klip("TR", c); p.append(a); son = len(a) / SR
                if j < len(cs) - 1: p.append(sessiz(0.35))
        elif x[0] == "E":
            a = klip(SESMAP[x[2]], x[1], max(EN_MIN, x[3] * EN_TEMPO)); p.append(a); son = len(a) / SR
        elif x[0] == "S": p.append(sessiz(x[1]))
        elif x[0] == "R": p.append(sessiz(min(12.0, x[1] * son + x[2])))
        elif x[0] == "B": p.append(bip())
    return np.concatenate(p + [sessiz(1.5)])


# Görsel
W, H = 1920, 1080
FONT = "/usr/share/fonts/truetype/dejavu/"
for aday in ["/usr/share/fonts/opentype/inter/", "/usr/share/fonts/truetype/inter/"]:
    if Path(aday + "Inter-Regular.otf").exists(): FONT = aday
def font(ad, b):
    yol = {"/usr/share/fonts/truetype/dejavu/": {"r": "DejaVuSans.ttf", "b": "DejaVuSans-Bold.ttf"}}.get(FONT, {"r": "Inter-Regular.otf", "b": "InterDisplay-Bold.otf"})[ad]
    return ImageFont.truetype(FONT + yol, b)
F_UST, F_BAS, F_ALT = font("r", 40), font("b", 84), font("r", 48)


def kare(sn, gunluk, yol, video_no):
    d = DERS[sn]; im = Image.new("RGB", (W, H), "#13294B"); dr = ImageDraw.Draw(im)
    dr.rectangle([0, H - 14, W, H], fill="#F2B134")
    iz = "Genel İngilizce" if sn[0] == "G" else "Sınav ve İş İngilizcesi"
    dr.text((140, 150), f"İngilizce Sesli Kurs · Bölüm {video_no} · {iz}", font=F_UST, fill="#AFC3E0")
    baslik = f"{sn} · {d['baslik']}"
    satir, s = [], ""
    for k in baslik.split():
        if dr.textlength(s + " " + k, font=F_BAS) > W - 280 and s: satir.append(s); s = k
        else: s = (s + " " + k).strip()
    satir.append(s)
    for i, st in enumerate(satir[:3]): dr.text((140, 230 + i * 100), st, font=F_BAS, fill="#FFFFFF")
    alt = ("Günlük tekrar" if gunluk else "Ders") + (f" · {d.get('seviye', '')}" if d.get("seviye") else "")
    dr.rounded_rectangle([140, 760, 140 + dr.textlength(alt, font=F_ALT) + 80, 860], radius=20, fill="#1E3D6B")
    dr.text((180, 785), alt, font=F_ALT, fill="#F2B134")
    im.save(yol)


def zaman(t):
    t = int(t); return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}"


# Birimlerin süreleri önbellekte tutulur; video sınırları sırayla belirlenir.
SUREF = OUT / "sureler.json"
SURE = json.load(open(SUREF)) if SUREF.exists() else {}
_AYAR_IZI = f"en_tempo={EN_TEMPO};en_min={EN_MIN}"
if SURE.get("_ayar") != _AYAR_IZI: SURE = {"_ayar": _AYAR_IZI}   # ayar değiştiyse süreler yeniden ölçülür
def sure(b):
    k = f"{b[0]}{'_g' if b[1] else ''}"
    if k not in SURE:
        once = len(EKSIK); x = birim_sesi(*b)
        if x is not None and len(EKSIK) > once: return len(x) / SR   # eksik sesli süre önbelleğe yazılmaz
        SURE[k] = None if x is None else len(x) / SR
        json.dump(SURE, open(SUREF, "w"))
    return SURE[k]

def tam_mi(b):  # birimin bütün sesleri üretilmiş mi (süre önbellekten gelse bile kontrol et)
    EKSIK.clear(); x = birim_sesi(*b); return x is None or not EKSIK

videolar, cur, top = [], [], 0.0
for b in BIRIMLER:
    if len(videolar) >= ILK - 1 + ADET: break
    s = sure(b)
    if s is None: continue
    if cur and top + s > SINIR: videolar.append(cur); cur, top = [], 0.0
    if len(videolar) >= ILK - 1 and not tam_mi(b):
        print("sesi eksik birim:", b, "— bu bölüm henüz derlenmez"); cur = []; break
    cur.append(b); top += s
else:
    if cur: videolar.append(cur)

import os
if os.environ.get("KURU"):   # yalnızca bölüm planını göster
    for i, v in enumerate(videolar, 1):
        if i >= ILK: print("bölüm", i, v[0], "→", v[-1], len(v), "birim")
    sys.exit(0)
EKSIK.clear()
for vn in range(ILK, min(ILK + ADET, len(videolar) + 1)):
    EKSIK.clear()
    birim = videolar[vn - 1]; parcalar, liste, bolum, t = [], [], [], 0.0
    for i, b in enumerate(birim):
        x = birim_sesi(*b); p = OUT / f"_k{vn}_{i}.png"; kare(b[0], b[1], p, vn)
        liste += [f"file '{p}'", f"duration {len(x) / SR:.3f}"]
        bolum.append(f"{zaman(t)} {b[0]} · {DERS[b[0]]['baslik']}" + (" (günlük tekrar)" if b[1] else ""))
        parcalar.append(x); t += len(x) / SR; del x
    if EKSIK:
        print(f"Bölüm {vn}: {len(EKSIK)} eksik ses — derlenmedi"); break
    liste.append(liste[-2])
    ad = f"Ingilizce_Sesli_Kurs_Bolum_{vn:02d}"
    wav = OUT / f"_{ad}.wav"; sf.write(wav, np.concatenate(parcalar), SR, subtype="PCM_16")
    del parcalar; CACHE.clear()          # ffmpeg için belleği boşalt
    (OUT / f"_{ad}.txt").write_text("\n".join(liste) + "\n")
    m4a = OUT / f"_{ad}.m4a"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-af", "highpass=f=60,loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "48000", "-c:a", "aac", "-b:a", "128k", str(m4a)], check=True)
    wav.unlink()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(OUT / f"_{ad}.txt"), "-i", str(m4a),
                    "-map", "0:v", "-map", "1:a", "-vf", "fps=2,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                    "-tune", "stillimage", "-crf", "26", "-c:a", "copy", "-movflags", "+faststart", "-shortest",
                    str(OUT / f"{ad}.mp4")], check=True)
    m4a.unlink()
    ilk, son = birim[0][0], birim[-1][0]
    aciklama = [f"İngilizce Sesli Kurs · Bölüm {vn} ({ilk}–{son})",
                "Başlangıçtan ileri seviyeye; YDS, IELTS ve iş İngilizcesi. Dinleyin, duraklamalarda tekrar edin.", "",
                "Bölümler:"] + bolum
    (OUT / f"{ad}_youtube.txt").write_text("\n".join(aciklama) + "\n", encoding="utf-8")
    for f in OUT.glob(f"_k{vn}_*.png"): f.unlink()
    (OUT / f"_{ad}.txt").unlink()
    print(ad, zaman(t), len(birim), "birim", flush=True)
print("eksik ses:", len(EKSIK), sorted(EKSIK)[:20])
json.dump(sorted(EKSIK), open(OUT / "eksik.json", "w"))
