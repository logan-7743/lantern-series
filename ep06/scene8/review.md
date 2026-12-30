# Episode 6, scene 8: 星期天 (closing tag), build review

- `scene8.mp4`: captions, 1920x1080, 24 fps, 81.0 s: story 70.7 s, then black, gold words and title 10.3 s (script estimate about 53 s)
- `scene8.clean.mp4`: same, no captions. `scene8.subs.json`: 13 cues
- `audio/scene8.wav` (mix), `audio/scene8.sfx_dialogue.wav` (music-free stem), `audio/scene8.music.wav`
- `scene8.v1.mp4`, `scene8.v1.clean.mp4`: the first version, before the two fixes below
- `gen/` drawings and patches, `scripts/`, `prompts/`, `qc/fin_*.jpg` (contact sheets of the final file)

I cannot hear. Every audio statement comes from transcription, pitch tracking and level meters.

## Version 2: two fixes
- Captions over white phone screens. The chat phones (52.6 to 56.7 and 63.0 to 66.4) are smaller and end above the captions. In the fare shot (39.2 to 43.5) the picture below the 预订 button falls into the dark; the button, price and countdown are untouched. The clean file has the same dark lower part in that shot.
- 无座 at 11 s: new take of the whole line, same voice and rate, with a 60 ms pause before the word. 无 now rises (measured 210 to 232 Hz; it fell from 292 to 186 Hz before). 13 takes tried. The old one is `audio/02.v1.mp3`.

## Shots
| time | shot |
|---|---|
| 0.0 | The carriage. Card 星期天 · 夜里 |
| 3.2 | The attendant's trolley stopped in front of the old man, then the horse stance head-on. Card 马步 |
| 8.3 | 丝雨 and her phone: ¥1,035 in, ¥1,035 out. Card 打赏. Then his view: 2 → 3 people eating, 3 → 2 days of money |
| 16.5 | The spies in the sleeper; Rex on the phone; 瘦哥 writes; 通话结束 |
| 29.6 | 陆野 in the dark gym; Rex's message; he does not move and the screen times out |
| 39.2 | The fare, $900, 00:04:12; Mom's message; 预测：？？？ |
| 43.5 | 丝雨 with one eye open, the old man, his own reflection, his thumb on 预订 |
| 49.3 | The thumb comes off. "Not tonight, Mom." Typed and sent |
| 56.7 | 3, 2, 1, 0, refresh, $900 turns over to $1,480 |
| 63.0 | "Is the coach a horse?" |
| 66.4 | Phone away; 丝雨's last line, eyes shut; black at 70.7 |
| 71.3 | Gold words (two pages), 未完待续…… 第7集：《踢馆》 |

## Departures
- Longer than the estimate: story 70.7 s. The time went to phone screens that have to be read.
- Rex says "is not sparring" (script: "isn't"). The voice's "isn't sparring" was transcribed as "is inspiring".
- "Mom", as in scene 4 (script: "Mum").
- The trolley stops short of his shins. Steering round him is not shown; she is seen walking away behind him.
- Gold words take two pages: 60 words do not fit on one.
- Added: Chinese captions for Mom's English messages, small English glosses on phones and HUD, Zs for the snore, struck-through $900 with "offer ended", 陆野's screen timing out.
- The countdown jumps between shots: 4:08, 0:47, 0:03.

## Weak spots
- 3.2 and 5.2: the attendant changes from a pillbox hat and bun to a peaked cap and ponytail.
- 39.2: his bent knee and shoe are in view, as if seated; he is standing in the other shots.
- 44.9: the old man's close-up is a crop of the 5.2 drawing, so a little soft.
- 68.3: 丝雨's smile is very faint.
- 22.4: captions cover most of the clipboard, so the writing is hard to see.
- Slap prints (they read slightly as stripes), the gold module on the glasses and 瘦哥's red line are code repairs.
- 29.6 to 39.2 is very dark and nearly silent, by design.

## Checks
- freezedetect (n=0.001 and 0.0003, 1 s) on scene8.mp4: no holds in the story; only the gold-word pages and the title.
- scene8.mp4 decodes with 0 errors. scene8.clean.mp4 decodes with 0 errors after its final remux.
- -16.4 LUFS, peak -2.8 dBFS, music at least 16 dB under every line.
- All 5 lines cut from the final file transcribe as scripted, except same-sound words (打赏 as 搭上, 师父 as 师傅) and "Lu Ye" as "Luye".
- No capitals in the text sent to the voice.
- One frame per story shot from the final file viewed at about full size, plus the second gold-word page and the title; the rest on contact sheets.

- Version 2 re-checks: both files decode with 0 errors; freezedetect at n=0.001 again finds only the gold-word pages and title; loudness is unchanged; the 打赏 line was transcribed and pitch-tracked again from the final file. The other four lines are the same recordings, transcribed from version 1. The three phone shots and the 无座 shot were viewed at about full size.

## Listen to
- 11 s, 无座: the new take. The rise is real but gentle, and the tiny pause before it is new.
- 20 to 28 s, Rex through the phone filter, especially 陆野 inside the English.
- The synthesized snore, trolley and piano.

Images: 15 calls, US$1.247 of 1.50.
