# QC lessons: things Logan caught (read before building any scene)

These all slipped past an agent's own review. Each is now a hard FAIL.

## Motion
1. **Warps drag the background.** Moving a hand or prop with a mesh or soft warp stretches the background with it (scene 2: the wave, the fork ask, "technically it's a…", the egg plate). **Never warp a region that contains background.** Move things in one of two ways:
   - swap separately drawn pose keys (hold, snap, hold)
   - move a cutout rigidly over a clean, opaque background plate
   The background moves only with the camera.
2. **Things vanishing between keys.** A noodle "dropped" by just disappearing reads as a deletion. Show the cause and the effect: in-betweens of the fall, then a splash, droplets or ripple, plus a sound.

## Compositing and opacity
3. **See-through objects.** The noodle at 0:19, the ghost chopsticks over the lantern and the spoon in the bowl (scene 2) all came out semi-transparent. **Composite props with binary masks** (alpha 0 or 1, with at most a 1–2 px feathered edge). Never soft-blend across an object's body. Never crossfade between prop states; use a hard cut.
4. **Ghosted remnants after a paint-out.** When an arm or prop moves, the old one leaves translucent outlines, smudges or a different background (shelves and jars showing through his shoulder). The plate behind it must be fully opaque and match the original background.

9. **Paint-out seams.** Erasing a long thin prop (the noodle) from a key left a visible seam: a doubled, offset mouth, chin and collar. **Don't erase from the key.** Start from a clean base without the object, layer the object on top as an opaque sprite, or cut to a different shot.

## Pose-key consistency
5. **Duplicate limbs or clothing.** Pose B of the wave had two sleeves and cuffs. Count arms, hands, sleeves, cuffs and fingers in every key.
6. **Mismatched hands between A and B:** finger length, skin tone, line weight. **Make B by editing A, with A as the reference**, masked to the hand region only. Never generate it fresh.
7. **Missing clothing.** In the chopstick pose B the forearm was bare; the jacket sleeve is supposed to run to the wrist.
8. If a pose pair can't be made consistent within budget, **cut to a different framing** instead of a bad swap.

## Required check per pose pair (log it in review.md)
For every A/B pair and every composite, zoom to 100% on each changed prop and limb, then answer yes or no to each of these:
- Is anything see-through, ghosted, smudged, duplicated or missing?
- Does the background match the original?
- Do the hands match?
Any "yes", or a "no" to the background or hands questions, is a FAIL.

## Earlier lessons (still apply)
- Ground everything: props sit flat, nothing floats, hands wrap around the objects they hold, and boxes aren't balanced on a corner.
- No floating background people, and no background extras who look like a main character.
- Limbs: 2 arms, 2 legs, 5 fingers. Image models fail at tangled grappling, so use 3D pose references or close-up inserts.
- No long strobe flashes, and no long black openings.
- Show the gag action on screen; don't carry it only with sound.
- No static hold over about 3 s without motion.

## Story and audio
- Scene transitions need a bridge beat. Hard topic jumps feel awkward; for example, he went straight from sleepy to talking burn rate.
- Logan's fillers: English "Ummm…" sounds more natural than 呃.

## Solutions that worked (scene 2 fix pass)
- **Binary compositing:** build every prop or limb alpha as a hard 0/1 mask, then Gaussian blur it with sigma 0.7–1.0 px; that is the only feathering. See `_bin_alpha` in scene2/scripts/render.py. Never use the patch ellipse feather ring (r 0.82–1.12) across an object: an arm that runs off the frame edge faded out there. If an edited object reaches past the ellipse, add a solid polygon band to its mask (`SOLID` in prep_patches.py).
- **Background lock for an edit that adds a person or arm** (`bg_lock`, `prep_fg.py`):
  - Get a person mask for key A and for the edit from Depth Anything V2 small (local HF cache, Otsu threshold on depth).
  - Take the edit only where either image has a person (dilate 7 px, 1 px edge); keep key A's pixels everywhere else.
  - This stops masked edits from redrawing the shelves, lanterns or city. It worked on sink_flick.
- **Clean plates:** don't paint a long thin prop out of a key. Inpainting smears, row-shift texture copy doubles lips and jaws, and the model's own erase leaves a faint shadow. What worked instead:
  - hold key A with the prop;
  - hard-cut to an insert built from a different existing key, framed so nothing unwanted is in shot;
  - animate the prop as a binary cutout of key A, moved rigidly and clipped at the surface it enters.
