"""Ep03 scene 4 pose definitions (arm drag, back take with seatbelt and hooks, rear naked choke). World: Z up, floor at z=0, metres.
A = Logan (blues, 1.78 m).  B = Da Shan (reds, about 2.1 m, scale 1.18, thicker).  B stands at the origin facing +X: B's LEFT = +Y, B's RIGHT = -Y.
Each pose returns dict(A=params, B=params, cams=[...], contacts=[...])."""
from mathutils import Vector
V = lambda *a: Vector(a)

COLORS = {
    'A': dict(torso=(0.16, 0.32, 0.78), head=(0.62, 0.72, 0.96),
              arm_L=(0.00, 0.80, 0.92), arm_R=(0.04, 0.06, 0.42),
              leg_L=(0.36, 0.56, 1.00), leg_R=(0.36, 0.18, 0.72)),
    'B': dict(torso=(0.82, 0.12, 0.12), head=(1.00, 0.68, 0.62),
              arm_L=(1.00, 0.56, 0.00), arm_R=(0.42, 0.00, 0.04),
              leg_L=(1.00, 0.36, 0.50), leg_R=(0.66, 0.04, 0.36)),
}
BS, BB = 1.18, 1.4

def cam(name, loc, target, lens=35, fit=True, fill=0.86):
    return dict(name=name, loc=V(*loc), target=V(*target), lens=lens, fit=fit, fill=fill)

def _B_stand(lean=0.0, twist=0.0, look=(1, 0, 0)):
    """Da Shan standing, feet apart, knees a little bent. lean: forward lean of the chest; twist: chest turned toward his own left (+Y)."""
    return dict(
        scale=BS, bulk=BB,
        pelvis=V(0, 0, 1.08), pelvis_up=V(lean * 0.4, 0, 1), pelvis_fwd=V(1, twist * 0.4, 0),
        chest_up=V(lean, 0, 1), chest_fwd=V(1, twist, 0),
        neck_dir=V(lean, 0, 1), head_up=V(lean * 0.5, 0, 1), head_fwd=V(*look),
        leg_L=dict(ankle=V(0.06, 0.30, 0.08), knee=V(0.4, 0.32, 0.6), toe_dir=V(1, 0.25, 0)),
        leg_R=dict(ankle=V(-0.10, -0.30, 0.08), knee=V(0.3, -0.34, 0.6), toe_dir=V(1, -0.25, 0)),
        arm_L=dict(wrist=V(0, 0, 0), elbow=V(0, 0, 0)), arm_R=dict(wrist=V(0, 0, 0), elbow=V(0, 0, 0)),
    )

# ------------------------------------------------------------------ row 3: arm drag (entry frame)
def _arm_drag():
    import rig
    B = _B_stand(lean=0.10, twist=0.45, look=(1, 0.15, -0.05))
    tb = rig.Body('t', COLORS['B'], B); jb = tb.j
    sR = jb['shoulder_R']
    # the missed slap: his RIGHT arm has swung across the front of his own chest, palm open, hitting nothing
    B['arm_R'] = dict(elbow_at=sR + V(0.33, 0.20, -0.10), wrist_at=sR + V(0.42, 0.62, -0.02), hand_dir=V(0.25, 1, 0.1), palm=V(-0.3, 1, 0))
    B['arm_L'] = dict(elbow_at=jb['shoulder_L'] + V(-0.15, 0.22, -0.30), wrist_at=jb['shoulder_L'] + V(0.05, 0.38, -0.60), hand_dir=V(0.3, 0.2, -1), palm=V(0, -1, 0))
    tb = rig.Body('t', COLORS['B'], B); jb = tb.j
    up = jb['elbow_R'] - jb['shoulder_R']
    out = V(0.25, -1, -0.15).normalized()          # the back (triceps side) of that upper arm faces his right / outside
    h1 = jb['shoulder_R'] + up * 0.42 + out * 0.085
    h2 = jb['shoulder_R'] + up * 0.80 + out * 0.085
    # Logan: ducked under the arm, now at Da Shan's RIGHT side, slightly behind the shoulder, chest toward the arm, pushing it across
    A = dict(
        pelvis=V(-0.14, -0.60, 0.90), pelvis_up=V(0.05, 0.18, 1), pelvis_fwd=V(0.35, 1, 0),
        chest_up=V(0.10, 0.30, 1), chest_fwd=V(0.35, 1, -0.2),
        neck_dir=V(0.1, 0.3, 1), head_up=V(0.05, 0.1, 1), head_fwd=V(0.55, 1, 0.25),
        sh_off={'R': (0, 0, -0.04)},
        leg_L=dict(ankle=V(-0.50, -0.50, 0.07), knee=V(-0.30, -0.2, 0.5), toe_dir=V(0.3, 1, 0)),
        leg_R=dict(ankle=V(0.16, -0.82, 0.07), knee=V(0.3, -0.5, 0.5), toe_dir=V(0.5, 1, 0)),
        arm_L=dict(wrist=h1 + out * 0.03 + V(0, 0, -0.02), elbow=h1 + V(-0.30, -0.25, -0.20), hand_dir=V(0.2, 0.5, 1), palm=-out),
        arm_R=dict(wrist=h2 + out * 0.03 + V(0, 0, -0.02), elbow=h2 + V(0.20, -0.30, -0.20), hand_dir=V(0.1, 0.5, 1), palm=-out),
    )
    c = (0.0, -0.3, 1.05)
    cams = [cam('front', (4.2, -0.9, 1.35), c, 40), cam('front_right', (3.4, -2.6, 1.45), c, 40), cam('front_left_high', (3.6, 1.6, 2.0), c, 40)]
    return dict(A=A, B=B, cams=cams, contacts=[('A.hand_L', 'B.upper_arm_R'), ('A.hand_R', 'B.upper_arm_R')])

