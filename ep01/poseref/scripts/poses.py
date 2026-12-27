"""Pose definitions. World: Z up, mat at z=0, metres.
Each pose returns dict(A=params, B=params, cams=[...], triangle=optional)."""
from mathutils import Vector
V = lambda *a: Vector(a)

# A = Logan (blues), B = 阿彪 (reds). Left/right limbs get different shades.
COLORS = {
    'A': dict(torso=(0.16, 0.32, 0.78), head=(0.62, 0.72, 0.96),
              arm_L=(0.00, 0.80, 0.92), arm_R=(0.04, 0.06, 0.42),
              leg_L=(0.36, 0.56, 1.00), leg_R=(0.36, 0.18, 0.72)),
    'B': dict(torso=(0.82, 0.12, 0.12), head=(1.00, 0.68, 0.62),
              arm_L=(1.00, 0.56, 0.00), arm_R=(0.42, 0.00, 0.04),
              leg_L=(1.00, 0.36, 0.50), leg_R=(0.66, 0.04, 0.36)),
}

def cam(name, loc, target, lens=35, fit=True, fill=0.86):
    return dict(name=name, loc=V(*loc), target=V(*target), lens=lens, fit=fit, fill=fill)

# ------------------------------------------------------------------ triangle
def _triangle():
    """A supine (head toward -X, hips lifted), A's left = +Y. B kneels in A's guard at +X facing -X;
    B's right = +Y, B's left = -Y.
    B's RIGHT arm is inside the triangle, so the anatomically correct choking leg is A's RIGHT leg:
    right thigh against the LEFT side of B's neck (the free-arm side), right shin across the back of
    B's neck, right ankle locked in the crook of A's LEFT knee, A's left shin hanging down B's right flank."""
    import rig
    B = dict(
        pelvis=V(0.50, 0, 0.52), pelvis_up=V(-0.65, 0, 0.76), pelvis_fwd=V(0, 0, -1),
        chest_up=V(-0.9, 0, 0.05), chest_fwd=V(0, 0, -1),
        neck_dir=V(-0.55, 0, -0.83), head_up=V(-0.7, 0, -0.71), head_fwd=V(0.71, 0, -0.7),
        sh_off={'R': (-0.14, -0.065, -0.10), 'L': (0.06, -0.02, 0.0)},
        # trapped arm: upper arm pinned along the right side of his own head/neck, forearm across under his face (between his face and A's belly)
        arm_R=dict(elbow_at=V(-0.15, 0.10, 0.36), wrist_at=V(-0.20, -0.15, 0.36), hand_dir=V(0.2, -1, -0.2), palm=V(0, 0, -1)),
        # free arm: outside the legs, palm tapping the outside of A's right thigh
        arm_L=dict(elbow_at=V(0.30, -0.37, 0.50), wrist_at=V(0.10, -0.25, 0.48), hand_dir=V(-0.8, 0.25, 0.1), palm=V(0, 1, 0)),
        leg_L=dict(ankle=V(1.02, -0.18, 0.07), knee=V(0.65, -0.2, 0.0), toe_dir=V(1, 0, -0.08)),
        leg_R=dict(ankle=V(1.02, 0.18, 0.07), knee=V(0.65, 0.2, 0.0), toe_dir=V(1, 0, -0.08)),
    )
    A = dict(
        pelvis=V(0, 0, 0.30), pelvis_up=V(-0.85, 0, -0.53), pelvis_fwd=V(0, 0, 1),
        chest_up=V(-0.97, 0, -0.24), chest_fwd=V(0, 0, 1),
        neck_dir=V(-0.85, 0, 0.5), head_up=V(-0.75, 0, 0.66), head_fwd=V(0.66, 0, 0.75),
        leg_L=dict(knee_at=V(0.00, 0.29, 0.72), ankle_at=V(0.38, 0.34, 0.60), toe_dir=V(0.5, 0.1, -0.85)),
        leg_R=dict(ankle=V(0, 0, 0), knee=V(-0.06, -0.18, 0.72), toe_dir=V(-0.3, 1, -0.3)),
        arm_L=dict(wrist=V(-0.21, 0.075, 0.645), elbow=V(-0.45, 0.65, 0.45), hand_dir=V(0.8, -0.1, -0.1), palm=V(0.1, 0, -1)),
        arm_R=dict(wrist=V(-0.21, -0.06, 0.645), elbow=V(-0.45, -0.65, 0.45), hand_dir=V(0.8, 0.1, -0.1), palm=V(0.1, 0, -1)),
    )
    # lock: right ankle placed in the crook of the left knee
    tmp = rig.Body('tmp', COLORS['A'], A)
    j = tmp.j
    crease = ((j['hip_L'] - j['knee_L']).normalized() + (j['ankle_L'] - j['knee_L']).normalized()).normalized()
    A['leg_R']['ankle'] = j['knee_L'] + crease * 0.14
    c = (0.02, 0, 0.55)
    cams = [
        cam('front_left_high', (-1.25, 1.15, 1.45), c, 38),
        cam('top_down', (0.75, -0.35, 2.3), (0.05, 0.0, 0.5), 40),
        cam('right_high', (0.5, -1.8, 1.7), c, 38),
        cam('low_dramatic', (-0.75, 0.95, 0.13), (0.02, 0, 0.55), 20),
    ]
    return dict(A=A, B=B, cams=cams, triangle=dict(choke_leg='R'),
                contacts=[('A.shin_R', 'B.neck'), ('A.thigh_R', 'B.neck'), ('A.foot_R', 'A.thigh_L'), ('A.shin_R', 'A.shin_L'),
                          ('B.hand_L', 'A.thigh_R'), ('A.hand_L', 'B.head'), ('A.hand_R', 'B.head'), ('B.upper_arm_R', 'B.head')])

