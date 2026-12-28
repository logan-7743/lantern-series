# Round 5 fixes (user review of the full episode)

1. **瘦哥 had two mouths.** The shou_open ellipse sat 17 px below his real closed line (y 319, x 1125-1170), so the closed line showed above the patched mouth.
   - Re-measured and re-centred: crop (1037,211,220), ellipse (1147,321,33,16).
   - Regenerated the patch with "his ONE mouth opens exactly where the closed line is, headset mic unchanged".
   - Checked at zoom: one mouth, the closed line is gone, the mic is intact.
   - Every other patch in scenes 3 and 6 passed a base-vs-patched audit (patchsheet). Scene 6's van shots use this same layer, so they are fixed too.
2. **约了3个月 stamp.** It is now drawn in the card's own space, over the photo's lower-right corner at 8 degrees, fully inside the card margin and clear of the text column. It moves and scales with the card and no longer straddles the border.
3. **33a "好，我们开始吧".** Logan now says the whole line in the leaned-over, pushing-up pose (logan_rise, 2.1 s on screen), using a new rise_open mouth patch (rotated ellipse -11 degrees). Then it cuts to him standing with the clicker (0.65 s) and slide one. Runtime is 89.12 s.
5. **Lantern demo (43-45b) slowed for clarity, +6.4 s (runtime 95.5 s).**
   - The assistant walks in, normal, for 1.5 s.
   - The light sweep runs 1.1 s and he stays a wireframe for about 1.5 s.
   - The ghost steps forward, holds slip key 1 for 0.8 s, then a 4-frame smear.
   - The ghost end pose and the HUD (预测：滑倒 · 咖啡掉落 · 3秒 · 96%) hold for 2.85 s.
   - 这是什么意思？
   - 等一下…… plus a 0.8 s held beat on the raised finger.
   - The 3-2-1 countdown takes 0.5 s per number (it was 0.25).
   - The real slip, then the landed pose held for 1.4 s.
   - PREDICTION | REALITY with 吻合 · MATCH holds for 2.9 s.
   - The wow face.
   - SFX (footsteps, sweep, countdown ticks) are retimed to match.
4. **Sound words.** None of the scene 3 TTS lines contains a sound word ("Ummm..." in 037 is the intended hesitation). The phone sigh is procedural noise, not TTS.

# Ep01 scene 3 review, v3 (round 3 feedback; beats 28–45a)

v3 applies round 3 of Logan's notes on top of the v2 story rebuild. Runtime is 89.1 s (v2 was 84.1 s) across 47 shots.
The v2 scripts are kept as `scripts/*_v2.py` and the v1 scripts as `*_v1.py`.

## What changed in v3

1. **Mouth bug fixed in every Logan talking shot** (032c thumbs; 033a, 037, 041a, 043 pitch; 040 shady; 044b finger).
   - The right corner stayed shut because the compositing ellipse was narrower than the closed mouth line and centred left of it.
     - pitch: rx 40, centred 6 px left of the line's midpoint.
     - thumbs: rx 40, centred 16 px left.
   - The saved model outputs had already drawn the full open mouth. The narrow feathered ellipse cut its right end off and let the closed line show through.
   - I re-centred the ellipses on the measured line midpoints and widened them (rx 56–82, ry 20–24). Same method as the qc-lessons.md note.
   - The prompt now also asks for a symmetric opening from corner to corner. New patches (finger_open, frown_open) were generated with it.
   - Checked at 100% for every talking shot (`qc/v3f/mouth100*.jpg`, `qc/v3f/sopen_00.jpg`): both corners open in all of them.
2. **The 铁拳健身 sign is now mounted on the fascia.**
   - I measured the four corners of the dark panel's front face. It is a parallelogram that rises to the right: (665,222) (1460,4) (1460,112) (662,330).
   - The gold channel letters (铁拳健身 over IRON FIST FITNESS) are perspective-mapped into that quad, with a cast shadow and a letter-thickness edge. They now sit on the wall in the building's perspective.
3. **New 33a:** after "坐。你们有五分钟。", Logan pushes up out of his chair (new key logan_rise, chair-roll SFX).
   - Then cut to him standing with the clicker: "好，我们开始吧。"
   - Click: slide one (灯笼AI). The "Ummm…" of 37 starts over the slide.
   - 37's second half gets a punch-in, so no hold runs past about 3 s.
