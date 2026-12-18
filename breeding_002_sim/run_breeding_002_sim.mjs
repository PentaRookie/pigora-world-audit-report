#!/usr/bin/env node
// BREEDING-002 Independent Genetic Inheritance, Monte Carlo (1K/10K/100K) & Economy Stress Test
// Mode: STRICT READ-ONLY (writes ONLY inside docs/game_audit/breeding_002/sim/output/)

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const cfgDir = path.join(__dirname, 'config');
const outDir = path.join(__dirname, 'output');
fs.mkdirSync(outDir, { recursive: true });

const genCfg = JSON.parse(fs.readFileSync(path.join(cfgDir, 'genetics_config.json'), 'utf8'));
const pityCfg = JSON.parse(fs.readFileSync(path.join(cfgDir, 'pity_config.json'), 'utf8'));
const ecoCfg = JSON.parse(fs.readFileSync(path.join(cfgDir, 'economy_config.json'), 'utf8'));

function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function randn(rng) {
  const u1 = Math.max(1e-12, rng());
  const u2 = rng();
  return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
}

function wilsonCI(k, n, z = 1.959963984540054) {
  if (n === 0) return [0, 0];
  const p = k / n;
  const denom = 1 + (z * z) / n;
  const center = (p + (z * z) / (2 * n)) / denom;
  const half = (z * Math.sqrt((p * (1 - p)) / n + (z * z) / (4 * n * n))) / denom;
  return [Number(((center - half) * 100).toFixed(4)), Number(((center + half) * 100).toFixed(4))];
}

function zScore(observedP, expectedP, n) {
  const se = Math.sqrt((expectedP * (1 - expectedP)) / n);
  return se > 0 ? Number(((observedP - expectedP) / se).toFixed(3)) : 0;
}

function chiSquareTest(observedCounts, expectedProbs, n) {
  let chi2 = 0;
  for (const [k, p] of Object.entries(expectedProbs)) {
    const exp = p * n;
    if (exp <= 0) continue;
    const obs = observedCounts[k] || 0;
    chi2 += ((obs - exp) * (obs - exp)) / exp;
  }
  return Number(chi2.toFixed(4));
}

function sampleDist(rng, dist) {
  let sum = 0;
  for (const v of Object.values(dist)) sum += v;
  if (Math.abs(sum - 1) > 1e-8) throw new Error(`Invalid prob sum: ${sum}`);
  const r = rng();
  let acc = 0;
  const entries = Object.entries(dist);
  for (let i = 0; i < entries.length; i++) {
    acc += entries[i][1];
    if (r < acc) return entries[i][0];
  }
  return entries[entries.length - 1][0];
}

// ============================================================================
// 1. DIPLOID INHERITANCE CORE (4 Loci + Quantitative Falconer IV + Compounds)
// ============================================================================
function pickGameteAllele(rng, pair, lockedAllele = null) {
  if (lockedAllele && (pair[0] === lockedAllele || pair[1] === lockedAllele)) {
    return lockedAllele;
  }
  return rng() < 0.5 ? pair[0] : pair[1];
}

function breedLocus(rng, pairA, pairB, opts = {}) {
  const a1 = pickGameteAllele(rng, pairA, opts.lockA || null);
  const a2 = pickGameteAllele(rng, pairB, opts.lockB || null);
  let dom = a1;
  let rec = a2;
  // Priority ordering for dominance if specified
  if (opts.priority) {
    const p1 = opts.priority[a1] ?? 10;
    const p2 = opts.priority[a2] ?? 10;
    if (p2 < p1) {
      dom = a2;
      rec = a1;
    } else if (p1 === p2 && rng() < 0.5) {
      dom = a2;
      rec = a1;
    }
  } else if (a1 === 'NONE' && a2 !== 'NONE') {
    dom = a2;
    rec = a1;
  } else if (a1 !== 'NONE' && a2 !== 'NONE' && rng() < 0.5) {
    dom = a2;
    rec = a1;
  }
  return [dom, rec];
}

