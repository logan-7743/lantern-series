# Episode 7: shared brief for scene builders

You build ONE scene of `ep07-script.md` as a finished video. The owner approved the script as written. Work only in `ep07/sceneN/` (your N). Never write to another scene's folder, `ep07/ref/`, `ep07/cand/` or any earlier episode.

## Read first, in this order
1. `skills/anime-scene/SKILL.md` and `skills/anime-scene/references/rejection-rules.md`
2. `ep01/qc-lessons.md` (all of it; the last entries are the newest)
3. `ep07-script.md`: the header, Continuity, your scene, "The fight", "Sound", "Bilibili cut", and the last rows of the scene before yours
4. `ep07/ref/README.md`: all of it. Exact strings, sheets by row, body sides, limb notes, and how contradictions in the script are settled
5. Scenes 5 and 6: `ep07/cand/README.md`
6. `skills/anime-review/SKILL.md` before you review your own frames

## Start

    bash ep07/ref/scripts/start_scene.sh N FROM CAP

It copies the newest Episode 6 scripts into your folder, points every path at `ep07/sceneN/`, sets the budget and puts this episode's voices in `tts.mjs`. Do not copy by hand: the old scripts carry absolute paths and would write into Episode 6. Read the lines it prints that still mention ep06.

| Scene | FROM | CAP (US$) | Calls in the script |
|---|---|---|---|
| 1 起床 | 8 | 2.10 | 22 |
| 2 提款 | 7 | 2.50 | 26 |
| 3 打断 | 7 | 2.50 | 26 |
| 4 听得懂 | 3 | 3.40 | 36 |
| 5 地图 | 3 | **3.71** | 46, of which 8 candidates are done |
| 6 站 | 3 | **3.21** | 40, of which 8 candidates are done |
| 7 打断了 | 7 | 2.30 | 24 |
| 8 换锁 | 8 | 1.80 | 18 |

The candidates cost US$1.18, taken off scenes 5 and 6 in equal halves (0.59 each). With the sheets (US$0.49) the most the episode can cost is US$23.19; the owner's limit is US$24. A cap is a hard stop: report before passing it.

The scripts copied are a pipeline, not a scene: `lines.src.json`, `times.py`, `shots.py` and the shot code in `render.py` and `audio.py` are yours to write. `lines.src.example.json` shows the format. Rate and style have to be given on every line; `tts.mjs` does not take them from `cast.json`.

## Which scenes can start now
All scenes, all rows. The owner chose the fight positions on Dec 30 (body lock C, single leg D, knee on belly D, stand-up C; see the top of `ep07/cand/README.md`). They set the pose for these rows:
- Scene 5: rows 10, 12 to 16 (body lock) and 19 to 21 (single leg)
- Scene 6: rows 1 to 4 (knee on belly) and 8, 9, 11 to 14 (stand-up)

Use the chosen drawing as the reference for every closer framing of the same moment.

## Pipeline
- Python is `venv/bin/python` in the project root. No other environment, no packages in temp folders. ffmpeg: add `/opt/homebrew/bin` to PATH. node: `~/.nvm/versions/node/v24.12.0/bin`.
- Images: `scripts/img.py`, medium quality. Log every call in `gen/spend.log`.
- Voices: `ep07/ref/cast.json`, Azure free tier, 20 requests a minute shared by all builders: back off and retry on 429.
- Never print or copy an API key.
- Shared graphics (clock, wall screen, 打断 card, blood): `ep07/ref/scripts/ui7.py`. Import it (`sys.path.insert(0, '<project>/ep07/ref/scripts')`); do not make your own version.
- Order: voices first and measured, then shot list, drawings, patches, code layers, sound, render, review.
- Drawings are 3:2, the frame is 16:9. Leave room in the order ("wide margins above the head and below the feet"), or widen the sides. Do not crop a fight drawing.

## Sound: the owner said the last episode's wind was far too loud
- The copied `audio.py` files have the corrected background levels. Keep them; do not turn a bed up.
- Background (train, gym hum, wall screen, bulb) about 30 dB under the voices. If it can be noticed under a line, it is too loud. No wind, except half a second in 2.9.
- **No single effect louder than the voices, hits included**, and no hit on a word. The script lets a hit peak above the voices for a tenth of a second; this brief is stricter and wins. The limiter in `audio.py` allows effects about 1 dB over the voice level: lower it so they stay at or under.
- Music at least 13 dB under every line. Fights are loud through hits and drums.
- **Hiss reads as wind.** The owner complained twice about Episode 6; the second time the wind was already 23 dB under the voices, and what they heard was panting made of filtered noise, 8 dB under them. In your `audio.py`, as the first line of each function body: `g *= 0.30` in `breath` (and any `breathe`), `0.45` in `swish`, `0.60` in `whoosh` and `scuff`. Keep breaths at least 18 dB under the voices, and never run panting for more than about two seconds without a break. Where the script asks for audible breath (scene 6, the silence), one or two single breaths may sit about 12 dB under.
- Two real silences: 4.16, and 6.11 to 6.12. The rib is one low thud, with no crack on top.
- **Every scene must pass the background check:**

      bash ep07/ref/scripts/check_scene.sh ep07/sceneN/sceneN.mp4 ep07/sceneN/sceneN.subs.json

  It runs `skills/anime-scene/scripts/check_background.py`, which stops with an error on a single scene's subs file unless it goes through this wrapper. Put the printed numbers in `review.md`.

