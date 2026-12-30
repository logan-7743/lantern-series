# Rejection rules

Every rule here comes from a shot a human reviewer rejected after the builder's own review passed it. Treat each as a hard fail. Where a fix is known to work, it is given.

Contents: Motion · Compositing · Pose and body · Mouth patches · Faces and injuries · Framing and timing · Text and overlays · Grappling and fights · Audio · Story · Checks to run

## Motion

- **Warps drag the background.** Moving a hand or prop with a mesh or soft warp stretches whatever is behind it. Never warp a region that contains background. The background moves only with the camera.
- **No fake two-state animation from an edited copy of a drawing** (a hand up/down, a tap). The background shifts around the moving part and the reviewer sees it. Use one held drawing plus code effects (impact marks, motion arcs, a small whole-frame jolt), or two complete drawings joined by a hard cut.
- **Edited "pose B" versions of a key are unreliable.** Masked edits of hands and arms failed four times out of five on hand shape, sleeves or redrawn background. Draw the gesture as a fresh key of a different shot, or hold the key and change the framing.
- **Things must not vanish between keys.** A dropped object that simply disappears reads as a deletion. Show the fall or cut to the result, with a splash, ripple or sound.
- **Smear frames stay opaque.** A 50/50 blend of two drawings gives a see-through double figure. Build a smear from one drawing only, dragged along the motion inside its own mask, then hard cut.

## Compositing

- **Nothing see-through.** Composite props and limbs with binary masks: alpha 0 or 1 with at most a 1–2 pixel edge. Never soft-blend across an object's body and never crossfade between prop states.
- **No ghosts after a paint-out.** When something moves, the plate behind it must be fully opaque and match the original background.
- **Do not erase long thin props from a drawing.** Inpainting smears, texture copying doubles mouths and collars, and the model's own erase leaves a shadow. Start from a clean drawing without the object and layer it on as an opaque sprite, or cut to a different shot.
- **Check dark areas brightened about 2x.** Faint leftovers on dark clothing are invisible at normal levels.
- **Lock the background on an edit that adds a person or arm:** take the edited pixels only where a person mask says there is a figure, and keep the original pixels everywhere else.

## Pose and body

- **Count.** Two arms, two legs, five fingers, one sleeve per arm, one cuff per wrist, in every drawing.
- **Two-person contact shots** work as a fresh full drawing when the prompt spells out every arm ("A has exactly two arms: ...; B has exactly two arms: ...; four arms in total, each attached to the correct shoulder"). Count again afterwards.
- **Clothing continuity.** A sleeve that should reach the wrist must reach the wrist in every drawing.
- **Grounding.** Props sit flat, nothing floats, hands wrap around what they hold.
- **Background people** do not float and do not look like a main character.
- **Prop handoffs** need an insert with both hands on the prop, and afterwards the prop stays with its new owner in every shot.
- **Which hand.** A phone, fork or bag stays in the same hand across cuts. Bag and object counts stay the same.
- **Never mirror a drawing** to fix a side, unless no set, text or prop is readable in it.

## Mouth patches

- **Open the whole mouth, corner to corner.** If the edit area is narrower than the closed mouth or off-centre, one corner stays flat and the mouth looks a quarter closed.
  1. Measure the closed mouth line on the key at high zoom; check by eye, since auto-detection has grabbed a jaw or an ear.
  2. Centre the edit ellipse on the line's midpoint: half-width about 0.65 of the line width plus 8 pixels, half-height about half of that, and taller if the mouth opens wide.
  3. On a tilted three-quarter face, rotate the ellipse along the mouth line so the nose stays out of the mask.
  4. Tell the model the open mouth spans the full width of the closed line, both corners stay where they are, and the whole mouth including the lower lip sits well inside the editable area.
- **One mouth only.** A patch centred below the real line leaves the old line showing above the new mouth.
- **Crisp, not blurred.** Use the binary ellipse as the alpha with a 1–2 pixel edge. A wide feather softens the lower lip. Generate at medium quality and never upscale.
- **With a hard edge, the mouth must fit inside the mask,** or the lower lip is cut flat.
- **Expression changes** mask the whole face including cheeks, and restate the eye colour.
- **Glasses:** do not give the model a mask containing the frame; it redraws the frame wrongly. For tired eyes use small masks below the frame. If the glasses are off in a shot, say so, or the model adds a pair.

## Faces and injuries

- **Injury side is checked on every drawing by the character's own body,** not by screen side. Work out which way the figure faces, then which eye or leg is their left. Profile and three-quarter views go wrong even when the prompt is right.
- Cheapest fixes first: frame the error out; or patch the wrong-side mark away on the base drawing before making mouth patches.
- **Head position carries across a cut.** A shot that ends face-down is followed by a shot that starts face-down.
- **Small coloured specks on a face read as light spots,** not story props. Show a mark landing, or leave the face clean.

## Framing and timing

