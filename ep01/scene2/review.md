# Ep01 scene 2 review (beats 17–27 plus the fork gag 17b1–17b3: the noodle shop)

Runtime is 76.7 s, against a target of about 70. The fork gag (17b1–17b3) was added mid-build.

## 0. What was trimmed to fit

Raw TTS for the 18 lines totalled 78.3 s. After trimming it is 56.6 s. No gag was cut.

- **Pauses:** `prep_audio.py` shrinks every silence inside a line to 0.24 s and trims leading and trailing silence. Four lines keep longer pauses:
  - 017c (sleepy): up to 0.55 s
  - 026 (the beat before 我现在要死了): up to 0.62 s
  - 017b3 (deadpan 谢谢……勺子……老师): up to 0.42 s
  - 022 ("model… plus"): about 0.5 s
- **Tempo:** all dialogue is played 4% faster (ffmpeg atempo 1.04, which keeps pitch).
- **Line 022:** the TTS had an extra sentence ("It learns the physics of the human body from video, then rolls the skeleton forward in time like a weather forecast,"). I cut it, so the line now matches the script exactly: "Technically it's a motion foundation model… plus a little bit of—". This saved 5.1 s.
- **Fillers:** 呃 had already been removed from 018 and 那个 from 021 earlier. 021 keeps its single "um".
- **Overlap:** 023 说人话 starts under the last word ("of") of 022.
- **Gaps:** most gaps between lines are 0.15–0.2 s. The montage, robot and asleep beats are short.
- **Further trims if 70 s is a hard limit:**
  - asleep wide (2.1 s)
  - the flare → play-button → egg chain (2.6 s)
  - the line 019 + 020 + magazine exposition

## 1. Generated images (each viewed at full size before use)

There were 32 image calls, costing $2.19 in total (21 medium keys, 9 low-quality mouth or blink edits and 2 medium masked edits). Every call is logged in `ep01/gen/spend.log`, tagged `"scene": "s2"`.

Checks on every image:
- anatomy (limbs and fingers counted)
- on-model
- no text
- grounding
- expression

| image | use | result | notes |
|---|---|---|---|
| n_wide | 17 open, card | PASS | Logan is on a tiny blue stool and 丝雨 sits across with her phone on a mini tripod. Bowls are flat and all stool legs are on the ground. The sign board is blank. One neon tower has a few glyph-like marks that are not readable. His knees are not as comically high as the script asks. |
| n_owner | 17a | PASS | Original design: grey buzz cut, thick moustache, white towel, navy apron, sleeveless. Both hands grip the bowl rims and the bowls are touching down. A second cook in the kitchen is background only. |
| n_siyu | 17b, 019, 025 | PASS | On-model with the camel coat and cream cardigan. Both hands flat on the table with five fingers each. Phone on the tripod. |
| n_siyu2 | 023, 024 play, 026b | PASS | Deadpan, holding the confiscated chopsticks upright and wrapped in her fingers. Two bowls in front of her. |
| n_tired | 17b wave, 17b3, 026 drain | PASS | Weak wave with five fingers, glasses, bowl flat with chopsticks across it. |
| n_sink | 17c | PASS | Head low over the steaming bowl, forearms on the table. Fog on the lenses is added in code. |
| n_nerd | 018, 021, 022 | PASS | Wide awake and sparkly. The chopsticks are held in a fist-like pointer grip, not a proper chopstick grip, which suits "waving like a laser pointer". |
| n_device | 021, 024 flare | PASS | Matches prop_lantern: ribbed frosted gold barrel, graphite cap with lens, graphite base, braided cable into the phone's charging port. The hologram is drawn in code and rises from the lens. Logan's left hand has five fingers. |
| n_phone | 019 | PASS | Her hand on the phone with five fingers. The blank screen gets 雷总's photo (from sheet_lei) composited in code. |
| n_napkin | 018 | PASS | Clean napkin. The chili-oil chart, skull, 钱 and 30天 are drawn in code. |
| n_pull | 021, 021a | PASS | Same owner pulling noodles, fingers wrapped around the dough. The gold wireframe and ghost arms are code (edge trace plus a stretched copy). |
| n_panic | 026a | PASS | Phone at his ear with fingers wrapped round it; raised hand has five fingers. |
| n_egg | 24 free egg | PASS | His hand sets a saucer flat next to the bowl, thumb on top. The saucer slides in through a code warp. |
| n_fork | 17b1 | PASS | Empty fist raised for the invisible-fork mime; the stab is a code warp. One background tower again has glyph-like neon marks that are not readable. |
| n_offend | 17b2 | PASS | Arms crossed with hands tucked, indignant scowl. The background customer is slurping with the bowl raised and chopsticks in hand. |
| n_fist | 17b3 fist grip | PASS | Chopsticks gripped in his fist with tips in the bowl and noodles hanging from them. Tongue out in concentration. |
| n_scissor | 17b3 scissors | PASS (edited) | Chopsticks crossed in an X with one long noodle hanging. For the flick, the noodle is removed by inpainting (`_noodle_mask`); a faint smudge is left on the nose and chest. |
| n_spoon | 17b3 spoon | PASS | Owner's hand holds a ceramic spoon above the bowl. Minor continuity slip: a short white sleeve shows at the top (he is sleeveless elsewhere); it reads as the towel. |
| n_faceplant | 26b | PASS | Face in the noodles, glasses askew, noodles draped over them. Arms limp, bowl flat. |
| n_asleep | 26c | PASS | Cheek on the table, glasses askew, mouth open. 丝雨 films, and her other hand is near the bowl in the middle of the table rather than clearly pulling it toward her. |
| n_robot | 27 | PASS (styled) | Six wheels on the ground with a shadow, single lens. It came out nearly photoreal, so code (`_paintify`) flattens it and adds ink lines; it still reads slightly more 3D than the characters. |
| patch owner_open, siyu_open, siyu2_open, nerd_open, tired_open, pull_open, panic_open, fork_open, offend_open | mouths | PASS (9/9) | ECC alignment errors 0.010–0.039. The moustache is intact on all of the owner's patches. |
| patch siyu_blink | 019, 025 | PASS | A real two-eye blink, not a wink. |
| patch nerd_empty (medium) | 22 pluck, 024, 026 grin | PASS (fixed) | Empty hand with five fingers. Two faint chopstick stubs outside the mask are inpainted in code. |