def _triangle_side():
    d = _triangle()
    c = (0.02, 0, 0.55)
    d['cams'] = [
        cam('side_left_close', (0.05, 1.75, 0.62), c, 45, fit=False),
        cam('side_left_low_close', (-0.15, 1.2, 0.22), (0.02, 0, 0.58), 30, fit=False),
        cam('side_right_close', (0.1, -1.75, 0.70), c, 45, fit=False),
    ]
    return d

# ------------------------------------------------------------------ triangle v2 (scene 5 redo)
def _triangle_v2(angle_deg=35.0):
    """Same lock as _triangle, but matched to a technique checklist (written BJJ breakdowns, studied only):
    - choking leg (A's RIGHT) knee pit on the back of B's neck, that shin roughly horizontal across neck/upper back
    - A's LEFT knee pit locked over the right ankle (figure-four), knees pinched together
    - B's RIGHT arm inside, forearm across his own throat (pushed toward A's right side); B's LEFT arm outside, tapping A's right thigh
    - B's head pulled down by both of A's hands; B broken down (chest low, head below his hips)
    - A angled ~35 deg off centre (A is rotated about the vertical axis through B's head), so the lock reads from a 3/4 front camera."""
    import rig, math
    from mathutils import Matrix
    d = _triangle()
    A, B = d['A'], d['B']
    # B broken further down: chest pointed at the mat a bit more, head tucked
    B['chest_up'] = V(-0.92, 0, -0.18); B['pelvis'] = V(0.52, 0, 0.55)
    tb = rig.Body('tmpB', COLORS['B'], B); piv = tb.j['head_base'].copy()
    R = Matrix.Rotation(math.radians(angle_deg), 3, 'Z')
    rot_p = lambda p: R @ (p - piv) + piv
    for k, v in list(A.items()):
        if isinstance(v, Vector):
            A[k] = rot_p(v) if k == 'pelvis' else R @ v
        elif isinstance(v, dict):
            for kk, vv in list(v.items()):
                if isinstance(vv, Vector):
                    v[kk] = rot_p(vv) if kk in ('knee_at', 'ankle_at', 'wrist', 'elbow', 'ankle', 'knee') else R @ vv
    # knees pinched: pull the locking (left) knee toward the centre line a little
    A['leg_L']['knee_at'] = A['leg_L']['knee_at'] + (piv - A['leg_L']['knee_at']) * 0.12 * V(1, 1, 0)
    # re-close the figure-four after the changes
    tmp = rig.Body('tmp', COLORS['A'], A); j = tmp.j
    crease = ((j['hip_L'] - j['knee_L']).normalized() + (j['ankle_L'] - j['knee_L']).normalized()).normalized()
    A['leg_R']['ankle'] = j['knee_L'] + crease * 0.13
    tmp = rig.Body('tmp', COLORS['A'], A); j = tmp.j
    # B's free LEFT hand on the outside of A's right thigh (tapping)
    th = j['hip_R'] * 0.45 + j['knee_R'] * 0.55
    out = (th - (j['hip_L'] + j['hip_R']) / 2); out.z = 0; out = out.normalized()
    w = th + out * 0.13 + V(0, 0, 0.12)
    tb = rig.Body('tmpB', COLORS['B'], B); sh = tb.j['shoulder_L']
    mid = (sh + w) / 2 + out * 0.10 + V(0, 0, -0.05)
    B['arm_L'] = dict(elbow_at=mid, wrist_at=w, hand_dir=(th - w).normalized() + V(0, 0, -0.3), palm=-out)
    d['A'], d['B'] = A, B
    c = piv + V(0.05, 0, 0.05)
    # front three-quarter, slightly high, tight: Logan's shoulders .. 阿彪's back
    cx, cy = (c.x, c.y)
    def around(az, el, dist, lens, name, fit=False, fill=0.9):
        az, el = math.radians(az), math.radians(el)
        loc = (cx + dist * math.cos(el) * math.cos(az), cy + dist * math.cos(el) * math.sin(az), c.z + dist * math.sin(el))
        return cam(name, loc, tuple(c), lens, fit=fit, fill=fill)
    # tight medium on the lock (Logan's shoulders .. 阿彪's upper back; 阿彪's legs cropped), and a wider fitted one
    d['cams'] = [around(285, 40, 1.55, 40, 'lock_med_R'), around(255, 42, 1.55, 40, 'lock_med_L'),
                 around(300, 22, 1.25, 40, 'tap_insert'), around(255, 40, 2.4, 40, 'lock_wide', fit=True)]
    d['contacts'] = [x for x in d['contacts'] if x != ('A.hand_L', 'B.head')]
    return d

