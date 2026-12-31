# Episode 8: shared brief for scene builders

You build ONE scene of `ep08-script.md` as a finished video. The owner approved the script as written, with at most US$24 of drawings for the whole episode. Work only in `ep08/sceneN/` (your N). Never write to another scene's folder, `ep08/ref/`, `ep08/cand/` or any earlier episode.

## Read first, in this order
1. `skills/anime-scene/SKILL.md` and `skills/anime-scene/references/rejection-rules.md`
2. `ep01/qc-lessons.md` (all of it; the last entries are the newest)
3. `ep08-script.md`: the header, Continuity, your scene, "The fight", "Sound", "Bilibili cut", and the last rows of the scene before yours
4. `ep08/ref/README.md`: all of it. Exact strings, sheets by row, body sides, dummies, and how contradictions in the script are settled. Look at `ep08/ref/ui8_demo.jpg`
5. Scenes 6 and 7: `ep08/cand/README.md`
6. `skills/anime-review/SKILL.md` before you review your own frames

## Start

    bash ep08/ref/scripts/start_scene.sh N FROM CAP

It copies a finished Episode 7 scene's scripts into your folder, points every path at `ep08/sceneN/`, sets the budget, and puts in this episode's tested `tts.mjs`, `stt.mjs` and `f0.py`. Do not copy by hand: the old scripts carry absolute paths and would write into Episode 7.

| Scene | FROM (Episode 7 scene) | Why that one | CAP (US$) | Calls in the script |
|---|---|---|---|---|
| 1 火了 | 1 | full-frame opening line, slapstick, inserts | 1.90 | 20 |
| 2 红了 | 2 | comedy talk, cards, Bilibili lines | 2.30 | 24 |
| 3 三招 | 8 | bulb light, 白师父, quiet ending | 2.65 | 28 |
| 4 假 | 7 | phones, messages, money | 1.90 | 20 |
| 5 上来 | 3 | crowd, live screen on a drawing | 2.65 | 28 |
| 6 左勾拳 | 5 | fight | 3.60 | 36 |
| 7 假戏真做 | 6 | impact, freeze, silence | 2.50 | 26 |
| 8 纸飞机 | 8 | night, two people, papers | 1.90 | 20 |
| 9 十天 | 8 | messages, Rex on the phone, end card | 2.15 | 22 |

The caps add up to US$21.55. With the sheets and candidates (US$2.09) the most the episode can cost is US$23.64. A cap is a hard stop: report before passing it.

What is copied is a pipeline, not a scene: `lines.src.json`, `times.py`, `shots.py` and the shot code in `render.py` and `audio.py` are yours to write. `lines.src.example.json` shows the format. New in this episode: rate, pitch and style left out of a line come from the voice table in `tts.mjs`. Scripts copied from scenes 3 and 5 look for `set_ring.png`, which is an Episode 7 drawing: take those lines out.

**No absolute paths.** The repo is public. The copied files find the project from their own place (`_R` in Python, `$ROOT` in shell). Keep it so in everything you write: `grep -rn "/Users/" ep08/sceneN/scripts` must find nothing, job files included. Give `img.py` paths relative to the project root and run it from there, or build them with `_R` at run time.

## Which scenes can start now
Scenes 1, 2, 3, 4, 5, 8 and 9: all rows.

**These rows must wait for the owner's choice of fight drawings:** scene 6 rows 4, 10 and 13, and scene 7 rows 1 to 3. Until the choice is written at the top of `ep08/cand/README.md`, do not spend an image call on them or on any closer framing of the same moment (陆野 on his knees at the end of 6.4, the turned head in 6.11, Logan down in 6.14). Everything else in those two scenes can go ahead: voices, sound, the shot list with stand-in frames from the recommended drawings, and every other drawing.