function rollFalconerIV(rng, ivA, ivB, itemDelta = 0) {
  const { heritabilityH2, populationMean, environmentalSigma, maxItemIvDelta } = genCfg.ivModel;
  const clampedDelta = Math.min(maxItemIvDelta, Math.max(0, itemDelta));
  const midParent = (ivA + ivB) / 2;
  const expected = populationMean + heritabilityH2 * (midParent - populationMean) + clampedDelta;
  const score = Math.max(0, Math.min(100, expected + randn(rng) * environmentalSigma));
  let grade = 'C';
  if (score >= 85) grade = 'SS';
  else if (score >= 70) grade = 'S';
  else if (score >= 55) grade = 'A';
  else if (score >= 40) grade = 'B';
  return { score: Number(score.toFixed(2)), grade };
}

// Re-verify BREEDING-001 discrete IV cap model (P_theo_SS = 15.00%) across INDEPENDENT seeds
function sampleCappedIV_B001(rng, parentAvg, rawBoost = 0.25) {
  const ivBoost = Math.min(0.25, Math.max(0, rawBoost));
  const mean = Math.min(4.6, parentAvg + ivBoost);
  const sigma = 0.72;
  const grades = ['C', 'B', 'A', 'S', 'SS'];
  const raw = grades.map((_, idx) => {
    const x = idx + 1;
    let w = Math.exp(-0.5 * Math.pow((x - mean) / sigma, 2));
    if (x === 5 && parentAvg < 3.0) w *= 0.25;
    return w;
  });
  const totalRaw = raw.reduce((a, b) => a + b, 0);
  const norm = raw.map((w) => w / totalRaw);
  if (norm[4] > 0.15) {
    const restSum = norm.slice(0, 4).reduce((a, b) => a + b, 0);
    for (let i = 0; i < 4; i++) norm[i] = (norm[i] / restSum) * 0.85;
    norm[4] = 0.15;
  }
  const dist = {};
  grades.forEach((g, i) => (dist[g] = norm[i]));
  return { sampled: sampleDist(rng, dist), dist };
}

// ============================================================================
// 2. MONTE CARLO VALIDATION (N = 1,000 / 10,000 / 100,000 with independent seeds)
// ============================================================================
function runMonteCarloMendelianAndIVCap() {
  const sizes = [1000, 10000, 100000];
  const mendelianTheo = { DD: 0.25, Dn: 0.50, nn: 0.25 };
  const mendelianRuns = {};
  const mendSeeds = [genCfg.seeds.mc_mendelian_1k, genCfg.seeds.mc_mendelian_10k, genCfg.seeds.mc_mendelian_100k];

  sizes.forEach((n, idx) => {
    const rng = mulberry32(mendSeeds[idx]);
    const counts = { DD: 0, Dn: 0, nn: 0 };
    for (let i = 0; i < n; i++) {
      const child = breedLocus(rng, ['DRG', 'none'], ['DRG', 'none'], { priority: { DRG: 1, none: 2 } });
      if (child[0] === 'DRG' && child[1] === 'DRG') counts.DD++;
      else if (child[0] === 'DRG' || child[1] === 'DRG') counts.Dn++;
      else counts.nn++;
    }
    const obsPct = Object.fromEntries(Object.entries(counts).map(([k, c]) => [k, Number(((c * 100) / n).toFixed(2))]));
    mendelianRuns[n] = {
      seed: mendSeeds[idx],
      counts,
      obsPct,
      chi2: chiSquareTest(counts, mendelianTheo, n),
      dd_ci95: wilsonCI(counts.DD, n),
      dd_z: zScore(counts.DD / n, 0.25, n)
    };
  });

  // Forensic check on IV SS=15.00% cap across 1K / 10K / 100K AND 3 distinct 10K seeds (Case3, Case4, Case5B)
  const ivCapRuns = {};
  const capSeeds = [genCfg.seeds.mc_iv_cap_1k_case3, genCfg.seeds.mc_iv_cap_10k_case3, genCfg.seeds.mc_iv_cap_100k_case3];
  let theoDistCase3 = null;
  sizes.forEach((n, idx) => {
    const rng = mulberry32(capSeeds[idx]);
    const counts = { C: 0, B: 0, A: 0, S: 0, SS: 0 };
    for (let i = 0; i < n; i++) {
      const res = sampleCappedIV_B001(rng, 3.8, 0.25);
      theoDistCase3 = res.dist;
      counts[res.sampled]++;
    }
    const pSS = counts.SS / n;
    ivCapRuns[n] = {
      seed: capSeeds[idx],
      counts,
      ssPct: Number((pSS * 100).toFixed(3)),
      ss_sePct: Number((Math.sqrt((0.15 * 0.85) / n) * 100).toFixed(3)),
      ss_ci95: wilsonCI(counts.SS, n),
      ss_z: zScore(pSS, 0.15, n),
      chi2: chiSquareTest(counts, theoDistCase3, n)
    };
  });

  // Re-run Case3 / Case4 / Case5B at N=10,000 with DISTINCT seeds to expose shared-seed artifact from BREEDING-001
  const distinct10K = [
    { id: 'CASE03_avg3.8_boost0.25', avg: 3.8, boost: 0.25, seed: genCfg.seeds.mc_iv_cap_10k_case3 },
    { id: 'CASE04_avg4.0_boost0.25', avg: 4.0, boost: 0.25, seed: genCfg.seeds.mc_iv_cap_10k_case4 },
    { id: 'CASE05B_avg4.0_boost0.20', avg: 4.0, boost: 0.20, seed: genCfg.seeds.mc_iv_cap_10k_case5b }
  ].map((c) => {
    const rng = mulberry32(c.seed);
    let ss = 0;
    for (let i = 0; i < 10000; i++) {
      if (sampleCappedIV_B001(rng, c.avg, c.boost).sampled === 'SS') ss++;
    }
    return {
      id: c.id,
      seed: c.seed,
      ssCount: ss,
      ssPct: Number(((ss * 100) / 10000).toFixed(2)),
      ci95: wilsonCI(ss, 10000),
      z: zScore(ss / 10000, 0.15, 10000)
    };
  });

  return { mendelianTheoPct: { DD: 25, Dn: 50, nn: 25 }, mendelianRuns, ivCapRuns, distinct10K };
}

