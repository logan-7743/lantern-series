# Ep01 scene 1 review (beats 1–16: cold open, title, airport)

Scope was cut mid-build from beats 1–31b to beats 1–16. The noodle shop, the spy van and 周子豪's office were not built, and no images were generated for them.

## 1. Generated images (each viewed at full size before use)

There were 28 image calls, costing $1.49 in total (13 medium keys, 14 low-quality masked edits and 1 medium masked edit). Every call is logged in `ep01/gen/spend.log`, tagged `"scene": "s1"`.

Checks on every image:
- anatomy (arms, legs, fingers)
- on-model against sheet_logan2, sheet_lei, sheet_biao, key_airport and sheet_siyu
- no text, logos or watermarks
- grounding
- expression fits the line

| image | use | result | notes |
|---|---|---|---|
| lei_cage | beat 2 | PASS | Low angle, arms folded with wrapped hands, on-model with sheet_lei (gold chain, goatee, track suit). Fingers on the folded arms read correctly. No text. |
| biao_cage | beat 3 | PASS | On-model: red-tipped spiky hair, scar, red and black shorts. The guard has two gloves. The smirk shows a little teeth, which suits him. He is not "smacking his shins" (that would mean drawing legs and gloves meeting); the bounce is done in code instead. |
| logan_cage | beats 4–5 | PASS | Fight mode with no glasses, black rash guard with gold trim, and the athletic build is visible. The nervous, forced smile fits "我很……强壮". Gloves are on both hands. |
| cage_wide | beats 1 and 5 | PASS (fixed) | A small letter-like mark on 阿彪's right glove is inpainted in code (`_fix_glove`). Minor: 雷总 stands at the far fence on the canvas, so he reads as just inside the cage rather than cage-side. Both fighters' feet are planted with shadows. It is a standoff with no contact. |
| farm | beat 6 | PASS | Cornfield, red barn, silo and farmhouse. The cow stands with all four hooves on the grass and a shadow. No people, no text. |
| air_plate | beat 8 | PASS | Matches key_airport's architecture. Delivery drones carry parcels and the robot hauls suitcases. The background signage is illegible blobs, not readable text. |
| logan_hero | beat 9 | PASS | Glasses, corduroy and sherpa jacket, backpack, thumb hooked under the strap with five fingers, standing in the glass doors. His left hand is cropped at the frame bottom. |
| taxi | beats 10–16 | PASS | Cute pod car with a pure-black blank front screen; faces are composited in code. All four wheels are on the road with shadows. The rendering is slightly glossier and more 3D-looking than the characters. |
| logan_cash | beat 11 | PASS | Generic bills (pale green with abstract waves, no portraits or numbers). The thumb is in front and the fingers behind the fan. On-model with glasses. |
| logan_upside | beat 12b | PASS | Taxi point of view, holding bills out with both hands; both thumbs and fingers read. The sweat drop is baked in. The bills lean toward a US-dollar look (green), but there are no portraits, numerals or text. The "upside down" bit is not readable on blank generic bills; the line carries it. |
| siyu_ring | beats 12c and 13 | PASS | Matches key_airport (camel coat, cardigan, gimbal with ring light). Her left fingertips tilt the ring light and her right hand wraps the handle. The expression is calm and a touch soft rather than fully deadpan. |
| logan_hug | beat 14 | PASS | Arms wide, hands at the frame edges, happy tears behind his glasses. |
| hug_taxi | beats 15–16 | PASS | Logan crouches and hugs the taxi front with his cheek on the hood. 丝雨 stands to the side with the gimbal lowered and her other hand in her pocket, deadpan. Feet are grounded. His hand overlaps the screen, and the face composite respects that. |
| key_airport (reused) | beat 12a | PASS | Existing approved key. |
| patch lei_open | beat 2 | PASS | Gruff open mouth, goatee intact. |
| patch lei_blink | — | FAIL, not used | Came back as a wink (one eye open). 雷总 holds his glare without blinking. |
| patch biao_open | beat 3 | PASS | |
| patch lcage_open / lcage_blink | beat 4 | PASS / PASS | The blink is a tight squeeze rather than a soft blink. |
| patch cash_open | beat 11 | PASS | |
| patch ups_open | beat 12b | PASS | |
| patch hug_open | beat 14 | PASS | |
| patch ring_open | beats 12c and 13 | PASS | Small and subtle. |
| patch ring_blink | — | FAIL, not used | Came back as a wink. |
| patch air_open / air_blink | beat 12a | PASS / PASS | |
| patch hero_blink | beat 9 | PASS | Glasses frames unchanged. |
| patch cow_turn (medium) | beat 6 | PASS | The cow's head turns to face camera with a deadpan stare, same markings. |
| patch hugt_open | beat 15 | PASS | Tiny in frame. |

