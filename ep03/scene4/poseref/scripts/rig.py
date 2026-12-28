"""Procedural mannequin: joints solved in Python (FK torso + analytic 2-bone IK limbs),
then built in Blender as an armature with named bones and capsule/ellipsoid meshes
parented to those bones. Units: metres, Z up, mat at z=0. Adult male ~1.78 m."""
import math
import bpy, bmesh
from mathutils import Vector, Matrix

V = lambda *a: Vector(a)

# ---- proportions (1.78 m adult male) ----
L = dict(
    hip_w=0.095, hip_drop=0.07,          # hip joints relative to pelvis centre
    lumbar=0.20, chest=0.30,             # pelvis->spine_mid, spine_mid->neck base
    sh_w=0.19, sh_drop=0.04,             # shoulder joints relative to neck base
    neck=0.10, head=0.23,
    uarm=0.30, farm=0.27, hand=0.18,
    thigh=0.43, shin=0.42, ankle_h=0.07,
)

def nrm(v):
    v = Vector(v)
    return v.normalized()

def frame(up, fwd):
    up = nrm(up)
    fwd = Vector(fwd)
    fwd = (fwd - up * fwd.dot(up)).normalized()
    left = up.cross(fwd).normalized()     # character's own left
    return up, fwd, left

def ik2(root, target, a, b, hint):
    """Two-bone IK. Returns (mid, end, reach_error). hint = rough point where mid joint should be."""
    root, target, hint = Vector(root), Vector(target), Vector(hint)
    d_vec = target - root
    d = d_vec.length
    err = 0.0
    dmax = (a + b) * 0.9995
    dmin = abs(a - b) + 1e-4
    if d > dmax:
        err = d - dmax; d = dmax
    if d < dmin:
        err = dmin - d; d = dmin
    u = d_vec.normalized()
    p = hint - root
    p = (p - u * p.dot(u))
    if p.length < 1e-6:
        p = u.orthogonal()
    p.normalize()
    cosA = (a * a + d * d - b * b) / (2 * a * d)
    cosA = max(-1, min(1, cosA))
    sinA = math.sqrt(1 - cosA * cosA)
    mid = root + a * (cosA * u + sinA * p)
    end = root + d * u
    return mid, end, err


def aim2(root, mid_at, end_at, a, b):
    """FK by aiming: mid joint = root + a*dir(mid_at), end = mid + b*dir(end_at - mid)."""
    root = Vector(root)
    mid = root + (Vector(mid_at) - root).normalized() * a
    end = mid + (Vector(end_at) - mid).normalized() * b
    return mid, end