**Totals:** 32 of 32 images PASS and none FAIL. Three images needed a code fix: n_scissor's noodle, nerd_empty's stubs and the robot's style.

## 2. Shots (35) and post-render QC

Checks run on `scene2.mp4`:
- a 1 fps contact sheet over all 77 frames
- a frame either side of each of the 34 cuts (68 frames)
- an open-mouth frame for each talking line (17), plus a spot-check of the owner's 17b2 mouth over four frames
- caption timing against word times

**Results:**
- No floating props.
- No black opening: the scene opens on the night wide with the 第一天·晚上 card over the sky.
- No static hold longer than 3 s without motion. Every shot has a push-in or pan plus flaps, blinks, steam, or an FX loop (no warps anywhere since fix pass 1).
- **Flashes:** the only white or gold pulses are one 2-frame flash at the jolt (opacity 0.4) and one 2–3-frame gold flash at the hologram flare. The REC dot blinks at 0.75 Hz. There is no strobing.
- **Caption timing:** every cue starts on its first word and covers its last. The exception is cue 022, which ends 0.1 s before "of" because 说人话 overlaps it on purpose.
- **Audio:** −16.1 LUFS, −1.5 dBTP. FX-to-speech ratio (400 ms RMS) is 1.4 dB.
- **Fixes made after the first render:**
  - The magazine cover and the notes card overlapped the captions, so both were moved up.
  - The notes text wrap put the comma at the start of a line; fixed.

**Gags that are shown on screen, not just heard:**
- bowls slam (camera drop and shake)
- weak wave (now carried by the held tired key + push-in; the drawn wave pose was dropped)
- invisible-fork ask (punch-in cut on 叉子; the stab pose was dropped)
- background slurp
- fist grip and scissor grip with jiggle
- noodle drop: hanging close-up -> hard cut to bowl insert, real noodle cutout plunges in (2 drawings), opaque crown splash + ripple + plip
- 0:3 phone score
- owner holds out a spoon (held key; the drop pose was dropped)
- glasses fogging
- chili-oil chart drawn with the skull landing
- phone slide
- puck plug-in with the hologram rising
- wireframe and ghost arms
- chopsticks yanked away with a "?"
- play-button pupils
- egg plate held in frame (held key + camera move)
- typed video title
- gloom and the 假装听懂 counter
- face-plant splash
- Zzz
- robot swivel with the red eye