# ------------------------------------------------------------------ philly shell
def _philly():
    import rig
    # A orthodox (left foot lead) facing +X, bladed and rolling: chest turned away, lead shoulder up.
    A = dict(
        pelvis=V(0, 0, 0.90), pelvis_up=V(-0.05, 0, 1), pelvis_fwd=V(0.6, -0.8, 0),
        chest_up=V(-0.18, -0.05, 0.98), chest_fwd=V(0.42, -0.9, 0),
        neck_dir=V(0.12, -0.05, 1), head_up=V(0.08, 0.02, 1), head_fwd=V(0.9, -0.42, -0.2),
        shrug={'L': 0.065},
        leg_L=dict(ankle=V(0.32, 0.18, 0.07), knee=V(0.7, 0.3, 0.5), toe_dir=V(1, 0.15, 0)),
        leg_R=dict(ankle=V(-0.28, -0.24, 0.07), knee=V(0.2, -0.5, 0.5), toe_dir=V(0.55, -0.83, 0)),
        arm_L=dict(wrist=V(0, 0, 0), elbow=V(0, 0, 0)), arm_R=dict(wrist=V(0, 0, 0), elbow=V(0, 0, 0)),
    )
    t = rig.Body('t', COLORS['A'], dict(A, arm_L=dict(wrist=V(0, 0, 1), elbow=V(0, 0, 1)), arm_R=dict(wrist=V(0, 0, 1), elbow=V(0, 0, 1))))
    j = t.j; cu, cf, cl = t.cframe; hu, hf, hl = t.hframe
    hc = j['head_base'] + hu * 0.115
    A['arm_L'] = dict(wrist=j['spine_mid'] + cf * 0.17 - cl * 0.06 - cu * 0.02, elbow=j['spine_mid'] + cl * 0.3 + cf * 0.15 - cu * 0.1,
                      hand_dir=-cl, palm=-cf, style='fist')
    A['arm_R'] = dict(wrist=hc + hf * 0.14 - hl * 0.07 - hu * 0.18, elbow=j['shoulder_R'] + cf * 0.15 - cu * 0.4,
                      hand_dir=hu, palm=hf, style='fist')
    t = rig.Body('t', COLORS['A'], A)
    # B orthodox facing -X, throwing a right straight that glances over A's raised left shoulder
    target = t.j['shoulder_L'] + V(0, 0, 0.07) + t.cframe[2] * 0.08 + V(-0.03, 0, 0)
    B = dict(
        pelvis=V(0.95, 0.1, 0.92), pelvis_up=V(-0.08, 0, 1), pelvis_fwd=V(-0.85, -0.5, 0),
        chest_up=V(-0.2, 0.05, 0.98), chest_fwd=V(-0.7, -0.72, 0),
        neck_dir=V(-0.15, 0, 1), head_up=V(-0.1, 0, 1), head_fwd=V(-1, 0.1, -0.1),
        arm_R=dict(wrist=V(0, 0, 0), elbow=V(0, 0, 0)), arm_L=dict(wrist=V(0, 0, 1), elbow=V(0, 0, 1)),
        leg_L=dict(ankle=V(0, 0, 0), knee=V(0, 0, 0)), leg_R=dict(ankle=V(0, 0, 0), knee=V(0, 0, 0)),
    )
    def place_B(P):
        B['pelvis'] = P
        B['leg_L'] = dict(ankle=P + V(-0.26, -0.26, -0.85), knee=P + V(-0.7, -0.35, -0.4), toe_dir=V(-1, 0.1, 0))
        B['leg_R'] = dict(ankle=P + V(0.28, 0.22, -0.80), knee=P + V(-0.3, 0.3, -0.4), toe_dir=V(-0.6, 0.3, -0.75))
        return rig.Body('t', COLORS['B'], B)
    tb = place_B(V(0.95, 0.1, 0.92))
    dirp = (target - tb.j['shoulder_R']).normalized()
    shift = (target - dirp * 0.555) - tb.j['shoulder_R']
    tb = place_B(B['pelvis'] + V(shift.x, shift.y, 0))
    jb = tb.j; bu, bf, bl = tb.hframe
    bhc = jb['head_base'] + bu * 0.115
    B['arm_R'] = dict(wrist=target, elbow=(target + jb['shoulder_R']) / 2 - V(0, 0, 0.15) + tb.cframe[2] * -0.05,
                      hand_dir=(target - jb['shoulder_R']), palm=V(0, 0, -1), style='fist')
    B['arm_L'] = dict(wrist=bhc + bf * 0.12 + bl * 0.07 - bu * 0.10, elbow=jb['shoulder_L'] + tb.cframe[1] * 0.1 - V(0, 0, 0.4),
                      hand_dir=V(0, 0, 1), palm=bf, style='fist')
    c = (0.45, 0, 1.15)
    cams = [
        cam('side_front', (0.55, -2.9, 1.35), c, 40),
        cam('over_B_shoulder', (2.0, -1.0, 1.7), (0.3, 0, 1.2), 40),
        cam('low_dramatic', (0.1, -1.25, 0.25), (0.4, 0, 1.3), 20),
    ]
    return dict(A=A, B=B, cams=cams, contacts=[('B.hand_R', 'A.upper_arm_L'), ('B.hand_R', 'A.head'), ('A.forearm_L', 'A.abdomen'), ('A.hand_R', 'A.head')])

