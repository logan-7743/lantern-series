# ------------------------------------------------------------------ Ep08 scene 2 shots.  Cameras: (centre x, centre y, zoom) in source px, start -> end
C = {
 'phone': ((590, 392, 1.56), (590, 390, 1.66)), 'si2': ((580, 385, 1.36), (570, 375, 1.46)), 'lei3': ((508, 300, 1.0), (508, 290, 1.08)), 'lei3b': ((600, 400, 1.52), (590, 396, 1.60)), 'si4': ((570, 340, 1.60), (565, 332, 1.68)), 'lei5': ((536, 296, 1.07), (546, 290, 1.12)),
 'joy': ((880, 420, 1.14), (920, 400, 1.27)), 'sun8': ((768, 440, 1.02), (768, 420, 1.12)), 'door9': ((900, 470, 1.20), (980, 460, 1.30)), 'offer': ((508, 290, 1.0), (490, 470, 1.04)), 'tube': ((508, 345, 1.03), (508, 338, 1.09)), 'sun10': ((768, 440, 1.02), (780, 425, 1.12)),
 'tell': ((768, 440, 1.06), (768, 430, 1.10)), 'paper': ((508, 400, 1.02), (508, 380, 1.14)), 'shut': ((768, 430, 1.10), (768, 415, 1.18)), 'cream': ((768, 440, 1.02), (768, 420, 1.13)), 'write': ((508, 390, 1.02), (508, 375, 1.13)), 'two': ((768, 466, 1.0), (752, 456, 1.05)),
 'alarm': ((508, 298, 1.0), (500, 284, 1.08)), 'foot': ((508, 380, 1.02), (490, 380, 1.10)), 'warm': ((508, 298, 1.0), (500, 294, 1.10)), 'whis': ((768, 440, 1.02), (790, 430, 1.13)), 'warm16': ((500, 296, 1.12), (495, 296, 1.18)), 'horror': ((457, 264, 1.12), (449, 262, 1.17)),
 'bucket': ((768, 378, 1.42), (768, 370, 1.50)), 'leave': ((768, 500, 1.0), (790, 490, 1.07)), 'edge': ((768, 480, 1.0), (790, 480, 1.06)), 'read': ((508, 390, 1.02), (508, 380, 1.12)), 'down': ((508, 306, 1.0), (520, 312, 1.10))}
OPEN = {'phone_lei': 'phone_lei_open', 'lei_a': 'lei_a_open', 'lei_b': 'lei_b_open', 'si_arms': 'si_arms_open', 'si_joy': 'si_joy_open', 'logan_mirror': 'logan_mirror_open', 'mgr_door': 'mgr_door_open', 'mgr_a': 'mgr_a_open', 'mgr_b': 'mgr_b_open', 'logan_tube': 'logan_tube_open', 'si_tell': 'si_tell_open', 'logan_cream': 'logan_cream_open', 'master_two': 'master_two_open', 'face_a': 'face_a_open', 'whisper': 'whisper_open'}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prints.py')).read())            # every word printed on a drawn thing, with the measured corners
for _k, _p in OPEN.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)

def sway(t):
    """a hand-held camera: every shot drifts a little, always."""
    return 0.16 * math.sin(2 * math.pi * t / 5.1), (7.0 * math.sin(2 * math.pi * t / 3.7 + 0.6), 5.0 * math.sin(2 * math.pi * t / 2.9))
def cam(src, name, u, t, sh=(0, 0), k=1.0):
    a, b = C[name]; f_ = 2 if src.shape[1] > 1900 else 1; a = (a[0] * f_, a[1] * f_, a[2]); b = (b[0] * f_, b[1] * f_, b[2]); r, s = sway(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) * 1.012, rot=r * k, sh=(s[0] * k + sh[0], s[1] * k + sh[1]))