// ============================================================================
// 3. 5 MULTI-GENERATION LINEAGE CHAINS (Gen 1 -> Gen 5, N=10,000 lineages each)
// ============================================================================
function runMultiGenChains() {
  const N = 10000;

  // Chain 1: Dragon Resurfacing & New Bloodline (SOLAR_DRAGON)
  // Gen1: heo_rong_lua (DRG/DRG, Fire/Fire, IV=72) x heo_thien_su (none/none, Light/Light, IV=78)
  // -> All Gen2 F1 are carriers (DRG/none, Fire/Light).
  // Gen2: Pick F1 carrier x outcross heo_hoang_tu (none/none, Light/none, IV=62) -> 50% F2 remain DRG/none carrier, 50% lose DRG (none/none)!
  // Gen3: Breed two F2 carriers (DRG/none x DRG/none) -> 25% DRG/DRG homozygous!
  // Gen4: F3 carrier/homozygous + Dragon Scale (+20% Dragon dominance/awakening boost) -> pushes bloodline recovery & Light+Dragon pairing
  // Gen5: Hybrid pairing carrying DRG/DRG + Light/Light -> SOLAR_DRAGON_RESONANCE Compound Trait unlocked!
  const rng1 = mulberry32(genCfg.seeds.multigen_chain1);
  const c1 = { g1Carriers: 0, g2OutcrossRetainedDRG: 0, g3HomoDRG: 0, g3CarrierDRG: 0, g3LostDRG: 0, g4BossAwakened: 0, g5SolarDragon: 0, ivMeanByGen: [0, 0, 0, 0, 0] };
  for (let i = 0; i < N; i++) {
    // Gen 1 -> Gen 2 (F1)
    const f1Blood = breedLocus(rng1, ['DRG', 'DRG'], ['none', 'none'], { priority: { DRG: 1, none: 2 } });
    const f1Elem = breedLocus(rng1, ['FIRE', 'FIRE'], ['LIGHT', 'LIGHT'], { priority: { LIGHT: 1, FIRE: 2 } });
    const f1Iv = rollFalconerIV(rng1, 72, 78, 0);
    c1.ivMeanByGen[0] += f1Iv.score;
    if (f1Blood.includes('DRG')) c1.g1Carriers++;

    // Gen 2 -> Gen 3 (Outcross F1 with heo_hoang_tu none/none, LIGHT/none, IV=62)
    const f2Blood = breedLocus(rng1, f1Blood, ['none', 'none'], { priority: { DRG: 1, none: 2 } });
    const f2Elem = breedLocus(rng1, f1Elem, ['LIGHT', 'none'], { priority: { LIGHT: 1, FIRE: 2, none: 3 } });
    const f2Iv = rollFalconerIV(rng1, f1Iv.score, 62, 0);
    c1.ivMeanByGen[1] += f2Iv.score;
    if (f2Blood.includes('DRG')) c1.g2OutcrossRetainedDRG++;

    // Gen 3 -> Gen 4 (Intercross two retained F2 carriers: DRG/none x DRG/none)
    const f3Blood = breedLocus(rng1, ['DRG', 'none'], ['DRG', 'none'], { priority: { DRG: 1, none: 2 } });
    const f3Elem = breedLocus(rng1, f2Elem, ['LIGHT', 'FIRE'], { priority: { LIGHT: 1, FIRE: 2, none: 3 } });
    const f3Iv = rollFalconerIV(rng1, f2Iv.score, 66, 0);
    c1.ivMeanByGen[2] += f3Iv.score;
    if (f3Blood[0] === 'DRG' && f3Blood[1] === 'DRG') c1.g3HomoDRG++;
    else if (f3Blood.includes('DRG')) c1.g3CarrierDRG++;
    else c1.g3LostDRG++;

    // Gen 4 (Use Dragon Scale on F3 carrier DRG/none x Dragon-Light mate, Dragon Scale forces DRG gamete +20% boost)
    const bossForce = rng1() < 0.70 ? 'DRG' : null;
    const f4Blood = breedLocus(rng1, ['DRG', 'none'], ['DRG', 'none'], { lockA: bossForce, priority: { DRG: 1, none: 2 } });
    const f4Elem = breedLocus(rng1, f3Elem, ['LIGHT', 'LIGHT'], { lockB: 'LIGHT', priority: { LIGHT: 1, FIRE: 2 } });
    const f4Iv = rollFalconerIV(rng1, f3Iv.score, 76, 3.5);
    c1.ivMeanByGen[3] += f4Iv.score;
    if (f4Blood[0] === 'DRG' && f4Blood[1] === 'DRG') c1.g4BossAwakened++;

    // Gen 5 (Mate awakened DRG/DRG + Light/Fire with Celestial Light -> SOLAR_DRAGON_RESONANCE if homozygous DRG + LIGHT active)
    const g5Blood = breedLocus(rng1, f4Blood, ['DRG', 'LIGHT_BLOOD'], { priority: { DRG: 1, LIGHT_BLOOD: 2 } });
    const g5Elem = breedLocus(rng1, f4Elem, ['LIGHT', 'LIGHT'], { priority: { LIGHT: 1, FIRE: 2 } });
    const g5Iv = rollFalconerIV(rng1, f4Iv.score, 82, 4.0);
    c1.ivMeanByGen[4] += g5Iv.score;
    const hasDrg = g5Blood.includes('DRG');
    const hasLightBlood = g5Blood.includes('LIGHT_BLOOD') || g5Elem.includes('LIGHT');
    if (hasDrg && hasLightBlood && g5Iv.score >= 70) c1.g5SolarDragon++;
  }

  // Chain 2: Common-to-Champion IV & Passive Forge (start from heo_hong IV=48, passive=none)
  // Using selective breeding + mate with IV 74 Rare -> IV 78 Epic -> IV 82 Leg -> IV 86 Celestial
  const rng2 = mulberry32(genCfg.seeds.multigen_chain2);
  const c2 = { ivMean: [0, 0, 0, 0, 0], pctGradeSOrHigher: [0, 0, 0, 0, 0], passiveRetainedGen5: 0 };
  const targetMates = [62, 70, 76, 82, 86];
  for (let i = 0; i < N; i++) {
    let curIv = 48;
    let curPassive = ['none', 'none'];
    for (let g = 0; g < 5; g++) {
      const mateIv = targetMates[g];
      const delta = g >= 3 ? 2.5 : 0;
      const res = rollFalconerIV(rng2, curIv, mateIv, delta);
      curIv = res.score;
      c2.ivMean[g] += curIv;
      if (curIv >= 70) c2.pctGradeSOrHigher[g]++;
      const matePassive = g === 1 ? ['LONG_AN', 'none'] : g >= 2 ? ['LONG_AN', 'HOI_MANA'] : ['none', 'none'];
      curPassive = breedLocus(rng2, curPassive, matePassive, { lockA: g >= 3 ? 'LONG_AN' : null });
    }
    if (curPassive.includes('LONG_AN')) c2.passiveRetainedGen5++;
  }

  // Chain 3: Shiny Incomplete Penetrance (35% carrier Ss shows Shiny; 100% homozygous ss shows Shiny)
  // Gen1: SS (normal) x ss (Shiny) -> 100% Ss (35% visible)
  // Gen2: Hidden Ss (non-shiny looking) x SS -> 50% Ss, 50% SS
  // Gen3: Two Ss hidden carriers -> 25% ss (100% Shiny), 50% Ss (35% Shiny), 25% SS (0%) -> total visible = 25% + 50%*0.35 = 42.5%!
  const rng3 = mulberry32(genCfg.seeds.multigen_chain3);
  const c3 = { f1VisibleShiny: 0, f2HiddenCarriers: 0, f3TrueHomoShiny: 0, f3CarrierShiny: 0, f3TotalVisible: 0, f4PhoenixCarrierVisible: 0 };
  for (let i = 0; i < N; i++) {
    const f1Coat = breedLocus(rng3, ['S', 'S'], ['s', 's'], { priority: { S: 1, s: 2 } });
    const f1Vis = (f1Coat[0] === 's' && f1Coat[1] === 's') || (f1Coat.includes('s') && rng3() < 0.35);
    if (f1Vis) c3.f1VisibleShiny++;

    // Pick a non-shiny-looking F1 (still Ss!) and breed with normal SS
    const f2Coat = breedLocus(rng3, ['S', 's'], ['S', 'S'], { priority: { S: 1, s: 2 } });
    const f2Vis = f2Coat.includes('s') && rng3() < 0.35;
    if (f2Coat.includes('s') && !f2Vis) c3.f2HiddenCarriers++;

    // Gen 3: Intercross two Ss carriers
    const f3Coat = breedLocus(rng3, ['S', 's'], ['S', 's'], { priority: { S: 1, s: 2 } });
    if (f3Coat[0] === 's' && f3Coat[1] === 's') {
      c3.f3TrueHomoShiny++;
      c3.f3TotalVisible++;
    } else if (f3Coat.includes('s') && rng3() < 0.35) {
      c3.f3CarrierShiny++;
      c3.f3TotalVisible++;
    }

    // Gen 4: Carrier Ss + Phoenix Feather (+15% carrier penetrance -> 50%)
    const f4Coat = breedLocus(rng3, ['S', 's'], ['S', 's'], { priority: { S: 1, s: 2 } });
    const f4Vis = (f4Coat[0] === 's' && f4Coat[1] === 's') || (f4Coat.includes('s') && rng3() < 0.50);
    if (f4Vis) c3.f4PhoenixCarrierVisible++;
  }

  // Chain 4: Cross-Element Thermal Shock (Fire + Ice hidden recovery)
  const rng4 = mulberry32(genCfg.seeds.multigen_chain4);
  const c4 = { g1Hybrid: 0, g2OutcrossKeptIce: 0, g3ThermalShockUnlocked: 0, g5DualPure: 0 };
  for (let i = 0; i < N; i++) {
    const f1 = breedLocus(rng4, ['FIRE', 'FIRE'], ['ICE', 'ICE']);
    if (f1.includes('FIRE') && f1.includes('ICE')) c4.g1Hybrid++;
    // Gen 2 outcross with FIRE/FIRE -> 50% keep ICE hidden!
    const f2 = breedLocus(rng4, ['FIRE', 'ICE'], ['FIRE', 'FIRE']);
    if (f2.includes('ICE')) c4.g2OutcrossKeptIce++;
    // Gen 3 breed F2 carrier (FIRE/ICE) x (FIRE/ICE) -> 25% FIRE/FIRE, 50% FIRE/ICE (Thermal Shock!), 25% ICE/ICE
    const f3 = breedLocus(rng4, ['FIRE', 'ICE'], ['FIRE', 'ICE']);
    if (f3.includes('FIRE') && f3.includes('ICE')) c4.g3ThermalShockUnlocked++;
    // Gen 5 stabilized with Gen Lock on ICE gamete -> guaranteed carrier when mated with FIRE/FIRE
    const f5 = breedLocus(rng4, ['FIRE', 'FIRE'], ['FIRE', 'ICE'], { lockB: 'ICE' });
    if (f5.includes('FIRE') && f5.includes('ICE')) c4.g5DualPure++;
  }

  // Chain 5: Careless Outcrossing Dilution (no selection, random non-carrier mates)
  // Expected retention after k random outcrosses with none/none: (0.5)^k
  const rng5 = mulberry32(genCfg.seeds.multigen_chain5);
  const c5 = { retainedPctByGen: [0, 0, 0, 0, 0] };
  for (let i = 0; i < N; i++) {
    let cur = ['DRG', 'DRG']; // Gen 0 pure founder 100%
    for (let g = 0; g < 5; g++) {
      cur = breedLocus(rng5, cur, ['none', 'none'], { priority: { DRG: 1, none: 2 } });
      if (cur.includes('DRG')) c5.retainedPctByGen[g]++;
    }
  }

  const pct = (x) => Number(((x * 100) / N).toFixed(2));
  return {
    N,
    chain1_dragonResurfacing: {
      g1CarrierPct: pct(c1.g1Carriers),
      g2OutcrossRetainedPct: pct(c1.g2OutcrossRetainedDRG),
      g3ResurfacedHomoPct: pct(c1.g3HomoDRG),
      g3CarrierPct: pct(c1.g3CarrierDRG),
      g3LostPct: pct(c1.g3LostDRG),
      g4BossAwakenedPct: pct(c1.g4BossAwakened),
      g5SolarDragonCompoundPct: pct(c1.g5SolarDragon),
      ivMeanByGen: c1.ivMeanByGen.map((s) => Number((s / N).toFixed(2)))
    },
    chain2_commonIvForge: {
      ivMeanByGen: c2.ivMean.map((s) => Number((s / N).toFixed(2))),
      pctGradeSPlusByGen: c2.pctGradeSOrHigher.map(pct),
      passiveRetainedGen5Pct: pct(c2.passiveRetainedGen5)
    },
    chain3_shinyPenetrance: {
      f1VisiblePct: pct(c3.f1VisibleShiny),
      f2HiddenCarrierPct: pct(c3.f2HiddenCarriers),
      f3TrueHomoShinyPct: pct(c3.f3TrueHomoShiny),
      f3CarrierVisiblePct: pct(c3.f3CarrierShiny),
      f3TotalVisiblePct: pct(c3.f3TotalVisible),
      f4WithPhoenixFeatherPct: pct(c3.f4PhoenixCarrierVisible)
    },
    chain4_thermalShock: {
      g1HybridPct: pct(c4.g1Hybrid),
      g2OutcrossKeptIcePct: pct(c4.g2OutcrossKeptIce),
      g3ThermalShockPct: pct(c4.g3ThermalShockUnlocked),
      g5GenLockDualPct: pct(c4.g5DualPure)
    },
    chain5_carelessDilution: {
      retainedDrgAllelePctByGen1to5: c5.retainedPctByGen.map(pct),
      theoreticalByGen1to5: [100, 50, 25, 12.5, 6.25]
    }
  };
}