# ------------------------------------------------------------------ double leg
def _double_leg():
    # A facing +X in a deep double-leg: lead (left) knee down between B's feet, rear (right) leg driving back,
    # head pressed to B's right side, both arms wrapped behind B's thighs. B (facing -X) upright, heels coming up.
    A = dict(
        pelvis=V(-0.03, 0, 0.55), pelvis_up=V(0.5, 0, 0.87), pelvis_fwd=V(0.87, 0, -0.5),
        chest_up=V(0.62, 0.08, 0.78), chest_fwd=V(0.78, 0, -0.62),
        neck_dir=V(0.5, 0.7, 0.5), head_up=V(0.35, 0.85, 0.4), head_fwd=V(0.55, -0.3, -0.75),
        arm_L=dict(wrist=V(0.54, 0.05, 0.66), elbow=V(0.45, 0.30, 0.75), hand_dir=V(0.1, -1, 0), palm=V(-1, 0, 0)),
        arm_R=dict(wrist=V(0.54, -0.05, 0.62), elbow=V(0.45, -0.30, 0.72), hand_dir=V(0.1, 1, 0), palm=V(-1, 0, 0)),
        leg_L=dict(knee_at=V(0.30, 0.07, 0.07), ankle_at=V(-0.14, 0.10, 0.08), toe_dir=V(-1, 0, -0.35)),
        leg_R=dict(ankle=V(-0.69, -0.26, 0.13), knee=V(-0.34, -0.2, 0.25), toe_dir=V(-0.3, 0, -0.95)),
    )
    B = dict(
        pelvis=V(0.42, 0, 0.98), pelvis_up=V(-0.1, 0, 1), pelvis_fwd=V(-1, 0, 0),
        chest_up=V(-0.32, 0, 1), chest_fwd=V(-1, 0, 0),
        neck_dir=V(-0.3, 0, 1), head_up=V(-0.15, 0, 1), head_fwd=V(-1, 0, -0.35),
        arm_L=dict(wrist=V(0.14, -0.17, 1.02), elbow=V(0.3, -0.45, 1.15), hand_dir=V(-0.6, 0.1, -0.6), palm=V(0, 0, -1)),
        arm_R=dict(wrist=V(0.12, 0.05, 1.04), elbow=V(0.3, 0.45, 1.15), hand_dir=V(-0.6, -0.1, -0.6), palm=V(0, 0, -1)),
        leg_L=dict(ankle=V(0.46, -0.15, 0.12), knee=V(0.2, -0.15, 0.5), toe_dir=V(-0.8, 0, -0.6)),
        leg_R=dict(ankle=V(0.46, 0.15, 0.12), knee=V(0.2, 0.15, 0.5), toe_dir=V(-0.8, 0, -0.6)),
    )
    cams = [
        cam('side_right', (0.05, 2.7, 0.95), (0.1, 0, 0.75), 35),
        cam('rear_3q', (-1.9, -1.3, 1.45), (0.15, 0, 0.75), 35),
        cam('low_dramatic', (0.95, 1.05, 0.15), (0.15, 0, 0.8), 20),
    ]
    return dict(A=A, B=B, cams=cams, contacts=[('A.head', 'B.abdomen'), ('A.head', 'B.chest'), ('A.forearm_L', 'B.thigh_R'), ('A.forearm_R', 'B.thigh_L'), ('A.thigh_L', 'A.shin_L')])