# ------------------------------------------------------------------ rows 4 and 6: on the back, both hooks in
def _on_back(arms):
    import rig
    B = _B_stand(lean=0.16, twist=0.0, look=(0.45, -1, 0.05) if arms == 'seatbelt' else (1, 0.05, 0.12))
    B['leg_L'] = dict(ankle=V(0.10, 0.36, 0.08), knee=V(0.5, 0.42, 0.6), toe_dir=V(1, 0.3, 0))
    B['leg_R'] = dict(ankle=V(-0.06, -0.36, 0.08), knee=V(0.4, -0.42, 0.6), toe_dir=V(1, -0.3, 0))
    tb = rig.Body('t', COLORS['B'], B); jb = tb.j
    bcu, bcf, bcl = tb.cframe
    chest_c = jb['spine_mid'] + bcu * 0.17 * BS
    front = chest_c + bcf * 0.135 * BB                         # a point on the front of his chest
    if arms == 'seatbelt':   # he reaches up at the hands on his chest
        B['arm_R'] = dict(elbow_at=jb['shoulder_R'] + V(0.22, -0.28, -0.30), wrist_at=front + V(0.10, -0.16, 0.05), hand_dir=V(-0.2, 1, 0.3), palm=V(-1, 0, 0))
        B['arm_L'] = dict(elbow_at=jb['shoulder_L'] + V(0.10, 0.34, -0.34), wrist_at=jb['shoulder_L'] + V(0.42, 0.40, -0.52), hand_dir=V(1, 0.1, -0.2), palm=V(0, 0, -1))
    else:                    # choke: his arms are flung out wide, hands open, away from the neck (keeps the choke readable)
        B['arm_R'] = dict(elbow_at=jb['shoulder_R'] + V(0.16, -0.40, -0.16), wrist_at=jb['shoulder_R'] + V(0.38, -0.66, 0.06), hand_dir=V(0.4, -0.5, 0.7), palm=V(1, 0, 0))
        B['arm_L'] = dict(elbow_at=jb['shoulder_L'] + V(0.16, 0.40, -0.20), wrist_at=jb['shoulder_L'] + V(0.38, 0.66, -0.02), hand_dir=V(0.4, 0.5, 0.6), palm=V(1, 0, 0))
    # Logan rides high on the back: chest on Da Shan's upper back, head tight beside Da Shan's head on Da Shan's RIGHT side
    bpu, bpf, bpl = tb.pframe
    P = jb['pelvis'] + V(-0.335, 0, 0.19)
    hb = jb['head_base']; hc_b = hb + tb.hframe[0] * 0.115 * BS
    A = dict(
        pelvis=P, pelvis_up=V(0.30, 0, 1), pelvis_fwd=V(1, 0, -0.30),
        chest_up=V(0.34, -0.05, 1), chest_fwd=V(1, 0, -0.34),
        neck_dir=V(0.35, -0.55, 1), head_up=V(0.15, -0.25, 1), head_fwd=V(1, 0.1, -0.05),
        # both legs around his waist from behind, shins come round the front of the hips, heels hooked INSIDE his thighs (hooks in), feet apart
        leg_L=dict(knee=V(0.20, 0.50, 1.02), ankle=V(0.235, 0.165, 0.80), toe_dir=V(0.25, 0.45, -1)),
        leg_R=dict(knee=V(0.20, -0.50, 1.02), ankle=V(0.235, -0.165, 0.80), toe_dir=V(0.25, -0.45, -1)),
        arm_L=dict(wrist=V(0, 0, 1), elbow=V(0, 0, 1)), arm_R=dict(wrist=V(0, 0, 1), elbow=V(0, 0, 1)),
    )
    ta = rig.Body('t', COLORS['A'], A); ja = ta.j
    if arms == 'seatbelt':
        clasp = front + V(0.03, 0.03, 0.02)
        # RIGHT arm over Da Shan's RIGHT shoulder, down across the chest
        A['arm_R'] = dict(wrist=clasp + V(0.0, -0.035, 0.03), elbow=jb['shoulder_R'] + V(0.16, 0.02, 0.12), hand_dir=V(-0.1, 1, -0.55), palm=V(-1, 0, 0))
        # LEFT arm under Da Shan's LEFT armpit, up across the chest
        A['arm_L'] = dict(wrist=clasp + V(0.02, 0.045, -0.03), elbow=jb['shoulder_L'] + V(0.10, 0.10, -0.42), hand_dir=V(-0.1, -1, 0.55), palm=V(-1, 0, 0))
        contacts = [('A.hand_L', 'A.hand_R'), ('A.hand_R', 'B.chest'), ('A.foot_L', 'B.thigh_L'), ('A.foot_R', 'B.thigh_R'), ('A.forearm_R', 'B.upper_arm_R'), ('A.head', 'B.head')]
    else:
        nb = jb['neck_base']; nmid = (nb + hb) / 2 + V(0, 0, 0.03)
        elbow_R = nmid + bcf * 0.115 + V(0, 0, -0.015)           # crook of the RIGHT elbow directly under the chin, in front of the throat
        # right forearm runs back along the LEFT side of the neck; right hand grips Logan's own LEFT biceps at Da Shan's left shoulder
        wrist_R = nmid + V(-0.075, 0.205, 0.035)
        A['arm_R'] = dict(elbow_at=elbow_R, wrist_at=wrist_R, hand_dir=V(-0.75, 0.6, 0.1), palm=V(0.3, -0.8, -0.3), style='fist')
        ta = rig.Body('t', COLORS['A'], A); ja = ta.j
        A['sh_off'] = {'R': tuple((nmid + V(-0.17, -0.165, 0.02)) - ja['shoulder_R']), 'L': tuple((nmid + V(-0.24, 0.25, 0.0)) - ja['shoulder_L'])}
        ta = rig.Body('t', COLORS['A'], A); ja = ta.j
        A['arm_R'] = dict(elbow_at=elbow_R, wrist_at=wrist_R, hand_dir=V(-0.75, 0.6, 0.1), palm=V(0.3, -0.8, -0.3), style='fist')
        # LEFT arm: upper arm forward-up beside the left side of the neck (the right hand sits on its biceps), elbow bent, forearm back up behind the head, palm FLAT on the back of the head
        back_head = hc_b - tb.hframe[1] * 0.11 * BB + V(0, 0.01, 0.03)
        el_L = ja['shoulder_L'] + V(0.26, 0.06, 0.07)
        A['arm_L'] = dict(elbow_at=el_L, wrist_at=back_head + V(-0.03, 0.09, -0.06), hand_dir=V(0.1, -1, 0.25), palm=V(1, 0, 0))
        contacts = [('A.hand_R', 'A.upper_arm_L'), ('A.hand_L', 'B.head'), ('A.forearm_R', 'B.neck'), ('A.upper_arm_R', 'B.neck'), ('A.foot_L', 'B.thigh_L'), ('A.foot_R', 'B.thigh_R'), ('A.head', 'B.head')]
    return A, B, contacts

def _back_take():
    A, B, contacts = _on_back('seatbelt')
    c = (0.0, 0, 1.15)
    cams = [cam('front_right', (4.0, -1.5, 1.45), c, 40), cam('front', (4.4, -0.2, 1.4), c, 40), cam('side_right', (0.4, -4.3, 1.4), c, 40), cam('rear_right', (-3.2, -2.6, 1.6), c, 40)]
    return dict(A=A, B=B, cams=cams, contacts=contacts)

def _rnc():
    A, B, contacts = _on_back('rnc')
    c = (0.0, 0, 1.45)
    cams = [cam('front_left', (3.3, 1.5, 1.95), c, 40), cam('front', (3.8, -0.1, 1.9), c, 40), cam('front_right', (3.3, -1.6, 1.9), c, 40),
            cam('side_left', (0.3, 3.6, 1.8), c, 40), cam('close_front_left', (1.75, 0.8, 1.95), (0.0, 0.02, 1.72), 40, fit=False)]
    return dict(A=A, B=B, cams=cams, contacts=contacts)

POSES = {'arm_drag': _arm_drag, 'back_take': _back_take, 'rnc': _rnc}