// ============================================================================
// 4. SOFT-PITY & EXPLOIT AUDIT (Per-Target-Rule Asymptotic vs Account-Wide Exploit)
// ============================================================================
function runSoftPityAudit() {
  const { numDiscoveries, asymptoticSoftPity, exploitTest } = pityCfg;
  const { P_0, P_cap, lambda } = asymptoticSoftPity;

  // Model A: Per-Target-Rule Asymptotic Soft Pity (P_k = P_cap - (P_cap - P_0) * exp(-lambda * misses))
  const rngA = mulberry32(pityCfg.seeds.per_target_10k);
  let totalTriesA = 0, maxTriesA = 0, le3A = 0, le5A = 0, le8A = 0, gt10A = 0;
  for (let d = 0; d < numDiscoveries; d++) {
    let misses = 0, tries = 0;
    while (true) {
      tries++;
      const p = P_cap - (P_cap - P_0) * Math.exp(-lambda * misses);
      if (rngA() < p) break;
      misses++;
    }
    totalTriesA += tries;
    if (tries > maxTriesA) maxTriesA = tries;
    if (tries <= 3) le3A++;
    if (tries <= 5) le5A++;
    if (tries <= 8) le8A++;
    if (tries > 10) gt10A++;
  }

  // Model B: Account-wide Pity Exploit Test (fail 4x cheap common breeds @50G to raise pity to max, then roll expensive Celestial Secret @3100G)
  const rngB = mulberry32(pityCfg.seeds.account_wide_exploit_10k);
  let honestCostSum = 0, exploitCostSum = 0;
  const honestTriesPerDiscovery = totalTriesA / numDiscoveries;
  const fullSecretCost = exploitTest.targetCelestialNestFee + exploitTest.targetCatalystFee + exploitTest.targetBossRitualFee; // 3100G
  for (let d = 0; d < numDiscoveries; d++) {
    // Exploiter pre-charges 4 cheap misses (4 * 50G = 200G) then pulls target at P(4) until hit (recharging 4 commons on each miss)
    let cost = 0;
    while (true) {
      cost += exploitTest.accountWideTriggerThreshold * exploitTest.cheapCommonNestFee; // 200G
      cost += fullSecretCost; // 3100G
      const p4 = P_cap - (P_cap - P_0) * Math.exp(-lambda * exploitTest.accountWideTriggerThreshold);
      if (rngB() < p4) break;
    }
    exploitCostSum += cost;
    honestCostSum += honestTriesPerDiscovery * fullSecretCost;
  }

  const avgCostHonest = Math.round(honestCostSum / numDiscoveries);
  const avgCostExploit = Math.round(exploitCostSum / numDiscoveries);
  return {
    perTargetAsymptotic: {
      seed: pityCfg.seeds.per_target_10k,
      discoveries: numDiscoveries,
      P_0,
      P_cap,
      lambda,
      totalBreeds: totalTriesA,
      avgTries: Number((totalTriesA / numDiscoveries).toFixed(3)),
      within3Pct: Number(((le3A * 100) / numDiscoveries).toFixed(2)),
      within5Pct: Number(((le5A * 100) / numDiscoveries).toFixed(2)),
      within8Pct: Number(((le8A * 100) / numDiscoveries).toFixed(2)),
      over10Pct: Number(((gt10A * 100) / numDiscoveries).toFixed(2)),
      maxTries: maxTriesA
    },
    accountWideExploitProof: {
      seed: pityCfg.seeds.account_wide_exploit_10k,
      pAt0: Number((P_0 * 100).toFixed(2)),
      pAt4: Number(((P_cap - (P_cap - P_0) * Math.exp(-lambda * 4)) * 100).toFixed(2)),
      avgGoldCostHonestPerTarget: avgCostHonest,
      avgGoldCostWithCommonStackingExploit: avgCostExploit,
      goldSavedByExploitPct: Number((((avgCostHonest - avgCostExploit) * 100) / avgCostHonest).toFixed(2))
    }
  };
}

