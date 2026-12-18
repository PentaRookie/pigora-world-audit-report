# CREATURE-002 Technical Art Phase 2:
# Commercial Cute Stylized Quad-Mesh Modular Parts + Canonical 27-Bone Shared Rig + 10 NLA Animations + PBR Textures
# Strictly isolated in docs/game_audit/CREATURE_002_TECHNICAL_ART_PHASE2/prototype/.
# ZERO primitive_cone_add, ZERO primitive_cylinder_add, ZERO n-gons, ZERO triangle pole fans.

import json
import math
import os
import struct
import zlib
import bpy
import bmesh
from mathutils import Vector, Matrix, Euler

PROTO_ROOT = r"c:\Users\Admin\Downloads\SOURCE\SoucePigFarmGame\docs\game_audit\CREATURE_002_TECHNICAL_ART_PHASE2\prototype"
RIG_DIR = os.path.join(PROTO_ROOT, "assets", "rig")
PARTS_DIR = os.path.join(PROTO_ROOT, "assets", "parts")
TEX_DIR = os.path.join(PROTO_ROOT, "assets", "textures")
DATA_DIR = os.path.join(PROTO_ROOT, "data")

for d in (RIG_DIR, PARTS_DIR, TEX_DIR, DATA_DIR):
    os.makedirs(d, exist_ok=True)


# ==============================================================================
# 1. PURE-PYTHON PNG WRITER FOR PROCEDURAL HAND-PAINTED PBR TEXTURES
# ==============================================================================
def write_png_rgba(filepath, width, height, pixel_fn):
    raw_rows = bytearray()
    for y in range(height):
        raw_rows.append(0)  # filter type 0
        v = y / max(1, height - 1)
        for x in range(width):
            u = x / max(1, width - 1)
            r, g, b, a = pixel_fn(u, v, x, y)
            raw_rows.extend((
                max(0, min(255, int(r * 255))),
                max(0, min(255, int(g * 255))),
                max(0, min(255, int(b * 255))),
                max(0, min(255, int(a * 255))),
            ))

    def chunk(tag, data):
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(raw_rows), level=6)
    with open(filepath, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(chunk(b"IHDR", ihdr))
        f.write(chunk(b"IDAT", idat))
        f.write(chunk(b"IEND", b""))


def hash_noise(x, y):
    n = math.sin(x * 127.1 + y * 311.7) * 43758.5453123
    return n - math.floor(n)


def smooth_noise(u, v, freq=18.0):
    x = u * freq
    y = v * freq
    ix = math.floor(x)
    iy = math.floor(y)
    fx = x - ix
    fy = y - iy
    ux = fx * fx * (3.0 - 2.0 * fx)
    uy = fy * fy * (3.0 - 2.0 * fy)
    a = hash_noise(ix, iy)
    b = hash_noise(ix + 1, iy)
    c = hash_noise(ix, iy + 1)
    d = hash_noise(ix + 1, iy + 1)
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy


def generate_pbr_textures():
    w, h = 256, 256
    # 1. Soft matte-clay subtle organic grain + gentle AO sheen detail map
    albedo_path = os.path.join(TEX_DIR, "coat_detail_albedo.png")
    rough_path = os.path.join(TEX_DIR, "coat_roughness.png")
    norm_path = os.path.join(TEX_DIR, "coat_micro_normal.png")
    spots_path = os.path.join(TEX_DIR, "pattern_spots.png")
    stripes_path = os.path.join(TEX_DIR, "pattern_stripes.png")
    scales_path = os.path.join(TEX_DIR, "pattern_scales.png")
    stars_path = os.path.join(TEX_DIR, "pattern_stars.png")

    def albedo_px(u, v, x, y):
        # Neutral near-white so vertex colors control rich hue cleanly, with delicate velvety fiber variation
        n1 = smooth_noise(u, v, 24.0)
        n2 = smooth_noise(u + 3.7, v + 1.9, 64.0)
        val = 0.965 + (n1 - 0.5) * 0.045 + (n2 - 0.5) * 0.025
        return (val, val * 0.996, val * 0.998, 1.0)

    def rough_px(u, v, x, y):
        # Velvet matte-clay roughness centered ~0.77 (stops cheap plastic shine)
        n = smooth_noise(u + 1.2, v + 2.4, 32.0)
        r = 0.74 + n * 0.09
        return (r, r, r, 1.0)

    def norm_px(u, v, x, y):
        eps = 1.0 / w
        h0 = smooth_noise(u, v, 48.0) * 0.65 + smooth_noise(u, v, 96.0) * 0.35
        hx = smooth_noise(u + eps, v, 48.0) * 0.65 + smooth_noise(u + eps, v, 96.0) * 0.35
        hy = smooth_noise(u, v + eps, 48.0) * 0.65 + smooth_noise(u, v + eps, 96.0) * 0.35
        dx = (h0 - hx) * 1.4
        dy = (h0 - hy) * 1.4
        nx, ny, nz = dx, dy, 1.0
        inv = 1.0 / math.sqrt(nx * nx + ny * ny + nz * nz)
        return (0.5 + 0.5 * nx * inv, 0.5 + 0.5 * ny * inv, 0.5 + 0.5 * nz * inv, 1.0)

    # Pattern masks (alpha blends cleanly in Three.js or previewed on Coat variants)
    spots = [(0.22, 0.28, 0.10), (0.68, 0.25, 0.12), (0.45, 0.62, 0.11), (0.80, 0.74, 0.09), (0.18, 0.76, 0.08)]

    def spots_px(u, v, x, y):
        val = 1.0
        for cx, cy, rad in spots:
            d = math.hypot((u - cx), (v - cy))
            if d < rad:
                t = max(0.0, min(1.0, (rad - d) / 0.02))
                val = min(val, 1.0 - t * 0.62)
        return (val, val * 0.94, val * 0.97, 1.0)

    def stripes_px(u, v, x, y):
        wave = math.sin((u * 5.0 + math.sin(v * math.pi * 2.0) * 0.22) * math.pi * 2.0)
        t = max(0.0, min(1.0, (wave - 0.35) / 0.25))
        c = 1.0 - t * 0.48
        return (c, c * 0.90, c * 0.85, 1.0)

    def scales_px(u, v, x, y):
        row = math.floor(v * 10.0)
        fu = (u * 10.0 + (0.5 if row % 2 else 0.0)) % 1.0 - 0.5
        fv = (v * 10.0) % 1.0 - 0.2
        d = math.hypot(fu, fv)
        edge = max(0.0, min(1.0, (d - 0.42) / 0.12))
        c = 1.0 - edge * 0.28
        return (c * 0.94, c, c * 0.97, 1.0)

    stars = [(0.2, 0.2), (0.55, 0.35), (0.82, 0.18), (0.35, 0.75), (0.72, 0.68), (0.14, 0.55), (0.88, 0.52)]

    def stars_px(u, v, x, y):
        glow = 0.0
        for sx, sy in stars:
            dx = abs(u - sx)
            dy = abs(v - sy)
            d = math.hypot(dx, dy)
            cross = math.exp(-d * 34.0) + 0.55 * math.exp(-(dx * 55.0 + dy * 12.0)) + 0.55 * math.exp(-(dy * 55.0 + dx * 12.0))
            glow = max(glow, min(1.0, cross))
        r = 0.84 + glow * 0.16
        g = 0.82 + glow * 0.16
        b = 0.96 + glow * 0.04
        return (min(1.0, r), min(1.0, g), min(1.0, b), 1.0)

    write_png_rgba(albedo_path, w, h, albedo_px)
    write_png_rgba(rough_path, w, h, rough_px)
    write_png_rgba(norm_path, w, h, norm_px)
    write_png_rgba(spots_path, 128, 128, spots_px)
    write_png_rgba(stripes_path, 128, 128, stripes_px)
    write_png_rgba(scales_path, 128, 128, scales_px)
    write_png_rgba(stars_path, 128, 128, stars_px)
    print(f"Generated 7 procedural PBR textures in {TEX_DIR}")


# ==============================================================================
# 2. CANONICAL 27-BONE QUADRUPED SHARED RIG (FIXED ORDER)
# ==============================================================================
# Blender coordinates: X = +Right/-Left, -Y = FORWARD (Three.js +Z), +Z = UP (Three.js +Y)
# Feet rest at Z = 0.000!
BONE_SPECS = [
    # (name, parent_name, head_xyz, tail_xyz, roll)
    ("Root",         None,           (0.00,  0.00, 0.00), (0.00, -0.10, 0.00), 0.0),
    ("Pelvis",       "Root",         (0.00,  0.08, 0.25), (0.00,  0.18, 0.27), 0.0),
    ("Spine",        "Pelvis",       (0.00,  0.04, 0.26), (0.00, -0.05, 0.27), 0.0),
    ("Chest",        "Spine",        (0.00, -0.05, 0.27), (0.00, -0.16, 0.30), 0.0),
    ("Neck",         "Chest",        (0.00, -0.14, 0.33), (0.00, -0.19, 0.42), 0.0),
    ("Head",         "Neck",         (0.00, -0.18, 0.42), (0.00, -0.22, 0.65), 0.0),
    ("Ear_L",        "Head",         (-0.18, -0.16, 0.64), (-0.27, -0.19, 0.78), 0.0),
    ("Ear_R",        "Head",         (0.18, -0.16, 0.64), (0.27, -0.19, 0.78), 0.0),
    ("Snout",        "Head",         (0.00, -0.42, 0.49), (0.00, -0.52, 0.48), 0.0),
    ("Eye_L",        "Head",         (-0.115, -0.40, 0.545), (-0.115, -0.47, 0.545), 0.0),
    ("Eye_R",        "Head",         (0.115, -0.40, 0.545), (0.115, -0.47, 0.545), 0.0),
    ("Horn_Socket",  "Head",         (0.00, -0.18, 0.71), (0.00, -0.15, 0.86), 0.0),
    ("Leg_FL_Upper", "Chest",        (-0.135, -0.135, 0.16), (-0.135, -0.135, 0.08), 0.0),
    ("Leg_FL_Lower", "Leg_FL_Upper", (-0.135, -0.135, 0.08), (-0.135, -0.145, 0.00), 0.0),
    ("Leg_FR_Upper", "Chest",        (0.135, -0.135, 0.16), (0.135, -0.135, 0.08), 0.0),
    ("Leg_FR_Lower", "Leg_FR_Upper", (0.135, -0.135, 0.08), (0.135, -0.145, 0.00), 0.0),
    ("Leg_BL_Upper", "Pelvis",       (-0.135,  0.145, 0.16), (-0.135,  0.145, 0.08), 0.0),
    ("Leg_BL_Lower", "Leg_BL_Upper", (-0.135,  0.145, 0.08), (-0.135,  0.135, 0.00), 0.0),
    ("Leg_BR_Upper", "Pelvis",       (0.135,  0.145, 0.16), (0.135,  0.145, 0.08), 0.0),
    ("Leg_BR_Lower", "Leg_BR_Upper", (0.135,  0.145, 0.08), (0.135,  0.135, 0.00), 0.0),
    ("Tail_01",      "Pelvis",       (0.00,  0.27, 0.28), (0.00,  0.37, 0.31), 0.0),
    ("Tail_02",      "Tail_01",      (0.00,  0.37, 0.31), (0.00,  0.47, 0.36), 0.0),
    ("Tail_03",      "Tail_02",      (0.00,  0.47, 0.36), (0.00,  0.56, 0.42), 0.0),
    ("Wing_L_01",    "Chest",        (-0.24,  0.02, 0.36), (-0.42,  0.08, 0.48), 0.0),
    ("Wing_L_02",    "Wing_L_01",    (-0.42,  0.08, 0.48), (-0.64,  0.14, 0.58), 0.0),
    ("Wing_R_01",    "Chest",        (0.24,  0.02, 0.36), (0.42,  0.08, 0.48), 0.0),
    ("Wing_R_02",    "Wing_R_01",    (0.42,  0.08, 0.48), (0.64,  0.14, 0.58), 0.0),
]
BONE_NAMES = [b[0] for b in BONE_SPECS]
BONE_HEADS = {b[0]: Vector(b[2]) for b in BONE_SPECS}


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def create_canonical_armature(name="PigoraQuadrupedRig_v1"):
    arm_data = bpy.data.armatures.new(name + "_Data")
    arm_obj = bpy.data.objects.new(name, arm_data)
    bpy.context.collection.objects.link(arm_obj)
    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode="EDIT")
    edit_bones = {}
    for bname, pname, head, tail, roll in BONE_SPECS:
        eb = arm_data.edit_bones.new(bname)
        eb.head = Vector(head)
        eb.tail = Vector(tail)
        eb.roll = roll
        eb.use_connect = False
        if pname is not None:
            eb.parent = edit_bones[pname]
        edit_bones[bname] = eb
    bpy.ops.object.mode_set(mode="OBJECT")
    arm_obj.rotation_mode = "QUATERNION"
    return arm_obj


