# Episode 3, Scene 2: Rounds one and two

Built Dec 27-28 from `ep03-script.md` scene 2 (rows 1-18).

- `scene2.mp4` (captions burned in) and `scene2.clean.mp4` (no captions): 72.0 s, 1920x1080, 24 fps (video 71.96 s, audio 72.00 s).
- `scene2.subs.json`: 13 caption cues.
- `audio/scene2.wav` (full mix), `audio/scene2.sfx_dialogue.wav` (music-free stem), `audio/scene2.music.wav`, `audio/scene2.music_unducked.wav`, the 12 voice lines as `audio/<id>.mp3` / `.wav`.
- `gen/` 19 drawings, `gen/layers/` 6 mouth patches and the swing cut-out mask, `gen/spend.log`; `prompts/` the exact image prompts; `scripts/` everything needed to rebuild; `qc/` contact sheets.

Nobody has listened to the audio or watched the film at speed. Everything below was checked from extracted frames, speech-to-text and loudness measurement. Two full renders were made. All 18 contact sheets of the first (160 frames: in, middle and out of every shot, mouth-open frames for every line, every card and effect) were looked at; that found four things to fix (the fourth target tag was off-screen, the caption band hid the glasses in 瘦哥's hand, the caption sat on Logan's chin in the eyes-shut close-up, the shadow had no shape). After the second render the sheets in `qc/` (`fin_0.jpg` to `fin_17.jpg`, same 160 frame positions) were made again, and the ten that cover the changed shots and their neighbours were looked at (1, 4, 5, 8, 10, 11, 13, 15, 16, 17); the other shots use the same drawings and code as in the first render.

## Shot list

| # | In (s) | Shot | Script row | Drawing |
|---|---|---|---|---|
| 1 | 0.00 | Car B's hood with the puck, phone against the tyre; the paper-lantern hologram blooms (code) | 1 | setup |
| 2 | 3.30 | The four men; gold sweep turns them into wireframes, numbered 1-4; HUD 目标：4 | 1 | four |
| 3 | 7.40 | 丝雨 from behind at her desk, laptop showing the garage on its side; pull back; CARD 看得见 | 2 | siyu_back + `four` rotated in code |
| 4 | 11.39 | 丝雨 reaches to the camera and taps record; REC on | 3 | siyu_rec |
| 5 | 15.93 | 胖哥 charges, arms wide, scale in the foreground; HUD 预测：绊倒 · 自己的秤 · 98% | 4 | pang_charge |
| 6 | 18.93 | Already-moved cut: 胖哥 face-down past the scale, Logan one step aside, hands in his pocket | 5 | pang_down |
| 7 | 21.23 | Insert: the scale display jumps about and settles on 112.5 kg (code) | 5 | code |
| 8 | 24.23 | 瘦哥: opens close on the clipboard hand holding Logan's folded glasses, pulls back, he writes and speaks | 6 | shou_note |
| 9 | 28.84 | 阿棍, pipe on his shoulder, a boot on 胖哥's back; CARD 阿棍 · "The Stick"; CARD 废物 | 7 | gun_step |
| 10 | 32.78 | Lantern view: gold ghost of the overhead swing beside him, down arrows; HUD 下一招：上面 · 钢管 · 0.8秒 | 8 | gun_step + ghost from gun_swing |
| 11 | 35.88 | 丝雨 shouting at her laptop | 9 | siyu_shout |
| 12 | 38.46 | Logan looking off at the phone, not up; pair CARD 上面 ✓ / 面 ✗ | 10 | logan_phone |
| 13 | 42.52 | 阿棍 swinging, cut out over a blurred garage with vertical speed lines (0.4 s) | 11 | gun_swing |
| 14 | 42.94 | Impact frame, code only (6 frames, two inverted) | 11 | code |
| 15 | 43.19 | Logan on one knee gripping his right shoulder, teeth bared; 阿棍 behind with the pipe | 11 | logan_knee |
| 16 | 45.69 | Close on Logan, eyes shut; inner voice | 12 | logan_shut |
| 17 | 48.12 | Lantern view again, tighter: the same ghost | 13 | gun_step + ghost |
| 18 | 49.52 | Double leg entry: Logan's shoulder in 阿棍's hips, arms round both thighs | 13 | dl_entry |
| 19 | 50.97 | Cornfield flash (4 frames, from Episode 1) | 13 | ep01 farm.png |
| 20 | 51.14 | Slam: inverted impact frame, then focus and speed lines over the blurred landing (8 frames) | 14 | code over gun_hood |
| 21 | 51.47 | 阿棍 on his back across the white car's hood, windscreen cracked in a web, pipe on the floor; pull back to the puck on the blue car, a glint; hazard lights start | 14 | gun_hood |
| 22 | 55.07 | Logan standing, right shoulder low; "Iowa Harvest. Parking edition." | 15 | logan_stand |
| 23 | 58.68 | 丝雨 counting on her fingers | 16 | siyu_count |
| 24 | 62.35 | Logan again, wider; a head-and-shoulders shadow slides over him while her "还有……" comes through the phone | 16-17 | logan_stand |
| 25 | 64.65 | 大山 over Logan's shoulder, claps; chalk cloud (code); HUD 预测：掌掴 · 力量：？？？, meter in the red | 17 | dashan_wide |
| 26 | 68.65 | Low angle, 大山, chalked hands open; "轮到我了。"; CARD 轮到; hard cut | 18 | dashan_low |