# ------------------------------------------------------------------ flying triangle entry
def _flying():
    # B (facing -X) stands on his left leg with his RIGHT knee raised. A (facing +X) is airborne: A's LEFT foot
    # steps off the top of B's raised right thigh while A's RIGHT leg swings up over B's LEFT shoulder toward the
    # neck (same choking leg as the locked triangle). A's hands pull B's head/collar down.
    B = dict(
        pelvis=V(0.42, 0, 0.95), pelvis_up=V(-0.05, 0, 1), pelvis_fwd=V(-1, 0, 0),
        chest_up=V(-0.22, 0, 1), chest_fwd=V(-1, 0, 0),
        neck_dir=V(-0.4, 0, 1), head_up=V(-0.3, 0, 1), head_fwd=V(-1, 0, -0.3),
        arm_L=dict(wrist=V(0.12, -0.33, 1.10), elbow=V(0.35, -0.45, 1.05), hand_dir=V(-0.8, 0.3, 0.2), palm=V(0, 1, 0)),
        arm_R=dict(wrist=V(0.09, 0.40, 1.18), elbow=V(0.33, 0.48, 1.08), hand_dir=V(-0.8, -0.3, 0.1), palm=V(0, -1, 0)),
        leg_L=dict(ankle=V(0.45, -0.13, 0.07), knee=V(0.2, -0.13, 0.5), toe_dir=V(-1, 0, 0)),
        leg_R=dict(knee_at=V(0.05, 0.16, 0.84), ankle_at=V(0.12, 0.17, 0.43), toe_dir=V(-0.4, 0, -0.9)),
    )
    A = dict(
        pelvis=V(-0.08, -0.03, 1.13), pelvis_up=V(-0.35, 0, 0.94), pelvis_fwd=V(1, 0, 0.3),
        chest_up=V(-0.15, 0, 1), chest_fwd=V(1, 0, 0.15),
        neck_dir=V(0.1, 0, 1), head_up=V(0.15, 0, 1), head_fwd=V(1, 0, -0.2),
        arm_L=dict(wrist=V(0.30, 0.125, 1.50), elbow=V(0.05, 0.40, 1.35), hand_dir=V(0.75, -0.55, 0.1), palm=V(0, -1, 0)),
        arm_R=dict(wrist=V(0.30, -0.125, 1.50), elbow=V(0.05, -0.40, 1.35), hand_dir=V(0.75, 0.55, 0.1), palm=V(0, 1, 0)),
        leg_L=dict(ankle=V(0.23, 0.13, 1.027), knee=V(0.0, 0.45, 1.5), toe_dir=V(0.55, 0.65, -0.25)),
        leg_R=dict(ankle=V(0.45, -0.30, 1.62), knee=V(0.0, -0.40, 1.40), toe_dir=V(0.3, 0.3, 0.9)),
    )
    cams = [
        cam('side_left', (0.1, 2.9, 1.2), (0.12, 0, 1.05), 35),
        cam('side_right', (0.1, -2.9, 1.3), (0.12, 0, 1.05), 35),
        cam('low_dramatic', (-0.9, -0.8, 0.2), (0.15, 0, 1.15), 18),
    ]
    return dict(A=A, B=B, cams=cams, contacts=[('A.foot_L', 'B.thigh_R'), ('A.hand_L', 'B.neck'), ('A.hand_R', 'B.neck'), ('A.shin_R', 'B.upper_arm_L')])

