# The chase cue of Ep06 (scene 2 row 22 -> scene 3).  160 BPM, 4/4, D minor, one chord a bar: Dm Dm Bb C, 4-bar cycle.  1 bar = 1.5 s = 36 frames.
# Style and instruments: ep01/music/score.py st_fight (numpy synth, no samples).  chase(bars, first_bar) gives any run of bars, so another scene can go on where one stopped:
#   scene 2 plays bars 0-7 and cuts on the bar line; scene 3 starts with chase(n, first_bar=8) on its first frame, and may add audio/scene2.chase_tail.wav (the ring-out of bar 7) under it.
# usage: chase_music.py OUT.wav [bars] [first_bar]
import sys, os, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../ep01/music'))
import score as SC, synth as SY
SR = 48000; BPM = 160.0; BAR = 240 / BPM
def chase(bars, first_bar=0, tail=False):
    """stereo float32.  The accent (taiko, crash, brass) falls on the very first bar only; the cycle is phased by first_bar."""
    assert SY.SR == SR
    lead = first_bar % 4; hits = {'hits': [0.0]} if first_bar == 0 else {}
    x = SC.st_fight((bars + lead) * BAR, {'bpm': BPM}, hits)
    x = SY.shelf(SY.filt(x, 40.0, 16000.0), 70.0, -7.0, 1.0); x = SY.shelf(x, 2500.0, -3.0, 1.0)
    x = x[int(lead * BAR * SR):]
    return x if tail else x[:int(bars * BAR * SR)]
if __name__ == '__main__':
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 8; x = chase(n, int(sys.argv[3]) if len(sys.argv) > 3 else 0); x = x / np.abs(x).max() * 0.7
    with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
