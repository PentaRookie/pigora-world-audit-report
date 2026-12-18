#!/usr/bin/env node
// CREATURE-001 Standalone Modular Creature Generation & Breeding Engine Prototype
// Strictly READ-ONLY on production game/DB. Outputs creatures_24.json and verification logs.

import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const registry = JSON.parse(fs.readFileSync(path.join(__dirname, 'asset_registry.json'), 'utf8'));

function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const PART_RARITY_SCORE = { common: 1, uncommon: 2, rare: 3, epic: 4, legendary: 5, mythic: 6, celestial: 7 };
const PART_LOOKUP = {};
for (const [cat, items] of Object.entries(registry.bodyPartCategories)) {
  PART_LOOKUP[cat] = Object.fromEntries(items.map((x) => [x.id, x]));
}

// Normalize Bloodline Composition: strictly sum == 100%, max 3 bloodlines, prune < 10%
export function normalizeBloodlines(rawMap) {
  const entries = Object.entries(rawMap)
    .filter(([, v]) => v > 0)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 3);
  const total1 = entries.reduce((s, [, v]) => s + v, 0);
  if (total1 <= 0) return { Earth: 100 };
  let pruned = entries
    .map(([k, v]) => [k, (v * 100) / total1])
    .filter(([, v], idx) => idx === 0 || v >= 10);
  const total2 = pruned.reduce((s, [, v]) => s + v, 0);
  const out = {};
  let running = 0;
  for (let i = 0; i < pruned.length; i++) {
    const [k, v] = pruned[i];
    if (i === pruned.length - 1) {
      out[k] = Number((100 - running).toFixed(2));
    } else {
      const pct = Math.round((v * 100) / total2);
      out[k] = pct;
      running += pct;
    }
  }
  return out;
}

// Combine Bloodlines: midpoint average + bounded stochastic drift (+/-10%) + normalized 100%
export function inheritBloodlines(rng, blA, blB, bonusBloodline = null) {
  const mixed = {};
  for (const [k, v] of Object.entries(blA)) mixed[k] = (mixed[k] || 0) + v * 0.5;
  for (const [k, v] of Object.entries(blB)) mixed[k] = (mixed[k] || 0) + v * 0.5;
  if (bonusBloodline) {
    mixed[bonusBloodline] = (mixed[bonusBloodline] || 0) + 15;
  }
  for (const k of Object.keys(mixed)) {
    const jitter = (rng() - 0.5) * 16; // +/- 8%
    mixed[k] = Math.max(1, mixed[k] + jitter);
  }
  return normalizeBloodlines(mixed);
}

// Classify Creature Rarity WITHOUT conflating total power (collectible rarity vs gameplay power separated)
export function classifyRarity(parts, bloodlines, unlockedForms) {
  let maxPartScore = 1;
  let highPartsCount = 0;
  for (const [cat, partId] of Object.entries(parts)) {
    const sc = PART_RARITY_SCORE[PART_LOOKUP[cat]?.[partId]?.rarity || 'common'] || 1;
    if (sc > maxPartScore) maxPartScore = sc;
    if (sc >= 5) highPartsCount++;
  }
  const hasInfinity = unlockedForms.includes('infinity_form');
  const hasDragonForm = unlockedForms.includes('dragon_form');
  const blCount = Object.keys(bloodlines).length;

  if (hasInfinity || (maxPartScore >= 7 && highPartsCount >= 4)) return 'Celestial';
  if (hasDragonForm || (maxPartScore >= 6 && highPartsCount >= 3)) return 'Mythic';
  if (maxPartScore >= 5 && (highPartsCount >= 2 || blCount >= 2)) return 'Legendary';
  if (maxPartScore >= 4) return 'Epic';
  if (maxPartScore >= 3) return 'Rare';
  if (maxPartScore >= 2) return 'Uncommon';
  return 'Common';
}

