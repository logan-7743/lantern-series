# Ep 3 · Scene 5 "After" — review notes

- `scene5.mp4` — captions burned in (gold target words), 1920x1080, 24 fps, H.264 + AAC, 97.8 s, -16.1 LUFS
- `scene5.clean.mp4` — same picture and sound, no captions
- `scene5.subs.json` — 24 caption cues (Ep 1 format, `en_audio` flag on the English lines; two cues are on-screen text, not speech: the caller ID 老板 and 雷总's message)
- `audio/scene5.wav` (final mix), `audio/scene5.sfx_dialogue.wav` (music-free stem), `audio/scene5.music.wav`, `audio/scene5.music_unducked.wav`, `audio/scene5.report.json`, one mp3 + tightened wav per line
- `gen/` 16 key drawings, `gen/crops` + `gen/layers` 5 mouth patches, `gen/spend.log`
- `scripts/` everything needed to rebuild, `prompts/` the exact image prompts, `qc/` contact sheets (`fin_*.jpg` are from the final captioned file)

Nobody has listened to the audio or watched the film at speed. Everything below was checked from extracted frames, speech-to-text and pitch traces only.

## Shot list

| # | In (s) | Shot | Script row | Drawing |
|---|---|---|---|---|
| 1 | 0.00 | The garage, still: 阿棍 on the white car's bonnet, 大山 face-down on the floor, the two spies standing over him, Logan against the beige car's wheel | 1 | wide_est |
| 2 | 3.50 | Logan close, no glasses: two handprints, blood under the nose, split lip, old bruise by his left eye | 1 | logan_nog |
| 3 | 5.80 | The folded glasses on two open palms; the camera pulls back to 瘦哥 bowing with them, 胖哥 behind. CARD 眼镜 / 眼睛 | 2 | shou_give |
| 4 | 9.67 | Logan puts them on: 谢谢。我的眼睛… | 3 | logan_on (mouth patch) |
| 5 | 12.46 | 瘦哥 waits, sweat drop, over Logan's "Ummm…" | 3 | shou_give (close) |
| 6 | 13.61 | Logan: …眼镜。 Card leaves | 3 | logan_on |
| 7 | 15.31 | 瘦哥 thumbs up: 对了。 Snap pull-out as 胖哥's hand lands on his collar: 快跑！ | 4, 5 | shou_thumb |
| 8 | 17.53 | 大山 asleep in the foreground, the two spies running up the ramp with the scale. The phone starts ringing | 5, 6 | ramp_run |
| 9 | 20.03 | Logan's left hand pulls the lit phone from the tracksuit pocket | 6 | pocket |
| 10 | 22.33 | Code: the handset, caller 老板, ringing; answered on speaker (免提) | 6, 7 | code |
| 11 | 26.16 | Logan, flat, the phone in his left hand: "Your guy crushed it. With two fingers." | 8 | logan_phone (mouth patch) |
| 12 | 29.27 | 大山, snoring, drifting Zs: "Also, he's asleep." | 8 | ramp_run (close) |
| 13 | 31.93 | Code: the phone, voice meter moving: "…Kid, I own forty slap champions." | 9 | code |
| 14 | 36.11 | The grey cap on the car seat, tilt up to Rex on the phone: "Here's what I'm gonna do for you. Nothing." | 9 | rex_car (mouth patch) |
| 15 | 40.83 | Back on Logan listening: "And starting tonight, neither will anybody else in this city." | 9 | logan_phone |
| 16 | 45.21 | Code: 通话结束 | 9 (click) | code |
| 17 | 46.71 | 丝雨 skids in on the moped, helmet crooked, phone up, REC pill top right | 10, 11 | siyu_scooter |
| 18 | 49.12 | What her phone sees: Logan, viewfinder corners, REC still running | 11 | logan_phone + code |
| 19 | 50.37 | Her face; tilt down with the phone as she lowers it; the REC dot goes out at 51.37 and the pill stays grey | 11 | siyu_see + code |
| 20 | 53.37 | She kneels, tissue under his nose: ……你还好吗？ | 12 | siyu_tissue |
| 21 | 55.72 | Logan close, tissue at his nose: 丝雨… | 13 | logan_tissue |
| 22 | 56.94 | The flat puck in his open left palm: …灯…死了。 | 13 | hands_pov (palm only) |
| 23 | 59.30 | The two of them: 东西不说"死了"。 | 14 | siyu_tissue (closer) |
| 24 | 61.39 | Logan listening: 说"坏了"。 CARD 坏了 ✓ / 死了 ✗. Then 灯坏了。 | 14, 15 | logan_tissue |
| 25 | 64.23 | The two of them: 我们……完蛋了。 / ……这次你用对了。 Her phone buzzes on her knee | 15, 16 | siyu_tissue |
| 26 | 69.57 | Code: message from 雷总, CARD 暂停 | 16 | code |
| 27 | 73.77 | The puck in his left palm; pan across to the glasses, off, in his right hand; a gold glint crosses one lens at 77.0 | 17 | hands_pov |
| 28 | 79.07 | Standing, his left arm over her shoulders: 先去医院。然后吃面。 Push in on him: ……下面？ | 18, 19 | stand (two mouth patches) |
| 29 | 84.40 | Their backs going up the ramp, her moped left behind: 闭嘴。 | 20 | ramp_backs |
| 30 | 87.40 | Black | 20 | code |
| 31 | 88.20 | End card: all 28 gold words of the episode | 20 | code |
| 32 | 94.20 | 未完待续…… / 第4集：《没人要》 | 20 | code |

## What was checked, and how

- A 36-frame sheet of the whole final file (`qc/final_sheet.jpg`) and all 176 frames on `qc/fin_0..19.jpg` (in / mid / out of every shot, mouth-open frames of every line, every card, the REC dot before and after, five frames across the glint), plus preview stills of every shot before each render.
- Glasses: off in shots 1-3 (in 瘦哥's hands), on from shot 4 through 26, off and in his right hand in shot 27, on again in 28-29.
- Injuries by side, in every Logan drawing: yellow-green bruise by HIS left eye (viewer's right), one red handprint on each cheek, blood from both nostrils over the lip, right shoulder low.
- Props: 大山's phone in Logan's left hand (shots 9, 11, 15, 18); puck in his left palm, glasses in his right hand (27); 丝雨's phone in her right hand (17, 19, 20, 25); the grey cap on Rex's seat (14); the scale under 胖哥's arm (3, 7, 8).
- No hologram, no HUD, no gold in the scene except the lens glint (shot 27) and the learning cards / captions / end card. The sparkle on 瘦哥's thumb is white.
- On-screen text against the script: 老板; 合同先暂停。对不起，有人给我打了电话。 (three lines in one bubble); three cards; 第4集：《没人要》.
- Every line cut out of the music-free stem at its place in the timeline and transcribed (Azure speech-to-text):
  - 02 你的眼镜。 · 03a 谢谢我的眼睛。 · 03b Umm. · 03c 眼镜。 · 04 对了。 · 05 快跑。
  - 07 Did you get the lamp? · 08 Your guy crushed it with two fingers. Also, he's asleep. · 09a Kid, I own 40 slap champions. · 09b Here's what I'm going to do for you. Nothing. · 09c And starting tonight, neither will anybody else in this city.
  - 11 家人们，他。 (cut off on purpose) · 12 你还好吗？ · 13 思雨灯死了。 (name homophone) · 14 东西不说死了，说坏了。 · 15 灯坏了，我们完蛋了。 · 16 这次你用对了。 · 18 先去医院，然后吃面。 · 19 下面。 · 20 闭嘴。
- Pitch traces on the tone joke (`scripts/pitch.py`, autocorrelation f0 per syllable):
  - row 2, 瘦哥 眼镜: 眼 107→76 Hz, 镜 143→155→104 Hz (starts high and falls: 4th tone)
  - row 3, Logan 眼睛: 眼 194→90 Hz, 睛 125→102 Hz, short and low (neutral tone)
  - row 3, Logan 眼镜: 眼 106-115→96-102 Hz, 镜 183→93 Hz (4th tone)
- Loudness of the final file: -16.1 LUFS integrated, peak -3.0 dBFS, loudness range 16.3 LU (a quiet scene with one loud arrival). Music is at least 14.6 dB under the dialogue + SFX stem in every line.
- Video 97.79 s and audio 97.77 s in both files.

## Fixed between the first and second render

- Captions sat on top of the call screen's buttons and were unreadable over the white message screen: the handset was made smaller and the frame now darkens under the message bubble.
- The answer / hang-up icons were on the wrong buttons.
- The "Ummm" caption printed the word twice.
- 瘦哥's waiting shot was under a second; it now holds 1.15 s.
- Four cuts between two zooms of the same drawing (glasses to 瘦哥, thumbs-up to the grab, puck to glasses, two-shot to Logan's grin) were replaced by camera moves.

## Departures from the script

1. **Length: 97.8 s, not about 70 s.** The dialogue alone is 37 s after tightening; the rest is the beats the notes asked to hold (the REC dot, the message, the glint, the walk) and a 9.6 s end card. Nothing was added to the story.
2. **Row 2** is spoken as 你的眼镜！ with a short break before 眼镜, so the falling tone lands clearly. The caption shows the "！".
3. **Row 3**: the Ummm plays over 瘦哥 waiting (a sweat drop), not on Logan's face.
4. **Row 5**: the grab and the run are two drawings (hand on the collar; both already on the ramp). The scale is under 胖哥's arm rather than held by its edge.
5. **Row 6**: Logan taking the phone is one insert (his left hand at the pocket). The call screen and the answered-on-speaker screen are a whole handset drawn in code over a blurred background, not a screen composited into a drawing.
6. **Row 9**: Rex's shot opens on the grey cap and tilts up to him (the cap would otherwise sit under the caption).
7. **Rows 10-11**: the "shared e-scooter" is a pale mint sit-down moped with no markings (the image model drew that first and the other drawings were matched to it). The REC indicator is a pill in the top right corner of the frame with a running timer, plus one shot through her phone's viewfinder. Line 11 was synthesised as 家人们，他还活着！ and cut before 活, so she is audibly interrupted; the cut lands inside 还, and speech-to-text hears only 家人们，他. The caption reads 家人们，他还——.
8. **Row 13**: the voice text is 丝雨，灯……死了 (one pause, not two); with 灯 alone between two pauses the voice read it as an English word.
9. **Row 16**: the phone is on her knee in her right hand when it buzzes, not held up. The message is a code-drawn chat screen; a caption cue carries its pinyin and English.
10. **Row 17**: we do not see him take the glasses off; the cut to his lap shows them already in his right hand (a click is heard). The camera pans from the puck to the glasses.
11. **Rows 18-20**: he has the glasses back on (the reference sheet says on from row 18). Her helmet stays on to the end.
12. **End card**: all 28 gold words listed in the five scene sections of the script, then 未完待续…… over 第4集：《没人要》 with an English line.
13. A caption cue was added for the caller ID (老板 lǎobǎn, boss).

## Weak spots

- **丝雨's mouth does not move on rows 12, 14 and 16** (53.9, 59.4, 66.8 s). In the kneeling two-shot she is in profile and her mouth is a few pixels on the edge of her face; no patch was made. Half of row 14 plays over Logan listening.
- **Logan's mouth is behind the tissue on rows 13 and 15** (55.8, 63.0 s), so those lines have no lip movement either.
- **瘦哥 and 胖哥 have no mouth flaps** (7.4, 15.4, 16.5 s); their lines are one to three syllables on held open-mouth drawings.
- **The lens over his bruised eye looks tinted yellow** in every glasses-on close-up (9.7-15.3, 26-29, 41-45 s): the bruise shows through the lens and reads as a coloured lens.
- **The blood looks fresh red, not dried,** in the close-ups.
- **Car C changes side.** In his close-ups the wheel is on the right of the frame with the bonnet to the left; in the kneeling two-shot the wheel is on the left. In the last shot the cars on the garage floor have no figures near them (dark, small).
- **Shot 19 after the tilt** (51-53 s) crops the top of her helmet so the lowered phone is in frame.
- **The puck looks like a crushed bronze bottle cap**; check it against scene 3's crushed puck.
- **In the standing shot his right shoulder is not clearly lower** than the left (79-84 s).
- **The glint is two hard gold bars and a small star** over about 0.7 s (77.0 s). It is clear; it may be too graphic for the mood.
- **Loudness range is wide** (16 LU): the garage is near silence and her arrival music is the loudest thing in the scene.
- The opening wide is dark for the first second (a lift from black).

## Listen for

- **Row 2, 瘦哥: 你的眼镜！ (7.4 s)** — speech-to-text flipped between 眼镜, 眼界 and nothing across takes of this voice. The pitch falls as a 4th tone should, but this is the line the joke rests on.
- **Row 3, Logan: 眼睛 … Ummm … 眼镜 (10.2-15.1 s)** — whether the neutral 睛 and the falling 镜 are different enough by ear, and whether the Ummm is the right length.
- **Row 11 (48.3 s)** — how the cut-off sounds; it stops inside 还.
- **Row 13 (55.8 s)** — 灯 after the pause.
- **Rex through the phone speaker (24.4, 32.2, 41.0 s) against Rex dry in the car (37.5 s)** — whether the speaker sound is still easy to understand, and whether "Nothing." lands (a low hit is under it).
- **Sounds made from scratch:** 大山's snore (1.1, 18.0, 29.4 s), the ringtone muffled in the pocket and then clear (19.3-24 s), the scooter brake (46.9 s), the REC-stop blip (51.4 s), the phone buzz (68.5 s), the shimmer on the glint (77.0 s).
- **Music:** low drone at the start; pizzicato under rows 3-5; Rex's riff, dark, under the call; her city-pop cue that tape-stops when the REC dot goes out; a soft e-piano bed from row 14 to the buzz; one held chord on the glint; the theme, soft, for rows 18-20; music box on the end card.

## Cost

21 image calls, all medium quality: 16 key drawings and 5 mouth patches, US$1.88 of the US$2.50 budget (`gen/spend.log`). One further request (the standing two-shot) was refused by the image service's input filter at no charge and passed after rewording. Speech and transcription are on the free tier.

## Rebuild

`tts.mjs` → `prep_audio.py` → `mkjobs5.py a|b` + `img.py` → `prep_crops.py` + `mkjobs5.py <patch keys>` + `img.py` + `prep_patches.py` → `audio.py audio/scene5.wav` → `subs.py scene5.subs.json` → `render_all.sh` (takes the shared render lock; picture, captions, mux) → `qc_frames.py scene5.mp4 fin`. Timeline in `times.py`, camera table and measured points in `cams.py`. Python is the temp venv used by the other scenes; temp files go to this session's scratch folder.

## v2 (Dec 28): the glasses in 瘦哥's hands

Owner's note: "at 4:23 his glasses is a bad picture of glasses and different colors than the ones he put on."

- **Changed: shot 3 (5.80-9.67 s), drawing `gen/shou_give.png`.** The folded glasses on 瘦哥's two palms were a chunky solid-black pair with rounded lenses, seen edge-on. They are now the pair Logan puts on in shot 4: thin dark-grey (gunmetal) metal frame, two rectangular clear lenses with the palms showing through, thin bridge, nose pads, both arms folded in behind the lenses, seen slightly from above so both lenses read. Hands unchanged: four fingers and a thumb on each.
- How: one masked edit (medium, 1024x1024) of a 512 px crop around the hands, with the glasses as drawn in `hands_pov` as the second reference; only the masked area (the glasses and the palm under them) was pasted back with a hard 1-2 px edge. Crop, mask, edit and reference are in `gen/crops/give_glasses_v2_*.png`, the prompt in `prompts/shou_give_glasses_v2.txt`. First attempt accepted. US$0.09 (`gen/spend.log`), scene total US$1.97.
- Nothing else changed: same timeline, audio, captions and length (97.79 s). `scene5.subs.json` is identical to v1.
- Checked the other glasses-off shots: shot 27 (`hands_pov`, 73.8 s) already shows the thin rectangular dark frame with clear lenses and was left alone; in shot 1 (`wide_est`) the glasses are too small to see.
- Looked at frames from the new `scene5.mp4` at 6.0, 7.0, 8.6, 10.6 and 76 s next to the v1 frame at 6.0 s. No seam at the edit edge at 3x zoom, also with the picture brightened.
- Still true from v1: once the camera has pulled back and 瘦哥's caption is up (about 8.3 s on), the caption band sits over the glasses; they are clear in the close opening of the shot. Nobody has watched this at speed.
- v1 kept as `scene5.v1.mp4`, `scene5.v1.clean.mp4`, `scene5.v1.subs.json`, `gen/v1_replaced/shou_give.png`. No script file changed.