# ------------------------------------------------------------------ calf kick (bonus)
def _calf():
    # A orthodox facing +X (left = +Y, lead calf at +Y side). B (facing -X) lands a right-shin kick on the
    # outside-back of A's lead (left) calf; B pivots on his left foot.
    A = dict(
        pelvis=V(0, 0, 0.90), pelvis_up=V(0, 0, 1), pelvis_fwd=V(0.75, -0.66, 0),
        chest_up=V(0.05, 0, 1), chest_fwd=V(0.75, -0.66, 0),
        neck_dir=V(0.1, 0, 1), head_up=V(0.05, 0, 1), head_fwd=V(1, -0.2, -0.1),
        arm_L=dict(wrist=V(0.28, 0.16, 1.45), elbow=V(0.15, 0.30, 1.1), hand_dir=V(0.3, 0, 1), palm=V(1, 0, 0), style='fist'),
        arm_R=dict(wrist=V(0.15, -0.08, 1.48), elbow=V(0.05, -0.30, 1.1), hand_dir=V(0.2, 0, 1), palm=V(1, 0, 0), style='fist'),
        leg_L=dict(ankle=V(0.34, 0.17, 0.07), knee=V(0.7, 0.3, 0.5), toe_dir=V(1, 0.1, 0)),
        leg_R=dict(ankle=V(-0.28, -0.24, 0.07), knee=V(0.2, -0.5, 0.5), toe_dir=V(0.55, -0.83, 0)),
    )
    B = dict(
        pelvis=V(0.85, 0.08, 0.92), pelvis_up=V(0.25, -0.1, 1), pelvis_fwd=V(-0.5, -0.85, 0),
        chest_up=V(0.12, 0.05, 1), chest_fwd=V(-0.85, -0.5, 0),
        neck_dir=V(-0.05, 0, 1), head_up=V(-0.05, 0, 1), head_fwd=V(-1, 0.1, -0.1),
        arm_L=dict(wrist=V(0.61, -0.02, 1.52), elbow=V(0.68, -0.2, 1.2), hand_dir=V(0, 0, 1), palm=V(-1, 0, 0), style='fist'),
        arm_R=dict(wrist=V(1.08, 0.55, 0.95), elbow=V(0.98, 0.45, 1.25), hand_dir=V(0.5, 0.3, -0.6), palm=V(0, -1, 0)),
        leg_L=dict(ankle=V(0.93, -0.12, 0.08), knee=V(0.68, -0.2, 0.5), toe_dir=V(-0.3, -0.95, 0)),
        leg_R=dict(knee_at=V(0.55, 0.53, 0.40), ankle_at=V(0.22, 0.19, 0.21), toe_dir=V(-0.5, -0.6, -0.6)),
    )
    cams = [
        cam('side_front', (0.5, -2.9, 1.0), (0.5, 0, 0.75), 35),
        cam('behind_A_low', (-1.4, 1.3, 0.35), (0.4, 0.15, 0.45), 28),
        cam('calf_close', (0.05, 1.25, 0.35), (0.3, 0.2, 0.32), 35, fit=False),
    ]
    return dict(A=A, B=B, cams=cams, contacts=[('B.shin_R', 'A.shin_L'), ('B.foot_R', 'A.shin_L')])

POSES = {
    'philly_shell': _philly,
    'double_leg': _double_leg,
    'flying_triangle_entry': _flying,
    'triangle_locked': _triangle,
    'triangle_side_view': _triangle_side,
    'triangle_locked_v2': _triangle_v2,
    'calf_kick': _calf,
}
