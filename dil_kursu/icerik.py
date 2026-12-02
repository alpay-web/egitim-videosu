# -*- coding: utf-8 -*-
"""Pilot dersler: her seviyeden bir ders. Örnek cümleler, hikâyeler ve sorular bu kurs için özgün yazılmıştır.
Kelime seçimi: Oxford 3000/5000 CEFR seviyeleri (A1–C1), Coxhead Academic Word List alt liste 1, YDS bağlaçları.
Karışık anlatım dizilerinde "T|" Türkçe (Chatterbox), "E|" İngilizce (Kokoro) parçadır."""

DERSLER = [
# ------------------------------------------------------------------ A1
{
 "id": "A1-01", "seviye": "A1", "kaynak": "Oxford 3000 · A1",
 "baslik": "Kendini ve aileni tanıtmak",
 "seviye_ad": "A1 seviyesi", "konu_tr": "Kendini ve aileni tanıtmak.",
 "sesler": ["bf_emma", "am_michael"], "hikaye_sesi": "af_heart", "bekle": 4.0, "en_hiz": 1.0, "ornek_hiz": 0.9,
 "kelimeler": [
  {"en": "name", "tr": "ad, isim.", "ex": "My name is Elif.", "ex_tr": "Benim adım Elif."},
  {"en": "family", "tr": "aile.", "ex": "I love my family.", "ex_tr": "Ailemi seviyorum."},
  {"en": "mother", "tr": "anne.", "ex": "My mother is a teacher.", "ex_tr": "Annem öğretmen."},
  {"en": "father", "tr": "baba.", "ex": "My father works in a bank.", "ex_tr": "Babam bir bankada çalışıyor."},
  {"en": "brother", "tr": "erkek kardeş, ağabey.", "ex": "I have one brother.", "ex_tr": "Bir erkek kardeşim var."},
  {"en": "sister", "tr": "kız kardeş, abla.", "ex": "My sister is ten years old.", "ex_tr": "Kız kardeşim on yaşında."},
  {"en": "child", "tr": "çocuk.", "ex": "Ali is their only child.", "ex_tr": "Ali onların tek çocuğu."},
  {"en": "friend", "tr": "arkadaş.", "ex": "Emre is my best friend.", "ex_tr": "Emre benim en iyi arkadaşım."},
  {"en": "live", "tr": "yaşamak, oturmak.", "ex": "We live in Izmir.", "ex_tr": "İzmir'de yaşıyoruz."},
  {"en": "work", "tr": "çalışmak.", "ex": "I work in an office.", "ex_tr": "Bir ofiste çalışıyorum."},
  {"en": "happy", "tr": "mutlu.", "ex": "We are a happy family.", "ex_tr": "Biz mutlu bir aileyiz."},
  {"en": "young", "tr": "genç.", "ex": "My parents are young.", "ex_tr": "Annemle babam genç."},
 ],
 "kaliplar": [],
 "hikaye_giris": "Şimdi Elif adında bir kızın kendini tanıttığı kısa bir metin dinleyeceksiniz. Bugünkü on iki kelimenin hepsi bu metinde geçiyor. İlk dinleyişte sadece anlamaya çalışın.",
 "hikaye": ["Hello!", "My name is Elif.", "I live in Izmir with my family.", "My mother is a teacher.",
            "My father works in a bank.", "I have one brother and one sister.", "My brother is young.",
            "He is eight.", "My sister is a student.", "Ali is my best friend.", "He is an only child.",
            "We are a happy family."],
 "sorular": [
  {"tr": "Elif nerede yaşıyor?", "en": "Where does Elif live?", "cevap": "She lives in Izmir."},
  {"tr": "Annesi ne iş yapıyor?", "en": "What does her mother do?", "cevap": "She is a teacher."},
  {"tr": "Erkek kardeşi kaç yaşında?", "en": "How old is her brother?", "cevap": "He is eight."},
 ],
 "sinav": [
  {"tur": "konusma", "baslik": "Konuşma pratiği",
   "talimat": ["T|Şimdi sıra sizde. Kendinizi İngilizce tanıtın: adınız, nerede yaşadığınız ve aileniz.",
               "T|Yirmi saniyeniz var. Başlayın."],
   "soru": "Tell me about yourself and your family.", "bekle": 20,
   "model_giris": "Süre doldu. Şimdi örnek bir cevap dinleyin.",
   "model": ["My name is Deniz.", "I live in Ankara.", "I work in an office.",
             "I have a sister and a brother.", "My family is small, but we are happy."]},
 ],
},
# ------------------------------------------------------------------ A2
{
 "id": "A2-01", "seviye": "A2", "kaynak": "Oxford 3000 · A1–A2",
 "baslik": "Yurt dışına seyahat",
 "seviye_ad": "A2 seviyesi", "konu_tr": "Yurt dışına seyahat.",
 "sesler": ["af_heart", "bm_lewis"], "hikaye_sesi": "bf_emma", "bekle": 4.0, "en_hiz": 1.0, "ornek_hiz": 0.92,
 "kelimeler": [
  {"en": "abroad", "tr": "yurt dışında, yurt dışına.", "ex": "I want to study abroad.", "ex_tr": "Yurt dışında okumak istiyorum."},
  {"en": "foreign", "tr": "yabancı.", "ex": "She speaks two foreign languages.", "ex_tr": "İki yabancı dil konuşuyor."},
  {"en": "trip", "tr": "gezi, kısa yolculuk.", "ex": "We had a great trip to Rome.", "ex_tr": "Roma'ya harika bir gezi yaptık."},
  {"en": "journey", "tr": "yolculuk.", "ex": "The journey takes six hours.", "ex_tr": "Yolculuk altı saat sürüyor."},
  {"en": "book", "tr": "yer ayırtmak, rezervasyon yapmak.", "ex": "I booked a hotel room online.", "ex_tr": "İnternetten bir otel odası ayırttım."},
  {"en": "pack", "tr": "bavul hazırlamak, eşyaları toplamak.", "ex": "I usually pack the night before.", "ex_tr": "Bavulumu genellikle bir gece önceden hazırlarım."},
  {"en": "passport", "tr": "pasaport.", "ex": "Please show me your passport.", "ex_tr": "Lütfen pasaportunuzu gösterin."},
  {"en": "flight", "tr": "uçuş.", "ex": "Our flight leaves at nine.", "ex_tr": "Uçağımız dokuzda kalkıyor."},
  {"en": "arrive", "tr": "varmak, ulaşmak.", "ex": "We arrived in London at midnight.", "ex_tr": "Londra'ya gece yarısı vardık."},
  {"en": "miss", "tr": "kaçırmak.", "ex": "Hurry up, or we will miss the train.", "ex_tr": "Acele et, yoksa treni kaçıracağız."},
  {"en": "tourist", "tr": "turist.", "ex": "The museum is full of tourists.", "ex_tr": "Müze turistlerle dolu."},
  {"en": "early", "tr": "erken.", "ex": "We got to the airport early.", "ex_tr": "Havalimanına erken vardık."},
 ],
 "kaliplar": [],
 "hikaye_giris": "Şimdi Mert ile arkadaşının ilk yurt dışı gezisini anlatan kısa bir metin dinleyeceksiniz. Bugünkü kelimelerin hepsi metinde geçiyor.",
 "hikaye": ["Last summer, my friend Mert and I went abroad for the first time.",
            "We booked our flight early, two months before the trip.",
            "The night before, I packed my bag and checked my passport twice.",
            "Our journey to Barcelona was long, but we arrived on time.",
            "The city was full of tourists from many foreign countries.",
            "We visited museums, ate great food and walked by the sea.",
            "On the last day, we almost missed our flight home!",
            "Now we are planning our next trip."],
 "sorular": [
  {"tr": "Nereye gittiler?", "en": "Where did they go?", "cevap": "They went to Barcelona."},
  {"tr": "Uçuşu ne zaman ayırttılar?", "en": "When did they book their flight?", "cevap": "Two months before the trip."},
  {"tr": "Son gün az kalsın ne oldu?", "en": "What almost happened on the last day?", "cevap": "They almost missed their flight home."},
 ],
 "sinav": [
  {"tur": "konusma", "baslik": "Konuşma pratiği",
   "talimat": ["T|Şimdi sıra sizde. Yaptığınız son geziyi İngilizce anlatın: nereye gittiniz, nasıl gittiniz ve ne yaptınız?",
               "T|Yirmi beş saniyeniz var. Başlayın."],
   "soru": "Tell me about a trip you have taken.", "bekle": 25,
   "model_giris": "Süre doldu. Şimdi örnek bir cevap dinleyin.",
   "model": ["Last year, I went on a trip to Antalya with my family.", "We booked a hotel near the sea.",
             "The journey by bus took eight hours, but we arrived early in the morning.",
             "We swam every day and met tourists from many foreign countries.", "It was a wonderful holiday."]},
 ],
},
# ------------------------------------------------------------------ B1
{
 "id": "B1-01", "seviye": "B1", "kaynak": "Oxford 3000 · A2–B1",
 "baslik": "Çevre ve iklim",
 "seviye_ad": "B1 seviyesi", "konu_tr": "Çevre ve iklim. Bu konu IELTS sınavında en sık çıkan konulardan biridir.",
 "sesler": ["bf_emma", "am_michael"], "hikaye_sesi": "bm_lewis", "bekle": 3.5, "en_hiz": 1.0, "ornek_hiz": 0.95,
 "kelimeler": [
  {"en": "pollution", "tr": "kirlilik.", "ex": "Air pollution is a serious problem in big cities.", "ex_tr": "Hava kirliliği büyük şehirlerde ciddi bir sorun."},
  {"en": "climate", "tr": "iklim.", "ex": "The climate is changing faster than we expected.", "ex_tr": "İklim beklediğimizden daha hızlı değişiyor."},
  {"en": "damage", "tr": "zarar vermek, hasar.", "ex": "Plastic bags damage marine life.", "ex_tr": "Plastik poşetler deniz canlılarına zarar veriyor."},
  {"en": "protect", "tr": "korumak.", "ex": "We must protect our forests.", "ex_tr": "Ormanlarımızı korumalıyız."},
  {"en": "resource", "tr": "kaynak.", "ex": "Water is a precious natural resource.", "ex_tr": "Su, değerli bir doğal kaynaktır."},
  {"en": "waste", "tr": "atık; israf etmek.", "ex": "Don't waste water when you brush your teeth.", "ex_tr": "Dişlerini fırçalarken suyu israf etme."},
  {"en": "recycle", "tr": "geri dönüştürmek.", "ex": "We recycle glass, paper and plastic.", "ex_tr": "Cam, kâğıt ve plastiği geri dönüştürüyoruz."},
  {"en": "reduce", "tr": "azaltmak, düşürmek.", "ex": "Cycling to work can reduce traffic.", "ex_tr": "İşe bisikletle gitmek trafiği azaltabilir."},
  {"en": "global", "tr": "küresel, dünya çapında.", "ex": "Climate change is a global issue.", "ex_tr": "İklim değişikliği küresel bir meseledir."},
  {"en": "prevent", "tr": "önlemek, engellemek.", "ex": "Trees help prevent floods.", "ex_tr": "Ağaçlar selleri önlemeye yardımcı olur."},
  {"en": "survive", "tr": "hayatta kalmak.", "ex": "Many animals cannot survive without clean water.", "ex_tr": "Pek çok hayvan temiz su olmadan hayatta kalamaz."},
  {"en": "solution", "tr": "çözüm.", "ex": "There is no simple solution to this problem.", "ex_tr": "Bu sorunun basit bir çözümü yok."},
 ],
 "kaliplar": [
  {"en": "air pollution", "tr": "hava kirliliği."},
  {"en": "climate change", "tr": "iklim değişikliği."},
  {"en": "natural resources", "tr": "doğal kaynaklar."},
  {"en": "find a solution to a problem", "tr": "bir soruna çözüm bulmak."},
 ],
 "hikaye_giris": "Şimdi çevre sorunları hakkında kısa bir metin dinleyeceksiniz. Bu, IELTS dinleme bölümüne benzer bir anlatım. Bugünkü on iki kelimenin hepsi metinde geçiyor.",
 "hikaye": ["Our planet is facing serious problems.",
            "In many big cities, air pollution damages people's health every day.",
            "At the same time, climate change is becoming a global challenge.",
            "Scientists say that we are using our natural resources too quickly.",
            "We also produce huge amounts of waste, and much of it ends up in the sea.",
            "As a result, many animals are struggling to survive.",
            "So, what is the solution?",
            "There is no single answer, but small steps can make a difference.",
            "We can recycle more, reduce the energy we use at home, and choose public transport.",
            "Governments can protect forests and prevent companies from polluting rivers.",
            "If everyone does a little, together we can do a lot."],
 "sorular_dil": "en",
 "sorular": [
  {"tr": "", "en": "What damages people's health in big cities?", "cevap": "Air pollution."},
  {"tr": "", "en": "Why are many animals struggling to survive?", "cevap": "Because much of our waste ends up in the sea."},
  {"tr": "", "en": "Name two things we can do to help.", "cevap": "We can recycle more and reduce the energy we use at home."},
 ],
 "sinav": [
  {"tur": "konusma", "baslik": "IELTS konuşma köşesi",
   "talimat": ["T|Şimdi IELTS konuşma sınavında sık sorulan bir soru geliyor.",
               "T|Soruyu dinleyin ve otuz saniye boyunca İngilizce cevap verin. Bugünkü kelimeleri kullanmaya çalışın."],
   "soru": "What can ordinary people do to protect the environment?", "bekle": 30,
   "model_giris": "Süre doldu. Şimdi yüksek puan alacak örnek bir cevap dinleyin. Bugünkü kelimelere dikkat edin.",
   "model": ["I think ordinary people can do quite a lot.",
             "For example, we can recycle plastic and paper, and we can reduce waste by buying fewer things we don't need.",
             "Using public transport instead of driving also helps to reduce air pollution.",
             "Of course, individuals alone cannot solve a global problem like climate change, but small actions really add up."]},
 ],
},
# ------------------------------------------------------------------ B2
{
 "id": "B2-01", "seviye": "B2", "kaynak": "Oxford 5000 · B2",
 "baslik": "Teknoloji ve toplum",
 "seviye_ad": "B2 seviyesi", "konu_tr": "Teknoloji ve toplum. Hem IELTS hem de YDS okuma metinlerinde çok sık karşınıza çıkacak bir konu.",
 "sesler": ["am_michael", "bf_emma"], "hikaye_sesi": "af_heart", "bekle": 3.5, "en_hiz": 1.0, "ornek_hiz": 1.0,
 "kelimeler": [
  {"en": "rely on", "tr": "güvenmek, bağımlı olmak.", "ex": "Today, most people rely on their phones for directions.", "ex_tr": "Bugün çoğu insan yol bulmak için telefonuna güveniyor."},
  {"en": "significant", "tr": "önemli, kayda değer.", "ex": "There has been a significant increase in online shopping.", "ex_tr": "Çevrim içi alışverişte kayda değer bir artış oldu."},
  {"en": "threat", "tr": "tehdit.", "ex": "Cyber attacks are a serious threat to businesses.", "ex_tr": "Siber saldırılar şirketler için ciddi bir tehdittir."},
  {"en": "artificial", "tr": "yapay.", "ex": "Artificial intelligence is changing the job market.", "ex_tr": "Yapay zekâ iş piyasasını değiştiriyor."},
  {"en": "innovation", "tr": "yenilik.", "ex": "The company is famous for its innovation.", "ex_tr": "Şirket yenilikçiliğiyle ünlüdür."},
  {"en": "widespread", "tr": "yaygın.", "ex": "Smartphone use is now widespread among children.", "ex_tr": "Akıllı telefon kullanımı artık çocuklar arasında yaygın."},
  {"en": "privacy", "tr": "mahremiyet, gizlilik.", "ex": "Many users worry about their privacy online.", "ex_tr": "Pek çok kullanıcı internetteki gizliliği konusunda endişeleniyor."},
  {"en": "concern", "tr": "endişe, kaygı.", "ex": "There is growing concern about fake news.", "ex_tr": "Sahte haberler konusunda giderek artan bir endişe var."},
  {"en": "efficient", "tr": "verimli.", "ex": "Electric cars are more efficient than petrol cars.", "ex_tr": "Elektrikli arabalar benzinli arabalardan daha verimlidir."},
  {"en": "controversial", "tr": "tartışmalı.", "ex": "Using face recognition in schools is a controversial idea.", "ex_tr": "Okullarda yüz tanıma kullanmak tartışmalı bir fikir."},
  {"en": "inevitable", "tr": "kaçınılmaz.", "ex": "Some job losses are inevitable as technology develops.", "ex_tr": "Teknoloji geliştikçe bazı iş kayıpları kaçınılmazdır."},
  {"en": "sustainable", "tr": "sürdürülebilir.", "ex": "We need a more sustainable way of producing energy.", "ex_tr": "Daha sürdürülebilir bir enerji üretme yoluna ihtiyacımız var."},
 ],
 "kaliplar": [
  {"en": "rely heavily on", "tr": "büyük ölçüde güvenmek, bağımlı olmak."},
  {"en": "raise concerns about", "tr": "bir konuda endişelere yol açmak."},
  {"en": "have a significant impact on", "tr": "bir şey üzerinde önemli bir etkisi olmak."},
  {"en": "an invasion of privacy", "tr": "mahremiyetin ihlali."},
 ],
 "hikaye_giris": "Şimdi teknolojinin topluma etkisi üzerine bir metin dinleyeceksiniz. Bu metin YDS ve IELTS okuma parçalarına benzer. Bugünkü kelimelerin hepsi içinde geçiyor.",
 "hikaye": ["Over the past twenty years, technology has had a significant impact on almost every part of our lives.",
            "Today, we rely on our phones to work, to shop and even to find a partner.",
            "Artificial intelligence is the latest innovation, and its use is becoming widespread in hospitals, banks and schools.",
            "Supporters argue that it makes services faster and more efficient.",
            "Critics, however, have raised serious concerns.",
            "One major threat is to our privacy, because companies collect huge amounts of personal data.",
            "Another controversial issue is employment: some experts believe that job losses are inevitable.",
            "So how should we respond?",
            "Most economists agree that the answer is not to stop progress, but to make it sustainable, by training workers in new skills and by writing fair rules for the companies that build these tools."],
 "sorular_dil": "en",
 "sorular": [
  {"tr": "", "en": "According to supporters, how does artificial intelligence change services?", "cevap": "It makes them faster and more efficient."},
  {"tr": "", "en": "Why is it a threat to our privacy?", "cevap": "Because companies collect huge amounts of personal data."},
  {"tr": "", "en": "What do most economists recommend?", "cevap": "Making progress sustainable, by training workers and writing fair rules."},
 ],
 "sinav": [
  {"tur": "konusma", "baslik": "IELTS konuşma köşesi",
   "talimat": ["T|Şimdi IELTS konuşma sınavının üçüncü bölümüne benzer bir soru geliyor.",
               "T|Otuz saniye boyunca İngilizce cevap verin. Fikrinizi söyleyin ve bir örnekle destekleyin."],
   "soru": "Do you think people rely too much on technology today?", "bekle": 30,
   "model_giris": "Süre doldu. Şimdi örnek bir cevap dinleyin.",
   "model": ["Yes, to some extent I do.",
             "Most of us rely on our phones for almost everything, from banking to navigation, and when the battery dies, we feel completely lost.",
             "That said, I wouldn't call it entirely negative, because technology has made many services far more efficient.",
             "I think the real concern is privacy: we share a significant amount of personal data without really thinking about who might use it."]},
  {"tur": "bosluk", "baslik": "YDS köşesi",
   "talimat": ["T|Şimdi YDS tarzı bir kelime sorusu. Boşluğun yerinde bir sinyal sesi duyacaksınız.",
               "T|Şimdi cümleyi ve seçenekleri dinleyin, doğru seçeneği sesli söyleyin."],
   "cumle": ["As automation spreads, some job losses seem", "; no government can stop them completely."],
   "secenekler": ["efficient", "artificial", "inevitable", "sustainable", "private"], "dogru": 2,
   "aciklama": ["T|Cümlenin ikinci yarısı ipucu veriyor: hiçbir hükümet bunları tamamen durduramaz.",
                "T|Durdurulamayan şey kaçınılmazdır. Bu yüzden doğru cevap:", "E|inevitable."]},
 ],
},
# ------------------------------------------------------------------ C1
{
 "id": "C1-01", "seviye": "C1", "kaynak": "Oxford 5000 · C1",
 "baslik": "Toplum, sağlık ve araştırma",
 "seviye_ad": "C1 seviyesi", "konu_tr": "Toplum, sağlık ve araştırma. Bu kelimeler IELTS'te yüksek bant puanı, YDS'de ise zor kelime sorularını çözmek için kritik.",
 "sesler": ["bm_lewis", "af_heart"], "hikaye_sesi": "bf_emma", "bekle": 3.5, "en_hiz": 1.0, "ornek_hiz": 1.0,
 "kelimeler": [
  {"en": "vulnerable", "tr": "savunmasız, kırılgan.", "ex": "Elderly people are more vulnerable to heatwaves.", "ex_tr": "Yaşlılar sıcak hava dalgalarına karşı daha savunmasızdır."},
  {"en": "unprecedented", "tr": "eşi benzeri görülmemiş.", "ex": "The pandemic caused unprecedented disruption to education.", "ex_tr": "Salgın, eğitimde eşi benzeri görülmemiş bir aksamaya yol açtı."},
  {"en": "undermine", "tr": "zayıflatmak, baltalamak.", "ex": "Constant criticism can undermine a child's confidence.", "ex_tr": "Sürekli eleştiri bir çocuğun özgüvenini zayıflatabilir."},
  {"en": "scrutiny", "tr": "sıkı inceleme, mercek altına alma.", "ex": "The new policy is under close scrutiny.", "ex_tr": "Yeni politika sıkı bir inceleme altında."},
  {"en": "profound", "tr": "derin, köklü.", "ex": "The internet has had a profound effect on how we learn.", "ex_tr": "İnternet, öğrenme biçimimiz üzerinde derin bir etki bıraktı."},
  {"en": "compelling", "tr": "ikna edici, güçlü.", "ex": "There is compelling evidence that exercise improves memory.", "ex_tr": "Egzersizin hafızayı güçlendirdiğine dair ikna edici kanıtlar var."},
  {"en": "advocate", "tr": "savunmak, desteklemek.", "ex": "Many doctors advocate a shorter working week.", "ex_tr": "Pek çok doktor daha kısa bir çalışma haftasını savunuyor."},
  {"en": "deteriorate", "tr": "kötüleşmek, bozulmak.", "ex": "His health deteriorated rapidly last winter.", "ex_tr": "Geçen kış sağlığı hızla kötüleşti."},
  {"en": "foster", "tr": "teşvik etmek, geliştirmek.", "ex": "Good teachers foster curiosity in their students.", "ex_tr": "İyi öğretmenler öğrencilerinde merakı geliştirir."},
  {"en": "substantial", "tr": "kayda değer, büyük miktarda.", "ex": "The project received substantial funding from the government.", "ex_tr": "Proje hükümetten büyük miktarda fon aldı."},
  {"en": "diminish", "tr": "azalmak, azaltmak.", "ex": "The pain should diminish after a few days.", "ex_tr": "Ağrı birkaç gün sonra azalmalı."},
  {"en": "adverse", "tr": "olumsuz, ters.", "ex": "The drug has very few adverse effects.", "ex_tr": "İlacın çok az olumsuz yan etkisi var."},
 ],
 "kaliplar": [
  {"en": "adverse effects", "tr": "olumsuz etkiler, yan etkiler."},
  {"en": "come under scrutiny", "tr": "mercek altına girmek."},
  {"en": "compelling evidence", "tr": "güçlü, ikna edici kanıt."},
  {"en": "a profound impact on", "tr": "bir şey üzerinde derin bir etki."},
 ],
 "hikaye_giris": "Şimdi yalnızlık üzerine akademik bir anlatım dinleyeceksiniz. Bu, IELTS dinleme sınavının dördüncü bölümündeki kısa derslere benzer.",
 "hikaye": ["In recent years, loneliness has come under increasing scrutiny from researchers.",
            "What they have found is striking.",
            "There is now compelling evidence that long-term isolation has adverse effects on both mental and physical health.",
            "In some studies, its impact is compared to smoking fifteen cigarettes a day.",
            "Older adults are particularly vulnerable, since their social networks tend to diminish with age.",
            "During the pandemic, levels of isolation reached unprecedented heights, and many people saw their well-being deteriorate.",
            "Some experts warn that modern lifestyles may undermine the close communities that once protected us.",
            "However, the picture is not entirely bleak.",
            "Public health specialists advocate simple, low-cost measures, such as community gardens and shared meals, which foster a sense of belonging.",
            "Early results suggest that these schemes can make a substantial difference, and that their benefits may be more profound than previously thought."],
 "sorular_dil": "en",
 "sorular": [
  {"tr": "", "en": "Which group is particularly vulnerable, and why?", "cevap": "Older adults, because their social networks tend to diminish with age."},
  {"tr": "", "en": "What is long-term isolation compared to in some studies?", "cevap": "Smoking fifteen cigarettes a day."},
  {"tr": "", "en": "What do public health specialists advocate?", "cevap": "Simple, low-cost measures, such as community gardens and shared meals."},
 ],
 "sinav": [
  {"tur": "konusma", "baslik": "IELTS konuşma köşesi",
   "talimat": ["T|Şimdi IELTS konuşma sınavının üçüncü bölümünden bir soru.",
               "T|Otuz saniye boyunca cevap verin. Birden fazla neden sıralamaya ve bugünkü kelimeleri kullanmaya çalışın."],
   "soru": "Why do you think loneliness is increasing in modern societies?", "bekle": 30,
   "model_giris": "Süre doldu. Şimdi yüksek bant puanı alacak bir cevap dinleyin.",
   "model": ["I'd say there are several factors at play.",
             "Firstly, people often move far away from their families for work, so traditional support networks tend to diminish.",
             "Secondly, although social media promises connection, there's compelling evidence that it can actually undermine face-to-face relationships.",
             "And finally, longer working hours leave little time to foster friendships.",
             "The effects are profound, particularly for vulnerable groups like the elderly."]},
  {"tur": "bosluk", "baslik": "YDS köşesi",
   "talimat": ["T|Şimdi YDS tarzı bir kelime sorusu. Boşluğun yerinde bir sinyal sesi duyacaksınız."],
   "cumle": ["Researchers warn that prolonged stress can", "the immune system, making people more likely to catch infections."],
   "secenekler": ["foster", "undermine", "advocate", "scrutinise", "prevail"], "dogru": 1,
   "aciklama": ["T|Cümlenin devamında insanların enfeksiyona daha kolay yakalandığı söyleniyor.",
                "T|Demek ki stres bağışıklık sistemini zayıflatıyor. Doğru cevap:", "E|undermine."]},
 ],
},
# ------------------------------------------------------------------ AWL
{
 "id": "AWL-01", "seviye": "IELTS-AWL", "kaynak": "Academic Word List · Alt liste 1",
 "baslik": "Akademik kelimeler 1",
 "seviye_ad": "IELTS ve YDS akademik kelime dizisi", "konu_tr": "Akademik Kelime Listesi, birinci alt liste. Bu liste akademik metinlerde en sık geçen kelimelerden oluşur; IELTS okuma ve dinleme ile YDS paragraflarının temelidir.",
 "sesler": ["bf_emma", "am_michael"], "hikaye_sesi": "bm_lewis", "bekle": 3.5, "en_hiz": 1.0, "ornek_hiz": 1.0,
 "kelimeler": [
  {"en": "data", "tr": "veri, veriler.", "ex": "The data show a clear trend.", "ex_tr": "Veriler net bir eğilim gösteriyor."},
  {"en": "analyse", "tr": "analiz etmek, çözümlemek.", "ex": "The researchers analysed data from two thousand patients.", "ex_tr": "Araştırmacılar iki bin hastanın verilerini analiz etti."},
  {"en": "approach", "tr": "yaklaşım.", "ex": "We need a different approach to teaching grammar.", "ex_tr": "Dilbilgisi öğretimine farklı bir yaklaşıma ihtiyacımız var."},
  {"en": "assess", "tr": "değerlendirmek.", "ex": "Teachers assess students' progress every term.", "ex_tr": "Öğretmenler her dönem öğrencilerin gelişimini değerlendirir."},
  {"en": "assume", "tr": "varsaymak, farz etmek.", "ex": "Don't assume that everyone agrees with you.", "ex_tr": "Herkesin seninle aynı fikirde olduğunu varsayma."},
  {"en": "available", "tr": "mevcut, erişilebilir.", "ex": "The report is available online.", "ex_tr": "Rapor internette mevcut."},
  {"en": "concept", "tr": "kavram.", "ex": "Freedom is a difficult concept to define.", "ex_tr": "Özgürlük, tanımlaması zor bir kavramdır."},
  {"en": "define", "tr": "tanımlamak.", "ex": "How do you define success?", "ex_tr": "Başarıyı nasıl tanımlarsın?"},
  {"en": "establish", "tr": "kurmak, tesis etmek.", "ex": "The university was established in 1773.", "ex_tr": "Üniversite bin yedi yüz yetmiş üç yılında kuruldu."},
  {"en": "evidence", "tr": "kanıt, delil.", "ex": "There is no evidence that the drug works.", "ex_tr": "İlacın işe yaradığına dair hiçbir kanıt yok."},
  {"en": "factor", "tr": "etken, faktör.", "ex": "Price is an important factor for most buyers.", "ex_tr": "Fiyat, çoğu alıcı için önemli bir etkendir."},
  {"en": "identify", "tr": "belirlemek, tespit etmek.", "ex": "Scientists have identified a new species of frog.", "ex_tr": "Bilim insanları yeni bir kurbağa türü tespit etti."},
 ],
 "kaliplar": [
  {"en": "analyse data", "tr": "veri analiz etmek."},
  {"en": "a new approach to", "tr": "bir konuya yeni bir yaklaşım."},
  {"en": "evidence suggests that", "tr": "kanıtlar şunu gösteriyor."},
  {"en": "a key factor in", "tr": "bir konuda kilit bir etken."},
 ],
 "hikaye_giris": "Şimdi IELTS dinleme sınavının dördüncü bölümüne benzer kısa bir üniversite dersi dinleyeceksiniz. Bugünkü on iki akademik kelimenin hepsi içinde geçiyor.",
 "hikaye": ["Good morning, everyone.",
            "Today's lecture looks at a simple question: what makes students successful?",
            "To answer it, a team of researchers analysed data from over five thousand university students.",
            "Their approach was unusual.",
            "Instead of assuming that intelligence was the key factor, they first tried to define success in broader terms, including well-being and career satisfaction.",
            "They then assessed each student over four years.",
            "The evidence was clear.",
            "The researchers identified sleep, regular exercise and strong friendships as the most important factors.",
            "In fact, the concept of a naturally gifted student received very little support.",
            "The full report is available on the university website, and it has already helped several schools establish new support programmes."],
 "sorular_dil": "en",
 "sorular": [
  {"tr": "", "en": "How many students did the researchers study?", "cevap": "Over five thousand."},
  {"tr": "", "en": "Which factors did they identify as the most important?", "cevap": "Sleep, regular exercise and strong friendships."},
  {"tr": "", "en": "Where is the full report available?", "cevap": "On the university website."},
 ],
 "sinav": [
  {"tur": "bosluk", "baslik": "YDS köşesi",
   "talimat": ["T|Şimdi YDS tarzı bir kelime sorusu. Boşluğun yerinde bir sinyal sesi duyacaksınız."],
   "cumle": ["Before any conclusions can be drawn, scientists need to", "the data carefully."],
   "secenekler": ["assume", "analyse", "occur", "consist", "available"], "dogru": 1,
   "aciklama": ["T|Boşluktan sonra bir nesne geliyor; yani nesne alan bir fiil gerekiyor.",
                "T|Sonuç çıkarmadan önce veriler dikkatle incelenmeli. Doğru cevap:", "E|analyse."]},
  {"tur": "konusma", "baslik": "IELTS konuşma köşesi",
   "talimat": ["T|Şimdi IELTS konuşma sınavının üçüncü bölümünden bir soru. Otuz saniye boyunca cevap verin."],
   "soru": "What factors do you think make a student successful?", "bekle": 30,
   "model_giris": "Süre doldu. Şimdi örnek bir cevap dinleyin. Akademik kelimelerin doğal kullanımına dikkat edin.",
   "model": ["In my opinion, the key factor is motivation.",
             "Students who define clear goals for themselves tend to do much better.",
             "However, I wouldn't assume that hard work is enough on its own; the evidence suggests that sleep and a healthy social life matter just as much.",
             "So schools should take a broader approach and assess students' well-being, not just their grades."]},
 ],
},
# ------------------------------------------------------------------ YDS
{
 "id": "YDS-01", "seviye": "YDS", "kaynak": "YDS bağlaç ve geçiş ifadeleri",
 "baslik": "Bağlaçlar 1: karşıtlık, sonuç, ekleme ve koşul",
 "seviye_ad": "YDS özel dizisi", "konu_tr": "Bağlaçlar. YDS'de bağlaçlar hem dilbilgisi ve boşluk doldurma sorularında hem de paragraf sorularında belirleyicidir.",
 "sesler": ["bm_lewis", "af_heart"], "hikaye_sesi": "bf_emma", "bekle": 3.5, "en_hiz": 1.0, "ornek_hiz": 1.0,
 "gruplar": [3, 2, 3, 4],
 "grup_basliklari": ["Önce karşıtlık bildiren bağlaçlarla başlıyoruz.", "Karşıtlık grubuna iki bağlaç daha ekliyoruz.",
                     "Şimdi sonuç bildiren bağlaçlar.", "Son grup: ekleme ve koşul bildiren bağlaçlar."],
 "kelimeler": [
  {"en": "however", "tr": "ancak, fakat.", "not": ["T|Bu bağlaç genellikle cümle başında gelir ve ardından virgül kullanılır."],
   "ex": "The plan was good. However, it was too expensive.", "ex_tr": "Plan iyiydi. Ancak çok pahalıydı."},
  {"en": "although", "tr": "her ne kadar, olmasına rağmen.", "not": ["T|Ardından özne ve yüklemi olan tam bir cümle gelir."],
   "ex": "Although it was raining, we went for a walk.", "ex_tr": "Yağmur yağmasına rağmen yürüyüşe çıktık."},
  {"en": "despite", "tr": "bir şeye rağmen.", "not": ["T|Dikkat: ardından tam cümle değil, bir isim gelir."],
   "ex": "Despite the rain, we went for a walk.", "ex_tr": "Yağmura rağmen yürüyüşe çıktık."},
  {"en": "nevertheless", "tr": "yine de, buna rağmen.", "not": ["T|İlk cümleden beklenmeyen bir sonucu bağlar."],
   "ex": "The task was difficult; nevertheless, she finished it on time.", "ex_tr": "Görev zordu; yine de zamanında bitirdi."},
  {"en": "whereas", "tr": "oysa, buna karşın.", "not": ["T|İki farklı durumu karşılaştırır."],
   "ex": "My brother loves maths, whereas I prefer history.", "ex_tr": "Ağabeyim matematiği sever, oysa ben tarihi tercih ederim."},
  {"en": "therefore", "tr": "bu yüzden, bu nedenle.", "ex": "He was ill; therefore, he stayed at home.", "ex_tr": "Hastaydı; bu yüzden evde kaldı."},
  {"en": "thus", "tr": "böylece, dolayısıyla.", "not": ["T|Daha resmî bir bağlaçtır; akademik metinlerde çok sık geçer."],
   "ex": "The new road is shorter, thus saving drivers a lot of time.", "ex_tr": "Yeni yol daha kısa, böylece sürücülere çok zaman kazandırıyor."},
  {"en": "consequently", "tr": "sonuç olarak, bunun sonucunda.", "ex": "The company lost its biggest client. Consequently, fifty workers lost their jobs.", "ex_tr": "Şirket en büyük müşterisini kaybetti. Bunun sonucunda elli işçi işini kaybetti."},
  {"en": "moreover", "tr": "üstelik, ayrıca.", "ex": "The hotel was cheap. Moreover, it was close to the beach.", "ex_tr": "Otel ucuzdu. Üstelik plaja yakındı."},
  {"en": "furthermore", "tr": "bundan başka, dahası.", "ex": "Exercise improves your mood; furthermore, it helps you sleep better.", "ex_tr": "Egzersiz ruh halinizi iyileştirir; dahası daha iyi uyumanıza yardımcı olur."},
  {"en": "unless", "tr": "olmadıkça, değilse.", "not": ["T|Olumsuz bir koşul bildirir."],
   "ex": "You won't pass the exam unless you study harder.", "ex_tr": "Daha çok çalışmazsan sınavı geçemezsin."},
  {"en": "provided that", "tr": "şartıyla, olduğu sürece.", "ex": "You can borrow my car provided that you drive carefully.", "ex_tr": "Dikkatli sürmen şartıyla arabamı ödünç alabilirsin."},
 ],
 "kaliplar": [],
 "hikaye_giris": "Şimdi sosyal medya hakkında YDS paragraflarına benzer bir metin dinleyeceksiniz. Bugünkü on iki bağlacın hepsi metinde geçiyor. Her bağlacın iki cümle arasında nasıl bir ilişki kurduğuna dikkat edin.",
 "hikaye": ["Social media was designed to bring people together.",
            "However, recent studies suggest that it may also make some users feel lonely.",
            "Although people have hundreds of online friends, many of them report having no one to talk to.",
            "Despite this, the number of users keeps growing.",
            "Teenagers spend hours online every day, whereas their parents use these platforms far less.",
            "Some researchers believe that the problem is not the technology itself; therefore, banning it would not help.",
            "Moreover, social media can be a valuable source of support for isolated groups.",
            "Furthermore, it allows people to stay in touch with friends abroad.",
            "Consequently, most experts recommend balance rather than avoidance.",
            "Social media can thus be a positive tool, provided that it is used wisely.",
            "Nevertheless, the risks are real, and unless we learn to manage our screen time, they will remain."],
 "sorular_dil": "en",
 "sorular": [
  {"tr": "", "en": "According to the passage, why would banning social media not help?", "cevap": "Because the problem is not the technology itself."},
  {"tr": "", "en": "What do most experts recommend?", "cevap": "Balance rather than avoidance."},
  {"tr": "", "en": "How is teenagers' use different from their parents' use?", "cevap": "Teenagers spend hours online every day, whereas their parents use these platforms far less."},
 ],
 "sinav_giris": ["T|Şimdi YDS köşesi. Dört boşluk doldurma sorusu çözeceğiz.",
                 "T|Bir ipucu: bağlaç sorularında önce boşluktan sonra gelen yapıya bakın. Tam bir cümle mi, yoksa bir isim mi?",
                 "T|Sonra iki cümle arasındaki ilişkiyi bulun: karşıtlık mı, sonuç mu, ekleme mi, yoksa koşul mu?"],
 "sinav": [
  {"tur": "bosluk", "baslik": "Soru 1",
   "talimat": ["T|Birinci soru."],
   "cumle": ["", "the heavy traffic, we arrived at the meeting on time."],
   "secenekler": ["Although", "Despite", "Unless", "Whereas", "Therefore"], "dogru": 1,
   "aciklama": ["T|Boşluktan sonra tam bir cümle değil, bir isim öbeği geliyor:", "E|the heavy traffic.",
                "T|İsimle kullanılan ve rağmen anlamı veren bağlaç:", "E|despite."]},
  {"tur": "bosluk", "baslik": "Soru 2",
   "talimat": ["T|İkinci soru."],
   "cumle": ["The museum is free for students,", "adults have to pay twenty euros."],
   "secenekler": ["whereas", "unless", "despite", "thus", "provided that"], "dogru": 0,
   "aciklama": ["T|Burada iki farklı grup karşılaştırılıyor: öğrenciler ve yetişkinler.",
                "T|Karşılaştırma bildiren bağlaç:", "E|whereas."]},
  {"tur": "bosluk", "baslik": "Soru 3",
   "talimat": ["T|Üçüncü soru."],
   "cumle": ["The scientists followed every safety rule;", "an accident happened in the laboratory."],
   "secenekler": ["therefore", "moreover", "nevertheless", "thus", "provided that"], "dogru": 2,
   "aciklama": ["T|Bütün güvenlik kurallarına uyuldu, ama yine de kaza oldu. Beklenmedik bir sonuç var, yani karşıtlık.",
                "T|Doğru cevap:", "E|nevertheless."]},
  {"tur": "bosluk", "baslik": "Soru 4",
   "talimat": ["T|Son soru."],
   "cumle": ["You will not be allowed to enter the exam", "you bring your identity card."],
   "secenekler": ["unless", "whereas", "despite", "moreover", "although"], "dogru": 0,
   "aciklama": ["T|Anlam şu: kimlik kartını getirmezsen sınava giremezsin.",
                "T|Olumsuz koşul bildiren bağlaç:", "E|unless."]},
 ],
},
# ------------------------------------------------------------------ BA
{
 "id": "BA-01", "seviye": "BA", "kaynak": "BABOK v3 kavramları · İş İngilizcesi",
 "baslik": "İş analizi 1: Gereksinim toplama toplantısı",
 "seviye_ad": "kıdemli iş analisti dizisi", "konu_tr": "Gereksinim toplama toplantısı. Bu dizide bir iş analistinin toplantılarda, dokümanlarda ve paydaş görüşmelerinde her gün kullandığı İngilizceyi çalışıyoruz.",
 "sesler": ["bf_emma", "am_michael"], "hikaye_sesi": "bf_emma", "bekle": 3.5, "en_hiz": 1.0, "ornek_hiz": 1.0,
 "konusmacilar": {"BA": "bf_emma", "OPS": "am_michael"},
 "kelimeler": [
  {"en": "stakeholder", "tr": "paydaş.", "ex": "We need to identify every stakeholder before the workshop.", "ex_tr": "Toplantıdan önce her paydaşı belirlememiz gerekiyor."},
  {"en": "requirement", "tr": "gereksinim.", "ex": "This requirement came from the finance team.", "ex_tr": "Bu gereksinim finans ekibinden geldi."},
  {"en": "elicit", "tr": "bilgi almak, ortaya çıkarmak.", "not": ["T|İş analizinde gereksinimleri paydaşlardan soru sorarak toplamak anlamında kullanılır."],
   "ex": "Good questions help you elicit hidden requirements.", "ex_tr": "İyi sorular gizli gereksinimleri ortaya çıkarmanıza yardım eder."},
  {"en": "scope", "tr": "kapsam.", "ex": "Mobile payments are out of scope for this release.", "ex_tr": "Mobil ödemeler bu sürümün kapsamı dışında."},
  {"en": "pain point", "tr": "sorunlu nokta, en çok sıkıntı yaratan konu.", "ex": "Manual data entry is their biggest pain point.", "ex_tr": "Elle veri girişi onların en büyük sorunlu noktası."},
  {"en": "workaround", "tr": "geçici çözüm.", "ex": "The team uses a spreadsheet as a workaround.", "ex_tr": "Ekip geçici çözüm olarak bir hesap tablosu kullanıyor."},
  {"en": "acceptance criteria", "tr": "kabul kriterleri.", "ex": "Each user story must have clear acceptance criteria.", "ex_tr": "Her kullanıcı hikâyesinin net kabul kriterleri olmalı."},
  {"en": "prioritize", "tr": "önceliklendirmek.", "ex": "We have to prioritize the features with the highest business value.", "ex_tr": "En yüksek iş değeri taşıyan özellikleri önceliklendirmeliyiz."},
  {"en": "trade-off", "tr": "ödünleşim, bir şeyden vazgeçip diğerini seçmek.", "ex": "There is always a trade-off between speed and quality.", "ex_tr": "Hız ile kalite arasında her zaman bir ödünleşim vardır."},
  {"en": "align", "tr": "uzlaşmak, aynı noktada buluşmak.", "ex": "Let's align on the priorities before we start.", "ex_tr": "Başlamadan önce öncelikler konusunda uzlaşalım."},
  {"en": "sign-off", "tr": "resmî onay.", "ex": "We need the sponsor's sign-off before development starts.", "ex_tr": "Geliştirme başlamadan önce sponsorun resmî onayına ihtiyacımız var."},
  {"en": "follow up", "tr": "takip etmek, sonradan dönüş yapmak.", "ex": "I'll follow up with the legal team tomorrow.", "ex_tr": "Yarın hukuk ekibiyle konuyu takip edeceğim."},
 ],
 "kaliplar": [
  {"en": "Could you walk me through the current process?", "tr": "Mevcut süreci bana adım adım anlatır mısınız?"},
  {"en": "Let me play that back to you.", "tr": "Anladığım kadarıyla size bir özetleyeyim."},
  {"en": "Is this a must-have or a nice-to-have?", "tr": "Bu olmazsa olmaz mı, yoksa olsa iyi olur mu?"},
  {"en": "Let's park that for now.", "tr": "Bunu şimdilik bir kenara koyalım."},
  {"en": "Who needs to sign off on this?", "tr": "Bunu kimin onaylaması gerekiyor?"},
  {"en": "I'll send a summary with the action items.", "tr": "Yapılacak işlerle birlikte bir özet göndereceğim."},
 ],
 "hikaye_giris": "Şimdi bir finansman şirketinde geçen gereksinim toplama toplantısını dinleyeceksiniz. İş analisti bir kadın, operasyon müdürü bir erkek. Bugünkü kelimelerin ve kalıpların hepsi bu konuşmada geçiyor.",
 "hikaye": ["BA|Thanks for joining this workshop. Today, I'd like to elicit the requirements for the new online loan application.",
            "OPS|Great. Our biggest pain point is that dealers still email us scanned documents.",
            "BA|Could you walk me through the current process, step by step?",
            "OPS|Sure. The dealer sends the documents, and my team re-enters everything into the system by hand.",
            "BA|So your team has built a workaround. Let me play that back to you: the real requirement is a secure upload feature for dealers. Is that right?",
            "OPS|Exactly. We'd also like automatic credit checks, but that might be out of scope for the first release.",
            "BA|Good point. Let's prioritize. Is the automatic credit check a must-have or a nice-to-have?",
            "OPS|Honestly, it's a nice-to-have. The upload feature is the must-have.",
            "BA|Then we have a trade-off: if we include both, the release will slip by two months.",
            "OPS|In that case, let's keep the scope small.",
            "BA|Agreed. I'll write the acceptance criteria and share them with all the stakeholders, so that we're aligned. Who needs to sign off on the final version?",
            "OPS|The head of operations. I'll make sure she reviews it this week.",
            "BA|Perfect. I'll follow up with a summary and the action items by tomorrow."],
 "sorular_dil": "en",
 "sorular": [
  {"tr": "", "en": "What is the operations team's biggest pain point?", "cevap": "Dealers still email them scanned documents."},
  {"tr": "", "en": "Why did they leave the automatic credit check out?", "cevap": "It was a nice-to-have, and including it would delay the release by two months."},
  {"tr": "", "en": "Who needs to sign off on the final version?", "cevap": "The head of operations."},
 ],
 "sinav": [
  {"tur": "konusma", "baslik": "Toplantı simülasyonu",
   "talimat": ["T|Şimdi bir toplantı simülasyonu. Bir paydaş, kapsam dışında kalan yeni bir özellik istiyor.",
               "T|Kibarca hayır deyin ve bir sonraki adımı önerin. On beş saniyeniz var."],
   "soru": "Can we also add a mobile app to this release?", "bekle": 15,
   "model_giris": "Süre doldu. Şimdi örnek bir cevap dinleyin.",
   "model": ["That's a great idea, but it's out of scope for this release.",
             "Let's add it to the backlog, and we can prioritize it with the product owner for the next phase."]},
  {"tur": "konusma", "baslik": "Mülakat köşesi",
   "talimat": ["T|Şimdi kıdemli iş analisti mülakatlarında çok sık sorulan bir soru.",
               "T|Otuz saniye boyunca İngilizce cevap verin. Gerçek bir örnek vermeye çalışın."],
   "soru": "How do you handle conflicting requirements from different stakeholders?", "bekle": 30,
   "model_giris": "Süre doldu. Şimdi örnek bir cevap dinleyin.",
   "model": ["First, I make sure I understand the business need behind each requirement, because conflicts often disappear once the real goal is clear.",
             "Then I bring the stakeholders together and make the trade-offs visible, for example in terms of cost, risk and business value.",
             "If we still can't align, I escalate to the sponsor with a clear recommendation, and I document the final decision so that everyone can see the rationale."]},
 ],
},
]


