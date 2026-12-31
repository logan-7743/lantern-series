# 《玉米地来的老外》 The Foreigner from the Cornfield

An anime-style comedy series for people learning Chinese (HSK 3–5). A Midwest engineer moves to China to sell his motion-prediction AI, 灯 (Lantern), with Chinese that is confidently wrong. Every episode teaches a handful of words through the mistakes.

**Watch:** all seven episodes so far are at [lanternhsk.com/watch](https://lanternhsk.com/watch/index.html), with Chinese, pinyin and English captions.

This repo is the source for the series: scripts, story notes, and the code that builds each scene. Drawings, audio and finished video are not stored here.

## What's here

- `ep01-script.md` to `ep08-script.md`: episode scripts (Chinese, pinyin, English, picture notes).
- `season1-arc.md`, `series-pitch.md`: the season plan and the original pitch.
- `ep01/` to `ep07/`: one folder per scene, each with
  - `scripts/`: Python and Node code that generates keyframes, voices, sound effects and the final render,
  - `prompts/`: the wording used for each drawing,
  - `*.subs.json`: captions with gold target words,
  - `review.md`: what was built, what it cost, and known weak spots.
- `ep01/qc-lessons.md`: the rules learned from rejected shots.
- `ep01/music/`: the synthesized score (numpy).
- `ep01/poseref/`: headless Blender mannequin poses used as grappling references.
- `ep01/voice-lab/`: text-to-speech experiments and findings.

## Skills

`skills/` holds three Claude skills that capture the method, so the same pipeline can be used for another series:

- `anime-script`: write a shootable script for stills-plus-code animation.
- `anime-scene`: build one scene from a script, or apply review notes to one.
- `anime-review`: check a rendered scene before anyone watches it.

Copy a folder into `~/.claude/skills/` to install it.

## How it's made

Still keyframes plus code: limited animation in Python (NumPy and OpenCV) with holds, push-ins, hard cuts, mouth and blink patches, code-drawn cards and HUD, synthesized sound effects, text-to-speech voices, and ffmpeg for the final 1080p render. No AI video.

The scripts were written for one machine and contain absolute paths; they read API keys from an env file that is not in this repo. Treat them as a record of the method, not a turnkey build.

All characters and organizations are fictional.

## License

Code and text: MIT, see [LICENSE](LICENSE).
