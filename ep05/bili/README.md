# Episode 5: Bilibili cut

A milder version of episode 5, 410.38 s (the full cut is 411.33 s). The full cut and `ep05/scene1..5` are only read, never written. Scene 2 is the full-cut file; scenes 1, 3, 4 and 5 are rebuilt.

## What is different

| time | scene | full cut | this cut |
|---|---|---|---|
| 1:14 | 1 | "Son of a bitch!", 他妈的！ | bleep over the last word; 疼死我了！ / "Son of a [beep]!" |
| 3:19 | 3 | the mother: 怎么又是这个变态！ | 怎么又是这个怪叔叔！ "THIS weird uncle again?!" (new voice line) |
| 3:52 | 3 | 拉四十次 cuts to the panda's back, a green lump and a plop | stays on the keeper's face, no lump, no plop; "craps" is now "poops", here and at 3:57 |
| 4:17 | 4 | 拉肚子 card "to have diarrhoea", caption "as in the runs" | "an upset stomach", also on the end card |
| 5:00 | 4 | 一动……就出来了。 | 我肚子疼。 "My stomach hurts." (new voice line, both halves) |
| 6:01 | 5 | 我干！ carded as the F-word | 我肝！ "I LIVER!" (new voice line) |
| 6:04 | 5 | “干”是脏话, card 敢 / 干 / 脏话 | “肝”是猪肝, card 敢 / 肝 / 猪肝 (new voice line) |

The script's swap list had 我赶 for 我干. 赶 and 敢 are both gǎn, third tone, so there would have been no mistake to correct; 肝 is gān, first tone.

Left as they are: "KISS your ass" / 亲你的屁股 and its card (5:51), 我要拉 (4:10), the 胸毛 jokes, the 滚 card "get lost! (rude)" (3:44) and 快滚 "Get lost. Fast." (5:04).

## Rebuild

```
for s in 1 3 4 5; do venv/bin/python ep05/bili/scripts/build.py mirror $s; venv/bin/python ep05/bili/scripts/build.py sound $s; venv/bin/python ep05/bili/scripts/build.py render $s; done
venv/bin/python ep05/bili/scripts/build.py join
```

Everything that changes is in `scripts/soft_config.py`; how it works is in `ep04/bili/README.md`. New voice takes are kept in `audio/`. Costs are logged in `ep04/bili/spend.md`.

## Files

- `ep05-bili.mp4` (captions), `ep05-bili.clean.mp4` (no captions), `.zh.srt`, `.en.srt`, `.subs.json`
- `covers/`: three cover frames, `first_frame.png` and `opening_idea_3m04.png`
- `qc/`: contact sheets of the finished cut, `changes.jpg`

## Opening (v2)

`ep05-bili.v2.mp4` puts a 2.3-second opening in front: Logan waving, 你好！我想摸你的胸毛！, with one large caption, because the first frame of the plain cut is nearly black. Settings are in `opening.json`; build it with `skills/anime-scene/scripts/add_opening.py ep05/bili/opening.json`. The `.v2` captions are shifted to match.
