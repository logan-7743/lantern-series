# Episode 3, Scene 1 "Friday" - build review

Files: `scene1.mp4` (captions burned in), `scene1.clean.mp4` (no captions), `scene1.subs.json`.
Length 65.75 s, 1920x1080, 24 fps, one video and one audio stream each.

## How it was checked

- 132 frames pulled from the final captioned file (in, middle and out of every shot, mouth-open frames for every spoken line, every card, the glass, the cheque, the title) and looked at as contact sheets: `qc/fin_0.jpg` to `qc/fin_14.jpg`.
- Mouth patches compared closed against open at 3x: `qc/ps_0.jpg`, `qc/ps2_0.jpg`, `qc/ps3_0.jpg`, `qc/ps4_0.jpg`.
- Audio was not listened to. It was checked by speech-to-text on every line cut from the music-free stem, by pitch contour on the tone lines, and by loudness measurement.

## Shots

| Time | Shot | Drawing | Notes |
|---|---|---|---|
| 0.00 | Logan walks in at the foot of the ramp, card 星期五·晚上 | ramp | phone left hand, grey cap right hand, backpack |
| 3.54 | phone, 丝雨 line 02 | phone_pov + siyu_call | call screen drawn in code |
| 6.12 | Logan proud, line 03 | logan_proud | mouth flaps |
| 8.56 | phone, line 04 first half | phone_pov | |
| 10.62 | Logan, sweat drop, line 04 second half; headlight hits him | logan_proud | tighter crop of the same drawing |
| 13.16 | wide: black car, headlights on Logan | headlights | |
| 15.26 | rear window slides down, Rex grins, "Friday, kid." | rex_window | glass is a code-drawn pane |
| 17.82 | Logan reacts | logan_stand | |
| 19.43 | cheque ¥9,999 | code | 玖仟玖佰玖拾玖元整, payee 安守仁, for 灯笼 AI（全部） |
| 22.52 | Rex "I went up." | rex_window | closer |
| 23.97 | Logan 不卖 + sparkle | logan_stand | |
| 25.95 | cap held out at the window, line 08 | cap_out | |
| 28.58 | cap in Rex's lap, soft thump | cap_lap | |
| 30.98 | Rex close, lines 10 and 11 | rex_close | smile gone |
| 35.26 | Logan listens | logan_stand | |
| 36.57 | Rex close, end of line 11, glass rises | rex_close | |
| 40.40 | the four, card 大山 | four | red tail-light glow as the car leaves |
| 44.30 | phone, 丝雨 line 13 | phone_pov | tighter crop |
| 46.47 | the four closer, card 秤 | four | |
| 49.42 | 胖哥 line 14 | fat_scale | mouth flaps |
| 51.03 | scale set on the floor | scale_down | |
| 53.06 | Logan, no glasses, holding them out; pan along the arm; hold | glasses_hold | silence under the hold |
| 56.76 | 瘦哥 takes them in both hands, line 16 | thin_take | |
| 58.66 | Logan looks over, "?", line 17 | logan_look | |
| 60.75 | 瘦哥 holding the glasses, line 18 | thin_hold | glasses in his left hand, clipboard in his right |
| 62.55 | title slam 玉米地来的老外 / 第3集：《星期五》 | code over blurred `four` | |

## Voices and read-back (music-free stem)

| Line | Voice | Heard back |
|---|---|---|
| 02 丝雨 | zh-CN-XiaochenNeural, phone filter | 今天星期五他要是来了你就说两个字 |
| 03 安守仁 | en-US-BrianMultilingualNeural | 不卖四生 (homophone of 四声) |
| 04 丝雨 | | 对，别说不买也别说我爱你 |
| 06 Rex | en-US-Davis DragonHD | Friday, kid, here's what I'm going to do for you. 9999. I went up. |
| 07 安守仁 | | 不卖 |
| 08 安守仁 (English) | | And here's your free hat back. |
| 10 Rex | | Nobody gives the hat back. |
| 11 Rex | | OK boys, get me the lamp and break something he needs. |
| 13 丝雨 | | 首人他们是谁？那个人为什么拿着秤？ (首人 is a homophone of 守仁) |
| 14 胖哥 | zh-CN-Yunfan DragonHD | 老板，要你的位子上秤 - "weights" was not recognised as the English word |
| 16 瘦哥 | zh-CN-YunhaoNeural | 我帮你拿 |
| 17 安守仁 | | 谢谢 |
| 18 瘦哥 | | 不客气 |

Pitch: 卖 in lines 03 and 07 falls (about 189 to 91 Hz), a fourth tone. 买 in line 04 dips low (235 to 150 Hz), a third tone. 秤 falls.

Loudness: -16.0 LUFS integrated, peak -2.0 dBFS, music at least 19.3 dB under every line (`audio/scene1.report.json`).

Stems: `audio/scene1.wav` (full mix), `audio/scene1.sfx_dialogue.wav` (no music), `audio/scene1.music.wav`, `audio/scene1.music_unducked.wav`.

## Continuity checked in the frames