- **Pose B edits made by masked image edits of A did NOT come out consistent**, even when masked to the hand: 4 out of 4 failed on hand shape, sleeves or redrawn background. Until a reliable method exists, the reliable fallback is a held key plus a framing change (push-in, or a punch-in cut on the beat). If B is truly needed, draw the background lock and the zone mask first, and expect to fail the hand match.
- **Residual-motion check for warps:** for each shot, align consecutive frames on the camera (ORB + RANSAC partial affine), then take the max abs residual. Any leftover local motion shows up only where something really changed: mouths, FX, cuts. Background stretching shows up immediately. The script is scene2/scripts/qc_resid.py (usage: qc_resid.py video.mp4 out.jpg name:t0:t1 ...).
- **Check dark regions brightened ×2.2** when inspecting a paint-out: the noodle "shadow" on the black shirt was invisible at normal levels.
- **Two-person contact keys (the hug):** a fresh full key, not a pose edit, worked first try once the prompt spelled out every arm ("Logan exactly two arms, ...; Siyu exactly two arms, one down, one raised with the gimbal; four arms in total, all attached to the right shoulders"). Then verify at 100% and count again.
- **Prop actions between shots** (the chopstick pluck): show the transfer in a dedicated insert (both hands on the prop at once), then keep the prop in the new owner's hand in every later shot of that person. Swap their key if needed.

## Round 3 additions (user review)
- **Mouth patches must open the WHOLE mouth, corner to corner.** The user saw Logan's right mouth corner "stay flat, about 25% closed" in every talking shot.
  - Cause: the open-mouth edit ellipse was narrower than the closed mouth line and centred left of it. The model only redraws inside the mask, so it drew a small mouth there, and the original closed line stayed outside the mask (or faded through the feather) at the screen-right corner.
  - Fix (`*_open2` patches in scene1/ and scene2/ prep_crops.py and mkjobs.py `MOUTH3`):
    1. Measure the real closed-mouth line on the key at 4x. Look for the dark line pixels and use the widest connected run; check by eye, because auto-detection grabbed a jaw or ear twice.
    2. Centre the edit ellipse on the line's true midpoint. Use rx = 0.65 × line width + 8 px and ry ≈ 0.5 × rx. Make the crop max(6·rx, 220) px.
    3. If the mouth is tilted (3/4 faces), use a ROTATED ellipse along the line: the 5th value in the CROPS ellipse is the angle in degrees. This keeps the nose out of the mask. An axis-aligned ellipse on a sloped mouth either misses a corner or catches the nose, and the redrawn nose then flickers with every flap.
    4. In the prompt, say: "The open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side."
    5. QC: closed and open side by side at 100% and at 4x nearest-neighbour. Both corners of the opening must land on the closed line's corners, with no leftover closed line, and nothing else inside the mask (nose, stubble, glasses) may change.
