import sys, json; sys.path.insert(0,"/home/claude/kurs")
import icerik, motor, birlestir
trd=birlestir.tr_dizini(); yeni=[]
YENIDEN=['Büyükannenin bilgeliği nereden geliyordu?', 'Ev kırmızı tuğladan yapılmış.', 'Dün bir banka soygunu oldu.', 'Şimdi bir haber bülteninden kısa bir bölüm dinleyeceksiniz.', 'sığ.', 'Servetini emlaktan yaptı.', 'Beş gündem maddemiz var.', 'Uzlaşmayı beş parmak oylamasıyla kontrol edelim.', 'koli, paket.', 'Tescilli bir yapıyı kolayca değiştiremezsiniz.', 'gri madde, beyin.', 'Bardaktan boşanırcasına yağıyor.', 'ast; ikincil.', 'İyi bir yönetici astlarını dinler.', 'Ani zenginleşme mutluluğu nasıl etkiliyor?']
for d in icerik._A2n+icerik._Bn:
    for p in [motor.plan(d, icerik.isinma_icin(d)), motor.plan_gunluk(d)]:
        for c in motor.tr_cumleler(p):
            if (c in YENIDEN or (c not in trd and f"{birlestir.TASIYICI} {c}" not in trd)) and c not in yeni: yeni.append(c)
metin=[f"{birlestir.TASIYICI} {c}" if len(c.split())<=2 else c for c in yeni]
tel=json.load(open("/home/claude/egitim-videosu/senaryolar/dil_kursu/parti14_tr_kadin.json"))["telaffuz"]
sen={"baslik":"dil kursu parti 14 düzeltme","telaffuz":tel,"sahneler":[{"baslik":f"c{i+1}","tur":"metin","metin":m,"anlatim":m} for i,m in enumerate(metin)]}
json.dump(sen,open("/home/claude/egitim-videosu/senaryolar/dil_kursu/parti14_z1.json","w"),ensure_ascii=False,indent=0)
print(len(metin), metin)
