# YouTube derlemesi – kararlar (5 Aralık 2026)
- Ses: Türkçe = Fish Drama 3, kadın referans kopyası (Ses 2). İngilizce = Drama 3, Phonon "Easton" yapay sesinin kopyası (Ses 6). Kullanıcı onayı 7 Aralık 2026.
- Okunuş: telaffuz/normal.py + sozluk.json (Whisper testi ile seçilir). Üretimde her cümle Whisper ile denetlenir, düşük puanlı cümle başka tohumla yeniden okunur.
- Üretim: Kaggle T4 x2, audiocpp_cli --batch-text-file (model bir kez yüklenir), --out-dir, --batch-manifest-out.
- Videolar: 3 saatlik parçalar, dersler + günlük tekrarlar (uygulamadaki dinleme sırası), tek oynatma listesi (~83 video).
- Görüntü: sabit kapak + o an çalan dersin adı/seviyesi; açıklamada bölüm zaman damgaları.
- Okunuş onayı: C1 = "Ce, bir", B1 = "be bir", B2 = "be iki" (7 Aralık).
- İngilizce hız: %80 (atempo 0.80; yavaş tekrarlar en az %75). Kullanıcı seçimi 9 Aralık (kelime arası kesme denendi, ses bozulduğu için bırakıldı).
