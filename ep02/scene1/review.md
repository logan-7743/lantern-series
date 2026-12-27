# Ep02 scene 1 v2, "The morning run": review notes

Built from `ep02-script.md` v2 (Dec 26), Scene 1 lines 1-20. The first version of this scene (丝雨 comes to the apartment, envelope opened) was dropped mid-build when the script changed; its files are kept in `v1_unused/` and are not in the film.

- `scene1.mp4`: 67.8 s, 1920x1080, 24 fps, H.264 + AAC, captions burned in (Chinese + pinyin + English, gold target words).
- `scene1.clean.mp4`: same picture and sound, no captions.
- `scene1.subs.json`: 15 cues. Gold words: 外国人, 青, 熊猫, 装, 越快越好, 马上 (支付 is on screen only, on the phone).
- Audio: -15.9 LUFS integrated, sample peak -3.5 dBFS. Music is at least 22 dB under dialogue + SFX in every spoken line. Stems in `audio/`: `scene1.wav` (full mix), `scene1.sfx_dialogue.wav` (music-free), `scene1.music.wav` (ducked music), `scene1.music_unducked.wav`.

## Shots

| # | Time (s) | Script line | Key drawing | What happens |
|---|---|---|---|---|
| 1 | 0.00-3.40 | 1 | wide_sleep (v1) | Asleep on the keyboard, melted ice bag on LEFT calf, sealed gold envelope + grey cap (recoloured in code) + Lantern on the desk. Alarm. Card 第二天早上. |
| 2 | 3.40-5.40 | 2 | logan_lift (v1) | Head up: black eye, bandage, key marks. Alarm slapped off. |
| 3 | 5.40-8.50 | 2 | env_cu (v1) | Sealed envelope, GFC seal (drawn in code). HUD 未读：1 for 2.65 s. |
| 4 | 8.50-9.71 | 3 | logan_cap (v1) + mouth | "Nope." holding the cap. |
| 5 | 9.71-11.73 | 3 | cap_on | "Run first." Seen from behind: grey cap on, black hoodie and sweatpants tucked into socks, shoes in hand, at the door. Sealed envelope uncovered on the desk in the foreground. |
| 6 | 11.73-15.13 | 4 | street_wide | Old street, Logan small, jogging in. Card 新海 · 老街. |
| 7 | 15.13-18.15 | 5 | auntie | Bun auntie waves the steamer lid. QR placard drawn in code. |
| 8 | 18.15-19.75 | 5 | run_side | Side-on: he looks back at the buns, keeps running (camera pan + step bob). |
| 9 | 19.75-22.48 | 6 | kid_point + mouth | "妈妈，快看！外国人！" |
| 10 | 22.48-25.48 | 7 | logan_grin + mouth | Jogging on the spot, waves. |
| 11 | 25.48-27.86 | 8 | kid_sparkle + mouth | Sparkle eyes. |
| 12 | 27.86-30.42 | 9 | kid_point + mouth (closer) | Points at the eye. |
| 13 | 30.42-34.48 | 10 | logan_touch + mouth | Touches the bruise, winces. "Ummm" is the English filler. |
| 14 | 34.48-37.81 | 11 | kid_sparkle + mouth | Correction. Cards 青 / 黑色 and 熊猫眼. |
| 15 | 37.81-39.31 | (12) | logan_touch | Logan takes it, flat. Cards stay up (青 card 3.8 s total, 熊猫眼 2.8 s). |
| 16 | 39.31-42.58 | 12 | mum_drag | Mum (back to camera) tows the kid off; he waves. |
| 17 | 42.58-44.58 | 13 | phone_hand | Phone rings: 刘丝雨 来电 (screen drawn in code). |
| 18 | 44.58-47.90 | 14 | siyu_desk + mouth | 丝雨 at her desk, phone on her shoulder, typing. |
| 19 | 47.90-51.09 | 15 | siyu_desk + logan_phone | His panel slides in: split screen. Card 装. |
| 20 | 51.09-53.09 | 16 | logan_phone + mouth | His panel takes the frame. "今天？！十家？！" Card 装 stays (4.1 s total). |
| 21 | 53.09-56.29 | 17 | siyu_desk + mouth (closer) | Card 越快越好 (2.65 s). |
| 22 | 56.29-58.39 | 18 | logan_ok + mouth | Confident drawing (small smile, fist up), focus lines. "好！我马上到！" |
| 23 | 58.39-61.86 | 19 | siyu_dead + mouth | Deadpan. |
| 24 | 61.86-65.46 | 20 | phone_hand | Scan screen, then 支付成功 ¥3 for 2.5 s (drawn in code). |
| 25 | 65.46-67.76 | 20 | baozi_run | Bun in his mouth, proud, sprinting. Hard cut. |

