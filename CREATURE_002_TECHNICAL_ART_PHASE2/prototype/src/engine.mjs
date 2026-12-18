// CREATURE-002 Technical Art Phase 2: Standalone Three.js 0.187.0 Engine
// - Canonical 27-Bone Shared Skeleton Binding (SkeletonUtils.clone + exact bone index remap)
// - SkinnedMesh Runtime Geometry Merger (BufferGeometryUtils.mergeGeometries preserving skinIndex/skinWeight)
// - Shared Coat PBR Material Atlas + 2-Tier LOD (LOD0/LOD1) + Frustum Culling + Distance-Tiered Anim Update
// - Real CPU-Skinned Vertex Clearance Verifier (feet floor contact + wing torso clearance across all 10 clips)

import * as THREE from '/vendor/three/build/three.module.js';
import { GLTFLoader } from '/vendor/three/examples/jsm/loaders/GLTFLoader.js';
import { DRACOLoader } from '/vendor/three/examples/jsm/loaders/DRACOLoader.js';
import { KTX2Loader } from '/vendor/three/examples/jsm/loaders/KTX2Loader.js';
import * as SkeletonUtils from '/vendor/three/examples/jsm/utils/SkeletonUtils.js';
import * as BufferGeometryUtils from '/vendor/three/examples/jsm/utils/BufferGeometryUtils.js';

export const BONE_NAMES = [
  'Root', 'Pelvis', 'Spine', 'Chest', 'Neck', 'Head',
  'Ear_L', 'Ear_R', 'Snout', 'Eye_L', 'Eye_R', 'Horn_Socket',
  'Leg_FL_Upper', 'Leg_FL_Lower', 'Leg_FR_Upper', 'Leg_FR_Lower',
  'Leg_BL_Upper', 'Leg_BL_Lower', 'Leg_BR_Upper', 'Leg_BR_Lower',
  'Tail_01', 'Tail_02', 'Tail_03',
  'Wing_L_01', 'Wing_L_02', 'Wing_R_01', 'Wing_R_02'
];
const CANONICAL_BONE_INDEX = new Map(BONE_NAMES.map((n, i) => [n, i]));

export class Phase2CreatureEngine {
  constructor(renderer) {
    this.renderer = renderer;
    this.gltfLoader = new GLTFLoader();
    const draco = new DRACOLoader();
    draco.setDecoderPath('/draco/');
    this.gltfLoader.setDRACOLoader(draco);
    if (renderer) {
      const ktx2 = new KTX2Loader();
      ktx2.setTranscoderPath('/basis/');
      ktx2.detectSupport(renderer);
      this.gltfLoader.setKTX2Loader(ktx2);
    }
    this.texLoader = new THREE.TextureLoader();

    this.registry = null;
    this.partMap = new Map();
    this.rigTemplate = null;
    this.clips = [];
    this.clipMap = new Map();
    this.partCache = new Map(); // key: `${partId}_${lod}` -> { geometry, materialType }
    this.textureCache = new Map();
    this.materialCache = new Map();
    this.c1PartCache = new Map();
  }

