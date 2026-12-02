import sys, json; sys.path.insert(0,"/home/claude/kurs")
import icerik, motor, birlestir
trd=birlestir.tr_dizini(); yeni=[]
YENIDEN=['Bu ders, Genel İngilizce, C1 seviyesi, birinci ders.', 'Bu ders, Genel İngilizce, C1 seviyesi, ikinci ders.', 'Şiddetli rüzgârlar kıyıyı vurdu.', 'Gemi adanın yakınında battı.', 'Bu ders, Genel İngilizce, C1 seviyesi, altıncı ders.', 'Cerrah lazer kullandı.', 'Konu: Bir vakfın yönetimi, adaylıklar ve resmî ileri düzey ilgi cümleleri.', 'Sokak enkazla kaplıydı.', 'arayüz sürümlemesi.', 'Sanal gerçeklik başlıkları ucuzluyor.', 'mercan ağarması.', 'kolileri açmak, eşyaları yerleştirmek.', 'toplamak, kolilemek.', 'eller direksiyondan çekilmiş.', 'Bu ders, C1 seviyesi, kırk ikinci ders.', 'Kur dalgalanmaları fiyatlarımızı etkiliyor.', 'kur dalgalanmaları.', 'Dosyayı farkında olmadan sildi.', 'Antibiyotikler gelişigüzel kullanıldı.', 'Bu ders, Genel İngilizce, C1 seviyesi, dokuzuncu ders.']
for d in icerik._A2s+icerik._Bs:
    for p in [motor.plan(d, icerik.isinma_icin(d)), motor.plan_gunluk(d)]:
        for c in motor.tr_cumleler(p):
            if (c in YENIDEN or (c not in trd and f"{birlestir.TASIYICI} {c}" not in trd)) and c not in yeni: yeni.append(c)
metin=[f"{birlestir.TASIYICI} {c}" if len(c.split())<=2 else c for c in yeni]
tel=json.load(open("/home/claude/egitim-videosu/senaryolar/dil_kursu/parti19_tr_kadin.json"))["telaffuz"]
tel["C1"]="ce, bir"
sen={"baslik":"dil kursu parti 19 düzeltme","telaffuz":tel,"sahneler":[{"baslik":f"c{i+1}","tur":"metin","metin":m,"anlatim":m} for i,m in enumerate(metin)]}
json.dump(sen,open("/home/claude/egitim-videosu/senaryolar/dil_kursu/parti19_z1.json","w"),ensure_ascii=False,indent=0)
print(len(metin), metin)