No shot runs over 4.1 s. 20 to 21 to 22 to 23 cut between different drawings; 18 to 19 to 20 is one continuous sliding-panel move, not cuts between zooms of one drawing.

## Voices

| Character | Azure voice | Note |
|---|---|---|
| 安守仁 | en-US-BrianMultilingualNeural | Same as Episode 1. Chinese spans at -7% rate. |
| 丝雨 | zh-CN-XiaochenNeural | Same as Episode 1. Sentence-boundary silence set to 0 ms. |
| 小孩 | zh-CN-XiaoshuangNeural | New. Azure's child voice. |
| 妈妈 | zh-CN-XiaoqiuNeural | New. |
| 包子阿姨 | zh-CN-XiaoruiNeural | New. Older-woman voice; the Episode 1 pharmacy 阿姨 was XiaomoNeural, so they differ. |

Speech-to-text read-back (Azure STT on every line, both the raw TTS and the tightened files used in the mix; whisper large-v3-turbo on 03, 05, 06, 08, 10, 11, 12, 14, 16, 19): every line came back as scripted. Homophone spellings only: 青了 heard as 轻了/亲了 by Azure (whisper: 青了), 十家 as 十佳/石家, 守仁 as 守人. Line 3 came back "Nope, run first." Nobody has listened to any of it: the checks are text only, so tone, emotion and the child voice's charm are unverified.

No non-verbal sound is written as TTS text. The alarm, ringtone, footsteps, steam, scan beep, payment ding, street murmur and all other effects are synthesised in `scripts/audio.py`. "熊猫叔叔再见！" (optional) was recorded as `audio/12b.mp3` but left out: adding it would hold the mum shot for about 4.6 s.

## Continuity checked on the frames