## The milder Bilibili version, in the same pass
Do not render a second version unless asked. Make it possible without redrawing:
- **Blood is a separate code layer** (`ui7.blood(..., on=...)`). No drawing contains blood. The tissue in scene 8 is drawn clean white.
- One switch, `BILI = False`, at the top of `render.py`, for blood, cards, HUD strings, wall comments and the impact star instead of the rib. Render one still per changed row with it on, into `qc/bili/`.
- Record these with your other voices, same settings, checked the same way, into `sceneN/audio/bili/` as `ROW.mp3`, `ROW.wav` and the word and viseme timings:

| Row | Voice | Text |
|---|---|---|
| 1.13 | 安守仁 | 师父，教我打吧。我想鹰！ |
| 1.14 | 白师父 | 鹰？鹰爪功？这个我会。 |
| 2.13 | 前台 | 受伤了，本馆不负责，不退款，不删视频。听懂了吗？ |
| 5.14 | 安守仁 (EN) | …oh, no. that dǎduàn. (the word as in the full line) |
| 6.17 | 安守仁 | 我……鹰了！！ |
| 6.19 | 陆野 | ……飞远一点。 |
| 8.4a | 安守仁 (EN) | …son of a gun fixed my chair. |

The other rows of that table in the script are picture only (1.14 card, 4.15 star, 6.18 comment, HUD in 2.14). 5.12 is the same in both.

## First frame
Scene 1 opens on 白师父's face filling the picture, at full brightness on frame 0: no fade, no black, no title. He speaks inside the first second, with the big caption up. The other scenes start on a cut, no fade.

## One heavy job at a time
This Mac has crashed under load. Take the shared lock for every full render, encode or full decode, and always release it, including when the render fails (`render_all.sh` does this already):

    L=ep02/.render.lock   # from the project root
    until mkdir "$L" 2>/dev/null; do sleep 5; done
    trap 'rmdir "$L"' EXIT
    <render>

Never remove a lock you did not take.

**The hold comes first.** Other jobs on this Mac with a deadline sometimes need the lock. While the file `ep02/.render.hold` exists, do not take the lock: use `until [ ! -e ep02/.render.hold ] && mkdir "$L" 2>/dev/null; do sleep 5; done`, in `render_all.sh` too. Do not create or remove that file. Drawings, voices, stills and other light work go on as usual.

**Quiet.** The owner may be in a meeting: play no sound, open no window, no media file, no image viewer.

**Disk.** About 10 GB is free for everything. No scene folder over 450 MB: keep one final and one clean video, delete your own old versions and raw frames, stream frames into ffmpeg. Check `df -h .` before each render; stop and report under 3 GB free.

## What gets a scene rejected
- Glasses, HUD, ping or status corner on Logan from 3.14 (after the handover) to 7.5.
- Rib, nostril, kicking leg, planted hand or planted foot on the wrong side. The gold barrel anywhere but the wearer's RIGHT temple arm.
- Extra or missing limbs; a black glove on 陆野 or a white one on Logan; two mouths.
- A clock that disagrees with the script, runs backward, or differs between the wall and the corner.
- Blood in a drawing. Text, ropes or logos drawn by the image model.
- Real shapes changed by a warp, crossfades between two poses, a figure cut from its sheet and pasted on a set.
- Cards over a face or hair. Sweat or marks floating beside a head: anchor them to a measured point on the skin.
- A framing held past four seconds with nothing to cut to. Fight rows: nothing still for more than half a second, except the two written silences, and there the camera still moves. Check with ffmpeg `freezedetect`.
- An English word in CAPITALS sent to a voice: it gets spelled out. Capitals are for captions only.
- A choke, guard, triangle, leg lock or double leg: the script rules them out.

Tone is the top of TV-14: keep the swearing and the rude jokes as written.

## Deliver in `ep07/sceneN/`
`sceneN.mp4` (captions), `sceneN.clean.mp4` (no captions), `sceneN.subs.json`, `review.md`, `gen/`, `audio/` with a music-free stem and `audio/bili/` where the table above names your scene, `scripts/`, `prompts/`, `qc/`. Size, frame rate and audio format as `ep06/scene3/scene3.mp4`.

Look at full-size frames from the FINAL encoded file, one per shot at least, not only at the drawings. Decode the file end to end with 0 errors.

## Do not
Use git, `az`, ElevenLabs or a browser; start other agents; delete anything you did not make; send a photo of a real person anywhere.

## Report
Path and length; every departure from the script and why; weak spots, stated plainly; background numbers; lines to listen to (you cannot hear: say what was checked by transcription and pitch); image calls and cost.