All on-screen text (cards, REC, title, 三天前, chat bubbles and captions) is drawn in code with Hiragino Sans GB W6, Lantinghei SC Heavy, Yuanti, Kaiti and Songti. The robo-taxi's faces (smile, talking, loading wheel, X, check, blush, heart) are also drawn in code and perspective-warped onto the black screen pixels only.

## 2. Final render (scene1.mp4: 92.4 s, 1080p24, H.264 + AAC, captions burned in)

How I checked it:
- One frame per second, 92 frames, viewed in 8 contact sheets.
- One frame either side of all 21 cuts (42 frames).
- Full-resolution crops of an open-mouth frame for every talking shot (9 shots), to check the mouth-patch seams.
- Full-resolution crops of the glove inpaint, the cow-turn patch, the freeze card and the title.
- Caption timing compared numerically against the TTS word boundaries for every line. Every cue starts 0.00–0.40 s before speech onset and ends 0.15–0.5 s after the speech ends. The exceptions are the three mid-V.O. cues in line 005, which hold through the V.O.'s own pauses until the next sentence starts.
- Mix: −16.1 LUFS integrated, −1.4 dBTP true peak. The loudest FX moment (400 ms RMS) is 5.3 dB above speech.
- Flashes: each is a single short pulse, at the spotlight (0.12 s), the freeze (2 frames), the farm cut (2 frames), the title (1 inverted frame plus 1 white frame) and the taxi hug (0.1 s). No strobe runs.

| # | shot | time (s) | beat | result | notes |
|---|---|---|---|---|---|
| 1 | open: black, countdown, spotlight on the cage wide | 0.0–4.35 | 1 | PASS | 2.75 s of black under the 三！二！一！ caption, then the spotlight bangs on. Weak: the black stretch is long-ish for a cold open. |
| 2 | lei (low angle, push-in) | 4.35–9.02 | 2 | PASS | The mouth flap is seamless, and the stern glare is held with no blink (his blink patch failed). |
| 3 | biao (bouncing guard) | 9.02–12.23 | 3 | PASS | The bounce and mat thumps are code-driven. He doesn't smack his shins: that was avoided as a hard drawing. |
| 4 | logan (awkward bounce, sweat drop on 强壮) | 12.23–18.06 | 4 | PASS | Includes a blink. |
| 5 | freeze (record scratch, desaturated, name card) | 18.06–24.56 | 5 | PASS | Snap zoom, grain, and the 安守仁 / 灯笼AI CEO card. |
| 6 | wide_f (pull-out, then rewind on "Let's back up") | 24.56–31.93 | 5 | PASS | VHS tracking bands, a ◀◀ glyph, and the V.O. reversed as the rewind sound. It is one held drawing for ~5 s, so it is a little static. |
| 7 | farm (cow turns to camera, snap zoom) | 31.93–36.47 | 6 | PASS | The cow-turn patch is seamless and the moo is synthesised. |
| 8 | title slam, then the 三天前 card | 36.47–40.72 | 7 | PASS | Lantern Heavy gold title over the blurred farm with gold focus lines. |
| 9 | air (hall pan) | 40.72–43.32 | 8 | PASS | Airport chime, drone hum and footsteps. |
| 10 | hero (wind in hair, leaf, lens glint) | 43.32–47.55 | 9 | PASS | Inner voice, so no mouth flap; includes a blink. The hair sway is subtle. |
| 11 | taxi (talking smiley face) | 47.55–51.15 | 10 | PASS | The screen face's mouth follows the visemes. |
| 12 | cash (snap zoom on 现金, sparkles) | 51.15–52.88 | 11 | PASS | |
| 13 | taxi2 (loading wheel) | 52.88–55.66 | 12 | PASS | |
| 14 | siyu livestream (chat bubbles, name card, REC on) | 55.66–61.49 | 12a | PASS | The card sits right of her, clear of the phone. Bubbles drift over the robot at the left edge. |
| 15 | ups (taxi POV, trembling, sweat drops) | 61.49–64.17 | 12b | PASS | |
| 16 | ring (adjusting the ring light, flicker) | 64.17–68.19 | 12c | PASS | Her expression is softer than true deadpan. |
| 17 | fail (red X face, error buzz) | 68.19–69.19 | 12c | PASS | Stands in for "he tries again and fails again". Logan isn't shown failing; only the taxi's reaction is. |
| 18 | ring2 | 69.19–71.36 | 13 | PASS | |
| 19 | scan (green happy face, beep) | 71.36–73.11 | 13 | PASS | 丝雨's scan itself isn't shown (no phone-to-screen insert); the beep and the face change carry it. |
| 20 | hug (arms wide, tears) | 73.11–78.22 | 14 | PASS | |
| 21 | hugt (smash cut: hugging the taxi, blushing screen, 合伙人 card) | 78.22–87.40 | 15–16 | PASS | Funniest shot. 丝雨's mouth flap is small at this size. |
| 22 | heart (taxi heart face, door thunk, fade) | 87.40–92.42 | 16 | PASS | Weak: 丝雨 getting in is sound-only (door thunk plus a suspension bounce); she isn't seen entering. |