class Body:
    """params:
      pelvis: Vector; pelvis_up, pelvis_fwd; chest_up, chest_fwd; neck_dir; head_up, head_fwd
      shrug: {'L':m,'R':m}
      arm_L/arm_R: dict(wrist, elbow, hand_dir, palm, style('open'|'fist'))
      leg_L/leg_R: dict(ankle, knee, toe_dir)
    """
    def __init__(self, name, colors, p):
        self.name, self.colors, self.p = name, colors, p
        self.s = p.get('scale', 1.0); self.b = p.get('bulk', self.s)     # ep03: per-body height scale and limb/torso thickness
        self.solve()

    def solve(self):
        p = self.p
        j = {}
        L = {k: v * self.s for k, v in globals()['L'].items()}
        self.warn = []
        P = Vector(p['pelvis'])
        pu, pf, pl = frame(p['pelvis_up'], p['pelvis_fwd'])
        self.pframe = (pu, pf, pl)
        j['pelvis'] = P
        j['spine_mid'] = P + pu * L['lumbar']
        cu, cf, cl = frame(p['chest_up'], p['chest_fwd'])
        self.cframe = (cu, cf, cl)
        j['neck_base'] = j['spine_mid'] + cu * L['chest']
        nd = nrm(p['neck_dir'])
        j['head_base'] = j['neck_base'] + nd * L['neck']
        hu, hf, hl = frame(p['head_up'], p['head_fwd'])
        self.hframe = (hu, hf, hl)
        j['head_top'] = j['head_base'] + hu * L['head']
        sh = p.get('shrug', {})
        for s, sg in (('L', 1), ('R', -1)):
            j['hip_' + s] = P + pl * (sg * L['hip_w']) - pu * L['hip_drop']
            j['shoulder_' + s] = j['neck_base'] + cl * (sg * L['sh_w']) - cu * (L['sh_drop'] - sh.get(s, 0.0)) + Vector(p.get('sh_off', {}).get(s, (0, 0, 0)))
            a = p['arm_' + s]
            if 'elbow_at' in a:
                el, wr = aim2(j['shoulder_' + s], a['elbow_at'], a['wrist_at'], L['uarm'], L['farm']); e = 0
            else:
                el, wr, e = ik2(j['shoulder_' + s], a['wrist'], L['uarm'], L['farm'], a['elbow'])
            if e > 0.005: self.warn.append(f"{self.name} arm_{s} misses target by {e*100:.1f} cm")
            j['elbow_' + s], j['wrist_' + s] = el, wr
            lg = p['leg_' + s]
            if 'knee_at' in lg:
                kn, an = aim2(j['hip_' + s], lg['knee_at'], lg['ankle_at'], L['thigh'], L['shin']); e = 0
            else:
                kn, an, e = ik2(j['hip_' + s], lg['ankle'], L['thigh'], L['shin'], lg['knee'])
            if e > 0.005: self.warn.append(f"{self.name} leg_{s} misses target by {e*100:.1f} cm")
            j['knee_' + s], j['ankle_' + s] = kn, an
            # hand
            hd = nrm(a.get('hand_dir', wr - el))
            j['hand_tip_' + s] = wr + hd * (L['hand'] if a.get('style', 'open') == 'open' else 0.11 * self.s)
            # foot
            td = nrm(lg.get('toe_dir', V(0, 0, 0) + pf))
            j['toe_' + s] = an + td * 0.20 * self.s
        self.j = j

    # ---------- Blender build ----------
    def build(self, coll):
        global BULK
        BULK = self.b
        j, p = self.j, self.p
        arm_data = bpy.data.armatures.new(self.name + "_rig")
        arm = bpy.data.objects.new(self.name + "_rig", arm_data)
        coll.objects.link(arm)
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode='EDIT')
        eb = arm_data.edit_bones
        def bone(n, h, t, parent=None, roll_up=None):
            b = eb.new(n); b.head = h; b.tail = t
            if parent: b.parent = eb[parent]; b.use_connect = False
            return b
        bone('pelvis', j['pelvis'], j['spine_mid'])
        bone('spine', j['spine_mid'], j['neck_base'], 'pelvis')
        bone('neck', j['neck_base'], j['head_base'], 'spine')
        bone('head', j['head_base'], j['head_top'], 'neck')
        for s in 'LR':
            bone(f'clavicle.{s}', j['neck_base'], j[f'shoulder_{s}'], 'spine')
            bone(f'upper_arm.{s}', j[f'shoulder_{s}'], j[f'elbow_{s}'], f'clavicle.{s}')
            bone(f'forearm.{s}', j[f'elbow_{s}'], j[f'wrist_{s}'], f'upper_arm.{s}')
            bone(f'hand.{s}', j[f'wrist_{s}'], j[f'hand_tip_{s}'], f'forearm.{s}')
            bone(f'hip.{s}', j['pelvis'], j[f'hip_{s}'], 'pelvis')
            bone(f'thigh.{s}', j[f'hip_{s}'], j[f'knee_{s}'], f'hip.{s}')
            bone(f'shin.{s}', j[f'knee_{s}'], j[f'ankle_{s}'], f'thigh.{s}')
            bone(f'foot.{s}', j[f'ankle_{s}'], j[f'toe_{s}'], f'shin.{s}')
        bpy.ops.object.mode_set(mode='OBJECT')
        self.arm = arm
        self.parts = {}
        C = self.colors
        pu, pf, pl = self.pframe; cu, cf, cl = self.cframe; hu, hf, hl = self.hframe
        # torso
        self._part('pelvis', [ellipsoid(j['pelvis'] - pu * 0.02, (pl, pf, pu), (0.165, 0.105, 0.11))], C['torso'], 'pelvis')
        mid_f = (pf + cf).normalized(); mid_u = (pu + cu).normalized()
        mu, mf, ml = frame(mid_u, mid_f)
        self._part('abdomen', [ellipsoid(j['spine_mid'] + mu * 0.02, (ml, mf, mu), (0.145, 0.10, 0.13))], C['torso'], 'spine')
        self._part('chest', [ellipsoid(j['spine_mid'] + cu * 0.17, (cl, cf, cu), (0.175, 0.115, 0.165))], C['torso'], 'spine')
        self._part('neck', [capsule(j['neck_base'] - (j['head_base'] - j['neck_base']) * 0.3, j['head_base'] + hu * 0.03, 0.055, 0.05)], C['torso'], 'neck')
        hc = j['head_base'] + hu * 0.115 * self.s
        self._part('head', [ellipsoid(hc, (hl, hf, hu), (0.075, 0.095, 0.115)),
                            ellipsoid(hc + hf * 0.09 * BULK - hu * 0.005, (hl, hf, hu), (0.014, 0.022, 0.028))],  # nose = facing cue
                   C['head'], 'head')
        for s, sg in (('L', 1), ('R', -1)):
            ac, lc = C['arm_' + s], C['leg_' + s]
            a = p['arm_' + s]
            self._part(f'upper_arm_{s}', [sphere(j[f'shoulder_{s}'], 0.058),
                                         capsule(j[f'shoulder_{s}'], j[f'elbow_{s}'], 0.05, 0.04)], ac, f'upper_arm.{s}')
            self._part(f'forearm_{s}', [capsule(j[f'elbow_{s}'], j[f'wrist_{s}'], 0.042, 0.03)], ac, f'forearm.{s}')
            self._part(f'hand_{s}', hand(j[f'wrist_{s}'], j[f'hand_tip_{s}'], a.get('palm', -cf), sg, a.get('style', 'open')), ac, f'hand.{s}')
            self._part(f'thigh_{s}', [capsule(j[f'hip_{s}'], j[f'knee_{s}'], 0.08, 0.055)], lc, f'thigh.{s}')
            self._part(f'shin_{s}', [capsule(j[f'knee_{s}'], j[f'ankle_{s}'], 0.05, 0.035)], lc, f'shin.{s}')
            self._part(f'foot_{s}', foot(j[f'ankle_{s}'], j[f'toe_{s}'], j[f'knee_{s}']), lc, f'foot.{s}')
        BULK = 1.0
        return arm

    def _part(self, pname, bms, color, bone_name):
        me = bpy.data.meshes.new(f"{self.name}_{pname}")
        bm = bmesh.new()
        self.prims = getattr(self, 'prims', {})
        self.prims[pname] = bms
        for pr in bms:
            b = pr.bm
            tmp = bpy.data.meshes.new("tmp"); b.to_mesh(tmp)
            bm.from_mesh(tmp); bpy.data.meshes.remove(tmp)
        bm.to_mesh(me); bm.free()
        for poly in me.polygons: poly.use_smooth = True
        ob = bpy.data.objects.new(f"{self.name}_{pname}", me)
        self.arm.users_collection[0].objects.link(ob)
        ob.color = (*color, 1.0)
        mat = bpy.data.materials.new(f"{self.name}_{pname}_mat")
        mat.diffuse_color = (*color, 1.0)
        me.materials.append(mat)
        ob.parent = self.arm; ob.parent_type = 'BONE'; ob.parent_bone = bone_name
        bn = self.arm.data.bones[bone_name]
        M = self.arm.matrix_world @ bn.matrix_local @ Matrix.Translation((0, bn.length, 0))
        ob.matrix_parent_inverse = M.inverted()
        ob["fighter"] = self.name; ob["part"] = pname
        self.parts[pname] = ob
        return ob