## Fix pass (user review 2): no warps, opacity, pose consistency

**What changed**
1. **Warps removed.** Every mesh and soft warp is deleted (the puppet arm, hair sway and breathing warp). Background pixels now move only with the camera.
   - A per-shot residual check confirmed this: consecutive frames were aligned on the camera, then any leftover local motion was mapped. The leftover motion falls only on mouths, FX overlays and the hard cuts.
2. **Pose swaps tried, then mostly dropped after strict A/B review.** Four masked-edit pose keys failed the 100% side-by-side check, so those shots now hold pose A and use camera framing:
   - **tired_wave** FAIL: doubled cuff, and the hand didn't match (finger length, tone, palm). Replaced by a held key with a slow push-in.
   - **fork_stab** FAIL: shelves redrawn, fleece collar lost, translucent shoulder area. Replaced by a held key with a punch-in **cut** (zoom 1.6) on 叉子, plus a whoosh.
   - **nerd_wave** FAIL: both lanterns redrawn, bare forearm with no sleeve, ghost chopsticks after the paint-out, hand mismatch. Replaced by a held key with a push-in and mouth flaps.
   - **spoon_in** (v2) FAIL: see-through spoon and mismatched fingers. v1 was already a FAIL (a whole new person). Replaced by a held key: the owner holds the spoon out.
   - **sink_flick** PASS after two fixes. The patch feather ring had made 丝雨's sleeve fade out at the frame edge, so a solid sleeve band was added. The edit had also redrawn the city and tree, so a depth-based person mask (Depth Anything V2 small, local) now keeps key A's background everywhere except on the two people. Binary alpha with a 1 px edge.
   - **scis_nn** (noodle painted out of the key) FAIL. Every paint-out left a seam or ghost: inpaint smear, a doubled mouth and chin from the texture-shift fill, and a faint noodle shadow from the edit. Replaced with no paint-out (next item).
3. **Noodle drop rebuilt from cuts.**
   - The noodle-hanging close-up (key A, untouched) hard-cuts to an insert of the bowl. The insert is the bowl key framed so no hand or spoon is visible.
   - The real noodle, as a binary cutout of key A, plunges into the broth over 2 drawings on twos.
   - Then comes an opaque crown splash (5 frames), beads and a ripple ring, the splash droplets, emphasis marks and a "plip".
   - The score shot's phone view now shows key A (noodle still hanging).
   - The chili spots on the lenses are gone, because there is no face shot after the drop.