# ---------------------------------------------------------------- parti 1 ve diziler
from parti1_a import A1 as _A1
from parti1_b import B as _B
from parti2_a import A1 as _A1b
from parti2_b import B as _Bb
from parti3_a import A2 as _A2c
from parti3_b import B as _Bc
from parti4_a import A2 as _A2d
from parti4_b import B as _Bd
from parti5_a import A2 as _A2e
from parti5_b import B as _Be
from parti6_a import A2 as _A2f
from parti6_b import B as _Bf
from parti7_a import A2 as _A2g
from parti7_b import B as _Bg
from parti8_a import A2 as _A2h
from parti8_b import B as _Bh
from parti9_a import A2 as _A2i
from parti9_b import B as _Bi
from parti10_a import A2 as _A2j
from parti10_b import B as _Bj
from parti11_a import A2 as _A2k
from parti11_b import B as _Bk
from parti12_a import A2 as _A2l
from parti12_b import B as _Bl
from parti13_a import A2 as _A2m
from parti13_b import B as _Bm
from parti14_a import A2 as _A2n
from parti14_b import B as _Bn
from parti15_a import A2 as _A2o
from parti15_b import B as _Bo
from parti16_a import A2 as _A2p
from parti16_b import B as _Bp
from parti17_a import A2 as _A2q
from parti17_b import B as _Bq
from parti18_a import A2 as _A2r
from parti18_b import B as _Br
from parti19_a import A2 as _A2s
from parti19_b import B as _Bs
from parti20_a import A2 as _A2t
from parti20_b import B as _Bt
PILOT = list(DERSLER)
DERSLER = PILOT + _A1 + _B + _A1b + _Bb + _A2c + _Bc + _A2d + _Bd + _A2e + _Be + _A2f + _Bf + _A2g + _Bg + _A2h + _Bh + _A2i + _Bi + _A2j + _Bj + _A2k + _Bk + _A2l + _Bl + _A2m + _Bm + _A2n + _Bn + _A2o + _Bo + _A2p + _Bp + _A2q + _Bq + _A2r + _Br + _A2s + _Bs + _A2t + _Bt
_ID = {d["id"]: d for d in DERSLER}
for _d in _A2c + _Bc + _A2d + _Bd + [_ID["A2-01"]]:
    _d["isinma_adet"] = 5
