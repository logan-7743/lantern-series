"""Usage: blender -b --python build.py -- <pose> [--preview] [--cams name,name]
Builds the pose, runs geometric checks, renders mask/depth/line per camera + contact sheet."""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
import bpy
from mathutils import Vector, Matrix
import numpy as np
import rig, poses
importlib.reload(rig); importlib.reload(poses)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
POSE = argv[0]
PREVIEW = '--preview' in argv
CAMS = None
if '--cams' in argv: CAMS = argv[argv.index('--cams') + 1].split(',')
W, H = (768, 512) if PREVIEW else (1536, 1024)
OUT = os.path.join(ROOT, 'renders', POSE)
os.makedirs(OUT, exist_ok=True)

# ---------- scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.resolution_x, scene.render.resolution_y = W, H
scene.render.resolution_percentage = 100
scene.render.dither_intensity = 0.0
fcoll = bpy.data.collections.new('fighters'); scene.collection.children.link(fcoll)
mcoll = bpy.data.collections.new('mat'); scene.collection.children.link(mcoll)

spec = poses.POSES[POSE]()
bodies = []
for key in ('A', 'B'):
    if key in spec:
        b = rig.Body(key, poses.COLORS[key], spec[key]); b.build(fcoll); bodies.append(b)

# floor / mat
bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, 0))
floor = bpy.context.active_object; floor.name = 'mat'
for c in floor.users_collection: c.objects.unlink(floor)
mcoll.objects.link(floor)
floor.color = (0.93, 0.93, 0.93, 1)

# ---------- checks ----------
report = {'pose': POSE, 'warnings': [], 'limbs': {}, 'penetration': [], 'triangle': None}
for b in bodies:
    report['warnings'] += b.warn
    names = list(b.parts)
    cnt = lambda pre: sum(1 for n in names if n.startswith(pre))
    report['limbs'][b.name] = dict(heads=cnt('head'), upper_arms=cnt('upper_arm'), forearms=cnt('forearm'),
                                   hands=cnt('hand'), thighs=cnt('thigh'), shins=cnt('shin'), feet=cnt('foot'))

ADJ = {('pelvis', 'abdomen'), ('abdomen', 'chest'), ('pelvis', 'chest'), ('chest', 'neck'), ('neck', 'head'),
       ('abdomen', 'neck')}
for s in 'LR':
    ADJ |= {('chest', f'upper_arm_{s}'), (f'upper_arm_{s}', f'forearm_{s}'), (f'forearm_{s}', f'hand_{s}'),
            ('pelvis', f'thigh_{s}'), (f'thigh_{s}', f'shin_{s}'), (f'shin_{s}', f'foot_{s}'),
            ('neck', f'upper_arm_{s}'), ('abdomen', f'thigh_{s}')}
def adjacent(a, b): return (a, b) in ADJ or (b, a) in ADJ

def sample_pts(prims):
    pts = []
    for pr in prims:
        pts += [v.co.copy() for v in pr.bm.verts]
    return pts

parts = [(b, n) for b in bodies for n in b.parts]
for i in range(len(parts)):
    for k in range(len(parts)):
        if i == k: continue
        (b1, n1), (b2, n2) = parts[i], parts[k]
        if b1 is b2 and adjacent(n1, n2): continue
        best = 0
        for q in sample_pts(b1.prims[n1]):
            d = max(pr.depth(q) for pr in b2.prims[n2])
            best = max(best, d)
        if best > 0.004:
            report['penetration'].append((f"{b1.name}.{n1}", f"{b2.name}.{n2}", round(best * 100, 1)))
# merge symmetric pairs: keep max
pen = {}
for a, b, d in report['penetration']:
    key = tuple(sorted((a, b))); pen[key] = max(pen.get(key, 0), d)
report['penetration'] = sorted([(a, b, d) for (a, b), d in pen.items()], key=lambda t: -t[2])

def seg_through_poly(p0, p1, poly):
    """Does segment p0-p1 pass through the (roughly planar) polygon? Fan-triangulate from centroid."""
    c = sum(poly, Vector()) / len(poly)
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        n = (a - c).cross(b - c)
        if n.length < 1e-9: continue
        d0, d1 = (p0 - c).dot(n), (p1 - c).dot(n)
        if d0 * d1 > 0: continue
        t = d0 / (d0 - d1); x = p0 + (p1 - p0) * t
        # barycentric inside test
        v0, v1, v2 = b - c, a - c, x - c
        d00, d01, d11, d20, d21 = v0.dot(v0), v0.dot(v1), v1.dot(v1), v2.dot(v0), v2.dot(v1)
        den = d00 * d11 - d01 * d01
        if abs(den) < 1e-12: continue
        v = (d11 * d20 - d01 * d21) / den; w = (d00 * d21 - d01 * d20) / den
        if v >= -0.02 and w >= -0.02 and v + w <= 1.02: return True
    return False

