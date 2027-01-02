# Episode 9, scene 6 (成交): review

`scene6.mp4` (captions) and `scene6.clean.mp4` (no captions). 82.6 s, 35 shots, script rows 1-17.

## Shots

| Start (s) | Shot | Line |
|---|---|---|
| 0.0 / 2.7 | the bill on the phone, seen through his glasses, corner 365 / 6; everybody looks at it | none (caption of the notice) |
| 4.2 / 7.7 | his raised finger; 丝雨, card 陪 / 赔 | 陪……三百万？她要陪谁？/ 是“赔”。赔钱。 |
| 11.2 / 12.4 / 16.5 | 老板 is calling; the call; the cleaver | Evening, kid. … So easy to knock down. |
| 18.7 / 22.3 | he listens; 铁妈 pours tea for the phone, then her face | Sunday she loses. … my new parking lot. |
| 25.0 / 27.1 / 28.7 | Logan; the phone; his left hand on the board | You said you'd do NOTHING. / I didn't do a thing. … |
| 32.1 / 33.3 / 34.8 | her hand takes the phone; 丝雨, then closer | Rex. Here's what I'm gonna do for you. |
| 38.2 / 39.5 | Logan; 白师父 | none |
| 40.8 / 43.7 / 46.1 | she writes; the paper; her face | She wins: no three million. And the GFC signs Lantern. Live, on air. |
| 48.3 / 50.7 / 52.1 | the phone; she looks at Logan; Logan | And when she loses? Sweetheart? |
| 53.1 / 56.3 | his glasses on the board, up to his bare face; the paper | ……灯，给他。 |
| 58.2 / 61.0 / 65.0 / 67.2 | the phone; his blank face; the paper's last line; him again | Fine. … One wrong word, and it's off. / …One WORD? |
| 69.2 / 71.0 / 72.1 | she hangs up, card 成交; 通话结束; her hand in the tofu water | 成交。 |
| 74.3 / 77.3 / 80.8 | Logan; 铁兰 throws his gloves; they lie in front of him | ……我一天错四十个。/ 那，再挨四十下。 |

## 丝雨's English voice

Compared by measurement against seven of her Chinese lines (235 Hz). Timbre distance: 1.0 = as far apart as her own Chinese lines are from each other.

| Voice | Pitch | Semitones | Timbre distance |
|---|---|---|---|
| **A, used: her own Chinese voice reading English** | 229 Hz | -0.5 | 0.46 |
| B, kept: Xiaoyu Multilingual, pitch +6% | 239 Hz | +0.3 | 0.99 |
| Xiaoyu Multilingual as in the cast list | 222 Hz | -1.0 | 1.17 |
| Xiaochen Multilingual | 219 Hz | -1.2 | 1.33 |
| Xiaochen HD | 229 Hz | -0.5 | 1.71 |
| Xiaoxiao Multilingual | 195 Hz | -3.2 | 1.92 |
| control: 铁兰's voice | 211 Hz | -1.9 | 1.97 |

To hear: `audio/owner_compare/` has A and B for both lines, plus one Chinese line (REF_03) to hold them against. A has a light Chinese accent: one of two transcribers wrote "Racks" for "Rex". B is the safer English and the less similar voice. To switch: copy 08b and 09b over 08 and 09 in `scripts/lines.src.json`, then tts, prep_audio, subs, audio and render again (the timing changes).

(The table was measured with line 09 one step faster than the final take; at the final speed the pair measured 0.47.)

## Departures from the script

- 82.6 s against about 68 s: Rex's pauses, the cards' reading time, and added looks.
- Added shots: the group round the phone, the ringing screen, 通话结束, the gloves on the counter.
- The notice has a caption with a translation.
- The writing on the paper is already there when we see it; she is not seen making the strokes.
- He lays the glasses down with his right hand, reaching down. His raised finger in row 2 is also the right hand: upper arm down, elbow low, the fingertip just over the shoulder line.

## Weak spots

- The belt in row 3 looks like a drum with a plate; the model bent it.
- In the 成交 shot she holds the phone in the other hand than before.
- The gloves are one cut-out: they fly for half a second as a stiff shape, and on the counter they are the same picture pressed flat.
- Open mouths are one patch per face, so speech is open or closed only.
- The shake of her hand in the water is rings on the surface and a sound; the hand itself does not move.
- The camera tightens a lot on single drawings (铁妈's cup, the glasses): slightly soft.
- Captions cover the fingertips in the hand shot and the phone in her close-up.
- The gold barrel was painted in by code in row 2 (the model left it out) and painted over at 18.7 and 25.0 s (the model put it on the wrong side).

## Sound

- Background check passes: voices -16, gaps -58, floor -90. No wind or hiss. Nothing plays under Rex: no music, no room, only the phone filter.
- Music only in rows 2-3 and 16-17, at least 18.5 dB under every line.
- Loudest 0.1 s: voices -9.4 dBFS (Rex, 50.4 s), effects -23.8 dBFS (the ring, 11.5 s).
- -16.2 LUFS, peak -2.3 dBFS in the encoded file. Both files decode with 0 errors. freezedetect finds nothing still for 1.5 s.
- `card_overlap.py`: 0 overlaps. Card 陪 / 赔 is up 2.65 s, 成交 4.4 s.

Nobody has listened to this; lines were checked by transcription and pitch only. Listen to:

1. 33.8 and 41.1 s, her two English lines: the same woman as at 8.1 s? "Rex" clear enough?
2. 48.6 s, Rex's "Sweetheart?": calm enough?
3. 78.3 s, 挨 (ái): transcribers wrote a word with the same sound.
4. 4.5 s, 陪 against 赔: the same sound, so the joke rests on caption and card.
5. 11.2 s, the ring, the loudest effect.

## Images

Logged in `gen/spend.log`: 20 calls, US$1.46. One more call timed out and was sent again; if it was billed, US$1.53. Cap US$1.60. One drawing rejected: Logan's right arm over his shoulder (`gen/rejected/`).
