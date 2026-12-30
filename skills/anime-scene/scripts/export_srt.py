#!/usr/bin/env python3
"""Join per-scene captions into whole-episode files: .srt (Chinese, English) and one .subs.json.

    python3 export_srt.py episode.mp4 scene1/scene1.mp4 scene2/scene2.mp4 ...

Give the same scene videos, in the same order, as join_scenes.sh. Each needs its
sceneN.subs.json beside it. Offsets come from the real length of each video, and
the script stops if the scenes do not add up to the episode.
Writes episode.zh.srt, episode.en.srt and episode.subs.json next to the episode. The JSON
keeps every field of the scene captions (speaker, pinyin, word list), timed from the
start of the episode, plus the name of the video it was timed against.
"""
import json, subprocess, sys
from pathlib import Path


def length(p):
    return float(subprocess.check_output(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))


def stamp(t):
    ms = round(t * 1000)
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


def clean(text):
    text = ' '.join(text.split())
    # Lines spoken in English are stored inside one pair of quotes; drop that pair.
    if len(text) > 1 and text[0] == text[-1] == '"' and text.count('"') == 2:
        text = text[1:-1]
    return text


def main():
    episode, scenes = Path(sys.argv[1]), [Path(a) for a in sys.argv[2:]]
    cues, targets, starts, offset = [], [], [], 0.0
    for n, scene in enumerate(scenes, 1):
        data = json.loads(scene.with_suffix('.subs.json').read_text())
        starts.append({'scene': n, 'start': round(offset, 3)})
        targets += [t for t in data.get('targets', []) if t not in targets]
        for c in data['cues']:
            c['scene'] = n
            cues.append((offset + c['start'], offset + c['end'], c))
        offset += length(scene)
    total = length(episode)
    if abs(total - offset) > 0.25:
        sys.exit(f'scenes add up to {offset:.2f} s but the episode is {total:.2f} s: wrong scene files?')
    cues.sort(key=lambda x: x[0])
    merged = [{**c, 'i': i, 'start': round(s, 3), 'end': round(min(e, total), 3)} for i, (s, e, c) in enumerate(cues)]
    out = episode.with_suffix('.subs.json')
    out.write_text(json.dumps({'id': episode.stem, 'video': episode.name, 'duration': round(total, 3),
                               'scenes': starts, 'targets': targets, 'cues': merged}, ensure_ascii=False, indent=1) + '\n')
    for lang in ('zh', 'en'):
        rows = [(s, min(e, total), clean(c.get(lang) or '')) for s, e, c in cues]
        rows = [r for r in rows if r[2]]
        # Captions never overlap: end each one where the next begins.
        rows = [(s, min(e, rows[i + 1][0]) if i + 1 < len(rows) else e, t) for i, (s, e, t) in enumerate(rows)]
        bad = [r for r in rows if r[1] <= r[0]]
        if bad:
            sys.exit(f'caption with no length: {bad}')
        out = episode.with_suffix(f'.{lang}.srt')
        out.write_text('\n'.join(f'{i}\n{stamp(s)} --> {stamp(e)}\n{t}\n' for i, (s, e, t) in enumerate(rows, 1)))
        short = sum(e - s < 0.5 for s, e, _ in rows)
        print(f'{out}: {len(rows)} captions, {short} under 0.5 s, last ends {stamp(rows[-1][1])}, scenes-episode {offset - total:+.3f} s')


main()