4. **Lantern demo rebuilt; the tea/feint and the guard are gone.**
   - **38** is now dead silence (a cricket) on 雷总's ECU. No guard.
   - **43** "好！灯，看看您的助理。": the hologram blooms. Cut on 助理 to the **assistant**, a new minor character: young, white shirt, black tie, red Iron Fist lanyard. He walks in carrying a tray with a tall coffee.
   - **44:** the Lantern's light sweeps him and he becomes a gold wireframe. Then a **gold ghost** plays ahead of him:
     - his foot shoots out (slip key 1)
     - 2-frame smear
     - he is sitting on the floor with the cup upside down (slip key 2)
     - a gold particle splash, and a gold ring locks onto the landing spot
     - HUD: **预测：滑倒 · 咖啡掉落 · 3秒 · 96%** (prediction: slip · coffee falls · in 3 s · 96%)
   - **44a** 雷总, frowning and lit gold from below, with a "?": "……这是什么意思？" (new key lei_frown + mouth patch).
   - **44b** Logan, calm, one finger up with a glint: "等一下……" (new key logan_finger + mouth patch), over a low tension pulse.
   - **45:** the assistant walks on toward the ring, with a 3-2-1 countdown.
     - SQUEAK: hard cut to slip key 1.
     - A 2-frame opaque smear.
     - SPLASH: hard cut to slip key 2, the cup upside down inside the gold ring. Flash, brown splash, tray clatter.
     - Then a 1.5 s **side-by-side**: 预测 PREDICTION (gold ghost on a dark hologram grid) next to 现实 REALITY. Same framing, both ringed, and a 吻合 · MATCH stamp.
   - **45b** 雷总 anime happy-surprised (new key lei_wow):
     - huge star-highlight eyes, mouth wide open, blush, hands up
     - a ray burst behind him (masked to the background) and sparkles
     - a room gasp and a chime
   - Then **45a** 丝雨's whisper and the 2.6 s end hold on 雷总 staring at the hologram, as the script says.
   - **How the slip was built:** two drawn keys (asst_slip1, asst_slip2) made from asst_walk as reference. Same camera; aligned with one global homography of the background.
     - The real slip is hard cuts between keys, no warps.
     - The cup is part of each key, so it is fully opaque.
     - The ghost is the same keys' line art drawn as gold light, so ghost and reality match exactly.
5. **Captions:** cues added for 33a, 43 (new text), 44a and 44b. The old 45 "……再来。" is dropped.

## 0. Runtime and trims

24 lines, raw TTS 82.3 s → 58.6 s after tightening (pauses cut to 0.24 s except comic beats, atempo 1.04). Picture 89.1 s.
Safe trims if it needs to come down (about 4 s):
- van exterior 1.5 → 1.0 s
- hq lobby 0.95 → 0.5 s
- 丝雨's "not reassured" 1.0 → 0.6 s
- final hold 2.6 → 1.8 s
- assistant walk before the ghost: 1.25 → 0.9 s

## 1. Audio

New lines (Azure TTS), with speech-to-text read-back:

| id | voice | script | STT |
|---|---|---|---|
| 033a | Logan, BrianMultilingual | 好，我们开始吧。 | 好，我们开始吧。 ✓ |
| 043 | Logan | 好！灯，看看您的助理。 | 好，**等**，看看您的助理。 (灯 dēng heard as 等 děng: same syllable, tone only; it may be the learner accent. **Check by ear.**) |
| 044a | 雷总, Yunjian, serious −10% | ……这是什么意思？ | 这是什么意思？ ✓ |
| 044b | Logan, −12% | 等一下…… | 等一下。 ✓ |

New SFX:
- chair roll for the rise
- the assistant's footsteps
- the scan sweep
- a soft filtered ghost squeak and whoosh
- ring-lock blips
- a low tension pulse under 44b
- the real shoe SQUEAK, whoosh, SPLASH with droplets and tray clatter
- side-by-side blips and chime
- a gasp, twinkle and chime on 45b

The hologram hum dips after the side-by-side and swells on the end hold.

Mix: −16 LUFS / −1.5 dBTP. FX sit 4.5 dB under speech (400 ms RMS).

### v2 note: the fat spy recast (unchanged)

The old 胖哥 voice was zh-CN-YunyeNeural with role OlderAdultMale and pitch −8%. I measured the 030 line with an F0 tracker: its pitch range was only 5.8 semitones (p10–p90), which is monotone and explains the robotic sound.

I auditioned 10 voices on 030 and 031a (files in `audio/audition/`). For each I checked pitch range and checked whether Azure speech-to-text reproduced the script.

