# Sağlıklı İçecekler — Talimat
Ana brif Konuşan Kokteyller sisteminin uyarlaması. Enes'in kalıcı kararları tarihiyle aşağıda; çelişkide yeni tarihli geçerli.

## 2026-12-21
- Sayfa adı: Sağlıklı İçecekler. Instagram hesabı henüz açılmadı; kullanıcı adı ve Buffer kanalı sonra gelecek. Konuşan Kokteyller kanalı KULLANILMAZ.
- Satış yok (başlangıçta). Kapanış: kaydet + takip çağrısı. Açıklamada satış paragrafı yok.
- Ölçü birimi (gram, ml, kaşık) YAZILMAZ. Miktar günlük dille söylenir: "bir muz", "yarım bardak süt", "bir tutam tuz" gibi.
- Paylaşım saati: 18:00 (+03:00).
- Ayrı depo: enesinmacerasi/saglikli-icecekler. Kayıt dosyası: kayit.json.
- Ses: eleven_v3, tr, Recep (QAABwpMjK3YR9pYW5FDO). Anahtar asla dosyaya/commit'e yazılmaz.
- Profil resmi: marka/profil.png (8 numara: neon yeşil zemin #C8F560, koyu yeşil #16301F yazı/kapak). Reels zemini koyu yeşil (22,48,31), vurgu neon (200,245,96).
- Tarif kaynak havuzu: AIS tarifleri (ais.gov.au/nutrition/recipes), Sports Dietitians Australia tarif ve fact sheet'leri, NSWIS smoothie rehberi,
  Coaching Association of Canada tarifleri (coach.ca), Alberta Health Services Hydration for Activity, ACSM/ISSN pozisyon bildirgeleri (doğrulama için).
- Örnek Reels 1: reel1.py (sessiz; ElevenLabs anahtarı bu oturumda yoktu).
- (2026-12-21) STİL: Konuşan Kokteyller'in aynısı OLMAYACAK. Seçilen stil "Neon antrenman defteri": neon zemin + kayan defter ızgarası, Anton yazı,
  kalın koyu yeşil çizgili çizimler, sağ üstte kronometre, adım rozeti (daire içinde numara), altta 3 parçalı adım çubuğu. İskelet: si_base.py (reel_base KULLANILMAZ).
- (2026-12-21) Kronometre ve alttaki 3 parçalı adım çubuğu YOK. Geçiş sesi 'vuus' değil, sentez defter sayfası çevirme (sesler/sayfa_uret.py).
- (2026-12-21, Enes: "bunları hep açıkla") Her konuda iki tarafı da anlat: işe yaradığı yan + sınırı (kime/ne zaman yetmez, fazlası, kimin doktora sorması gerekir).
  Videoda "neden" sahnesinde en az bir sınır cümlesi, açıklamada da kısa hâli. Enes'e konu önerirken de bu "iyi yanı / sınırı" özetini kaynaklarıyla ver.
- (2026-12-21) Günde 2 Reels (ikinci saat Enes'ten onay bekliyor; öneri 08:00 + 18:00).
- (2026-12-24) Geçiş sesi: Enes'in kendi kütüphanesinden swoosh_hizli.wav (D:\ignoramus\sfx\kutuphane\whoosh\). Depoya konmaz;
  her oturumda bilgisayardan alınıp sesler/swoosh.wav olarak kopyalanır. Sayfa çevirme sesi artık kullanılmıyor.
- (2026-12-24) Paylaşım saatleri kesin: 08:00 (spordan ÖNCE içeceği) ve 18:00 (spordan SONRA içeceği). Format: "Spordan önce/sonra bunu iç, şu olur" + günlük dille miktar.
- (2026-12-24) Zerdeçal gibi kanıtı sadece yüksek doz takviyede olan şeyler "içersen şu olur" diye anlatılmaz.
- (2026-12-24) Antrenman SONRASI içeceklerde protein yeterli olmalı (hedef ~20-40 g, ISSN). Süt tek başına yetmiyorsa 'varsa bir ölçek protein tozu' eklenir.
- (2026-12-24) Uyarı/sınır cümlesinde vurgu için virgül değil nokta: 'Bu uzun antrenman için. Kısa yürüyüşten sonra gerek yok.'

## (İPTAL, 25 Aralık 12:13) BALON ANİMASYONU — KULLANMA. Enes beğenmedi: harflerden bardak, mesaj balonuyla karıştırma ve sohbet ekranı konsepti olmayacak. Aşağıdaki maddeler geçersiz.
### Eski not (Enes: "sayfayı artık bu tarz animasyonlarla yap, görsel seçiminde özgürsün")
- Bundan sonra Reels'ler pipeline/balon/balon.py ile yapılır. "Neon antrenman defteri" çizimleri (reel_tarif.py, si_base.py) artık kullanılmaz.
- Akış: sohbet ekranı -> kanca balonu ekrandan kopar -> balonlardan 3 boyutlu bardak kurulur -> malzeme balonları içine dökülür -> karışır -> neden -> sınır -> sohbete dönüş, tarif + "Kaydet".
- Yeni içecek = yeni tarif json'u (örnek: pipeline/balon/sporcu_icecegi.json) + aynı sayıda cümleli seslendirme json'u (örnek: pipeline/seslendirme/sporcu.json). Kod değişmez.
  Sahne sayısı = 4 + adım + neden (kanca, adımlar, karıştır, nedenler, sınır, son). "grup" = o nedenin hangi malzemeye ait olduğu (0'dan başlar). Katılar için "tur": "serp".
- Üretim:
  1) cd pipeline/seslendirme && ELEVENLABS_API_KEY=... python3 tek.py <ad>        (tek sefer; anahtar dosyaya yazılmaz)
  2) cd ../balon && REEL_SC=../seslendirme/<ad>_sc.json python3 balon.py <tarif>.json /tmp/<ad>.mp4    (~2,5 dk; /tmp/<ad>_ses.wav da çıkar)
  3) cd ../seslendirme && python3 tek.py <ad> --mix /tmp/<ad>.mp4 /tmp/<ad>_ses.wav ../../satis/reel-<n>-<ad>.mp4
  Kontrol kareleri: python3 balon.py <tarif>.json --kare k.png 0.1 1.4 5 8 12 (REEL_SC ile). Gerekenler: gcc, ffmpeg, opencv, numpy, pillow, fonttools.