- Black eye: his LEFT eye (viewer's right) in every Logan key, apartment and street, matching Episode 1. Bandage strip on the left cheekbone under it in all of them.
- Glasses on in every shot (he runs in them).
- Calf: the melted ice bag is on his LEFT calf in shot 1, matching Episode 1. On the street he wears long black joggers, so the calf is not seen.
- Outfit identical in all street keys (wardrobe round): plain black hoodie, black sweatpants tucked into light-grey socks, plain white shoes, plain grey cap worn in every street shot. Reference sheet: `ep02/ref/logan_ep02_outfit.png`.
- Envelope: sealed in shots 1 and 3, uncovered on the desk in shot 5, never opened. Seal reads GFC (code).
- Cap: on the desk (1, 3), in his hands (4), on the envelope (5). He does not wear it on the run.
- Phone: at his RIGHT ear in his RIGHT hand (19, 20, 22); in his right hand in shots 17, 24, 25. 丝雨: phone wedged on her RIGHT shoulder (18, 19, 21), then held in her RIGHT hand at the same ear (23).
- Limb count: two arms and five-finger hands on every figure in every key (looked at each key at full size).
- Mouth patches: 8 in use (cap, kid x2, grin, touch, desk, deadpan, phone). Each checked at 3-5x against its base: one mouth, corners matching, no leftover closed line, no seam.
- All readable text is drawn in code with the Episode 1 fonts: the two title cards, HUD, the three learner cards, the phone's call / scan / paid screens, the QR placard (扫码支付, 包子铺), the GFC seal. The QR pattern is decorative noise, not a real code. The payment screen uses an orange tick, no real payment-app logo or colour scheme.
- Shop signs in the generated street keys are blank boards or unreadable smudges, mounted in perspective; I found no real brand names.
- Captions never cover a face or a learner card. In shot 7 the caption covers the bottom line (包子铺) of the QR placard.

## Deviations from the script, and why

1. Line 3: "Nope." is on Logan holding the cap; "Run first." plays over the insert of the cap on the envelope. He is not seen dropping the cap or grabbing the shoes in one drawing; the insert shows the result (a hand is taking the shoes).
2. Line 5: the auntie wears a food-stall face mask. This saved a mouth patch when the budget was tight after the script change; her line plays over her masked face with no mouth movement.
3. Line 9: the kid "points at the black eye" reuses the pointing drawing from line 6 in a closer framing.
4. Line 11's card is two cards (青 vs 黑色, then 熊猫眼), and they stay up over an added 1.5 s reaction shot of Logan so each is readable for 2.5 s or more.
5. Line 12: "Logan, flat" is that reaction shot before Mum's line, not after it. Mum is seen from behind for her line (no mouth patch needed). Mum carries one shopping bag here and two in shots 9 and 12.
6. Line 13: both a split screen and cuts are used.
7. Lines 14-19: no phone filter on 丝雨's voice; she is on screen (or in the split) for all of her lines.
8. Lines 16 and 18 (fixed after first review): line 16 keeps the startled phone drawing (logan_phone, now with a short camera jolt); line 18 has its own confident drawing (logan_ok, fist raised, own mouth patch lok_open) with the focus lines. Before the fix both lines used the startled drawing.
9. Line 20: he is not shown turning back or scanning the placard; it goes phone scan screen, 支付成功 ¥3, then the bun-in-mouth sprint. He does not leave the frame before the hard cut.
10. HUD 未读：1 sits at the top right of the envelope close-up, over the cap, not over the envelope.
11. Card 越快越好 appears about 0.6 s before she says the phrase, so it gets its reading time.
12. Length 67.8 s (target 60-75).
13. No blink patches were made (budget went to the new keys).
14. 21 keys are in use across the two rounds, more than the 12-16 planned.

## Known weak spots

- Nobody has heard the audio. Listen to all of it, especially: the kid (lines 6, 8, 9, 11) and whether XiaoshuangNeural sounds like a small boy; line 11's "青了"; the auntie's call (5); Mum (12); 丝雨's 14 and 19 (stress vs deadpan); line 3's English "Nope. Run first."; the music balance on the street (pizzicato + marimba), the quiet ticking cue under the call, and the alarm and ringtone levels.
- The running is three still drawings (wide, side, front) with camera moves, speed lines and footstep sounds. In the wide shot he is frozen mid-stride for 3.4 s while the camera pushes in.
- Shot 10: "jogging on the spot" is a whole-frame bob; his body does not move.
- The phone-in-hand drawing came out as a left hand and is mirrored in code to read as his right hand. The street behind it is mirrored too; it has no text, so it does not show.
- The running shoes in shot 5 were drawn with three side stripes that looked like a real brand. I painted one plain panel over them in code (`gen/cap_cover_raw.png` is the original). The panel looks a little flat up close.
- 丝雨's office is a new, undefined place, and her face in the two desk drawings is a little more realistic than in Episode 1.
- The 装 card overlaps the edge of 丝雨's hair in the split screen (not her face).
- Line 10's mouth patch has a pale rim on the lower lip at 3x zoom; it is not noticeable at normal size.
- The kid's open mouth is large against his closed smile, so his flaps pop.
- Mum's bag count changes (see deviation 5).
- Shot 2 shows his head already up a little; the lift itself is the cut from shot 1.
- Loudness range is 11.5 LU (the alarm and ringtone are loud against the quiet apartment).

## Image spend

Total: **$6.36** for 76 calls ($4.88 before the wardrobe round, $1.48 in it, of the $3.00 allowed for that round) (all gpt-image-2 on Azure, medium quality, logged per call in `gen/spend.log`). The original cap was $4.00; the coordinator raised it to $5.00 after the script change because more than $1.50 of first-version drawings became unusable. No real photo was sent to the image model: references were Episode 1's drawn keys and this scene's own drawings. 丝雨, the kid, Mum and the auntie come from text descriptions and drawn references only.

In the film ($2.26; includes logan_ok 0.090 and lok_open patch 0.082 added for the line 16/18 fix):

| Call | $ | Call | $ |
|---|---|---|---|
| wide_sleep (v1) | 0.084 | logan_lift (v1) | 0.089 |
| env_cu (v1) | 0.071 | logan_cap (v1) | 0.089 |
| cap_open patch (v1) | 0.082 | kid_point | 0.058 |
| auntie | 0.057 | siyu_desk | 0.088 |
| logan_grin | 0.089 | cap_cover | 0.072 |
| logan_touch | 0.089 | logan_phone | 0.089 |
| street_wide | 0.074 | run_side | 0.089 |
| kid_sparkle | 0.072 | mum_drag | 0.073 |
| phone_hand | 0.072 | baozi_run | 0.089 |
| siyu_dead | 0.088 | kids_open patch | 0.082 |
| kidp_open patch | 0.082 | ltouch_open patch | 0.082 |
| grin_open patch | 0.082 | desk_open patch | 0.082 |
| lphone_open patch | 0.082 | dead2_open patch | 0.082 |

Not in the film ($2.62, first version of the script; files in `v1_unused/gen/`): screen 0.072, door_siyu 0.103, siyu_deadpan 0.088, touch_eye 0.089, phone_pov 0.088, rip 0.071, logan_flat 0.089, siyu_spot 0.088, card_cu 0.056, siyu_vibrate 0.087, logan_panic 0.089, siyu_shout 0.088 + 0.103 (redo), siyu_wide 0.087, siyu_shades 0.088 + 0.088 (redo), reveal 0.088, logan_mirror 0.088 + 0.089 (redo), and 12 mouth patches at 0.082 each (dead, door, touch, flat, panic, spot, weye, vib, shades, shout x2, mirror).

No second-round drawing needed a redo.

## How it was built

- Python: `/opt/homebrew/bin/python3.11` has no OpenCV or scipy on this machine, so everything ran with `/private/tmp/claude-501/s/204119412458/scratchpad/illustrated/venv/bin/python` (numpy, OpenCV, PIL, scipy). That environment is in a temp folder and can disappear; nothing was installed.
- Order: `scripts/tts.mjs` (lines in `lines.src.json`), `prep_audio.py`, `mkjobs2.py` + `img.py` (keys), `prep_crops.py` + `mkjobs2.py` + `prep_patches.py` (mouths), `times.py` (timeline), `audio.py`, `subs.py`, `render.py`, `captions.py`, `qc_frames.py`.
- One full render at a time. The first full render was reviewed frame by frame and replaced by a second with four timing fixes (HUD, 越快越好 and 支付成功 held to 2.5 s or more; the reaction shot added). Captions were then re-burned once to stop the kid's line 11 caption running into the reaction shot; the picture was not re-rendered for that.
- QC sheets: `qc/fin_*.jpg` (frames from the final captioned file: in, middle and out of every shot, two mouth-open frames per line, every card), `qc/psheet2_*.jpg` and `qc/psheet3_0.jpg` (mouth patches), `qc/k2_*.jpg` (keys), `qc/resid.jpg` (motion residuals).


## Wardrobe round (Dec 26, owner's notes)

What changed:
- Reference sheet made first: `ep02/ref/logan_ep02_outfit.png` (+ `README.md` with the outfit wording, `READY`).
- Cap is grey everywhere. Apartment keys (wide_sleep, env_cu, logan_cap) were recoloured in code by `scripts/recolor_cap.py`: a per-pixel colour change inside a box around the cap, no geometry change. Originals in `gen/old_outfit/`.
- Line 3: shot 5 is a new drawing (`cap_on`): he is at the door seen from behind with the cap on and shoes in hand; the sealed envelope stays uncovered on the desk. He is in the grey home hoodie and shorts in shot 4 and in the black outfit in shot 5, so the cut reads as a small time skip (he got changed). The moment of putting the cap on is not drawn.
- Redrawn in the new outfit, each from the reference sheet plus the old key for composition: street_wide (twice), run_side, logan_grin, logan_touch, logan_phone, logan_ok, baozi_run, phone_hand (black hoodie cuff). New mouth patches for grin, touch, phone and ok (`qc/psheet5_0.jpg`, ring error 0.010-0.011).
- baozi_run is now full body; the camera tilts down from the bun to the tucked sock. The wide shot pushes in on him (1.0 to 1.3).
- Line 18: fist is now to the right of the caption, not under it.
- The striped shoes and their painted panel are gone with the old cap_cover drawing.
- Timing, audio and captions are unchanged (67.75 s).

Spend this round: $1.48 (17 calls, medium): sheet 0.089; 11 key calls 0.97 (street_wide and cap_on twice each; one mum_drag attempt unused); 4 mouth patches 0.33.

Weak spots from this round:
- Socks in the wide shot: he is small, so the grey socks are only a thin light band above the shoes. They read clearly in shot 5 and in the final sprint.
- The sheet and keys draw the pants gathered just above the socks rather than visibly inside them.
- Mum's bag count is NOT fixed: the redraw still showed one bag and changed the composition, so the original drawing stays (`gen/old_outfit/` has both).
- First street_wide and first cap_on (wrong, fancier room) were discarded.
- The cap crown is cropped at the top of frame in the side-on run and the two eye-touch shots.
- cap_on shows the back of the cap with its strap opening; the cap is worn forward.
- Full QC set (`qc/fin_0..12.jpg`, 113 frames) viewed after this render. `qc_resid.py` was not re-run; no new motion types were added.
