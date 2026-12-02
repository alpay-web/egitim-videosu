import sys, json; sys.path.insert(0,"/home/claude/kurs")
import icerik, motor, birlestir
trd=birlestir.tr_dizini(); yeni=[]
YENIDEN=['O ilacı, eğer alacaksanız, çok az alın.', 'Oyun nazımla yazılmış.', 'Sonunda sağduyu galip geldi.', 'Konuşmacı başlangıçta ne hedefliyordu?', 'Konuşmacının yeni hedeflerinden biri ne?', 'temerrüt hâlinde kayıp oranı.', 'Eski şehir dar sokaklarla dolu.', 'Gıdanın yeniden dağıtımı uygulamaları dükkânları ihtiyaç sahipleriyle buluşturuyor.', 'biyobelirteç.', 'Böbrek nakline ihtiyacı var.', 'Alkol karaciğere zarar verir.', 'İlaç klinik deneylerde.', 'Büyük büyükanne kaç yaşında dul kaldı?', 'eğitim ücreti; özel ders.', 'sözlü; ağızla ilgili.']
for d in icerik._A2t+icerik._Bt:
    for p in [motor.plan(d, icerik.isinma_icin(d)), motor.plan_gunluk(d)]:
        for c in motor.tr_cumleler(p):
            if (c in YENIDEN or (c not in trd and f"{birlestir.TASIYICI} {c}" not in trd)) and c not in yeni: yeni.append(c)
metin=[f"{birlestir.TASIYICI} {c}" if len(c.split())<=2 else c for c in yeni]
tel=json.load(open("/home/claude/egitim-videosu/senaryolar/dil_kursu/parti20_tr_kadin.json"))["telaffuz"]
tel["C1"]="ce, bir"
sen={"baslik":"dil kursu parti 20 düzeltme","telaffuz":tel,"sahneler":[{"baslik":f"c{i+1}","tur":"metin","metin":m,"anlatim":m} for i,m in enumerate(metin)]}
json.dump(sen,open("/home/claude/egitim-videosu/senaryolar/dil_kursu/parti20_z1.json","w"),ensure_ascii=False,indent=0)
print(len(metin), metin)