- **No framing held past about 3.5–4 seconds.** Split a long line by cutting to a different subject the line is about.
- **Cutting between two zoom levels of the same drawing reads as a random zoom.** Continue from the previous framing with a slow push-in. Keep a hard punch-in only for a joke or an emphasised word.
- **A pose that carries a line is held for the whole line.** Never show a pose for under about a second and cut away.
- **No long black openings and no long strobe flashes.**
- **Show the gag on screen;** do not carry it with sound alone.
- **Establish a new place** before the close shots.

## Text and overlays

- **All readable text is drawn in code** with a real font, never by the image model.
- **Signs on buildings** are mapped into the sign panel's four measured corners with a perspective transform, with a small shadow, so they read as mounted. Measure from a crop that includes the whole panel.
- **Draw small punctuation as shapes.** A heavy CJK font renders dots, bullets and ellipses as dark blocks that look like missing pixels.
- **Overlays live in the space of the thing they decorate.** A stamp drawn in screen space drifts off a moving card. Keep stamps inside the card's margin, not on its border.
- **Numbers agree everywhere:** script, voice, caption, card and prop. Compare every on-screen number across scenes before rendering.
- **Cards and stamps stay up at least 2.5 seconds.**
- **Captions never cover a face, a card, or the thing the joke is about.**

## Grappling and fights

- **Do not draw interlocked grappling from references.** Once limbs overlap, the model loses track of whose limb is whose: a leg twice too long, an extra limb, the trapped arm in the wrong place. Three rounds failed even with 3D pose references.
- What works: show the lock as a code-drawn diagram or hologram built from a 3D mannequin render, labelled, held 1.5–2.5 seconds; and sell the moment with single-subject inserts (a glove slapping the mat, a calm face, the opponent's face, an impact frame with no bodies).
- **A hero image of a lock:** text-only generation at high quality from a common angle (side at mat level, or three-quarters from above). Make about a dozen, judge them with a strict checklist, and give the owner a labelled sheet of candidates to choose from.
- **Taps hit the mat or the outside of the attacker's leg,** and the thing being tapped is in frame.
- **Strikes: put the camera on the side being hit,** and say which surface faces the camera.
- **State which way each fighter faces** in every prompt and check it; for follow-up drawings say who is hurt and who is not, by outfit and screen side.
- **Check the technique itself** with the owner if they know the sport: which leg crosses, which arm is in.

## Code effects

- **Speed lines come off the body.** Trace the trailing edge of the figure in the drawing's own coordinates, end each line just behind that edge, and taper it to a point away from the figure. Map the edge through the same camera transform as the drawing so the lines follow pans and tilts. Never crop a full-frame field of lines at one straight column: it reads as a box, and leaves an empty block beside narrow parts of the figure such as the head.

## Audio

- **Generated voices read sound words as text.** Laughs, sighs, yawns and gasps come out as syllables or spelled words. Keep them out of voice input; synthesize them and confirm with speech-to-text that they come back as a vocalisation, not a word. If the result still sounds bad to the owner, leave the sound out and offer a few options to choose from.
- **Hesitation fillers** as English "um" inside the line are fine.
- **Verify every line by speech-to-text,** and tone-dependent jokes by pitch as well.
- **Mixed-language lines:** make sure a foreign name is pronounced in its own language; phoneme tags can fail when two languages share one voice element.
- **A character's shout in another language** may need a different voice that still matches in pitch; test it.
- **Trim the silence voices add after sentence punctuation.**
- **Background sits far under the voices.** An owner's note on a finished episode: "the wind and stuff is super loud". The mix had passed its loudness target, because overall loudness says nothing about balance. Steady wind, rain or river is the worst, since it never stops; keep it about 30 dB under the voices and let a gust be brief. Chase music between lines should be about 11 dB or more under the voices, and no single effect louder than them. Do not raise the wind to fill a silence. Run `scripts/check_background.py` on every episode. It catches loud gaps, but it did not flag the summit wind in that same episode, so also look at the floor it prints for any outdoor scene and lower it when unsure.
- **Hiss reads as wind, whatever made it.** After the wind in that episode was cut to 23 dB under the voices, the owner still heard it as too loud. The cause was nine seconds of synthesized panting, footsteps and arm swishes with no line spoken, about 8 dB under the voices. Breaths, swishes, scuffs and cloth are all filtered noise: keep steady ones 18 dB or more under the voices and give them breaks. When someone names a sound, measure every layer at that timestamp before turning one down.
- **Sound from an outside generator:** read its licence for the plan in use before anything is published; a free tier is often for listening only. Test by swapping the effects into a copy of the mix with dialogue, music and loudness unchanged, so the owner compares one thing.

## Story

- **Topic changes need a bridge beat.**
- **Each character's role must be obvious** when they appear; a newcomer mid-scene confuses.
- **Set up a state before paying it off** (tired before falling asleep).
- **Renamed stand-ins only** for real people and brands.

## Checks to run

- Contact sheets of the final file: the start, middle and end of every shot, mid-mouth frames, every card. Look at all of them.
- Closed and open mouths side by side at high zoom for every patch.
- A residual-motion check on any shot with motion beyond a camera move: align consecutive frames on the camera and look at what is left. Only mouths, effects and cuts should show.
- Search the voice text for laugh, sigh and yawn words before generating.
- Loudness, peak, and the dialogue-to-music gap, by measurement.
