# Önizleme: Drama 3 sesleriyle bir dersin ilk ~2 dakikasını birleştirir ve 1080p video yapar.
# Kullanım: python onizleme_video.py <istek.json> <ses_dizini> <cikti_adi>
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, "/home/claude/kurs")
import icerik, motor, birlestir as B

IST, SES, AD = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
OUT = Path("/home/claude/kurs/onizleme"); OUT.mkdir(exist_ok=True)
J = json.load(open(IST, encoding="utf-8"))
d = next(x for x in icerik.DERSLER if x["id"] == J["ders"])
ev = motor.plan(d, icerik.isinma_icin(d))[: J["olay_sayisi"]]
harita = {(r["voice_ref"], r["_orijinal"]): SES / f"{r['id']}.wav" for r in J["istekler"]}
SR = B.SR
EN_TEMPO = 0.85  # kullanıcı seçimi (7 Aralık): İngilizce %85 hız

def hizla(x, h):
    if abs(h - 1) < 1e-3: return x
    tmp_i, tmp_o = OUT / "_i.wav", OUT / "_o.wav"
    sf.write(tmp_i, x, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp_i), "-af", f"atempo={h}", str(tmp_o)], check=True)
    return sf.read(tmp_o, dtype="float32")[0]

cache, parca, t, son, bolum = {}, [], 0.0, 0.0, []
def ekle(a):
    global t, son
    parca.append(a); t += len(a) / SR; son = len(a) / SR
for x in ev:
    if x[0] == "BOLUM": bolum.append((t, x[1])); continue
    if x[0] == "T":
        cs = motor.cumlelere_bol(x[1])
        for j, c in enumerate(cs):
            if c not in cache: cache[c] = B.esitle(B.kirp(B.oku(harita[("REF_TR", c)])))
            ekle(cache[c])
            if j < len(cs) - 1: parca.append(B.sessiz(0.35)); t += 0.35
    elif x[0] == "E":
        k = (x[1], x[3])
        if k not in cache: cache[k] = B.esitle(B.kirp(hizla(B.oku(harita[("REF_EN", x[1])]), max(0.75, x[3] * EN_TEMPO))))
        ekle(cache[k])
    elif x[0] == "S": parca.append(B.sessiz(x[1])); t += x[1]
    elif x[0] == "R":
        s = min(12.0, x[1] * son + x[2]); parca.append(B.sessiz(s)); t += s
    elif x[0] == "B": ekle(B.bip())
ses = np.concatenate(parca + [B.sessiz(1.0)]); sure = len(ses) / SR
wav = OUT / f"{AD}.wav"; sf.write(wav, ses, SR)

# Görüntü: sabit kapak + ders adı + o anki bölüm
W, H = 1920, 1080
F = "/usr/share/fonts/opentype/inter/"
f_ust, f_bas, f_bol = (ImageFont.truetype(F + n, s) for n, s in [("Inter-Medium.otf", 40), ("InterDisplay-Bold.otf", 92), ("Inter-Regular.otf", 52)])
def kare(bolum_adi, yol):
    im = Image.new("RGB", (W, H), "#13294B"); dr = ImageDraw.Draw(im)
    dr.rectangle([0, H - 14, W, H], fill="#F2B134")
    dr.text((140, 150), f"İngilizce Sesli Kurs · {icerik.sira_no(d)} · {d.get('seviye', '')}", font=f_ust, fill="#AFC3E0")
    dr.text((140, 230), d["baslik"], font=f_bas, fill="#FFFFFF")
    dr.rounded_rectangle([140, 760, 140 + dr.textlength(bolum_adi, font=f_bol) + 80, 860], radius=20, fill="#1E3D6B")
    dr.text((180, 783), bolum_adi, font=f_bol, fill="#F2B134")
    im.save(yol)
liste = OUT / "_liste.txt"; sat = []
sinir = [b[0] for b in bolum[1:]] + [sure]
for i, ((bas, isim), bit) in enumerate(zip(bolum, sinir)):
    p = OUT / f"_k{i}.png"; kare(isim, p)
    sat += [f"file '{p}'", f"duration {bit - bas:.3f}"]
sat.append(f"file '{p}'")
liste.write_text("\n".join(sat) + "\n")
mp4 = OUT / f"{AD}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(liste), "-i", str(wav),
                "-vf", "fps=25,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "23",
                "-af", "highpass=f=60,loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-shortest", str(mp4)], check=True)
print(mp4, round(sure, 1), "sn", [b[1] for b in bolum])
