# Türkçe anlatım metnini seslendirmeden önce okunuşa çevirir (sayılar, seviye kodları, kısaltmalar, İngilizce adlar).
import re, json, os
BIR = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
ON = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
def sayi(n):
    n = int(n)
    if n == 0: return "sıfır"
    p = []
    for b, ad in [(10**9, "milyar"), (10**6, "milyon"), (1000, "bin")]:
        if n >= b:
            k, n = divmod(n, b)
            p.append(ad if (b == 1000 and k == 1) else f"{sayi(k)} {ad}")
    if n >= 100:
        k, n = divmod(n, 100); p.append("yüz" if k == 1 else f"{BIR[k]} yüz")
    if n >= 10: p.append(ON[n // 10]); n %= 10
    if n: p.append(BIR[n])
    return " ".join(p)
SIRA = {"bir": "birinci", "iki": "ikinci", "üç": "üçüncü", "dört": "dördüncü", "beş": "beşinci", "altı": "altıncı",
        "yedi": "yedinci", "sekiz": "sekizinci", "dokuz": "dokuzuncu", "on": "onuncu", "yirmi": "yirminci",
        "otuz": "otuzuncu", "kırk": "kırkıncı", "elli": "ellinci", "altmış": "altmışıncı", "yetmiş": "yetmişinci",
        "seksen": "sekseninci", "doksan": "doksanıncı", "yüz": "yüzüncü", "bin": "bininci", "milyon": "milyonuncu"}
def sira(n):
    s = sayi(n).split(); s[-1] = SIRA[s[-1]]; return " ".join(s)
SOZLUK = json.load(open(os.path.join(os.path.dirname(__file__), "sozluk.json"), encoding="utf-8"))
def okunus(m):
    for k, v in sorted(SOZLUK.items(), key=lambda x: -len(x[0])):
        m = re.sub(rf"(?<![\wÇĞİÖŞÜçğıöşü]){re.escape(k)}(?:['’](?=\w))?", v, m)
    m = re.sub(r"\b(\d+)\.(?=\s+[a-zçğıöşü])", lambda x: sira(x.group(1)), m)      # 13. ders -> on üçüncü ders
    m = re.sub(r"\b(\d+)['’](?=\w)", lambda x: sayi(x.group(1)), m)                  # 1990'da -> bin dokuz yüz doksanda
    m = re.sub(r"\b\d+\b", lambda x: sayi(x.group(0)), m)
    return re.sub(r"\s+", " ", m).strip()