## Pipeline
- Python is `venv/bin/python` in the project root. No other environment, no packages in temp folders. ffmpeg: add `/opt/homebrew/bin` to PATH. node: `~/.nvm/versions/node/v24.12.0/bin`. `source ep08/sceneN/scripts/env.sh` sets all of it.
- Images: `scripts/img.py`, medium quality. Log every call in `gen/spend.log`. Look at every drawing at full size before accepting it.
- Voices: `ep08/ref/cast.json`, Azure free tier, 20 requests a minute shared by all builders: back off and retry on 429.
- Never print or copy an API key.
- Shared graphics: `ep08/ref/scripts/ui8.py`. Import it (`sys.path.insert(0, _R + '/ep08/ref/scripts')`); do not make your own version of anything in it. If something is missing, make it in your own folder and say so in your report.
- Order: voices first and measured, then shot list, drawings, patches, code layers, sound, render, review.
- Drawings are 3:2, the frame is 16:9. Leave room in the order ("wide margins above the head and below the feet"), or widen the sides. Do not crop a fight drawing.

## Sound: the owner said the wind was far too loud, twice
- The copied `audio.py` files have the corrected background levels. Keep them; do not turn a bed up.
- Background (rooftop air, city, bulb, crowd) about 30 dB under the voices. If it can be noticed under a line, it is too loud. The roof has NO wind bed and no hiss bed. 8.1 asks for "a light wind": half a second of low, dark air at most, then nothing.
- **No single effect louder than the voices, hits included**, and no hit on a word. Lower the limiter in `audio.py` if it lets effects over.
- Music at least 13 dB under every line. Fights are loud through hits and drums.
- **Hiss reads as wind.** What the owner heard as wind was panting made of filtered noise. In your `audio.py`, as the first line of each function body: `g *= 0.30` in `breath` (and any `breathe`), `0.45` in `swish`, `0.60` in `whoosh` and `scuff`. Some copied files have these already: check, do not apply them twice. Keep breaths at least 18 dB under the voices, and never run panting for more than about two seconds without a break (雷总 in 5.10, the stairs in 7.8). Water (1.3, 2.17) is a short splash and drips, not a noise bed.
- The airliner in 9.8 is a low rumble under 200 Hz, never white noise.
- Real silence: scene 7 rows 4 to 9 (no music, no bed; only the sheet, a hand, the voices). 4.1 is quiet.
- Drums from 6.4 to the end of 7.3. One soft piano in scene 8. The hook to the rib is one low thud with no crack on top.
- **Every scene must pass the background check:**

      bash ep08/ref/scripts/check_scene.sh ep08/sceneN/sceneN.mp4 ep08/sceneN/sceneN.subs.json

  Put the printed numbers in `review.md`.

## The milder Bilibili version, in the same pass
Do not render a second version unless asked. Make it possible without redrawing:
- One switch, `BILI = False`, at the top of `render.py`, for cards, HUD strings, comments, poster, tube label, headline and the drop of blood. Render one still per changed row with it on, into `qc/bili/`.
- Blood is a code layer (6.11 only). No drawing contains blood.
- Record these with your other voices, same settings, checked the same way, into `sceneN/audio/bili/` as `ROW.mp3`, `ROW.wav` and the word and viseme timings:

| Row | Voice | Text |
|---|---|---|
| 1.8 | 安守仁 | ……鹰哥是谁？ |
| 2.9 | 品牌经理 | 鹰哥！！我们想请您代言！ |
| 2.10 | 安守仁 | "生……发……霜。""发"是头发？……防晒霜！！ |
| 2.16 | 丝雨 | 守仁。那不是防晒的。是长头发的。 (长 is zhǎng) |
| 4.2 | 安守仁 | "鹰哥……假……"放假的假！我们放假了！！ |
| 4.14 | 品牌经理 | 鹰哥！我们不介意！假的也行！我们的也是假的！ |
| 7.7 | 瘦哥 | ……你把白师父打倒了。我妈最喜欢他。 |

Picture only:

| Row | Milder |
|---|---|
| 1.7 | comment `鹰哥！！！` |
| 2.10, 2.12, 2.14 | tube `生发霜` (`ui8.tube_label(bili=True)`); same drawings |
| 2.16 | card `CARDS['2.16b']` |
| 4.2, 4.4 | headline `【鹰哥踢馆是假赛】` |
| 4.15 | the same line; he pulls his own hair to prove it: draw that hand once as a separate patch |
| 5.1 | `ui8.street_poster_bili()` |
| 6.11 | he touches his lip, no blood |
| 9.1 to 9.5 | keep. Also one still of the fallback: `白师父退休了` and farewell banners instead of candles, in code only |

`鹰哥` in captions wherever the full cut has `硬哥`.

## First frame
Scene 1 opens on 丝雨's face upside down, filling the picture, at full brightness on frame 0: no fade, no black, no title. She speaks inside the first second, with the giant caption up. The other scenes start on a cut, no fade. Scene 6 ends on a hard cut ON the punch, and scene 7 starts with its contact.

## One heavy job at a time
This Mac has crashed under load. Take the shared lock for every full render, encode or full decode, and always release it, including when the render fails (`render_all.sh` does this already). From the project root:

    L=ep02/.render.lock
    until [ ! -e ep02/.render.hold ] && mkdir "$L" 2>/dev/null; do sleep 5; done
    trap 'rmdir "$L"' EXIT
    <render>

**The hold comes first.** While the file `ep02/.render.hold` exists, do not take the lock. Do not create or remove that file, and never remove a lock you did not take. Drawings, voices, stills and other light work go on as usual. Some copied `check.sh` files take the lock without looking at the hold: use the line above.

**Quiet.** The owner may be in a meeting: play no sound, open no window, no media file, no image viewer.

**Disk.** About 15 GB is free and the owner needs most of it. No scene folder over 300 MB: keep one final and one clean video, delete your own old versions and raw frames, stream frames into ffmpeg. Check `df -h .` before each render; stop and report under 5 GB free.

## What gets a scene rejected
- Glasses, HUD or status corner on Logan where the table in `ref/README.md` says none.
- Rib, tape, fist or front foot on the wrong side. The gold barrel anywhere but the wearer's RIGHT temple arm.
- Extra or missing limbs; a black glove on 石脸 or a grey one on Logan; two mouths.
- A dummy standing that is already broken. A door in the doorway.
- 石脸 speaking, or with any expression before 7.6. A tattoo or a national costume on him.
- A counter that disagrees with the script: 钱够, 签证, viewers.
- Blood in a drawing. Text or logos drawn by the image model.
- Real shapes changed by a warp, crossfades between two poses, a figure cut from its sheet and pasted on a set.
- Cards over a face or hair. Sweat, water or marks floating beside a head: anchor them to a measured point on the skin.
- A framing held past four seconds with nothing to cut to. Fight rows: nothing still for more than half a second, except the written silences, and there the camera still moves. Check with ffmpeg `freezedetect`.
- An English word in CAPITALS sent to a voice: it gets spelled out. Capitals are for captions only.
- Any sign that 白师父 is really hurt.

Tone is the top of TV-14: keep the rude jokes as written. The cream joke stays a joke about words: nothing below the belt is shown.

## Deliver in `ep08/sceneN/`
`sceneN.mp4` (captions), `sceneN.clean.mp4` (no captions), `sceneN.subs.json`, `review.md`, `gen/`, `audio/` with a music-free stem and `audio/bili/` where the table above names your scene, `scripts/`, `prompts/`, `qc/`. Size, frame rate and audio format as `ep07/scene8/scene8.mp4`.

Look at full-size frames from the FINAL encoded file, one per shot at least, not only at the drawings. Decode the file end to end with 0 errors.

## Do not
Use git, `az`, ElevenLabs or a browser; start other agents; delete anything you did not make; send a photo of a real person anywhere.

## Report
Path and length; every departure from the script and why; weak spots, stated plainly; background numbers; lines to listen to (you cannot hear: say what was checked by transcription and pitch); image calls and cost.