| voice | 030 pitch range | STT matches script? | note |
|---|---|---|---|
| YunyeNeural (old) | 5.8 st | yes | monotone |
| Yunye:DragonHDFlash | 11.7 st | **no** (made up "哈哈，一起啊") | rejected |
| Yunfeng / Yunjie / Yunhan DragonHDFlash | 10–13 st | – | no visemes (no mouth sync) |
| Bo / Wei MAI-Voice-2.1 | 7–16 st | – | 8–12 s for a 4 s line (padding or extra speech), no word timings; rejected |
| YunzeNeural | 9.2 st | – | older and thinner |
| shandong-YunxiangNeural | 12 st | – | dialect and higher pitch |
| **Yunfan:DragonHDLatestNeural** | **11.1 st (16.6 st on 031a)** | **yes** (both lines) | **chosen**: an HD (LLM-based) voice with natural intonation; still returns visemes for the mouth flaps |

I can't listen, so this pick is based on the numbers. **Logan should confirm it by ear.**

**Mystery boss:** en-US-Davis:DragonHDLatestNeural at rate −12%. In the mix it is pitched down about 7% (same timing) and given speakerphone EQ (band 320–3400 Hz plus light saturation). STT check: "I don't care about the American, I want the model. Get me its weights."

I also checked every new line with STT:
- 032a, 032b, 042, 043 and 045a all match the script.
- 032c "听懂了！" came back as "听懂了？", so Logan's delivery may sound a little like a question. **Check by ear.**

**Mix:** −15.9 LUFS, −1.5 dBTP. FX sit 4.5 dB under speech (400 ms RMS).

## 2. Generated images (each viewed at full size before use)

**Round 3 spend:** 9 calls, $0.64 (7 medium keys and 2 low mouth patches), against the $2.00 allowance.
- The 3 regenerated Logan patches in `jobs_e2p` were skipped by img.py because the files already existed. That's how I found the real cause (item 1 above); no regeneration was needed.

**Scene 3 total:** 56 calls, $3.41. All are logged in `ep01/gen/spend.log` with `"scene": "s3"`.

**Pose-B edits:** none. Every gesture is its own drawn key (rise, finger up, frown, wow, walk, slip 1, slip 2).

| image | use | result | notes |
|---|---|---|---|
| asst_walk | 43–45 | PASS | New character: white shirt, black tie, red lanyard with a blank card. Tray on his flat left palm with a tall opaque cup. Mid-stride, shoes grounded with reflections. Same HQ set. |
| asst_slip1 | ghost + 45 | PASS | Right foot shot up, falling back, arms flung up (2 arms, 2 legs, 5 fingers). Tray tipping, cup tumbling in the air with drops. The key's own skid marks on the floor. Background matches walk (homography shift 0.5 px). |
| asst_slip2 | ghost + 45 + side-by-side | PASS | Sitting on the floor, dazed, leaning on his right hand. Tray flat beside him. Cup upside down a metre ahead in a brown puddle. Aligned to walk (18 px corner shift, fixed by the homography). |
| logan_rise | 33a | PASS | Half-risen, palms on the table, clicker under his right thumb, on-model. |
| logan_finger | 44b | PASS | Index finger up, others curled, calm knowing smile, gold light on his face. |
| lei_frown | 44a | PASS | Brows knitted, gold under-light, hands flat with 5 fingers. The lips are slightly parted in the key; the patch opens them further. |
| lei_wow | 45b | PASS | Anime star eyes, open-mouth gasp, blush, both wrapped hands up with 5 fingers each. |
| patch finger_open / frown_open | mouths | PASS | ECC ring error 0.011 / 0.010. finger_open opens corner to corner. |
| pitch/shady/thumbs_open (re-composited) | mouths | PASS | Wider, centred ellipses. Ring error 0.008 / 0.018 / 0.017. Checked at 100%. |