# ==============================================================================
# 3. 10 REAL KEYFRAMED ANIMATIONS ON THE SHARED RIG
# ==============================================================================
def set_bone_rot(arm_obj, bname, rx_deg=0.0, ry_deg=0.0, rz_deg=0.0, loc=(0.0, 0.0, 0.0)):
    pb = arm_obj.pose.bones[bname]
    pb.rotation_mode = "XYZ"
    pb.rotation_euler = Euler((math.radians(rx_deg), math.radians(ry_deg), math.radians(rz_deg)), "XYZ")
    pb.location = Vector(loc)


def key_all_bones(arm_obj, frame):
    for pb in arm_obj.pose.bones:
        pb.keyframe_insert(data_path="rotation_euler", frame=frame)
        pb.keyframe_insert(data_path="location", frame=frame)


def reset_pose(arm_obj):
    for pb in arm_obj.pose.bones:
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = Euler((0.0, 0.0, 0.0), "XYZ")
        pb.location = Vector((0.0, 0.0, 0.0))


def build_nla_animations(arm_obj):
    # Ensure action animations are pushed to NLA tracks so glTF exporter outputs all 10 AnimationClips!
    fps = 24
    bpy.context.scene.render.fps = fps

    def add_anim(clip_name, total_frames, eval_fn):
        action = bpy.data.actions.new(name=clip_name)
        arm_obj.animation_data_create()
        arm_obj.animation_data.action = action
        for f in range(1, total_frames + 1):
            t = (f - 1) / float(total_frames - 1) if total_frames > 1 else 0.0
            reset_pose(arm_obj)
            eval_fn(arm_obj, t)
            key_all_bones(arm_obj, f)
        track = arm_obj.animation_data.nla_tracks.new()
        track.name = clip_name
        strip = track.strips.new(clip_name, 1, action)
        strip.action_frame_start = 1
        strip.action_frame_end = total_frames
        arm_obj.animation_data.action = None

    # Note: In pose space of bones along -Y or Z, local axes depend on bone orientation.
    # Rather than guessing bone local axes, we drive world-consistent offsets via pose rotation/loc
    # after testing bone axis: let's keep tail-vector aligned simple Euler or use clean bone rotations!
    # Wait: let's inspect bone axes:
    # Vertical bones (Neck, Head, Legs): Y_bone = +Z (or -Z), X_bone = +X, Z_bone = +Y or -Y!
    # Horizontal forward bones (Spine, Chest, Root): Y_bone = -Y, Z_bone = +Z, X_bone = -X!
    # Let's compute exact local Euler from desired world Euler using bone.matrix_local!
    def set_world_rot_loc(arm_obj, bname, wx_deg=0.0, wy_deg=0.0, wz_deg=0.0, wloc=(0.0, 0.0, 0.0)):
        pb = arm_obj.pose.bones[bname]
        bmat = pb.bone.matrix_local.to_3x3()
        inv_b = bmat.inverted()
        w_rot = Euler((math.radians(wx_deg), math.radians(wy_deg), math.radians(wz_deg)), "XYZ").to_matrix()
        l_rot = (inv_b @ w_rot @ bmat).to_euler("XYZ")
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = l_rot
        pb.location = inv_b @ Vector(wloc)

    # Note on positive world X rotation in Blender (right-hand rule):
    # +X points right; -Y points forward; +Z points up.
    # Rotating +wx rotates +Z toward -Y? Check: Y' = Y cos - Z sin, Z' = Y sin + Z cos.
    # So +wx (e.g. +20 deg) tilts top (+Z) toward -Y (NOD DOWN / FORWARD)! And -wx tilts UP!

    def anim_idle(arm, t):
        s = math.sin(t * 2.0 * math.pi)
        s2 = math.sin(t * 4.0 * math.pi)
        set_world_rot_loc(arm, "Chest", wx_deg=s * 1.8, wloc=(0, 0, s * 0.004))
        set_world_rot_loc(arm, "Head", wx_deg=-s * 2.2, wz_deg=math.sin(t * 2.0 * math.pi + 0.5) * 3.0)
        set_world_rot_loc(arm, "Ear_L", wx_deg=s * 4.0, wy_deg=-s * 2.5)
        set_world_rot_loc(arm, "Ear_R", wx_deg=s * 4.0, wy_deg=s * 2.5)
        set_world_rot_loc(arm, "Tail_01", wz_deg=s2 * 10.0, wx_deg=s * 3.0)
        set_world_rot_loc(arm, "Tail_02", wz_deg=s2 * 14.0)
        set_world_rot_loc(arm, "Wing_L_01", wy_deg=-s * 4.5, wz_deg=s * 2.5)
        set_world_rot_loc(arm, "Wing_R_01", wy_deg=s * 4.5, wz_deg=-s * 2.5)

    def anim_walk(arm, t):
        ph = t * 2.0 * math.pi
        bob = abs(math.sin(ph)) * 0.014
        # Keep Root strictly at Z >= 0 so hooves NEVER sink below floor!
        set_world_rot_loc(arm, "Root", wloc=(0, 0, bob), wy_deg=math.sin(ph) * 2.5)
        set_world_rot_loc(arm, "Head", wx_deg=math.sin(ph * 2.0) * 3.5, wz_deg=math.sin(ph) * 3.0)
        set_world_rot_loc(arm, "Ear_L", wx_deg=abs(math.sin(ph)) * 8.0)
        set_world_rot_loc(arm, "Ear_R", wx_deg=abs(math.sin(ph)) * 8.0)
        # Diagonal gait: FL + BR swing together; FR + BL opposite
        l1 = math.sin(ph)
        l2 = math.sin(ph + math.pi)
        # Swing forward lifts slightly in Z as well to clear floor
        set_world_rot_loc(arm, "Leg_FL_Upper", wx_deg=l1 * 26.0, wloc=(0, 0, max(0.0, l1) * 0.018))
        set_world_rot_loc(arm, "Leg_FL_Lower", wx_deg=-max(0.0, l1) * 22.0)
        set_world_rot_loc(arm, "Leg_BR_Upper", wx_deg=l1 * 26.0, wloc=(0, 0, max(0.0, l1) * 0.018))
        set_world_rot_loc(arm, "Leg_BR_Lower", wx_deg=-max(0.0, l1) * 22.0)
        set_world_rot_loc(arm, "Leg_FR_Upper", wx_deg=l2 * 26.0, wloc=(0, 0, max(0.0, l2) * 0.018))
        set_world_rot_loc(arm, "Leg_FR_Lower", wx_deg=-max(0.0, l2) * 22.0)
        set_world_rot_loc(arm, "Leg_BL_Upper", wx_deg=l2 * 26.0, wloc=(0, 0, max(0.0, l2) * 0.018))
        set_world_rot_loc(arm, "Leg_BL_Lower", wx_deg=-max(0.0, l2) * 22.0)
        set_world_rot_loc(arm, "Tail_01", wz_deg=math.sin(ph) * 14.0)
        set_world_rot_loc(arm, "Wing_L_01", wy_deg=-abs(math.sin(ph)) * 7.0 - 4.0)
        set_world_rot_loc(arm, "Wing_R_01", wy_deg=abs(math.sin(ph)) * 7.0 + 4.0)

    def anim_run(arm, t):
        ph = t * 2.0 * math.pi
        bounce = max(0.0, math.sin(ph)) * 0.045
        pitch = math.cos(ph) * 10.0
        set_world_rot_loc(arm, "Root", wloc=(0, 0, bounce), wx_deg=pitch)
        set_world_rot_loc(arm, "Spine", wx_deg=-math.cos(ph) * 7.0)
        set_world_rot_loc(arm, "Head", wx_deg=-pitch * 0.7)
        set_world_rot_loc(arm, "Ear_L", wx_deg=-18.0 + math.sin(ph) * 10.0)
        set_world_rot_loc(arm, "Ear_R", wx_deg=-18.0 + math.sin(ph) * 10.0)
        f = math.sin(ph)
        b = math.sin(ph + math.pi * 0.85)
        set_world_rot_loc(arm, "Leg_FL_Upper", wx_deg=f * 36.0)
        set_world_rot_loc(arm, "Leg_FR_Upper", wx_deg=f * 34.0)
        set_world_rot_loc(arm, "Leg_FL_Lower", wx_deg=-max(0.0, f) * 32.0)
        set_world_rot_loc(arm, "Leg_FR_Lower", wx_deg=-max(0.0, f) * 32.0)
        set_world_rot_loc(arm, "Leg_BL_Upper", wx_deg=b * 36.0)
        set_world_rot_loc(arm, "Leg_BR_Upper", wx_deg=b * 34.0)
        set_world_rot_loc(arm, "Leg_BL_Lower", wx_deg=-max(0.0, b) * 28.0)
        set_world_rot_loc(arm, "Leg_BR_Lower", wx_deg=-max(0.0, b) * 28.0)
        set_world_rot_loc(arm, "Tail_01", wx_deg=-12.0, wz_deg=math.sin(ph * 2.0) * 12.0)
        set_world_rot_loc(arm, "Wing_L_01", wy_deg=-14.0 - math.sin(ph) * 10.0)
        set_world_rot_loc(arm, "Wing_R_01", wy_deg=14.0 + math.sin(ph) * 10.0)

    def anim_eat(arm, t):
        # Smooth dip -> happy nibble -> lift
        ph = t * 2.0 * math.pi
        dip = 0.5 - 0.5 * math.cos(ph)
        munch = math.sin(t * 10.0 * math.pi) * (1.0 if 0.25 < t < 0.75 else 0.0)
        set_world_rot_loc(arm, "Chest", wx_deg=dip * 12.0)
        set_world_rot_loc(arm, "Neck", wx_deg=dip * 20.0)
        set_world_rot_loc(arm, "Head", wx_deg=dip * 22.0 + munch * 5.5)
        set_world_rot_loc(arm, "Snout", wx_deg=munch * 7.0)
        set_world_rot_loc(arm, "Ear_L", wx_deg=dip * 14.0)
        set_world_rot_loc(arm, "Ear_R", wx_deg=dip * 14.0)
        set_world_rot_loc(arm, "Tail_01", wz_deg=math.sin(t * 8.0 * math.pi) * 16.0)
        set_world_rot_loc(arm, "Wing_L_01", wy_deg=-6.0)
        set_world_rot_loc(arm, "Wing_R_01", wy_deg=6.0)

    def anim_sleep(arm, t):
        # Gentle breathing crouched cozy while keeping paws safely above Y = 0!
        br = math.sin(t * 2.0 * math.pi)
        set_world_rot_loc(arm, "Root", wloc=(0, 0, 0.018))
        set_world_rot_loc(arm, "Leg_FL_Upper", wx_deg=24.0, wy_deg=24.0)
        set_world_rot_loc(arm, "Leg_FR_Upper", wx_deg=24.0, wy_deg=-24.0)
        set_world_rot_loc(arm, "Leg_BL_Upper", wx_deg=-24.0, wy_deg=24.0)
        set_world_rot_loc(arm, "Leg_BR_Upper", wx_deg=-24.0, wy_deg=-24.0)
        set_world_rot_loc(arm, "Chest", wloc=(0, 0, br * 0.006))
        set_world_rot_loc(arm, "Neck", wx_deg=14.0)
        set_world_rot_loc(arm, "Head", wx_deg=12.0 + br * 2.5, wy_deg=5.0)
        set_world_rot_loc(arm, "Ear_L", wx_deg=18.0, wy_deg=-6.0)
        set_world_rot_loc(arm, "Ear_R", wx_deg=18.0, wy_deg=6.0)
        set_world_rot_loc(arm, "Wing_L_01", wy_deg=-12.0 + br * 2.0)
        set_world_rot_loc(arm, "Wing_R_01", wy_deg=12.0 - br * 2.0)

    def anim_sit(arm, t):
        br = math.sin(t * 2.0 * math.pi)
        # Cute puppy sit: hind legs tuck forward above Y >= 0, forelegs planted cleanly!
        set_world_rot_loc(arm, "Root", wloc=(0, 0, 0.036))
        set_world_rot_loc(arm, "Pelvis", wx_deg=-10.0, wloc=(0, 0, -0.01))
        set_world_rot_loc(arm, "Chest", wx_deg=-12.0)
        set_world_rot_loc(arm, "Neck", wx_deg=6.0)
        set_world_rot_loc(arm, "Head", wx_deg=4.0 + br * 2.5)
        set_world_rot_loc(arm, "Leg_BL_Upper", wx_deg=-52.0, wy_deg=16.0)
        set_world_rot_loc(arm, "Leg_BR_Upper", wx_deg=-52.0, wy_deg=-16.0)
        set_world_rot_loc(arm, "Leg_BL_Lower", wx_deg=34.0)
        set_world_rot_loc(arm, "Leg_BR_Lower", wx_deg=34.0)
        set_world_rot_loc(arm, "Leg_FL_Upper", wx_deg=-8.0)
        set_world_rot_loc(arm, "Leg_FR_Upper", wx_deg=-8.0)
        set_world_rot_loc(arm, "Tail_01", wz_deg=math.sin(t * 4.0 * math.pi) * 14.0)
        set_world_rot_loc(arm, "Wing_L_01", wy_deg=-10.0)
        set_world_rot_loc(arm, "Wing_R_01", wy_deg=10.0)

    def anim_jump(arm, t):
        # 0..0.2 crouch -> 0.2..0.8 parabolic arc -> 0.8..1.0 soft land
        if t < 0.2:
            k = math.sin((t / 0.2) * math.pi * 0.5)
            set_world_rot_loc(arm, "Root", wloc=(0, 0, 0.0), wx_deg=6.0 * k)
            set_world_rot_loc(arm, "Leg_FL_Upper", wx_deg=20.0 * k)
            set_world_rot_loc(arm, "Leg_FR_Upper", wx_deg=20.0 * k)
            set_world_rot_loc(arm, "Leg_BL_Upper", wx_deg=-20.0 * k)
            set_world_rot_loc(arm, "Leg_BR_Upper", wx_deg=-20.0 * k)
            set_world_rot_loc(arm, "Wing_L_01", wy_deg=-12.0)
            set_world_rot_loc(arm, "Wing_R_01", wy_deg=12.0)
        elif t < 0.82:
            u = (t - 0.2) / 0.62
            arc = math.sin(u * math.pi)
            set_world_rot_loc(arm, "Root", wloc=(0, 0, arc * 0.26), wx_deg=(u - 0.5) * 22.0)
            set_world_rot_loc(arm, "Head", wx_deg=-arc * 10.0)
            set_world_rot_loc(arm, "Ear_L", wx_deg=-arc * 16.0)
            set_world_rot_loc(arm, "Ear_R", wx_deg=-arc * 16.0)
            set_world_rot_loc(arm, "Leg_FL_Upper", wx_deg=-arc * 28.0)
            set_world_rot_loc(arm, "Leg_FR_Upper", wx_deg=-arc * 28.0)
            set_world_rot_loc(arm, "Leg_BL_Upper", wx_deg=-arc * 32.0)
            set_world_rot_loc(arm, "Leg_BR_Upper", wx_deg=-arc * 32.0)
            set_world_rot_loc(arm, "Wing_L_01", wy_deg=-16.0 - math.sin(u * math.pi * 2.0) * 18.0)
            set_world_rot_loc(arm, "Wing_R_01", wy_deg=16.0 + math.sin(u * math.pi * 2.0) * 18.0)
        else:
            k = 1.0 - (t - 0.82) / 0.18
            set_world_rot_loc(arm, "Root", wloc=(0, 0, 0.0), wx_deg=4.0 * k)
            set_world_rot_loc(arm, "Wing_L_01", wy_deg=-10.0)
            set_world_rot_loc(arm, "Wing_R_01", wy_deg=10.0)

    def anim_happy(arm, t):
        ph = t * 4.0 * math.pi
        hop = abs(math.sin(ph)) * 0.065
        sway = math.sin(t * 2.0 * math.pi)
        set_world_rot_loc(arm, "Root", wloc=(0, 0, hop), wy_deg=sway * 7.0)
        set_world_rot_loc(arm, "Head", wx_deg=-8.0 - abs(math.sin(ph)) * 8.0, wy_deg=sway * 10.0, wz_deg=sway * 8.0)
        set_world_rot_loc(arm, "Ear_L", wy_deg=-abs(math.sin(ph)) * 18.0)
        set_world_rot_loc(arm, "Ear_R", wy_deg=abs(math.sin(ph)) * 18.0)
        set_world_rot_loc(arm, "Tail_01", wz_deg=math.sin(t * 8.0 * math.pi) * 26.0)
        set_world_rot_loc(arm, "Tail_02", wz_deg=math.sin(t * 8.0 * math.pi) * 22.0)
        set_world_rot_loc(arm, "Wing_L_01", wy_deg=-14.0 - abs(math.sin(ph)) * 16.0)
        set_world_rot_loc(arm, "Wing_R_01", wy_deg=14.0 + abs(math.sin(ph)) * 16.0)

    def anim_attack(arm, t):
        # 0..0.35 windup back -> 0.35..0.60 snappy forward headbutt + wing flare -> 0.60..1.0 recover
        if t < 0.35:
            k = math.sin((t / 0.35) * math.pi * 0.5)
            set_world_rot_loc(arm, "Root", wloc=(0, 0.05 * k, 0.02 * k), wx_deg=-16.0 * k)
            set_world_rot_loc(arm, "Head", wx_deg=-14.0 * k)
            set_world_rot_loc(arm, "Wing_L_01", wy_deg=-18.0 * k)
            set_world_rot_loc(arm, "Wing_R_01", wy_deg=18.0 * k)
        elif t < 0.62:
            u = (t - 0.35) / 0.27
            dash = math.sin(u * math.pi)
            set_world_rot_loc(arm, "Root", wloc=(0, -0.10 * dash, 0.03 * dash), wx_deg=18.0 * dash)
            set_world_rot_loc(arm, "Head", wx_deg=22.0 * dash)
            set_world_rot_loc(arm, "Leg_FL_Upper", wx_deg=-24.0 * dash)
            set_world_rot_loc(arm, "Leg_FR_Upper", wx_deg=-24.0 * dash)
            set_world_rot_loc(arm, "Wing_L_01", wy_deg=-10.0 - 24.0 * dash)
            set_world_rot_loc(arm, "Wing_R_01", wy_deg=10.0 + 24.0 * dash)
        else:
            k = 1.0 - (t - 0.62) / 0.38
            set_world_rot_loc(arm, "Root", wloc=(0, 0, 0.0), wx_deg=4.0 * k)
            set_world_rot_loc(arm, "Wing_L_01", wy_deg=-6.0)
            set_world_rot_loc(arm, "Wing_R_01", wy_deg=6.0)

    def anim_wing_flutter(arm, t):
        ph = t * 4.0 * math.pi
        hover = 0.09 + math.sin(t * 2.0 * math.pi) * 0.035
        set_world_rot_loc(arm, "Root", wloc=(0, 0, hover), wx_deg=-6.0)
        set_world_rot_loc(arm, "Leg_FL_Upper", wx_deg=-16.0)
        set_world_rot_loc(arm, "Leg_FR_Upper", wx_deg=-16.0)
        set_world_rot_loc(arm, "Leg_BL_Upper", wx_deg=-18.0)
        set_world_rot_loc(arm, "Leg_BR_Upper", wx_deg=-18.0)
        flap = math.sin(ph)
        # Keep wings strictly > 0 degrees outward so they NEVER clip inside torso!
        set_world_rot_loc(arm, "Wing_L_01", wy_deg=-24.0 - flap * 22.0, wz_deg=math.cos(ph) * 8.0)
        set_world_rot_loc(arm, "Wing_L_02", wy_deg=-10.0 - flap * 16.0)
        set_world_rot_loc(arm, "Wing_R_01", wy_deg=24.0 + flap * 22.0, wz_deg=-math.cos(ph) * 8.0)
        set_world_rot_loc(arm, "Wing_R_02", wy_deg=10.0 + flap * 16.0)
        set_world_rot_loc(arm, "Tail_01", wx_deg=8.0, wz_deg=math.sin(t * 2.0 * math.pi) * 12.0)

    add_anim("Idle",        24, anim_idle)
    add_anim("Walk",        24, anim_walk)
    add_anim("Run",         16, anim_run)
    add_anim("Eat",         36, anim_eat)
    add_anim("Sleep",       40, anim_sleep)
    add_anim("Sit",         32, anim_sit)
    add_anim("Jump",        26, anim_jump)
    add_anim("Happy",       28, anim_happy)
    add_anim("Attack",      26, anim_attack)
    add_anim("WingFlutter", 24, anim_wing_flutter)
    reset_pose(arm_obj)


