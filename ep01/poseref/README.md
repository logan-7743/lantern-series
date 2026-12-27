# Fight-scene 3D pose references (ep01)

Built in headless Blender 5.3 with a procedural mannequin. No assets were downloaded and no image APIs were called.

```
scripts/rig.py     mannequin: FK torso + analytic 2-bone IK limbs -> armature with named bones,
                   capsule/ellipsoid meshes parented to the bones, mitt hands with a separate thumb
scripts/poses.py   pose definitions + cameras (world: Z up, mat at z=0, metres)
scripts/build.py   build -> geometric checks -> renders -> contact sheet -> .blend
renders/<pose>/    <pose>__<camera>__{mask,depth,line}.png (1536x1024), <pose>__contact_sheet.png, check.json
blend/<pose>.blend open in Blender to tweak (move the bones and the meshes follow)
```

Re-run one pose with `blender -b --python scripts/build.py -- <pose>`. Add `--preview` for quick half-resolution masks only.

## Mannequin and colour legend
- About 1.78 m adult male. Thigh 0.43, shin 0.42, upper arm 0.30, forearm 0.27, hand 0.18, head 0.23 (all in m).
- Bones: pelvis, spine, neck, head, and per side clavicle, upper_arm, forearm, hand, hip, thigh, shin, foot.
- Hands are mitts with a separate thumb. Punching hands are fists. The head has a small nose bump, so you can see which way the face points.

| part | A = Logan (blues) | B = 阿彪 (reds) |
|---|---|---|
| torso / neck | mid blue | red |
| head | pale blue | pale pink |
| LEFT arm | cyan | orange |
| RIGHT arm | navy | maroon |
| LEFT leg | light periwinkle | pink |
| RIGHT leg | purple / indigo | crimson-magenta |

Mask colours are written raw (no colour transform), so the RGB values in `scripts/poses.py` `COLORS` are the exact pixel colours. The mat is pale grey (0.93) and the background is white. Depth is normalised per camera (near = white, far = dark, background = black). Line art is Freestyle contours merged with part-boundary edges taken from a flat ID pass, which closes Freestyle's gaps. Expect thin seam lines at the joints.

## Verification (automated, in `renders/<pose>/check.json`; every render was also viewed)
Limb counts come from the built mesh parts. Interpenetration is measured analytically on every pair of non-adjacent parts (vertex samples against the capsule and ellipsoid volumes). Reported values are maximum depths. Anything at 2.5 cm or less is the intended squeeze or contact between soft bodies, not a clipping error.

### ⚠ Anatomy correction for the triangle (read this)
The brief asked for **B's right arm inside** together with **A's left shin across the back of the neck**. Those two don't go together in a real triangle. The choking leg's thigh has to lie against the side of the neck where the arm is **out**. With B's right arm in and his left arm out (and B facing A), that thigh is **A's right**.

The renders keep the story-critical part: B's RIGHT arm is trapped inside and his LEFT hand taps. So they use the correct legs: **A's right shin crosses the back of B's neck, and A's right ankle is locked in the crook of A's left knee**, with A's left shin hanging down B's right flank.

If the story really needs A's left leg as the choking leg, mirror the pose: B's LEFT arm goes inside and his RIGHT hand taps. Don't combine the two versions in a prompt.

### 1. philly_shell (cameras: side_front, over_B_shoulder, low_dramatic)
- Limbs: A has 2 arms and 2 legs, B has 2 arms and 2 legs, one head each.
- A is in an orthodox, bladed stance, leaning back and to his right (the roll). His lead (left) shoulder is raised about 6.5 cm, up to chin height. His left forearm runs across his belly (1.5 cm off it), and his right fist is at his chin/cheek.
- B's right straight glances 0.4 cm over A's raised left shoulder and passes 3 cm from his head, so the punch is rolled, not landed.
- Interpenetration: none.
- B's lead foot target is 1.4 cm short of the floor point (cosmetic only).

### 2. double_leg (cameras: side_right, rear_3q, low_dramatic)
- Limbs: 2 arms and 2 legs each.
- A's lead (left) knee is down between B's feet, and his rear (right) leg drives back on the ball of the foot.
- A's head is pressed to B's right hip/waist (1.5 cm contact). His arms wrap around both of B's thighs, and his hands clasp behind B's thighs (the hands overlap each other by about 2.9 cm, which is the clasp).
- B is upright and up on his toes, hands on A's back.
- Interpenetration: none other than the clasp and the head contact.
- Note: A's head sits on B's hip/flank, not high on the ribs. A's forearms run 7 to 10 cm outside B's thighs, so the wrap reads as a loose hug rather than a tight one.

