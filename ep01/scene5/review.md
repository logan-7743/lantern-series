# Scene 5: THE FIGHT (beats 59–89): review

**Outputs**
- scene5.mp4: captioned
- scene5.clean.mp4: no captions
- scene5.subs.json
- audio/scene5.wav: the mix
- audio/scene5.sfx_dialogue.wav: SFX + dialogue stem. It has no musical stings (no waltz or brass), so the music pass can drop it in under a score.

Runtime: 68.63 s (1647 frames at 24 fps) after round 6.

**Image spend (scene=s5):** $10.89 of the $15.03 cap ($6.03 + $9 for round 6).
- About $0.25 of that went on failed attempts: two moderation blocks on becu_open, one block on jab_impact, a mis-placed tri3_eye patch, and the failed dclose_eye patch.

## Gloves and outfit decision
Both fighters wear black open-finger MMA gloves throughout, matching:
- the cold open (scene1 logan_cage and biao_cage);
- scene 4's cage keys (logan_cage, biao_stare);
- every scene 5 key.

Only scene 4's `logan_reveal` (the change-of-clothes beat) is bare-handed, and he gloves up between scenes.

Known drift: the model gave Logan a black shin guard on one leg in fly_step, knee_rise and kick_buckle. He has none elsewhere. It reads as gear, not as an extra limb, but it is an outfit inconsistency.

## Triangle: hologram approach (round 3, after user rejection)
The user rejected every drawn full-lock image:
- tri_locked / tri_tap2: leg about 2x too long, plus an extra limb.
- tri_locked3 / shake3: 阿彪's arm in the wrong place.
- tap_insert: slapping an empty thigh.

**The full lock is never drawn now.** tri_locked3, shake3 and tap_insert were removed from the cut (and from KEYS).

Before and after: `qc/triangle_before_after.jpg`.

**New beats 82–88**

| shot | time | content | verdict |
|---|---|---|---|
| crash | 52.38 | Inverted impact frame, then a blurred mat with focus lines and a dust ring. No bodies. | PASS |
| holo | 52.79 (1.58 s) | Lantern HUD built straight from the Blender mannequin (`scripts/holo.py`, pose triangle_locked, camera front_left_high). It is framed as 丝雨's laptop (lantern_frame) and pushes in 1.0→1.04, with labels popping in at 0.15, 0.45 and 0.8 s. See the details below this table. 084 starts on it. | PASS |
| tapc | 54.38 | NEW key tap_mat: ECU of 阿彪's glove slapping the mat. The shot cycles a code-lifted frame (tap_mat_up) every 2 frames, with emphasis marks on contact. | PASS (5 digits) |
| shake | 55.33 | NEW key logan_calm: Logan lying on the mat, head and shoulders, calm, black eye screen-right. 085 flaps on the calm_open patch. | PASS |
| shake2 | 57.25 | NEW key logan_hand (an edit of logan_calm): friendly smile, offering a gloved hand, sparkles. Flaps on hand_open. This is the 认识 gag, intercut with becu2. | PASS |
| becu2, becu3 | 59.63, 61.42 | biao_ecu with a growing red tint | PASS |
| tapc2, tapc3 | 60.46, 62.0 | tap_mat; the faster tap runs on 认输 | PASS |

**holo shot detail**
- Colours: Logan in gold with pulsing legs; 阿彪 in dim amber with a pink head; the trapped arm in red.
- Labels: 三角绞 · 锁定 ✓ / 成功率 99%; 一只手臂在里面, with a leader line to the red arm; 脚踝锁在膝盖后, with a leader line to the figure-four; name tags 阿彪 / 安守仁.

**New keys:** tap_mat, logan_calm, logan_hand. All viewed full size, limbs and gloves OK, bruise on the correct side.

**Re-checked existing keys**
- fly_freeze: kept. Logan 2 arms + 2 legs; one of 阿彪's arms is hidden, which is plausible.
- release: PASS. Logan's left leg is partly hidden behind 阿彪.
- bro_hug: PASS (4 arms).