# ---------- mesh primitives (bmesh in world coordinates) ----------
def _basis(z):
    z = z.normalized(); x = z.orthogonal().normalized(); y = z.cross(x)
    return x, y, z

class Prim:
    def __init__(self, bm, kind, **kw):
        self.bm, self.kind, self.kw = bm, kind, kw
    def depth(self, q):
        """>0 if point q is inside this primitive (approx penetration depth in m)."""
        q = Vector(q); k = self.kw
        if self.kind == 'cap':
            p0, p1, r0, r1 = k['p0'], k['p1'], k['r0'], k['r1']
            ax = p1 - p0; L2 = max(ax.length_squared, 1e-9)
            t = max(0.0, min(1.0, (q - p0).dot(ax) / L2))
            r = r0 + (r1 - r0) * t
            return r - (q - (p0 + ax * t)).length
        else:
            c, axes, rad = k['c'], k['axes'], k['rad']
            d = q - c
            s = math.sqrt(sum((d.dot(a) / r) ** 2 for a, r in zip(axes, rad)))
            return (1 - s) * min(rad)

BULK = 1.0
def capsule(p0, p1, r0, r1, seg=48, ring=12):
    p0, p1 = Vector(p0), Vector(p1); r0, r1 = r0 * BULK, r1 * BULK
    return Prim(_capsule(p0, p1, r0, r1, seg, ring), 'cap', p0=p0, p1=p1, r0=r0, r1=r1)

