"""Build the A/B reels. 1 beep = CURRENT, 2 beeps = RECOMMENDED (3 beeps = alternative). usage: reel.py"""
import subprocess, os, json
LAB = os.path.dirname(os.path.abspath(__file__)) + '/../'; A = LAB + 'audio/'; TMP = LAB + 'audio/_tmp/'; os.makedirs(TMP, exist_ok=True)
MAIN = {  # character -> [(line, current take, recommended take)]
 'logan': [('037', '0current', 'r2b_brian_tight_punch'), ('040', '0current', 'r3a_brian_zi5_tight'), ('026', '0current', 'r2a_brian_le4_tight_drained'), ('032c', '0current', 'r3a_brian_le4_tight')],
 'siyu': [('041', '0current', 'r2a_xiaochen_tight'), ('058c', '0current', 'r2a_xiaochen_tight_drop2nd'), ('055', '0current', 'r2b_xiaochen_live_SBexact0_tail0_lead0'), ('045a', '0current', 'r3a_xiaoxiao_whispering_tight')],
 'lei': [('049', '0current', 'r2a_yunjian_mixed_tight'), ('090', '0current', 'r2b_yunjian_laugh2_then_1.2'), ('080', '0current', 'r2a_yunjian_angry2_tight')],
 'biao': [('058b', '0current', 'r2b_yunfeng_ma')],
 'shou': [('031b', '0current', 'r2a_yunxiaoML')],
 'pang': [('031a', '0current', 'r2_t0.6_take1')],
}
ALTS = [  # (who, line, take) played with 3 beeps, after the main reel
 ('logan', '037', 'r2c_andrew_tight_punch'), ('logan', '040', 'r3b_brian_zi3_tight'), ('logan', '032c', 'r2b_brian_dong2_le5'),
 ('siyu', '055', 'r2f_xiaoyuML_plain'), ('siyu', '055', '5xiaoxiaoFlash_excited'), ('siyu', '041', '4xiaochenHD_ph'),
 ('biao', '058b', 'r2d_yunxi_embarrassed_low'), ('biao', '058b', 'r2e_yunfengFlash_take2'), ('biao', '058b', '5yunhanFlash_curious'),
 ('shou', '031b', 'r2c_yunjie'), ('shou', '031b', 'r2b_yunyiML'), ('lei', '090', '1yunjian_cheerful2'), ('pang', '031a', '3yunhanFlash_curious'),
]
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def tone(n, f):  # n short beeps
    p = TMP + f'beep{n}.wav'
    run('-f', 'lavfi', '-i', f"sine=frequency={f}:duration={0.12 * n + 0.08 * (n - 1)}", '-af', f"volume=3,aeval='val(0)*lt(mod(t,0.2),0.12)',apad=pad_dur=0.25,adelay=250", '-ar', '24000', '-ac', '1', p); return p
def clip(name):   # trim leading/trailing silence so the A/B is about delivery, then pad
    p = TMP + name + '.wav'
    run('-i', A + name + '.mp3', '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,apad=pad_dur=0.45', '-ar', '24000', '-ac', '1', p); return p
def cat(parts, out):
    lst = TMP + 'list.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    run('-f', 'concat', '-safe', '0', '-i', lst, '-c:a', 'libmp3lame', '-b:a', '96k', out)
B1, B2, B3 = tone(1, 660), tone(2, 880), tone(3, 990)
gap = TMP + 'gap.wav'; run('-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.7', gap)
allp = []; order = []
for who, items in MAIN.items():
    parts = []
    for line, c, r in items:
        parts += [B1, clip(f'{line}_{who}__{c}'), B2, clip(f'{line}_{who}__{r}'), gap]; order.append((who, line, c, r))
    cat(parts, LAB + f'compare_{who}.mp3'); allp += parts
cat(allp, LAB + 'compare.mp3')
ap = []
for who, line, t in ALTS: ap += [B3, clip(f'{line}_{who}__{t}')]
cat(ap, LAB + 'compare_alts.mp3')
json.dump(dict(main=order, alts=ALTS), open(LAB + 'reel_order.json', 'w'), ensure_ascii=False, indent=1)
for f in ['compare.mp3', 'compare_alts.mp3']:
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', LAB + f], capture_output=True, text=True).stdout.strip(); print(f, d)