DIZILER = {
    "genel": ["A1-01"] + [d["id"] for d in _A1 + _A1b] + ["A2-01"] + [d["id"] for d in _A2c + _A2d + _A2e + _A2f + _A2g + _A2h + _A2i + _A2j + _A2k + _A2l + _A2m + _A2n + _A2o + _A2p + _A2q + _A2r + _A2s + _A2t],
    "sinav_is": ["B1-01", "B2-01", "C1-01", "AWL-01", "YDS-01", "BA-01",
                 "AWL-02", "YDS-02", "BA-02", "B1-02", "B2-02", "C1-02",
                 "AWL-03", "YDS-03", "BA-03", "B1-03", "B2-03", "C1-03", "AWL-04"] + [d["id"] for d in _Bb + _Bc + _Bd + _Be + _Bf + _Bg + _Bh + _Bi + _Bj + _Bk + _Bl + _Bm + _Bn + _Bo + _Bp + _Bq + _Br + _Bs + _Bt],
}


def isinma_icin(d):
    """Dersin dizideki sırasına göre FSRS vadesi gelen önceki dersler (4, 12, 31 ders önce)."""
    import motor
    for dizi in DIZILER.values():
        if d["id"] in dizi:
            n = dizi.index(d["id"]) + 1
            return [_ID[dizi[k - 1]] for k in motor.isinma_dersleri(n)]
    return []


def sira_no(d):
    """Genel kurs dosya sırası: diziye göre önek."""
    if d.get("sira"):
        return d["sira"]
    for ad, dizi in DIZILER.items():
        if d["id"] in dizi:
            return ("G" if ad == "genel" else "S") + f"{dizi.index(d['id']) + 1:03d}"
    return "X001"