// ============================================================================
// 5. 30-DAY ECONOMY STRESS TEST (6 Cohorts x 4 Policy Models)
// ============================================================================
function runEconomyStressTest() {
  const rng = mulberry32(ecoCfg.seed);
  const { simulationDays, sourceBaseline, playerCohorts, policyModels } = ecoCfg;
  const results = {};

  for (const [policyId, policy] of Object.entries(policyModels)) {
    results[policyId] = { policyName: policy.name, cohorts: {} };
    for (const cohort of playerCohorts) {
      let totalGoldFaucetNonBreed = 0;
      let totalGoldFaucetBreedSell = 0;
      let totalGoldSinkNonBreed = 0;
      let totalGoldSinkBreed = 0;
      let totalPigsBred = 0;
      let totalPigsSold = 0;
      const bredRarityCount = { common: 0, uncommon: 0, rare: 0, epic: 0, legendary: 0, mythic: 0, celestial: 0 };

      for (let day = 0; day < simulationDays; day++) {
        totalGoldFaucetNonBreed += cohort.dailyNonBreedFaucetGold;
        totalGoldSinkNonBreed += cohort.dailyNonBreedSinkGold + policy.extraDailyProgressionSinkAvg;

        let dailySoldCount = 0;
        for (let b = 0; b < cohort.dailyBreeds; b++) {
          const rar = sampleDist(rng, cohort.tierWeights);
          totalPigsBred++;
          bredRarityCount[rar]++;

          // Breeding Gold Sinks
          let breedFee = sourceBaseline.nestFeeGold[rar];
          if (rar === 'epic' || rar === 'legendary' || rar === 'mythic' || rar === 'celestial') {
            if (rng() < 0.35) breedFee += sourceBaseline.catalystPriceGold;
          }
          if (rng() < cohort.useGeneLockRate) breedFee += policy.geneLockGoldFee;
          if (rng() < cohort.useBossRitualRate) breedFee += policy.bossRitualGoldFee;
          totalGoldSinkBreed += breedFee;

          // Sell surplus offspring
          if (rng() < cohort.bredSellRate) {
            totalPigsSold++;
            dailySoldCount++;
            const baseSell = sourceBaseline.adultSellPriceGoldAvg[rar];
            const mult =
              dailySoldCount <= policy.dailyFullSellQuota
                ? policy.sellMultByRarity[rar]
                : Math.min(policy.sellMultByRarity[rar], policy.overQuotaSellMult);
            totalGoldFaucetBreedSell += Math.round(baseSell * mult);
          }
        }
      }

      const netGold30d = totalGoldFaucetNonBreed + totalGoldFaucetBreedSell - totalGoldSinkNonBreed - totalGoldSinkBreed;
      const breedNetGold = totalGoldFaucetBreedSell - totalGoldSinkBreed;
      const breedReturnRatio = totalGoldSinkBreed > 0 ? Number((totalGoldFaucetBreedSell / totalGoldSinkBreed).toFixed(3)) : 0;
      results[policyId].cohorts[cohort.id] = {
        label: cohort.label,
        totalPigsBred,
        totalPigsSold,
        faucetNonBreed30d: totalGoldFaucetNonBreed,
        faucetBreedSell30d: totalGoldFaucetBreedSell,
        sinkNonBreed30d: totalGoldSinkNonBreed,
        sinkBreed30d: totalGoldSinkBreed,
        breedNetGold30d: breedNetGold,
        breedReturnRatio,
        netGold30d,
        bredRarityCount
      };
    }

    // Gap ratio Veteran vs Newbie netGold30d
    const newNet = results[policyId].cohorts.NEW_PLAYER.netGold30d;
    const vetNet = results[policyId].cohorts.VETERAN_HOARDER.netGold30d;
    const optNet = results[policyId].cohorts.BREED_OPTIMIZER.netGold30d;
    results[policyId].gapSummary = {
      newPlayerNet30d: newNet,
      optimizerNet30d: optNet,
      veteranNet30d: vetNet,
      veteranToNewRatio: newNet > 0 ? Number((vetNet / newNet).toFixed(2)) : null
    };
  }
  return results;
}

