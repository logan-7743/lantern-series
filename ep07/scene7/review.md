# Episode 7, scene 7 (打断了): review

`scene7.mp4` / `scene7.clean.mp4`: 94.3 s, 1920x1080, 24 fps, 34 shots. Both decode end to end with 0 errors; freezedetect (-60 dB, 0.5 s) finds nothing.

## Departures from the script
- 94 s against the 78 s estimate: the 打断 tick, the tips sum and 丝雨's line are held long enough to read.
- Rex is cut inside the word "you" (the voice take says "for you, my friend"); his captions break off too (做什——).
- Wall comments are mine: 谁的电话？/ 开免提！/ 挂了？？/ 打断了！！！/ 他挂了老板的电话！
- Extra shots: 陆野's face hardening under Rex's last words; 丝雨 already waiting while he works out he has no contract.
- The tips insert is broken once by a cut to 丝雨 speaking.
- The shared 打断 card is laid 310 px further right than its default place, off his face. The 破防 card sits on Logan's chest, after the caption has gone.
- 灯 is voiced as a one-word question: with a comma the voice swallowed it.
- Logan's right elbow leaves the rib three times: the handshake, the guard (row 15), and flat on his back with arms out (row 18).

## Second pass (after the coordinator's review)
- Row 18: new overhead drawing (`gen/logan_floor.png`): whole body on the canvas, rope, corner post, light glows. Turned a quarter turn by code, not mirrored; the canvas is continued at both ends to fill 16:9, and the camera rises slowly. `gen/logan_flat.png` is no longer used.
- Row 17: half of the grey taken out by code, on face, ears and neck alike.
- The landing thud was already there: about 4 dB under 坐, almost all of it below 150 Hz, so it is faint on phone speakers. Unchanged.

## Tips
54,400 - 27,200 = 27,200 = 13,600 (陆野) + 13,600 (us); 13,600 - 13,600 (debt) = 0. The full sum stays 2.35 s after the last row lands; the second insert is 5.5 s.

## Sound (measured, not listened to)
- Background check (check_scene.sh): voices -13, gaps -46, floor -47 dB. Passed.
- -15.9 LUFS, peak -3.5 dBFS. Music at least 16.5 dB under every line; none in rows 1-4 and 14-18.
- "Hiss reads as wind": `breathe` x0.30 and `whoosh` x0.60 before the final mix. Three single breaths, no panting.
- Transcription of the final file matches the script except: 灯 heard as 当 (line 10), 坐 heard as 做 (lines 17, 18, same sound), Rex's "I said" heard as "I should" and his last "you" not heard (it is cut there).

## Weak spots
- In the last shot Logan lies across the frame, so his face is small and sideways.
- 陆野's row 7 is a small face looking down; the mouth barely shows.
- Captions cross the handshake and 白师父's beard.
- 白师父's topknot is cut by the top edge (the chopstick is whole). Hair is cropped in several close-ups.
- No blood smear on the small background Logan in the packing shot (row 14).
- Some frames show no wall text behind Logan although the stream is still live.

## Lines to listen to
02 (is the cut clean?), 10 (灯), 14 (破防了: quiet enough?), 18 (坐).

## Images
25 calls, medium quality, US$2.01 of the 2.30 cap (`gen/spend.log`).

## Bilibili
`--bili` in `scripts/render.py` takes the blood away. Stills of every row it changes are in `qc/bili/`. No alternate voice lines in this scene.