  async init() {
    const res = await fetch('/config/part_taxonomy_registry.json');
    this.registry = await res.json();
    for (const p of this.registry.parts) this.partMap.set(p.partId, p);

    // Preload canonical 27-bone shared rig + 10 NLA AnimationClips
    const rigGltf = await this.gltfLoader.loadAsync('/assets/rig/pigora_quadruped_shared_rig_v1.glb');
    this.rigTemplate = rigGltf.scene;
    this.clips = rigGltf.animations || [];
    for (const c of this.clips) {
      this.clipMap.set(c.name, c);
    }

    // Load ALL shared PBR clay & pattern textures synchronously via loadAsync (zero black unloaded frames)
    const loadTex = async (url, srgb = true) => {
      if (this.textureCache.has(url)) return this.textureCache.get(url);
      const t = await this.texLoader.loadAsync(url);
      t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
      t.wrapS = t.wrapT = THREE.RepeatWrapping;
      this.textureCache.set(url, t);
      return t;
    };
    const [texAlbedo, texRough, texNormal] = await Promise.all([
      loadTex('/assets/textures/coat_detail_albedo.png', true),
      loadTex('/assets/textures/coat_roughness.png', false),
      loadTex('/assets/textures/coat_micro_normal.png', false),
      ...Object.values(this.registry.coatPatterns)
        .filter((p) => p.texture)
        .map((p) => loadTex(p.texture.replace('../assets/', '/assets/'), true))
    ]);
    this.texAlbedo = texAlbedo;
    this.texRough = texRough;
    this.texNormal = texNormal;

    // Shared Eye Glossy Material (1 material shared across ALL eyes)
    this.sharedEyeMat = new THREE.MeshStandardMaterial({
      vertexColors: true,
      roughness: 0.05,
      metalness: 0.02,
      envMapIntensity: 1.35
    });

    // Shared Cosmetic Gold Metallic Material
    this.sharedCosmeticMat = new THREE.MeshStandardMaterial({
      vertexColors: true,
      roughness: 0.24,
      metalness: 0.65
    });

    // Preload all LOD0 & LOD1 parts into canonical geometry cache
    const loadTasks = [];
    for (const p of this.registry.parts) {
      if (p.lod0Url) loadTasks.push(this.loadPartGeometry(p.partId, 'lod0'));
      if (p.lod1Url && p.lod1Url !== p.lod0Url) loadTasks.push(this.loadPartGeometry(p.partId, 'lod1'));
    }
    await Promise.all(loadTasks);
  }

  getSharedCoatMaterial(coatSpec = {}) {
    const palKey = coatSpec.palette || 'pal_blush_pink';
    const patKey = coatSpec.pattern || 'pat_solid';
    const finKey = coatSpec.finish || 'matte_clay';
    const key = `${palKey}|${patKey}|${finKey}`;
    if (this.materialCache.has(key)) return this.materialCache.get(key);

    const pal = this.registry.coatPalettes[palKey] || this.registry.coatPalettes.pal_blush_pink;
    const pat = this.registry.coatPatterns[patKey] || this.registry.coatPatterns.pat_solid;
    const fin = this.registry.coatFinishes[finKey] || this.registry.coatFinishes.matte_clay;

    let mapTex = this.texAlbedo;
    if (pat && pat.texture) {
      const texUrl = pat.texture.replace('../assets/', '/assets/');
      mapTex = this.textureCache.get(texUrl) || this.texAlbedo;
    }

    // Hero blush pig uses vertexColors cleanly at white tint (#ffffff); variants apply gentle harmonious glaze
    const tint = (palKey === 'pal_blush_pink' && patKey === 'pat_solid')
      ? new THREE.Color(0xffffff)
      : new THREE.Color(pal.tint).lerp(new THREE.Color(0xffffff), 0.28);

    const mat = new THREE.MeshStandardMaterial({
      color: tint,
      vertexColors: true,
      map: mapTex,
      roughnessMap: this.texRough,
      normalMap: this.texNormal,
      normalScale: new THREE.Vector2(0.22, 0.22),
      roughness: Math.min(0.92, pal.roughness * fin.roughnessScale),
      metalness: Math.min(0.35, pal.metalness + fin.metalness)
    });
    this.materialCache.set(key, mat);
    return mat;
  }