const fullResults = {
  generatedAt: new Date().toISOString(),
  monteCarloValidation: runMonteCarloMendelianAndIVCap(),
  multiGenerationChains: runMultiGenChains(),
  softPityAudit: runSoftPityAudit(),
  economyStressTest30Days: runEconomyStressTest()
};

const outPath = path.join(outDir, 'sim_results.json');
fs.writeFileSync(outPath, JSON.stringify(fullResults, null, 2), 'utf8');
console.log('BREEDING-002 SIM OK ->', outPath);
console.log('MONTE CARLO IV CAP (DISTINCT SEEDS 10K):', JSON.stringify(fullResults.monteCarloValidation.distinct10K));
console.log('MONTE CARLO IV CAP (1K/10K/100K):', JSON.stringify(
  Object.fromEntries(Object.entries(fullResults.monteCarloValidation.ivCapRuns).map(([k, v]) => [k, { ssPct: v.ssPct, ci95: v.ss_ci95, z: v.ss_z, chi2: v.chi2 }]))
));
console.log('MENDELIAN (1K/10K/100K):', JSON.stringify(
  Object.fromEntries(Object.entries(fullResults.monteCarloValidation.mendelianRuns).map(([k, v]) => [k, { obsPct: v.obsPct, chi2: v.chi2, dd_ci95: v.dd_ci95 }]))
));
console.log('SOFT PITY:', JSON.stringify(fullResults.softPityAudit));
console.log('MULTI-GEN:', JSON.stringify(fullResults.multiGenerationChains));
console.log('ECONOMY GAP SUMMARY:', JSON.stringify(
  Object.fromEntries(Object.entries(fullResults.economyStressTest30Days).map(([k, v]) => [k, v.gapSummary]))
));