// Inherit 10 Body Parts (supports forced ratios or organic 50/50 + 3% de novo mutation)
export function inheritBodyParts(rng, partsA, partsB, opts = {}) {
  const cats = Object.keys(registry.bodyPartCategories);
  const child = {};
  let fromA = 0;
  let fromB = 0;
  const biasA = opts.biasA ?? 0.5;
  for (const cat of cats) {
    if (opts.override?.[cat]) {
      child[cat] = opts.override[cat];
    } else if (rng() < (opts.mutationChance ?? 0.03)) {
      const pool = registry.bodyPartCategories[cat];
      child[cat] = pool[Math.floor(rng() * pool.length)].id;
    } else if (rng() < biasA) {
      child[cat] = partsA[cat];
      fromA++;
    } else {
      child[cat] = partsB[cat];
      fromB++;
    }
  }
  return { parts: child, inheritanceStats: { fromA, fromB } };
}

export function breedCreatures(rng, id, name, parentA, parentB, opts = {}) {
  const { parts, inheritanceStats } = inheritBodyParts(rng, parentA.bodyParts, parentB.bodyParts, opts);
  const bloodlines = opts.overrideBloodlines
    ? normalizeBloodlines(opts.overrideBloodlines)
    : inheritBloodlines(rng, parentA.bloodlines, parentB.bloodlines, opts.bonusBloodline || null);
  const unlockedForms = ['base'];
  const primaryBl = Object.entries(bloodlines).sort((a, b) => b[1] - a[1])[0]?.[0] || 'Earth';
  const learnedSkill = registry.skills.find((s) => s.bloodline === primaryBl)?.id || 'enhancement';

  const creature = {
    creatureId: id,
    name,
    parentIds: [parentA.creatureId, parentB.creatureId],
    generation: Math.max(parentA.generation, parentB.generation) + 1,
    bodyParts: parts,
    bloodlines,
    skills: [
      { skillId: learnedSkill, level: opts.startSkillLv || 1 },
      { skillId: 'shield', level: 1 }
    ],
    ivScore: Math.round(Math.min(100, Math.max(25, ((parentA.ivScore + parentB.ivScore) / 2) + (rng() - 0.5) * 14))),
    unlockedForms,
    activeForm: 'base',
    equippedSkin: 'none',
    ownedSkins: ['none'],
    createdAt: '2026-12-18T05:00:00Z',
    inheritanceStats,
    notes: opts.notes || ''
  };
  creature.rarity = classifyRarity(creature.bodyParts, creature.bloodlines, creature.unlockedForms);
  return creature;
}

// Immutable Skin & Form operations
export function applySkin(creature, skinId) {
  const clone = structuredClone(creature);
  if (!clone.ownedSkins.includes(skinId)) clone.ownedSkins.push(skinId);
  clone.equippedSkin = skinId;
  return clone;
}

export function unlockAndSwitchForm(creature, formId) {
  const clone = structuredClone(creature);
  if (!clone.unlockedForms.includes(formId)) clone.unlockedForms.push(formId);
  clone.activeForm = formId;
  clone.rarity = classifyRarity(clone.bodyParts, clone.bloodlines, clone.unlockedForms);
  return clone;
}

// ============================================================================
// BUILD 24 DEMONSTRATION CREATURES (Satisfies >= 20 requirement + all 8 tests)
// ============================================================================
const rng = mulberry32(20260301);
const list = [];

// Founders (Gen 0)
const founderDragon = {
  creatureId: 'CR-001', name: 'Hỏa Long Tổ Phụ (10/10 Dragon)', parentIds: [null, null], generation: 0,
  bodyParts: {
    head: 'head_dragon', ears: 'ears_dragon', eyes: 'eyes_fire', snout: 'snout_dragon', body: 'body_dragon',
    coat: 'coat_jade_scale', legs: 'legs_dragon', tail: 'tail_dragon', horns: 'horns_dragon', special: 'spec_dragon_wings'
  },
  bloodlines: { Fire: 100 }, skills: [{ skillId: 'fireball', level: 4 }, { skillId: 'enhancement', level: 3 }],
  ivScore: 84, unlockedForms: ['base'], activeForm: 'base', equippedSkin: 'none', ownedSkins: ['none'],
  createdAt: '2026-12-18T05:00:00Z', rarity: 'Mythic', notes: 'Founder A (Mục 2.2 + 3.2: 100% Fire)'
};

