# Episode 1: Bilibili cut

A milder version of episode 1. The full cut (`ep01/ep01-full-music.mp4`) and `ep01/scene1..6` are only read, never written. Same length, shots and order as the full cut (559.56 s); scenes 1, 2 and 6 are the full-cut files.

## What is different

| time | scene | full cut | this cut |
|---|---|---|---|
| 4:08 | 3 | Rex: "surrounded by goddamn idiots", 我身边全是他妈的白痴 | the word is cut out of the voice; 我身边全是白痴。 / "I am surrounded by idiots." |
| 5:17 | 3 | Boss Lei says a swear word; caption and word card | a slide whistle and a bell on the same drawing; no caption, no card |
| 6:40 | 4 | Logan's wrong verb | censor bleep over the word; 我今天要……[哔——]！ / "Today I'm going to… [BLEEP] you!" |
| 6:46 | 4 | the card's second row prints the wrong verb | the row says [哔——], 少了一个字 / "one word short" |
| 6:57 | 5 | Logan's thought: "Goddamn calf kicks" | the word is cut; "Calf kicks. Calf kicks. I hate the modern game." |
| 7:32 | 5 | Boss Lei: 阿彪！他妈的起来！ | the word is cut out, mouth redrawn to match; 阿彪！起来！膝盖！ / "Biao! Get UP! KNEE!" |

Left as they are: "ass kicked" (0:31), "I don't give a damn" (3:53), "YOU DUMBASS" / 蠢货 (7:21), 有种 / "balls" and its card (8:01).

## Rebuild

```
bash ep01/bili/scripts/build_scene.sh 3      # then 4 and 5: about 10 minutes each
venv/bin/python ep01/bili/scripts/build.py join
cd ep01/bili && python3 ../../skills/anime-scene/scripts/export_srt.py ep01-bili.mp4 scenes/scene1.mp4 scenes/scene2.mp4 scenes/scene3.mp4 scenes/scene4.mp4 scenes/scene5.mp4 scenes/scene6.mp4
```

Everything that changes is in `scripts/soft_config.py`. If a script it patches has changed upstream, the build stops and names the line.

## How the sound is made

The full cut's audio is each scene's own mix plus the music stem from `ep01/music`, set to -16 LUFS. This cut takes the finished full-cut mix and replaces only short stretches around each edit: the scene's own `audio.py` is run again with the edited voice clip, then the same music stem, gain and limiter are applied. Music, room sound and effects therefore carry on under every edit, and the rest of the episode is the original mix.

Edits sit on silences or consonant closures and have 5 ms fades. The bleep is a 1 kHz tone.

## Files

- `ep01-bili.mp4` (captions), `ep01-bili.clean.mp4` (no captions), `ep01-bili.zh.srt`, `.en.srt`, `.subs.json`
- `scripts/`, `subs/` (captions of the changed scenes), `scenes/` (the six joined files), `audio/` (edited clips and mixes), `qc/`
- `covers/`: cover-frame candidates and a still of the suggested opening moment

## Version 2: opening

`scripts/opening.py` puts a 2-second opening in front of the finished cut (the bleeped line from 6:40, cropped in on the face, one large caption) so the first frame is not black. It writes `ep01-bili.v2.mp4` and the shifted captions.