**Mouths:** calm_open and hand_open are both crisp, whole-width and not clipped (`qc/mouths_new.jpg`).
- hand_open needed 3 tries: the first ellipse was mis-centred, and the second clipped the lower right.
- becu_open (阿彪's choked face) was blocked by moderation again: 4 blocks in total.
- So 084 plays over the hologram and the tap insert, and 086 plays over becu2, tapc2, becu3 and tapc3, with no lip flap. Nobody is shown "talking" with a closed mouth.

**Earlier attempts, kept on disk but unused:**
- tri_locked, tri_tap2, tri_locked2, tri_locked3, shake3, logan_shake;
- the triangle_locked_v2 Blender pose;
- prep_tap's tri_tap and tap_insert frames.

## Black eye: LEFT eye from the jab on (screen-right when facing camera)
Checked on every Logan key after the jab:

| key | eye | verdict |
|---|---|---|
| logan_confused | screen-right | PASS |
| level_change | near eye while facing left = his left | PASS |
| lift | screen-right | PASS |
| logan_top | | PASS |
| fly_freeze | | PASS |
| release | screen-right | PASS |
| bro_hug | screen-right | PASS |
| dance1, dance2 | bruise on the visible right eye (profile) | painted out: d1_eye / d2_eye patches |
| logan_calm, logan_hand | screen-right | PASS |
| dance_close | drawn on his RIGHT eye | mirrored horizontally in render (only 阿彪's back is in frame). The swap patch dclose_eye recoloured his iris brown: FAIL, unused. |

The left-calf bruise shows on every full-body key from the kicks on.

## Keys (all viewed full size)
- **cage_bell:** PASS. 雷总 with popcorn, 丝雨 with tripod and laptop, crowd.
- **lei_pop, lei_yes, lei_dance:** PASS.
  - lei_yes: fist pump, popcorn spilling from the bucket; the code popcorn burst comes from the bucket mouth (940, 585).
- **siyu_lantern, siyu_yell:** PASS.
- **kick_chamber, kick_impact, kick_buckle:** PASS. Same camera; 2 arms + 2 legs each.
- **chibi_leg:** PASS.
- **logan_limp, logan_shell:** PASS.
- **philly_roll, hook_pivot, hook_impact:** PASS. Same camera; Logan's lead-arm hook lands on 阿彪's cheek.
- **logan_talk, jab_impact:** PASS. jab_impact passed on its second prompt, after a moderation block on the first; same camera as logan_talk.
- **logan_confused:** PASS.
- **dance1, dance2, dance_close:** PASS after the eye fixes above.
- **level_change, double_leg, lift:** PASS.
  - double_leg: one of Logan's arms is hidden behind 阿彪's legs. Plausible.
- **logan_top:** PASS.
- **knee_rise, fly_step:** PASS with note: some arms hidden, and the shin guard drift above.
- **fly_freeze:** PASS. Hero shot.
- **release, bro_hug:** PASS. bro_hug shows 4 arms.
- **biao_ecu:** PASS.

**Mouth patches** (medium quality, hard ellipse with a 1.5 px feather; `qc/patches.jpg`): all PASS, crisp, whole mouth.
- leipop, leiyes, leidance, siyul, siyell_mid, conf, dclose, top, hug, calm_open, hand_open.

**Not made:** becu_open. Moderation blocked it 4 times (red choked face ECU). 阿彪's two lines (084, 086) play over the hologram, the tap inserts and his gritted-teeth ECU, with no lip flap.

## Render fixes found in previews
- Kick, philly and dance cameras cut off Logan's head at the top. They now show the full key (zoom 1.0).
- The music-note glyphs rendered as boxes, so the notes are now drawn shapes.
- Background lock: depth masks drop feet, so key-1 feet showed through on the mat. A strong-difference mask was added.
- An attempted inpaint of the "stray shin guard" in kick_buckle was reverted. That shape is Logan's other shin (with a guard).

## Post-render QC
**Files.** Re-rendered after the hologram change. Duration 70.71 s for scene5.mp4, scene5.clean.mp4, scene5.wav and the stem; 24 fps; 1697 frames. The triangle section was re-checked on the new 1 fps and cut sheets (sheet_1fps_1, sheet_cuts_2/3).
- 1 fps sheets: qc/sheet_1fps_0-1.jpg. All 71 frames viewed.
- Cut pairs: qc/sheet_cuts_0-3.jpg. Frame ceil(t·fps) and the one before it, for all 58 cuts.
- Talking shots: qc/talk_frames*.jpg, 6 frames per line, 20 lines.
- Motion residuals: qc/resid.jpg, 15 motion shots.

**Opening and luma.** The first frame is the cage wide (luma 28.6); no black opening. Luma jumps above 40 occur only at:
- the planned inverted impact frames (2.83, 4.21, 4.79, 17.46, 22.50, 40.0, 52.33). Each lasts 2 frames or fewer; kimp2 and kimp3 are 1 frame each.
- the cuts to and from the pink chibi cutaway (5.92, 7.25);
- the cornfield flash (39.54–39.71);
- the white flash on the freeze (46.33);
- the cuts from the dark tap insert to the bright calm-face wall (55.29) and back to the ECU (59.58), about 59 each. These are content cuts, not strobes.

No strobing otherwise. The scene fades to black over the last 0.5 s.

**Mouths.** Every on-screen speaker flaps open and closed, and the open frames are crisp.

| line | speaker / shot | flap |
|---|---|---|
| 064 | 丝雨, tight | yes |
| 067 / 080 / 082 | 雷总 | yes |
| 074 | 雷总, lei_dance | yes |
| 073 | Logan, conf | yes |
| 075 / 087 | 丝雨, yell (key ↔ half-open patch) | yes |
| 076 | Logan, dclose | yes |
| 079 | Logan, top | yes |
| 085 | Logan, logan_calm / logan_hand | yes |
| 089 | Logan, hug | yes |
| 065 好！ | Logan, shell | none (0.47 s, no patch) |
| 084 / 086 | 阿彪 | none (moderation, see above); covered by the hologram and the tap-insert cuts |

**Residuals.** Motion sits on the figures and the FX only. The background lock holds: no boiling on the cage or the crowd. Impact shots saturate because of the inverted frames, which is expected.

**Captions.** 22 cues, each starting at its line's audio. The scene-wide target words 认输 and 抱腿 are highlighted. 063 is marked as inner voice ("(thinking)").

**STT check** (Azure, per line). All lines match, except:
- 082: "AI" was heard as 恋爱. The text is 连AI都猜不到他. Check by ear.
- 073 抱……退？: STT drops 抱 across the 500 ms pause. Intentional, but check that 抱 is audible.
- 064 安守仁 was heard as 安守人. Tone only, OK.

## Round 6: user notes on the full cut
**Calf kick: now lands on the OUTSIDE of the lead calf.** In the old keys, 阿彪's shin landed in front of Logan's lead leg, which reads as the inside or front of the shin.
- The geometry: Logan's left side faces away from the old side camera, so a correct kick would have been hidden behind his leg.
- New camera: low, behind Logan's left hip (Blender calf_kick `behind_A_low`). We see the back of Logan, and 阿彪 faces the camera.
- Keys:
  - kick_chamber_v2: knee chambered.
  - kick_impact_v4: shin guard slams into the outer side of Logan's left calf, which flexes.
  - kick_buckle_v3: Logan's left knee buckles; 阿彪 stands grinning. The first try, kick_buckle_v2, buckled 阿彪 instead and was rejected.
- The x-ray insert was re-aimed at the new contact (fibula on the outer side). The smear frame was removed; it read as a stack of shins.
- Note: this is a reverse angle, so 阿彪 sits screen-left for these three shots and Logan's face isn't seen until the buckle.
- Harsh note: in v4, 阿彪's hip and leg assignment is ambiguous. By his torso, the kicking leg could read as his left. The shin is clearly on the outside of the calf.
- Old keys are in gen/old_v1/.

**Double leg: TWO drawings, Logan in front throughout.** The old keys had 阿彪 turned away, so Logan was shooting from behind him.
- double_leg_v2 (from the Blender side_right ref, re-prompted): face to face; Logan's head at the front of 阿彪's hip, arms behind both knees, gold aura builds.
- Then the 4-frame cornfield flash and an impact frame with speed lines (`slam`, no bodies).
- Then logan_top: 阿彪 on his back, Logan on top.
- Dropped: level_change and lift. level_change_v2 and lift_v2 were made, both front-facing, but are unused per the two-image note.

**Chibi calf cutaway removed** (and its sad slide SFX). The limp shot follows the buckle directly.

**Tap insert:** one held drawing (tap_mat). The edited tap_mat_up frame is gone, so nothing warps the background.
- Each slap: a 7 px whole-frame jolt plus impact marks.
- Between slaps: code-drawn vibration arcs beside the hand.
- One tap SFX per drawn slap: every 4 frames, every 2 frames on 认输.

**075 "Double leg! You idiot!"** was re-voiced with Xiaoyu Multilingual in native English, after 9 voice candidates went through Azure STT and pitch checks.

| candidate | STT | median pitch | range |
|---|---|---|---|
| Xiaochen ML (old) | ok | 250 Hz | 8.1 st |
| Xiaochen ML tuned | ok | 254 Hz | 6.5 st |
| **Xiaoyu ML** (picked) | ok | 281 Hz | 12.4 st |
| Xiaoxiao ML | ok | 219 Hz | |
| Jenny angry | ok | 340 Hz | |
| Jenny shouting | ok | 432 Hz, flat | |
| Sara angry | ok | 225 Hz | |
| Aria shouting | FAIL ("AA") | | |
| Ava HD | FAIL (dropped "you") | | |

丝雨's other lines are around 255 Hz. The alternates are in the scratchpad (v075/) if Xiaoyu doesn't sound like her.

**Sound-word scan:** no scene 5 line contains a grunt, sigh or gasp written as text. All gasps, taps and booms are synthesized.

**GFC:** "SFL" does not appear anywhere in scene 4 or 5. It appears in scene6/review.md and the v2 script backup, which aren't my folders.

## Triangle hero image (part B): candidates sheet `qc/triangle_candidates.jpg`. None placed in the cut.
**12 text-only candidates at high quality:**
- 3 angles: top 3/4, side at mat level, and from behind 阿彪.
- 2 phrasings: plain language, and BJJ terms (sankaku, figure-four).
- With and without the model sheets.

**Then 4 follow-ups:**
- 2 second-pass edits of side_pn: A1 fixes the cuff only; A2 fixes the cuff and pulls the shin onto the neck.
- 2 versions using the Blender line art as a loose guide: G1, G2.

| image | verdict |
|---|---|
| back_jn, back_pn, back_js | FAIL: both of 阿彪's arms are outside the legs (guard or body lock, not a triangle) |
| back_ps | FAIL: 阿彪 has 3 gloves |
| side_js | FAIL: Logan's top leg wears 阿彪's black shin guard |
| side_jn | FAIL: no trapped arm visible; the leg arrangement can't be read |
| top_jn | FAIL: crossed ankles in an X over the upper back, not a figure-four |
| top_js | FAIL: Logan's legs ambiguous, one missing |
| top_pn | FAIL: three hands for 阿彪 (one on his own head) |
| G1 | FAIL: an extra glove on the head; unclear whose |
| G2 | FAIL: the choking thigh is about 1.5× the shin (the "leg grew" fault) |
| side_pn | near miss: red wrist cuff on 阿彪's inside glove; shin across the upper back |
| **A1** = side_pn with the cuff fixed | sheet **B**: figure-four reads; lock sits low on the back |
| **A2** = side_pn with cuff fixed and shin on the neck | sheet **A**, the best: arm in and out ✓, shin on the back of the neck ✓, 4 black gloves ✓. The figure-four is half visible, the visible shin is about 1.4× the thigh (foreshortening?), and Logan's 2nd leg is hidden |
| side_ps | sheet **C**: arm in/out ✓, legs hard to read |
| top_ps | sheet **D**: iconic angle, but the thigh is about 1.3× the shin and the trapped arm is hidden |

Under the strict checklist none passes cleanly, so the cut keeps the hologram plus inserts. If the user picks A (or another), it can go in as a 1.5–2 s hero hold before the hologram; the mat-tap insert already matches it (his free hand on the mat).

**Round 6 QC**
- 1 fps and cut sheets re-viewed; first frame luma 28.6.
- Also removed the philly-roll smear frame (the same stacked-copies look) and the impact flash on `top`. The slam frame right before it already flashes; two in a row read as strobing.
- Brightness jumps now happen only at the planned impact frames, the farm flash, the freeze flash, and the tap ↔ calm-face cuts.

## Round 7 (user picked triangle A; hero hold added)

- **Triangle hero hold (1.71 s, 50.71–52.42):** `gen/trihero.png` = trihero_A2 (sheet A), sitting between the crash and the hologram. Shot `trihero` in times.py, `S_trihero` in render.py: a slow ease push-in toward the lock (768,512 ×1.00 → 700,480 ×1.07) with faint white focus lines only at the frame edges. No impact flash. Audio: a low brass sting, a room gasp and a short crowd swell. The hologram and everything after it move 1.71 s later; subs and audio follow times.py automatically. The mat-tap insert already matches A (阿彪's free hand on the mat).
- **One shin-shortening try (trihero_A3, high-quality edit, $0.236): rejected.** The shin stayed the same length and an odd dark band appeared on Logan's thigh. A2 is used as is.
- **Known mismatch, not fixed:** the hologram mannequins (3D ref) are posed and angled differently from A2. The cut goes hero image → "Lantern reads the lock" plate, which reads as an analysis view rather than the same camera.
- **Runtime:** 70.33 s / 1688 frames (was 68.63). The clean version, the mix and the SFX/dialogue stem are all 70.33 s.
- **QC:** first-frame luma 28.6. Luma jumps happen only at the planned impacts, slam, freeze, crash and tap cuts; none at crash→hero or hero→holo.
- **Spend:** s5 at $11.13 of $15.03.


## v4 pass (Dec 27): TV-14 script revision, rows 63 / 71 / 75 / 80

Applied the four [v4] rows of ep01-script.md that fall in beats 59-89. Row 90 (雷总's laugh, 有种) is also [v4] but belongs to scene 6, not this scene. No drawing was made or changed; image spend $0.00.

**What changed**
- **063 (6.33-10.48), Logan inner voice:** "Calf kicks. Goddamn calf kicks. I hate the modern game." Same voice and settings (Brian Multilingual, rate -6%, thought filter and echo). 3.83 s -> 4.16 s. The Chinese caption line is unchanged, as in the v4 script (踢小腿。现代打法。我讨厌现代打法。), so the zh caption no longer mirrors the middle English sentence.
- **071 jab (21.67):** `blood()` in render.py. Six rigid opaque teardrops (dark outline, red body, small highlight) leave the glove/eye contact point and fan up and up-right over the dark background, on twos, each alive 8-12 frames and shrinking over its last 3 frames. All are gone by about 22.1, well before the cut at 22.42. Drawn after the 2-frame inverted impact frame so they stay red on it. No drawing touched, nothing carries into scan2.
- **075 (31.04-32.63), 丝雨:** "Double leg! You dumbass!" Same voice and settings (Xiaoyu Multilingual, en-US, rate +10%, pitch +6%, volume +30%). 1.39 s -> 1.59 s. Caption now 双腿抱摔！你这个蠢货！ / Shuāngtuǐ bàoshuāi! Nǐ zhège chǔnhuò! / DOUBLE LEG, YOU DUMBASS! (was 抱腿啊，你个傻子！, which carried the gold target word 抱腿; the new script caption has no target word).
- **080 (41.52-43.58), 雷总:** 阿彪！他妈的起来！膝盖！ Same voice and settings (Yunjian angry 1.6, rate +8%, pitch -6%), pauses tightened by prep_audio.py as before. 1.76 s -> 2.06 s; inner gaps about 0.16 s and 0.2 s. Caption gloss: 他妈的 = damn it (rude). No "rude" card was added: the script row lists none.
- captions.py temp folder moved to this session's scratchpad; stt5.mjs takes optional ids. Backups: scripts/*.bak_v3, scene5.v3.mp4, scene5.v3.clean.mp4, scene5.v3.subs.json, audio/scene5.v3.wav, audio/scene5.v3.sfx_dialogue.wav, audio/v3_replaced/ (063/075/080 mp3+wav, lines.json, lines2.json), qc/v3/ (old sheets).
- New output: scene5.clean.noaudio.mp4 (the video-only render, which used to live only in a scratchpad).

**Timing.** Runtime 70.33 -> 71.12 s (1688 -> 1707 frames). Nothing was re-ordered or re-paced; every shift is the extra length of a changed line: +0.33 at limp2, +0.29 from siyu1 to yell, +0.50 from dclose to leiknee, +0.79 from knee to the end. Shot names and the anchors the score uses (K1-K3, HK, JB, DN, LF, FM, SLM, SL, FZ, CR, TH, HO) are unchanged in times.py. Longest holds among changed shots: limp 2.67 s, leiknee 2.21 s, yell 1.71 s.

| shot (starts at) | v3 | v4 | shift |
|---|---|---|---|
| limp2 | 8.46 | 8.79 | +0.33 |
| siyu1 | 10.38 | 10.67 | +0.29 |
| siyu2 | 11.79 | 12.08 | +0.29 |
| scan | 12.71 | 13.00 | +0.29 |
| shell | 13.92 | 14.21 | +0.29 |
| roll | 15.46 | 15.75 | +0.29 |
| pivot | 16.00 | 16.29 | +0.29 |
| hook | 16.33 | 16.62 | +0.29 |
| leiyes | 17.17 | 17.46 | +0.29 |
| leipop | 18.33 | 18.62 | +0.29 |
| siyu3 | 19.71 | 20.00 | +0.29 |
| ltalk | 20.88 | 21.17 | +0.29 |
| jab | 21.38 | 21.67 | +0.29 |
| scan2 | 22.12 | 22.42 | +0.30 |
| siyu4 | 22.83 | 23.12 | +0.29 |
| lconf | 24.58 | 24.88 | +0.30 |
| dance | 26.17 | 26.46 | +0.29 |
| leidance | 28.46 | 28.75 | +0.29 |
| danceb | 29.92 | 30.21 | +0.29 |
| yell | 30.67 | 30.96 | +0.29 |
| dclose | 32.17 | 32.67 | +0.50 |
| siyu5 | 33.71 | 34.21 | +0.50 |
| siyu5b | 35.08 | 35.58 | +0.50 |
| shoot | 36.83 | 37.33 | +0.50 |
| farm | 37.62 | 38.12 | +0.50 |
| slam | 37.79 | 38.29 | +0.50 |
| top | 37.96 | 38.46 | +0.50 |
| top2 | 39.50 | 40.00 | +0.50 |
| leiknee | 40.92 | 41.42 | +0.50 |
| knee | 42.83 | 43.62 | +0.79 |
| step | 43.54 | 44.33 | +0.79 |
| freeze | 44.29 | 45.08 | +0.79 |
| glitch | 46.50 | 47.29 | +0.79 |
| leifly | 47.92 | 48.71 | +0.79 |
| crash | 50.29 | 51.08 | +0.79 |
| trihero | 50.71 | 51.50 | +0.79 |
| holo | 52.42 | 53.21 | +0.79 |
| tapc | 54.00 | 54.79 | +0.79 |
| shake | 54.96 | 55.75 | +0.79 |
| shake2 | 56.88 | 57.67 | +0.79 |
| becu2 | 59.25 | 60.04 | +0.79 |
| tapc2 | 60.08 | 60.88 | +0.80 |
| becu3 | 61.04 | 61.83 | +0.79 |
| tapc3 | 61.62 | 62.42 | +0.80 |
| siyu6 | 62.38 | 63.17 | +0.79 |
| release | 64.33 | 65.12 | +0.79 |
| hug | 66.62 | 67.42 | +0.80 |
| hug2 | 67.88 | 68.67 | +0.79 |
| T_END | 70.33 | 71.12 | +0.79 |
| T_END | 70.33 | 71.12 | +0.79 |

**Review (anime-review checklist)**
- Files: scene5.mp4 and scene5.clean.mp4 both h264 + aac, 71.125 s, 1707 frames; mix and stem 71.125 s.
- Frames looked at: qc/sheet_1fps_0-1.jpg (all 72), qc/v4_changed.jpg (28 frames across the four changed spots, incl. mid-speech), and 100% crops of 9 consecutive jab frames. Cut sheets regenerated (qc/sheet_cuts_*.jpg). Old sheets are in qc/v3/.
- Jab: drops are opaque, small, read as blood against the dark background, do not cross Logan's face (the first two frames overlap his hairline next to the glove), and none remain at the cut. Luma jumps occur only at the same planned impact frames as before (now at their shifted times).
- Mouths: 丝雨 (yell key / half-open patch) flaps on 075 and 雷总 (lei_pop) on 080 from the new visemes; one mouth each. 063 is inner voice, no flap, as before.
- Only 063.wav, 075.wav and 080.wav changed (md5 of the other 18 line files identical after prep_audio.py).
- Loudness: mix -16.0 LUFS, peak -1.5 dBFS (same as v3). Line levels within 1 LU of the old takes (063 -21.4 vs -20.4, 075 -17.6 vs -17.4, 080 -22.3 vs -22.2 LUFS). Median pitch within 3 Hz of the old takes for all three (123 / 276 / 219 Hz).
- Transcription (I cannot hear; these are measurements only):
  - 063: whisper "Calf kicks. Goddamn calf kicks. I hate the modern game." Azure the same with the swear masked.
  - 075: isolated line, whisper "Double leg. You dumbass."; Azure masks it. **In the full mix whisper heard "You don't ask"**, so the word may be smeared under the crowd: listen.
  - 080: both recognisers return 阿彪，他骂的/得起来，膝盖 (骂 mà for 妈 mā). Pitch on 妈 is high and level (about 255-260 Hz, then falling on 的), which fits first tone, so this is probably the recogniser's word choice, but it needs an ear.

**Weak spots not fixed**
- 063's Chinese caption does not carry "goddamn" (script text kept).
- 075's caption lost the highlighted target word 抱腿 (script caption used).
- The blood is a small code effect on one 0.75 s shot; there is still no blood in any drawing, and the next shots show the black eye only.
- Drops shrink out in mid-air rather than landing anywhere.