### 3. flying_triangle_entry (cameras: side_left, side_right, low_dramatic)
- Limbs: 2 arms and 2 legs each.
- B stands on his left leg with his RIGHT knee raised. A is airborne.
- A's LEFT foot is planted on top of B's raised right thigh (0.2 cm contact). A's RIGHT leg swings up over B's LEFT shoulder toward his neck (8.8 cm still to go, mid-swing). This is the same choking leg as the locked triangle.
- A's hands are wrapped around the back of B's neck (1.2 cm off it). B grips A's legs and hip.
- Interpenetration: only A's own right arm against his right leg (≤1.3 cm).

### 4. triangle_locked (cameras: front_left_high, top_down, right_high, low_dramatic) — the key pose
- Limbs: A has 2 arms and 2 legs, B has 2 arms and 2 legs, one head each.
- **Inside the triangle:** B's RIGHT arm. The topological test (segment passes through the leg-loop polygon) gives `B_arm_R_through_loop = true`. His upper arm is pinned along the right side of his own head and neck, and his forearm crosses under his face.
- **Outside the triangle:** B's LEFT arm (`B_arm_L_through_loop = false`). It is free, and its palm is on the outside of A's right thigh, tapping (1.2 cm off).
- **Neck:** inside the loop (`neck_through_loop = true`). A's right shin crosses the back of B's neck (1.3 cm gap), and A's right thigh squeezes the left side of B's neck (1.1 cm squeeze).
- **Figure-four is closed.** A's right ankle sits inside the crook of A's left knee: 14 cm from the knee joint, inside the 71° angle between thigh and shin, with the right foot pressing the left thigh by 2.1 cm.
- **Hands:** both of A's hands are on the back of B's head (0.1 and 0.7 cm contact), pulling it down. A is on his upper back with his hips raised, and B is on his knees with his posture broken.
- **Interpenetration:** all values are 2.5 cm or less, and all are intended squeezes. They are thigh→head and neck (the choke), foot→thigh and calf (the lock), left thigh→trapped arm (the squeeze), shin→B's upper back, and A's right hand→A's own thigh at 1.5 cm.
- **Best angles to read it:** `top_down` (shin across the neck plus the figure-four), `front_left_high` (the trapped arm next to the head, and the lock), and `right_high` (the free arm tapping outside the leg).

### 5. triangle_side_view (cameras: side_left_close, side_left_low_close, side_right_close)
- Same geometry and the same checks as triangle_locked, framed as tight side close-ups for the anime shot.
- From the LEFT side you see A's left leg's inverted-V over the locked right foot, plus the maroon trapped arm along B's head. From the RIGHT side you see the orange free hand tapping A's purple choking thigh.
- B's face is mostly hidden by A's left leg from the left side. That is physically correct; use the right side for B's face.

### 6. calf_kick (bonus; cameras: side_front, behind_A_low, calf_close)
- Limbs: 2 arms and 2 legs each.
- B's right shin lands on the outside and back of A's lead (left) calf (0.2 cm gap, with the instep 0.3 cm in contact). B pivots on his left foot and his right arm swings back.
- Interpenetration: none.

## How the image-generation step should use these
1. **Pick one camera per shot** and pass both its `__mask.png` and `__line.png` as edit/reference images. Add `__depth.png` too if the endpoint accepts a depth or structure image.
2. **The mask carries the structure:** which limb is which, and who is in front. Tell the model the colours are a guide only: "blue mannequin = Logan, red mannequin = 阿彪; cyan/orange are LEFT limbs, navy/maroon are RIGHT limbs; render as real anime characters in their outfits, keep exact pose and overlap order".
3. **The line art carries the silhouette and composition.** Ask the model to keep the outline and the camera angle.
4. **Name the limbs explicitly in the prompt**, every time. For the triangle:
   > "Logan lies on his back on the mat locking a triangle choke. 阿彪's RIGHT arm is trapped INSIDE the triangle, pinned across his own neck; his LEFT arm is OUTSIDE, free, tapping Logan's thigh. Logan's RIGHT shin is across the back of 阿彪's neck, Logan's right ankle hooked behind his LEFT knee (closed figure-four). Logan's two hands pull 阿彪's head down. Exactly two arms and two legs per person; four arms and four legs in total, each attached to the correct shoulder or hip."
5. **Verify the output** the same way these were verified: count limbs at 100% zoom, check which arm is inside the loop, and check that the figure-four is closed. If the model drifts, crop to the triangle region and edit only that region, using the matching crop of the mask as reference.
6. These are mannequins. Body shape, clothes and faces come from the character references. Take only the pose, overlap order and camera angle from these images.