4. **The splash() FX no longer fades.** Droplets stay opaque and pop off at the end.
5. **Fork line** re-recorded as "Ummm……老板，你有……那个……叉子吗？" (English filler, same voice).
6. **Bridge 17d added** (丝雨 pokes his forehead "醒醒！三十天！"; he jolts and wipes his fogged glasses: "我醒着！我……算过了。"), so 18 now starts at 我们的钱. Recorded, captioned, and added to ep01-script.md.
7. **Line 22** (technically it's a…): held key, so no background movement.

**Strict A/B check (100% zoom, every changed prop and limb)**

| pair / composite | see-through, ghosted, smudged, duplicated or missing? | background matches A? | hands match? | result |
|---|---|---|---|---|
| tired / tired_wave | yes (doubled cuff) | yes | no | FAIL, dropped |
| fork / fork_stab | yes (translucent shoulder, collar lost) | no | no | FAIL, dropped |
| nerd / nerd_wave | yes (ghost chopsticks, bare arm) | no (lanterns) | no | FAIL, dropped |
| spoon / spoon_in | yes (see-through spoon) | yes | no | FAIL, dropped |
| scissor / scis_nn paint-out | yes (seam, noodle shadow) | n/a | n/a | FAIL, replaced by cut + insert |
| sink / sink_f (bg-locked) | no (only a natural steam wisp under the finger) | yes | n/a (new hand) | PASS |
| bowl insert + noodle cutout + splash | no (binary alpha, opaque splash) | yes (untouched key) | n/a | PASS |
| wipe / wipe_open (mouth) | no | yes | yes (same key) | PASS |

**Spend:** this round made no new image calls. The fix-pass spend was $0.78, the same as reported before. Of that, about $0.57 went on edits that were later dropped: tired_wave, fork_stab, nerd_wave, spoon_in v1 + v2, egg_clean and scis_nn. Scene 2 total: $2.968 against the $3.19 cap.

## Fix pass v2 (combined-cut review)
- **Score card** 「美国人 vs 筷子：0:3」 now holds 2.6 s (was 1.25 s), with a slow 7% push-in. Everything after it shifts +1.35 s; scene 2 is now 81.9 s.
- **Chopstick continuity (about 57–58 s):**
  - The pluck used to be a fading code-drawn streak over Logan's empty hand, so the chopsticks seemed to vanish. It is now shown on screen: a new insert key (n_pluck) where 丝雨's hand pinches the chopsticks out of his fingers, with a whip pan and speed lines. Then siyu3 (she holds them) → his empty hand with a "?".
  - siyu4 now uses the siyu2 key, so she still holds the chopsticks. Before, it used the tripod key with her hands empty.
  - The empty and grin shots are reframed (zoom 1.45–1.5, x from 370) to keep the old stub paint-out smudge above the left lantern out of frame.
- **Prop continuity walk-through (every cut):**
  - Chopsticks: held in fist/scissor grip → set down across the bowl (thank, sink) → picked up (nerd, nerd2) → plucked (shown) → 丝雨 holds them (siyu3, play, siyu4, siyu5). Logan's empty hand (empty, grin); drain is framed without the bowl.
  - Glasses: on → fogged (sink, flick2) → off and being wiped (wipe) → back on.
  - Spoon: handed over in the spoon shot. It is not visible in the thank shot (his waving hand is empty): minor, left as is.
  - 丝雨's tripod phone shows in the early siyu shots and is absent from siyu2-key shots (after the pluck); her POV / REC overlay continues. Minor, noted.

| key | see-through, ghosted, smudged, duplicated or missing? | background OK? | hands OK? | result |
|---|---|---|---|---|
| n_pluck (new insert) | no: 2 hands, 5 fingers each, sleeves attached, solid chopsticks | yes | yes | PASS |
| empty (old paint-out key) | smudge above the left lantern | n/a | yes | PASS only as reframed (smudge out of frame) |

Spend v2: n_pluck $0.088. Scene 2 total: $3.056.

## Round 3 (v3 script, user review)
Changes:
- **Mouth bug fixed.**
  - tired_open2, fork_open2, nerd_open2 and wipe_open2 are centred on the measured mouth line and span it corner to corner. The empty and grin shots use nerd_open2.
  - The first tired_open2 still stopped about 8 px short of the right corner and redrew the nose, which would flicker. It was redone with a ROTATED ellipse along the sloped mouth (new 5th value in CROPS) and now passes.
- **Opening:** new key n_wide_empty, with no bowls on the table. The owner then sets the bowls down (owner shot, the existing key).
- **Score card:** 「美国人 vs 筷子：0:1」, with one buzz.
- **17c:** "我……我……马上……睡觉……" (re-recorded). Sink shot (eyes droop, glasses fog) → plant17: a tight framing of the faceplant key with a camera drop, opaque broth splash on both sides of his face, a steam puff and impact marks. This framing is different from the 26b ending, so the second faceplant reads as a callback.
- **17d:** siyu6 "醒醒！" (0.7 s), then the forehead-poke shot is held for 2.1 s.
- **24a, new:** the play-button-eyes shot now has her line "哇……家人们一定会喜欢的！这个要上热搜！" (lip-flapped) and the card 上热搜 shàng rèsōu = to trend. 024a was added to prep_audio.
- **Egg cut** removed: the shot and its SFX are gone.
- **26a:** new key n_panic2. The owner holds the phone OUT in front of him, thumb over the screen, other hand raised. New mouth patch panic2_open.

| key / patch | see-through, ghosted, smudged, duplicated or missing? | background OK? | hands OK? | result |
|---|---|---|---|---|
| tired_open2 v1 | nose redrawn inside the mask; right corner 8 px short | yes | n/a | FAIL (redone) |
| tired_open2 v2 (rotated mask) | no | yes | n/a | PASS |
| fork_open2 / nerd_open2 / wipe_open2 | no; full width | yes | n/a | PASS |
| n_wide_empty (whole edit used as its own shot) | no; clean tabletop | yes (slight global re-render, but it's a separate shot) | yes | PASS |
| n_panic2 | no; 2 hands, phone held out, thumb on the screen | yes | yes | PASS |
| panic2_open | no; wide yell under the moustache | yes | n/a | PASS (teeth are cartoonish) |

Prop continuity:
- Bowls: none in the wide → the owner sets them → on the table for the rest.
- Chopsticks: unchanged from v2 (plucked → 丝雨 holds them in play/siyu4/siyu5).
- Glasses: fogged in sink → face down in the bowl (plant17) → fogged at the poke → wiped.

QC: per-shot contact sheet (110 frames), talking frames at 100%, residual-motion check on wide/plant17/play/panic (only FX, cards and mouths move; no warps), loudness −15.9 LUFS, length 86.4 s.

Weak spots:
- Continuity jump: he is face-down in the bowl at the end of plant17, and his head is up over the bowl in the poke shot two cuts later. The siyu6 cut sits between them, but a sharp viewer may notice.
- The owner shot already has one bowl down as he sets the second (the key's pose).

Spend round 3 (s2): mouths $0.095 + n_panic2 $0.088 + n_wide_empty $0.071 = $0.254 (including the tired redo). Scene 2 total: $3.330.

## Round 4 (mouth blur, tiredness setup, head continuity)
New beats 16x-16z: yawn on arrival with the carry-on → 你还好吗？ → 我……坐了十四个小时飞机……没睡觉…… (jet: wide + tight) → wide, 倒时差。吃完就好了。 with gold card 倒时差 dǎo shíchā. Then the owner serves. 17b3 is now a new key (n_thank: spoon in hand, half-lidded, not smiling), with the line re-recorded slower, lower and quieter. The poke shot uses a new key (n_pokeplant): he is still face-down in the bowl, two pokes, then cut to the wipe with him upright.

| item | new key/patch | duplicate/missing limbs | hands match | see-through | result |
|---|---|---|---|---|---|
| n_yawn | key | no | yes (fist to mouth, hand on handle) | no | PASS |
| n_jet | key | no | yes (arms folded) | no | PASS (bags very dark, bruise-like) |
| n_thank | key | no | yes (spoon opaque) | no | PASS |
| n_pokeplant | key | no (her one arm from the right) | yes | no | PASS |
| jet_open2 / thank_open2 | mouth | n/a | n/a | n/a | PASS (corner to corner, crisp) |
| tired_open2 v2 (medium) | mouth | n/a | n/a | n/a | FAIL (leftover closed-line dot at left corner) |
| tired_open2 v3 (wider rx, low) | mouth | n/a | n/a | n/a | PASS |
| panic2_open v2 (taller) | mouth | n/a | n/a | n/a | PASS |
| fork/fist/nerd/wipe _open2 | mouth | n/a | n/a | n/a | PASS with tight alpha (kept) |
| tired_eyes (big eye mask) | eyes | n/a | n/a | n/a | FAIL (redrew glasses, eyes wider) → replaced by tired_bagL/R (PASS) |
| fork_eyes / fist_eyes | eyes | n/a | n/a | n/a | PASS |
| nerd_eyes (big mask) | eyes | n/a | n/a | n/a | FAIL (frame redrawn, stray stroke) → nerd_bagL/R (PASS) |
| wipe_eyes v1 | eyes | n/a | n/a | n/a | FAIL (drew glasses on while he wipes them) |
| wipe_eyes v2 ("NOT wearing glasses") | eyes | n/a | n/a | n/a | PASS (open eye a bit wider: reads as the jolt) |

Under-eye bags by shot: yawn, jet, thank (in the key); tired/drain, fork, fist, nerd (+empty, grin) and wipe (patches). No bags: scissor (chopsticks cross the face), sink (glasses fogged white), and faceplant/pokeplant/asleep (face hidden).
Head continuity: plant17 face-down → pokeplant face-down → wipe upright (the jolt is the cut on the second poke).

QC: contact sheet at 1 fps of 0-50 s, talking frames at 2-4x (jet, thank, tired, panic2), residual-motion check on yawn/jet/jet2/thank/flick2 (only mouths, steam, FX and cards move; yawn shows even edge energy from its pan resample, no warp code), loudness −16.0 LUFS, length 96.4 s. No bowls on the table before the owner serves; 丝雨's bowl is kept out of frame in siya.

Weak spots:
- jet's under-eye bags are dark purple (bruise-like), heavier than in the other shots.
- Eyelids get heavier only through the keys (yawn → jet → thank → faceplant); the patched mid-scene shots (fork/fist/nerd) only got bags, because large eye masks redrew the glasses.
- The suitcase is in yawn and jet but not in the wide (wide_empty key).
- The yawn (016x) is TTS; check it by ear.

Spend round 4 (s2): 4 keys ~$0.38 + eye patches ~$0.48 (including 3 FAILs) + mouths ~$0.20 + bags $0.08 = $1.19. Scene 2 total: $4.517 (cap $4.65).

Round 4b (user note: "at 1:57 it didn't make the sighing sound, it spelled out the sigh"): 016x is now a synthesized yawn (scripts/yawn.py, 1.9 s, "haaa→ahh→mm", level matched to 016y2). Whisper: the old TTS read as "Hare. MMH."; the new one reads as "Hoooo!" / 啊, and as "Uhhhhhhmmmm" in the final mix. tts.mjs no longer generates 016x. The other scene 1-2 lines with sound words (004, 014, 017b1, 021 fillers; 024a 哇; 026a 啊) transcribe as natural 嗯/啊, so nothing else needed fixing. Scene 2 re-rendered: 96.2 s, −16.0 LUFS. Scene 1 unaffected.

## Round 5 (user notes)
- Yawn is out of the cut: the yawn drawing now has only a soft unvoiced exhale (−14 dB under speech; scripts/yawn.py cut). Options reel for the user: scene2/audio/yawn_options.mp3 + yawn_options.txt (5 attempts; N beeps before option N). Whisper on each: 1 "Uuum", 2 "Hoooom", 3 "Hoooom!", 4 "Ah!"/啊, 5 "*Sigh*"/啊: none is a word. Rejected TTS IPA attempts read as "Hi.", "Palm." or "Ha.".
- Lantern-light spots on his face: these were the chili-oil specks I drew on his lens and cheek in the thank shot. Removed. No other face overlays in the noodle-shop shots (checked: yawn, jet, tired, fork, offend, fist, scis, thank, sink, wipe, nerd, grin, drain, play).
- Wake-up: 守仁！你醒醒！你记得我们只有三十天吗？ re-recorded. 丝雨's face on 守仁！, then the face-down poke shot with pokes on 醒 / 醒 / 三十天 (SFX on each), then the jolt + wipe. Captions split into two cues.
- QC: 96.7 s, −16.0 LUFS, previews of yawn/thank/siyu6/flick2/wipe; whisper on the first 4 s hears only 你还好吗 / 我 (no yawn word). No image spend.

## v4 pass (Dec 27): TV-14 script revision, rows 17b1 and 17b2
Only the two [v4] rows in this scene were applied. Rows 28–31c (spy van) are not in this scene (it ends at row 27). No new drawings, no image spend. Length 96.67 s → 98.96 s.

**What changed**
- **17b1 (17.90–22.07 s)** Logan: "Ummm……老板，请吻……你有叉子吗？" Same voice and settings (Brian Multilingual, zh rate −6%). Source take `audio/src_v4/017b1_sep2.mp3` (`scripts/tts_v4.mjs`; ep01/audio/ was not touched).
  - 吻 is said as its own syllable after a short gap ("请 … 吻。"), slowed 28%. Measured contour of 吻 in the final wav: 117 Hz → 97 Hz → 120 Hz (down 3.2 semitones, back up 3.6): a dipping third tone. For comparison, a reference take of the correct 请问 (not in the cut) has 问 peaking at 187 Hz and falling to 95 Hz with no rise.
  - Whisper writes the take as "请,吻" from the line alone and "请稳" from the final mix (稳 is also wěn, third tone). Takes rejected: 请吻 said together (plain, phoneme `qing 2 wen 3`, and slowed) came out as a rise on 请 then a 200 → 90 Hz fall through 吻 with no rise, and Whisper wrote 请问; two "请，吻" takes rose 6 semitones at the end and Whisper wrote 请闻 (wén).
  - A forced `wen 3` phoneme tag gave audio identical to the plain text, so the take used has no phoneme tag.
- **New card** (code-drawn, `mk_kiss_card` in render.py): 请问 qǐng wèn = excuse me, may I ask ✓ / 请吻 qǐng wěn = please kiss ✗. Pops on 吻 at 19.93 s, top-left, up 2.6 s to the end of the fork shot (through the existing punch-in on 叉子). The fork shot is 0.54 s longer (4.29 → 4.83 s), 0.36 s of that a hold after the line so the card gets its 2.6 s.
- **17b2 (22.68–27.05 s)** owner: "吻？！不吻！叉子也没有！你怎么不要个奶瓶？" Same voice and settings (liaoning Yunbiao, +4% / +3%). The forehead vein now pops on 不吻. The customer's slurp sits in a 0.95 s pause after 叉子也没有！ (pause lengthened in prep_audio.py), still on the offend drawing.
- **New shot "react" (25.69–27.35 s, 1.66 s)**: the baby-bottle half plays over Logan's face: the existing fork drawing (n_fork with its eye patch), mouth closed, tight framing (zoom 1.62 → 1.70), one code-drawn sweat drop and a quiet falling tone. No lip movement is needed (the owner is off screen), so no new mouth patch.
- Captions: 17b1 rewritten; 17b2 split into two cues at the cut so the punchline is not shown early.
- Everything from the fist-grip shot on is unchanged and starts 2.28 s later.

**Shot boundaries that moved (v3 → v4)**: offend 21.99 → 22.53; react new at 25.69; fist 25.07 → 27.35; every later boundary +2.28 s (scis 28.60, score 30.20, spoon 32.80, thank 33.85, sink 37.76, plant17 41.68, siyu6 43.13, flick2 43.94, wipe 47.11, nap 49.78, siyu2 52.96, phone 54.86, mag 57.41, nerd 61.53, dev 62.67, pull 65.51, nerd2 70.66, pluck 73.33, siyu3 74.00, empty 74.99, flare 76.17, play 77.02, siyu4 80.98, grin 85.00, drain 87.39, panic 88.94, siyu5 90.95, plant 92.16, asleep 94.16, robot 96.26, end 98.96). Nothing before 22 s moved.

**Review (anime-review checklist)**: `qc/v4_sheet_all.jpg` (36 frames over the scene) and `qc/v4_fix.jpg` (20 labelled frames, 17.75–30.5 s) looked at. Video and audio streams both 98.95 s. Card text matches the script; tick and cross are drawn shapes; the card clears his face in both framings and the captions. One mouth in the talking frames (same patches as before). Chopsticks/bowl state unchanged across the new cut (the react shot is the fork drawing: fist still raised, chopsticks not yet picked up; the next shot is the fist grip as before). Audio: −16.0 LUFS, −1.5 dBFS peak; the scene has no music of its own. Whisper on the final mix returns every line (`qc/v4_whisper.txt`; 吻 comes back as the homophone 稳; the English line 22 is skipped in Chinese mode and was confirmed separately). The mix outside 17.5–27.4 s correlates 0.996 with the v3 mix after the 2.28 s shift. Audio was checked by transcription and measurement only.

**Departures from the script**
- Script order is "customer slurps, then cut to Logan for the baby-bottle half"; built that way, which means the slurp now falls inside the owner's line (in a pause) instead of after it.
- 请吻 is spoken as two separated syllables (请 stays low; no tone sandhi) because the joined reading did not measure as a dip.

**Weak spots**
- Logan's face in the react shot is the sheepish half-smile of the fork drawing, not a new crushed expression; the sweat drop carries the reaction.
- The react shot is a tighter framing of the drawing used two shots earlier (the offend shot sits between them).
- The fork shot is 4.83 s on one drawing, broken only by the existing 1.1 s punch-in; the longest unbroken framing is 3.1 s.
- The owner's dialect voice says 吻 with its own tones; Whisper hears wěn.
- The slurp pause makes the owner stop for almost a second mid-rant.

**Listen to**: 19.5–20.5 s (does 请…吻 sound like "kiss", third tone, and not 问 or 闻?); 22.7–27.1 s (owner's new line, the pause for the slurp, and the baby-bottle line over Logan's face).

**Kept**: `scene2.v3.mp4`, `scene2.v3.clean.mp4`, `scene2.v3.subs.json`, `scripts/subs.v3.json`, `audio/scene2.v3.wav`, `audio/v3_replaced/` (017b1.wav, 017b2.wav, lines2.json, scene2.wav), `scripts/*.bak_v3`. All takes are in `audio/src_v4/`. New scripts: `tts_v4.mjs`, `qc_pitch.py`. captions.py now writes its temp files to this pass's own scratch folder.

Spend: images $0.00. Azure TTS: 11 short requests on the free key.