def V(name, t): return 0.35 * U(name, t) + 0.65 * clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name)))      # mostly linear: the push never stops at the ends
def talk(key, name, t, lid, sh=(0, 0)): return cam(lids(key, t, lid) if lid else IM[key], name, V(name, t), t, sh)
def gold_spark(img, x, y, t, t0, s=70):
    u = (t - t0) / 0.6
    if u < 0 or u > 1: return img
    k = math.sin(math.pi * u) ** 0.7; m = np.zeros((H, W), np.float32); star(m, x, y, s * k, 0.0); star(m, x + s * 0.7, y - s * 0.45, s * 0.35 * k, 0.0)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 10)[..., None] * GOLDC * 1.6, 0, 1); img = over(img, np.array([0.95, 0.66, 0.12], np.float32), cv2.dilate(m, np.ones((5, 5), np.uint8)))
    return over(img, np.array([1.0, 0.95, 0.70], np.float32), m)
def fl(img, t, a, seed, inner=(0.86, 0.8), cx=960, cy=480):
    if a <= 0: return img
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy); return over(img, c_, m_)
def bgdrift(bg, t): return view(bg, W / 2 + 40 * math.sin(t * 1.3), H / 2, 1.06)[0]
def soft_bg(key, camv, t, s=16, dim=0.25): return bgdrift(blurred(key, camv, s, dim), t)
XY = {'2.5': (1165, 60), '2.8': (60, 70), '2.9': (1290, 70), '2.16': (60, 60)}
CARD5_ = UI.card_layer(**UI.CARDS['2.5'], x=XY['2.5'][0], y=XY['2.5'][1])
CARD8_ = UI.card_layer(**UI.CARDS['2.8'], x=XY['2.8'][0], y=XY['2.8'][1])
CARD9_ = UI.card_layer(**UI.CARDS['2.9'], x=XY['2.9'][0], y=XY['2.9'][1])
CARD16_ = UI.card_layer(**UI.CARDS['2.16b' if BILI else '2.16'], x=XY['2.16'][0], y=XY['2.16'][1])
_M16 = np.float32([[0.86, 0, 14 - 0.86 * 60], [0, 0.86, 50 - 0.86 * 60]]); CARD16_ = cv2.warpAffine(CARD16_, _M16, (W, H), flags=cv2.INTER_AREA)      # a little smaller, so that it stays off his face
def _call(im, d):                                                          # her phone, held sideways: a dark edge and his name, so the picture reads as a video call
    d.rounded_rectangle([-40, -40, W + 40, H + 40], 90, outline=(14, 14, 18, 255), width=66); d.rounded_rectangle([20, 20, W - 20, H - 20], 58, outline=(70, 72, 80, 255), width=5)
    d.rounded_rectangle([70, 62, 262, 134], 34, fill=(14, 14, 18, 190)); dot(d, 104, 98, 10, (90, 210, 120, 255)); d.text((128, 97), '雷总', font=font('heavy', 46), fill=(255, 255, 255, 255), anchor='lm')
CALL = rgba_layer(_call)
_CL = {}
def clients(n, q):
    if (n, q) not in _CL:
        if len(_CL) > 6: _CL.clear()
        _CL[(n, q)] = UI.clients_screen(n, q / 6)
    return _CL[(n, q)]
