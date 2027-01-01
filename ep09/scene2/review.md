# Episode 9, scene 2: review

`scene2.mp4` 56.6 s, 1920x1080, 24 fps, AAC 48 kHz stereo (same format as ep08 scene 8). `scene2.clean.mp4` has no captions.
Shared drawings for scenes 4 and 7: `gen/shared/` K1-K4 (fight kit) and P1-P4 (shop clothes), plus `P0_guard`. Both markers, `READY_K` and `READY_P`, are written.

## Shots (26)
| Row | Time | Drawing |
|---|---|---|
| 1 | 0.0 | mill, date card |
| 2 | 2.9 | hang, card 拳 |
| 3-6 | 6.0 / 9.1 / 12.0 / 15.1 | P0 guard, then P1 jab, P2 uppercut, P3 dip, P4 overhand; one held layout |
| 7 | 19.9 | rib |
| 8 | 22.9 | P0 closer, then try |
| 9 | 25.7 | try, bop, card 水饺/睡觉 |
| 10 | 31.3 | water, slap (two taps), quilt, card 杯子/被子 |
| 11 | 38.4 | mama, card 直接 |
| 12 | 41.8 | warrior, two framings |
| 13 | 45.7 | window, card 上场/上床 |
| 14 | 48.8 | P1, P3, P4 cropped, then down |
| 15 | 53.1 | two; one brow at 55.3 |

## Spend
29 finished image calls, US$2.606 logged of the 2.75 cap (rejects and patches included). One more request timed out on our side and was retried; if the service billed it, add about $0.07 (about $2.68, still under). No calls left in practice.

## Checks
- Background: voices -14, gaps -51, floor -52 dB, exit 0. Hum 39 dB under the voices.
- Loudest 0.1 s: voices -11.0 dB (丝雨, 45.9 s); effects -17.2 (uppercut), -17.3 (combo thud), -17.4 (overhand), taps -22.9.
- -15.9 LUFS, peak -3.6 dBFS. Music at least 18.5 dB under every line.
- Both videos decode with 0 errors. freezedetect: nothing still for 0.5 s or longer.
- Cards against captions: 0 overlaps. Shortest card 2.6 s.
- Stance and arm, all K and P drawings: left foot in front; left jab, right uppercut, dip with both hands home, right overhand.
- Voices: transcription matches the script except homophones (拳 as 全, 三声 as 三生). Pitch: 睡 and 觉 both fall, 被 falls, 床 rises, 场 dips then rises.

## Departures
- 56.6 s, not about 68: lines and holds came out shorter; nothing was cut.
- Row 1: the image model dropped the gloves on the wall; they were put back in code from the set drawing.
- Rows 3-6: an extra guard drawing between the punches. The gold mark runs beside the arm (above her head for ˇ) so the arm stays visible.
- Row 7: the knuckle moving away is not shown.
- Row 12: cropped above the thighs, because the drawing had the wrong foot in front.
- Row 14: the shop-clothes drawings cropped so the sack is out of frame. The hits on Logan are implied, then shown from above.
- Music: light pizzicato under rows 8-12 only.

## Weak spots
- Row 14: the jab and overhand land at the frame edge; fist and target are barely seen. Those crops are enlarged about 2.6 to 3 times and a little soft.
- Yard background, tree and bulb differ between the wide set and the closer shots (bop, slap, quilt, warrior).
- The gold barrel on the glasses is not visible in most drawings.
- The thrown beans drawn in code are flatter than the painted ones; the beans in row 2 are too large.
- In row 9 her glove hides his right eye.
- Shoes have faint side stripes.

## Listen to
Nothing was heard by ear. 03 平的 (redone once), 09 睡觉, 10 被子, 12 上床 and `audio/bili/12` 上船, 13 上场, 11, 15; the tap / swish / thud in rows 3-6 and again in 14; the mill (0-3 s); the beans (17.7 s).

## Bilibili
Line 12 is in `audio/bili/` with timings and captions ("I want to get on a BOAT with you!"); still of row 13 in `qc/bili/row13.jpg`; switch `BILI` in `render.py`.