- **Expression edits (a face change, not a mouth flap):** mask the whole face, cheeks included. Partial masks left half a tear streak below the patch edge. Restate the eye colour ("the SAME bright BLUE irises"); the model turned Logan's eyes grey once.
- **Score/number cards:** keep the number on screen identical to the script; the user caught 0:3 vs 0:1.
- **A held drawing longer than about 4 s** (long lines): split it with a punch-in cut to a tighter framing of the same drawing on a phrase boundary, rather than one long push-in.
- **Smear frames must stay opaque** (scene 3, the assistant's slip). A 50/50 blend of key 1 and key 2 for the in-between gave a see-through double figure: the same "transparent object" problem as the noodle and spoon. Build the smear from ONE key only: drag that key's figure along the motion with a one-sided directional blur, inside its own mask, over its own background. Then hard cut to key 2.
- **Ghost / hologram overlays of a pose** (the gold "prediction"): draw the other key's own line art (Canny edges inside a person mask) as glowing lines plus a faint fill. Never cross-fade two drawings. Person masks on dark trousers over a dark floor: depth (Depth Anything) works above the floor line; below it use GrabCut seeded from that mask, then keep only neutral-coloured pixels and drop floor-reflection hues.
- **Signs on buildings:** don't draw flat text in screen space. Measure all four corners of the sign panel's front face on the key, from a crop that includes the panel's full top edge. A crop cut at y = 60 hid the top-right corner and gave a wrong trapezoid. Map the letters into that quad with a perspective transform, and add a small cast shadow and letter thickness so they read as mounted.
- **Don't use font glyphs for small punctuation in FX (dots, ellipses, bullets).** The heavy CJK font draws `·` as dark square blocks, and in scene 3 the user saw them as "missing pixels". Draw dots, bullets and ellipses as shapes (ellipse plus outline), and check every FX frame at 100%.
- **Mouth patches must be crisp:** feather 1–2 source px (scene 3 `prep_patches.py`: `FP = 1.5*f/min(rx,ry)`), generate at medium quality, and never upscale. A feather of 0.3 of the ellipse radius (about 7 px) blurred the lower lip, which the user caught in scene 1. QC the open frame at 2x nearest-neighbour: the lip line must be as sharp as the jaw line next to it.

## Round 4 additions (scenes 1-2 mouth blur, tired eyes)
- **Mouth-patch alpha = the binary edit ellipse** (scene1/scene2 `prep_patches.py`: keys ending `_open2`/`_eyes`, plus `TIGHT`). The INTER_AREA downscale alone gives a ~1 px edge. The old 0.82-1.12 feather ring sat right across the redrawn lower lip, which is why the bottom of the mouth went soft.
- **Consequence: the whole mouth must fit inside the mask.** With a hard edge, a mouth drawn to the bottom of the ellipse gets clipped flat (hug_open2, tired_open2 and panic2_open did on first try). Make ry tall enough for the open mouth plus skin below, and say in the prompt "the whole open mouth, including the full lower-lip outline, sits well inside the editable area with clear skin below it". QC at 3-4x nearest: look for a flat-cut lower lip, and for a leftover tip of the closed line just outside the mask (tired_open2 v2 left a dark dot at the left corner; widening rx fixed it).
- **Eye edits on a face with glasses:** don't hand the model a mask that contains the glasses frame. It redraws the frame (wrong shape, misaligned, aliased) and may even open the eyes wider. For tiredness, use two small under-eye-bag masks below the frame ("do not change the eye, the eyelid or the glasses frame"). When the glasses are OFF in a shot (wiping them), say "He is NOT wearing glasses" or the model adds a pair.
- **Continuity of head position across a cut:** if a shot ends face-down, the next shot starts face-down (pokeplant key), and the jolt up happens on screen.
- **Injury continuity (a black eye or bruise on one side) must be checked on EVERY key, by which side of the character's body it is on, not which side of the screen.** In scene 6 the prompt said "LEFT eye / LEFT calf" every time, and the model still got it wrong in the profile and 3/4 keys. The handshake profile put the bruise around his visible RIGHT eye. The apartment-door key put the calf bruise on his right leg and swapped the cap's colour.
  - Check: work out which way the figure faces, then which eye or leg is his left, before approving a key.
  - Fixes, cheapest first: frame the error out (the door shot is cropped above the knees), or use an eye-only patch to remove the wrong-side bruise and apply it to the base key before the mouth flaps. Never mirror a key: that flips the set and every prop.
- **Image endpoints are shared with the other scene agents:** expect 429s. img.py gives up after 8 tries and prints ERR; rerun the same jobs file (it skips finished outputs) once the batch ends.

## Round 5 additions (scene 5 fight)
- **Don't draw interlocked grappling** (triangles, guards, any lock where limbs wrap round each other). Show it as a hologram built from the 3D reference, plus simple inserts. Three rounds of image-model triangles all failed the user's check, even when built from a Blender mask and line-art reference that passed automated tests:
  - a leg drawn about 2x too long;
  - an extra limb;
  - the trapped arm in the wrong place;
  - a tap slapping an empty thigh.
  
  The model cannot keep track of whose limb is whose once they overlap. What scene 5 does instead (`scene5/scripts/holo.py`):
  1. Render the Blender mannequin's part mask and line art.
  2. Recolour it as a Lantern HUD: gold for the hero, dim amber for the opponent, red for the key part (the trapped arm).
  3. Add labelled leader lines (三角绞 · 锁定 ✓, 一只手臂在里面, 脚踝锁在膝盖后, 成功率 99%) and hold it for 1.5–2.5 s.
  4. Sell the moment with single-subject inserts: a glove slapping the MAT, the hero's calm face, the opponent's face ECU, and an impact frame with no bodies.
- **Tap inserts slap the mat or the outside of the attacker's leg, never empty space.** Check that the thing being tapped is actually in frame.
- **Mirroring:** only when the mirrored key shows no readable set or props. scene5 dance_close was mirrored to fix a wrong-side black eye because only 阿彪's back and a blurred cage are in frame. Otherwise use the eye-patch fix.

## Round 5 (user review of full episode)
- **Two mouths (瘦哥, scene 3):** the open-mouth patch ellipse was centred 17 px below the real closed mouth line, so the old line showed above the new mouth. Before generating any mouth patch, measure the closed line at 8-10x zoom (y and x-extent) and centre the ellipse ON it; make ry cover the line plus about 4 px. After compositing, run patchsheet.py (base vs patched) and look at every *_open key at zoom: there must be exactly one mouth, and nothing of the closed line may show.
- **Overlays must live in the space of the thing they decorate:** a stamp drawn in screen space drifted off the card when the card moved and straddled its border. Draw stamps and labels into the card or prop layer, inside its margin.
- **Poses that are only on screen for a flash:** if a pose exists to carry a line, hold it for the whole line with flaps. Never hold a pose for under about 1 s and then cut away.
- **Number continuity:** grep every on-screen number (weights, counts, scores) across all scenes against the script before rendering. Spoken, caption and prop text must agree (80kg, then 78kg after the fight).
- **TTS reads sound words as text:** 哈哈哈哈, 唉, 啊——, "sigh", "yawn" and *sighs* come out as spoken syllables or spelled words. Keep them out of TTS input. Put a synthesized SFX on the voice stem instead (scene 6 now uses a formant 'HA-ha-ha' laugh), and keep the word in the caption only. Before handing off, grep each scene's lines.json for 哈|唉|啊|呵|嘿|sigh|yawn|laugh|gasp.
- **Never write non-verbal sounds (yawns, sighs, gasps, laughs) as TTS text.** Azure read "Hhhaaaaaaaahh... mmh." as words ("Hare. MMH."; the user heard the yawn spelled out). Synthesize them in code instead: scripts/yawn.py uses a glottal pulse train with a falling pitch plus breath noise, through gliding formant resonators. Verify with whisper-cli (`~/.cache/whisper-models/ggml-large-v3-turbo.bin`): the result must come back as a vocalization ("Hoooo", "*Sigh*", 啊), never a word. Hesitation fillers written as `[en]um[/en]`/`uh` are fine: whisper hears them as 嗯/啊.
- **Strike targets: pick the camera on the side being hit.** The user caught a calf kick landing on the inside of the lead leg. On a side-on camera that sees a fighter's right side, the outside of his LEFT (lead) calf faces away from camera, so the model drew the shin in front instead. For the lead calf, shoot from behind or beside the lead side; state "the shin is in FRONT of the calf, nearer the camera, wrapping round its outer side".
- **Check which way each fighter FACES in every key, not just the limb count.** double_leg came back with 阿彪 turned away, so Logan was shooting from behind. Prompts now say "X FACES frame right toward Y; we see the FRONT of his body; his back is NOT toward Y". For edited follow-up keys, say who is hurt and who isn't, by outfit and screen side: kick_buckle_v2 buckled the wrong fighter.
- **No fake two-state animation from an edited copy of a key** (tap up/down, warps, patches). The user sees the background shift around the moving part. Use ONE held drawing plus code FX (impact marks, motion arcs, a tiny whole-frame jolt per hit). If two states are truly needed, make two complete keys, hard-cut between them, and diff the background outside the moving part.
- **Hero images of a grappling lock:** text-only HIGH-quality generation from a common angle (side at mat level, or 3/4 from above) beats reference-constrained edits. It got the arm-in/arm-out right 4 times out of 12. "From behind the opponent" failed every time: it draws closed guard or a body lock with both arms out. Expect 1–2 near misses per 12, then fix ONE flaw per second-pass edit. Judge with the strict checklist; send the user a labelled candidates sheet rather than dropping one into the cut.
- **English lines for zh voices:** Xiaochen Multilingual's English shout sounded bad to the user. Xiaoyu Multilingual (en-US `<lang>`) was the closest in pitch, with real English, and passed STT. en-US Jenny/Aria `shouting` is shrill and flat (430 Hz and 390 Hz).
- **Cutting between two shots of the SAME drawing at different zooms reads as a "random zoom"** (scene 1 scan → heart: 1.05x → 1.25x of the taxi; the user flagged it). The next shot should start at the previous framing and push in slowly. Keep a hard punch-in only on a joke or emphasis word (hug2 "火锅人", jet2 "没睡觉"). To split a long line, cut to a DIFFERENT subject the line is about (plead → red-X taxi on "我不知道怎么给车付钱"), not a tighter framing of the same drawing.
- **Small red/orange FX dots on a face read as light spots, not as story props.** The chili-oil specks on Logan's lenses in the thank shot read as "lantern reflections" and the user asked for a clean face. If a prop mark matters, show it landing; otherwise leave the face clean.
- **Patch alpha can be grown downward per key** (`GROW` in scene1 prep_patches.py) when the model draws the lower lip a few px past the edit mask: the area just outside the mask is still the model's own drawing, aligned and gain-matched. That's cheaper than regenerating.

- **Inserted rows change what follows (Ep 2 v3 pass, Dec 27).** When a new shot is inserted before an existing drawing, check the prop state of the drawing that now follows it (a fork with noodles cutting to a clean fork, a phone in hand cutting to a phone on the table).

- **Third-tone jokes on the learner voice (Ep 1 v4 pass, Dec 27).** For a joke that needs a clear dipping third tone (请吻 against 请问), have the voice say the syllable on its own after a short gap and end it with 。. Said together with the syllable before it, every take fell like a fourth tone. Check the pitch contour; a forced phoneme tag made no difference.

- **After reordering lines, re-check every insert shot.** A drawing can show a pose left over from a line that has moved (Episode 2 scene 3: "all ten fingers" used to play over Logan pointing, before he had pointed at anyone in the new order).

- **Open on the prop when the caption would cover it.** If the caption band sits over the object a shot is about (Episode 3 scene 2: the folded glasses in 瘦哥's hand), start the shot on the prop before the line begins.

- **Check the caption band against chins on close-ups.** A tight face shot can put the caption or its speaker label across the chin (Episode 3 scene 4, row 8); frame the face higher or lower before rendering.
- **Keep a destroyed prop to one drawing.** The crushed lamp was drawn separately in Episode 3 scenes 3, 4 and 5 and looks different each time; draw it once and reuse it as a cutout.
- **A prop that changes hands is one design in every shot (Ep 3 owner note, Dec 28).** Logan's glasses were thin dark-grey rectangular frames on his face and a chunky black pair in 瘦哥's hands in scenes 1, 2 and 5. Before rendering, crop the prop out of every drawing it appears in and put the crops side by side with the reference sheet; shape, thickness, colour and lens tint must match. Give every prompt that shows the prop off its owner a drawn reference crop of it, not only a text description. A wrong prop in a finished drawing can be replaced with one masked edit of a 512 px crop around it (the correct prop from another drawing as second reference image), pasting back only the masked area with a hard edge; if the new prop runs past the mask, widen the paste area into the model's own output rather than regenerating.

- **Never paste a reference-sheet cut-out of a character or animal onto a set painting for a held shot (Ep 5 owner note, Dec 29: "the panda looked terrible").** The cut-out has the sheet's flat light and no contact shadow, so it reads as a sticker, and its pose drifted from the one drawn shot of the same moment (on its side in the wide, on its back in the POV). Draw it INTO the scene: one image call with the set and the sheet attached, the pose and the contact shadow spelled out, then make the closer framings as edits of that drawing so the pose and spot carry over. Use the set painting alone only for shots with nobody in them.
- **Anchor code-drawn sweat drops and emotion marks to a measured point on the face, in source pixels, and look at the frame.** Five drops in Ep 5 were placed by eye and floated in the air to the right of Logan's head. Read the temple/hairline point off a gridded enlargement of the drawing, give the drop's size and slide in source px (so it scales with the camera), and check a full-size frame at the start and end of the slide.

## Capitals in English voice text get spelled out (ep06 scene 2, 2026-12-29)
"You little SHIT!" was sent to the voice in capitals and came out as the letters S-H-I-T. The script uses capitals for stress in the English column; that is for the caption only. Lower-case every stressed word in the text sent to the voice, and get the stress from punctuation, rate, pitch or an emphasis tag. Speech-to-text did not catch it because the service masks profanity: ask for raw profanity, and check the length of the word (a spelled word runs well over a second).

## The fastest beat must not be the stillest (ep06 scene 2, 2026-12-29)
The theft was three near-still pictures in a row for five seconds and the owner called it "frozen". In an action beat, no picture sits still for more than about half a second: cut sooner, push the camera hard, add an impact frame and a sound. Run ffmpeg `freezedetect` on the finished file and look at every hold over 1.5 seconds with no visible movement.