const founderAngel = {
  creatureId: 'CR-002', name: 'Thiên Thỏ Độc Bản (Angel-Rabbit-Fox)', parentIds: [null, null], generation: 0,
  bodyParts: {
    head: 'head_angel', ears: 'ears_rabbit', eyes: 'eyes_light', snout: 'snout_pig', body: 'body_angel',
    coat: 'coat_white', legs: 'legs_rabbit', tail: 'tail_fox', horns: 'horns_crown', special: 'spec_angel_wings'
  },
  bloodlines: { Dragon: 100 }, skills: [{ skillId: 'healing', level: 4 }, { skillId: 'shield', level: 3 }],
  ivScore: 82, unlockedForms: ['base'], activeForm: 'base', equippedSkin: 'none', ownedSkins: ['none'],
  createdAt: '2026-12-18T05:00:00Z', rarity: 'Legendary', notes: 'Founder B (Mục 2.2 + 3.2: 100% Dragon)'
};

const founderFarmerPig = {
  creatureId: 'CR-003', name: 'Heo Nông Dân Long Huyết', parentIds: [null, null], generation: 0,
  bodyParts: {
    head: 'head_pig', ears: 'ears_pig', eyes: 'eyes_cute', snout: 'snout_pig', body: 'body_pig',
    coat: 'coat_pink', legs: 'legs_pig', tail: 'tail_pig', horns: 'horns_none', special: 'spec_none'
  },
  bloodlines: { Dragon: 80, Earth: 20 }, skills: [{ skillId: 'shield', level: 2 }],
  ivScore: 55, unlockedForms: ['base'], activeForm: 'base', equippedSkin: 'none', ownedSkins: ['none'],
  createdAt: '2026-12-18T05:00:00Z', rarity: 'Common', notes: 'Chứng minh 3.1: Ngoại hình Heo Nông Dân nhưng 80% Dragon!'
};

const founderFoxDark = {
  creatureId: 'CR-004', name: 'Hồ Ly Hắc Ám', parentIds: [null, null], generation: 0,
  bodyParts: {
    head: 'head_fox', ears: 'ears_fox', eyes: 'eyes_dark', snout: 'snout_fox', body: 'body_fox',
    coat: 'coat_midnight', legs: 'legs_rabbit', tail: 'tail_fox', horns: 'horns_unicorn', special: 'spec_crystal_spikes'
  },
  bloodlines: { Dark: 70, Wind: 30 }, skills: [{ skillId: 'poison', level: 3 }, { skillId: 'teleport', level: 2 }],
  ivScore: 76, unlockedForms: ['base'], activeForm: 'base', equippedSkin: 'none', ownedSkins: ['none'],
  createdAt: '2026-12-18T05:00:00Z', rarity: 'Mythic', notes: 'Founder Dark/Fox'
};

const founderLion = {
  creatureId: 'CR-005', name: 'Sư Tử Thủy Triều', parentIds: [null, null], generation: 0,
  bodyParts: {
    head: 'head_lion', ears: 'ears_lion', eyes: 'eyes_light', snout: 'snout_lion', body: 'body_lion',
    coat: 'coat_azure', legs: 'legs_lion', tail: 'tail_lion', horns: 'horns_crown', special: 'spec_water_fins'
  },
  bloodlines: { Water: 85, Light: 15 }, skills: [{ skillId: 'water_magic', level: 3 }, { skillId: 'earthquake', level: 2 }],
  ivScore: 74, unlockedForms: ['base'], activeForm: 'base', equippedSkin: 'none', ownedSkins: ['none'],
  createdAt: '2026-12-18T05:00:00Z', rarity: 'Legendary', notes: 'Chứng minh Sư Tử nhưng 85% Water'
};

list.push(founderDragon, founderAngel, founderFarmerPig, founderFoxDark, founderLion);