# ==============================================================================
# 4. PURE QUAD-MESH GEOMETRY KERNEL (ZERO CONE, ZERO CYLINDER, ZERO N-GON)
# ==============================================================================
def make_pbr_mat(name, tex_name="coat_detail_albedo.png", roughness=0.76, metallic=0.0, use_rough_map=True):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nodes = nt.nodes
    links = nt.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic

    vcol = nodes.new("ShaderNodeVertexColor")
    vcol.layer_name = "Color"

    tex_path = os.path.join(TEX_DIR, tex_name)
    img = bpy.data.images.load(tex_path, check_existing=True)
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = img

    mix = nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = 1.0
    links.new(vcol.outputs["Color"], mix.inputs["A"])
    links.new(tex.outputs["Color"], mix.inputs["B"])
    links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])

    if use_rough_map:
        r_img = bpy.data.images.load(os.path.join(TEX_DIR, "coat_roughness.png"), check_existing=True)
        r_img.colorspace_settings.name = "Non-Color"
        r_tex = nodes.new("ShaderNodeTexImage")
        r_tex.image = r_img
        links.new(r_tex.outputs["Color"], bsdf.inputs["Roughness"])

        n_img = bpy.data.images.load(os.path.join(TEX_DIR, "coat_micro_normal.png"), check_existing=True)
        n_img.colorspace_settings.name = "Non-Color"
        n_tex = nodes.new("ShaderNodeTexImage")
        n_tex.image = n_img
        nmap = nodes.new("ShaderNodeNormalMap")
        nmap.inputs["Strength"].default_value = 0.25
        links.new(n_tex.outputs["Color"], nmap.inputs["Color"])
        links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def make_eye_mat(name="PigoraEyePBR", roughness=0.04, metallic=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nodes = nt.nodes
    links = nt.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.9
    vcol = nodes.new("ShaderNodeVertexColor")
    vcol.layer_name = "Color"
    links.new(vcol.outputs["Color"], bsdf.inputs["Base Color"])
    return mat


def bm_add_quadsphere(bm, center, radii, subdiv_cuts=4, deform_fn=None, color_fn=None):
    """Builds a 100% pure-quad spherified cube (ZERO polar triangles, ZERO n-gons)."""
    tmp = bmesh.new()
    bmesh.ops.create_cube(tmp, size=2.0)
    bmesh.ops.subdivide_edges(tmp, edges=tmp.edges[:], cuts=subdiv_cuts, use_grid_fill=True, smooth=1.0)
    tmp.verts.ensure_lookup_table()
    tmp.faces.ensure_lookup_table()

    cx, cy, cz = center
    rx, ry, rz = radii
    col_layer = bm.loops.layers.color.get("Color") or bm.loops.layers.color.new("Color")
    uv_layer = bm.loops.layers.uv.get("UVMap") or bm.loops.layers.uv.new("UVMap")

    vmap = {}
    new_verts = []
    for tv in tmp.verts:
        n = tv.co.normalized()
        lx, ly, lz = n.x * rx, n.y * ry, n.z * rz
        if deform_fn:
            lx, ly, lz = deform_fn(n, Vector((lx, ly, lz)))
        nv = bm.verts.new(Vector((cx + lx, cy + ly, cz + lz)))
        vmap[tv.index] = nv
        new_verts.append(nv)

    for tf in tmp.faces:
        nf = bm.faces.new([vmap[tv.index] for tv in tf.verts])
        for loop in nf.loops:
            p = loop.vert.co
            n = (p - Vector(center)).normalized()
            u = 0.5 + math.atan2(n.x, -n.y) / (2.0 * math.pi)
            vv = 0.5 + math.asin(max(-0.999, min(0.999, n.z))) / math.pi
            loop[uv_layer].uv = (u, vv)
            c = color_fn(p, n) if color_fn else (0.98, 0.78, 0.83, 1.0)
            loop[col_layer] = c

    tmp.free()
    return new_verts


def bm_add_quad_loft(bm, ring_centers_radii_axes, segs=12, cap_grid_rings=2, closed=True, color_fn=None):
    """
    Creates a 100% quad-topology tube/limb/tail/horn/feather with smooth quad-grid pillow caps
    (by making each cap via subdividing or converging cleanly into an N=8/12 quad grid, NO pole fan!).
    Wait: easiest 100% quad cap for any N=4*k ring (segs=8, 12, or 16) is grid-capping OR tapering a quadsphere!
    Even cleaner: use segs=8 -> 1 middle quad + 2 side quads = 3 quads? Even better: start with a quad-cube grid!
    """
    # Use a 4x4 or 3x3 cross-section? Actually for segs=8:
    # An 8-vertex ring wraps cleanly around a 2x2x0 square patch with 8 boundary vertices!
    # Wait: a 3x3 grid of vertices has 8 perimeter vertices + 1 center vertex -> 4 QUADS around the center vertex!
    # Let's double check! Perimeter of 3x3 vertex grid = 8 vertices = 4x2 steps -> every face is a 4-sided QUAD!
    # What about segs=12? Perimeter of 4x4 vertex grid = 12 vertices -> 9 QUADS inside!
    # That gives a 100% PURE QUAD cap with ZERO triangles and ZERO n-gons!
    assert segs in (8, 12), "Use segs=8 or segs=12 for exact quad-grid caps"
    grid_n = 3 if segs == 8 else 4
    col_layer = bm.loops.layers.color.get("Color") or bm.loops.layers.color.new("Color")
    uv_layer = bm.loops.layers.uv.get("UVMap") or bm.loops.layers.uv.new("UVMap")

    all_verts = []
    rings = []

    def frame_from_tan(tan):
        up = Vector((1, 0, 0)) if abs(tan.x) < 0.85 else Vector((0, 0, 1))
        b1 = tan.cross(up).normalized()
        b2 = tan.cross(b1).normalized()
        return b1, b2

    m = len(ring_centers_radii_axes)
    for i, item in enumerate(ring_centers_radii_axes):
        c, rx, ry = item[0], item[1], item[2]
        c = Vector(c)
        if i < m - 1:
            tan = (Vector(ring_centers_radii_axes[i + 1][0]) - c).normalized()
        else:
            tan = (c - Vector(ring_centers_radii_axes[i - 1][0])).normalized()
        b1, b2 = frame_from_tan(tan)
        ring = []
        for s in range(segs):
            ang = 2.0 * math.pi * s / segs
            p = c + b1 * (math.cos(ang) * rx) + b2 * (math.sin(ang) * ry)
            v = bm.verts.new(p)
            ring.append(v)
            all_verts.append(v)
        rings.append((ring, c, tan, b1, b2, rx, ry))

    faces = []
    for i in range(m - 1):
        r0 = rings[i][0]
        r1 = rings[i + 1][0]
        for s in range(segs):
            s2 = (s + 1) % segs
            faces.append(bm.faces.new((r0[s], r0[s2], r1[s2], r1[s])))

    if closed:
        # Build exact quad-grid cap for ring 0 and ring -1
        def add_quad_cap(ring_info, outward_sign):
            ring_v, c, tan, b1, b2, rx, ry = ring_info
            # Map perimeter indices of grid_n x grid_n (counter-clockwise) to ring_v
            # Perimeter clockwise/CCW coordinates in [-1, 1]:
            g = grid_n - 1
            perim_coords = []
            for j in range(g):
                perim_coords.append((j, 0))
            for i_g in range(g):
                perim_coords.append((g, i_g))
            for j in range(g, 0, -1):
                perim_coords.append((j, g))
            for i_g in range(g, 0, -1):
                perim_coords.append((0, i_g))

            grid = [[None] * grid_n for _ in range(grid_n)]
            for idx, (gx, gy) in enumerate(perim_coords):
                # Align perimeter angle cleanly to ring_v
                grid[gx][gy] = ring_v[idx % segs]

            for gx in range(1, g):
                for gy in range(1, g):
                    u_g = (gx / g) * 2.0 - 1.0
                    v_g = (gy / g) * 2.0 - 1.0
                    bulge = 0.035 * outward_sign * max(rx, ry)
                    # Blend direction smoothly from perimeter
                    p = c + b1 * (u_g * rx * 0.65) + b2 * (v_g * ry * 0.65) + tan * bulge
                    nv = bm.verts.new(p)
                    grid[gx][gy] = nv
                    all_verts.append(nv)

            for gx in range(g):
                for gy in range(g):
                    q = (grid[gx][gy], grid[gx + 1][gy], grid[gx + 1][gy + 1], grid[gx][gy + 1])
                    if outward_sign < 0:
                        q = q[::-1]
                    try:
                        faces.append(bm.faces.new(q))
                    except ValueError:
                        pass

        add_quad_cap(rings[0], -1.0)
        add_quad_cap(rings[-1], +1.0)

    bmesh.ops.recalc_face_normals(bm, faces=faces)
    for f in faces:
        for loop in f.loops:
            p = loop.vert.co
            n = f.normal
            loop[uv_layer].uv = (0.5 + p.x * 0.8, 0.5 + p.z * 0.8)
            c = color_fn(p, n) if color_fn else (0.98, 0.78, 0.83, 1.0)
            loop[col_layer] = c
    return all_verts


def attach_and_weight(mesh_obj, arm_obj, weight_fn):
    """Parents mesh_obj to canonical arm_obj, creates ALL 27 vertex groups in exact order, assigns weights."""
    for bname in BONE_NAMES:
        mesh_obj.vertex_groups.new(name=bname)
    mesh = mesh_obj.data
    for v in mesh.vertices:
        wdict = weight_fn(v.co)
        total = sum(wdict.values())
        if total <= 1e-6:
            wdict = {"Root": 1.0}
            total = 1.0
        for bname, w in wdict.items():
            if w > 1e-4 and bname in mesh_obj.vertex_groups:
                mesh_obj.vertex_groups[bname].add([v.index], w / total, "REPLACE")
    mesh_obj.parent = arm_obj
    mod = mesh_obj.modifiers.new(name="Armature", type="ARMATURE")
    mod.object = arm_obj


def compute_topology_metrics(mesh_obj):
    bm = bmesh.new()
    bm.from_mesh(mesh_obj.data)
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    quads = sum(1 for f in bm.faces if len(f.verts) == 4)
    tris = sum(1 for f in bm.faces if len(f.verts) == 3)
    ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
    non_manifold = sum(1 for e in bm.edges if not e.is_manifold)
    min_z = min((v.co.z for v in bm.verts), default=0.0)
    verts = len(bm.verts)
    bm.free()
    return {
        "vertices": verts,
        "quads": quads,
        "tris": tris,
        "ngons": ngons,
        "nonManifoldEdges": non_manifold,
        "minZ_floor": round(min_z, 4),
    }


def build_and_export_part(part_id, lod_level, build_fn, weight_fn, mat_type="coat", is_rig_only=False):
    clear_scene()
    arm_obj = create_canonical_armature("PigoraQuadrupedRig_v1")
    if is_rig_only:
        build_nla_animations(arm_obj)
        out_path = os.path.join(RIG_DIR, f"{part_id}.glb")
        bpy.ops.object.select_all(action="SELECT")
        bpy.ops.export_scene.gltf(
            filepath=out_path,
            export_format="GLB",
            export_yup=True,
            use_selection=True,
            export_apply=False,
            export_animations=True,
            export_nla_strips=True,
            export_skins=True,
            export_def_bones=False,
        )
        print(f"Exported RIG {part_id}.glb ({os.path.getsize(out_path)} B)")
        return None

    mesh = bpy.data.meshes.new(part_id + "_Mesh")
    obj = bpy.data.objects.new(part_id, mesh)
    bpy.context.collection.objects.link(obj)

    bm = bmesh.new()
    build_fn(bm, lod_level)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()

    for i in range(len(mesh.color_attributes) - 1, -1, -1):
        if mesh.color_attributes[i].name != "Color":
            mesh.color_attributes.remove(mesh.color_attributes[i])
    if len(mesh.color_attributes) > 0:
        mesh.color_attributes.active_color_index = 0
        mesh.color_attributes.render_color_index = 0

    # Smooth shading
    for p in mesh.polygons:
        p.use_smooth = True

    if mat_type == "eye":
        obj.data.materials.append(make_eye_mat("PigoraEyePBR"))
    elif mat_type == "cosmetic":
        obj.data.materials.append(make_pbr_mat("PigoraCosmeticPBR", roughness=0.28, metallic=0.55, use_rough_map=False))
    else:
        obj.data.materials.append(make_pbr_mat("PigoraCoatPBR"))

    attach_and_weight(obj, arm_obj, weight_fn)
    topo = compute_topology_metrics(obj)

    fname = f"{part_id}_{lod_level}.glb"
    out_path = os.path.join(PARTS_DIR, fname)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format="GLB",
        export_yup=True,
        use_selection=True,
        export_apply=False,
        export_animations=False,
        export_skins=True,
        export_def_bones=False,
    )
    topo["file"] = fname
    topo["fileSizeBytes"] = os.path.getsize(out_path)
    topo["bones"] = len(BONE_NAMES)
    topo["hasPrimitiveCone"] = False
    topo["hasPrimitiveCylinder"] = False
    return topo