Mouths move (closed / open patch, on twos) in shots 4, 8, 12, 22, 23 and 26. Shots 9 and 11 are drawn with the mouth open and held.

## Checked against the scene notes

- Logan has no glasses in any shot. 瘦哥 holds them, folded, in his left hand in the group shot (2) and in his own shot (8); he writes with his right.
- Black eye: on Logan's own left eye (screen right when he faces us) in shots 6, 12, 15, 16, 22, 24. In shot 18 we see his right side, so it does not show.
- From shot 15 on he grips or drops his right shoulder (screen left): shots 15, 22, 24.
- Row 2: the laptop shows the `four` drawing rotated 90 degrees in code, with a call tag (视频通话 · 安守仁).
- Row 5: the scale insert is code and settles on 112.5 kg.
- Row 10 card reads: 上面 shàngmiàn = above, on top ✓ / 面 miàn = noodles ✗.
- Rows 10-11: no gore, no blood.
- Row 13: double leg, arms counted: Logan's near arm wraps both thighs with the hands clasped behind the knees (the far arm is hidden behind the legs; its hand shows in the clasp); 阿棍 has two arms, one with the pipe.
- Row 14: 阿棍 is on the white hatchback (car A), the puck is on the blue sedan (car B) and is untouched. No blood.
- Hazard lights: from 51.8 s every garage shot alternates with an orange-tinted version on a 0.42 s beat, and the two front indicators glow in shot 21. 丝雨's desk shot is not tinted. The car alarm beeps on the same beat until the cut (quieter and filtered in her shot).
- REC is on in all her shots from the tap in shot 4 (the dot blinks, the letters stay).
- Cards and HUD panels each stay up 2.6 s or longer. Captions do not cover a face or a card.
- No logos, badges or readable plates in any drawing.

## Departures from the script

1. Row 2: she is seen from behind for both halves of the line (so the laptop screen can be read), with her head already leaning; there is no separate front drawing of the head tilt.
2. Row 7: 阿棍 stands with a boot on 胖哥's back instead of stepping over him. The image model drew it that way; it reads as contempt and matches the line, so it was kept.
3. Row 8 and 13: the Lantern view is the row 7 drawing with the gold ghost of the swing placed beside him, and row 13's "same ghost again" is a tighter framing of the same picture.
4. Row 11: the impact frame is code only (burst and focus lines). No drawing shows the pipe touching him; the next drawing is the result.
5. Row 12: the inner line starts on the closed-eyes close-up and its last sentence ("I knew that one") runs over the second ghost shot.
6. Row 14: the slam itself is not drawn: cornfield flash, impact frame, then the result.
7. Row 16: "还有……" is a separate voice file, played through a phone-speaker filter over Logan while the shadow arrives. She holds up two fingers for the whole count; there is no drawing of one finger.
8. Row 17: 大山 does not walk in. The shadow falls over Logan in one shot and the next shot has him already there, hands together; the cloud is a soft code puff at the clap.
9. Added, not in the script: a call screen on the phone in shot 1 (刘丝雨 · 视频通话中), the numbered boxes in shot 2, and the opening close-up on the glasses in shot 8.
10. Length is 72 s against "about 75".

## Voices

Azure neural voices, from `ep03/ref/cast.json`. Text in `scripts/lines.src.json`.

| Who | Voice | Settings |
|---|---|---|
| 安守仁 | en-US-BrianMultilingualNeural | Chinese rows spoken by the same voice; row 12's 上 inside an English sentence |
| 丝雨 | zh-CN-XiaochenNeural | |
| 瘦哥 | zh-CN-YunhaoNeural | pitch +6%, rate +2% (row 6 at -3%) |
| 阿棍 (new) | zh-CN-YunjieNeural | rate +8% |
| 大山 (new) | zh-CN-YunyeNeural | pitch -10%, rate -24%, calm |

Speech-to-text on each line cut from the music-free stem (so with sound effects under it):

