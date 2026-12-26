"""TEK PARÇA SESLENDİRME (Enes, 10 Aralık: parça parça cümleler kesik duyuluyordu; ayrıca 'az konuşturma, konuşsun').
Bütün anlatım TEK seferde üretilir (doğal akış, kesik yok); ElevenLabs /with-timestamps ile her sahnenin cümlesinin
başladığı an bulunur ve Reels'in sahne zamanları (SC) sese göre kurulur. Video sese uyar, ses videoya kırpılmaz.

Kullanım:
  1) pipeline/seslendirme/<ad>.json:  {"sahneler": ["kanca cümlesi", "adım 1 ...", ..., "kapanış cümlesi"], "cta_min": 4.5}
     (sahne sayısı = reel betiğindeki SC uzunluğu; her sahnenin metni o sahnede söylenecek 1-3 cümle)
  2) ELEVENLABS_API_KEY=... python3 tek.py <ad>            -> <ad>.mp3 + <ad>_sc.json (sahne zamanları)
  3) REEL_SC=<ad>_sc.json python3 reel<n>.py sessiz.mp4     -> video yeni zamanlarla render edilir (betik REEL_SC'yi okur)
  4) python3 tek.py <ad> --mix sessiz.mp4 /home/claude/carousel/reel<n>_frames/audio.wav cikti.mp4
Ses, ayar ve model posted.json schedule.seslendirme'den (VOICE aşağıda; ses değişince burayı da güncelle)."""
import json, os, sys, base64, subprocess, datetime, urllib.request

VOICE = "QAABwpMjK3YR9pYW5FDO"   # Recep (Enes, 10 Aralık)
MODEL = "eleven_v3"
LEAD = 0.15                       # ses videonun 0,15. saniyesinde başlar
MIN_SCENE = 1.4
HERE = os.path.dirname(os.path.abspath(__file__))


def tts(text, out_mp3):
    key = os.environ["ELEVENLABS_API_KEY"]
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps({"text": text, "model_id": MODEL, "language_code": "tr"}).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        cost = r.headers.get("character-cost")
        d = json.loads(r.read())
    open(out_mp3, "wb").write(base64.b64decode(d["audio_base64"]))
    with open(os.path.join(HERE, "kullanim.jsonl"), "a") as lf:
        lf.write(json.dumps({"tarih": datetime.date.today().isoformat(), "dosya": out_mp3, "karakter": len(text),
                             "kredi": int(cost) if cost and cost.isdigit() else None}, ensure_ascii=False) + "\n")
    return d["alignment"]


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


def make(name):
    cfg = json.load(open(name + ".json"))
    parts = [p.strip() for p in cfg["sahneler"]]
    text = " ".join(parts)
    if not os.path.exists(name + ".mp3") or not os.path.exists(name + "_align.json"):
        al = tts(text, name + ".mp3")
        json.dump(al, open(name + "_align.json", "w"))
    al = json.load(open(name + "_align.json"))
    starts_t = al["character_start_times_seconds"]
    # her sahne metninin ilk karakterinin sesteki zamanı
    idx, pos = [], 0
    for p in parts:
        idx.append(pos); pos += len(p) + 1
    spoken = [starts_t[min(i, len(starts_t) - 1)] for i in idx]
    end_audio = dur(name + ".mp3")
    sc, t = [], 0.0
    for k in range(len(parts)):
        a = 0.0 if k == 0 else max(spoken[k] + LEAD - 0.1, t + (cfg["min"][k - 1] if "min" in cfg else MIN_SCENE))   # min: sahne basina en kisa sure
        if k: sc[-1][1] = round(a, 2)
        sc.append([round(a, 2), None]); t = a
    sc[-1][1] = round(max(end_audio + LEAD + 0.6, sc[-1][0] + cfg.get("cta_min", 4.0)), 2)
    if cfg.get("kancasiz"):   # Enes 26 Ara: kanca yok; motorun kanca + bastan sahneleri 0 sn
        sc = [[0.0, 0.0], [0.0, 0.0]] + sc
    json.dump(sc, open(name + "_sc.json", "w"))
    print("ses", round(end_audio, 2), "sn; video", sc[-1][1], "sn; sahneler", [s[0] for s in sc])


def mix(name, video, bed, out):
    d = int(LEAD * 1000)
    filt = f"[1:a]volume=0.38[bed];[2:a]adelay={d}|{d},volume=1.0[v];[bed][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", bed, "-i", name + ".mp3", "-filter_complex", filt,
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print("ok", out, round(dur(out), 2), "sn")


if __name__ == "__main__":
    if "--mix" in sys.argv:
        i = sys.argv.index("--mix"); mix(sys.argv[1], sys.argv[i + 1], sys.argv[i + 2], sys.argv[i + 3])
    else:
        make(sys.argv[1])