# ==============================================================================
# 5. ANATOMICAL COLOR & DEFORMATION HELPERS FOR COMMERCIAL KAWAII STYLE
# ==============================================================================
def lerp_c(c1, c2, t):
    t = max(0.0, min(1.0, t))
    return tuple(c1[i] * (1.0 - t) + c2[i] * t for i in range(len(c1)))


def soft_cheek_blush(base_col, p, head_center, blush_col=(1.0, 0.45, 0.56)):
    # Rosy blush on lower cheeks below eyes + gentle soft vertical AO gradient
    dx = abs(p.x - head_center[0])
    dy = p.y - (head_center[1] - 0.16)
    dz = p.z - (head_center[2] - 0.04)
    d_cheek = math.hypot(dx - 0.135, dy * 1.4, dz * 1.3)
    blush_t = max(0.0, 1.0 - d_cheek / 0.095) ** 1.8
    # Soft top highlight & under-chin subtle shade
    ao_t = max(0.0, min(1.0, (p.z - (head_center[2] - 0.25)) / 0.48))
    shaded = lerp_c((base_col[0] * 0.88, base_col[1] * 0.86, base_col[2] * 0.90), base_col, ao_t)
    res = lerp_c(shaded, blush_col, blush_t * 0.72)
    return (*res, 1.0)