Totals: 22 PASS, 0 FAIL in the final render. Two image FAILs (lei_blink, ring_blink) were dropped, not used. One image fix (the glove mark) was applied in code. Pre-render fixes after previews: 丝雨's card was moved off her phone, and the hug-taxi push-in was re-aimed so her head isn't cropped.

Length: ~92 s against the 40–60 s target. Raw dialogue for beats 1–16 is about 76 s by itself (the line-5 V.O. alone is 13 s), so the target can't be met without cutting or shortening lines.

## Fix pass v2 (combined-cut review)
- **Line 005** re-recorded as "Hi. I'm Logan. Midwesterner. …" (same voice); EN caption updated. The Chinese line (美国中西部人) is unchanged.
- **Title card** 三天前 → 两天前 ("two days earlier").
- **12b** "丝雨？帮帮我！": new key logan_plead, an over-the-shoulder shot from behind 丝雨 (her hair, coat sleeve and gimbal in the foreground). Logan stands OUTSIDE the robo-taxi, turned to her, pleading, bills in one hand and the other palm-up. Mouth patch plead_open.
- **14–15:** the taxi hug is dropped. New key hug_siyu: Logan bear-hugs 丝雨, eyes shut and grinning. She is stiff, deadpan, and still filming with the gimbal raised over his shoulder. Mouth patch hugs_open for her lines 15–16. The 合伙人/火锅人 card moved to the right side, over the background taxi. The taxi heart at 16 is kept. The taxi "flustered chirps" SFX are removed.

| key | see-through, ghosted, smudged, duplicated or missing? | background OK? | hands OK? | result |
|---|---|---|---|---|
| logan_plead | no: Logan 2 arms and hands, 5 fingers each; 丝雨 1 hand on the gimbal | yes | yes | PASS |
| hug_siyu | no: his near arm wraps her front and his hand grips her far arm, his other arm behind her; her left arm hidden inside the hug, right arm raised with the gimbal | yes | yes | PASS (reads as a side bear hug) |
| plead_open / hugs_open | no | yes | n/a | PASS |

Spend v2: 2 keys $0.225 + 2 mouths $0.038 = $0.262. Scene 1 total: $1.751.

## Round 3 (v3 script, user review)
Changes:
- **Mouth bug fixed.** Logan's open-mouth patches are redone as lcage_open2, plead_open2 and hug_open2. The old edit ellipses were narrower than the closed mouth and sat left of it, so the screen-right corner stayed closed. The new ones are centred on the measured mouth line and span it corner to corner. All three were checked closed vs open at 100% and 4x: both corners land on the closed line's corners, with no leftover line. The method is written up in qc-lessons.md.
- **Line 005** now reads "…Midwesterner. And no, I didn't grow up on a farm. …", with a new caption cue (还有，不，我不是在农场长大的。).
- **Backstory, beats 6a–6c.**
  - The farm gag is 2.5 s.
  - 006a is over apt_code: Logan coding at night in a small Midwest apartment, with the Lantern projecting a gold wireframe cat. It then punch-ins on the Lantern and cat (code glow pulse).
  - 006b is over video_call: 丝雨 on a laptop call holding a sign, with 来中国 written onto it in code. It then cuts to plane_pacific.
  - 006c is over plane_land, the touchdown in Xinhai.
  - The title now sits over the Xinhai touchdown instead of the farm, followed by 两天前 → airport.
