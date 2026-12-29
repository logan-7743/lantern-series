"""Rank Chinese candidates against the four English HD lines of the scene: mean timbre distance to them, pitch offset from their middle (semitones), rate.
usage: rank.py name=file:syllables ..."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap_measure import row
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'audio') + '/'
EN = [row(A + f, s) for f, s in (('063.wav', 12), ('076.wav', 4), ('079.wav', 9), ('089.wav', 8))]
enf = float(np.exp(np.mean(np.log([t['f0'] for t in EN])))); enr = np.mean([t['rate'] for t in EN]); ent = np.mean([t['tilt'] for t in EN])
print('English HD lines: pitch (geometric mean) %d Hz, rate %.2f syl/s, tilt %.1f dB' % (enf, enr, ent))
for a in sys.argv[1:]:
    k, s = a.split('=', 1); f, syl = s.split(':'); t = row(f, float(syl))
    d = np.mean([np.linalg.norm(t['mfcc'] - e['mfcc']) for e in EN])
    print('%-18s dur %.2f  f0 %3d (%+.1f st)  range %4.1f st  rate %.2f  tilt %5.1f  centroid %3d  timbre to EN %.2f' % (k, t['dur'], t['f0'], 12 * np.log2(t['f0'] / enf), t['range_st'], t['rate'], t['tilt'], t['centroid'], d))
