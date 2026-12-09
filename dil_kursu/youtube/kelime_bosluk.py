# İngilizce kliplerde kelime aralarına kısa sessizlik ekler (Whisper kelime zamanları ile).
import numpy as np
def bosluk_ekle(x, sr, kelimeler, ek=0.08):
    """kelimeler: [(bas_sn, bit_sn), ...] (klibin kendi zamanında). Her iki kelime arasına 'ek' sn sessizlik koyar.
    Kesim noktası: önceki kelimenin bitişi ile sonrakinin başlangıcının ortası (örtüşürse sonrakinin başı)."""
    if len(kelimeler) < 2 or ek <= 0: return x
    kes = []
    for (a0, a1), (b0, b1) in zip(kelimeler, kelimeler[1:]):
        t = (a1 + b0) / 2 if b0 >= a1 else b0
        i = int(t * sr)
        if 0 < i < len(x): kes.append(i)
    p, son = [], 0
    for k in sorted(set(kes)):
        # tık sesi olmasın: kesimin iki yanına 5 ms yumuşatma
        f = int(0.005 * sr); a = x[son:k].copy()
        if len(a) > f: a[-f:] *= np.linspace(1, 0, f)
        p += [a, np.zeros(int(ek * sr), np.float32)]; son = k
    b = x[son:].copy(); f = int(0.005 * sr)
    if len(b) > f: b[:f] *= np.linspace(0, 1, f)
    p.append(b)
    return np.concatenate(p)