- Phone in Logan's left hand in every shot that shows it; grey cap in his right hand until it is in Rex's lap.
- Bruise yellow-green on his own left eye in every shot, no bandage, no cap on his head.
- Four figures counted in both wide shots: 阿棍 with the pipe, 胖哥 with the scale under his arm, 瘦哥 with the clipboard, 大山 behind and a head taller.
- After the handover Logan has no glasses and 瘦哥 holds them (his own round glasses still on).
- Cheque numbers and characters match; cards read 星期五·晚上, 大山 / GFC 掌掴联赛·冠军, 秤 chèng "a scale".
- No badge or plate text on the black car.

## Departures from the script

1. Logan stands at the foot of the ramp in the opening, not on it.
2. "Headlights snap on" is shown as light hitting Logan's face, then a cut to the wide with the beams on.
3. The window going down and up is a code-drawn dark pane sliding in the drawn opening.
4. The car leaving is not drawn: the glass closes, the engine pulls away in the sound, and a red glow fades off the four.
5. Taking the glasses off is not drawn. The shot cuts to them already off and pans along his arm to the hand.
6. The dropped backpack is not shown on the floor.
7. Lines 16, 17 and 18 have no mouth movement (the mouths are drawn open).
8. The call screen shows her name and a call timer but no call buttons: on the first render they sat under the caption band and made 不买 hard to read, so they were taken out and the scene re-rendered.
9. Runs 65.75 s against a 70 s target.

## Weak spots

- 49.4-51.0: 胖哥's "weights" is an English word from a Chinese voice; speech-to-text heard 位子. Needs a listen.
- 15.3-17.8 and 22.5-24.0: the car's nose points the other way in the window close-ups than in the wide shot.
- 10.6-13.2: Logan's reaction to "我爱你" is the proud drawing with a sweat drop, not a new expression.
- 44.3-46.5: 丝雨's alarm is a tighter crop of her calm drawing; her face is soft where the script wants deadpan, then alarmed.
- Same drawing at two sizes: logan_stand three times, rex_window twice, rex_close twice, four twice and under the title. None are cut back to back.
- 30.98-35.26: Rex's close shot holds 4.3 s, a little over the 4 s guide, with a slow push and two lines over it.
- 40.4: only the white car is clearly visible behind the four; it has a small blank grille emblem.
- 28.6: the rear window behind Rex was drawn with a city skyline and is darkened in code; faint points of light remain.

## Image spend

23 calls, all medium quality, US$2.14 of the US$2.50 budget (17 keys, 6 mouth patches). No key was redrawn and no call was refused. Per-call log: `gen/spend.log`.

## Rebuild order

From `scripts/`, with the project Python:

1. `node tts.mjs` then `prep_audio.py` (voices)
2. `mkjobs.py a`, `mkjobs.py b`, `img.py jobs_*.json` (keys; finished outputs are skipped)
3. `prep_crops.py`, `mkjobs.py <patch>`, `img.py`, `prep_patches.py <patch>` (mouths)
4. `audio.py`, `subs.py`
5. `render.py <video.mp4>` under the render lock, then `captions.py ../scene1.subs.json <video.mp4> ../audio/scene1.wav ../scene1.mp4`, and mux the audio into `scene1.clean.mp4`
6. `qc_frames.py ../scene1.mp4 fin`

## v2 (Dec 28): Logan's glasses are the same pair in 瘦哥's hands

Follow-up to the owner's note on Episode 3 scene 5 ("bad picture of glasses and different colors than the ones he put on"): the pair must be the thin dark-grey rectangular frame with clear lenses wherever it changes hands.

- **56.76-58.66 s, `gen/thin_take.png` (the hand-over):** the glasses on 瘦哥's cupped palms were a thick black frame with rounded lenses. Now a thin gunmetal frame with two rectangular clear lenses (the palm shows through), arms folded behind, the right end still pinched by Logan's thumb and forefinger. Hands unchanged outside the edit.
- **60.75-62.55 s, `gen/thin_hold.png` (不客气):** the pair he holds up at his chest was a heavier solid-black rectangular frame. Now the same thin gunmetal frame, clear lenses with the collar showing through, nose pads, arms folded behind, held at its right end by the same fingers.
- `glasses_hold` (53.06 s, Logan holding them out) already matched and was not touched.
- How: one masked edit each (medium, 1024x1024) of a 512 px crop, with the new scene 5 `shou_give` glasses as the second reference; only the masked area was pasted back with a hard edge. Both first attempts accepted. Working files in `gen/crops/glasses_v2_*`, prompts in `prompts/glasses_v2_*.txt`. US$0.18 (two calls, `gen/spend.log`).
- Nothing else changed: same timeline, audio, captions and length (65.75 s); `scene1.subs.json` is identical to v1. The mouth patch on `thin_hold` is far from the edit and still lines up.
- Looked at frames of the new `scene1.mp4` at 55.8, 57.0, 58.3, 61.0 and 62.2 s next to v1 frames at 57.0 and 61.0 s, and at both drawings at 3x zoom, also brightened: no seam. Nobody has watched it at speed.
- v1 kept as `scene1.v1.mp4`, `scene1.v1.clean.mp4`, `scene1.v1.subs.json`, `gen/v1_replaced/thin_take.png`, `gen/v1_replaced/thin_hold.png`. No script changed.
