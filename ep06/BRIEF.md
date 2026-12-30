# Episode 6: shared brief for scene builders

You build ONE scene of `ep06-script.md` as a finished video. Work only in `ep06/sceneN/` (your N). Never write to another scene's folder, `ep06/ref/` or any earlier episode.

## Read first, in this order
1. `skills/anime-scene/SKILL.md` and `skills/anime-scene/references/rejection-rules.md`
2. `ep01/qc-lessons.md` (all of it; the last entries are the newest)
3. `ep06-script.md`: the header, Continuity, your scene, and the last rows of the scene before yours
4. `ep06/ref/README.md`: all of it. It has the exact on-screen strings, who holds what, which sheets to attach, and the limb-by-limb notes
5. `skills/anime-review/SKILL.md` before you review your own frames

## Pipeline
- Copy the scripts from `ep05/scene3/scripts/` (the newest, already fixed) and adapt them. Do not rebuild the pipeline.
- Python is `venv/bin/python` in the project root. Do not make another environment and do not install packages into temp folders. ffmpeg is in `/opt/homebrew/bin`; add it to PATH.
- Images: the existing gpt-image call in `scripts/img.py`, medium quality. Log every call in `gen/spend.log`. Stay under the cap in your task; stop and report if you would pass it.
- Voices: `ep06/ref/cast.json`, Azure free speech tier, 20 requests a minute shared between builders, so back off and retry on 429.
- Never print or copy an API key.
- Order: voices first and measured, then shot list, drawings, patches, code layers, sound, render, review.

## One heavy job at a time
This Mac has crashed under load. Take the shared lock for every full render, encode or full decode, and always release it, including when the render fails:

    L=ep02/.render.lock   # from the project root
    until mkdir "$L" 2>/dev/null; do sleep 5; done
    trap 'rmdir "$L"' EXIT
    <render>

Never remove a lock you did not take. Disk is short: check `df -h .` before rendering, stop and report if under 3 GB is free, stream frames into ffmpeg instead of writing them out, and remove only your own intermediate frames.

## What gets a scene rejected
- A monkey or any other figure cut from its sheet and pasted on a set. Paint it into the shot: set sheet and character sheet attached to one call.
- Sweat, "!" or flush marks floating beside a head. Anchor them to a measured point on the skin and check the start and end of every camera move.
- Glasses, HUD, ping or status corner on Logan between scene 2 row 10 and scene 6 row 16. His view there is a bare, heavy blur.
- The slap mark anywhere but HIS LEFT cheek; a lump before scene 3 row 10; his RIGHT hand doing the work before scene 7 row 18.
- The gold module anywhere but the wearer's RIGHT temple arm.
- Extra or missing limbs, two mouths, cards over a face or hair, text drawn by the image model, warped backgrounds, crossfades between two poses.
- A framing held past four seconds with nothing to cut to.
- An English word in CAPITALS sent to the voice: it gets spelled out letter by letter. Capitals are for captions only; send lower case.
- An action beat that looks frozen. Nothing sits still for more than half a second in one; elsewhere, no hold over 1.5 seconds without visible camera movement. Check with ffmpeg `freezedetect`.
Tone is the top of TV-14: keep the swearing and the rude jokes as written. No blood.

## Deliver in `ep06/sceneN/`
`sceneN.mp4` (captions), `sceneN.clean.mp4` (no captions), `sceneN.subs.json`, `review.md`, `gen/`, `audio/` with a music-free stem, `scripts/`, `prompts/`, `qc/`. Same size, frame rate and audio format as `ep05/scene3/scene3.mp4`.

Look at full-size frames from the FINAL encoded file, one per shot at least, not only at the drawings. Decode the file end to end with 0 errors.

## Do not
Use git, `az`, ElevenLabs or a browser; start other agents; delete anything you did not make; send a photo of a real person to the image service.

## Report
Path and length; every departure from the script and why; weak spots, stated plainly; lines to listen to (you cannot hear: say what was checked by transcription and pitch); image calls and cost.
