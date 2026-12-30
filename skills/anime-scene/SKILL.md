---
name: anime-scene
description: Build one scene of a stills-plus-code anime series from an approved script - drawn keyframes, mouth patches, generated voices, synthesized sound and music, burned-in captions, and a rendered video - or apply the owner's notes to a scene that already exists. Use this whenever the user says to build, generate, render, make or fix a scene, "the next minute", or an episode of their anime series, or hands over review notes on a rendered scene. Also use it to brief subagents that will do the building.
---

# Anime scene build

Build one scene at a time, 60–100 seconds, from a script table (see `anime-script`). The method is limited animation: still drawings held on screen, joined by hard cuts and camera moves, with code doing everything the image model is bad at. No AI video.

Read `references/rejection-rules.md` before planning shots. Every rule in it comes from a shot the owner rejected, and most of them are invisible until someone points them out. Also read the project's own lessons file if it has one; it will be newer than this skill.

## What a scene folder contains

```
epNN/sceneM/
  sceneM.mp4            captions burned in
  sceneM.clean.mp4      no captions
  sceneM.subs.json      caption cues with target words marked
  review.md             shots, spend, deviations, weak spots
  gen/                  drawings and patches
  audio/                voice lines, effects, mix, and a music-free stem
  scripts/              the code that built it
  prompts/              the wording used for each drawing
  qc/                   contact sheets you looked at
```

Start by copying the scripts from the project's most recent finished scene. They are the current working version of the pipeline (image calls, voice cast, caption style, fonts, which Python has the right packages). Do not rebuild the pipeline from memory.

## Order of work

1. **Continuity sheet.** From the script and the previous scenes, write down: outfit per character, injuries by body side, props and who holds them, room layout and who sits where, on-screen numbers. If a character's look changed, make or find a reference sheet first and use it for every drawing.
2. **Shot list.** One row per shot: time, script line, which drawing, camera move, cards. Rules of thumb: a new drawing every 3–4 seconds; a pose that carries a line is held for the whole line; nothing held past about 4 seconds without a cut to a different subject; cards on screen at least 2.5 seconds.
3. **Audio first.** Generate every voice line, check it, and measure its length before drawing, because line lengths set the shot lengths. See "Voices" below.
4. **Keys.** Draw each shot as a complete, fresh image using the character reference sheets. Medium quality by default; go to high only for a key that failed twice.
5. **Patches.** Open-mouth patches for speaking shots, and blink patches if wanted, as small masked edits of the key.
6. **Code layers.** Cards, HUD, stamps, phone screens, signs, speed lines, impact frames, captions. All readable text is drawn in code with a real font; the image model never writes text.
7. **Render**, one at a time. Two renders at once have corrupted files.
8. **Review your own frames** with the `anime-review` skill's checklist. Fix and re-render until it passes.
9. **Write review.md** and report.

## Motion: what is allowed

The background moves only when the camera moves. That single rule prevents most rejections.

- Camera moves on a held drawing: slow push-in, pan, tilt, a small whole-frame jolt on an impact.
- Hard cuts between complete drawings. A gesture is two drawings, not an edited copy of one.
- A rigid, opaque cutout sliding over a clean background (a falling prop, a sprite).
- Mouth and blink patches with hard edges.
- Code effects: speed lines, impact marks, sparkles, steam, focus lines.

Not allowed: mesh or soft warps on anything that includes background; crossfades between two states of a prop or body; an in-between made by blending two drawings; painting a long thin object out of a drawing.

In an action beat, no picture sits still for more than about half a second; elsewhere, avoid holds over 1.5 seconds with no visible camera movement. Check the finished file with ffmpeg's `freezedetect`.

When a moment needs real movement (running, a throw, a fall), show it as two or three different shots: wide, side-on, close. Add footsteps or a whoosh. It will still read as stills, so say so in the weak-spots list.

## Drawings

- Spell out bodies in the prompt for any shot with two people or a visible hand: how many arms, where each one is, which hand holds what.
- For grappling and other tangled holds, describe each grip by picture side as well as by the character's own side ("on the left of the picture, his forearm goes under the armpit"). Models mirror holds otherwise.
- When a hold comes back with one limb wrong, edit the previous try to fix that limb instead of drawing again from nothing; a fresh draw usually breaks a different limb.
- To force an arm to pass under or over something, move what is in the way: lifting the opponent's arm overhead leaves only one path for an underhook.
- State injuries by the character's own left or right, then check the result by working out which way the figure faces. Models get this wrong in profile and three-quarter views.
- Restate fixed features (eye colour, glasses on or off, cap colour) in every prompt.
- If the model draws a logo-like detail, a real brand's look, or readable text, remove it or redraw. Signs get their text mapped in perspective by code.
- Never send a photo of a real person to an image model. Use the project's drawn reference sheets only.
- If the image service refuses a prompt, reword calmly once or twice, then design around it (an insert, a reaction shot) and say so.

