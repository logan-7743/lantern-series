# Episode 2: Bilibili cut

A milder version of episode 2. The full cut (`ep02/ep02-part1.mp4`) and `ep02/scene1..3` are only read, never written. All three scenes are rebuilt with their own code on a shortened timeline, so music, effects and mouth shapes fit the new length.

## What is different (times in this cut)

| time here | full cut | what changed |
|---|---|---|
| 0:05 | 0:05 | censor bleep over the last word of "Son of a ..."; 真是[哔——]！ / "Son of a [BLEEP]." |
| 0:16 | 0:16 | the stall's QR payment sign is a plain drawn sign: 鲜肉包子, a bun, 3元 |
| 0:45 | 0:45 | the mother only says 走了走了！; her second word, its caption and its card are gone |
| 0:58 | 0:59-1:10 | the swear word and the lesson line about it are out, with the card; 今天？！十家？！ goes straight to 他说：越快越好。 |
| 1:09 | 1:16 | the phone's scan screen (it had a QR code) is a plain "pay 3 yuan" page |
| 1:38 | 1:45-1:55 | the noodle word-order joke and its card are cut; 忘不了。 goes straight to 十家店，一天。 |
| 2:09 | 2:25 | the line starts at GFC？！; the swear word and its card are gone |
| 4:12 | 4:30 | 聪明人趁早卖。 / "The smart ones do it." (the English voice is trimmed there too); the 威胁 card stays |

Length: 298.5 s (full cut 316.9 s).

Left as they are: 被老婆打的吧 (0:20), the 胸毛 joke (0:38), "How the hell" (Rex's corridor), "more than your ass is worth" (Rex's offer), 完蛋 / "screwed" at the end. No web addresses or real platform names appear on screen.

## Opening (v2)

`ep02-bili.v2.mp4` puts a 1.9-second opening in front: Logan on the phone, 今天？！十家？！, with one large caption, because the first frame of the plain cut is a dark fade. Settings are in `opening.json`; build it with `skills/anime-scene/scripts/add_opening.py ep02/bili/opening.json`. The `.v2` captions are shifted to match.

## Rebuild

```
bash ep02/bili/scripts/build_scene.sh 1      # then 2 and 3
bash ep02/bili/scripts/join.sh               # joins and exports the captions
```

Everything that changes is in `scripts/soft_config.py`: voice edits, timeline edits, effect lines that belonged to a removed moment, drawings, captions. If a script it patches has changed upstream, the build stops and names the line. `build.py times N` prints the new timeline and `build.py render N out --preview 17.5,46.6` renders single frames.

## Files

- `ep02-bili.mp4` (captions), `ep02-bili.clean.mp4` (no captions), `ep02-bili.zh.srt`, `.en.srt`, `.subs.json`
- `scripts/`, `subs/`, `scenes/` (the three scene files), `audio/` (edited clips, scene mixes and stems), `qc/`, `covers/`
