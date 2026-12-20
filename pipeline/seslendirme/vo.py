import json, subprocess, sys, os
K = os.environ["ELEVENLABS_API_KEY"]; VOICE = "QAABwpMjK3YR9pYW5FDO"
def gen(text, out):
    if os.path.exists(out): return
    body = json.dumps({"text": text, "model_id": "eleven_v3", "language_code": "tr"})
    open("b.json", "w").write(body)
    r = subprocess.run(["curl", "-s", "-m", "120", "-D", out + ".h", "-o", out, "-w", "%{http_code}", "-X", "POST", "-H", f"xi-api-key: {K}", "-H", "Content-Type: application/json",
                        "--data", "@b.json", f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128"], capture_output=True, text=True)
    assert r.stdout == "200", (r.stdout, open(out, 'rb').read()[:300])
    # kullanım kaydı (gizli bilgi yok): ElevenLabs 'character-cost' başlığı -> pipeline/seslendirme/kullanim.jsonl
    cost = next((l.split(":", 1)[1].strip() for l in open(out + ".h") if l.lower().startswith("character-cost")), None)
    import datetime
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kullanim.jsonl"), "a") as lf:
        lf.write(json.dumps({"tarih": datetime.date.today().isoformat(), "dosya": out, "karakter": len(text), "kredi": int(cost) if cost and cost.isdigit() else None}, ensure_ascii=False) + "\n")
    os.remove(out + ".h")
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
name, video, total = sys.argv[1], sys.argv[2], float(sys.argv[3])
bed = sys.argv[4] if len(sys.argv) > 4 else video
segs = json.load(open(name + ".json"))
t_prev = 0; placed = []
for i, (start, text) in enumerate(segs):
    f = f"{name}_{i}.mp3"; gen(text, f); d = dur(f)
    t = max(start, t_prev + .08); placed.append((f, t)); t_prev = t + d
    print(f"{i} start {start} placed {t:.2f} dur {d:.2f} end {t_prev:.2f}  {text}")
print("END", round(t_prev, 2), "of", total)
# mix: video's audio at 0.35 + narration
inp = ["-i", video, "-i", bed] + sum([["-i", f] for f, _ in placed], [])
filt = "[1:a]volume=0.38[bed];" + "".join(f"[{i+2}:a]adelay={int(t*1000)}|{int(t*1000)},volume=1.0[v{i}];" for i, (_, t) in enumerate(placed))
filt += "[bed]" + "".join(f"[v{i}]" for i in range(len(placed))) + f"amix=inputs={len(placed)+1}:normalize=0:duration=first,alimiter=limit=0.95[a]"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + inp + ["-filter_complex", filt, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", name + "_sesli.mp4"], check=True)
print("ok")
