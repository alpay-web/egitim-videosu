import sys, json; sys.path.insert(0,"/home/claude/kurs")
import icerik, motor, birlestir
trd=birlestir.tr_dizini(); yeni=[]
YENIDEN=['tütün.', 'düzine.', 'Toplamı hesaplayabilir misin?', 'Yeni uygulama gelecek ay piyasaya çıkmaya hazırlanıyor.', 'Gümrük memurları her yıl ne ele geçiriyor?', 'Giyilebilir cihazlar etkinliğinizi izliyor.', 'Akıllı saatim mesajlarımı gösteriyor.', 'Nabız ölçer beni uyardı.', 'varoluşçuluk.', 'Nihai hedefimiz atığı azaltmak.', 'Yeni yasa herkesi etkileyecek.', 'Sınıra asker gönderildi.']
for d in icerik._A2p+icerik._Bp:
    for p in [motor.plan(d, icerik.isinma_icin(d)), motor.plan_gunluk(d)]:
        for c in motor.tr_cumleler(p):
            if (c in YENIDEN or (c not in trd and f"{birlestir.TASIYICI} {c}" not in trd)) and c not in yeni: yeni.append(c)
metin=[f"{birlestir.TASIYICI} {c}" if len(c.split())<=2 else c for c in yeni]
tel=json.load(open("/home/claude/egitim-videosu/senaryolar/dil_kursu/parti16_tr_kadin.json"))["telaffuz"]
sen={"baslik":"dil kursu parti 16 düzeltme","telaffuz":tel,"sahneler":[{"baslik":f"c{i+1}","tur":"metin","metin":m,"anlatim":m} for i,m in enumerate(metin)]}
json.dump(sen,open("/home/claude/egitim-videosu/senaryolar/dil_kursu/parti16_z1.json","w"),ensure_ascii=False,indent=0)
print(len(metin), metin)