def smile_recess_deform(p, hc):
    """Carves a gentle cute D-shaped smile dip right below snout + plush puffed cheeks."""
    dx = p.x - hc[0]
    dy = p.y - hc[1]
    dz = p.z - hc[2]
    # Only affect front face (-y)
    if dy < -0.08:
        # Plush cheek fullness
        c_dist = math.hypot(abs(dx) - 0.14, (dz + 0.04) * 1.2)
        if c_dist < 0.11:
            cheek_push = (1.0 - c_dist / 0.11) ** 2 * 0.022
            p = Vector((p.x, p.y - cheek_push, p.z))
        # Cute subtle eye-socket softness
        e_dist = math.hypot(abs(dx) - 0.115, (dz - 0.015) * 1.1)
        if e_dist < 0.068:
            p = Vector((p.x, p.y + (1.0 - e_dist / 0.068) * 0.012, p.z))
        # Cute happy mouth indentation under snout (z ~ hc.z - 0.105)
        mx = abs(dx)
        mz = dz + 0.105
        if mx < 0.055 and -0.032 < mz < 0.014:
            # U-shaped smile curve
            smile_arc = mz - (mx * mx) * 3.8
            if abs(smile_arc) < 0.018:
                depth = (1.0 - abs(smile_arc) / 0.018) * (1.0 - (mx / 0.055) ** 2) * 0.022
                p = Vector((p.x, p.y + depth, p.z))
    return p


