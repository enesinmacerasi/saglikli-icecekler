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


## 2026-12-25 (15:56) — SAYFANIN REELS KONSEPTİ (Enes: "Bunu konsept olarak belirle")
Bundan sonra bütün Reels'ler bu konseptle yapılır. Eski neon defter ve balon tarzı kullanılmaz.
Örnek ve kod: pipeline/foto/ (yesil.py, ses.py, uret.py). Fotoğraf varlıkları depoda YOK, Enes'in verdiği devir paketindedir (varlik klasörü).

DEĞİŞMEYEN KURALLAR
1. Gerçek fotoğraf: malzemeler gerçek fotoğraftan kesilir. Çizim, mesaj balonu, sohbet ekranı, yapay zeka görseli yok.
2. Hikâye yapılıştır: bitmiş içecek -> bardak boşalır, "baştan yapalım" -> malzemeler sırayla -> su/süt -> çek -> süsle -> bitmiş hâl.
3. Dil: "önce bir avuç ... at", "üstüne bir ... doğra", "yarım da ... koy", "azıcık da ... ekle". Ekran yazıları kalır.
4. Her malzemenin başına bir şey gelir: dilimlenir, bölünür, doğranır, yıkanır. Her birinin ayrı ışığı/rengi olur. Sonra gerçekten bardağa düşer ve orada birikir.
5. Malzeme düşünce DEĞERİ fırlar: büyük sayı + besin adı + kısa anlam; vitaminse günlük ihtiyaç çubuğu.
   Sayılar USDA değerinden, konan miktara göre hesaplanır. Günlük oran AB/TGK beslenme referans değerine göre (C 80 mg, K 75 mcg).
   Uydurma puan yazılmaz ("bağışıklık puanı 9" gibi). "Bağışıklığa destek" yalnızca C vitamini gibi izinli beyanı olan besinde kullanılır; "bağışıklığı güçlendirir, hastalıktan korur" denmez.
6. Sonda: bardağın toplam değerleri, ne zaman içileceği, neye YETMEDİĞİ (sınır), "Kaydet, markette lazım olur".
7. Süre 27-35 sn. Akış sese uyar (REEL_SC). Efektler sesler/ klasöründeki gerçek kayıtlardır.

ÜRETİM (sesli)
  cd pipeline/seslendirme && ELEVENLABS_API_KEY=... python3 tek.py yesil      (tek sefer; anahtar dosyaya, commit'e, mesaja yazılmaz)
  cd ../foto && python3 uret.py ../seslendirme/yesil_sc.json /tmp/yesil.mp4   (6-9 dk, arka planda; yarıda kalırsa aynı komut devam eder)
  cd ../seslendirme && python3 tek.py yesil --mix /tmp/yesil.mp4 /tmp/yesil_ses.wav ../../satis/reel-6-yesil-icecek.mp4
  Önce kareleri kontrol et: cd ../foto && REEL_SC=../seslendirme/yesil_sc.json python3 yesil.py k /tmp/k.png 1 3 5 8 11 14 17 20 25

YENİ İÇECEK
  yesil.py bu içeceğe özeldir. Yeni içecekte: Enes'ten malzemelerin TAM göründüğü, büyük boy, kullanım izni olan fotoğraflar istenir;
  arac/sam.py ile malzemeler kesilir, arac/up.py ile 4 kat netleştirilir; yesil.py kopyalanıp O (kesimler), olay() (malzemeye ne olduğu),
  ekle() (bardağa düşen parçalar), DEG (değerler), AW (yazılar), OZ (özet) ve gerekiyorsa bardak ölçüleri (SOL, SAG) değiştirilir.