- Diğer bütün kurallar (iki kaynak, iyi yan + sınır, günlük dille miktar, sonrası içeceklerde yeterli protein, 08:00/18:00) aynen geçerli.
- SIRADAKİ İŞ: Reels 5 (sporcu içeceği) görüntüsü hazır, SESSİZ hâli satis/reel-5-sporcu-icecegi-sessiz.mp4. Yukarıdaki 3 adımla seslendir (ad: sporcu, tarif: sporcu_icecegi.json),
  kayit.json'daki açıklamayla Buffer'da planla. Sessiz dosya yayınlanmaz.

## 2026-12-25 (12:13) — GEÇERLİ YÖN: GERÇEKÇİ, FOTOĞRAF ÜZERİNDEN
- Enes: "O WhatsApp konsepti olmasın. Ben sana birkaç fotoğraf bulayım, onların üzerinden ilerleyelim. Böyle realistik ilerleyelim."
- Gerçek yiyecek/içecek fotoğrafı kesilip hareketlendirilir, geçişler hızlı ve sinematik olur. Sohbet balonu ve çizim yok.
- Örnek (yeşil içecek) hazırlanıp Enes'e gösterildi, onayı bekleniyor. Onay gelmeden bu tarzda yayın planlanmaz.
- Reels 5 (balonlu sporcu içeceği) seslendirilmez ve yayınlanmaz.


## 2026-12-25 — SAYFANIN REELS KONSEPTİ (Enes: "Bunu konsept olarak belirle"; aynı gün 16:17'de genişletildi)
Bundan sonra bütün Reels'ler bu konseptle yapılır. Eski neon defter ve balon tarzı kullanılmaz.
Kod: pipeline/foto/icecek.py (motor), tarif/<ad>.json (içecek), ses.py, muzik.py, uret.py. Adım adım: pipeline/foto/REHBER.txt. Güncel devir: DEVIR.txt (depo kökü).

DEĞİŞMEYEN KURALLAR
1. Gerçek fotoğraf: malzemeler gerçek fotoğraftan kesilir. Çizim, mesaj balonu, sohbet ekranı, yapay zeka görseli yok.
   (Tek istisna: bardağa düşen küçük muz dilimi ile bardak ve içeceğin kendisi yeni tariflerde kodla üretilir.)
