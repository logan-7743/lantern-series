# Episode 8, scene 2 (红了): review

Checked on the final encoded file. Sound could not be listened to: voices were checked by transcription and pitch curve, levels by measurement.

## File
- `scene2.mp4` (captions), `scene2.clean.mp4`: 77.7 s, 1920x1080, 24 fps, h264, aac 48 kHz stereo. The script estimate was 70 s.
- 32 shots. Longest hold: the client list, 4.5 s, and it is animated.
- Full decode: 0 errors, no frozen picture of 0.5 s or more, -16.0 LUFS, peak -3.4 dBFS.
- Background check (check_scene.sh): voices -13, gaps -32, floor -39 dB; not flagged. Music at least 16.1 dB under every line.
- Cards and captions (scripts/ovl.py): no card, reading ring, call label or message bubble overlaps a visible caption. The lowest is the reading ring on 霜, which ends at y 816; captions start at y 841.
- 23 image calls, US$2.04 of the US$2.30 cap.

## Departures from the script
- Row 1: the phone is framed tightly. The drawing has Lantern badly drawn in the rice bowl, so the glasses stay outside the frame.
- Rows 3 and 5: the video call is shown full screen with a phone edge and his name, so the popcorn and the side glance can be read. "Ten gyms, sign again" goes back to the phone on the door.
- Row 6: the client list fills the screen (code), not a phone in her hand.
- Row 8: Master Bai is not in the shot. The cord of his thermos runs out of the frame.
- Row 9: the camera starts on the manager's face and tilts down to the tube.
- Row 14: an insert of the master's feet was added for the first backward step of his life.
- Row 16: "It's... for making you HARD" plays over Logan's face, not over Siyu's.
- Row 17: a new drawing of the bucket (everyday outfit; scene 1 has the hoodie).

## Weak spots
- Row 1/3: Boss Lei's shouting mouth is very wide, a big jump from his closed smile.
- Row 7: Siyu's open mouth is wider than her closed one; a slightly paler patch of skin shows round it on a frame-by-frame look.
- Row 11: her pointing finger does not come down when she closes her mouth; only the mouth changes.
- Row 14: the tube in Logan's outstretched hand, and the tip in the close-up, are plain white. The label would be under his fingers.
- Row 16: the card is 14 percent smaller than the other cards, to stay off his face, and it nearly touches his hair.
- Row 18, last insert: her little finger is hidden behind the others, so the hand shows a thumb and three fingers.
- Row 18: the lower part of the phone screen is darkened so the white captions can be read on it; the clean version has that shade too.
- Logan's irises were drawn brown and are tinted grey-blue in code. In the wide shot of row 14 they are too small to tint.

## Lines to listen to
- 10a "壮……阳……霜": three separate syllables; the transcriber heard "壮阳壮".
- 03 "灯呢？十家店": recorded twice; the first take was heard as another word.
- 16 "硬": falls as it should (268 to 216 Hz), after a pause.
- Bilibili 10a "生……发……霜": the transcriber did not recognise the separate syllables; 生 falls slightly where it should stay high.

## Bilibili version
Voices in `audio/bili/` (09, 10a, 10b, 16). `BILI` in `render.py` switches the tube label and the card; `subs.py --bili` switches the captions. Stills in `qc/bili/`. The shot timing for the alternate voices has not been fitted or rendered.