# ------------------------------------------------------------------ shots
GLINT = (1100, 300); TILT9 = end('09') - 0.25
def S_phone(t, t0): return talk('phone_lei', 'phone', t, '01', sh=(3 * math.sin(60 * twos(t)), 0) if t < 0.3 else (0, 0))[0]
def S_si2(t, t0): return talk('si_arms', 'si2', t, '02')[0]
def S_lei3(t, t0): return comp(talk('lei_a', 'lei3', t, '03')[0], CALL)
def S_lei3b(t, t0): return talk('phone_lei', 'lei3b', t, '03')[0]
def S_si4(t, t0): return talk('si_arms', 'si4', t, '04')[0]
def S_lei5(t, t0): return card_in(comp(talk('lei_b', 'lei5', t, '05')[0], CALL), CARD5_, t, CARD5, (XY['2.5'][0] + 350, XY['2.5'][1] + 90))
def S_list(t, t0):
    n = sum(t >= x for x in STAMP); q = 6 if not n else min(6, int((t - STAMP[n - 1]) * FPS / 3 * 6 + 1e-6)); img = clients(n, q); last = STAMP[n - 1] if n else -9; u = clamp01((t - t0) / (JOY7 - t0))
    k = (5 if n < 12 else 11) * max(0, 1 - (t - last - 0.10) / 0.14) if last + 0.10 <= t else 0; r = np.random.default_rng(fr(t) + 5); return view(img, 960, 540, 1.0 + 0.02 * u, sh=(k * r.uniform(-1, 1), k * r.uniform(-1, 1)))[0]
def S_joy(t, t0): return sparkles(talk('si_joy', 'joy', t, '07')[0], t, n=9, seed=5, area=(40, 40, 760, 700), smin=14, smax=34, col=(1, 0.96, 0.8))
def S_sun8(t, t0):
    img, M = talk('logan_mirror', 'sun8', t, '08'); u = (t - t0 - 0.12) / 0.5
    if 0 < u < 1: m = np.zeros((H, W), np.float32); x, y = pt(M, *GLINT); star(m, x, y, 80 * math.sin(math.pi * u), 0.2); img = over(img, np.ones(3, np.float32), np.clip(m + cv2.GaussianBlur(m, (0, 0), 8), 0, 1))
    return card_in(img, CARD8_, t, CARD8, (XY['2.8'][0] + 250, XY['2.8'][1] + 160))
def S_door9(t, t0): return talk('mgr_door', 'door9', t, '09', sh=(0, 9 * math.sin(2 * math.pi * 1.5 * t)))[0]                        # out of breath: the camera pants, no sound
def S_offer(t, t0):                                                         # his face first, then the camera tilts down to the tube in his hands
    a, b = C['offer']; u = ease_io((t - TILT9) / 0.9); r, s = sway(t); img = view(lids('mgr_a', t, '09'), lerp(a[0], b[0], u), lerp(a[1], b[1], u), 1.02 + 0.05 * (t - t0) / (TUBE10 - t0), rot=r, sh=(s[0], s[1] - 40 * (1 - ease_out((t - t0) / 0.16))))[0]
    return card_in(img, CARD9_, t, CARD9, (XY['2.9'][0] + 300, XY['2.9'][1] + 90))
def S_tube(t, t0):
    img, M = cam(IM['tube'], 'tube', V('tube', t), t)
    for i, tr in enumerate(READ10):                                        # a gold ring round the character he is reading
        nxt = READ10[i + 1] if i < 2 else 1e9
        if tr - 0.04 <= t < nxt - 0.04:
            q = np.float32([pt(M, *LAB(0.03, (265 + i * 270) / 1200)), pt(M, *LAB(0.97, (265 + i * 270) / 1200)), pt(M, *LAB(0.97, (535 + i * 270) / 1200)), pt(M, *LAB(0.03, (535 + i * 270) / 1200))]); m = np.zeros((H, W), np.float32)
            cv2.polylines(m, [q.astype(np.int32)], True, 1.0, 9, cv2.LINE_AA); img = over(img, np.array([0.93, 0.62, 0.08], np.float32), m)
    return img
def S_sun10(t, t0):
    img = talk('logan_tube', 'sun10', t, '10b')[0]
    if t >= WOW10: img = fl(img, t, 0.55 * clamp01((WOW10 + 0.9 - t) / 0.4), 7, inner=(0.95, 0.9))
    return img
