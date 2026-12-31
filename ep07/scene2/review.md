# Episode 7, scene 2 (提款): builder's review

Files: `scene2.mp4` (captions), `scene2.clean.mp4`, `scene2.subs.json`, `audio/` (stems; `scene2.sfx_dialogue.wav` has no music), `audio/bili/13.*`, `qc/` (contact sheets `fin_*.jpg`, `qc/bili/`).

## Numbers
- 80.0 s (script estimate about 68 s), 37 shots, 1920x1080, 24 fps, h264 + aac 48 kHz stereo.
- Loudness -16.0 LUFS, peak -3.4 dBFS. Music is 16.9 dB or more under every line.
- `check_scene.sh`: voices -13, gaps -33, floor -58.
- Image calls: 22, US$1.97 (cap US$2.50).
- Final file, after the last render: 0 decode errors in both videos, no picture held still for 0.5 s or longer (freezedetect at -60 dB, caption area excluded), video 80.04 s, audio 80.07 s. Frames taken at the start, middle and end of each shot were checked on contact sheets; only a few were opened at full size.
- The first render had the button drifting out of frame, captions over two mouths and the read receipt touching the caption. All were fixed and re-rendered.

## Departures from the script
1. Row 5 is slower (rate 0%, 100 ms pause before 拳馆). At the faster rate transcription heard 全款. 馆 is forced to guan3.
2. Row 14: the late 断胳膊断腿 HUD plays over the front desk's unchanged smile, not over the form.
3. Row 4: Logan's hands are open on his hips, not fists.
4. Row 2 uses the empty gym set from `ref/`.
5. Row 16: snarl, check, snarl, then her nod with the card. Row 18: the message is shown twice with his face between, so it can be read (about 7.5 s of caption).
6. Row 15: 13 or so lights are painted; the HUD carries the 40.
7. Rows 9 to 11 have no music, for the gong and the deflation.

## Repairs made in code to the drawings
Gold painted off the wearer's left temple (logan_excuse); eyes tinted grey-blue (logan_sign); one sofa man in ring_wide came out as 白师父 and was turned into a dark-haired stranger; shoe marks removed; a brown spot on a glove removed; hair of some members darkened; the wind tuft trimmed.

## Weak spots
- Nobody has listened to any voice.
- The two sofa men do not match closely between the row 7 insert, the ring wide and the blurred background of row 17.
- Her open mouth is a wide smile; the closed smile is the same on every drawing, but speaking lines alternate two mouths only.
- Row 9 has darker, warmer light than the rest of the gym on purpose; the cut is strong.
- Row 6 to 7: 白师父 is cut by the frame edge in the nod shot.
- The signature is wiped on from left to right, not written stroke by stroke. No hand is shown.

## Lines to listen to
- Row 5: 拳馆 (transcribed correctly in the whole line and alone; a second model heard 全管, never 全款).
- Rows 4 and 5: 提款. Logan 144 to 195 Hz rising, then low; desk 243 to 363 Hz rising, then a dip.
- Rows 6 and 7: 踢馆. High and level (313 to 326 Hz, desk about 390 to 450 Hz), then low.
- Row 9: slow 白、师、父. Row 17: 打断 (125 to 107 Hz low, then 205 to 172 Hz falling).

## Milder Bilibili version
`BILI` in `render.py` (or `--bili`) changes the row 14 HUD to 受伤 = injured. Row 13 voice: `audio/bili/13.wav`, transcribed exactly. Its timing differs, so a Bilibili render needs `times.py` pointed at that file.