v2 keys still in use:
| boss_sky | 31 shadow boss, sigh | PASS | Back to camera, bald head with a rim light, five fingers on the glass, a big gold signet ring. Empty octagon arena below. There is a tiny ashtray at the far left edge. Lifted with gamma 0.82 so it reads on phones. |
| van_phone | 31 speakerphone | PASS | Phone flat on the console among seed shells. The call UI (未知号码, voice bars, 免提) is code, perspective-mapped onto the blank screen. |
| ext_steps | 32 第二天 | PASS | Logan and 丝雨 walking up the steps; she films him. Glass gym with heavy bags. The blank sign gets 铁拳健身 / IRON FIST FITNESS in code. |
| siyu_steps | 32a, 32b, reaction | PASS (cropped) | On-model, phone in hand, five fingers. The key had a stray over-the-shoulder figure with black hair (not Logan) at the left edge. Every framing is cropped to x ≥ 520, so it never appears. |
| logan_thumbs | 32c | PASS | Thumbs up with correct anatomy, other hand in his pocket, on-model. Closed smile; the open grin comes from a patch. |
| guard_lips | 38, 45 | PASS | Frozen mid-sip, cup at his lips, five fingers. A lit Lantern device on the distant table is cropped out by the framing. |
| lei_watch | 42 | PASS | Index finger tapping a steel watch above the hand wrap. The hand overlap is a little busy at 100% but reads fine at speed. |
| lei_stare | 45a end hold | PASS | Leaning in, lit gold from below, hands flat with five fingers each. |
| patch ssteps_open / thumbs_open / watch_open | mouths | PASS (3/3) | ECC ring errors 0.008 / 0.022 / 0.042. watch_open needed a 23 px alignment shift; the composite is clean at full size. |

No longer used in v3: guard_lips, guard_floor, lei_reach, lei_feint, lei_cup (and the v1 leftovers listed before).

## 3. Post-render QC (scene3.mp4, 89.1 s, 47 shots)

Checks run:
- a 1 fps contact sheet over all 89 frames (`qc/v3f/s1fps_*.jpg`)
- both sides of all 46 cuts (`qc/v3f/scut_*.jpg`)
- an open-mouth frame for every talking shot (`qc/v3f/sopen_00.jpg`), plus 100% crops of all 8 Logan talking framings (`qc/v3f/mouth100*.jpg`)
- the residual-motion check on the new motion shots (`qc/v3f/resid.jpg`)
- caption timing (capchk)

**Results:**
- **Residual motion** (11 shots):
  - rise, pitch, pitchc, frown, finger and real move only on mouths, click marks, the glint, the "?", the ring and the countdown. Everything else is camera resampling.
  - asst moves only on the scan line, wireframe, ghost, ring and HUD. The drawing itself never moves.
  - slip2, sbs and wow light up over the whole frame. Their 2–3 frame flash, the impact shake and wow's rotating rays dominate the per-shot normalisation. All three are held keys with only the affine camera on them, so no drawing is warped.
- **Smear check** (`qc/v3f/smsheet_00.jpg`): slip 1 → two opaque smear frames → slip 2. No see-through double figure.
- **Caption timing:** all 24 cues start on their first word and cover their last. 037 is split in two on purpose.
- **Holds:** the longest new holds are asst (3.15 s, but the scan, ghost, ring and HUD change all through it) and sbs (1.5 s). No black opening. Flashes are 2–3 frames (slide, splash, wow).
- **Fixes after the first full render:**
  - The first smear frame was a 50/50 blend of key 1 and key 2, which read as a see-through double figure (the "transparent object" problem again). It is now key 1's figure dragged along the fall over its own background: opaque.
  - The assistant shots were reframed so his head isn't cut.
  - The HUD and countdown were moved off the REC dot.
  - The side-by-side ghost panel now sits on a dark hologram grid instead of a dimmed room with a hole where he had been.
  - The sign letters were enlarged and anti-aliased, and the panel corners re-measured.
- Lessons added to `ep01/qc-lessons.md`: opaque smears, how to build ghost overlays and their masks, and how to mount signs.

## 4. Weak spots and things to check by ear

1. **Runtime is 89 s** (v2 was 84 s). See section 0 for trims.
2. **043 "灯"** may sound like 等 (STT heard 等). In context it still reads as "Lantern, look at your assistant", because the hologram blooms on the word.
3. **The ghost's floor edges:** the slip-2 ghost mask includes some floor between his legs and the tray. In the ghost it shows as faint gold plank lines inside his outline. It reads as hologram noise at speed.
4. **The assistant doesn't visibly walk.** His walk is a held mid-stride drawing with footstep SFX. The camera barely moves, and the ghost and countdown carry the time.
5. **The final hold** goes from the anime wow back to 雷总's calm, calculating stare (lei_stare, as the script says: "hold on 雷总 staring at the hologram"). That is a deliberate settle, but it could read as a mood drop. Swapping the hold to lei_wow is a one-line change.
6. **The countdown 3-2-1** is my addition, to make "3秒" pay off on screen. Easy to remove.
7. Carried over from v2: the robot-feed link, the shadow boss on speakerphone with no phone visible, ring taps being FX only, 032c "听懂了！" possibly sounding like a question, the lei_boss henchmen, and logan_shady's money gesture.

