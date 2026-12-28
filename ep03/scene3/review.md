# Episode 3, Scene 3 "大山": build review (v1)

## Files

- `scene3.mp4`: captioned, 70.2 s, 1920x1080, 24 fps
- `scene3.clean.mp4`: same picture and sound, no captions
- `scene3.subs.json`: 15 caption cues; gold words 流血, 耳光, 左, 右 / 右边, 蛋, 坏了
- `audio/scene3.wav` (full mix), `audio/scene3.sfx_dialogue.wav` (music-free stem), `audio/scene3.music.wav`, `audio/scene3.music_unducked.wav`, `audio/scene3.report.json`
- `gen/`: 19 key drawings, `gen/crops/` (mouth edit inputs and results), `gen/layers/` (aligned mouth patches, 大山's mask), `gen/spend.log`
- `prompts/`: every image prompt as sent
- `scripts/`: the pipeline (copied from `ep02/scene3/scripts/` and adapted)
- `qc/`: contact sheets `fin_0.jpg` to `fin_15.jpg` (139 frames from the captioned file), mouth sheets `ps_0.jpg`, `ps_1.jpg`, `ps2_0.jpg`, render logs

## How it was checked

- Picture: 139 frames pulled from the final captioned file (start, middle and end of each of the 24 shots, mouth-open frames of every line, every card, HUD, impact frame and the phone crack), looked at as contact sheets; faces of the sitting, shouting and flat-on-his-back shots also pulled at full size to check the handprints by side.
- Sound: I cannot hear. Every voice line was transcribed back (Azure and whisper) from the raw voice files and again from the music-free stem; loudness and peak were measured with ffmpeg.

## What is in it

| # | Time | Shot | Drawing | Notes |
|---|---|---|---|---|
| 1 | 0.0 | slap 1 | `palm` | Black speed lines on white, the chalked palm slides in, 2-frame inverted impact on the crack, palm held huge. No contact drawing. |
| 2 | 1.4 | car | `logan_car` | Logan across the beige car C, windscreen webbed, glass bits in code. Nosebleed, handprint on his left cheek, old bruise at his left eye. |
| 3 | 4.5 | her sideways view | `logan_car` turned 90 degrees inside a call window drawn in code | REC on. |
| 3 | 6.2 | 丝雨 at desk | `siyu_shout` | CARD 流血. |
| 4 | 8.9 | touching the handprint | `logan_touch` | English line. |
| 5 | 11.9 | 胖哥 | `fat_finger` | Raised finger, then a tilt down to his face. CARD 耳光. |
| 6 | 16.2 | scan | `dashan_loom` | Gold line art of 大山, gold ghost palm swinging in on twos, HUD 下一招：右边 · 0.6秒. |
| 7 | 20.0 | 丝雨 points | `siyu_right` | She points to her own right. |
| 8 | 21.9 | L check | `logan_thumbs` | Both hands up, index up and thumb out on each, three fingers curled. CARD 左 / 右. |
| 9 | 25.7 | slap 2 | `palm` mirrored | Comes in from the other side. |
| 9 | 26.7 | sitting | `logan_sit` | Dizzy stars in code, second handprint on his right cheek. |
| 10 | 29.6 | 丝雨 | `siyu_right`, tighter | English line. |
| 11 | 31.6 | 丝雨 | `siyu_shout`, tighter | |
| 12 | 33.2 | on the floor | `logan_yell` | Shouting at the phone propped on car B's tyre; her picture on the phone is placed in code. |
| 13 | 36.7 | on her chair | `siyu_chair` | CARD 蛋. |
| 14 | 40.8 | the kick | `kick` | One drawing from the floor. Temple bell at 41.1, then 4.6 s with no music and the car alarm muted. |
| 15 | 45.7 | hands on hips | `dashan_hips` | CARD 铁裆功. |
| 16 | 49.5 | flat | `logan_flat` | Both handprints. English line. |
| 17 | 52.3 | hand and puck | `puck_hand` | Hologram in code over the puck. |
| 18 | 55.6 | pinch | `puck_pinch` | Hologram flickers; 2-frame impact on the crunch. |
| 18 | 57.3 | flat disc | `disc_palm` | Hologram stutters and collapses, gold fragments scatter, red glitch bars, HUD 预测：—— flickers and goes out at 59.8. Nothing gold is drawn after that. |
| 19 | 60.6 | 大山 looks at it | `dashan_look` | Wide for 0.6 s, then a quick push to his face. CARD 坏了. |
| 20 | 64.4 | 胖哥 | `fat_finger`, close | |
| 20 | 67.0 | heel on the phone | `heel_phone` | Her picture on the screen in code; on the crack at 67.6 a web of cracks, the picture collapses, the screen is dead. Her "守——" is cut on that frame, the alarm and hazard wash stop with it, 2.6 s of silence, hard cut. |

Hazard lights: an orange wash from screen left on a 0.84 s beat (0.42 s on), in every garage shot from 1.4 s until the phone breaks. The car alarm beeps on the same beat (thinner when heard through her laptop).

## Voices

| Who | Voice | Settings |
|---|---|---|
| 安守仁 | en-US-BrianMultilingualNeural | Chinese at rate -7% |
| 丝雨 | zh-CN-XiaochenNeural | dry at her desk; phone-speaker filter for the cut-off "守——" |
| 丝雨, English line | zh-CN-XiaoyuMultilingualNeural | pitch +6% |
| 胖哥 | zh-CN-Yunfan:DragonHDLatestNeural | |
| 大山 (new) | zh-CN-YunyeNeural | calm, rate -24%, pitch -10% (from `ep03/ref/cast.json`) |

## Transcription

| Line | Scripted | Heard back | |
|---|---|---|---|
| 03 | 守仁！起来！你流血了！ | 守仁,起来,你流泄了 (stem) / 守人起来，你流血了 (raw) | name homophone; 流血 heard as 流泄 in the stem with the alarm under it, correct on the raw file |
| 04 | He slapped me. Who slaps? | He slapped me, who slaps? | ok |
| 05 | 他是冠军。扇耳光的冠军。 | 他是冠军,山耳光的冠军 | 扇/山 homophone |
| 07 | 右边！右边！ | 右边,右边 | ok |
| 08 | 右……右是哪边？ | 右,右是哪边? | ok |
| 10 | Right! Your other right! | Right, your other right. | ok |
| 11 | 踢他下面！ | 踢他下面 | ok |
| 12 | 下面？现在不是吃面的时候！ | 下面,现在不是吃面的时候 | ok |
| 13 | 不是面！是蛋！踢他的蛋！ | 不是面,是蛋,踢他的蛋 | ok |
| 15 | 铁裆功。练了十年。 | 铁当工,练了十年 | homophone (rare word) |
| 16 | Of course you did. | of course you did | ok |
| 17 | 老板要这个灯。 | 老板要这个灯 | ok |
| 19 | 坏了。 | 坏了 | ok |
| 20 | 老板会杀了我们的。 | 老板会杀了我们的 | ok |
| 20b | 守仁！ cut after 0.34 s | 瘦 / 受 | only the first syllable is left, as intended |

Loudness: -16.3 LUFS integrated; true peak -2.5 dBFS in the wav and -1.2 dBFS in the mp4 after AAC encoding. The slaps are broadband bursts, so the limiter in `audio.py` now works at 4x oversampling (the copied one let peaks between samples reach +1.6 dBFS). Music sits at least 16.8 dB under dialogue plus effects on every line (lines 15 to 20b have no music at all).

## Sound and music

- No score under either slap, the kick, or anything after the crunch.
- A nervous pulse from her first shout to the second slap; a sneaking pulse through the noodle argument, cut dead by the kick; two falling notes after "Of course you did."; a low drone under the hand and the puck, cut on the crunch.
- Effects: whoosh and crack for each slap, glass, car alarm, scan sweep, temple bell, chalk puff, crunch, power-down and stutter, a step, the screen crack.

## Departures from the script

1. **Length is 70 s, not about 85 s.** The lines came out shorter than the script's estimate; I added holds only where the joke wants one (the kick, the dead beat after the gold goes out, the final silence) and did not pad the rest.
2. **Row 14, "大山 slowly looks down" is not a separate drawing.** The brief asked for the kick as one held drawing. His head is out of the top of that frame; he is seen looking down, eyes shut, in the next shot.
3. **Row 20, the guilty step back is a sound and the heel insert only.** There is no drawing of him stepping back. 胖哥's line plays on a close-up of 胖哥.
4. **Row 5, the scale is not in frame.** The 胖哥 drawing came back with parked cars behind him that do not match the set (no 阿棍 on the white car), so the shot is cropped tight: finger, then face.
5. **Row 17, the puck is fingertip-sized next to his hand, not "the size of his thumbnail's shadow".** In the pinch drawing it is larger again against his fingers.
6. **Row 3, her sideways view is the car drawing turned on its side inside a call window made in code,** not a new drawing.
7. **Split lip.** No image prompt was refused and all blood is drawn by the image model, but the split lip reads only as the nosebleed running over his lips; there is no distinct cut.

## Weak spots

- 16.2 to 20.0: the gold line art on 大山's dark tracksuit is sparse (strong on the head and hands, broken on the body), and the ghost palm covers most of him at the end of each swing.
- 49.5 to 52.3: Logan's mouth does not move on "Of course you did." (no mouth patch for the overhead drawing).
- 40.8 to 45.7: the kick drawing has a roller shutter in the background that is not on the garage sheet.
- 55.6 to 57.3: the puck looks bigger than in the shot before; the hologram is drawn through his fingertip.
- 57.3 and 60.6: the crushed disc is a crumpled bronze cap in the close-up and a flatter gold coin in 大山's hand in the next shot.
- 4.5 to 6.2: the caption sits over the bottom of the call window (his legs and the hang-up button), not his face.
- 33.2: a faint second handprint can be read on his far cheek, which is right for this point in the scene.
- A squiggle on 胖哥's headset that read as a brand mark was painted out in code (`render.py`, `paint_out`); green spill from the placeholder phone screen onto 大山's shoe sole was neutralised in code.
- 胖哥's two shots are the same drawing at about 2.5x, so they are a little soft.
- The mouth patches are bold open mouths; 丝雨's are large on her face at 20 to 21 s and 30 to 31 s.
- The hazard beat (0.84 s) was chosen here; Scene 2's value was not available to match.

## Lines and sounds to listen to

- 大山's voice (new): 46.6 "铁裆功。练了十年。", 53.5 "老板要这个灯。", 61.7 "……坏了。"
- 41.1 the temple bell and the silence after it
- 0.4 and 25.9 the two slaps; 57.3 the crunch and the power-down
- 30.0 丝雨's English "Right! Your other right!"
- 67.3 "守——" cut off, with the alarm stopping on the same frame
- the car alarm level through the whole scene (it should sit behind the voices)

## Image spend

28 calls, all medium quality, US$2.27 of the US$2.50 budget: 19 key drawings and 9 mouth patches. No refusals and no redos. Log: `gen/spend.log`.

## Rebuild

`tts.mjs` → `prep_audio.py` → `mkjobs.py <name> <keys>` + `img.py jobs_<name>.json` → `prep_crops.py` → `mkjobs.py` (mouths) + `img.py` → `prep_patches.py` → `audio.py audio/scene3.wav` → `subs.py scene3.subs.json` → `render.py <video>` (under `ep02/.render.lock`; `--preview t1,t2` for stills, `--range a,b` for a span of frames) → `captions.py` → mux `audio/scene3.wav` into the clean file → `qc_frames.py scene3.mp4 fin`. Camera positions and measured points are in `scripts/cams.py`; timing anchors in `scripts/times.py`. Python is the temp venv used by the earlier scenes; image jobs skip outputs that already exist.

The fat and look shots were re-rendered after the first full render and spliced in by frame range (one extra encode of the picture at CRF 16).
