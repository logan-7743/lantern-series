# Episode 4: Bilibili cut

A milder version of episode 4, 477.25 s (the full cut is 489.26 s). The full cut and `ep04/scene1..5` are only read, never written. Scene 4 is the full-cut file; scenes 1, 2, 3 and 5 are rebuilt.

## What is different

| time | scene | full cut | this cut |
|---|---|---|---|
| 0:00 to 1:19 | 1 | blood under Logan's nose and on his lip, dark red slap marks | faint brown trace under the nose until the tape goes on, only a small red nick on the lip, slap marks at half strength |
| 0:23 | 1 | doctor: 你有病。 and its card | 你没事吧？ "Are you all right?", card 没事 (new voice line) |
| 2:15 | 2 | 滚 = "Get out", card "get lost!" (rude) | same voice; caption "Go away", card "go away!" |
| 2:33 | 2 | 您的拳馆会着火, card and call script 着火 | 您的拳馆会有麻烦, card and script 麻烦 = trouble (new voice line) |
| 2:37 | 2 | "着火"要说慢一点 | "麻烦"要说慢一点 (new voice line) |
| 3:59 | 3 | two Episode 3 stills on the phone | the Episode 3 soft-cut versions of the same stills |
| 4:16 | 3 | Logan throwing up into the bucket, with a splash | the owner's face, looking at the sky; quieter, no splash |
| 6:35 | 5 | the 安全…… list joke (rows 5 to 7) | cut; her correction goes straight to 它真的能用吗？ |
| 7:47 | 5 | end card words 有病, 着火, 滚 "get lost" | 没事, 麻烦, 滚 "go away; to roll" |

Left as they are: 打屁股 / "SPANK" (0:31), the live comments 老外死了吗？ and 死了记得发视频。 (0:53), 滚出去 (2:22), the drinking (from 3:20), Logan bent over the bucket from the side (4:21), the small healing cut on his lip in scenes 2 to 5.

## Rebuild

```
for s in 1 2 3 5; do venv/bin/python ep04/bili/scripts/build.py mirror $s; venv/bin/python ep04/bili/scripts/build.py sound $s; venv/bin/python ep04/bili/scripts/build.py render $s; done
venv/bin/python ep04/bili/scripts/build.py join
```

Everything that changes is in `scripts/soft_config.py`. Each changed scene is rebuilt by its own scripts in a throw-away folder with patched copies; if a line it patches has changed upstream, the build stops and names it. New voice takes are kept in `audio/`, so a rebuild makes no paid or online calls. `BILI_TMP` sets the throw-away folder. `scripts/soften.py` recolours the drawings.

## Files

- `ep04-bili.mp4` (captions), `ep04-bili.clean.mp4` (no captions), `.zh.srt`, `.en.srt`, `.subs.json`
- `covers/`: three cover frames, and `opening_idea_0m32.png`
- `qc/`: contact sheets of the finished cut, `changes.jpg`
- `spend.md`: shared cost log for the soft cuts of episodes 4, 5 and 6

## Opening (v2)

`ep04-bili.v2.mp4` puts a 2.4-second opening in front of this cut: Logan backed against the wall, close on his face, shouting 丝雨！她要打我的屁股！, with one large caption. The first frame of the plain cut is a fade from black, which gives a viewer nothing. Settings are in `opening.json`; all later times move by 2.417 s, and the captions have their own `.v2` files.

```
venv/bin/python skills/anime-scene/scripts/add_opening.py ep04/bili/opening.json --still sheet.jpg   # look first
venv/bin/python skills/anime-scene/scripts/add_opening.py ep04/bili/opening.json
```