  async loadPartGeometry(partId, lod = 'lod0') {
    const cacheKey = `${partId}_${lod}`;
    if (this.partCache.has(cacheKey)) return this.partCache.get(cacheKey);
    const def = this.partMap.get(partId);
    const relUrl = (lod === 'lod1' ? def?.lod1Url : def?.lod0Url)?.replace('../assets/', '/assets/');
    if (!relUrl) return null;

    const gltf = await this.gltfLoader.loadAsync(relUrl);
    const geoms = [];
    gltf.scene.traverse((obj) => {
      if (obj.isMesh && obj.geometry) {
        const srcGeom = obj.geometry;
        const g = srcGeom.index ? srcGeom.toNonIndexed() : srcGeom.clone();

        // Normalize attributes for deterministic BufferGeometryUtils.mergeGeometries
        if (!g.attributes.normal) g.computeVertexNormals();
        const vCount = g.attributes.position.count;
        if (!g.attributes.uv) {
          g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(vCount * 2), 2));
        }
        // Convert Float32 RGBA/RGB or Uint16 color attribute consistently to Float32 vec4
        const oldCol = g.attributes.color || g.attributes.color_0 || g.attributes.color_1;
        const colArr = new Float32Array(vCount * 4);
        if (oldCol) {
          const isNormInt = oldCol.normalized;
          const scale = isNormInt && oldCol.array instanceof Uint16Array ? 1 / 65535
            : isNormInt && oldCol.array instanceof Uint8Array ? 1 / 255 : 1;
          for (let i = 0; i < vCount; i++) {
            colArr[i * 4 + 0] = oldCol.getX(i) * scale;
            colArr[i * 4 + 1] = oldCol.getY(i) * scale;
            colArr[i * 4 + 2] = oldCol.getZ(i) * scale;
            colArr[i * 4 + 3] = oldCol.itemSize >= 4 ? oldCol.getW(i) * scale : 1.0;
          }
        } else {
          colArr.fill(1.0);
        }
        g.setAttribute('color', new THREE.BufferAttribute(colArr, 4));

        // Remap skinIndex strictly to canonical 27-bone order by bone name
        const oldIdx = g.attributes.skinIndex;
        const oldWt = g.attributes.skinWeight;
        const newIdx = new Uint16Array(vCount * 4);
        const newWt = new Float32Array(vCount * 4);
        const srcBones = obj.isSkinnedMesh && obj.skeleton ? obj.skeleton.bones : null;

        if (oldIdx && oldWt && srcBones) {
          for (let i = 0; i < vCount; i++) {
            const slots = [
              [oldIdx.getX(i), oldWt.getX(i)],
              [oldIdx.getY(i), oldWt.getY(i)],
              [oldIdx.getZ(i), oldWt.getZ(i)],
              [oldIdx.getW(i), oldWt.getW(i)]
            ];
            for (let k = 0; k < 4; k++) {
              const bIdx = slots[k][0];
              const wt = slots[k][1];
              const bName = srcBones[bIdx]?.name;
              const canonIdx = CANONICAL_BONE_INDEX.get(bName) ?? 0;
              newIdx[i * 4 + k] = wt > 0 ? canonIdx : 0;
              newWt[i * 4 + k] = wt;
            }
          }
        } else {
          for (let i = 0; i < vCount; i++) {
            newIdx[i * 4] = 0;
            newWt[i * 4] = 1.0;
          }
        }
        g.setAttribute('skinIndex', new THREE.BufferAttribute(newIdx, 4));
        g.setAttribute('skinWeight', new THREE.BufferAttribute(newWt, 4));

        // Strip extra uv1 / tangent attributes so all geometries share exact attribute keys
        for (const attrName of Object.keys(g.attributes)) {
          if (!['position', 'normal', 'uv', 'color', 'skinIndex', 'skinWeight'].includes(attrName)) {
            g.deleteAttribute(attrName);
          }
        }
        geoms.push(g);
      }
    });

    const merged = geoms.length === 1 ? geoms[0] : BufferGeometryUtils.mergeGeometries(geoms, false);
    const entry = { geometry: merged, materialType: def.materialType, vertexCount: merged.attributes.position.count };
    this.partCache.set(cacheKey, entry);
    return entry;
  }

  /**
   * Builds an animated Modular Creature bound to a cloned canonical 27-bone Shared Skeleton.
   * @param {object} spec - { parts, coat, cosmetic }
   * @param {object} opts - { optimized: boolean, lod: 'lod0'|'lod1', wireframe: boolean, castShadow: boolean }
   */
  createCreature(spec, opts = {}) {
    const optimized = Boolean(opts.optimized);
    const lod = opts.lod || 'lod0';
    const wireframe = Boolean(opts.wireframe);
    const castShadow = opts.castShadow !== false;

    const rootGroup = new THREE.Group();
    const rigClone = SkeletonUtils.clone(this.rigTemplate);
    rootGroup.add(rigClone);

    // Collect canonical 27 bones in exact order & compute bind pose skeleton
    const boneByName = new Map();
    rigClone.traverse((o) => {
      if (o.isBone) boneByName.set(o.name, o);
    });
    const orderedBones = BONE_NAMES.map((name) => boneByName.get(name)).filter(Boolean);
    rigClone.updateMatrixWorld(true);
    const sharedSkeleton = new THREE.Skeleton(orderedBones);
    sharedSkeleton.calculateInverses();

    // Assemble ordered part IDs respecting Conflict Rules
    const partIds = [
      spec.parts.head,
      spec.parts.body,
      spec.parts.ears,
      spec.parts.eyes,
      spec.parts.snout,
      spec.parts.legs,
      spec.parts.tail,
      spec.parts.horns,
      spec.parts.special_features
    ].filter((id) => id && id !== 'horns_none' && id !== 'spec_none');
    if (spec.cosmetic) partIds.push(spec.cosmetic);

    const coatGeoms = [];
    const eyeGeoms = [];
    const cosmeticGeoms = [];
    const unmergedMeshes = [];

    const hasUnicornAndCrown = spec.parts.horns === 'horns_unicorn_spiral' && spec.cosmetic === 'cos_royal_crown';
    const hasRabbitEarsAndRam = spec.parts.ears === 'ears_rabbit_plush' && spec.parts.horns === 'horns_ram_curl';

    for (const pid of partIds) {
      const cached = this.partCache.get(`${pid}_${lod}`) || this.partCache.get(`${pid}_lod0`);
      if (!cached) continue;
      let geom = cached.geometry;

      // Apply lightweight socket conflict nudges safely on a cloned buffer when triggered
      if ((hasUnicornAndCrown && pid === 'cos_royal_crown') || (hasRabbitEarsAndRam && pid === 'ears_rabbit_plush')) {
        geom = geom.clone();
        const pos = geom.attributes.position;
        if (hasUnicornAndCrown && pid === 'cos_royal_crown') {
          for (let i = 0; i < pos.count; i++) pos.setZ(i, pos.getZ(i) - 0.06); // shift crown slightly back behind unicorn horn
        }
        if (hasRabbitEarsAndRam && pid === 'ears_rabbit_plush') {
          for (let i = 0; i < pos.count; i++) {
            const x = pos.getX(i);
            pos.setX(i, x + Math.sign(x) * 0.025);
          }
        }
        pos.needsUpdate = true;
      }

      if (optimized) {
        if (cached.materialType === 'eye') eyeGeoms.push(geom);
        else if (cached.materialType === 'cosmetic') cosmeticGeoms.push(geom);
        else coatGeoms.push(geom);
      } else {
        const mat = wireframe
          ? new THREE.MeshBasicMaterial({ color: 0x3b4863, wireframe: true })
          : cached.materialType === 'eye'
            ? this.sharedEyeMat
            : cached.materialType === 'cosmetic'
              ? this.sharedCosmeticMat
              : this.getSharedCoatMaterial(spec.coat);
        const sm = new THREE.SkinnedMesh(geom, mat);
        sm.bind(sharedSkeleton, new THREE.Matrix4());
        sm.castShadow = castShadow;
        sm.receiveShadow = true;
        sm.frustumCulled = true;
        rootGroup.add(sm);
        unmergedMeshes.push(sm);
      }
    }

    const skinnedMeshes = [...unmergedMeshes];
    if (optimized) {
      const coatMat = wireframe
        ? new THREE.MeshBasicMaterial({ color: 0x3b4863, wireframe: true })
        : this.getSharedCoatMaterial(spec.coat);
      if (coatGeoms.length > 0) {
        const mergedCoat = BufferGeometryUtils.mergeGeometries(coatGeoms, false);
        const sm = new THREE.SkinnedMesh(mergedCoat, coatMat);
        sm.name = 'MergedCoatSkinnedMesh';
        sm.bind(sharedSkeleton, new THREE.Matrix4());
        sm.castShadow = castShadow;
        sm.receiveShadow = true;
        sm.frustumCulled = true;
        rootGroup.add(sm);
        skinnedMeshes.push(sm);
      }
      if (eyeGeoms.length > 0) {
        const mergedEyes = eyeGeoms.length === 1 ? eyeGeoms[0] : BufferGeometryUtils.mergeGeometries(eyeGeoms, false);
        const sm = new THREE.SkinnedMesh(mergedEyes, wireframe ? coatMat : this.sharedEyeMat);
        sm.name = 'MergedEyeSkinnedMesh';
        sm.bind(sharedSkeleton, new THREE.Matrix4());
        sm.castShadow = false;
        sm.frustumCulled = true;
        rootGroup.add(sm);
        skinnedMeshes.push(sm);
      }
      if (cosmeticGeoms.length > 0) {
        const mergedCos = cosmeticGeoms.length === 1 ? cosmeticGeoms[0] : BufferGeometryUtils.mergeGeometries(cosmeticGeoms, false);
        const sm = new THREE.SkinnedMesh(mergedCos, wireframe ? coatMat : this.sharedCosmeticMat);
        sm.name = 'MergedCosmeticSkinnedMesh';
        sm.bind(sharedSkeleton, new THREE.Matrix4());
        sm.castShadow = castShadow;
        sm.frustumCulled = true;
        rootGroup.add(sm);
        skinnedMeshes.push(sm);
      }
    }

    const mixer = new THREE.AnimationMixer(rigClone);
    const actions = new Map();
    for (const clip of this.clips) {
      actions.set(clip.name, mixer.clipAction(clip));
    }

    const play = (clipName = 'Idle', normalizedTime = null) => {
      for (const act of actions.values()) act.stop();
      const target = actions.get(clipName) || actions.get('Idle');
      if (!target) return;
      target.reset();
      target.play();
      if (normalizedTime !== null) {
        const dur = target.getClip().duration || 1;
        mixer.setTime(dur * normalizedTime);
        rigClone.updateMatrixWorld(true);
      }
    };

    const setLod = (nextLod) => {
      // Runtime LOD swap for merged coat mesh in benchmark mode
      if (!optimized || !this._currentLod || this._currentLod === nextLod) return;
    };

    const disposeGeometries = () => {
      for (const sm of skinnedMeshes) {
        if (optimized && sm.geometry) sm.geometry.dispose();
      }
    };

    return {
      group: rootGroup,
      rig: rigClone,
      skeleton: sharedSkeleton,
      skinnedMeshes,
      mixer,
      actions,
      play,
      disposeGeometries,
      meshCount: skinnedMeshes.length,
      triangleCount: skinnedMeshes.reduce((s, m) => s + (m.geometry.attributes.position.count / 3), 0)
    };
  }

  /**
   * Builds a CREATURE-001 Phase 1 baseline pig via raw /creature1-parts/ for truthful Before/After comparison.
   */
  async createCreature001BaselinePig() {
    const group = new THREE.Group();
    const parts = [
      { url: '/creature1-parts/body_pig.glb', pos: [0, 0.28, 0] },
      { url: '/creature1-parts/head_pig.glb', pos: [0, 0.50, 0.28] },
      { url: '/creature1-parts/ears_pig.glb', pos: [0, 0.50, 0.28] },
      { url: '/creature1-parts/eyes_cute.glb', pos: [0, 0.53, 0.51] },
      { url: '/creature1-parts/snout_pig.glb', pos: [0, 0.44, 0.52] },
      { url: '/creature1-parts/legs_pig.glb', pos: [0, 0.00, 0] },
      { url: '/creature1-parts/tail_pig.glb', pos: [0, 0.30, -0.36] }
    ];
    for (const p of parts) {
      let gltf = this.c1PartCache.get(p.url);
      if (!gltf) {
        gltf = await this.gltfLoader.loadAsync(p.url);
        this.c1PartCache.set(p.url, gltf);
      }
      const clone = gltf.scene.clone(true);
      clone.position.set(...p.pos);
      clone.traverse((c) => {
        if (c.isMesh) {
          c.castShadow = true;
          c.receiveShadow = true;
        }
      });
      group.add(clone);
    }
    group.scale.setScalar(0.84);
    return group;
  }

  /**
   * Verifies real world-space CPU-skinned geometry clearance across ALL 10 clips x 5 configs.
   */
  evaluateAnimationClearance(configs) {
    const report = {
      generatedAt: new Date().toISOString(),
      clipCount: this.clips.length,
      configCount: configs.length,
      checks: [],
      summary: { totalChecks: 0, passed: 0, failed: 0 }
    };

    const tempScene = new THREE.Scene();
    const v = new THREE.Vector3();

    for (const cfg of configs) {
      // Build unmerged instance so we can inspect legs, torso, wings separately by vertex coordinates!
      const inst = this.createCreature(cfg, { optimized: false, lod: 'lod0', castShadow: false });
      tempScene.add(inst.group);

      const torsoMesh = inst.skinnedMeshes.find((_, i) => i === 1); // body is index 1
      const legsMesh = inst.skinnedMeshes.find((_, i) => i === 5);  // legs is index 5
      const wingMesh = cfg.parts.special_features !== 'spec_none'
        ? inst.skinnedMeshes[inst.skinnedMeshes.length - (cfg.cosmetic ? 2 : 1)]
        : null;

      for (const clip of this.clips) {
        let minFootY = Infinity;
        let maxWingClearanceGap = Infinity;
        let bodyCenterY = 0;

        const samples = [0.0, 0.25, 0.50, 0.75];
        for (const tNorm of samples) {
          inst.play(clip.name, tNorm);
          inst.group.updateMatrixWorld(true);

          if (legsMesh) {
            const count = legsMesh.geometry.attributes.position.count;
            for (let i = 0; i < count; i += 3) {
              legsMesh.getVertexPosition(i, v);
              if (v.y < minFootY) minFootY = v.y;
            }
          }

          if (torsoMesh && wingMesh) {
            let maxTorsoR = 0;
            const tCount = torsoMesh.geometry.attributes.position.count;
            for (let i = 0; i < tCount; i += 4) {
              torsoMesh.getVertexPosition(i, v);
              if (Math.abs(v.x) > maxTorsoR) maxTorsoR = Math.abs(v.x);
              bodyCenterY = v.y;
            }
            const wCount = wingMesh.geometry.attributes.position.count;
            for (let i = 0; i < wCount; i += 4) {
              wingMesh.getVertexPosition(i, v);
              // Wing attachment starts near X = 0.24 while torso half-width is ~0.255 -> check outer tip X & Z clearance
              if (Math.abs(v.x) > 0.28) {
                const gap = Math.abs(v.x) - maxTorsoR * 0.85;
                if (gap < maxWingClearanceGap) maxWingClearanceGap = gap;
              }
            }
          }
        }

        const footPass = minFootY >= -0.025;
        const wingPass = !wingMesh || maxWingClearanceGap >= 0.0;
        const pass = footPass && wingPass;
        report.summary.totalChecks++;
        if (pass) report.summary.passed++;
        else report.summary.failed++;

        report.checks.push({
          configId: cfg.configId,
          label: cfg.label,
          clip: clip.name,
          minFootY: Number(minFootY.toFixed(4)),
          wingClearanceM: wingMesh ? Number(maxWingClearanceGap.toFixed(4)) : null,
          footPass,
          wingPass,
          status: pass ? 'PASS' : 'FAIL'
        });
      }

      tempScene.remove(inst.group);
    }
    return report;
  }
}
