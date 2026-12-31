# Episode 7, scene 1 (起床): review

`scene1.mp4` (captions) and `scene1.clean.mp4` (no captions). 54.7 s, 26 shots, 19 drawings. 1920x1080, 24 fps, 48 kHz stereo, the same format as `ep06/scene3/scene3.mp4`. Both files decode end to end with 0 errors, and no picture is frozen for 0.7 s or more. Every shot was looked at full size in the final file.

## Shots

| Start (s) | Shot | Line |
|---|---|---|
| 0.0 | 白师父's face, big caption beside it | 我醒了。腿没醒。 |
| 2.0 / 4.8 | aisle, wide; 刘丝雨 filming | 家人们，八十年代的功夫明星，起床了。 |
| 6.1 / 8.0 | trolley at his foot; his face | 腿收一下。/ 收不了。 |
| 11.5 / 14.7 | he rides the trolley, POV with HUD | 啤酒饮料矿泉水…… 老师父！ |
| 17.7 / 19.5 | 刘丝雨; end of the aisle | 这个会火。/ 第二课。眼镜摘了。 |
| 22.0 / 23.5 | glasses handed over; blurred POV | none |
| 25.3 / 26.2 / 27.0 | swing, hit, Logan ducks | 低头！ |
| 28.1 / 32.0 | the lump and the order card; 刘丝雨 | 我先想到“地图”…… / 错的，你记得比对的快。 |
| 35.1 / 38.2 | fist; punch-in on 硬 | 师父，教我打吧。我想硬！ |
| 39.0 / 40.7 / 44.5 | heads turn; 赢/硬 card; held fist | ……这个，我教不了。也不用赢。 |
| 45.9 / 46.7 / 48.4 | shoes and paper with the 站/战 card; his face | 站，就是战。他打。你站。 |
| 50.3 / 52.1 | the train jolts, Logan stands; title | none |

## Departures from the script

- 54.7 s, not 53. Row 9's explanation and the 1 s pause in row 15 need it. The pause keeps the 站/战 card up for 2.5 s.
- The opening caption is two huge lines beside his face, not one at the bottom, so frame 0 has the text and the face.
- An extra card shows the order 地图 → 低头, because the joke is the order.
- 也不用赢 plays over Logan's fist, still held up. 他打。你站。 is on 白师父's close-up and the jolt comes after it, so no hit covers a word.
- A punch-in on 硬.
- Red marks on Logan's cheek in the last drawing were removed in code (the notes ask for clean cheeks).
- The waking drawing is used twice (rows 1 and 4) with the eyes moved in code.

## Weak spots

- 鹰 in the milder row 13: this voice kept bending it upward. The version kept is spliced from a second take. It measures level and high (157-178 Hz, first tone), but transcription hears 听 (tīng), so the tone is right and the word is not confirmed.
- Snack packets in the trolley POV have nonsense print, mostly under the caption.
- The glasses at the handover show no gold barrel; her hand covers the arms.
- He lunges at the trolley more than he is towed by it. Feet are slightly cropped in the wide and in the duck.
- The carriage is full in some shots and has empty seats in others (his close-ups, the hit, the duck, the raised fist).
- His shouting mouth at 35-39 s came back too tall and was scaled down in code.
- 地 and 图 in the middle of a sentence are quick; the card carries the joke if the ear misses it.

## Sound

- Train bed 33.7 dB under the voices. Loudest single effect 0.4 dB below the voices. Music at least 14.0 dB under every line. -16.0 LUFS, peak -3.3 dBFS. No wind.
- Transcribed from the full mix (voice, effects and music): all 13 lines come back right. Same-sound swaps only: 师父/师傅, 站/战, and 他打 heard as 他答.
- `check_scene.sh` on the final file passes: voices -14, gaps -30, floor -40 dB. It first flagged 50.4-53.9 s (jolt into the title music), so the title music, title hit and jolt tail were turned down. Whooshes carry the 0.60 factor from the "Hiss reads as wind" rule; there are no breaths in this scene.

Nobody has listened to this. Listen to:

- 低头 at 25.6 s: 低 125-134 Hz, nearly level (dī). First take was too low; this one is raised 4% and slowed.
- 地图 / 低头 at 28.0 s: 地 falls 162 to 135 Hz, 图 rises, 低 level at 181-190 Hz.
- 硬 at 38.4 s: 158, 202, 98 Hz. It falls to the end, after a small lift at the start.
- 站 / 战 at 45.9 s and `audio/bili/13.mp3`.

## Milder Bilibili version

- `BILI = True` in `scripts/render.py` (or `BILI=1` in the shell) swaps the row 14 card to 赢 / 鹰. Stills in `qc/bili/`. Row 13 changes only the voice and the caption (我想鹰！), so its still looks the same as this version.
- Voices are `audio/bili/13` and `14`, with word and mouth timings in `audio/bili/lines.json`. Their lengths differ from the lines here, so the change needs those two lines swapped into the timing and `subs.py`, `audio.py` and the render run again.

## Pictures and cost

21 finished image calls, US$1.76 of the US$2.10 cap (`gen/spend.log`). Calls refused for rate limits are not in the log.
