# -*- coding: utf-8 -*-
"""Yeni ses adayları: aynı Türkçe ve İngilizce cümleleri farklı açık lisanslı modellerle üretir.
Kullanım: python uret2.py MOTOR CIKTI"""
import json, sys, time
from pathlib import Path
import numpy as np, soundfile as sf

BURA = Path(__file__).resolve().parent
M = json.load(open(BURA / "metin.json", encoding="utf-8"))
REF_TR = "Merhaba, ben bu kursun anlatıcısıyım. Her gün biraz pratik yaparak İngilizcenizi adım adım geliştireceğiz. Acele etmeyin; dinleyin, tekrar edin ve kendinize güvenin."
REF_EN = "Hello, and welcome. In this lesson we will listen to a short story, learn some useful new words, and practise speaking together."


def kaydet(d, ad, x, sr):
    d.mkdir(parents=True, exist_ok=True); sf.write(d / f"{ad}.wav", np.asarray(x, np.float32).reshape(-1), sr)


def yazgi(cikti):
    from yazgi_tts import YazgiTTS, RATE
    t = YazgiTTS()
    for v in ["male-01", "male-03", "female-03", "female-04"]:
        for i, s in enumerate(M["tr"], 1):
            kaydet(cikti / f"yazgi_{v}", f"tr{i:02d}", t.say(s, voice=v), RATE)


def trendyol(cikti):
    from turkish_tts import TurkishTTS
    t = TurkishTTS(device="cpu", optimize=False)
    for i, s in enumerate(M["tr"], 1):
        pcm = t.synthesize(s)
        kaydet(cikti / "trendyol", f"tr{i:02d}", np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, t.sample_rate)


def phonon(cikti):
    import ptts
    t = ptts.TTS("hf://gradium/phonon-31m-en", lang="en", quant="q8")
    for v in ["Maeve", "Imogen", "Hugh", "Edwin", "Harper", "Everly", "Easton", "Miles"]:
        d = cikti / f"phonon_{v}"; d.mkdir(parents=True, exist_ok=True)
        for i, s in enumerate(M["en"], 1):
            t.save(str(d / f"en{i:02d}.wav"), s, voice=v)


def qwen3(cikti):
    import torch
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(4)
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice", device_map="cpu", dtype=torch.float32)
    for v in ["Ryan", "Aiden"]:
        for i, s in enumerate(M["en"], 1):
            w, sr = m.generate_custom_voice(text=s, language="English", speaker=v, instruct="Clear, calm and friendly, like a language teacher.")
            kaydet(cikti / f"qwen3_{v}", f"en{i:02d}", w[0], sr)


def voxcpm(cikti, dil):
    import torch
    from voxcpm import VoxCPM
    torch.set_num_threads(4)
    m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    sr = m.tts_model.sample_rate
    if dil == "tr":
        sesler = {"kadin": ("(A warm, clear, professional female narrator in her thirties, calm and friendly)", REF_TR),
                  "erkek": ("(A deep, warm, professional male narrator in his forties, calm and confident)", REF_TR)}
    else:
        sesler = {"uk_kadin": ("(A young British woman with a clear, warm, educated southern English accent)", REF_EN),
                  "us_erkek": ("(A friendly American man in his thirties with a clear, natural voice)", REF_EN)}
    for ad, (tarif, ref) in sesler.items():
        d = cikti / f"voxcpm2_{ad}"; d.mkdir(parents=True, exist_ok=True)
        r = m.generate(text=tarif + ref, cfg_value=2.0, inference_timesteps=10)
        sf.write(d / "referans.wav", r, sr)
        for i, s in enumerate(M[dil], 1):
            try:
                w = m.generate(text=s, prompt_wav_path=str(d / "referans.wav"), prompt_text=ref,
                               reference_wav_path=str(d / "referans.wav"), cfg_value=2.0, inference_timesteps=10)
            except TypeError:
                w = m.generate(text=s, prompt_wav_path=str(d / "referans.wav"), prompt_text=ref, cfg_value=2.0, inference_timesteps=10)
            sf.write(d / f"{dil}{i:02d}.wav", w, sr)
            print(ad, i, flush=True)


if __name__ == "__main__":
    ad, cikti = sys.argv[1], Path(sys.argv[2]); t0 = time.time()
    {"yazgi": yazgi, "trendyol": trendyol, "phonon": phonon, "qwen3": qwen3,
     "voxcpm_tr": lambda c: voxcpm(c, "tr"), "voxcpm_en": lambda c: voxcpm(c, "en")}[ad](cikti)
    print(ad, "bitti", round(time.time() - t0), "sn")
