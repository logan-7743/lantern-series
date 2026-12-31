# Episode 6: Bilibili cut

A milder version of episode 6, 724.75 s (the full cut is 725.75 s). The full cut and `ep06/scene1..8` are only read, never written. Scenes 3, 4 and 8 are the full-cut files; scenes 1, 2, 5, 6 and 7 are rebuilt. The sound uses the quieter background levels of December 30 (14:48).

## What is different

| time | scene | full cut | this cut |
|---|---|---|---|
| 0:34 | 1 | a QR-code look-alike on her phone (not a working code) | a price label, 玉米 ￥5 |
| 1:51 | 2 | "You little SHIT!", 你这个小混蛋！ | "You little THIEF!", 你这个小偷！ (new voice line) |
| 5:48 | 5 | 我有反应了。 "I'm getting AROUSED." | 我过敏了。 "I'm ALLERGIC." (new voice line) |
| 5:57 | 5 | 四个字都要说！ and the rude card | 是"高原反应"！不是"过敏"！ and the card 高原反应 / 过敏 (new voice line) |
| 6:02 | 5 | 我对你没有反应！ | 我对你不过敏！ "I'm NOT allergic to you!" (new voice line) |
| 7:50 | 6 | live chat 卧槽！白师父！！ | 天哪！白师父！！ |
| 7:55 | 6 | 龟儿子。 and its card | 小兔崽子。 "Little brats." and its card (new voice line) |
| 10:03 | 7 | "…So I call you DADDY?" | "…So I call you DAD?" (new voice line) |

Left as they are: 猴子有枪！ and the crowd lying down (2:11), the 胸毛 jokes and 胖哥's bare chest (7:29), "piece-of-junk car" (4:23), Rex's "I want something BROKEN on camera" (11:10).

## Rebuild

```
for s in 1 2 5 6 7; do venv/bin/python ep06/bili/scripts/build.py mirror $s; venv/bin/python ep06/bili/scripts/build.py sound $s; venv/bin/python ep06/bili/scripts/build.py render $s; done
venv/bin/python ep06/bili/scripts/build.py join
```

Everything that changes is in `scripts/soft_config.py`; how it works is in `ep04/bili/README.md`. New voice takes are kept in `audio/`. The chase music still runs from scene 2 into scene 3: the mirror reads the same frozen hand-off files. Renders wait while `ep02/.render.hold` exists. Costs are logged in `ep04/bili/spend.md`.

## Files

- `ep06-bili.mp4` (captions), `ep06-bili.clean.mp4` (no captions), `.zh.srt`, `.en.srt`, `.subs.json`
- `covers/`: three cover frames, `first_frame.png` and `opening_idea_2m12.png`
- `qc/`: contact sheets of the finished cut, `changes.jpg`

## Opening idea (not built)

Logan with his hands cupped round his mouth, close on his face, shouting 救命！猴子有枪！ (2:11). It is the strangest line in the episode and the best tone joke.