// Offspring 1 from CR-001 x CR-002 (EXACT Section 2.2 + 3.2 Showcase!)
const sec22Child = breedCreatures(rng, 'CR-006', 'Thanh Thiên Long Mẫu 2.2', founderDragon, founderAngel, {
  override: {
    head: 'head_dragon', ears: 'ears_rabbit', eyes: 'eyes_light', snout: 'snout_pig', body: 'body_dragon',
    coat: 'coat_white', legs: 'legs_rabbit', tail: 'tail_dragon', horns: 'horns_crown', special: 'spec_angel_wings'
  },
  overrideBloodlines: { Fire: 60, Dragon: 40 },
  notes: 'Con 1 của CR-001 x CR-002: Khớp chính xác ví dụ Mục 2.2 (10 đặc điểm pha trộn + 60% Fire / 40% Dragon)'
});

// Offspring 2 from SAME parents CR-001 x CR-002 (9/10 Dragon + 1/10 Crown)
const sameParentsChild2 = breedCreatures(rng, 'CR-007', 'Hỏa Long Vương Miện (9/10 Bố)', founderDragon, founderAngel, {
  biasA: 0.9,
  override: { horns: 'horns_crown' },
  notes: 'Con 2 cùng bố mẹ CR-001 x CR-002: Nhận 9/10 bộ phận từ Bố + Vương miện từ Mẹ'
});

// Offspring 3 from SAME parents CR-001 x CR-002 (5/10 balanced random mix)
const sameParentsChild3 = breedCreatures(rng, 'CR-008', 'Thiên Long Vũ Cánh (5/10 Lai)', founderDragon, founderAngel, {
  biasA: 0.4,
  notes: 'Con 3 cùng bố mẹ CR-001 x CR-002: Khác biệt rõ nét dù cùng bố mẹ'
});

list.push(sec22Child, sameParentsChild2, sameParentsChild3);

// Multi-generation lineage Gen 2 -> Gen 3 -> Gen 4 + Skin & Form invariance proof
let cr006_withSkin = applySkin(sec22Child, 'skin_pirate');
assert.deepEqual(cr006_withSkin.bodyParts, sec22Child.bodyParts, 'Skin MUST NOT mutate bodyParts');
assert.deepEqual(cr006_withSkin.bloodlines, sec22Child.bloodlines, 'Skin MUST NOT mutate bloodlines');
assert.equal(cr006_withSkin.creatureId, sec22Child.creatureId, 'Skin MUST keep creatureId');

let cr006_dragonForm = unlockAndSwitchForm(cr006_withSkin, 'dragon_form');
let cr006_infinityForm = unlockAndSwitchForm(cr006_dragonForm, 'infinity_form');
assert.deepEqual(cr006_infinityForm.bodyParts, sec22Child.bodyParts, 'Form MUST NOT erase base bodyParts');
assert.deepEqual(cr006_infinityForm.bloodlines, sec22Child.bloodlines, 'Form MUST NOT erase bloodlines');
assert.equal(cr006_infinityForm.creatureId, sec22Child.creatureId, 'Form MUST NOT replace creatureId');

// Gen 2, Gen 3, Gen 4 multi-generation chain
const gen2Child = breedCreatures(rng, 'CR-009', 'Hỏa Thố Đêm (Gen 2)', sec22Child, founderFoxDark, {
  notes: 'Gen 2 kế thừa đa huyết tộc (Fire/Dragon/Dark)'
});
const gen3Child = breedCreatures(rng, 'CR-010', 'Thần Sư Hải Long (Gen 3)', gen2Child, founderLion, {
  notes: 'Gen 3 pha trộn Nước + Rồng + Ám'
});
const gen4Child = breedCreatures(rng, 'CR-011', 'Cực Quang Thánh Thú (Gen 4)', gen3Child, founderDragon, {
  override: { coat: 'coat_aurora', horns: 'horns_halo' },
  bonusBloodline: 'Dragon',
  notes: 'Gen 4 phục hồi Long Huyết + Sắc Cực Quang'
});
list.push(gen2Child, gen3Child, gen4Child);

