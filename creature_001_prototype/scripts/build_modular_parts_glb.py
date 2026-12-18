# CREATURE-001 Isolated Prototype: Blender 5.3 Modular 3D Parts Builder
# Outputs smooth SubD PBR .glb parts into docs/game_audit/creature_001/prototype/assets/parts/
# Strictly READ-ONLY on production assets.

import os
import math
import bpy
import bmesh
from mathutils import Vector, Euler

OUT_DIR = r"c:\Users\Admin\Downloads\SOURCE\SoucePigFarmGame\docs\game_audit\creature_001\prototype\assets\parts"
os.makedirs(OUT_DIR, exist_ok=True)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_mat(name, base_color, roughness=0.55, metallic=0.0, emission=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*base_color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if emission is not None and "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def add_subsurf_smooth(obj, levels=2):
    mod = obj.modifiers.new(name="Subsurf", type="SUBSURF")
    mod.levels = levels
    mod.render_levels = levels
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.shade_smooth()
    bpy.ops.object.modifier_apply(modifier=mod.name)
    obj.select_set(False)


def add_sphere(name, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), subdiv=3, mat=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=1.0, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    obj.rotation_euler = rot
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.ops.object.shade_smooth()
    if mat:
        obj.data.materials.append(mat)
    return obj


def add_capsule(name, loc=(0, 0, 0), r=0.1, depth=0.3, rot=(0, 0, 0), mat=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=r, depth=depth, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    add_subsurf_smooth(obj, 1)
    if mat:
        obj.data.materials.append(mat)
    return obj


def add_tapered_limb(name, base_loc, top_r, bot_r, height, rot=(0, 0, 0), mat=None):
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=bot_r, radius2=top_r, depth=height, location=(0, 0, -height * 0.5))
    obj = bpy.context.active_object
    obj.name = name
    obj.location = (base_loc[0], base_loc[1], base_loc[2] - height * 0.5)
    obj.rotation_euler = rot
    add_subsurf_smooth(obj, 1)
    if mat:
        obj.data.materials.append(mat)
    return obj


def add_curved_horn(name, loc, rot, length=0.28, base_r=0.055, mat=None, curve_back=0.14):
    mesh = bpy.data.meshes.new(name + "_mesh")
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    segs = 8
    rings = 10
    verts_rings = []
    for i in range(rings + 1):
        t = i / rings
        r = base_r * (1.0 - 0.86 * (t ** 0.85))
        cz = t * length
        cy = math.sin(t * math.pi * 0.8) * curve_back
        ring = []
        for s in range(segs):
            ang = 2 * math.pi * s / segs
            v = bm.verts.new((math.cos(ang) * r, cy + math.sin(ang) * r, cz))
            ring.append(v)
        verts_rings.append(ring)
    for i in range(rings):
        for s in range(segs):
            s2 = (s + 1) % segs
            bm.faces.new((verts_rings[i][s], verts_rings[i][s2], verts_rings[i + 1][s2], verts_rings[i + 1][s]))
    bm.faces.new(verts_rings[0][::-1])
    bm.faces.new(verts_rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    obj.location = loc
    obj.rotation_euler = rot
    add_subsurf_smooth(obj, 1)
    if mat:
        obj.data.materials.append(mat)
    return obj


def add_curved_tail(name, segs_pts, radii, mat=None):
    mesh = bpy.data.meshes.new(name + "_mesh")
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    sides = 10
    rings = []
    for idx, pt in enumerate(segs_pts):
        p = Vector(pt)
        if idx < len(segs_pts) - 1:
            tan = (Vector(segs_pts[idx + 1]) - p).normalized()
        else:
            tan = (p - Vector(segs_pts[idx - 1])).normalized()
        up = Vector((1, 0, 0)) if abs(tan.x) < 0.85 else Vector((0, 0, 1))
        b1 = tan.cross(up).normalized()
        b2 = tan.cross(b1).normalized()
        r = radii[idx]
        ring = []
        for s in range(sides):
            ang = 2 * math.pi * s / sides
            v = p + (b1 * math.cos(ang) + b2 * math.sin(ang)) * r
            ring.append(bm.verts.new(v))
        rings.append(ring)
    for i in range(len(rings) - 1):
        for s in range(sides):
            s2 = (s + 1) % sides
            bm.faces.new((rings[i][s], rings[i][s2], rings[i + 1][s2], rings[i + 1][s]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    add_subsurf_smooth(obj, 1)
    if mat:
        obj.data.materials.append(mat)
    return obj


def export_part(filename):
    path = os.path.join(OUT_DIR, f"{filename}.glb")
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        export_yup=True,
        use_selection=True,
        export_apply=True
    )
    print(f"Exported {filename}.glb ({os.path.getsize(path)} B)")


# Base neutral clay materials (can be tinted cleanly per coat/bloodline in Three.js!)
def build_bodies():
    specs = {
        "body_pig": ((0.96, 0.72, 0.78), (0.34, 0.41, 0.31), (0.98, 0.84, 0.87), False),
        "body_dragon": ((0.22, 0.70, 0.56), (0.31, 0.46, 0.33), (0.92, 0.82, 0.45), True),
        "body_rabbit": ((0.96, 0.94, 0.97), (0.29, 0.36, 0.32), (0.98, 0.82, 0.88), False),
        "body_fox": ((0.94, 0.46, 0.22), (0.30, 0.42, 0.31), (0.98, 0.94, 0.86), False),
        "body_lion": ((0.93, 0.68, 0.26), (0.33, 0.43, 0.32), (0.98, 0.88, 0.62), False),
        "body_angel": ((0.97, 0.96, 1.00), (0.31, 0.37, 0.33), (0.96, 0.83, 0.36), False),
    }
    for name, (col, sc, belly_col, has_scales) in specs.items():
        clear_scene()
        m_main = make_mat(name + "_coat", col, roughness=0.58)
        m_belly = make_mat(name + "_belly", belly_col, roughness=0.62)
        add_sphere("Torso", loc=(0, 0, 0), scale=sc, mat=m_main)
        add_sphere("Belly", loc=(0, -sc[1] * 0.45, -sc[2] * 0.14), scale=(sc[0] * 0.74, sc[1] * 0.58, sc[2] * 0.68), mat=m_belly)
        if has_scales:
            m_ridge = make_mat("dragon_ridge", (0.94, 0.78, 0.28), roughness=0.35, metallic=0.35)
            for idx, (ry, rz) in enumerate([(0.16, 0.26), (0.28, 0.17), (0.37, 0.06)]):
                add_curved_horn(f"Scale_{idx}", (0, ry, rz), (0.45 + idx * 0.15, 0, 0), length=0.11, base_r=0.032, mat=m_ridge, curve_back=0.03)
        if name == "body_lion":
            m_collar = make_mat("lion_chest_mane", (0.78, 0.42, 0.14), roughness=0.65)
            add_sphere("ChestTuft", loc=(0, -sc[1] * 0.65, 0.08), scale=(0.24, 0.18, 0.20), mat=m_collar)
        export_part(name)


def build_heads():
    specs = {
        "head_pig": ((0.96, 0.72, 0.78), (0.29, 0.27, 0.26), False),
        "head_dragon": ((0.22, 0.70, 0.56), (0.27, 0.30, 0.24), True),
        "head_rabbit": ((0.96, 0.94, 0.97), (0.25, 0.24, 0.25), False),
        "head_fox": ((0.94, 0.46, 0.22), (0.27, 0.26, 0.24), False),
        "head_lion": ((0.93, 0.68, 0.26), (0.28, 0.27, 0.26), False),
        "head_angel": ((0.98, 0.95, 0.96), (0.27, 0.25, 0.26), False),
    }
    for name, (col, sc, brow) in specs.items():
        clear_scene()
        m_head = make_mat(name + "_skin", col, roughness=0.56)
        add_sphere("Cranium", loc=(0, 0, 0), scale=sc, mat=m_head)
        # Cute cheeks
        m_cheek = make_mat(name + "_cheek", (min(1, col[0] + 0.04), col[1] * 0.85, col[2] * 0.9), roughness=0.62)
        for sx in (-1, 1):
            add_sphere(f"Cheek_{sx}", loc=(sx * sc[0] * 0.62, -sc[1] * 0.52, -sc[2] * 0.18), scale=(0.08, 0.06, 0.065), mat=m_cheek)
        if brow:
            m_crest = make_mat("dragon_brow", (0.94, 0.78, 0.28), roughness=0.35, metallic=0.3)
            for sx in (-1, 1):
                add_curved_horn(f"Brow_{sx}", (sx * 0.11, -0.14, 0.12), (-0.4, sx * 0.35, 0), length=0.14, base_r=0.03, mat=m_crest, curve_back=0.05)
        if name == "head_lion":
            m_mane = make_mat("lion_mane", (0.72, 0.34, 0.10), roughness=0.68)
            for k in range(10):
                ang = 2 * math.pi * k / 10
                add_sphere(f"Mane_{k}", loc=(math.cos(ang) * 0.26, 0.05, math.sin(ang) * 0.24), scale=(0.11, 0.10, 0.11), mat=m_mane)
        if name == "head_angel":
            m_glow = make_mat("angel_blush", (0.98, 0.76, 0.82), roughness=0.5, emission=(1.0, 0.85, 0.7), emission_strength=0.15)
            add_sphere("ForeheadGem", loc=(0, -sc[1] * 0.92, 0.10), scale=(0.045, 0.025, 0.045), mat=m_glow)
        export_part(name)


def build_ears():
    # Origin (0,0,0) is head center offset anchor (left/right pair built symmetrically)
    specs = {
        "ears_pig": ((0.96, 0.65, 0.73), (0.08, 0.05, 0.10), (0.35, 0.0, -0.45), 0.19, 0.16),
        "ears_dragon": ((0.18, 0.62, 0.48), (0.045, 0.11, 0.065), (-0.25, 0.4, -0.35), 0.21, 0.15),
        "ears_rabbit": ((0.97, 0.94, 0.98), (0.065, 0.045, 0.22), (-0.18, 0.0, -0.15), 0.14, 0.32),
        "ears_fox": ((0.95, 0.44, 0.18), (0.07, 0.055, 0.13), (-0.12, 0.0, -0.30), 0.17, 0.23),
        "ears_lion": ((0.92, 0.66, 0.22), (0.07, 0.04, 0.07), (0.0, 0.0, -0.25), 0.20, 0.18),
    }
    for name, (col, sc, rot, offx, offz) in specs.items():
        clear_scene()
        m_ear = make_mat(name + "_mat", col, roughness=0.55)
        m_in = make_mat(name + "_inner", (0.98, 0.76, 0.80), roughness=0.6)
        for sx in (-1, 1):
            add_sphere(f"Ear_{sx}", loc=(sx * offx, 0.02, offz), scale=sc, rot=(rot[0], rot[1] * sx, rot[2] * sx), mat=m_ear)
            add_sphere(f"EarIn_{sx}", loc=(sx * offx, -sc[1] * 0.45, offz - 0.01), scale=(sc[0] * 0.6, sc[1] * 0.4, sc[2] * 0.65), rot=(rot[0], rot[1] * sx, rot[2] * sx), mat=m_in)
        export_part(name)


def build_eyes():
    specs = {
        "eyes_cute": ((0.08, 0.08, 0.11), None, 0.0),
        "eyes_fire": ((0.95, 0.30, 0.08), (1.0, 0.38, 0.10), 1.4),
        "eyes_light": ((0.22, 0.72, 0.98), (0.55, 0.88, 1.0), 1.2),
        "eyes_dark": ((0.62, 0.18, 0.88), (0.78, 0.28, 1.0), 1.3),
    }
    for name, (iris_col, em_col, em_str) in specs.items():
        clear_scene()
        m_sclera = make_mat(name + "_white", (0.98, 0.98, 0.99), roughness=0.18)
        m_iris = make_mat(name + "_iris", iris_col, roughness=0.12, emission=em_col, emission_strength=em_str)
        m_shine = make_mat(name + "_shine", (1.0, 1.0, 1.0), roughness=0.05, emission=(1, 1, 1), emission_strength=1.5)
        for sx in (-1, 1):
            add_sphere(f"Eyeball_{sx}", loc=(sx * 0.11, 0.0, 0.0), scale=(0.058, 0.042, 0.064), mat=m_sclera)
            add_sphere(f"Iris_{sx}", loc=(sx * 0.11, -0.028, 0.0), scale=(0.042, 0.028, 0.048), mat=m_iris)
            add_sphere(f"Highlight_{sx}", loc=(sx * 0.11 - sx * 0.015, -0.048, 0.02), scale=(0.015, 0.010, 0.015), mat=m_shine)
        export_part(name)


def build_snouts():
    specs = {
        "snout_pig": ((0.99, 0.56, 0.68), (0.105, 0.062, 0.072), True),
        "snout_dragon": ((0.18, 0.64, 0.50), (0.10, 0.115, 0.070), True),
        "snout_fox": ((0.97, 0.92, 0.84), (0.075, 0.105, 0.060), False),
        "snout_lion": ((0.96, 0.86, 0.64), (0.10, 0.075, 0.068), False),
    }
    for name, (col, sc, two_nostril) in specs.items():
        clear_scene()
        m_sn = make_mat(name + "_mat", col, roughness=0.45)
        m_nose = make_mat(name + "_nostril", (0.28, 0.14, 0.18), roughness=0.38)
        add_sphere("Muzzle", loc=(0, -sc[1] * 0.4, 0), scale=sc, mat=m_sn)
        if two_nostril:
            for sx in (-1, 1):
                add_sphere(f"Nostril_{sx}", loc=(sx * sc[0] * 0.38, -sc[1] * 1.25, 0.01), scale=(0.018, 0.012, 0.022), mat=m_nose)
        else:
            add_sphere("NoseTip", loc=(0, -sc[1] * 1.32, 0.025), scale=(0.032, 0.022, 0.022), mat=m_nose)
        export_part(name)


def build_legs():
    specs = {
        "legs_pig": ((0.95, 0.68, 0.75), (0.42, 0.34, 0.38), 0.068, 0.056, 0.24),
        "legs_dragon": ((0.20, 0.66, 0.52), (0.86, 0.72, 0.28), 0.074, 0.062, 0.26),
        "legs_rabbit": ((0.97, 0.94, 0.98), (0.98, 0.80, 0.86), 0.062, 0.054, 0.23),
        "legs_lion": ((0.92, 0.66, 0.24), (0.82, 0.52, 0.18), 0.072, 0.062, 0.25),
    }
    for name, (col, hoof_col, top_r, bot_r, h) in specs.items():
        clear_scene()
        m_leg = make_mat(name + "_mat", col, roughness=0.56)
        m_hoof = make_mat(name + "_hoof", hoof_col, roughness=0.35)
        for lx, ly in [(-0.15, -0.17), (0.15, -0.17), (-0.15, 0.17), (0.15, 0.17)]:
            add_tapered_limb(f"Leg_{lx}_{ly}", (lx, ly, 0.04), top_r, bot_r, h, mat=m_leg)
            add_sphere(f"Foot_{lx}_{ly}", loc=(lx, ly - 0.015, -h + 0.045), scale=(bot_r * 1.15, bot_r * 1.35, 0.042), mat=m_hoof)
        export_part(name)


def build_tails():
    # Origin (0,0,0) at back of torso
    clear_scene()
    m_pig = make_mat("tail_pig_mat", (0.96, 0.66, 0.74), roughness=0.55)
    pts = [(0, 0, 0)]
    for i in range(1, 13):
        t = i / 12
        ang = t * math.pi * 2.2
        pts.append((math.sin(ang) * 0.055 * (1 - 0.2 * t), t * 0.13, math.cos(ang) * 0.045 + 0.04 * t))
    add_curved_tail("TailPig", pts, [0.024 - 0.008 * (i / 12) for i in range(13)], mat=m_pig)
    export_part("tail_pig")

    clear_scene()
    m_drg = make_mat("tail_drg_mat", (0.20, 0.68, 0.54), roughness=0.45)
    m_tip = make_mat("tail_drg_tip", (0.96, 0.78, 0.24), roughness=0.32, metallic=0.35)
    dpts = [(0, 0, 0), (0, 0.12, -0.02), (0.04, 0.25, 0.02), (0.08, 0.36, 0.10), (0.06, 0.44, 0.19)]
    add_curved_tail("TailDragon", dpts, [0.075, 0.060, 0.045, 0.030, 0.018], mat=m_drg)
    add_sphere("TailSpade", loc=(0.06, 0.46, 0.21), scale=(0.055, 0.045, 0.065), rot=(0.4, 0, 0), mat=m_tip)
    export_part("tail_dragon")

    clear_scene()
    m_fox = make_mat("tail_fox_mat", (0.96, 0.48, 0.18), roughness=0.62)
    m_ftip = make_mat("tail_fox_tip", (0.99, 0.96, 0.92), roughness=0.60)
    for sx, off in [(-0.08, -0.06), (0.0, 0.0), (0.08, 0.06)]:
        fpts = [(sx * 0.2, 0, 0), (sx, 0.13, 0.06), (sx * 1.4, 0.26, 0.18)]
        add_curved_tail(f"FoxTail_{sx}", fpts, [0.042, 0.082, 0.048], mat=m_fox)
        add_sphere(f"FoxTip_{sx}", loc=(sx * 1.45, 0.28, 0.20), scale=(0.042, 0.045, 0.055), mat=m_ftip)
    export_part("tail_fox")

    clear_scene()
    m_lion = make_mat("tail_lion_mat", (0.92, 0.66, 0.22), roughness=0.58)
    m_ltuft = make_mat("tail_lion_tuft", (0.68, 0.30, 0.10), roughness=0.65)
    lpts = [(0, 0, 0), (0.04, 0.12, -0.03), (0.07, 0.24, 0.04), (0.06, 0.31, 0.12)]
    add_curved_tail("TailLion", lpts, [0.026, 0.022, 0.018, 0.015], mat=m_lion)
    add_sphere("LionTuft", loc=(0.06, 0.33, 0.14), scale=(0.055, 0.06, 0.065), mat=m_ltuft)
    export_part("tail_lion")

    clear_scene()
    m_rab = make_mat("tail_rab_mat", (0.99, 0.96, 0.99), roughness=0.65)
    add_sphere("CottonTail", loc=(0, 0.05, 0.02), scale=(0.095, 0.095, 0.095), mat=m_rab)
    export_part("tail_rabbit")


def build_horns():
    # Origin (0,0,0) at top of head
    clear_scene()
    m_none = make_mat("horns_none_mat", (1, 1, 1), roughness=0.5)
    add_sphere("EmptyPin", loc=(0, 0, 0), scale=(0.002, 0.002, 0.002), mat=m_none)
    export_part("horns_none")

    clear_scene()
    m_dhorn = make_mat("horns_dragon_mat", (0.95, 0.78, 0.26), roughness=0.30, metallic=0.45)
    for sx in (-1, 1):
        add_curved_horn(f"DragonHorn_{sx}", (sx * 0.11, 0.03, 0.0), (0.25, sx * 0.32, 0), length=0.28, base_r=0.048, mat=m_dhorn, curve_back=0.12)
    export_part("horns_dragon")

    clear_scene()
    m_gold = make_mat("horns_crown_gold", (0.98, 0.80, 0.18), roughness=0.22, metallic=0.75)
    m_gem = make_mat("horns_crown_gem", (0.92, 0.18, 0.36), roughness=0.10, emission=(1.0, 0.2, 0.4), emission_strength=0.6)
    add_capsule("CrownBand", loc=(0, 0, 0.03), r=0.12, depth=0.06, mat=m_gold)
    for k in range(5):
        ang = 2 * math.pi * k / 5
        add_curved_horn(f"CrownTip_{k}", (math.cos(ang) * 0.10, math.sin(ang) * 0.10, 0.055), (0, 0, 0), length=0.085, base_r=0.025, mat=m_gold, curve_back=0.0)
    add_sphere("CrownGem", loc=(0, -0.125, 0.04), scale=(0.025, 0.015, 0.032), mat=m_gem)
    export_part("horns_crown")

    clear_scene()
    m_halo = make_mat("horns_halo_mat", (1.0, 0.90, 0.38), roughness=0.15, metallic=0.5, emission=(1.0, 0.88, 0.35), emission_strength=1.4)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.16, minor_radius=0.022, location=(0, 0.02, 0.13))
    torus = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    torus.data.materials.append(m_halo)
    export_part("horns_halo")

    clear_scene()
    m_uni = make_mat("horns_uni_mat", (0.85, 0.92, 1.0), roughness=0.20, metallic=0.35, emission=(0.7, 0.85, 1.0), emission_strength=0.5)
    add_curved_horn("UnicornHorn", (0, -0.06, 0.0), (-0.35, 0, 0), length=0.26, base_r=0.042, mat=m_uni, curve_back=0.02)
    export_part("horns_unicorn")


def build_special():
    # Origin (0,0,0) at upper back of torso
    clear_scene()
    m_none = make_mat("spec_none_mat", (1, 1, 1), roughness=0.5)
    add_sphere("EmptySpec", loc=(0, 0, 0), scale=(0.002, 0.002, 0.002), mat=m_none)
    export_part("spec_none")

    clear_scene()
    m_wing_bone = make_mat("dw_bone", (0.94, 0.78, 0.28), roughness=0.32, metallic=0.4)
    m_wing_mem = make_mat("dw_mem", (0.16, 0.72, 0.62), roughness=0.42)
    for sx in (-1, 1):
        add_curved_horn(f"WingArm_{sx}", (sx * 0.16, 0.0, 0.04), (0.35, sx * 0.95, 0), length=0.36, base_r=0.028, mat=m_wing_bone, curve_back=0.08)
        add_sphere(f"WingWeb_{sx}", loc=(sx * 0.36, 0.08, 0.11), scale=(0.21, 0.018, 0.14), rot=(0.2, sx * -0.35, sx * 0.25), mat=m_wing_mem)
    export_part("spec_dragon_wings")

    clear_scene()
    m_aw = make_mat("angel_wing_mat", (0.99, 0.98, 1.0), roughness=0.40, emission=(0.95, 0.92, 1.0), emission_strength=0.25)
    for sx in (-1, 1):
        for f_idx, (fx, fz, fs) in enumerate([(0.24, 0.12, 0.16), (0.35, 0.05, 0.14), (0.29, -0.04, 0.12)]):
            add_sphere(f"Feather_{sx}_{f_idx}", loc=(sx * fx, 0.06, fz), scale=(fs, 0.022, fs * 0.48), rot=(0.15, sx * -0.35, sx * 0.22), mat=m_aw)
    export_part("spec_angel_wings")

    clear_scene()
    m_fin = make_mat("water_fin_mat", (0.20, 0.80, 0.95), roughness=0.25, emission=(0.2, 0.75, 0.95), emission_strength=0.4)
    for k, (fz, scz) in enumerate([(0.08, 0.13), (0.0, 0.11), (-0.08, 0.09)]):
        add_sphere(f"Fin_{k}", loc=(0, 0.05 + k * 0.03, fz), scale=(0.020, 0.11, scz), rot=(0.4, 0, 0), mat=m_fin)
    export_part("spec_water_fins")

    clear_scene()
    m_crys = make_mat("crystal_mat", (0.65, 0.35, 0.96), roughness=0.15, metallic=0.25, emission=(0.65, 0.35, 1.0), emission_strength=0.6)
    for k, (cx, cz) in enumerate([(-0.09, 0.07), (0.0, 0.10), (0.09, 0.07), (-0.06, -0.05), (0.06, -0.05)]):
        add_curved_horn(f"Spike_{k}", (cx, 0.02, cz), (0.55, cx * 2.0, 0), length=0.18, base_r=0.035, mat=m_crys, curve_back=0.02)
    export_part("spec_crystal_spikes")


if __name__ == "__main__":
    build_bodies()
    build_heads()
    build_ears()
    build_eyes()
    build_snouts()
    build_legs()
    build_tails()
    build_horns()
    build_special()
    print("ALL_MODULAR_PARTS_BUILT_OK")