## Mouth patches

Short version; the full procedure is in the rules file.

- Measure the closed mouth line on the key at high zoom and centre the edit ellipse on it. Width about 0.65 of the line plus a margin; tall enough that the whole open mouth and some skin below fit inside.
- Hard edge of 1–2 pixels, medium quality, never upscaled.
- Afterwards compare closed and open at high zoom: exactly one mouth, corners in the same place, nothing else in the mask changed.
- If a patch fails twice (hanging noodle, mask in the way, big grin), hold the drawing without lip movement and put part of the line over a reaction shot.

## Voices

- Keep the cast file from earlier scenes; a character's voice must not change. New characters get voices that differ clearly from the existing ones, listed in review.md.
- Never put a non-verbal sound in voice text. Synthesize it or leave it out.
- Never send a word in capitals to the voice for stress: it may be spelled out letter by letter. Capitals are for captions. Speech-to-text can hide this on swear words, because it masks them; turn the masking off.
- Check every line with speech-to-text and redo misheard ones. Where a joke depends on tone, also look at the pitch contour, since speech-to-text often cannot tell tones apart.
- Remove the dead air voices add after sentence punctuation.
- You cannot hear. Say plainly in the report that audio was checked by transcription and measurement only, and list the lines the owner should listen to.

## Sound and music

Synthesize effects and music in code so they can be regenerated. Keep music at least 12 dB under dialogue, save a music-free stem, and mix to about −16 LUFS.

## Budget

Agree a per-scene image budget before starting and log every call with its cost. Roughly 15–30 keys and 8–15 patches make a 60–100 second scene. If a script change mid-build strands work, say how much was spent on drawings that are no longer used.

## Applying the owner's notes

- Read each note against the frame it refers to before changing anything; timestamps are approximate.
- Fix the cause, not the instance, then add the lesson to the project's lessons file so the next scene avoids it.
- A wardrobe or prop change touches every drawing of that character: make the reference sheet first, then redraw, keeping shots, timing and audio.
- If a note is ambiguous, make the most likely fix and say how you read it.
- Keep the replaced drawings in a dated or named subfolder; do not delete them.

## Working with subagents

Scenes can be built in parallel, one agent per scene. Each brief needs: the script path and which lines; the rules file and lessons file to read first; which finished scene to copy the pipeline from; the continuity facts; the output folder and file names; the image budget; the review requirement; and the report format. Things that have gone wrong:

- Agents sharing a new character look must wait for one reference sheet, made first, with a marker file to signal it is ready.
- Tell each agent which folders it may write to. One agent has overwritten another scene's job files.
- Shared image endpoints rate-limit; rerunning a job file should skip finished outputs.
- Check the result yourself before showing it. An agent's report describes what it intended.

## Report format

After a build or a notes pass, tell the owner:

1. where the file is and how long it runs;
2. what is in it, or what changed;
3. every departure from the script and why;
4. weak spots you could not fix, stated plainly;
5. which lines and sounds to listen for;
6. what it cost.

## Bundled scripts

- `scripts/join_scenes.sh out.mp4 scene1.mp4 scene2.mp4 ...` joins finished scenes into one cut with a re-encode, so mismatched streams do not break playback.
- `scripts/export_srt.py episode.mp4 scene1.mp4 scene2.mp4 ...` joins the scene captions into whole-episode `.zh.srt`, `.en.srt` and `.subs.json` files for upload or for a study page. It stops if the scene lengths do not add up to the episode.
- `scripts/add_opening.py opening.json` puts a 2–3 second opening in front of a finished episode: its most surprising line, cropped in on the face, with one large caption, and shifts the caption files to match. Use it when the episode starts on a fade or an empty room, because viewers on short-video sites decide in the first two seconds. Run it with `--still sheet.jpg` first and check that the very first frame has an open mouth, that nothing hidden in the wide shot shows up in the crop, and that the sound ends before the next shot's sound begins.
- `scripts/check_background.py episode.mp4 episode.subs.json` compares the voices with the wind, music and effects in each scene and flags scenes where the background is too loud.