if spec.get('triangle'):
    A = next(b for b in bodies if b.name == 'A'); B = next(b for b in bodies if b.name == 'B')
    ch = spec['triangle']['choke_leg']; lk = 'L' if ch == 'R' else 'R'
    ja, jb = A.j, B.j
    hips_mid = (ja['hip_L'] + ja['hip_R']) / 2
    loop = [ja[f'hip_{lk}'], ja[f'hip_{ch}'], ja[f'knee_{ch}'], ja[f'ankle_{ch}'], ja[f'knee_{lk}']]
    tri = {}
    tri['neck_through_loop'] = seg_through_poly(jb['neck_base'], jb['head_base'] + (jb['head_top'] - jb['head_base']) * 0.5, loop)
    for s in 'LR':
        tri[f'B_arm_{s}_through_loop'] = seg_through_poly(jb[f'shoulder_{s}'], jb[f'elbow_{s}'], loop) or \
            seg_through_poly(jb[f'elbow_{s}'], jb[f'wrist_{s}'], loop) or seg_through_poly(jb['neck_base'], jb[f'shoulder_{s}'], loop)
    lock_gap = (ja[f'ankle_{ch}'] - ja[f'knee_{lk}']).length
    tri['ankle_to_locking_knee_cm'] = round(lock_gap * 100, 1)
    # closed = choke-leg ankle sits inside the V between the locking leg's thigh and shin, near the knee
    kv = ja[f'ankle_{ch}'] - ja[f'knee_{lk}']
    th = ja[f'hip_{lk}'] - ja[f'knee_{lk}']; sn = ja[f'ankle_{lk}'] - ja[f'knee_{lk}']
    knee_ang = th.angle(sn)
    inside_v = kv.angle(th) < knee_ang and kv.angle(sn) < knee_ang
    tri['locking_knee_angle_deg'] = round(math.degrees(knee_ang))
    tri['ankle_inside_knee_crook'] = inside_v
    tri['figure_four_closed'] = bool(inside_v and lock_gap < 0.17)
    # shin across back of neck: distance from choke shin segment to B neck segment
    def segdist(a0, a1, b0, b1, n=40):
        return min(((a0 + (a1 - a0) * (i / n)) - (b0 + (b1 - b0) * (k / n))).length for i in range(n + 1) for k in range(n + 1))
    tri['choke_shin_to_B_neck_cm'] = round(segdist(ja[f'knee_{ch}'], ja[f'ankle_{ch}'], jb['neck_base'], jb['head_base']) * 100, 1)
    tri['choke_shin_above_neck_back'] = None
    report['triangle'] = tri

# requested contacts: + = penetration depth (cm), - = gap (cm)
report['contacts'] = []
pmap = {f"{b.name}.{n}": (b, n) for b, n in parts}
for p1, p2 in spec.get('contacts', []):
    (b1, n1), (b2, n2) = pmap[p1], pmap[p2]
    v1 = max(max(pr.depth(q) for pr in b2.prims[n2]) for q in sample_pts(b1.prims[n1]))
    v2 = max(max(pr.depth(q) for pr in b1.prims[n1]) for q in sample_pts(b2.prims[n2]))
    report['contacts'].append((p1, p2, round(max(v1, v2) * 100, 1)))
print("REPORT", json.dumps(report, indent=1))
with open(os.path.join(OUT, 'check.json'), 'w') as f: json.dump(report, f, indent=1)

# ---------- cameras ----------
def add_cam(name, loc, target, lens):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_start = 0.05; cd.clip_end = 50
    co = bpy.data.objects.new(name, cd); scene.collection.objects.link(co)
    co.location = loc
    d = Vector(target) - Vector(loc)
    co.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return co

