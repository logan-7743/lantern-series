# Episode 9: shared brief for scene builders

You build ONE scene of `ep09-script.md` as a finished video. The owner approved the script as written, with at most US$18 of drawings for the whole episode. Work only in `ep09/sceneN/` (your N). Never write to another scene's folder, `ep09/ref/`, `ep09/cand/` or any earlier episode.

## Read first, in this order
1. `skills/anime-scene/SKILL.md` and `skills/anime-scene/references/rejection-rules.md`
2. `ep01/qc-lessons.md` (all of it; the last entries are the newest)
3. `ep09-script.md`: the header, Continuity, your scene, "Positions to draw", "Sound", "Bilibili cut", and the last rows of the scene before yours
4. `ep09/ref/README.md`: all of it. Strings, sheets by row, body sides, counters, who makes the shared drawings, and how contradictions in the script are settled. Look at `ep09/ref/ui9_demo.jpg`
5. Scenes 4 and 7: `ep09/cand/README.md`
6. `skills/anime-review/SKILL.md` before you review your own frames

## Start

    bash ep09/ref/scripts/start_scene.sh N FROM CAP

It copies a finished Episode 8 scene's scripts into your folder, points every path at `ep09/sceneN/`, sets the budget, and puts in this episode's tested `tts.mjs`, `stt.mjs` and `f0.py`. Do not copy by hand: the scripts would write into Episode 8.