| Row | Scripted | Heard | |
|---|---|---|---|
| 2 | 我看得见！ / 是横的。 | 我看得见。 / 是横的。 | ok |
| 3 | 家人们，我的合伙人要挨打了。先点关注。 | same | ok |
| 6 | 记下来：胖哥，一百一十二公斤半。 | 记下来，胖哥，112公斤半。 | ok (first take was heard as 公斤吧; redone slower) |
| 7 | 让开，废物。 | same | ok |
| 9 | 灯说：上面！上面！ | 登说上面上面。 | homophone (灯 / 登) |
| 10 | 上面……面？又是面？！ | 上面。面又是面。 | ok |
| 12 | Above. 上 is up. I knew that one. | Above song is up. I knew that one. | the English recogniser hears 上 as "song"; needs an ear |
| 15 | Iowa Harvest. Parking edition. | same | ok |
| 16 | 好！一个！不对，两个！ / 还有…… | 好一个不对两个。 / 还有。 | ok |
| 18 | 轮到我了。 | same | ok |

No laugh, sigh or filler words in the voice text.

## Sound and music

All synthesized in `scripts/audio.py` (numpy), music from the Episode 1 score code.

- Mix: -15.9 LUFS integrated, peak -1.9 dBFS, loudness range 14.4 LU (measured again on `scene2.mp4`: -16.0 LUFS, peak -2.1 dBFS). Music is at least 19.2 dB under every line (lowest margin on row 18); rows 6 and 15 have no music under them.
- Effects: hologram hum and sweep; record tap; charging footsteps; scale clang and body thud; display beeps; pen scribbles; scan tones; pipe whoosh and clang; whoosh, body thud and glass crash for the slam; pipe rolling; car alarm from the slam to the cut; chalk clap; low hits under 大山.
- Music: a low drone at the start, the sneaking cue at her desk, three seconds of the fight cue on the charge cut dead by the clang, tension from 阿棍's entrance to the hit, a riser and the fight cue on the double leg, a short banjo sting after the slam, the sneaking cue on her count, then slow tension and drum hits to the hard cut.

## Weak spots

- 0-3 s: the opening is one still of a car with a code hologram. It is quiet.
- 7.4-11.4 s: 丝雨 is only seen from behind for her first line, so there is no mouth and no visible head tilt as a movement.
- 28.8 s: 阿棍 has a foot on 胖哥 (departure 2). 胖哥's headset is hidden in this drawing.
- 32.8 s and 48.1 s: the ghost is a gold copy of the swing drawing standing next to 阿棍, not ahead of him in depth, and the two Lantern shots look alike.
- 42.5-43.2 s: the hit is 0.7 s of cut-out, speed lines and a code burst. Whether it lands as funny or just abrupt needs watching at speed.
- 45.7 s: the close-up has a different, plainer background from the garage drawings.
- 49.5 s: the top of the frame is tight on the raised pipe and Logan's back foot is cropped at the bottom.
- 51.1 s: the slam is only implied.
- 58.7 s: two fingers are up before she says "one".
- 62.3 s: the shadow is a dark curved shape with a soft edge that slides across Logan from the right. It reads as a shadow, not clearly as a man's outline. Logan keeps his small smile (he has not noticed).
- 64.7 s: 大山's hands are already together when the shot starts; the clap is the sound, a small shake and the cloud.
- The hazard tint is a flat orange wash from screen left in every garage shot, wherever the car would be.
- Row 12's echo on the inner voice and row 16's phone filter were set by numbers, not by ear.

## Listen for

- Row 6, "公斤半": is 半 clear.
- Row 9: does "上面！上面！" sound like shouting.
- Row 10: the pause and the rise on "面？" (the joke).
- Row 12: 上 said by the English voice in the middle of an English sentence.
- Row 18: 大山's voice (new): slow and low enough, or too slow.
- 阿棍's voice (new) on row 7.
- The car alarm from 51.8 s to the end: 20 s of it under three lines; is it too much.
- The clang at 18.9 s and the pipe hit at 42.9 s against the voices around them.
- "还有……" through the phone filter at 62.8 s.

## Image spend

Azure gpt-image, medium quality, one attempt each, nothing rejected. From `gen/spend.log`:

| | Count | US$ |
|---|---|---|
| Key drawings (1536x1024) | 19 | 1.76 |
| Mouth patches (1024x1024 masked edits) | 6 | 0.49 |
| Total | 25 | 2.25 of the 2.50 budget |

## Rebuild

`tts.mjs <ids>` → `prep_audio.py` → `audio.py audio/scene2.wav` → `subs.py scene2.subs.json` → `render.py <video>` (under the shared `ep02/.render.lock`) → mux `audio/scene2.wav` into `scene2.clean.mp4` → `captions.py scene2.subs.json <video> audio/scene2.wav scene2.mp4` → `qc_frames.py scene2.mp4 fin`.