## 5. Round 4 fixes (user review of the combined cut)

- **"Missing pixels" at 3:55 in the combined cut (≈34.3–35.3 s here, the `unsure` shot: 丝雨's sweat drop and "…").**
  - Cause: the ellipsis was drawn with the heavy CJK font's `·` glyph, and that font renders it as dark square blocks. They looked like holes in the frame.
  - Fix: the three dots are now drawn as round shapes (white fill, dark outline) in `S_unsure`. I checked every frame from 30–38 s at 3 fps (`qc/fix2/sheet_0*.jpg`). No other holes, black patches or block artifacts.
- **The bottom of Logan's mouth was blurry.**
  - Cause: the open-mouth patches were composited with a soft feather (0.3 of the ellipse radius, about 7 px), and his 4 patches were low quality.
  - Fix: `prep_patches.py` now feathers `_open` patches by about 1.5 source px. pitch_open, shady_open, thumbs_open and finger_open were regenerated at medium quality and are never upscaled (the old ones are in `gen/crops/lowq/`).
  - Checked at 2x nearest-neighbour (`qc/fix2/mouth_open.png`): the lower lip is crisp. 雷总's, 丝雨's and 胖哥's patches use the same new feather.
- Re-rendered: scene3.mp4 / scene3.clean.mp4, 89.07 s, 1080p24. Scene 3 image spend is now **$3.74** (+$0.33 for the medium patches).

# v4 pass (Dec 27): TV-14 script rows 31, 31c, 45c

Applied the three [v4] rows of `ep01-script.md` (DRAFT v4) that fall in this scene (beats 28–45a). No other line, drawing or voice changed. No new drawings; image spend $0.00. Runtime 95.50 s → **101.83 s** (2444 frames, 50 shots; v3 had 47).

v3 outputs are kept beside the new ones as `scene3.v3.mp4`, `scene3.v3.clean.mp4`, `scene3.v3.clean.noaudio.mp4`, `scene3.v3.subs.json`, `audio/scene3.v3.wav`. Edited scripts have `.bak_v3` copies. Replaced audio (031 mp3/wav, lines.json, lines2.json) is in `audio/v3_replaced/`. Rebuild with `scripts/build_v4.sh` (under the render lock).

## What changed

| time (v4) | row | change |
|---|---|---|
| 9.77–14.75 | 31 | New take, same voice and settings (Davis DragonHD, rate −12%, pitched down ~7%, speakerphone EQ): "I don't give a damn about the American. I want the MODEL. Get me its weights." 0.48 s longer than v3. Caption: 我才不管那个美国人。… The cut to the skybox still lands on "I want" (now 11.86); the ring taps still land on MODEL and weights. |
| 22.34–24.99 | 31b (sigh) | Skybox sigh shot is 2.65 s (was 2.60). The 权重/体重 card now pops 0.12 s after the cut (was 0.6 s), so it is on screen 2.5 s (it was 2.0 s). The click and the dead-line beeps moved off this shot. |
| 24.99–27.72 | 31c NEW | The two spies (existing look-at-each-other two-shot, `v_int` + look patches), slow push-in, nobody in frame speaks. Rex over the speakerphone, line 25.29–27.57: "I am surrounded by goddamn idiots." Caption 我身边全是他妈的白痴。 |
| 27.72–28.77 | 31c "then the click" NEW | Insert of the existing phone drawing (`van_phone`). On the click (27.94) the code-drawn call screen flips from 通话中 00:18 (green) to 通话结束 00:18 (red, bars flat, button grey). Two dead-line beeps, then the cut to 第二天. |
| 93.08–93.95 | 45b | Gasp shot as before, now 0.87 s before the word. |
| 93.95–96.65 | 45c NEW | Hard punch-in on the same sparkly-eyed drawing (`lei_wow`) on the word; 雷总: 卧槽。 at 94.03–94.57. CARD 卧槽 · wòcào · "holy sh—" + red "rude" tag, top left, 93.99–96.65 (2.65 s), same design as the Ep 2 card. Small thump, card pop and chime. |
| 96.65 → end | 45a, final hold | Unchanged, 6.33 s later. |

## Voices

- **031 / 031c (Rex):** same voice entry and settings as v3. The HD voice differs on every call. Take 1 of 031 was heard by whisper as "Give me its weights", so it was regenerated; take 2 reads back as scripted and is the one used (take 1 kept as `audio/audition/v4_031_take1_sttGive.mp3`).
- **045c (雷总):** Yunjian, pitch −6%, `serious` 1.3, rate −10%: the same settings as his other lines in this scene. The reading is forced to wò cào with a phoneme tag (`wo 4 cao 4`), since the dictionary reading of 槽 is cáo. Three takes were made (serious / no style / cheerful); all read back as 我操 (= the same sound as 卧槽). Measured pitch: serious about 130 → 185 Hz, cheerful about 200 → 270 Hz, no-style about 105 Hz with the second syllable unvoiced to the tracker. I used the serious take because it sits in his normal range. The other two are `audio/audition/v4_045c_c.mp3` and `v4_045c_n.mp3`; swap with `scripts/pick045c.py c` after putting the takes back.
- Mouths: 31c is a phone voice over two silent spies; 45c is held on a drawing whose mouth is already wide open. No new mouth patch, no lip movement on either line.

## Review (frames looked at: `qc/v4/sheet_all.jpg`, `fix_van.jpg`, `fix_wow.jpg`)

- Video and audio streams both 101.83 s. Subs: 25 cues (was 23).
- New shots: spies two-shot has two people, four hands, seeds in the same hand as before; no card over a face (a first version carried the 权重/体重 card across the cut and it covered 胖哥's face; fixed by keeping the card on the skybox shot). Phone insert: text crisp, inside the screen, matches the first phone shot's layout; the call timer continues from the first phone shot (00:18).
- 卧槽 card clear of his face and both hands; caption sits on his chest.
- Holds: longest new hold 2.73 s. Cards: 权重/体重 2.5 s, 卧槽 2.65 s.
- The punch-in on 卧槽 is a cut between two zooms of one drawing; kept deliberately because it is on the emphasis word (the qc-lessons exception).
- Audio, by transcription and measurement only (I cannot hear): whisper on the final file returns all three new lines as scripted (卧槽 as 我操, same sound). −15.8 LUFS, peak −1.5 dBFS, FX 4.5 dB under speech as before. Unchanged lines are byte-identical wavs from the same mp3s.

## Departures from the script / brief

1. Row 31c says the spies are "nodding at each other, pleased with 80kg". The only existing two-shot has them looking at each other with 胖哥 frowning; nobody nods. No "pleased" drawing exists and none was made.
2. "Then the click" is shown on a 1.05 s phone insert (existing drawing, code screen) instead of over the spies, so the hang-up is visible.
3. The 权重/体重 card comes in 0.5 s earlier than in v3 so that it reaches 2.5 s without covering the spies.

## Weak spots

- 31c: the spies read as suspicious, not pleased. A whole-face expression patch on 胖哥 would fix it (about $0.07, medium).
- About 0.9 s of near-silence on Rex's back between the end of the sigh (24.1) and the cut to the spies (24.99).
- 45c: no lip movement; the word plays over a held open mouth.
- Carried over from v3: everything in section 4 above.

## Listen to

- 9.8–14.8: Rex's new line (new take of an HD voice; check it still sounds like the same man, and that "Get me" is clear).
- 25.3–27.6: "I am surrounded by goddamn idiots." through the speakerphone EQ.
- 94.0–94.6: 卧槽。 Is the low, flat `serious` take right after a sparkly gasp, or should it be the excited one?
- 27.9: click and beeps now sit on the phone insert.

## Shot boundaries, v3 → v4 (for the score)

| shot | v3 start | v4 start | shift |
|---|---|---|---|
| van … phone (0.00–9.12) | same | same | 0 |
| sky | 11.66 | 11.86 | +0.21 |
| vint2 | 14.42 | 14.90 | +0.48 |
| pang2 | 16.73 | 17.20 | +0.48 |
| shou2 | 18.62 | 19.10 | +0.48 |
| file | 19.67 | 20.15 | +0.48 |
| sigh | 21.86 | 22.34 | +0.48 |
| vint3 (new) | – | 24.99 | |
| hang (new) | – | 27.72 | |
| ext (第二天) | 24.46 | 28.77 | +4.31 |
| every shot from siyust to wow | v3 | v3 + 4.31 | +4.31 |
| wow | 88.78 | 93.08 | +4.31 |
| wowc (new) | – | 93.95 | |
| siyu45 | 90.33 | 96.65 | +6.33 |
| final | 92.91 | 99.23 | +6.33 |
| END | 95.50 | 101.83 | +6.33 |