def _capsule(p0, p1, r0, r1, seg, ring):
    ax = p1 - p0; Ln = ax.length
    x, y, z = _basis(ax if Ln > 1e-6 else Vector((0, 0, 1)))
    bm = bmesh.new()
    rows = []
    # bottom hemisphere (r0), cylinder, top hemisphere (r1)
    prof = []
    for i in range(ring + 1):
        t = -math.pi / 2 + (math.pi / 2) * i / ring
        prof.append((p0 + z * (r0 * math.sin(t)), r0 * math.cos(t)))
    for i in range(ring + 1):
        t = (math.pi / 2) * i / ring
        prof.append((p1 + z * (r1 * math.sin(t)), r1 * math.cos(t)))
    for c, r in prof:
        row = []
        for k in range(seg):
            a = 2 * math.pi * k / seg
            row.append(bm.verts.new(c + (x * math.cos(a) + y * math.sin(a)) * r))
        rows.append(row)
    for a_, b_ in zip(rows[:-1], rows[1:]):
        for k in range(seg):
            v = [a_[k], a_[(k + 1) % seg], b_[(k + 1) % seg], b_[k]]
            if len(set(v)) == 4:
                try: bm.faces.new(v)
                except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    return bm

def ellipsoid(c, axes, radii, seg=64, ring=32):
    radii = tuple(r * BULK for r in radii)
    ax3 = [Vector(a).normalized() for a in axes]
    return Prim(_ellipsoid(c, axes, radii, seg, ring), 'ell', c=Vector(c), axes=ax3, rad=radii)

def _ellipsoid(c, axes, radii, seg, ring):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ring, radius=1.0)
    ax, ay, az = [Vector(a).normalized() for a in axes]
    M = Matrix((
        (ax.x * radii[0], ay.x * radii[1], az.x * radii[2], c[0]),
        (ax.y * radii[0], ay.y * radii[1], az.y * radii[2], c[1]),
        (ax.z * radii[0], ay.z * radii[1], az.z * radii[2], c[2]),
        (0, 0, 0, 1)))
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts)
    return bm

def sphere(c, r):
    return ellipsoid(c, (V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)), (r, r, r), 40, 20)

def hand(wrist, tip, palm, sg, style):
    """Mitt + separate thumb. palm = direction the palm faces. sg=+1 left hand, -1 right hand."""
    wrist, tip = Vector(wrist), Vector(tip)
    d = (tip - wrist).normalized()
    n = Vector(palm); n = (n - d * n.dot(d)).normalized()       # palm normal
    side = d.cross(n) * (-sg)                                        # thumb side (anatomical)
    # for a left hand with palm facing n and fingers along d, thumb is on d x n ... sign chosen per hand
    if style == 'fist':
        Ln = 0.11
        mitt = ellipsoid(wrist + d * 0.055, (side, n, d), (0.048, 0.042, 0.058))
        th = capsule(wrist + d * 0.03 + side * 0.035 + n * 0.015, wrist + d * 0.07 + side * 0.01 + n * 0.035, 0.014, 0.013)
    else:
        mitt = ellipsoid(wrist + d * 0.09, (side, n, d), (0.045, 0.019, 0.095))
        th = capsule(wrist + d * 0.03 + side * 0.035 + n * 0.012, wrist + d * 0.085 + side * 0.07 + n * 0.022, 0.015, 0.012)
    return [mitt, th]

def foot(ankle, toe, knee):
    ankle, toe, knee = Vector(ankle), Vector(toe), Vector(knee)
    d = (toe - ankle).normalized()
    up = (knee - ankle); up = (up - d * up.dot(d)).normalized()
    side = d.cross(up)
    heel = ankle - d * 0.05 - up * 0.045
    toe_p = ankle + d * 0.20 - up * 0.05
    c = (heel + toe_p) / 2
    return [ellipsoid(c, (side, d, up), (0.045, 0.135, 0.04)), sphere(ankle, 0.04)]