2. Hikâye yapılıştır: bitmiş içecek -> bardak boşalır, "baştan yapalım" -> malzemeler sırayla -> su/süt -> çek -> süsle -> bitmiş hâl.
3. Dil: "önce bir avuç ... at", "üstüne bir ... doğra", "yarım da ... koy", "azıcık da ... ekle". Ekran yazıları kalır.
4. Her malzemenin başına bir şey gelir. Her birinin ayrı ışığı olur. Sonra bardağa düşer ve orada birikir.
5. Malzeme düşünce DEĞERİ fırlar: büyük sayı + besin adı + kısa anlam; vitaminse günlük ihtiyaç çubuğu.
   DEĞER EKRANDA UZUN KALIR: malzeme sahnesi en az 3,7 sn (Enes, 16:17).
   Sayılar USDA değerinden, konan miktara göre. Günlük oran AB/TGK referansına göre. Uydurma puan yok.
6. SONDA (Enes, 16:50): "Al sana sabah detoksu", "al sana öğlen detoksu", "spordan önce birebir", "spordan sonra birebir" tarzı cümleler.
   İçeceğe göre biri seçilir, her videoda değişir. "Detoks mu? O iş karaciğerde" KULLANILMAZ. Alkolden sonra sahnesi kalır.
   Detoks yalnız içeceğin adı gibi kullanılır; "toksin atar, karaciğeri temizler, ayıltır" denmez. Spordan sonra protein azsa "yanına protein ekle" kalır.
7. Müzik: hareketli ama wellness (Enes, 16:17). muzik.py'nin kendi bestesi. Eski "Latin Lovers" kullanılmaz.
8. ENES'TEN ÖRNEK FOTOĞRAF İSTENMEZ (16:17). Claude fotoğrafı REHBER.txt'deki izinli kaynaklardan kendi bulur, lisansı yazar.
9. Akış sese uyar (REEL_SC). Süre 35-45 sn.
10. Enes videoyu görüp onaylamadan yayın yok.
- (2026-12-25) Reels 6 (yeşil) ve 7 (çilek) seslendirildi ve sese göre üretildi. Sınır cümleleri noktayla bölündü ("...destek olur. Ama ayıltmaz.", "Spordan sonra birebir. Yanına protein de ekle.").
  Yeşil ses 52,8 sn çıktı, 1.15 atempo ile 45,9 sn'ye indirildi (kredi harcanmadan). Enes onayı bekleniyor; yeşil için ayrıca fotoğraf izni.
- (2026-12-25 17:43, Enes) SONRAKİ VİDEOLARDA kapanış KISA: tek bilgi ver (ya sabah/öğlen detoksu ya alkolden sonra ya spordan önce ya spordan sonra; hangisi içeceğe en uygunsa).
  İkisini birden söyleme, diğer bilgi başka videoya kalsın. Reels 6-7 böyle kalır (deneme). Sonuca göre gerekirse geri dönülür.
- (2026-12-25) Paylaşım: günde 2 video devam. 25 Aralık özel saatler 18:30 ve 21:30.

- 26 Ara 2026 01:20 (Enes): Sonraki videolarda kanca cümlesi YOK. Video direkt tarifle açılır ("Önce bir kase çilek at, ..." gibi, malzeme + miktarla). Yayındaki/hazır Reels 6-7 böyle kalır.
- 26 Ara 2026 (motor): tarifte "kanca" yoksa ilk iki sahne 0 sn olur (seslendirme json'ına "kancasiz": true). Sıvı "sut": true ise süt opak beyaz akar, çekerken içecek rengine döner. Reels 8 portakal-havuç-hurma (sabah detoksu), Reels 9 böğürtlen-muz-süt (spordan sonra + protein tozu).
- 26 Ara 2026: Kancasız videoda 0,5. sn kare hareket bulanık; kapak (Buffer thumbnailOffset) 500 OLMAZ. Kapak = son "KAYDET" sahnesindeki net bardak karesi (video süresi - ~1,5 sn).

## 1 Oca 2027: SAYFA KOŞU SAYFASINA DÖNÜYOR (Enes)
- İçecek konsepti tutmadı (ort. izlenme 4-7 sn, ~110-130 görüntüleme). Kancalı ilk iki video en iyisiydi.
- Yeni konu: koşu ağırlıklı, arada genel spor. Enes video ÇEKMEZ.
- İçerik türleri: (1) kısa koşu/spor hikâyeleri 30-45 sn, arşiv fotoğrafı + Recep sesi + kanca; (2) kaydedilecek rehber carousel'leri; (3) Efsane mi gerçek mi. Her bilgi 2 güvenilir kaynak.
- Hesap @sagliklicecekler yeniden adlandırılacak (yeni hesap açılmayacak). Yapay zekâ görseli yok.
