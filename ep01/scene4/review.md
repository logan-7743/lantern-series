# Scene 4 review: "你懂MMA吗？" (beats 48–58c)

Outputs (this folder): `scene4.mp4` (1080p24 H.264 + AAC, captions burned in), `scene4.clean.mp4` (no captions), `scene4.subs.json` (20 cues).
Runtime **74.98 s**, 36 shots, longest framing 3.30 s (calm, bstare).
Spend **$1.976 / $3.00**: 30 image calls (19 medium keys including 1 FAIL regen, 11 low mouth patches). Logged as `"scene": "s4"` in ep01/gen/spend.log.
Nothing in scene1/2/3 was modified. Reused keys and patches were copied into scene4/gen.

## Runtime and trims
- No gags or lines were cut. Raw TTS speech was 85.3 s; tightening pauses to 0.24 s and applying atempo 1.04 brought it to 59.2 s.
- Comic beats keep longer pauses (MAXGAP): 049, 049c, 051, 058, 058a, 058c, 056.
- The scene is 75 s, just under the 75–90 s target. Nothing was padded.

## Keys: full-size review
| key | source | result | notes |
|---|---|---|---|
| hq_wide, lei_ecu, siyu_seat, siyu_steps | scene3 copy | PASS | same office set as scene 3 |
| lei_cage, biao_cage, cage_wide, logan_cage | scene1 copy | PASS | cage and 雷总 cage-side look match the cold open exactly (same images) |
| lei_up | new | PASS | |
| lei_circle | new | PASS | Logan's arms down; Lei has one arm behind his back and the other hidden. Every arm is accounted for. |
| coaches_laugh | new | PASS | |
| coaches_stare | new | PASS | |
| logan_calm | new | PASS | |
| lei_fold | new | PASS | arms folded, both hands visible |
| lei_point | new | PASS | |
| logan_steps | new | PASS | hands in pockets, out of frame |
| logan_cnerd | new | PASS | |
| biao_stare | new | PASS | Gloved hand on the bag is slightly odd and the grin shows teeth. Colour-graded in code to match the dusk gym. |
| cage_packed | new | PASS | Siyu and the ring-light tripod at right; no floating extras |
| glasses_hand | new (retry after 429) | PASS | close-up of the handoff, both hands on the glasses; frames slightly chunkier than Logan's |
| logan_toss | new | PASS | jacket in right hand |
| fair_photo | new | PASS | used as a polaroid insert |
| logan_reveal | new | PASS | bare hands |
| logan_point v1 | new | **FAIL** | MMA gloves, but the reveal has bare hands (prop continuity). Kept as logan_point_gloves_FAIL.png. |
| logan_point v2 | regen | PASS | bare hands |
| biao_confused | new (retry after 429) | PASS | door latch visible |
| siyu_cage | new | PASS | phone in right hand, glasses in left, jacket over left forearm (continuity from the handoff); glasses look slightly tinted |

Totals: 18 new keys PASS, 1 FAIL (regenerated). 8 copied keys PASS.

## Mouth and brow patches (low quality, masked edits, ECC-aligned)
All 11 new patches PASS, judged on 2x before/after sheets (qc/mouths1–5.jpg) and the rendered open-mouth crops (qc/mouth_open_all.jpg).
- Every Logan patch (calm, steps, cnerd, point) opens the whole mouth evenly from corner to corner; the right side is not left flat.
- leiup, leicir, fold, bconf, scage, siyu_look, lcage_brow: PASS.
- Ring errors are 0.007–0.056 (worst: leiup at 0.056).
- Minor: point_open has a faint shadow by the jaw. siyu_look's frame-right brow is slightly faint. lcage_brow raises both brows, not one.

## Rule checks (QC lessons)
- **Background warps:** none. All motion is camera moves (crop/zoom/pan) plus binary-mask patch swaps. The laugh-shot bounce moves the whole frame. qc_resid heat maps show motion only at mouths and FX (qc/resid.jpg).
- **Compositing:** binary masks only; no see-through layers.
- **Gestures:** no pose-B edits of hands or arms. Every gesture (fold, point, steps, toss, reveal, point at Biao) is its own drawn key, joined by hard cuts.
- **Two-person shots:** every arm is accounted for (lei_circle, coaches_*, cage_packed).
- **Prop handoff:** the glasses are handed over in a close-up (glasses_hand), the jacket is tossed (logan_toss), and Siyu then holds both (siyu_cage). The jacket is off in reveal, lpoint and the cage shots.
- **Framing length:** no framing longer than 3.30 s.
- **Diagram correctness:**
  - Inside ashi: the attacker's leg stays between the opponent's legs with the foot on the hip, and the hook wraps under the trapped leg (drawn dashed under it).
  - Outside ashi: the outside leg crosses over the opponent's hip and thigh. A red ring marks the reaped knee, labelled 收割膝盖.
  - The HUD reads "gi rules: reaping the knee = illegal".
- **Signs:** there are no wall signs in this scene. The "第三天" card is a flat title card, not a sign.

## Fixes applied after the first full render (1 fps review)
- The calm/calmb diagram panel overlapped the caption band. The panel now spans y 80–815, scale 0.8.
- The diag-shot labels hit the captions. Diagrams were raised to oy 500, scale 0.85; the lowest label is above y 842.
- Attacker node dots appeared before any stroke was drawn. Nodes are now skipped while a stroke's progress is 0.
- The NERD stamp overlapped the jacket tag in pov2. The stamp moved to (1300, 420).
- In calm2 the HUD overlapped the panel title. calm2 is now Logan tight plus the HUD only, with no panel.