- **Airport, new order (beats 10–16):**
  1. siyu (s10, livestreaming, card + chats)
  2. hug (s11 "哇！丝雨！我的……我的火锅人！", arms wide), then hug2 punch-in
  3. hugt (s12 "合伙人。你说错了。", bear hug + 合伙人/火锅人 card)
  4. ring (s12a "还有，光线不好。再抱一次。", ring light)
  5. umm (s12b, new umm_face edit: frozen, awkward, pursed mouth, arms still out)
  6. siyu2 (s12c "算了。走吧，先去吃饭。")
  7. taxi 010 → cash (bills fanned, no line) → loading wheel → red X
  8. plead + plead2 punch-in (s14, facing her, outside the cab)
  9. ring2 (s15 "别担心，我帮你。")
  10. scan (green) → heart (s16, door) → end

  The old 011/012/012a–c/013–016 lines are no longer used.

| key / patch | see-through, ghosted, smudged, duplicated or missing? | background OK? | hands OK? | result |
|---|---|---|---|---|
| lcage_open2 / plead_open2 / hug_open2 | no; full-width opening | yes | n/a | PASS |
| apt_code | no; 2 hands on the keyboard | yes | yes | PASS |
| video_call | no; 2 hands on the sign | yes | yes | PASS. Note: the skyline includes a tower that looks like Shanghai's Pearl Tower (a real landmark, not a brand) |
| plane_pacific / plane_land | no; no livery or text | yes | n/a | PASS |
| umm_face v1 | tear streak cut off at the patch edge, grey eyes | yes | n/a | FAIL (not used) |
| umm_face v2 | glasses turned round | yes | n/a | FAIL (not used) |
| umm_face v3 | ghost outline of the old ear beside the new ear | yes | n/a | FAIL (not used) |
| umm_face v4 (mask covers both ears) | no; same rectangular glasses, blue eyes, no tears | yes | n/a | PASS. The face is a little flatter and smoother than in the hug shot; it's a separate shot. |

Prop continuity:
- Bills are fanned in cash, then held in plead/plead2.
- The gimbal and ring light stay in 丝雨's hand throughout.
- The hug tears appear only in the hug shots; in umm they've dried, since it's a different emotion beat.
- Glasses are always on.

QC: per-shot contact sheet (start/mid/end of every shot), talking frames at 100%, loudness −16.0 LUFS, length 114.4 s. Every held drawing over ~4 s is split with a punch-in (apt/apt2, hug/hug2, plead/plead2). The heart shot (5.7 s) keeps its moving taxi face, hearts and bounce.

Weak spots:
- Scene 1 is now 114 s, because of the backstory and the airport beats.
- 丝雨 getting into the taxi is still sound-only.
- The pacific plane is a static drawing: the camera pans, but the plane doesn't fly.

Spend round 3 (s1): mouths $0.057 + 4 keys $0.257 + 4 umm attempts $0.076 = $0.390. Scene 1 total: $2.143.

## Round 4 (mouth blur)
User note: "my mouth is a bit blurred at the bottom." Cause: the patch's feather ring (0.82-1.12 of the ellipse) sat right across the redrawn lower lip. Fix: `prep_patches.py` now uses the binary edit ellipse as alpha for `_open2` keys and `umm_face` (about 1 px edge after INTER_AREA). No upscaling anywhere.

| patch | lower lip crisp at 3x | both corners open | mouth fully inside mask | result |
|---|---|---|---|---|
| hug_open2 v1 (tight alpha) | yes | yes | no (bottom clipped flat) | FAIL → regenerated |
| hug_open2 v2 (taller mask, medium) | yes | yes | yes | PASS (checked in final video at 3x) |
| lcage_open2 | yes | yes | yes | PASS (kept) |
| plead_open2 | yes | yes | yes | PASS (kept) |
| umm_face | yes | n/a | yes | PASS (kept) |

Re-rendered scene1.mp4 and scene1.clean.mp4 (audio unchanged).
Spend round 4 (s1): hug_open2 v2 $0.082. Scene 1 total: $2.225.