def S_tell(t, t0): return cam(IM['si_tell_o'], 'tell', V('tell', t), t)[0]
def S_paper(t, t0): return cam(IM['paper'], 'paper', V('paper', t), t, sh=(0, -60 * (1 - ease_out((t - t0) / 0.18))))[0]
def S_shut(t, t0): return cam(IM['si_tell_o' if t < CLOSE11 else 'si_tell'], 'shut', V('shut', t), t, sh=(0, 7 * math.sin(math.pi * clamp01((t - CLOSE11) / 0.16))))[0]
def S_cream(t, t0): return talk('logan_cream', 'cream', t, '12')[0]
def S_write(t, t0): return talk('mgr_b', 'write', t, '13')[0]
def S_two(t, t0): return talk('master_two', 'two', t, '14')[0]
def S_alarm(t, t0): return fl(cam(IM['alarm'], 'alarm', V('alarm', t), t)[0], t, 0.4 * clamp01(1 - (t - t0) / 0.6), 9, inner=(0.95, 0.9))
def S_foot(t, t0):
    u = ease_out((t - SLIDE14) / 0.30); img = cam(IM['foot'], 'foot', V('foot', t), t, sh=(70 * (1 - u), 0))[0]; k = clamp01(1 - (t - SLIDE14 - 0.32) / 0.45) if t >= SLIDE14 + 0.32 else 0
    return fl(img, t, 0.6 * k, 4, inner=(0.8, 0.75), cy=600)
def S_warm(t, t0): return talk('face_a', 'warm', t, '15')[0]
def S_whis(t, t0): return talk('whisper', 'whis', t, '16')[0]
def S_warm16(t, t0): return cam(IM['face_a'], 'warm16', V('warm16', t), t)[0]
def S_horror(t, t0):
    img = cam(IM['face_b'], 'horror', V('horror', t), t, sh=shake(t, t0, 16, 0.35, 3))[0]; img = fl(img, t, 0.6 * clamp01(1 - (t - t0) / 0.8), 12, inner=(0.92, 0.88)); return card_in(img, CARD16_, t, CARD16, (355, 190))
def S_bucket(t, t0): return cam(IM['bucket'], 'bucket', V('bucket', t), t, sh=shake(t, t0, 22, 0.45, 6))[0]
def S_leave(t, t0): return cam(IM['mgr_leave'], 'leave', V('leave', t), t)[0]
def S_edge(t, t0): return cam(IM['si_edge'], 'edge', V('edge', t), t, sh=(2.5 * math.sin(75 * twos(t)), 0) if BUZZ18 <= t < BUZZ18 + 0.36 or BUZZ18 + 0.55 <= t < BUZZ18 + 0.91 else (0, 0))[0]
UI_MSG = Image.fromarray((np.clip(UI.message('2.18'), 0, 1) * 255).astype(np.uint8))
_SH = (1 - 0.50 * np.clip((np.arange(H) - 680) / 260, 0, 1) ** 1.5)[:, None, None].astype(np.float32)      # the white screen goes dark behind the captions
def S_msg(t, t0):
    k = back_out(clamp01((t - t0) / 0.2), 1.2); z = 1 + 0.020 * (t - t0); return phone_over(soft_bg('si_edge', (1000, 480, 1.3), t, 18, 0.30), UI_MSG, 960 + 4 * math.sin(t * 1.5), 14 - 15 * (t - t0) + (1 - k) * 500, 860 * z, 0.5 * math.sin(t * 1.3)) * _SH
def S_read(t, t0): return cam(IM['si_read'], 'read', V('read', t), t)[0]
def S_msg2(t, t0): z = 1 + 0.03 * (t - t0); return phone_over(soft_bg('si_edge', (1000, 480, 1.3), t, 18, 0.35), UI_MSG, 960 + 4 * math.sin(t * 1.5), -330 - 26 * (t - t0), 1180 * z, 0.4 * math.sin(t * 1.3)) * _SH
def S_down(t, t0): return cam(IM['down'], 'down', V('down', t), t, sh=(0, -26 * (1 - ease_out((t - t0) / 0.12))))[0]