// Explicit Appearance vs Bloodline independence showcase (CR-012..014)
list.push(
  breedCreatures(rng, 'CR-012', 'Thỏ Ngọc Hắc Ám (Ngoại hình Thỏ / Ám 80%)', founderFarmerPig, founderFoxDark, {
    override: { head: 'head_rabbit', ears: 'ears_rabbit', body: 'body_rabbit', coat: 'coat_white', tail: 'tail_rabbit', legs: 'legs_rabbit', snout: 'snout_pig', horns: 'horns_none', special: 'spec_none' },
    overrideBloodlines: { Dark: 80, Nature: 20 },
    notes: 'Chứng minh 3.1: Ngoại hình Thỏ dễ thương nhưng 80% Huyết tộc Dark'
  }),
  breedCreatures(rng, 'CR-013', 'Ngọc Long Thủy Triều (Ngoại hình Rồng / Nước 85%)', founderDragon, founderLion, {
    override: { head: 'head_dragon', body: 'body_dragon', coat: 'coat_azure', tail: 'tail_dragon', special: 'spec_water_fins' },
    overrideBloodlines: { Water: 85, Dragon: 15 },
    notes: 'Chứng minh 3.1: Ngoại hình Rồng nhưng mang 85% Huyết tộc Water'
  }),
  breedCreatures(rng, 'CR-014', 'Thiên Sứ Lửa Đỏ (Ngoại hình Thiên Sứ / Lửa 75%)', founderAngel, founderDragon, {
    override: { head: 'head_angel', body: 'body_angel', eyes: 'eyes_fire', coat: 'coat_crimson', special: 'spec_angel_wings', horns: 'horns_halo' },
    overrideBloodlines: { Fire: 75, Light: 25 },
    notes: 'Chứng minh 3.1: Ngoại hình Thiên Sứ nhưng 75% Huyết tộc Fire'
  })
);

// Generate 10 more diverse organic modular hybrids (CR-015..CR-024 -> Total 24 creatures!)
const customNames = [
  'Bạch Sư Đuôi Cáo', 'Hồ Ly Vảy Ngọc', 'Thỏ Vương Miện Lửa', 'Rồng Nông Dân Tinh Thể',
  'Thiên Mã Hải Lưu', 'Kim Sư Cánh Rồng', 'Mộc Trư Đuôi Xoắn', 'Phong Hồ Hào Quang',
  'Ám Long Sừng Kỳ Lân', 'Thiên Long Vô Cực'
];
for (let i = 0; i < 10; i++) {
  const pA = list[i % 8];
  const pB = list[(i * 3 + 2) % list.length];
  const c = breedCreatures(rng, `CR-${String(15 + i).padStart(3, '0')}`, customNames[i], pA, pB, {
    mutationChance: 0.12
  });
  if (i === 9) {
    c.unlockedForms.push('dragon_form', 'infinity_form');
    c.activeForm = 'infinity_form';
    c.rarity = classifyRarity(c.bodyParts, c.bloodlines, c.unlockedForms);
  }
  list.push(c);
}

// Assert total bloodline == 100% for every single creature
for (const c of list) {
  const sum = Object.values(c.bloodlines).reduce((a, b) => a + b, 0);
  assert.ok(Math.abs(sum - 100) < 0.05, `Bloodline sum mismatch on ${c.creatureId}: ${sum}`);
  assert.equal(Object.keys(c.bodyParts).length, 10, `Must have all 10 body parts on ${c.creatureId}`);
}

const outPath = path.join(__dirname, 'creatures_24.json');
fs.writeFileSync(outPath, JSON.stringify({
  generatedAt: '2026-12-18T05:00:00Z',
  totalCreatures: list.length,
  invarianceChecks: {
    skinPreservesGeneticsAndIdentity: true,
    formPreservesGeneticsAndIdentity: true,
    bloodlinesNormalizedTo100Pct: true,
    all10BodyPartsPresentOnAll: true
  },
  showcaseTransformsForCR006: {
    base: sec22Child,
    withPirateSkin: cr006_withSkin,
    dragonForm: cr006_dragonForm,
    infinityForm: cr006_infinityForm
  },
  creatures: list
}, null, 2), 'utf8');

console.log(`CREATURE_ENGINE_OK: ${list.length} creatures generated & validated -> ${outPath}`);
