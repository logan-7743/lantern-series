# Ep01 music pass

Everything here is synthesised in code (numpy only: additive / FM synthesis, synthesised drums, convolution reverb). No samples, soundfonts, downloads or paid APIs.

## Build

```
/opt/homebrew/bin/python3.11 ep01/music/build_full.py
```

Use that interpreter: it has numpy; the default `python3` on this Mac does not. Also needs `ffmpeg` and `ffprobe` on PATH. Takes about a minute.

For the scene files that exist at that moment, it:

1. reads each `sceneN/sceneN.mp4`, `sceneN.subs.json` and `sceneN/scripts/times.py` (read only; nothing in `scene1..6/` is ever written);
2. fits every cue in `cues.json` to the scene's current duration, captions and shot timings;
3. synthesises the cues, ducks them under speech, and mixes them under the scene's audio;
4. normalises each scene to -16 LUFS and limits it to stay under -1.5 dBTP;
5. concatenates the six scenes into `ep01/ep01-full-music.mp4` (captions) and `ep01/ep01-full-music.clean.mp4`. Video streams are copied; if the copy does not decode cleanly it re-encodes at crf 18;
6. measures the result and writes `build_report.json`, `cues.md` and spectrograms in `verify/`.

Options: `--scenes 1,2` (subset), `--no-video` (stop after mixes and measurements), `--reencode` (force crf 18), `--no-cache` (re-synthesise every cue).

## Files

| file | what |
|---|---|
| `cues.json` | The cue sheet. Edit this. |
| `cues.md` | Readable cue sheet with the times from the last build. Generated. |
| `score.py` | One function per musical style (`st_fight`, `st_lofi`, ...) and the main theme. |
| `synth.py` | Instruments, drums, filters, reverb. |
| `build_full.py` | Fit, mix, assemble, measure. |
| `stems/sceneN_music.wav` | Music stem as mixed (ducked, 48 kHz stereo 24-bit). |
| `stems/sceneN_music_unducked.wav` | Same stem before ducking, for remixing by hand. |
| `mix/sceneN_mix.wav`, `mix/ep01_full_mix.wav` | Final scene and episode audio. |
| `build_report.json` | Every measurement from the last build, plus warnings. |
| `verify/` | Spectrogram of each music stem. |

## How cues survive scene re-renders

No cue uses an absolute time. Each `start`, `end` and `marks` entry is a list of anchors, tried in order:

- `var:NAME`: a timing variable from `sceneN/scripts/times.py` (`var:TITLE0`, `var:L.006a` for a line start).
- `shot:name`: the start of a shot in that file's `SHOTS` list.
- `sub:TEXT@start`, `@end` or `@0.5`: the caption cue in `sceneN.subs.json` whose Chinese text contains TEXT; `@0.5` is halfway through the line.
- `scene:start`, `scene:end`.

Any anchor can end in `+seconds` or `-seconds`.

`times.py` is only trusted when its `T_END` matches the rendered video's duration (within 0.2 s). If a scene's script has been edited but not re-rendered, the build warns and uses the caption anchors for that scene. Shot-only marks without a caption fallback (the calf-kick and punch accents in scene 5, the doorbell dip in scene 6) are then dropped.

Every style fits itself to whatever length its anchors give it: grooves loop, the montage build stretches its tempo so the last bar lands on the title, the theme plays as many bars as fit and then resolves. A cue whose anchors collapse to under 0.4 s, or cannot be found, is skipped with a warning.

If a line of dialogue is rewritten, update the `sub:` text in `cues.json` for the cues that use it. The build names every cue it had to skip.

## Mixing rules

- `level`: cue level in gaps, in dB (unweighted LUFS-like). `music_trim_db` in `defaults` moves all music up or down at once.
- `duck_db`: how far the cue drops while a caption cue is being spoken (default 10 dB; ramps in 0.25 s before the line and out over 0.45 s after).
- `margin_db`: hard guarantee. In every spoken line the music is pulled down further if needed so it sits at least this far (12 dB) under the scene's own audio in that line.
- `end_mode`: `cut` (25 ms, for gag stops), `fade`, `ring` (let the last chord ring), `tapestop`.
- `needs_stem`: the cue is only used when the scene's music-free stem (`scene5/audio/scene5.sfx_dialogue.wav`) is usable, so the score never doubles a sting baked into the scene mix. The stem is used when its length matches the video.

Scenes 1 to 4 and 6 keep the small musical SFX already baked into their mixes (scene 1 title arpeggio, scene 3 pizzicato motif and drone, scene 4 reveal brass, scene 6 chimes). The score is written in matching keys around them.
