# Blood softening for the Bilibili cut: recolours Logan's nosebleed / mouth blood / handprints ON THE DRAWINGS (no blur over the video, no image generation).
#
# A drawing's entry in soft_config.SOFT lists shapes in source pixels (rect [x0, y0, x1, y1] or a polygon [[x, y], ...]) under three treatments:
#   dry    fresh red -> a dark, desaturated brown smear (same shading, no red)          : under the nose, on a hand
#   clean  the red is removed and the hole filled from the skin / teeth around it         : over the lips, teeth, chin drips
#   pale   blended part of the way back to the skin under it                              : the slap handprints on his cheeks
# Inside a shape only pixels that are actually red are touched (green/red ratio below `thr`, not near-black), so skin, line art, eyes, hair and
# clothes inside a generous shape stay as drawn.  Shapes must still stay off anything else that is red (the maroon tracksuit, an ear lit from behind).
import numpy as np, cv2

def shape_mask(shapes, h, w):
    m = np.zeros((h, w), np.uint8)
    for s in shapes or []:
        if len(s) == 4 and not isinstance(s[0], (list, tuple)):
            x0, y0, x1, y1 = [int(v) for v in s]; m[max(0, y0):max(0, y1), max(0, x0):max(0, x1)] = 1
        else:
            cv2.fillPoly(m, [np.int32(s)], 1)
    return m

def red_mask(img, thr=0.58, rmin=0.17, diff=0.07):
    """pixels that read as red on skin: green well below red, not black line art.  img float RGB 0..1"""
    R, G, B = img[..., 0], img[..., 1], img[..., 2]
    return ((G < R * thr) & (R > rmin) & (R - G > diff) & (B < R * 0.75)).astype(np.uint8)

def _fill(img, hole, rad=5):
    """colour of the surroundings carried into the hole (OpenCV inpainting on 8-bit; small thin holes only)."""
    u8 = (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)
    return cv2.inpaint(u8, (hole > 0).astype(np.uint8) * 255, rad, cv2.INPAINT_TELEA).astype(np.float32) / 255

def soften(img, cfg):
    """img: float32 RGB 0..1 (H, W, 3).  cfg: {'dry': [...], 'clean': [...], 'pale': [...], optional thr / pale_amt / grow / brown ...}.  returns (out, masks)"""
    h, w = img.shape[:2]; thr = cfg.get('thr', 0.58); grow = cfg.get('grow', 2)
    lum = 0.3 * img[..., 0] + 0.59 * img[..., 1] + 0.11 * img[..., 2]
    line = ((img[..., 0] < 0.12) | ((img[..., 0] < cfg.get('line', 0.12)) & (img[..., 1] > img[..., 0] * 0.45))).astype(np.uint8)                              # black line art: never repainted, so lips, jaw and teeth keep their lines
    k = np.ones((3, 3), np.uint8); k5 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    red = red_mask(img, thr, cfg.get('rmin', 0.12))
    if cfg.get('open', 1): red = cv2.morphologyEx(red, cv2.MORPH_OPEN, k)                                    # drops the 1-px reddish rim of dark lines; blood and prints are wider
    union = shape_mask((cfg.get('dry') or []) + (cfg.get('clean') or []) + (cfg.get('pale') or []), h, w)
    ga = cfg.get('edge_guard', 1500)
    if ga:                                                                             # a big red area that runs out through the edge of the shapes is cloth, not blood: leave it
        inner = cv2.erode(union, k, iterations=2); n, lab, st, _ = cv2.connectedComponentsWithStats(red * union)
        for i in range(1, n):
            if st[i, 4] > ga and ((lab == i) & (inner == 0)).sum() > 80:
                red[lab == i] = 0; print(f'    edge guard: left a {st[i, 4]} px red area at x={st[i, 0]} y={st[i, 1]} alone')
    if cfg.get('mode') == 'tint': return _tint(img, cfg, red, lum, h, w)
    def sel(name, g):
        m = red * shape_mask(cfg.get(name), h, w)
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k5)                                  # the streaks are dotted with highlights: close them
        if g: m = cv2.dilate(m, k, iterations=g)                                      # take the anti-aliased rim too, or a red outline is left
        return m * (1 - line)
    m_clean, m_dry, m_pale = sel('clean', grow + 1), sel('dry', grow + 1), sel('pale', 1)
    m_pale = m_pale * (1 - m_clean) * (1 - m_dry)
    out = img.copy()
    allm = np.clip(m_clean + m_dry + m_pale, 0, 1)
    if allm.sum() == 0: return out, (m_clean, m_dry, m_pale)
    fill = _fill(img, cv2.dilate(allm, k, iterations=1) * (1 - line), cfg.get('rad', 5))   # what the skin would look like with no mark at all
    # clean (and the rim of dry): the fill itself
    a = cv2.GaussianBlur(np.clip(m_clean + m_dry, 0, 1).astype(np.float32), (0, 0), 0.7)[..., None]
    out = out * (1 - a) + fill * a
    # dry: a flat brown smear a little narrower than the red was, darker than the skin beside it, keeping a little of the mark's own shading
    core = cv2.erode(m_dry, k, iterations=cfg.get('dry_thin', grow + 1))
    if core.sum():
        L = lum[..., None]; flum = (0.3 * fill[..., 0] + 0.59 * fill[..., 1] + 0.11 * fill[..., 2])[..., None]
        brown = np.array(cfg.get('brown', (1.0, 0.64, 0.42)), np.float32); brown = brown / (0.3 * brown[0] + 0.59 * brown[1] + 0.11 * brown[2])
        tl = np.clip(L * 1.15, flum * cfg.get('dry_min', 0.66), flum * cfg.get('dry_max', 0.84))
        a = cv2.GaussianBlur(core.astype(np.float32), (0, 0), 1.0)[..., None] * cfg.get('dry_amt', 0.9)
        out = out * (1 - a) + np.clip(tl * brown, 0, 1) * a
    # pale: part of the way back to the skin under it
    if m_pale.sum():
        a = cv2.GaussianBlur(m_pale.astype(np.float32), (0, 0), 0.8)[..., None] * cfg.get('pale_amt', 0.45)
        out = out * (1 - a) + fill * a
    return np.clip(out, 0, 1).astype(np.float32), (m_clean, m_dry, m_pale)

