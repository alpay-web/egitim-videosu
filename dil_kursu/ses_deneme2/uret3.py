# -*- coding: utf-8 -*-
"""İkinci tur Türkçe anlatıcı denemesi: bağlamı paragraf olarak okuyan büyük modeller.
Kullanım: python uret3.py MOTOR CIKTI REFERANS_WAV"""
import json, sys, time
from pathlib import Path
import numpy as np, soundfile as sf

BURA = Path(__file__).resolve().parent
M = json.load(open(BURA / "metin.json", encoding="utf-8"))
REF_TR = "Merhaba, ben bu kursun anlatıcısıyım. Her gün biraz pratik yaparak İngilizcenizi adım adım geliştireceğiz. Acele etmeyin; dinleyin, tekrar edin ve kendinize güvenin."
PARAGRAF = " ".join(M["tr"][:2]) + " " + M["tr"][4]


def zonos(cikti, ref):
    import torch, torchaudio
    from zonos.model import Zonos
    from zonos.conditioning import make_cond_dict
    torch.set_num_threads(4)
    m = Zonos.from_pretrained("Zyphra/ZONOS3-Mini", device="cpu")
    w, sr = torchaudio.load(ref); spk = m.make_speaker_embedding(w, sr)
    def soyle(t):
        for dil in ("tr", "tr-tr", "tr-TR"):
            try:
                cond = make_cond_dict(text=t, speaker=spk, language=dil); break
            except Exception as e:
                hata = e
        else:
            raise hata
        codes = m.generate(m.prepare_conditioning(cond))
        return m.autoencoder.decode(codes)[0].cpu().numpy().reshape(-1), m.autoencoder.sampling_rate
    cikti.mkdir(parents=True, exist_ok=True)
    for i, s in enumerate(M["tr"], 1):
        x, r = soyle(s); sf.write(cikti / f"tr{i:02d}.wav", x, r); print("zonos", i, flush=True)
    x, r = soyle(PARAGRAF); sf.write(cikti / "paragraf.wav", x, r)


def moss(cikti, ref):
    import torch, torchaudio
    from transformers import AutoModel, AutoProcessor
    torch.set_num_threads(4)
    ad = "OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5"
    p = AutoProcessor.from_pretrained(ad, trust_remote_code=True)
    m = AutoModel.from_pretrained(ad, trust_remote_code=True, dtype=torch.bfloat16, attn_implementation="sdpa").eval()
    for c in [m.config] + [getattr(m.config, k) for k in dir(m.config) if k.endswith("_config") and hasattr(getattr(m.config, k), "_attn_implementation")]:
        try: c._attn_implementation = "sdpa"
        except Exception: pass
    def soyle(t):
        kw = {"reference": [ref]} if ref and ref != "yok" else {}
        conv = [[p.build_user_message(text=t, language="Turkish", **kw)]]
        b = p(conv, mode="generation")
        with torch.no_grad():
            out = m.generate(input_ids=b["input_ids"], attention_mask=b["attention_mask"], max_new_tokens=4096)
        a = p.decode(out)[0].audio_codes_list[0].cpu().float().numpy()
        return (a.mean(0) if a.ndim > 1 else a), p.model_config.sampling_rate
    cikti.mkdir(parents=True, exist_ok=True)
    for i, s in enumerate(M["tr"], 1):
        x, r = soyle(s); sf.write(cikti / f"tr{i:02d}.wav", x, r); print("moss", i, flush=True)
    x, r = soyle(PARAGRAF); sf.write(cikti / "paragraf.wav", x, r)


def voxcpm_paragraf(cikti, ref):
    import torch
    from voxcpm import VoxCPM
    torch.set_num_threads(4)
    m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False); sr = m.tts_model.sample_rate
    cikti.mkdir(parents=True, exist_ok=True)
    w = m.generate(text=PARAGRAF, prompt_wav_path=ref, prompt_text=REF_TR, cfg_value=2.0, inference_timesteps=10)
    sf.write(cikti / "paragraf.wav", w, sr)


if __name__ == "__main__":
    ad, cikti, ref = sys.argv[1], Path(sys.argv[2]), sys.argv[3]; t0 = time.time()
    {"zonos": zonos, "moss": moss, "voxcpm_paragraf": voxcpm_paragraf}[ad](cikti / ad, ref)
    print(ad, "bitti", round(time.time() - t0), "sn")