## Post-render QC (final render)
- `ffprobe`: h264 1920x1080 at 24 fps, plus aac; 74.98 s.
- 1 fps sheets (qc/sheet_1fps_a.jpg, qc/sheet_1fps_b.jpg): PASS. The diagram panel and labels now clear the caption band, the stamp and tag no longer overlap, and calm2 shows the HUD only.
- Cut pairs (qc/cuts_0.jpg, qc/cuts_1.jpg), frames on both sides of all 35 cuts: PASS. No black frames, no flash frames, and prop continuity holds:
  - glasses: on Logan until the handoff close-up, then in Siyu's hand;
  - jacket: on, then tossed, then over Siyu's arm;
  - hands: bare from the reveal onward.
- Open-mouth crops for every talking shot (qc/mouth_open_all.jpg, qc/mouth_open_b.jpg, qc/mouth_open_c.jpg, qc/bconf_seq.jpg, qc/circ_seq.jpg): PASS.
  - Every Logan shot (calm, calmb, calm3, calm4, lst, cnerd, lpoint, lpoint2) opens the whole mouth evenly from corner to corner.
  - Lei (up, circ, foldq, ecu, fold2), Siyu (sst, sst2, scage) and Biao (bconf) all open cleanly.
- qc_resid (qc/resid.jpg) on circ, laugh, calm, jaw, calm3, sst, toss, reveal, bfreeze, lpoint, bconf, scage: PASS.
  - Residual motion appears only at mouths and code FX: sparkles, laugh marks, speed lines, diagram strokes, ?-marks, the vocab card.
  - Reveal lights up everywhere because the god-rays fade in, not because the background moves.
- Luma check:
  - First frame is not black (luma 30.6). The scene ends on a 4-frame fade.
  - Every brightness jump larger than 12 falls on a cut, on the reveal ray flash, or on the 打败 card pop. No strobing.
- Captions: cues are built from TTS word timings (subs.py), and the gold word is 打败. Spot-checked on the sheets; each cue matches the line being spoken.

## STT check (Azure STT on every line)
All lines match the script except:
- **051** "PPT" was heard as "PLPT".
- **057** 打架 was heard as 大家.
- **058b** has no question intonation.
- **049y** the coach laughs were not transcribed, and 书呆子 came back censored as 书**, which means it was recognised.
- **049b** "Inside Ashi … GI rulesets" transcribed correctly.

## Lines to check by ear
- 049b: pronunciation of "ashi" ("ah-shee") and "gi" ("ghee").
- 056: "Siyu".
- 057: 打架 (STT heard 大家).
- 058b: question intonation.
- 049x / 049y: coach laughs (TTS laughter can sound fake).
- 051: "PPT".

## Weak spots (honest)
- 打败 is the gilded vocab word, but it is not one of the episode's official target words; none of those occur in scene 4.
- Lei's "slow walk around Logan" is only implied, by the two-shot plus POV punch-ins. There is no actual walk cycle.
- Glasses are chunkier in glasses_hand and slightly tinted in siyu_cage.
- Biao's office key needed a colour grade to sit in the dusk gym.
- There is no laptop sticker detail.
- The bell at 57a is a gym-bell chime, not a boxing bell.
- The diagrams are clean stick figures: technically correct, but schematic.
- In the first ~0.5 s of the calm shot, the panel's text labels show before the stick figure draws in.
- The time card reads 第三天 ("third day") with the English "the next day". This only works if Lei's office visit was day 2 of the episode; check against the episode timeline.

## Round 6: user notes on the full cut
- **眼镜 ✓ tag:** it showed as two boxes with the check mark between them. The cause: `tag()` drew the box, then widened it and drew a second outline. It is now ONE rounded box holding the word, a drawn check and the gloss. The 灯芯绒外套 tag uses the same fix.
- **Establishing beat before the steps (1.9 s):** new key `ext_out`, an edit of scene3's ext_steps.
  - Same building at golden hour; Logan and 丝雨 come out of the glass doors and walk down the steps toward the camera. The sign panel is framed out, since it had no code-mapped sign.
  - Slow push-in. Sound: glass-door whump, latch click, footsteps on stone; outdoor ambience and birds start here. No REC overlay, because 丝雨 is walking.
- **Glasses hand-off insert:** glasses_hand_v2, an edit with the hands unchanged. The chunky, empty frames are now his thin dark-grey rectangular glasses, with real lenses (diagonal white glint, faint cool tint, background shifted through the glass). The emphasis marks moved onto the glasses. The old key is in gen/old_v1/.
- **GFC rename:** no "SFL" text appears anywhere in scene 4.
- **Spend:** s4 is at $2.15 of $3.00 (+$0.18 this round).
- **Runtime:** 76.68 s (was about 74.8 s).

## Round 7 (阿彪's cage position)

- **The fault:** `biao_confused` (bconf, 69.93 s) had a big foreground cage DOOR post and latch at frame left, so 阿彪 read as standing against the fence. In `cage_packed` (53.86) and `biao_cage` (bfreeze, 65.19) he is in the centre of the cage.
- **The fix:** a masked edit (batch `fix6`, $0.072) of only the left 33% (`gen/masks/bconf_door.png`). The door is replaced with the far fence, bags and belts at the same distance as on the right. The edit was then feathered-composited over the original right of x=500–560, so 阿彪 and his mouth are pixel-identical and the `bconf_open` mouth patch still lines up. Original in gen/old_v1/; raw edit in gen/biao_confused_v2.png.
- **Logan's position check:** cnerd, toss, reveal, lbrow, lpoint and lpoint2 all show the fence at mid-distance behind him, i.e. centre cage, facing frame right. 阿彪 faces frame left. Consistent. The scene 5 opening (cage_bell, both fighters centre cage) is also consistent.
- **Spend:** s4 at $2.22 of $3.00.