Drawings: `mkjobs.py a|b|<keys>` writes a job file and the prompts, `img.py <jobs>` runs it and skips outputs that exist. Mouth patches: measure with `mz.py`, add to `prep_crops.py`, then `mkjobs.py <patch keys>` → `img.py` → `prep_patches.py`. Measured coordinates are in `scripts/cams.py`. Python is the temp venv used by the earlier scenes; temp files go to the session scratch folder named in the scripts.

Nothing outside `ep03/scene2/` was written. No rule was added to `ep01/qc-lessons.md`. Suggested rule: when a caption band would cover a prop that is the point of the shot (the glasses in 瘦哥's hand), open the shot on the prop before the line starts.

## v2 (Dec 28): 胖哥 weighs 149.5 kg

Owner's note: "make the fat guy weight closer to 150 when he falls on it."

- **Scale insert (shot 7, 21.23-24.23 s, code):** the display now jumps 0.0 → 238.5 → 121.0 → 172.5 → 139.5 → 156.0 → 146.5 → 151.5 → 148.5 → 150.5 and settles on **149.5 kg** at 22.23 s (was 112.5). Same timing, blink and glint.
- **Row 6 (瘦哥, 25.53-28.5 s):** 记下来：胖哥，一百四十九公斤半。 Same voice and settings as v1 (zh-CN-YunhaoNeural, pitch +6%, rate -3%, same breaks). Speech-to-text on the new take and again on the line cut from the final `scene2.mp4`: 记下来，胖哥，149公斤半。 The take is 2.98 s (was 2.87 s); word timings and visemes come from the new take, so the mouth flaps and the caption follow it.
- **Caption cue 3:** 记下来：胖哥，一百四十九公斤半。 / Jì xiàlái: Pàng gē, yìbǎi sìshíjiǔ gōngjīn bàn. / Noted: Fat Bro, one hundred forty-nine and a half kilos. (token 一百四十九 = 149).
- **Length:** 72.12 s (was 72.00 s). Everything after 瘦哥's line starts 0.12 s later than in the shot list above (阿棍 enters at 28.96 s, the hit is at 43.06 s, the slam at 51.26 s, 大山 at 64.77 s). Nothing else in the timeline, drawings, sound design or music changed; the mix was rebuilt from the same code (mix -15.9 LUFS; measured on `scene2.mp4`: -16.0 LUFS, peak -1.8 dBFS; music margins unchanged).
- **Other mentions of 112:** none on screen. The clipboard has no readable writing, and no HUD or card carries the number. `ep03-script.md` scene 2 rows 5 and 6 are updated and marked [v2]. The tables above this section describe v1.
- Checked from frames of the new `scene2.mp4` at 21.5, 22.0, 22.6, 24.0, 24.5, 26.6, 27.6 and 28.6 s (count-up, settled display, caption). Nobody has listened to the new take: is 四十九 natural and 半 clear.
- v1 kept as `scene2.v1.mp4`, `scene2.v1.clean.mp4`, `scene2.v1.subs.json`, `audio/v1_replaced/` (the old take, line timing files and mixes), `scripts/*.bak_v1` (render.py, times.py, subs.py, lines.src.json). No image calls.

## v2b (Dec 28): the glasses in 瘦哥's clipboard hand

Same follow-up as scenes 1 and 5: Logan's glasses are the thin dark-grey rectangular pair wherever 瘦哥 holds them.

- **24.23-28.96 s, `gen/shou_note.png` (the shot opens close on the hand):** the thick black pair that hung from his left hand is now the thin gunmetal frame with two rectangular clear lenses, folded, hanging below the clipboard edge from the fingers of the same hand. Four fingers show under the board as before.
- How: one masked edit (medium) of a 512 px crop, scene 5's new glasses as second reference. The model drew the pair slightly longer than the mask, so the paste area was widened downward into its own output (`gen/crops/glasses_v2_note_paste_mask.png`); no second call. US$0.09 (`gen/spend.log`).
- **Weak spot:** the new pair is thinner and smaller than the old one and sits against the dark overalls, so it is dim in the opening close-up (24.2-25.2 s) and small once the camera pulls back. It hangs straight down, hooked by one temple arm over a finger, which is a slightly odd way to hold glasses "safely".
- **Not changed: `gen/four.png` (3.30 s group shot).** The glasses in his raised hand there still look round-lensed. They are small in frame, and a fourth edit did not fit the remaining image budget.
- Re-rendered with the 149.5 kg change above; timing, audio and captions are as in v2 (72.12 s). Frames checked from the new `scene2.mp4` at 22.8, 24.4, 25.2 and 26.8 s against the v1 frame at 24.4 s.
- Replaced drawing kept in `gen/v1_replaced/shou_note.png`.