| Scene | FROM (Episode 8 scene) | Why that one | CAP (US$) | Calls in the script |
|---|---|---|---|---|
| 1 豆腐 | 1 | full-frame opening line, comedy faces, inserts, title | 1.85 | 20 |
| 2 四声 | 3 | a lesson, tones, 大妈's slapstick | 2.75 | 25 + 4 for the second punch set |
| 3 替身 | 4 | talk, phones, posters, English lines | 1.85 | 20 |
| 4 停 / 疼 | 6 | fight, drums | 2.15 | 24 |
| 5 地址 | 5 | crowd, live comments, spinning counter | 1.60 | 17 |
| 6 成交 | 9 | Rex on the phone, messages | 1.60 | 17 |
| 7 真可爱 | 7 | impact, freeze, silence | 2.40 | 27 (the four punches are scene 2's) |
| 8 陪 | 8 | night, two people, papers, piano | 1.55 | 17 |

The caps add up to US$15.75. Sheets and candidates cost US$1.76 (their cap was 2.00), so the episode cannot pass US$17.75. A cap is a hard stop: report before passing it. It counts rejected drawings and patches too.

What is copied is a pipeline, not a scene: `lines.src.json`, `times.py`, `shots.py`, the prompts and the shot code in `render.py` and `audio.py` are yours to write. `lines.src.example.json` shows the format. Lines that open an Episode 8 drawing (`set_roof_day.png`, `leizong.png`, `cand/fall_*.png`, and in scene 1's `shots.py` a file of `ep08/scene4`) will fail until you take them out: they belong to the old scene. Scene 6 has no end card: take out what remains of it, and scene 8 adds `ui9.words_screen` and `ui9.end_screen`.

**No absolute paths.** The repo is public. The copied files find the project from their own place (`_R` in Python, `$ROOT` in shell). Keep it so in everything you write, job files included: a search for the home folder's path in `ep09/sceneN` must find nothing. Give `img.py` paths relative to the project root and run it from there.

## Which scenes can start now
Scenes 1, 2, 3, 5, 6 and 8: all rows. **Scene 2 first draws the K set (铁兰's four moves in fight kit)**, because scenes 4 and 7 wait for it. **Scene 1 draws the belt on the press early**: scenes 3 and 5 use it.

**These rows must wait for the owner's choice of fight drawings:**
- scene 4 rows 6 and 8, and every closer framing of the same hold in rows 9 to 13 (row 7 is 丝雨 alone: free);
- scene 7 rows 9 and 10, and every closer framing of them. Rows 1 to 8 and 11 to 17 are free: 7.11, the two of them on the mat, can be drawn now.

Until the letters are written at the top of `ep09/cand/README.md`, do not spend an image call on those rows. Everything else in the two scenes goes ahead: voices, sound, the shot list with the recommended drawings as stand-ins. Do not render a final file with stand-ins in it.

**Waiting for another scene's drawing.** The table "The shared drawings" in `ref/README.md` gives the path and the marker file of each. The maker writes the marker only after looking at the drawing at full size and checking arm, leg and side. If it is not there when you need it, go on with something else, use a stand-in, and look again before your final render. Do not draw it yourself. Never mirror it.

## Pipeline
- Python is `venv/bin/python` in the project root. No other environment, no packages in temp folders. ffmpeg: add `/opt/homebrew/bin` to PATH. node: `~/.nvm/versions/node/v24.12.0/bin`. `source ep09/sceneN/scripts/env.sh` sets all of it (run it in bash).
- Images: `scripts/img.py`, medium quality. It logs every call in `gen/spend.log`. Look at every drawing at full size before accepting it, and say to yourself which arm, which leg, which side.
- Voices: `ep09/ref/cast.json`, Azure free tier, 20 requests a minute shared by all builders: back off and retry on 429.
- Never print or copy an API key.
- Shared graphics: `ep09/ref/scripts/ui9.py`. Import it (`sys.path.insert(0, _R + '/ep09/ref/scripts')`); do not make your own version of anything in it. If something is missing, make it in your own folder and say so in your report.
- Order: voices first and measured, then shot list, drawings, patches, code layers, sound, render, review.
- Drawings are 3:2, the frame is 16:9. Leave room in the order ("wide margins above the head and below the feet"), or widen the sides. Do not crop a fight drawing.

## Sound
- Background (steam, mill, night yard, market) about 30 dB under the voices. If it can be noticed under a line, it is too loud. The owner has said twice that the wind was far too loud: no wind and no hiss bed anywhere. The steam is a few soft bubbles, not noise. The mill is a low stone rumble with gaps, and it stops when somebody speaks.
- **No single effect louder than the voices, hits included**, and no hit on a word. Lower the limiter in `audio.py` if it lets effects over.
- **The lesson of Episode 8: a hit must feel hard without being louder.** Hardness comes from what is round it: 80 to 120 ms of nothing before it, contact drawing and sound on the same frame, one impact frame, a jolt of the whole frame that dies in four frames, 2 or 3 still frames, low weight, and nothing else in its first 0.15 s. How to, in `ref/README.md`, "The rhythm".
- **The combination is one shared sound** (tap, soft swish, heavy thud, one beat apart): `ep09/ref/sound/` and `ref/scripts/combo.py`. Scenes 2, 4 and 7 use it unchanged. Do not make your own.
- Music at least 13 dB under every line.
- **Hiss reads as wind.** As the first line of each function body in `audio.py`: `g *= 0.30` in `breath` (and any `breathe`), `0.45` in `swish`, `0.60` in `whoosh` and `scuff`. Many copied files have these already, and some have only part: check each one, do not apply any twice. Breaths at least 18 dB under the voices, and never more than about two seconds of panting without a break. The breath in the cold air of scene 7 is a picture, not a sound.
- Drums: scene 4 from row 2, out at row 14. Scene 7: NO music until row 5, drums from 5 to 10, then silence for 11 ("nobody breathes") and 12.
- Rex's calls (scene 6): nothing behind him, no music, no room. His lines go through the phone filter.
- Scene 8: one soft piano from row 8, out under the last line. No other music in the scene. Logan's mother is a voice message: phone filter, no line hiss.
- **Every scene must pass the background check:**

      bash ep09/ref/scripts/check_scene.sh ep09/sceneN/sceneN.mp4 ep09/sceneN/sceneN.subs.json

  Put the printed numbers in `review.md`, with the loudest 0.1 s of the voices and of the effects.

## The milder Bilibili version, in the same pass
Do not render a second version unless asked. Make it possible without redrawing:
- One switch, `BILI = False`, at the top of `render.py`, for cards and comments. Render one still per changed row with it on, into `qc/bili/`.
- Record the changed lines with your other voices, same settings, checked the same way, into `sceneN/audio/bili/` as `ROW.mp3`, `ROW.wav` and the word and viseme timings.

| Row | Full cut | Milder: voice | Milder: picture |
|---|---|---|---|
| 1.6 | 我最爱吃铁兰的豆腐 | the same line | the same |
| 1.8 | 是占她便宜。用手。 | 丝雨: `"吃她的豆腐"……是占她便宜的意思。` | `CARDS['1.8b']` |
| 2.12 | 我要跟你上床！ | 安守仁: `我准备好了！我要跟你上船！` | caption: I want to get on a BOAT with you! |
| 2.13 | 上场！是上场！！ | the same line | `CARDS['2.13b']`: 上船 shàngchuán = to board a boat ✗ |
| 5.6 | 差一个字就进去了 / 豆腐硬不硬？ | the same line | `COMMENTS_BILI`: 差一个字就完了 / 好吃吗？ |
| 6.1 to 6.7 | the threat to the shop | the same | the same; the Chinese captions of Rex's English lines stay as soft as in the script |
| 8 | 签证 | nothing changes | nothing changes |

Mouth shapes: 上床 and 上船 are close enough for the same patches; 1.8 is shorter, so its shot needs an end that can be cut.

## First frame
Scene 1 opens on Logan's face filling the picture, radiant, at full brightness on frame 0: no fade, no black, no title. He speaks inside the first second, with the giant caption up (你好！我来挨打！). The other scenes start on a cut, no fade. Scene 5 ends on a hard cut from the belt. Scene 8 ends on black with the end card.

## One heavy job at a time
This Mac has crashed under load. Take the shared lock for every full render, encode or full decode, and always release it, including when the render fails (`render_all.sh` does this already). From the project root:

    L=ep02/.render.lock
    until [ ! -e ep02/.render.hold ] && mkdir "$L" 2>/dev/null; do sleep 5; done
    trap 'rmdir "$L"' EXIT
    <render>

**The hold comes first.** While the file `ep02/.render.hold` exists, do not take the lock. Do not create or remove that file, and never remove a lock you did not take. Drawings, voices, stills and other light work go on as usual.

**Quiet.** The owner may be in a meeting: play no sound, open no window, no media file, no image viewer.

**Disk.** Space is short: it was between 6 and 13 GB free when this was written. Check `df -h .` before each render and stop and report under 4 GB free. Some copied `render_all.sh` files refuse under 5 GB and some do not look at all: look yourself. No scene folder over 200 MB: keep one final and one clean video, delete your own old versions, raw frames and temp files, stream frames into ffmpeg. Delete nothing you did not make.

## What gets a scene rejected
- Glasses on Logan where the table in `ref/README.md` says none, or missing where it says on. The gold barrel anywhere but the wearer's RIGHT temple arm.
- Rib, tape or front foot on the wrong side. 铁兰 touching his right side, except with one knuckle in 2.7.
- The wrong fist on a tone, or a gold mark that does not follow the fist (the head, for ˇ).
- Logan's right arm above his shoulder. Logan on top of 铁兰.
- Extra or missing limbs; two mouths. 铁兰 in the apron in a fight, or in fight kit in the shop.
- 铁兰 with an expression before 7.17.
- A counter that disagrees with the script: 钱够, 签证, 真的听懂, 第38下, 第7次, 第100次.
- The poster missing from the yard wall after 3.15, or there before it. 怜 written on the mat.
- Text or logos drawn by the image model.
- Real shapes changed by a warp, crossfades between two poses, a figure cut from its sheet and pasted on a set, a mirrored fight drawing.
- Cards over a face or hair. Sweat, steam or marks floating beside a head: anchor them to a measured point on the skin.
- A framing held past four seconds with nothing to cut to. Fight rows: nothing still for more than half a second, except the written silences (4.8, 7.11, 7.17), and there the camera still moves. Check with ffmpeg `freezedetect`.
- An English word in CAPITALS sent to a voice: it gets spelled out. Capitals are for captions only.
- A hit louder than the voices. A hit without weight.

Tone is the top of TV-14: keep the rude jokes as written. Nobody is laughed at for being a woman, small or Chinese: the joke is always Logan's tones. Rex is polite; that is what is wrong with him.

## Deliver in `ep09/sceneN/`
`sceneN.mp4` (captions), `sceneN.clean.mp4` (no captions), `sceneN.subs.json`, `review.md`, `gen/`, `audio/` with a music-free stem and `audio/bili/` where the table above names a new voice line (scenes 1 and 2), `scripts/`, `prompts/`, `qc/`. Size, frame rate and audio format as `ep08/scene8/scene8.mp4`.

Look at full-size frames from the FINAL encoded file, one per shot at least, not only at the drawings. Decode the file end to end with 0 errors.

## Do not
Use git, `az`, ElevenLabs or a browser; start other agents; delete anything you did not make; send a photo of a real person anywhere.

## Report
Path and length; every departure from the script and why; weak spots, stated plainly; background numbers; lines to listen to (you cannot hear: say what was checked by transcription and pitch); image calls and cost. Scenes 1 and 2: say that the shared drawings and their markers are written.
