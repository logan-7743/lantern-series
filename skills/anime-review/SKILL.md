---
name: anime-review
description: Review a rendered scene or episode of a stills-plus-code anime series before the owner sees it - contact sheets, a shot-by-shot checklist for limbs, props, injuries, mouths, captions and continuity, audio checks, and a plain report of weak spots. Use this whenever a scene has just been built or re-rendered, a subagent reports a scene as done, scenes are about to be joined or shared, or the user asks to check, QC or look over a clip, even if they just say "pop it up".
---

# Anime review

A builder's own report describes what it meant to make. This review looks at what is actually in the file. Do it before opening a scene for the owner, every time, including after small fixes: a fix to one shot has broken a neighbouring one before.

## 1. Look at the whole scene

Make a contact sheet from the final captioned file and look at it:

```
scripts/contact_sheet.sh scene.mp4 sheet.jpg            # about 36 frames across the scene
scripts/contact_sheet.sh scene.mp4 sheet.jpg 2.0 6x6     # one frame every 2.0 s, 6 by 6
```

For a fix pass, also pull single frames from the shots that changed, including a mid-speech frame:

```
scripts/contact_sheet.sh scene.mp4 fix.jpg at 51.3 52.2 56.6 57.6
```

Confirm the file has both a video and an audio stream and that their lengths match.

## 2. Check each drawing

Go shot by shot. For anything that looks off at sheet size, pull the frame at full size.

- **Bodies:** two arms, two legs, five fingers; sleeves and cuffs right; nobody floating.
- **Injuries and marks:** on the character's own correct side in every shot. Work out which way they face first.
- **Fixed features:** glasses, hair, eye colour, hat, outfit identical across the scene and with the previous scene.
- **Props:** same hand across cuts; same count; a thing that was given is still held; a sealed thing stays sealed until the script opens it.
- **Set:** same layout and seating sides as earlier scenes in that place.
- **Mouths:** exactly one mouth in mid-speech frames; no flat corner; no blurred lip; no seam.
- **Nothing see-through,** ghosted or smudged, especially where something was removed.
- **Text:** every card, stamp, sign and screen matches the script word for word and number for number; nothing rendered as dark blocks; cards inside their borders.
- **Captions:** not over a face, a card or the gag.
- **Expressions fit the line.** A calm face on a shocked line is easy to miss and obvious to a viewer.
- **Real-world lookalikes:** no real logos, brand stripes, bank or currency art, or real names.

## 3. Check timing and cuts

- No framing held past about 4 seconds; no pose shown for under a second.
- No cut between two zooms of the same drawing.
- Cards up at least 2.5 seconds.
- Cuts between scenes: outfit, time of day, and what the character was holding all carry over.

## 4. Check the audio by measurement

You cannot hear it, so say so. What can be checked:

- every voice line transcribed back as scripted (note homophones separately from real misses);
- pitch contour on lines where the tone is the joke;
- no laugh, sigh or yawn words in the voice text;
- loudness near −16 LUFS, peak below −1 dBTP, music at least 12 dB under dialogue.

## 5. Decide

- A wrong expression, a continuity break, a double mouth, a miscounted limb or wrong on-screen text gets fixed before the owner sees the scene.
- Things that are limits of the method (running shown as stills, a line played over a reaction shot, a dark scene) are reported, not hidden.

## 6. Report

Write for someone who has not seen the build. Use this order:

1. The file, its length, and that it is open or where to open it.
2. What you checked and how (frames looked at; audio by transcription only).
3. What is in it or what changed, as a short list.
4. Weak spots, plainly, each with a rough timestamp.
5. Lines and sounds the owner should listen for.
6. Cost of this round.

Do not describe a scene as done or checked on the strength of a builder's report alone.

## After the owner's notes

Each thing they catch that this checklist missed goes into the project's lessons file as a new rule, with the cause and the fix that worked, so the next scene avoids it.