# ==============================================================================
# 6. ALL MODULAR BODY PART BUILDERS (PURE QUADS)
# ==============================================================================
def build_all_parts():
    topo_report = {}

    def register(part_id, build_fn, weight_fn, mat_type="coat"):
        t0 = build_and_export_part(part_id, "lod0", build_fn, weight_fn, mat_type)
        t1 = build_and_export_part(part_id, "lod1", build_fn, weight_fn, mat_type)
        topo_report[part_id] = {"lod0": t0, "lod1": t1}
        print(f"Exported {part_id}: LOD0 tris/quads={t0['quads']}q/{t0['tris']}t (ngon={t0['ngons']}) | LOD1={t1['quads']}q")

    # Helper to blend head->neck weights cleanly
    def w_head(p):
        t_neck = max(0.0, min(1.0, (0.43 - p.z) / 0.08))
        return {"Head": 1.0 - t_neck, "Neck": t_neck}

    def w_body(p):
        # Smooth linear weights between Pelvis (y > 0.06), Spine (-0.06..0.06), Chest (y < -0.06), Neck (z > 0.34 & y < -0.08)
        w_p = max(0.0, min(1.0, (p.y + 0.02) / 0.16))
        w_c = max(0.0, min(1.0, (-p.y + 0.02) / 0.16))
        w_s = max(0.0, 1.0 - abs(p.y) / 0.14)
        w_n = max(0.0, min(1.0, (p.z - 0.33) / 0.10)) * max(0.0, min(1.0, (-p.y - 0.04) / 0.12))
        return {"Pelvis": w_p, "Spine": w_s, "Chest": w_c, "Neck": w_n}

    # --- A. HEADS (4) ---
    HC = (0.0, -0.18, 0.53)

    def make_head_builder(base_col, blush_col, scale_xyz, style="pig"):
        def fn(bm, lod):
            cuts = 5 if lod == "lod0" else 3
            def deform(n, lp):
                # Pear-mochi wideness on lower face
                widen = 1.0 + max(0.0, -n.z) * 0.11
                lp2 = Vector((lp.x * widen, lp.y, lp.z))
                if style == "dragon" and n.z > 0.15 and abs(n.x) > 0.35:
                    lp2.y -= 0.015  # subtle friendly brow puff
                if style == "fox":
                    lp2.x *= 1.0 - max(0.0, n.z) * 0.08
                    if abs(n.x) > 0.5 and n.z < 0.0:
                        lp2.x += math.copysign(0.022, n.x)  # fluffy fox side cheek tufts
                return smile_recess_deform(Vector(HC) + lp2, HC) - Vector(HC)

            def col(p, n):
                c = soft_cheek_blush(base_col, p, HC, blush_col)
                # Subtle rosy smile mouth recess interior
                dx = abs(p.x - HC[0])
                dz = p.z - HC[2] + 0.105
                if p.y < HC[1] - 0.15 and dx < 0.052 and abs(dz - (dx * dx) * 3.8) < 0.016:
                    return (0.76, 0.24, 0.36, 1.0)
                return c

            bm_add_quadsphere(bm, HC, scale_xyz, subdiv_cuts=cuts, deform_fn=deform, color_fn=col)

            # Cute tiny 3D rosy smiling tongue tucked flush inside open smile
            bm_add_quadsphere(
                bm, (0.0, -0.376, 0.422), (0.024, 0.010, 0.013),
                subdiv_cuts=2 if lod == "lod0" else 1,
                color_fn=lambda p, n: (0.98, 0.36, 0.48, 1.0)
            )

            # For Dragon head, add cute sculpted golden cheek scales + soft cream chin plates (pure quads!)
            if style == "dragon":
                for sx in (-1, 1):
                    bm_add_quadsphere(
                        bm,
                        (sx * 0.215, -0.17, 0.47),
                        (0.038, 0.045, 0.028),
                        subdiv_cuts=2 if lod == "lod0" else 1,
                        color_fn=lambda p, n: (0.95, 0.80, 0.36, 1.0),
                    )
        return fn

    register("head_pig_hero",   make_head_builder((0.99, 0.78, 0.84), (1.0, 0.44, 0.56), (0.270, 0.246, 0.236), "pig"), w_head)
    register("head_dragon_cute", make_head_builder((0.36, 0.80, 0.66), (0.95, 0.62, 0.60), (0.264, 0.252, 0.234), "dragon"), w_head)
    register("head_rabbit_cute", make_head_builder((0.99, 0.96, 0.99), (1.0, 0.56, 0.70), (0.256, 0.238, 0.234), "rabbit"), w_head)
    register("head_fox_cute",    make_head_builder((0.96, 0.56, 0.28), (1.0, 0.72, 0.58), (0.260, 0.240, 0.230), "fox"), w_head)

    # --- B. BODIES (4) ---
    BC = (0.0, 0.03, 0.265)

    def make_body_builder(coat_col, belly_col, scale_xyz, style="pig"):
        def fn(bm, lod):
            cuts = 5 if lod == "lod0" else 3
            def deform(n, lp):
                # Plump chubby dumpling bottom & tucked chest collar
                pear = 1.0 + max(0.0, -n.z) * 0.14
                neck_tuck = 1.0 - max(0.0, n.z) * 0.08
                return Vector((lp.x * pear * neck_tuck, lp.y * pear, lp.z))

            def col(p, n):
                # Soft cream belly underneath & chest front
                d_belly = math.hypot((p.x) / 0.17, (p.y + 0.04) / 0.24, (p.z - 0.16) / 0.13)
                t_b = max(0.0, min(1.0, (1.1 - d_belly) * 1.4))
                ao = 0.88 + 0.12 * max(0.0, min(1.0, (p.z - 0.05) / 0.36))
                c = lerp_c((coat_col[0] * ao, coat_col[1] * ao, coat_col[2] * ao), belly_col, t_b * 0.85)
                return (*c, 1.0)

            bm_add_quadsphere(bm, BC, scale_xyz, subdiv_cuts=cuts, deform_fn=deform, color_fn=col)
            if style == "dragon":
                for idx, (rz, ry) in enumerate([(0.34, 0.18), (0.27, 0.26), (0.19, 0.30)]):
                    bm_add_quadsphere(
                        bm, (0.0, ry, rz), (0.032, 0.045, 0.035),
                        subdiv_cuts=2 if lod == "lod0" else 1,
                        color_fn=lambda p, n: (0.96, 0.82, 0.34, 1.0)
                    )
            elif style in ("rabbit", "fox"):
                bm_add_quadsphere(
                    bm, (0.0, -0.17, 0.29), (0.11, 0.08, 0.085),
                    subdiv_cuts=2 if lod == "lod0" else 1,
                    color_fn=lambda p, n: (*belly_col, 1.0)
                )
        return fn

    register("body_pig_hero",     make_body_builder((0.99, 0.78, 0.84), (1.0, 0.90, 0.92), (0.278, 0.308, 0.232), "pig"), w_body)
    register("body_dragon_plush", make_body_builder((0.36, 0.80, 0.66), (0.96, 0.89, 0.62), (0.270, 0.318, 0.234), "dragon"), w_body)
    register("body_rabbit_plush", make_body_builder((0.99, 0.96, 0.99), (1.0, 0.86, 0.92), (0.260, 0.296, 0.228), "rabbit"), w_body)
    register("body_fox_agile",    make_body_builder((0.96, 0.56, 0.28), (0.99, 0.94, 0.86), (0.255, 0.306, 0.222), "fox"), w_body)

    # --- C. EARS (4) ---
    def w_ears(p):
        return {"Ear_L": 1.0} if p.x < 0 else {"Ear_R": 1.0}

    def make_ears_builder(outer_col, inner_col, style="pig"):
        def fn(bm, lod):
            segs = 12 if lod == "lod0" else 8
            for sx in (-1, 1):
                if style == "pig":
                    # Cute thick folded chibi pig ears flopping gently forward & down over brow
                    pts = [
                        ((sx * 0.175, -0.15, 0.65), 0.042, 0.030),
                        ((sx * 0.218, -0.20, 0.70), 0.054, 0.026),
                        ((sx * 0.232, -0.26, 0.67), 0.048, 0.022),
                        ((sx * 0.210, -0.30, 0.61), 0.024, 0.014),
                    ]
                elif style == "rabbit":
                    # Tall plush bunny ears tapering gently with rosy inner crease
                    pts = [
                        ((sx * 0.135, -0.15, 0.69), 0.042, 0.028),
                        ((sx * 0.165, -0.16, 0.82), 0.058, 0.026),
                        ((sx * 0.180, -0.17, 0.95), 0.052, 0.022),
                        ((sx * 0.182, -0.18, 1.04), 0.026, 0.014),
                    ]
                elif style == "fox":
                    pts = [
                        ((sx * 0.155, -0.15, 0.68), 0.058, 0.034),
                        ((sx * 0.195, -0.16, 0.78), 0.046, 0.026),
                        ((sx * 0.225, -0.17, 0.87), 0.024, 0.015),
                        ((sx * 0.238, -0.17, 0.92), 0.012, 0.010),
                    ]
                else:  # dragon ear fins
                    pts = [
                        ((sx * 0.195, -0.14, 0.61), 0.024, 0.042),
                        ((sx * 0.265, -0.09, 0.66), 0.022, 0.054),
                        ((sx * 0.325, -0.04, 0.69), 0.016, 0.038),
                        ((sx * 0.365, -0.01, 0.70), 0.010, 0.018),
                    ]

                def ear_col(p, n):
                    # Front-facing inner side gets rosy inner color
                    t_in = max(0.0, min(1.0, (-n.y - 0.15) * 1.4))
                    return (*lerp_c(outer_col, inner_col, t_in), 1.0)

                bm_add_quad_loft(bm, pts, segs=segs, closed=True, color_fn=ear_col)
        return fn

    register("ears_pig_floppy",   make_ears_builder((0.98, 0.68, 0.76), (1.0, 0.82, 0.87), "pig"), w_ears)
    register("ears_rabbit_plush", make_ears_builder((0.98, 0.96, 0.99), (1.0, 0.70, 0.80), "rabbit"), w_ears)
    register("ears_fox_pointed",  make_ears_builder((0.96, 0.52, 0.26), (0.99, 0.88, 0.78), "fox"), w_ears)
    register("ears_dragon_fin",   make_ears_builder((0.24, 0.72, 0.62), (0.96, 0.82, 0.36), "dragon"), w_ears)

    # --- D. EYES (4, GLOSSY 3D ORBS WITH DUAL CATCHLIGHTS) ---
    def w_eyes(p):
        return {"Eye_L": 1.0} if p.x < 0 else {"Eye_R": 1.0}

    def make_eyes_builder(iris_col, rim_col, glow_col):
        def fn(bm, lod):
            cuts = 4 if lod == "lod0" else 2
            for sx in (-1, 1):
                ex = sx * 0.115
                ey = -0.392
                ez = 0.545
                def eye_col(p, n, ex_loc=ex):
                    lx = p.x - ex_loc
                    lz = p.z - ez
                    if lz < -0.008 and abs(lx) < 0.038:
                        t_g = max(0.0, min(1.0, (-lz - 0.008) / 0.034))
                        return (*lerp_c(iris_col, glow_col, t_g * 0.85), 1.0)
                    d_c = math.hypot(lx, lz)
                    if d_c > 0.038:
                        return (*rim_col, 1.0)
                    return (*iris_col, 1.0)

                bm_add_quadsphere(bm, (ex, ey, ez), (0.049, 0.035, 0.056), subdiv_cuts=cuts, color_fn=eye_col)
                # Crisp 3D specular catchlights (pure quad spheres nestled on cornea front)
                bm_add_quadsphere(
                    bm, (ex + 0.015, ey - 0.031, ez + 0.019), (0.015, 0.009, 0.017),
                    subdiv_cuts=2 if lod == "lod0" else 1, color_fn=lambda p, n: (1.0, 1.0, 1.0, 1.0)
                )
                bm_add_quadsphere(
                    bm, (ex - 0.016, ey - 0.032, ez - 0.017), (0.008, 0.006, 0.008),
                    subdiv_cuts=1, color_fn=lambda p, n: (1.0, 1.0, 1.0, 1.0)
                )
        return fn

    register("eyes_pig_cute",      make_eyes_builder((0.12, 0.06, 0.04), (0.05, 0.03, 0.03), (0.48, 0.24, 0.08)), w_eyes, "eye")
    register("eyes_light_radiant", make_eyes_builder((0.18, 0.68, 0.98), (0.08, 0.22, 0.45), (0.98, 0.92, 0.48)), w_eyes, "eye")
    register("eyes_fire_ember",    make_eyes_builder((0.92, 0.24, 0.08), (0.28, 0.04, 0.02), (1.00, 0.78, 0.18)), w_eyes, "eye")
    register("eyes_dark_nebula",   make_eyes_builder((0.52, 0.18, 0.86), (0.09, 0.04, 0.18), (0.95, 0.56, 1.00)), w_eyes, "eye")

    # --- E. SNOUTS (4) ---
    SC = (0.0, -0.415, 0.492)

    def w_snout(p):
        return {"Snout": 0.88, "Head": 0.12}

    def make_snout_builder(snout_col, nostril_col, style="pig"):
        def fn(bm, lod):
            cuts = 3 if lod == "lod0" else 2
            if style == "pig":
                def deform(n, lp):
                    # Flattened pillowy pig snout with REAL indented vertical nostrils
                    lp2 = Vector((lp.x, lp.y * 0.75, lp.z))
                    if n.y < -0.35:
                        d_nost = min(
                            math.hypot((lp.x + 0.022) * 1.4, lp.z * 0.9),
                            math.hypot((lp.x - 0.022) * 1.4, lp.z * 0.9),
                        )
                        if d_nost < 0.017:
                            lp2.y += (1.0 - d_nost / 0.017) * 0.014
                    return lp2

                def col(p, n):
                    d_nost = min(
                        math.hypot((p.x + 0.022) * 1.4, (p.z - SC[2]) * 0.9),
                        math.hypot((p.x - 0.022) * 1.4, (p.z - SC[2]) * 0.9),
                    )
                    t_n = max(0.0, min(1.0, (0.017 - d_nost) / 0.008)) if p.y < SC[1] - 0.01 else 0.0
                    return (*lerp_c(snout_col, nostril_col, t_n), 1.0)

                bm_add_quadsphere(bm, SC, (0.062, 0.042, 0.044), subdiv_cuts=cuts, deform_fn=deform, color_fn=col)
            elif style == "dragon":
                def col(p, n):
                    d_nost = min(
                        math.hypot(p.x + 0.025, p.z - (SC[2] + 0.008)),
                        math.hypot(p.x - 0.025, p.z - (SC[2] + 0.008)),
                    )
                    t_n = max(0.0, min(1.0, (0.013 - d_nost) / 0.006)) if p.y < SC[1] - 0.02 else 0.0
                    return (*lerp_c(snout_col, nostril_col, t_n), 1.0)
                bm_add_quadsphere(bm, (0.0, -0.43, 0.49), (0.072, 0.065, 0.048), subdiv_cuts=cuts, color_fn=col)
            else:  # dainty rabbit/fox button nose
                bm_add_quadsphere(bm, (0.0, -0.415, 0.505), (0.028, 0.024, 0.022), subdiv_cuts=cuts, color_fn=lambda p, n: (*snout_col, 1.0))
        return fn

    register("snout_pig_hero",      make_snout_builder((1.00, 0.64, 0.72), (0.62, 0.24, 0.34), "pig"), w_snout)
    register("snout_dragon_cute",   make_snout_builder((0.46, 0.84, 0.72), (0.14, 0.34, 0.28), "dragon"), w_snout)
    register("snout_rabbit_button", make_snout_builder((1.00, 0.56, 0.68), (0.72, 0.26, 0.40), "button"), w_snout)
    register("snout_fox_button",    make_snout_builder((0.20, 0.14, 0.16), (0.10, 0.08, 0.10), "button"), w_snout)

    # --- F. LEGS (4, PURE QUAD-CAPSULES TOUCHING EXACT Z=0.000, ZERO CONES!) ---
    def w_legs(p):
        # Assign smoothly to closest leg upper/lower bones
        front = p.y < 0.0
        left = p.x < 0.0
        if front and left:
            u, l = "Leg_FL_Upper", "Leg_FL_Lower"
        elif front and not left:
            u, l = "Leg_FR_Upper", "Leg_FR_Lower"
        elif not front and left:
            u, l = "Leg_BL_Upper", "Leg_BL_Lower"
        else:
            u, l = "Leg_BR_Upper", "Leg_BR_Lower"
        t_low = max(0.0, min(1.0, (0.11 - p.z) / 0.06))
        return {u: 1.0 - t_low, l: t_low}

    def make_legs_builder(coat_col, foot_col, style="pig"):
        def fn(bm, lod):
            segs = 12 if lod == "lod0" else 8
            positions = [
                (-0.135, -0.135),  # FL
                ( 0.135, -0.135),  # FR
                (-0.135,  0.145),  # BL
                ( 0.135,  0.145),  # BR
            ]
            for idx, (lx, ly) in enumerate(positions):
                is_back = idx >= 2
                if style == "pig":
                    rings = [
                        ((lx, ly, 0.175), 0.068, 0.068),
                        ((lx, ly, 0.125), 0.058, 0.058),
                        ((lx, ly - 0.005, 0.065), 0.048, 0.052),
                        ((lx, ly - 0.010, 0.016), 0.045, 0.052),
                        ((lx, ly - 0.010, 0.000), 0.036, 0.042),
                    ]
                elif style == "rabbit":
                    # Larger cozy bunny hind paws extending slightly forward
                    ext = -0.038 if is_back else -0.012
                    rings = [
                        ((lx, ly, 0.175), 0.064, 0.068),
                        ((lx, ly, 0.110), 0.052, 0.055),
                        ((lx, ly + ext * 0.5, 0.045), 0.050, 0.068 if is_back else 0.054),
                        ((lx, ly + ext, 0.015), 0.048, 0.072 if is_back else 0.052),
                        ((lx, ly + ext, 0.000), 0.038, 0.058 if is_back else 0.042),
                    ]
                elif style == "dragon":
                    rings = [
                        ((lx, ly, 0.175), 0.072, 0.072),
                        ((lx, ly, 0.115), 0.062, 0.062),
                        ((lx, ly - 0.008, 0.052), 0.056, 0.060),
                        ((lx, ly - 0.014, 0.016), 0.058, 0.064),
                        ((lx, ly - 0.014, 0.000), 0.046, 0.050),
                    ]
                else:  # fox
                    rings = [
                        ((lx, ly, 0.175), 0.058, 0.058),
                        ((lx, ly, 0.115), 0.046, 0.046),
                        ((lx, ly - 0.005, 0.055), 0.040, 0.044),
                        ((lx, ly - 0.010, 0.014), 0.040, 0.046),
                        ((lx, ly - 0.010, 0.000), 0.032, 0.038),
                    ]

                def leg_col(p, n):
                    t_f = max(0.0, min(1.0, (0.048 - p.z) / 0.025))
                    return (*lerp_c(coat_col, foot_col, t_f), 1.0)

                bm_add_quad_loft(bm, rings, segs=segs, closed=True, color_fn=leg_col)

                # Dragon cute rounded ivory claws at base
                if style == "dragon":
                    for cx in (-0.022, 0.0, 0.022):
                        bm_add_quadsphere(
                            bm, (lx + cx, ly - 0.062, 0.018), (0.012, 0.018, 0.014),
                            subdiv_cuts=1, color_fn=lambda p, n: (*foot_col, 1.0)
                        )
        return fn

    register("legs_pig_hoof",   make_legs_builder((0.99, 0.78, 0.83), (0.86, 0.56, 0.64), "pig"), w_legs)
    register("legs_rabbit_paw", make_legs_builder((0.98, 0.96, 0.99), (1.00, 0.84, 0.90), "rabbit"), w_legs)
    register("legs_dragon_claw", make_legs_builder((0.36, 0.78, 0.66), (0.97, 0.92, 0.78), "dragon"), w_legs)
    register("legs_fox_paw",    make_legs_builder((0.96, 0.56, 0.30), (0.30, 0.22, 0.24), "fox"), w_legs)

    # --- G. TAILS (4) ---
    def w_tail(p):
        t1 = max(0.0, min(1.0, (0.39 - p.y) / 0.12))
        t3 = max(0.0, min(1.0, (p.y - 0.45) / 0.12))
        t2 = max(0.0, 1.0 - t1 - t3)
        return {"Pelvis": t1 * 0.45, "Tail_01": t1 * 0.55 + t2 * 0.3, "Tail_02": t2 * 0.7 + t3 * 0.2, "Tail_03": t3 * 0.8}

    def make_tail_builder(col_base, col_tip, style="pig"):
        def fn(bm, lod):
            segs = 12 if lod == "lod0" else 8
            if style == "pig":
                pts = []
                for k in range(13):
                    t = k / 12.0
                    ang = t * math.pi * 2.1
                    y = 0.28 + t * 0.16 + math.sin(ang) * 0.032
                    z = 0.28 + t * 0.12 + (1.0 - math.cos(ang)) * 0.032
                    x = math.sin(t * math.pi) * 0.028
                    r = 0.026 * (1.0 - 0.45 * t)
                    pts.append(((x, y, z), r, r))
                bm_add_quad_loft(bm, pts, segs=segs, closed=True, color_fn=lambda p, n: (*col_base, 1.0))
            elif style == "fox":
                pts = [
                    ((0.0, 0.27, 0.27), 0.042, 0.042),
                    ((0.0, 0.36, 0.32), 0.095, 0.095),
                    ((0.0, 0.47, 0.40), 0.115, 0.115),
                    ((0.0, 0.56, 0.46), 0.078, 0.078),
                    ((0.0, 0.62, 0.48), 0.024, 0.024),
                ]
                bm_add_quad_loft(bm, pts, segs=segs, closed=True,
                                 color_fn=lambda p, n: (*lerp_c(col_base, col_tip, max(0.0, min(1.0, (p.y - 0.48) / 0.10))), 1.0))
            elif style == "dragon":
                pts = [
                    ((0.0, 0.27, 0.27), 0.056, 0.052),
                    ((0.0, 0.37, 0.29), 0.046, 0.044),
                    ((0.0, 0.48, 0.35), 0.036, 0.034),
                    ((0.0, 0.58, 0.43), 0.026, 0.024),
                    ((0.0, 0.64, 0.48), 0.014, 0.014),
                ]
                bm_add_quad_loft(bm, pts, segs=segs, closed=True, color_fn=lambda p, n: (*col_base, 1.0))
                bm_add_quadsphere(bm, (0.0, 0.65, 0.49), (0.075, 0.055, 0.048), subdiv_cuts=2 if lod == "lod0" else 1,
                                  color_fn=lambda p, n: (*col_tip, 1.0))
            else:  # rabbit cotton puff
                bm_add_quadsphere(bm, (0.0, 0.33, 0.26), (0.088, 0.082, 0.084), subdiv_cuts=3 if lod == "lod0" else 2,
                                  color_fn=lambda p, n: (*col_base, 1.0))
        return fn

    register("tail_pig_curly",   make_tail_builder((0.99, 0.72, 0.79), (0.99, 0.72, 0.79), "pig"), w_tail)
    register("tail_fox_fluffy",  make_tail_builder((0.96, 0.56, 0.30), (1.00, 0.96, 0.90), "fox"), w_tail)
    register("tail_dragon_spade", make_tail_builder((0.32, 0.76, 0.64), (0.96, 0.80, 0.32), "dragon"), w_tail)
    register("tail_rabbit_puff", make_tail_builder((0.99, 0.97, 1.00), (0.99, 0.97, 1.00), "rabbit"), w_tail)

    # --- H. HORNS (ANATOMICAL ONLY - NO CROWNS/HALOS!) ---
    def w_horns(p):
        return {"Horn_Socket": 0.90, "Head": 0.10}

    def make_horns_builder(col_base, col_tip, style="dragon"):
        def fn(bm, lod):
            segs = 12 if lod == "lod0" else 8
            if style == "dragon":
                for sx in (-1, 1):
                    # Main S-curved antler stem
                    pts = [
                        ((sx * 0.095, -0.17, 0.71), 0.028, 0.028),
                        ((sx * 0.135, -0.14, 0.79), 0.024, 0.024),
                        ((sx * 0.155, -0.11, 0.88), 0.019, 0.019),
                        ((sx * 0.145, -0.09, 0.96), 0.012, 0.012),
                    ]
                    bm_add_quad_loft(bm, pts, segs=segs, closed=True,
                                     color_fn=lambda p, n: (*lerp_c(col_base, col_tip, (p.z - 0.71) / 0.25), 1.0))
                    # Side tine
                    tine = [
                        ((sx * 0.135, -0.14, 0.79), 0.017, 0.017),
                        ((sx * 0.195, -0.16, 0.84), 0.013, 0.013),
                        ((sx * 0.215, -0.17, 0.89), 0.008, 0.008),
                    ]
                    bm_add_quad_loft(bm, tine, segs=8, closed=True, color_fn=lambda p, n: (*col_tip, 1.0))
            elif style == "ram":
                for sx in (-1, 1):
                    pts = []
                    for k in range(10):
                        t = k / 9.0
                        ang = t * math.pi * 1.45
                        x = sx * (0.12 + math.sin(ang * 0.6) * 0.10)
                        y = -0.15 + math.sin(ang) * 0.09
                        z = 0.71 + math.cos(ang * 0.9) * 0.08
                        r = 0.036 * (1.0 - 0.62 * t)
                        pts.append(((x, y, z), r, r))
                    bm_add_quad_loft(bm, pts, segs=segs, closed=True,
                                     color_fn=lambda p, n: (*lerp_c(col_base, col_tip, 0.5), 1.0))
            else:  # unicorn central pearl spiral horn
                pts = [
                    ((0.0, -0.27, 0.71), 0.032, 0.032),
                    ((0.0, -0.29, 0.79), 0.024, 0.024),
                    ((0.0, -0.31, 0.87), 0.016, 0.016),
                    ((0.0, -0.33, 0.95), 0.008, 0.008),
                ]
                bm_add_quad_loft(bm, pts, segs=segs, closed=True,
                                 color_fn=lambda p, n: (*lerp_c(col_base, col_tip, (p.z - 0.71) / 0.24), 1.0))
        return fn

    register("horns_dragon_antler",  make_horns_builder((0.92, 0.72, 0.24), (1.00, 0.92, 0.56), "dragon"), w_horns)
    register("horns_ram_curl",       make_horns_builder((0.88, 0.78, 0.64), (0.98, 0.92, 0.82), "ram"), w_horns)
    register("horns_unicorn_spiral", make_horns_builder((0.96, 0.86, 0.98), (0.99, 0.82, 0.38), "unicorn"), w_horns)

    # --- I. NATURAL SPECIAL FEATURES (BIOLOGICAL ONLY - CLEAR OUTSIDE TORSO!) ---
    def w_wings(p):
        left = p.x < 0
        dx = abs(p.x)
        t_outer = max(0.0, min(1.0, (dx - 0.38) / 0.16))
        if left:
            return {"Chest": max(0.0, 0.25 - t_outer), "Wing_L_01": 0.75 * (1.0 - t_outer), "Wing_L_02": t_outer}
        else:
            return {"Chest": max(0.0, 0.25 - t_outer), "Wing_R_01": 0.75 * (1.0 - t_outer), "Wing_R_02": t_outer}

    def make_wings_builder(style="angel"):
        def fn(bm, lod):
            cuts = 2 if lod == "lod0" else 1
            if style == "angel":
                # Cohesive sculpted curved angel wings anchored snugly to shoulder X=0.22..0.52 (no floating gaps)
                segs = 12 if lod == "lod0" else 8
                for sx in (-1, 1):
                    arch = [
                        ((sx * 0.22, 0.01, 0.33), 0.028, 0.055),
                        ((sx * 0.31, 0.03, 0.38), 0.030, 0.072),
                        ((sx * 0.42, 0.06, 0.44), 0.026, 0.078),
                        ((sx * 0.52, 0.09, 0.49), 0.018, 0.052),
                        ((sx * 0.57, 0.11, 0.51), 0.010, 0.022),
                    ]
                    bm_add_quad_loft(bm, arch, segs=segs, closed=True,
                                     color_fn=lambda p, n: (*lerp_c((1.0, 0.98, 0.95), (0.99, 0.88, 0.54), max(0.0, min(1.0, (abs(p.x) - 0.34) / 0.22))), 1.0))
                    # Nested soft secondary feathers tucked seamlessly under main wing arch
                    for (fx, fy, fz, sc) in [
                        (sx * 0.32, 0.05, 0.33, (0.085, 0.024, 0.046)),
                        (sx * 0.40, 0.08, 0.38, (0.095, 0.022, 0.044)),
                    ]:
                        bm_add_quadsphere(
                            bm, (fx, fy, fz), sc, subdiv_cuts=cuts,
                            color_fn=lambda p, n: (*lerp_c((1.0, 0.98, 0.95), (0.99, 0.88, 0.54), 0.35), 1.0)
                        )
            elif style == "dragon":
                segs = 10 if lod == "lod0" else 8
                for sx in (-1, 1):
                    # Arm strut + 2 wing fingers outside torso (X >= 0.24)
                    strut = [
                        ((sx * 0.24, 0.02, 0.36), 0.024, 0.024),
                        ((sx * 0.39, 0.07, 0.47), 0.020, 0.020),
                        ((sx * 0.58, 0.12, 0.56), 0.012, 0.012),
                    ]
                    bm_add_quad_loft(bm, strut, segs=8, closed=True, color_fn=lambda p, n: (0.94, 0.76, 0.26, 1.0))
                    # Sculpted quad-wing membrane pillowed cleanly behind strut
                    bm_add_quadsphere(
                        bm, (sx * 0.44, 0.10, 0.42), (0.17, 0.022, 0.11), subdiv_cuts=cuts,
                        deform_fn=lambda n, lp, s=sx: Vector((lp.x, lp.y, lp.z + (lp.x * s) * 0.32)),
                        color_fn=lambda p, n: (0.22, 0.72, 0.64, 1.0)
                    )
            else:  # water_fins (dorsal + cheek/side fins)
                bm_add_quadsphere(bm, (0.0, 0.12, 0.44), (0.022, 0.12, 0.075), subdiv_cuts=cuts,
                                  color_fn=lambda p, n: (0.42, 0.88, 0.96, 1.0))
                for sx in (-1, 1):
                    bm_add_quadsphere(bm, (sx * 0.28, 0.02, 0.34), (0.065, 0.095, 0.018), subdiv_cuts=cuts,
                                      color_fn=lambda p, n: (0.56, 0.94, 0.98, 1.0))
        return fn

    register("spec_angel_wings",  make_wings_builder("angel"), w_wings)
    register("spec_dragon_wings", make_wings_builder("dragon"), w_wings)
    register("spec_water_fins",   make_wings_builder("fins"), lambda p: {"Chest": 0.6, "Spine": 0.4})

    # --- J. COSMETIC ACCESSORIES (LAYER C - STRICTLY NON-INHERITED!) ---
    def make_cos_crown(bm, lod):
        segs = 12 if lod == "lod0" else 8
        pts = []
        for k in range(13):
            ang = 2.0 * math.pi * k / 12.0
            r = 0.095
            pts.append(((math.cos(ang) * r, -0.18 + math.sin(ang) * r, 0.735), 0.018, 0.026))
        bm_add_quad_loft(bm, pts, segs=8, closed=True, color_fn=lambda p, n: (1.0, 0.82, 0.22, 1.0))
        for k in range(5):
            ang = 2.0 * math.pi * k / 5.0
            bm_add_quadsphere(bm, (math.cos(ang) * 0.088, -0.18 + math.sin(ang) * 0.088, 0.775),
                              (0.018, 0.018, 0.026), subdiv_cuts=1,
                              color_fn=lambda p, n: (1.0, 0.86, 0.28, 1.0))

    def make_cos_halo(bm, lod):
        pts = []
        for k in range(17):
            ang = 2.0 * math.pi * k / 16.0
            pts.append(((math.cos(ang) * 0.14, -0.18 + math.sin(ang) * 0.14, 0.84), 0.013, 0.013))
        bm_add_quad_loft(bm, pts, segs=8, closed=True, color_fn=lambda p, n: (1.0, 0.92, 0.44, 1.0))

    register("cos_royal_crown", make_cos_crown, w_horns, "cosmetic")
    register("cos_star_halo",   make_cos_halo, w_horns, "cosmetic")

    # Export canonical shared rig WITH all 10 NLA animations
    build_and_export_part("pigora_quadruped_shared_rig_v1", "rig", None, None, is_rig_only=True)

    # Save topology report
    topo_path = os.path.join(DATA_DIR, "topology_report.json")
    with open(topo_path, "w", encoding="utf-8") as f:
        json.dump(topo_report, f, indent=2)
    print(f"Saved topology report ({len(topo_report)} parts x 2 LODs) -> {topo_path}")


if __name__ == "__main__":
    generate_pbr_textures()
    build_all_parts()
    print("PHASE2_BLENDER_BUILD_COMPLETE")