def _tint(img, cfg, red, lum, h, w):
    """mode 'tint' (small faces, bared teeth): nothing is filled in.  Each red pixel keeps its place and its light-and-dark, takes the colour of the
    not-red pixels around it (skin on skin, tooth on teeth) and is lifted most of the way to their brightness, so lines and teeth keep their shapes."""
    k = np.ones((3, 3), np.uint8)
    known = (1 - cv2.dilate(red, k, iterations=2)).astype(np.float32); sg = cfg.get('tint_sigma', 5)
    wsum = cv2.GaussianBlur(known, (0, 0), sg)[..., None]
    ref = cv2.GaussianBlur(img * known[..., None], (0, 0), sg) / np.maximum(wsum, 1e-3)
    ref = np.where(wsum > 0.02, ref, img)
    if cfg.get('ref_at'):                                                             # ep04: one fixed colour, sampled beside the mark, where the neighbours are a glove or teeth
        x, y = cfg['ref_at']; ref = np.broadcast_to(np.median(img[y - 3:y + 4, x - 3:x + 4].reshape(-1, 3), 0), img.shape).copy()
    rl = (0.3 * ref[..., 0] + 0.59 * ref[..., 1] + 0.11 * ref[..., 2])[..., None]
    out = img.copy(); L = lum[..., None]; ms = []
    for name, lift_d, amt in (('clean', 0.75, 1.0), ('dry', 0.35, 1.0), ('pale', 0.75, cfg.get('pale_amt', 0.45))):
        m = cv2.dilate(red * shape_mask(cfg.get(name), h, w), k, iterations=1); ms.append(m)
        if not m.sum(): continue
        lift = cfg.get(name + '_lift', lift_d)
        tgt = ref / np.maximum(rl, 1e-3) * (L * (1 - lift) + rl * lift)
        if name == 'dry' and cfg.get('dry_tone'): tgt = np.minimum(tgt, ref * 0.8) * np.array(cfg['dry_tone'], np.float32)
        a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.6)[..., None] * amt
        out = out * (1 - a) + np.clip(tgt, 0, 1) * a
    return np.clip(out, 0, 1).astype(np.float32), tuple(ms)

def recolor_skin(img, cfg):
    """the choke: 大山's purple face -> a flushed red-brown.  cfg: {'shapes': [...], 'amt': 0..1}.  Only purple/magenta-leaning skin inside the shapes moves:
    blue is pulled down to where a flushed tan would have it and green lifted a little; lightness kept, so the drawing's shading and lines stay."""
    h, w = img.shape[:2]; R, G, B = img[..., 0], img[..., 1], img[..., 2]
    sh = shape_mask(cfg['shapes'], h, w).astype(np.float32)
    purple = np.clip((B - G * cfg.get('bg', 0.92)) / 0.06, 0, 1) * np.clip((R - 0.18) / 0.1, 0, 1) * np.clip((R - G - 0.04) / 0.06, 0, 1)   # blue at or above green, on a reddish pixel
    m = cv2.GaussianBlur(sh * purple, (0, 0), 1.5)[..., None] * cfg.get('amt', 1.0)
    lum = (0.3 * R + 0.59 * G + 0.11 * B)[..., None]
    tgt = np.array(cfg.get('tone', (1.0, 0.60, 0.47)), np.float32); tgt = tgt / (0.3 * tgt[0] + 0.59 * tgt[1] + 0.11 * tgt[2])
    return np.clip(img * (1 - m) + lum * tgt * m, 0, 1).astype(np.float32)

def apply_cfg(img, cfg):
    out = img
    if any(cfg.get(k) for k in ('dry', 'clean', 'pale')): out, _ = soften(out, cfg)
    if cfg.get('skin'): out = recolor_skin(out, cfg['skin'])
    for col, wd, pts in cfg.get('ink', []):                                           # ep04: a mouth line that ran under the blood, drawn back
        big = np.zeros(img.shape[:2], np.uint8); q = np.int32(np.round(np.array(pts, np.float32) * 16))
        cv2.polylines(big, [q], False, 255, wd, cv2.LINE_AA, 4); big = cv2.GaussianBlur(big.astype(np.float32) / 255, (0, 0), 0.45)[..., None]
        out = out * (1 - big) + np.array(col, np.float32) / 255 * big
    if cfg.get('then'): out = apply_cfg(out, cfg['then'])                             # an optional second pass with its own settings
    return out
