#!/bin/bash
# Mixkit'ten gerçek ses kayıtlarını indirir (Mixkit Sound Effects Free License: ticari kullanım serbest, atıf gerekmez;
# dosyaların kendisi tek başına yeniden dağıtılamaz -> bu yüzden ses dosyaları depoya konmaz, her çalışmada indirilir).
set -e
D="$(cd "$(dirname "$0")" && pwd)"; cd "$D"
get() { curl -sL -m 30 -A "Mozilla/5.0" -o "$2" "https://assets.mixkit.co/active_storage/sfx/$1/$1-preview.mp3"; }
get 2834 buz.mp3          # Dropping ice into a glass
get 2829 dokme.mp3        # Pouring drink with ice
get 125  dokme_kavanoz.mp3 # Liquid poured in a jar with ice
get 1809 kapak.mp3        # Spice jar open
get 2936 kadeh.mp3        # Wine glass clink
get 1490 vuus.mp3         # Fast whoosh transition
get 3005 pop.mp3          # Explainer video pops whoosh light pop
get 135  _calkalama_kaynak.mp3  # Shaking jelly liquid on a plastic box (çalkalama ritmi)
curl -sL -m 60 -A "Mozilla/5.0" -o muzik.mp3 "https://assets.mixkit.co/music/39/39.mp3"   # Latin Lovers (Mixkit Stock Music Free License)
get 2833 kopuk_dokme.mp3   # Pouring soda in a glass (köpüklü döküm)
get 154  serefe.mp3        # A couple of glasses clink
curl -sL -m 60 -A "Mozilla/5.0" -o muzik_yilbasi.mp3 "https://assets.mixkit.co/music/911/911.mp3"   # Let's All Dance This Christmas (Mixkit Stock Music Free License)
get 1311 plop.mp3          # Water splash (malzeme düşme)
get 3000 fokur.mp3         # Liquid bubble (kısık ateşte fokurdama)
curl -sL -m 60 -A "Mozilla/5.0" -o muzik_kis.mp3 "https://assets.mixkit.co/music/503/503.mp3"   # Christmas Jazz (Mixkit Stock Music Free License)
if [ -f /home/claude/carousel/make_shake.py ]; then python3 /home/claude/carousel/make_shake.py "$D"; else ffmpeg -y -loglevel error -stream_loop 8 -i _calkalama_kaynak.mp3 -t 6 -ar 48000 calkalama.wav; fi
python3 "$D"/../pipeline/foto/muzik.py "$D"/muzik_wellness.wav   # kendi bestemiz: Reels fon müziği
python3 "$D"/sayfa_uret.py "$D"/sayfa.wav 2>/dev/null || echo "sayfa.wav atlandı (Reels için gerekmez)"   # geçiş sesi (sentez)
echo "sesler hazır"
