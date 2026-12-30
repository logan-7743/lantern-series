# Episode 6, scene 7: 踢馆, build review

- `scene7.mp4`: captions, 1920x1080, 24 fps, 125.7 s (script estimate about 110 s)
- `scene7.clean.mp4`: same, no captions. `scene7.subs.json`: 39 cues
- `audio/scene7.wav` (mix), `audio/scene7.sfx_dialogue.wav` (music-free stem)
- `gen/table_wide.png`: the clean wide drawing of the table, for reuse
- `gen/` drawings and patches, `scripts/`, `prompts/`, `qc/fin_*.jpg` (contact sheets of the final file)

I cannot hear. Every audio statement comes from transcription, pitch tracking and level meters.

## Shots (52)
| time | row | shot |
|---|---|---|
| 0.0 | 1 | The table, wide. Card 星期天 · 傍晚. 丝雨 asks, 白师父 goes on eating |
| 6.5 | 2 | Logan: 没人敢; his view, HUD |
| 12.0 | 3 | 铁兰 tightens a wrap with her teeth; the message with 不准合作 ringed; 没写"不准打他" |
| 18.7 | 4 | 白师父 looks up; 踢馆 as a film title |
| 24.4 | 5 | Logan's HUD reads 踢 + 馆 literally; his face |
| 29.5 | 6 | The rules: three chopsticks laid down, Logan listening between them |
| 35.8 | 7 | 丝雨: 打赌; phone face down; the HUD rewrites its own note |
| 42.0 | 8 | 铁兰: 挨打; Logan gulps |
| 46.6 | 9 | The master's name; Logan touches the module; no |
| 53.2 | 10-11 | Logan leans in and asks; 白师父 is retired |
| 60.8 | 12 | 铁兰, facing the clouds, quotes Rex; 白师父's fist; the chopsticks crack |
| 66.7 | 13 | 白师父; Logan on his back (scene 3 drawing, 1.1 s); he studies Logan |
| 74.1 | 14 | Shake of the head; close |
| 78.8 | 15 | Logan types 白师傅; the chopstick stabs it; card 师父 / 师傅 |
| 85.2 | 16 | Logan asks, in English, phone in hand. 88.5, row 17: the horizon; 丝雨: don't |
| 93.3 | 18 | Hands on his right shoulder and arm, crack, white, scream, RIGHT arm up, HUD 右肩：正常 |
| 101.3 | 19 | 陆野 arrives, offers a hand; 白师父's eyebrow |
| 109.4 | 20 | 白师父 stands; grin |
| 116.0 | 21-22 | 铁兰, HUD; the last wide, hard cut |

## Departures
- About 15 s longer than the estimate: pauses, reactions, and time to read cards and HUD lines.
- Long lines carry extra commas and stops so the voice breaks them (规矩。一个回合。).
- The 免费 card shows 0.7 s in the insert and again for about 2 s on the raised arm, because the white frame interrupts it.
- 愿赌服输 has its own card. Small English glosses on the HUD, phones and labels.
- 丝雨's silent 别叫 has a caption, "(silently) Don't."
- Row 16: a Chinese caption translates the English voice.
- The head shake is camera movement and motion arcs, not a second drawing. The rule chopsticks are laid by code, with no hand.
- Several rows reuse a 白师父 drawing in a tighter framing, to stay in the image budget.

## Weak spots
- The sun is on the left in 白师父's horizon shot (88.5) and on the right elsewhere.
- 65.5: the cracked-chopstick splinters look a little like confetti.
- 101.3: the broken ring lights look folded rather than broken; 陆野's open mouth has a slight fang look.
- 121.9: 铁兰's shorts look like a skirt.
- 96.9: the arm is raised but at an angle, not straight up.
- 49.6: the gold module is hidden by his fingertip.
- The bowl still steams in some shots although row 14 says it is empty.
- Single-face close-ups come from half-width drawings, so they are softer than the wides.

## Checks
- Both files decode with 0 errors. freezedetect (n=0.001 and 0.003, 1 s): no holds, so nothing over 1.5 s.
- -16.1 LUFS, peak -3.0 dBFS, music at least 14.7 dB under every line.
- All 22 lines cut from the final file transcribe as scripted, except same-sound or number forms: 师父 as 师傅, 就试用 as 就是用, 一万三千六 as 13000六. One clipped cut of row 4 came back as a stuttered 踢; four other cuts of it read 叫踢馆.
- Pitch of the voice files: 敢 low and dipping, 踢 high and level, 馆 low, 师父 and 师傅 the same contour.
- 226 frames of the final file on contact sheets, one frame of every shot at half size, four at full size (28.6, 77.7, 86.6, 108.5).
- First render had captions over mouths at 28, 72, 77 and 85 s and a card touching a face at 82 s. Fixed by moving the camera, then rendered again.

## Version 2: the eyebrow
- 108.1 to 109.4: the raised eyebrow is now its own drawing (`gen/brow_raised.png`, a masked edit of `gen/brow.png`; `scripts/brow_edit.py`), hard cuts between the two states. It replaces a cut-out with a rough edge. Clean on the first try.
- Everything else, the timing and the audio are unchanged. The earlier version is `scene7.v1.mp4` and `scene7.v1.clean.mp4`.
- Checked: both files decode with 0 errors, no holds of 1 s, -16.1 LUFS, peak -3.0 dBFS. Audio is identical to version 1. A frame-by-frame comparison with version 1 differs clearly only on the 8 raised-brow frames. Both brow states viewed at full size in the final file (108.40, 108.56).
- The transcription and contact-sheet checks above were made on version 1.

Images: 30 calls, US$2.408 of 2.60 (the eyebrow: 1 call, US$0.071).