from bpy_extras.object_utils import world_to_camera_view
ALLV = [ob.matrix_world @ v.co for b in bodies for ob in b.parts.values() for v in ob.data.vertices][::7]
def fit_cam(co, target, fill=0.86):
    """Keep the view direction; pan and dolly so the fighters' bbox fills `fill` of the frame."""
    d = (Vector(target) - co.location).normalized()
    q = d.to_track_quat('-Z', 'Y'); R = q.to_matrix()
    tx = 18.0 / co.data.lens; ty = tx * H / W
    loc = co.location.copy()
    for it in range(30):
        xs, ys = [], []
        for p in ALLV:
            v = R.transposed() @ (p - loc)
            z = max(-v.z, 0.05)
            xs.append(v.x / z / tx); ys.append(v.y / z / ty)
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        ext = max((max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2)
        dist = (Vector(target) - loc).dot(d)
        loc += R @ Vector((cx * tx * dist * 0.8, cy * ty * dist * 0.8, 0))
        loc -= d * dist * (ext / fill - 1) * 0.7
        loc.z = max(loc.z, 0.08)
    co.location = loc
    co.rotation_euler = q.to_euler()

cams = []
for c in spec['cams']:
    co = add_cam(c['name'], c['loc'], c['target'], c.get('lens', 35))
    if c.get('fit', True):
        fit_cam(co, c['target'], c.get('fill', 0.86))
    cams.append(co)
if CAMS: cams = [c for c in cams if c.name in CAMS]

def set_view(raw=True):
    vs = scene.view_settings
    try: vs.view_transform = 'Raw' if raw else 'Standard'
    except TypeError: vs.view_transform = 'Standard'
    vs.look = 'None'; vs.exposure = 0; vs.gamma = 1

world = bpy.data.worlds.new('W'); scene.world = world

def depth_range(cam):
    M = cam.matrix_world.inverted()
    zs = []
    for b in bodies:
        for ob in b.parts.values():
            for v in ob.data.vertices:
                zs.append(-(M @ (ob.matrix_world @ v.co)).z)
    return min(zs), max(zs)

def mk_emit_mat(name, color=None, depth=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    nt.links.new(em.outputs[0], out.inputs['Surface'])
    if color is not None:
        em.inputs['Color'].default_value = (*color, 1)
    else:
        cdn = nt.nodes.new('ShaderNodeCameraData'); mr = nt.nodes.new('ShaderNodeMapRange')
        mr.clamp = True
        mr.inputs['From Min'].default_value = depth[0]; mr.inputs['From Max'].default_value = depth[1]
        mr.inputs['To Min'].default_value = 1.0; mr.inputs['To Max'].default_value = 0.08
        nt.links.new(cdn.outputs['View Z Depth'], mr.inputs['Value'])
        nt.links.new(mr.outputs['Result'], em.inputs['Color'])
    return m

def set_world(rgb):
    world.use_nodes = True
    bg = world.node_tree.nodes.get('Background')
    bg.inputs['Color'].default_value = (*rgb, 1); bg.inputs['Strength'].default_value = 1
    world.color = rgb

def render(path):
    scene.render.filepath = path
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    bpy.ops.render.render(write_still=True)

TMP = '/private/tmp/claude-501/s/727487045136/scratchpad/s4tmp/poseref_tmp'; os.makedirs(TMP, exist_ok=True)

def load_px(path):
    img = bpy.data.images.load(path, check_existing=False)
    img.colorspace_settings.name = 'Non-Color'
    w, h = img.size
    a = np.empty(w * h * 4, np.float32); img.pixels.foreach_get(a)
    bpy.data.images.remove(img)
    return a.reshape(h, w, 4)[::-1]          # top-down rows

def save_px(path, rgb):
    h, w = rgb.shape[:2]
    img = bpy.data.images.new('tmp_save', w, h, alpha=False)
    img.colorspace_settings.name = 'Non-Color'
    a = np.ones((h, w, 4), np.float32); a[..., :3] = rgb
    img.pixels.foreach_set(a[::-1].ravel())
    img.filepath_raw = path; img.file_format = 'PNG'; img.save()
    bpy.data.images.remove(img)

def label_px(text, w, h, size=0.5):
    """Render a text strip with Blender's text object (black on white)."""
    sc = bpy.data.scenes.new('label'); sc.render.engine = 'BLENDER_WORKBENCH'
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100
    sc.display.shading.light = 'FLAT'; sc.display.shading.color_type = 'OBJECT'
    sc.view_settings.view_transform = 'Standard'
    wd = bpy.data.worlds.new('lw'); wd.color = (1, 1, 1); sc.world = wd
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = text; cu.size = size; cu.align_y = 'CENTER'
    to = bpy.data.objects.new('t', cu); sc.collection.objects.link(to); to.color = (0, 0, 0, 1)
    cd = bpy.data.cameras.new('lc'); cd.type = 'ORTHO'; cd.ortho_scale = w / h
    co = bpy.data.objects.new('lc', cd); sc.collection.objects.link(co); sc.camera = co
    co.location = (w / h / 2 - 0.15, 0, 5)
    to.location = (0, 0, 0)
    p = os.path.join(TMP, 'label.png'); sc.render.filepath = p
    sc.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True, scene=sc.name)
    bpy.data.scenes.remove(sc)
    return load_px(p)[..., :3]

out_files = []
for cam in cams:
    scene.camera = cam
    base = os.path.join(OUT, f"{POSE}__{cam.name}")
    # MASK
    scene.render.engine = 'BLENDER_WORKBENCH'
    sh = scene.display.shading
    sh.light = 'FLAT'; sh.color_type = 'OBJECT'; sh.show_object_outline = False
    sh.show_cavity = False; sh.show_shadows = False; sh.show_specular_highlight = False
    scene.display.render_aa = '8'
    set_view(raw=True); set_world((1, 1, 1))
    scene.view_layers[0].material_override = None
    scene.render.use_freestyle = False
    render(base + "__mask.png")
    if PREVIEW: out_files.append(base + "__mask.png"); continue
    # DEPTH
    scene.render.engine = 'BLENDER_EEVEE'
    z0, z1 = depth_range(cam)
    pad = (z1 - z0) * 0.05
    scene.view_layers[0].material_override = mk_emit_mat('depth', depth=(z0 - pad, z1 + pad))
    set_world((0, 0, 0)); set_view(raw=True)
    render(base + "__depth.png")
    # LINE
    scene.view_layers[0].material_override = mk_emit_mat('white', color=(1, 1, 1))
    set_world((1, 1, 1))
    floor.hide_render = True
    scene.render.use_freestyle = True
    scene.render.line_thickness_mode = 'ABSOLUTE'; scene.render.line_thickness = 1.0
    vl = scene.view_layers[0]; vl.use_freestyle = True
    fs = vl.freestyle_settings
    fs.crease_angle = math.radians(120); fs.use_smoothness = True
    ls = fs.linesets[0] if len(fs.linesets) else fs.linesets.new('L')
    ls.select_by_collection = True; ls.collection = fcoll
    ls.select_silhouette = True; ls.select_border = True; ls.select_contour = True
    ls.select_external_contour = True; ls.select_crease = False
    if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new('LS')
    ls.linestyle.color = (0, 0, 0); ls.linestyle.thickness = 4.0 if W > 1000 else 2.5
    ls.linestyle.chaining = 'PLAIN'; ls.linestyle.use_same_object = False
    render(base + "__line_fs.png")
    floor.hide_render = False
    scene.render.use_freestyle = False
    # ID pass (unique flat colour per part, no AA) -> part-boundary edges, merged with Freestyle to close its gaps
    scene.view_layers[0].material_override = None
    scene.render.engine = 'BLENDER_WORKBENCH'; scene.display.render_aa = 'OFF'
    saved = {}
    for idx, (b, n) in enumerate(parts):
        ob = b.parts[n]; saved[ob.name] = tuple(ob.color)
        ob.color = (((idx * 37) % 251 + 3) / 255, ((idx * 91) % 241 + 7) / 255, (idx + 1) / 255, 1)
    floor.color = (0, 0, 0, 1); set_world((0, 0, 0)); set_view(raw=True)
    idp = os.path.join(TMP, f"{POSE}__{cam.name}__id.png"); render(idp)
    for b, n in parts: b.parts[n].color = saved[b.parts[n].name]
    floor.color = (0.93, 0.93, 0.93, 1)
    ida = load_px(idp)[..., :3]
    idk = (ida[..., 0] * 255).round() * 65536 + (ida[..., 1] * 255).round() * 256 + (ida[..., 2] * 255).round()
    e = np.zeros(idk.shape, bool)
    e[:, 1:] |= idk[:, 1:] != idk[:, :-1]; e[1:, :] |= idk[1:, :] != idk[:-1, :]
    e2 = e.copy(); e2[1:, :] |= e[:-1, :]; e2[:, 1:] |= e[:, :-1]          # ~2-3 px lines
    fsl = load_px(base + "__line_fs.png")[..., :3].mean(-1)
    line = np.minimum(fsl, np.where(e2, 0.0, 1.0))
    save_px(base + "__line.png", np.repeat(line[..., None], 3, -1))
    os.remove(base + "__line_fs.png")
    out_files += [base + s for s in ("__mask.png", "__depth.png", "__line.png")]

if not PREVIEW and not CAMS:
    # contact sheet: one row per camera: mask | depth | line (half size), labelled
    cw, ch = W // 2, H // 2
    rows = [label_px(f"{POSE}    A = Logan (blues)   B = Da Shan (reds)    lighter/cyan/orange = LEFT limbs, darker/navy/maroon = RIGHT limbs", cw * 3, 70, 0.42)]
    for cam in cams:
        base = os.path.join(OUT, f"{POSE}__{cam.name}")
        cells = []
        for kind in ('mask', 'depth', 'line'):
            a = load_px(base + f"__{kind}.png")[..., :3]
            a = a.reshape(ch, 2, cw, 2, 3).mean((1, 3))
            a[:2, :] = 0.5; a[:, :2] = 0.5
            cells.append(a)
        rows.append(label_px(f"camera: {cam.name}        MASK (flat per-limb colour)  |  DEPTH (near = white)  |  LINE ART", cw * 3, 50, 0.38))
        rows.append(np.concatenate(cells, 1))
    sheet = np.concatenate(rows, 0)
    save_px(os.path.join(OUT, f"{POSE}__contact_sheet.png"), sheet)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT, 'blend', f'{POSE}.blend'))
print("DONE", out_files)