## Round 5 (user notes: cash moment, sudden zoom)
- Cash beat now has dialogue. Taxi: 欢迎来到新海！请扫码支付。 → Logan, confident, bills fanned: 我可以用现金付！ (new cash_open2 mouth: medium, rotated ellipse, alpha grown down 1.3x so the lower lip isn't clipped; PASS at 3x) → loading wheel → red X, flat: 不行。你应该扫一扫支付。 (new s13b, same taxi voice, band-limited) → his face drops with sweat drops, he turns to her: 刘丝雨……我需要你帮我。 → cut to the red-X taxi on 我不知道怎么给车付钱。 → 别担心，我帮你。
- Sudden zoom at ~1:49: the heart shot cut from the scan framing (1.05x) to 1.25x of the same taxi drawing. It now continues from 1.05x and pushes in slowly to 1.32x. The plead punch-in (plead2) is gone: the long line is split by cutting to the taxi instead. The cash bill-flourish snap (2 frames) is now a 0.3 s ease. Kept on purpose: hug2 (the 火锅人 joke) and apt2 (cut-in on Lantern).
- Weak spot: the taxi screen is on screen for ~8 s in total across fail + taxi2 (the red X barely moves).
- QC: 118.4 s, −16.0 LUFS, contact sheet of the taxi sequence, subtitles checked against the audio. Spend round 5 (s1): cash_open2 $0.082. Scene 1 total: $2.307.

## v4 pass (Dec 27): TV-14 script revision
Applied the five [v4] rows of ep01-script.md that fall in this scene (3, 5, 6, 10, 13b). No new drawings, no image spend. Everything else is as built.

- **Row 3** 阿彪: 美国人，你会哭着找妈妈的。 Same voice and settings (Yunfeng, disgruntled, -4%). Existing biao_open flap. Shot 3.21 s → 3.78 s.
- **Row 5** V.O.: adds "…in China, about to get his ass kicked." Same voice (Brian). The added phrase plays over a new cut to the existing biao_cage drawing, frozen and desaturated like the rest of the freeze frame (no bounce, closed mouth, slow push-in, 2.38 s), then back to the wide for the rewind. Caption split in two (…笼子里， / 马上要被人揍扁……). One extra pluck in the V.O. bed.
- **Row 6** V.O.: "…Okay, my uncle has a farm. Shut up." The cow turns on "farm" as before, the moo fills the pause, and "Shut up." lands on the cow's stare. Farm shot 2.53 s → 4.33 s (wide 1.9 s, cow close 2.4 s). New caption cue 闭嘴。
- **Row 10**: third chat bubble 这老外能活几天？ added in code (third in the stream, on screen 2.5 s in the first 丝雨 shot and again in 算了). Bubble times and their pop sounds now come from one list in times.py.
- **Row 13b** taxi: 不行。现金？你是从哪个年代来的？请扫码。 Same voice, pitch and rate (Xiaoxiao +12%, -8%, band-limited). Sentence-boundary silence set to exact so the three stops do not add about a second each (gaps measured 0.67 / 0.42 / 0.58 s). The line is 1.5 s longer, so the red-X hold is split: red X for 不行 (1.43 s) → Logan with the bills, same logan_cash drawing in a tighter framing, closed mouth, smile frozen, one sweat drop (3.18 s) → red X for 请扫码 (1.54 s).

Audio for the four lines is in audio/v4/ (built by scripts/tts_v4.mjs; ep01/audio/ and ep01/scripts/ are shared and were not touched). times.py overlays those four onto the shared lines.json. v3 copies: audio/v3_replaced/, scene1.v3.mp4, scene1.v3.clean.mp4, scene1.v3.subs.json, audio/scene1.v3.wav, scripts/*.bak_v3. captions.py temp folder moved to a private scratch folder.

Checks: speech-to-text on each new line and on the full mix (all words back; 现金 came back once as the homophone 现今); line loudness within 0.7 LU of the v3 takes; mix -16.0 LUFS, peak -1.3 dBFS; 124.2 s. Contact sheets qc/v4_sheet_0..2.jpg (start/mid/end of every changed or new shot, both sides of each new cut, every new caption, the bubble) looked at: one mouth on 阿彪, captions clear of faces, no card or prop change across the new cuts (bills stay in the same hand).

| check | result |
|---|---|
| biao_f insert: see-through / ghost / background change? | no, whole-frame grade of the existing key |
| cashr insert: hands and bills match cash and plead shots? | yes, same drawing as cash |
| chat bubble readable ≥ 2.5 s | yes (2.52 s) |

Weak spots:
- The farm gag is now 4.3 s, over the script's "under 3 s"; the line itself is 3.9 s.
- The wide pull-out before the 阿彪 insert is still 5.2 s (it was 4.9 s plus the rewind as built).
- Logan's frozen smile during the taxi's insult is the confident cash drawing, not a new reaction; his face only drops in the next shot.
- The red X is now on screen three times (不行, 请扫码, and under 我不知道怎么给车付钱).
- Audio was checked by transcription and measurement only.

Spend v4 pass: $0.00 images. Azure TTS: 4 requests.
