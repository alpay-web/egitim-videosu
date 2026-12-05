# YouTube derlemesi – kararlar (5 Aralık 2026)
- Ses: Türkçe = Fish Drama 3, kadın referans kopyası (Ses 2). İngilizce = Drama 3 hazır ses ya da Ses 5–7'den biri (seçim bekliyor).
- Okunuş: telaffuz/normal.py + sozluk.json (Whisper testi ile seçilir). Üretimde her cümle Whisper ile denetlenir, düşük puanlı cümle başka tohumla yeniden okunur.
- Üretim: Kaggle T4 x2, audiocpp_cli --batch-text-file (model bir kez yüklenir), --out-dir, --batch-manifest-out.
- Videolar: 3 saatlik parçalar, dersler + günlük tekrarlar (uygulamadaki dinleme sırası), tek oynatma listesi (~83 video).
- Görüntü: sabit kapak + o an çalan dersin adı/seviyesi; açıklamada bölüm zaman damgaları.
