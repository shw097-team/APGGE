/**
 * APGGE 60-PG Executable Procedural Recipe Catalog (lane E1).
 *
 * Every capability PG01..PG60 from `AMBP/acceptance/pg-capabilities.tsv` is a pure,
 * deterministic, DOM-free and Three.js-free recipe: `compute(seed)` returns a finite
 * numeric feature vector that reflects the capability's domain (dimensions, PBR
 * channels, noise fields, lighting terms, animation timing, production metrics).
 *
 * Six groups of ten capabilities each:
 *   Geometry    PG01..PG10
 *   Material    PG11..PG20
 *   Environment PG21..PG30
 *   Lighting    PG31..PG40
 *   Animation   PG41..PG50
 *   Production  PG51..PG60
 */

export type RecipeGroup =
  | "Geometry"
  | "Material"
  | "Environment"
  | "Lighting"
  | "Animation"
  | "Production";

export type RecipeTiming = "build-time" | "load-time" | "runtime" | "gpu" | "cached";

export interface RecipeDefinition {
  id: string;
  name: string;
  group: RecipeGroup;
  timing: RecipeTiming;
  compute(seed: number): number[];
  description: string;
  provenance: string;
}

export interface RecipeEvaluation {
  id: string;
  hash: string;
  samples: number[];
}

type Rng = () => number;

const TAU = Math.PI * 2;

function clamp(x: number, lo: number, hi: number): number {
  return Math.min(hi, Math.max(lo, x));
}

/** Round to a fixed number of decimals and guarantee a finite result. */
function snap(x: number, digits = 4): number {
  if (!Number.isFinite(x)) return 0;
  const f = 10 ** digits;
  const v = Math.round(x * f) / f;
  return Object.is(v, -0) ? 0 : v;
}

/** Deterministically scramble an integer seed into a 32-bit state. */
function hashSeed(seed: number): number {
  let x = Number.isFinite(seed) ? Math.floor(seed) >>> 0 : 0;
  x = (x ^ 0x9e3779b9) >>> 0;
  x = Math.imul(x ^ (x >>> 16), 0x85ebca6b) >>> 0;
  x = Math.imul(x ^ (x >>> 13), 0xc2b2ae35) >>> 0;
  return (x ^ (x >>> 16)) >>> 0;
}

/** Mulberry32 seeded PRNG: pure, fast and stable across runs. */
function makeRng(seed: number): Rng {
  let a = (hashSeed(seed) + 0x6d2b79f5) >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function range(rng: Rng, min: number, max: number): number {
  return min + (max - min) * rng();
}

function int(rng: Rng, min: number, max: number): number {
  const lo = Math.ceil(Math.min(min, max));
  const hi = Math.floor(Math.max(min, max));
  if (hi < lo) return lo;
  return lo + Math.floor(rng() * (hi - lo + 1));
}

/* ------------------------------------------------------------------ */
/* Deterministic value noise / fBm used by material + environment PGs */
/* ------------------------------------------------------------------ */

function hash2(ix: number, iy: number, seed: number): number {
  let h = (Math.imul(ix, 374761393) + Math.imul(iy, 668265263) + Math.imul(seed, 1442695041)) | 0;
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  h ^= h >>> 16;
  return (h >>> 0) / 4294967296;
}

function smoothStep(t: number): number {
  return t * t * (3 - 2 * t);
}

function valueNoise2(x: number, y: number, seed: number): number {
  const ix = Math.floor(x);
  const iy = Math.floor(y);
  const fx = x - ix;
  const fy = y - iy;
  const a = hash2(ix, iy, seed);
  const b = hash2(ix + 1, iy, seed);
  const c = hash2(ix, iy + 1, seed);
  const d = hash2(ix + 1, iy + 1, seed);
  const u = smoothStep(fx);
  const v = smoothStep(fy);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
}

function fbm2(
  x: number,
  y: number,
  seed: number,
  octaves: number,
  lacunarity: number,
  gain: number
): number {
  let amp = 0.5;
  let freq = 1;
  let sum = 0;
  let norm = 0;
  for (let o = 0; o < octaves; o++) {
    sum += amp * valueNoise2(x * freq + o * 17.13, y * freq - o * 9.71, seed + o * 101);
    norm += amp;
    amp *= gain;
    freq *= lacunarity;
  }
  return norm > 0 ? sum / norm : 0;
}

/* ------------------------------------------------------------------ */
/* 64-bit FNV-1a digest helpers (16 hex chars)                         */
/* ------------------------------------------------------------------ */

function fnv1a64(input: string): string {
  let h = 0xcbf29ce484222325n;
  const prime = 0x100000001b3n;
  const mask = 0xffffffffffffffffn;
  for (let i = 0; i < input.length; i++) {
    h ^= BigInt(input.charCodeAt(i));
    h = (h * prime) & mask;
  }
  return h.toString(16).padStart(16, "0");
}

function formatSample(n: number): string {
  if (!Number.isFinite(n)) return "NaN";
  return (Object.is(n, -0) ? 0 : n).toFixed(6);
}

/* ------------------------------------------------------------------ */
/* Catalog                                                             */
/* ------------------------------------------------------------------ */

function defineRecipe(
  id: string,
  name: string,
  group: RecipeGroup,
  timing: RecipeTiming,
  description: string,
  compute: (seed: number) => number[]
): RecipeDefinition {
  return {
    id,
    name,
    group,
    timing,
    compute,
    description,
    provenance: `AMBP/acceptance/pg-capabilities.tsv#${id} (${name}) · E1 60-PG executable recipe catalog`
  };
}

export const RECIPE_CATALOG: RecipeDefinition[] = [
  /* ============================ GEOMETRY PG01..PG10 ============================ */
  defineRecipe(
    "PG01",
    "Parametric Primitive Modeling",
    "Geometry",
    "build-time",
    "Derives seeded box/cylinder dimensions, tessellation counts, vertex count and surface area for parametric primitives.",
    (seed) => {
      const rng = makeRng(seed ^ 0x01a1);
      const width = snap(range(rng, 0.5, 4), 3);
      const height = snap(range(rng, 0.5, 6), 3);
      const depth = snap(range(rng, 0.5, 4), 3);
      const radialSegments = int(rng, 6, 48);
      const ringSegments = int(rng, 3, 24);
      const vertexCount = radialSegments * (ringSegments + 1) + 2;
      const surfaceArea = snap(2 * (width * height + height * depth + width * depth), 3);
      const volume = snap(width * height * depth, 4);
      return [width, height, depth, radialSegments, ringSegments, vertexCount, surfaceArea, volume];
    }
  ),
  defineRecipe(
    "PG02",
    "Bevel & Chamfer",
    "Geometry",
    "build-time",
    "Computes bevel width, chamfer angle, segment count, face inset and roundedness for edge treatment.",
    (seed) => {
      const rng = makeRng(seed ^ 0x02b2);
      const bevelWidth = snap(range(rng, 0.01, 0.25), 4);
      const chamferAngleDeg = snap(range(rng, 20, 70), 2);
      const segments = int(rng, 1, 6);
      const roundness = snap(clamp((segments / 6) * range(rng, 0.8, 1.0), 0, 1), 4);
      const faceInset = snap(bevelWidth / Math.tan((chamferAngleDeg * Math.PI) / 180), 4);
      const addedVertices = segments * 8;
      const normalShiftDeg = snap(chamferAngleDeg / (segments + 1), 3);
      return [bevelWidth, chamferAngleDeg, segments, roundness, faceInset, addedVertices, normalShiftDeg];
    }
  ),
  defineRecipe(
    "PG03",
    "Extrusion & Inset",
    "Geometry",
    "build-time",
    "Calculates extrusion depth, inset amount, bevel steps, insetted cap area, side faces and swept volume.",
    (seed) => {
      const rng = makeRng(seed ^ 0x03c3);
      const depth = snap(range(rng, 0.1, 3), 3);
      const inset = snap(range(rng, 0.02, 0.4), 4);
      const steps = int(rng, 1, 5);
      const baseFaceArea = snap(range(rng, 0.5, 4), 3);
      const insetArea = snap(Math.max(0.0001, baseFaceArea * (1 - inset) ** 2), 4);
      const sideFaces = steps * 4;
      const volume = snap(baseFaceArea * depth, 4);
      const insetRemovedArea = snap(baseFaceArea - insetArea, 4);
      return [depth, inset, steps, insetArea, sideFaces, volume, insetRemovedArea];
    }
  ),
  defineRecipe(
    "PG04",
    "Lathe & Revolve",
    "Geometry",
    "build-time",
    "Samples lathe profile point count, revolve segments, sweep angle, centroid radius and revolved surface area.",
    (seed) => {
      const rng = makeRng(seed ^ 0x04d4);
      const profilePoints = int(rng, 5, 32);
      const revolveSegments = int(rng, 8, 64);
      const maxRadius = snap(range(rng, 0.2, 2.5), 3);
      const sweepAngleRad = snap(range(rng, Math.PI * 0.5, TAU), 4);
      const centroidR = snap(maxRadius * range(rng, 0.35, 0.55), 4);
      const profileLength = snap(profilePoints * 0.12 * maxRadius * range(rng, 0.8, 1.2), 3);
      const surfaceArea = snap(sweepAngleRad * centroidR * profileLength, 3);
      const sweepFraction = snap(sweepAngleRad / TAU, 4);
      return [
        profilePoints,
        revolveSegments,
        maxRadius,
        sweepAngleRad,
        centroidR,
        profileLength,
        surfaceArea,
        sweepFraction
      ];
    }
  ),
  defineRecipe(
    "PG05",
    "Sweep & Loft",
    "Geometry",
    "build-time",
    "Models swept path length, cross-section count, twist, taper, start/end radii and lofted volume estimate.",
    (seed) => {
      const rng = makeRng(seed ^ 0x05e5);
      const pathLength = snap(range(rng, 1, 12), 3);
      const sectionCount = int(rng, 3, 12);
      const twistRad = snap(range(rng, -Math.PI, Math.PI), 4);
      const taper = snap(range(rng, 0.4, 1.0), 4);
      const startRadius = snap(range(rng, 0.1, 1.2), 3);
      const endRadius = snap(startRadius * taper, 4);
      const loftArea = snap(
        ((Math.PI * (startRadius ** 2 + startRadius * endRadius + endRadius ** 2)) / 3) *
          (sectionCount * 0.25),
        4
      );
      const twistPerSection = snap(twistRad / Math.max(1, sectionCount - 1), 4);
      return [pathLength, sectionCount, twistRad, taper, startRadius, endRadius, loftArea, twistPerSection];
    }
  ),
  defineRecipe(
    "PG06",
    "Boolean & CSG",
    "Geometry",
    "build-time",
    "Evaluates boolean operand overlap, intersection, union and difference volumes plus residual face count.",
    (seed) => {
      const rng = makeRng(seed ^ 0x06f6);
      const operandCount = int(rng, 2, 6);
      const volumeA = snap(range(rng, 1, 8), 3);
      const volumeB = snap(range(rng, 0.5, 5), 3);
      const overlapRatio = snap(range(rng, 0.05, 0.9), 4);
      const intersection = snap(Math.min(volumeA, volumeB) * overlapRatio, 4);
      const union = snap(volumeA + volumeB - intersection, 4);
      const difference = snap(Math.max(0, volumeA - intersection), 4);
      const symmetricDifference = snap(union - intersection, 4);
      const residualFaces = int(rng, 8, 240);
      return [operandCount, volumeA, volumeB, intersection, union, difference, symmetricDifference, residualFaces];
    }
  ),
  defineRecipe(
    "PG07",
    "SDF & Implicit Modeling",
    "Geometry",
    "gpu",
    "Samples signed-distance iso level, sphere-tracing steps, minimum distance, gradient norm and mean curvature.",
    (seed) => {
      const rng = makeRng(seed ^ 0x0707);
      const isoLevel = snap(range(rng, -0.5, 0.5), 4);
      const raymarchSteps = int(rng, 32, 128);
      const minDistance = snap(range(rng, 0.001, 0.05), 5);
      const gradientNorm = snap(range(rng, 0.8, 1.2), 4);
      const curvature = snap(range(rng, -2, 2), 4);
      const surfaceArea = snap(range(rng, 0.5, 8), 3);
      const stepScale = snap(minDistance * range(rng, 0.6, 1.2), 5);
      const lipschitz = snap(range(rng, 0.9, 1.1), 4);
      return [isoLevel, raymarchSteps, minDistance, gradientNorm, curvature, surfaceArea, stepScale, lipschitz];
    }
  ),
  defineRecipe(
    "PG08",
    "Surface Deformation",
    "Geometry",
    "gpu",
    "Generates displacement amplitude, frequency, twist angle, falloff radius and normal delta for surface deformation.",
    (seed) => {
      const rng = makeRng(seed ^ 0x0808);
      const amplitude = snap(range(rng, 0.01, 0.35), 4);
      const frequency = snap(range(rng, 1, 8), 3);
      const twistAngle = snap(range(rng, -Math.PI / 2, Math.PI / 2), 4);
      const falloffRadius = snap(range(rng, 0.5, 3), 3);
      const normalDelta = snap(clamp(amplitude * frequency, 0, 2), 4);
      const displacedVertices = int(rng, 100, 5000);
      const falloffExponent = snap(range(rng, 1.2, 3), 3);
      const volumeDelta = snap(amplitude * frequency * falloffRadius * 0.1, 5);
      return [amplitude, frequency, twistAngle, falloffRadius, normalDelta, displacedVertices, falloffExponent, volumeDelta];
    }
  ),
  defineRecipe(
    "PG09",
    "UV Generation & Projection",
    "Geometry",
    "build-time",
    "Computes UV tiling scales, seam count, texel density, distortion metric and island count for projections.",
    (seed) => {
      const rng = makeRng(seed ^ 0x0909);
      const uScale = snap(range(rng, 0.5, 8), 3);
      const vScale = snap(range(rng, 0.5, 8), 3);
      const seams = int(rng, 1, 12);
      const texelDensity = snap(range(rng, 0.25, 64), 3);
      const distortion = snap(range(rng, 0, 0.35), 4);
      const islands = int(rng, 1, 24);
      const uvAspect = snap(uScale / vScale, 4);
      const coverage = snap(clamp(range(rng, 0.55, 0.96), 0, 1), 4);
      return [uScale, vScale, seams, texelDensity, distortion, islands, uvAspect, coverage];
    }
  ),
  defineRecipe(
    "PG10",
    "Topology & Mesh Optimization",
    "Geometry",
    "cached",
    "Models triangle reduction, QEM error, draw-call reduction and post-optimization vertex count.",
    (seed) => {
      const rng = makeRng(seed ^ 0x0a0a);
      const trianglesBefore = int(rng, 2000, 120000);
      const reduction = snap(range(rng, 0.25, 0.85), 4);
      const trianglesAfter = Math.round(trianglesBefore * (1 - reduction));
      const qemError = snap(range(rng, 0.0001, 0.02), 5);
      const drawCallsBefore = int(rng, 4, 48);
      const drawCallsAfter = Math.max(1, Math.round(drawCallsBefore * (1 - reduction * 0.6)));
      const verticesAfter = Math.round(trianglesAfter * range(rng, 0.5, 0.65));
      const memorySavedPct = snap(clamp((trianglesBefore - trianglesAfter) / trianglesBefore, 0, 1), 4);
      return [
        trianglesBefore,
        trianglesAfter,
        reduction,
        qemError,
        drawCallsBefore,
        drawCallsAfter,
        verticesAfter,
        memorySavedPct
      ];
    }
  ),

  /* ============================ MATERIAL PG11..PG20 ============================ */
  defineRecipe(
    "PG11",
    "PBR Material Construction",
    "Material",
    "load-time",
    "Derives metallic/roughness/ior parameters, Fresnel base reflectance and energy-conservation terms for a PBR material.",
    (seed) => {
      const rng = makeRng(seed ^ 0x1111);
      const metallic = snap(range(rng, 0, 1), 4);
      const roughness = snap(range(rng, 0.08, 0.95), 4);
      const ior = snap(range(rng, 1.3, 2.2), 3);
      const specular = snap(range(rng, 0.2, 1), 4);
      const baseReflectance = snap(((ior - 1) / (ior + 1)) ** 2, 4);
      const diffuseFactor = snap((1 - metallic) * (1 - baseReflectance), 4);
      const f0Tin = snap(baseReflectance + metallic * (1 - baseReflectance), 4);
      return [metallic, roughness, ior, specular, baseReflectance, diffuseFactor, f0Tin];
    }
  ),
  defineRecipe(
    "PG12",
    "Noise & Fractal Patterns",
    "Material",
    "gpu",
    "Samples deterministic value-noise fBm across octaves, lacunarity and gain with seeded field probes.",
    (seed) => {
      const rng = makeRng(seed ^ 0x12c0);
      const octaves = int(rng, 2, 7);
      const lacunarity = snap(range(rng, 1.6, 2.4), 3);
      const gain = snap(range(rng, 0.35, 0.65), 3);
      const fx = snap(range(rng, 0.5, 4), 3);
      const fy = snap(range(rng, 0.5, 4), 3);
      const noiseSeed = int(rng, 0, 0x7fffffff);
      const fbmProbes = [0, 1, 2, 3].map((k) =>
        snap(fbm2(fx * k + 0.37, fy * k - 0.61, noiseSeed, octaves, lacunarity, gain), 5)
      );
      const ridgeProbe = snap(1 - Math.abs(fbm2(fx, fy, noiseSeed, octaves, lacunarity, gain) * 2 - 1), 5);
      const turbulence = snap(fbm2(fx * 2, fy * 2, noiseSeed, octaves, lacunarity, 0.5), 5);
      return [octaves, lacunarity, gain, fx, fy, ...fbmProbes, ridgeProbe, turbulence];
    }
  ),
  defineRecipe(
    "PG13",
    "Albedo Generation",
    "Material",
    "gpu",
    "Generates seeded RGB albedo plus HSV hue/saturation/value channels for base-color authoring.",
    (seed) => {
      const rng = makeRng(seed ^ 0x1313);
      const r = snap(range(rng, 0, 1), 4);
      const g = snap(range(rng, 0, 1), 4);
      const b = snap(range(rng, 0, 1), 4);
      const max = Math.max(r, g, b);
      const min = Math.min(r, g, b);
      const d = max - min;
      const saturation = snap(max === 0 ? 0 : d / max, 4);
      const value = snap(max, 4);
      let hue = 0;
      if (d > 1e-9) {
        if (max === r) hue = ((g - b) / d) % 6;
        else if (max === g) hue = (b - r) / d + 2;
        else hue = (r - g) / d + 4;
        hue = (hue * 60 + 360) % 360;
      }
      const luminance = snap(0.2126 * r + 0.7152 * g + 0.0722 * b, 4);
      return [r, g, b, snap(hue / 360, 4), saturation, value, luminance];
    }
  ),
  defineRecipe(
    "PG14",
    "Normal & Height Generation",
    "Material",
    "gpu",
    "Differentiates an fBm height field into a normalized tangent-space normal with height and slope.",
    (seed) => {
      const rng = makeRng(seed ^ 0x1414);
      const strength = snap(range(rng, 0.2, 4), 3);
      const hSeed = int(rng, 0, 0x7fffffff);
      const ox = snap(range(rng, 0.1, 0.9), 3);
      const oy = snap(range(rng, 0.1, 0.9), 3);
      const eps = 0.05;
      const hC = fbm2(ox, oy, hSeed, 4, 2.0, 0.5);
      const hX = fbm2(ox + eps, oy, hSeed, 4, 2.0, 0.5);
      const hY = fbm2(ox, oy + eps, hSeed, 4, 2.0, 0.5);
      const dx = snap((hX - hC) * strength * 10, 4);
      const dy = snap((hY - hC) * strength * 10, 4);
      const len = Math.hypot(dx, dy, 1);
      const nx = snap(dx / len, 5);
      const ny = snap(dy / len, 5);
      const nz = snap(1 / len, 5);
      const height = snap(clamp(hC * 0.6 + range(rng, 0, 0.4), 0, 1), 5);
      const slopeDeg = snap((Math.atan(Math.hypot(dx, dy)) * 180) / Math.PI, 3);
      return [height, nx, ny, nz, slopeDeg, snap(hC, 5)];
    }
  ),
  defineRecipe(
    "PG15",
    "Roughness／Metallic／AO",
    "Material",
    "cached",
    "Produces ORM-style roughness, metallic, ambient occlusion, micro-roughness and crease occlusion channels.",
    (seed) => {
      const rng = makeRng(seed ^ 0x1515);
      const roughness = snap(range(rng, 0.05, 0.95), 4);
      const metallic = snap(rng() < 0.35 ? range(rng, 0.6, 1) : range(rng, 0, 0.2), 4);
      const ao = snap(range(rng, 0.55, 1), 4);
      const microRoughness = snap(clamp(roughness + range(rng, -0.08, 0.08), 0, 1), 4);
      const aoCrease = snap(clamp(ao - range(rng, 0.05, 0.25), 0, 1), 4);
      const packedR = roughness;
      const packedG = metallic;
      const packedB = ao;
      return [roughness, metallic, ao, microRoughness, aoCrease, packedR, packedG, packedB];
    }
  ),
  defineRecipe(
    "PG16",
    "Wear & Weathering",
    "Material",
    "cached",
    "Models edge wear, scratch density, oxidation, crevice dirt and combined weathering mask coverage.",
    (seed) => {
      const rng = makeRng(seed ^ 0x1616);
      const edgeWear = snap(range(rng, 0, 1), 4);
      const scratchDensity = snap(range(rng, 0, 0.08), 5);
      const oxidation = snap(range(rng, 0, 1), 4);
      const creviceDirt = snap(range(rng, 0, 1), 4);
      const coverage = snap(clamp(edgeWear * 0.4 + oxidation * 0.35 + creviceDirt * 0.25, 0, 1), 4);
      const roughnessBoost = snap(clamp(coverage * range(rng, 0.15, 0.45), 0, 1), 4);
      const wearSeed = int(rng, 0, 0x7fffffff);
      const edgeCurvatureBias = snap(fbm2(0.5, 0.5, wearSeed, 3, 2.0, 0.5) * coverage, 4);
      return [edgeWear, scratchDensity, oxidation, creviceDirt, coverage, roughnessBoost, edgeCurvatureBias];
    }
  ),
  defineRecipe(
    "PG17",
    "Rust／Dirt／Wetness",
    "Material",
    "gpu",
    "Generates rust, dirt, wetness, puddle mask and oxide color shift for layered surface contamination.",
    (seed) => {
      const rng = makeRng(seed ^ 0x1717);
      const rust = snap(range(rng, 0, 1), 4);
      const dirt = snap(range(rng, 0, 1), 4);
      const wetness = snap(range(rng, 0, 1), 4);
      const puddleMask = snap(clamp((wetness - 0.35) * range(rng, 1.2, 1.8), 0, 1), 4);
      const colorShift = snap(clamp(rust * 0.6 + dirt * 0.3 - wetness * 0.2, -1, 1), 4);
      const rustHue = snap(range(rng, 12, 28), 2);
      const roughnessDrop = snap(clamp(wetness * range(rng, 0.1, 0.35), 0, 0.6), 4);
      return [rust, dirt, wetness, puddleMask, colorShift, rustHue, roughnessDrop];
    }
  ),
  defineRecipe(
    "PG18",
    "Decal & Label Generation",
    "Material",
    "build-time",
    "Computes decal count, opacity, rotation, UV scale and label glyph density for generated decals.",
    (seed) => {
      const rng = makeRng(seed ^ 0x1818);
      const decalCount = int(rng, 1, 12);
      const opacity = snap(range(rng, 0.6, 1), 4);
      const rotationRad = snap(range(rng, -Math.PI, Math.PI), 4);
      const scaleU = snap(range(rng, 0.25, 2.5), 3);
      const scaleV = snap(range(rng, 0.25, 2.5), 3);
      const glyphsPerDecal = int(rng, 4, 24);
      const atlasFraction = snap(clamp((decalCount * scaleU * scaleV) / 40, 0.01, 1), 4);
      const bleedPixels = int(rng, 2, 16);
      return [decalCount, opacity, rotationRad, scaleU, scaleV, glyphsPerDecal, atlasFraction, bleedPixels];
    }
  ),
  defineRecipe(
    "PG19",
    "Texture Atlas & Tiling",
    "Material",
    "cached",
    "Chooses power-of-two atlas dimensions, tiling factors, occupancy, waste and padding for packed textures.",
    (seed) => {
      const rng = makeRng(seed ^ 0x1919);
      const atlasWidth = 256 * 2 ** int(rng, 0, 4);
      const atlasHeight = 256 * 2 ** int(rng, 0, 4);
      const tileU = int(rng, 1, 8);
      const tileV = int(rng, 1, 8);
      const occupancy = snap(range(rng, 0.55, 0.95), 4);
      const waste = snap(1 - occupancy, 4);
      const paddingPx = 2 ** int(rng, 0, 3);
      const mipCount = Math.floor(Math.log2(Math.max(atlasWidth, atlasHeight))) + 1;
      return [atlasWidth, atlasHeight, tileU, tileV, occupancy, waste, paddingPx, mipCount];
    }
  ),
  defineRecipe(
    "PG20",
    "NPR & Painterly Materials",
    "Material",
    "load-time",
    "Samples posterization steps, brush stroke width, hatch density, edge darkening and ink strength for NPR looks.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2020);
      const posterizeSteps = int(rng, 3, 12);
      const brushStrokeWidth = snap(range(rng, 0.5, 8), 3);
      const hatchDensity = snap(range(rng, 2, 24), 2);
      const edgeDarkening = snap(range(rng, 0, 0.9), 4);
      const inkStrength = snap(range(rng, 0.1, 1), 4);
      const quantizationError = snap(1 / (posterizeSteps * 2), 5);
      const strokeAngleDeg = snap(range(rng, -45, 45), 2);
      const paperGrain = snap(range(rng, 0, 0.25), 4);
      return [posterizeSteps, brushStrokeWidth, hatchDensity, edgeDarkening, inkStrength, quantizationError, strokeAngleDeg, paperGrain];
    }
  ),

  /* ============================ ENVIRONMENT PG21..PG30 ============================ */
  defineRecipe(
    "PG21",
    "Terrain Generation",
    "Environment",
    "load-time",
    "Evaluates a seeded fBm height field at six sample points with amplitude, frequency and min/max elevation.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2121);
      const noiseSeed = int(rng, 0, 0x7fffffff);
      const amplitude = snap(range(rng, 5, 80), 3);
      const frequency = snap(range(rng, 0.005, 0.08), 5);
      const octaves = int(rng, 3, 6);
      const ridge = range(rng, 0, 1) > 0.5 ? 1 : 0;
      const heights: number[] = [];
      for (let i = 0; i < 6; i++) {
        const x = i * 100 * frequency * range(rng, 0.8, 1.2) + 10;
        const y = (i % 3) * 100 * frequency + 10;
        let h = fbm2(x, y, noiseSeed, octaves, 2.0, 0.5);
        if (ridge === 1) h = 1 - Math.abs(h * 2 - 1);
        heights.push(snap((h - 0.5) * 2 * amplitude, 3));
      }
      const minH = Math.min(...heights);
      const maxH = Math.max(...heights);
      return [amplitude, frequency, octaves, ridge, minH, maxH, ...heights];
    }
  ),
  defineRecipe(
    "PG22",
    "Biome Generation",
    "Environment",
    "load-time",
    "Maps seeded temperature, moisture and elevation into fertility, biome index and vegetation density.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2222);
      const temperature = snap(range(rng, -20, 40), 2);
      const moisture = snap(range(rng, 0, 1), 4);
      const elevation = snap(range(rng, 0, 3000), 1);
      const fertility = snap(
        clamp(
          Math.exp(-((temperature - 22) ** 2) / 400) * moisture * (1 - clamp(elevation / 3000, 0, 1) * 0.6),
          0,
          1
        ),
        4
      );
      const biomeIndex = clamp(Math.floor((temperature + 20) / 15) * 4 + Math.floor(moisture * 4), 0, 15);
      const vegetationDensity = snap(clamp(fertility * range(rng, 1.1, 1.6), 0, 1), 4);
      const aridity = snap(clamp(1 - moisture - temperature / 60, 0, 1), 4);
      return [temperature, moisture, elevation, fertility, biomeIndex, vegetationDensity, aridity];
    }
  ),
  defineRecipe(
    "PG23",
    "Modular Architecture",
    "Environment",
    "build-time",
    "Computes modular building footprint, floors, bays, floor height, panel count and total gross area.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2323);
      const moduleWidth = snap(range(rng, 2, 8), 2);
      const moduleDepth = snap(range(rng, 2, 8), 2);
      const floors = int(rng, 1, 6);
      const bayCount = int(rng, 2, 8);
      const floorHeight = snap(range(rng, 2.8, 4.2), 2);
      const footprintArea = snap(moduleWidth * moduleDepth * bayCount, 2);
      const panelCount = floors * bayCount * 4 * int(rng, 1, 3);
      const totalHeight = snap(floors * floorHeight, 2);
      const grossArea = snap(footprintArea * floors, 2);
      return [moduleWidth, moduleDepth, floors, bayCount, floorHeight, footprintArea, panelCount, totalHeight, grossArea];
    }
  ),
  defineRecipe(
    "PG24",
    "Industrial Asset Families",
    "Environment",
    "build-time",
    "Derives tank geometry, pipe runs, support counts, truss span and volume estimates for industrial kit pieces.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2424);
      const tankRadius = snap(range(rng, 0.5, 5), 3);
      const tankHeight = snap(range(rng, 1, 12), 3);
      const pipeLength = snap(range(rng, 2, 40), 2);
      const pipeRadius = snap(range(rng, 0.05, 0.6), 3);
      const supportCount = int(rng, 2, 16);
      const trussSpan = snap(range(rng, 1, 10), 3);
      const tankVolume = snap(Math.PI * tankRadius ** 2 * tankHeight, 3);
      const pipeVolume = snap(Math.PI * pipeRadius ** 2 * pipeLength, 4);
      const valveCount = int(rng, 1, 9);
      return [tankRadius, tankHeight, tankVolume, pipeLength, pipeRadius, pipeVolume, supportCount, trussSpan, valveCount];
    }
  ),
  defineRecipe(
    "PG25",
    "Vegetation Generation",
    "Environment",
    "build-time",
    "Generates trunk height/radius, branch and leaf counts, crown radius, lean and crown volume for vegetation.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2525);
      const trunkHeight = snap(range(rng, 2, 18), 2);
      const trunkRadius = snap(trunkHeight * range(rng, 0.02, 0.05), 4);
      const branchCount = int(rng, 3, 24);
      const crownRadius = snap(range(rng, 1, 6), 2);
      const lean = snap(range(rng, -0.3, 0.3), 4);
      const leafCount = Math.round(branchCount * crownRadius * range(rng, 40, 90));
      const crownVolume = snap((4 / 3) * Math.PI * crownRadius ** 3, 3);
      const branchAngleDeg = snap(range(rng, 18, 55), 2);
      return [trunkHeight, trunkRadius, branchCount, crownRadius, lean, leafCount, crownVolume, branchAngleDeg];
    }
  ),
  defineRecipe(
    "PG26",
    "Scatter & Distribution",
    "Environment",
    "load-time",
    "Computes Poisson-disk scattering radius, instance count, jitter, clumping and rejection-sampling cost.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2626);
      const area = snap(range(rng, 50, 5000), 1);
      const poissonRadius = snap(range(rng, 0.5, 6), 3);
      const density = 1 / (poissonRadius * poissonRadius * 2.2);
      const instanceCount = Math.max(1, Math.floor(area * density * range(rng, 0.4, 0.9)));
      const jitter = snap(range(rng, 0, 1), 4);
      const clumpFactor = snap(range(rng, 0.1, 0.8), 4);
      const rejectionSamples = instanceCount * int(rng, 4, 12);
      const coverRatio = snap(clamp((instanceCount * Math.PI * (poissonRadius * 0.4) ** 2) / area, 0, 1), 4);
      const slopeLimitDeg = snap(range(rng, 5, 40), 1);
      return [area, poissonRadius, instanceCount, jitter, clumpFactor, rejectionSamples, coverRatio, slopeLimitDeg];
    }
  ),
  defineRecipe(
    "PG27",
    "Road & Path Generation",
    "Environment",
    "build-time",
    "Samples spline control points, path length, curvature, width, slope and tunnel count for road authoring.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2727);
      const controlPoints = int(rng, 4, 16);
      const segmentLength = snap(range(rng, 6, 40), 2);
      const pathLength = snap(controlPoints * segmentLength * range(rng, 0.8, 1.15), 2);
      const curvatureSum = snap(range(rng, 0.05, 3), 4);
      const width = snap(range(rng, 3, 12), 2);
      const slopeAvgDeg = snap(range(rng, 0, 12), 3);
      const tunnelCount = int(rng, 0, 3);
      const turnCount = int(rng, 1, 9);
      const minTurnRadius = snap(clamp(pathLength / Math.max(0.1, curvatureSum * 2), 2, 200), 2);
      return [controlPoints, pathLength, curvatureSum, width, slopeAvgDeg, tunnelCount, turnCount, minTurnRadius];
    }
  ),
  defineRecipe(
    "PG28",
    "Level Layout",
    "Environment",
    "build-time",
    "Generates grid dimensions, room/corridor counts, connectivity, dead ends and layout fill ratio.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2828);
      const gridWidth = int(rng, 12, 48);
      const gridHeight = int(rng, 12, 48);
      const rooms = int(rng, 6, Math.max(7, Math.floor((gridWidth * gridHeight) / 40)));
      const corridors = int(rng, rooms - 1, Math.max(rooms, Math.floor(rooms * 1.4)));
      const connectivity = snap(clamp(corridors / Math.max(1, rooms), 0, 2), 4);
      const deadEnds = int(rng, 0, Math.max(1, Math.floor(rooms * 0.3)));
      const fillRatio = snap(clamp((rooms * range(rng, 12, 30)) / (gridWidth * gridHeight), 0, 1), 4);
      const criticalPathLength = int(rng, rooms, rooms * 3);
      return [gridWidth, gridHeight, rooms, corridors, connectivity, deadEnds, fillRatio, criticalPathLength];
    }
  ),
  defineRecipe(
    "PG29",
    "Environmental Storytelling",
    "Environment",
    "cached",
    "Scores prop clusters, sightlines, decay, focal distance and narrative tension from a seeded noise field.",
    (seed) => {
      const rng = makeRng(seed ^ 0x2929);
      const propCount = int(rng, 8, 80);
      const clusterCount = int(rng, 1, Math.max(2, Math.floor(propCount / 5)));
      const sightlineScore = snap(range(rng, 0.2, 1), 4);
      const decayLevel = snap(range(rng, 0, 1), 4);
      const focalDistance = snap(range(rng, 2, 25), 2);
      const noiseSeed = int(rng, 0, 0x7fffffff);
      const tension = snap(
        clamp(fbm2(clusterCount * 0.7, propCount * 0.03, noiseSeed, 4, 2.0, 0.5) * sightlineScore + decayLevel * 0.35, 0, 1.5),
        4
      );
      const ambienceScore = snap(clamp((sightlineScore + tension) / 2, 0, 1), 4);
      return [propCount, clusterCount, sightlineScore, decayLevel, focalDistance, tension, ambienceScore];
    }
  ),
  defineRecipe(
    "PG30",
    "Collision & Navigation Geometry",
    "Environment",
    "build-time",
    "Produces collider counts, hull vertices, navmesh area/polygons, slope limits and agent dimensions.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3030);
      const colliderCount = int(rng, 10, 400);
      const hullVertices = int(rng, 8, 64);
      const navmeshArea = snap(range(rng, 20, 2000), 1);
      const navPolys = int(rng, 20, 1200);
      const maxSlopeDeg = snap(range(rng, 25, 50), 1);
      const cellSize = snap(range(rng, 0.1, 0.6), 3);
      const agentRadius = snap(range(rng, 0.2, 0.8), 3);
      const stepHeight = snap(range(rng, 0.15, 0.6), 3);
      const polyDensity = snap(navPolys / Math.max(1, navmeshArea), 4);
      return [colliderCount, hullVertices, navmeshArea, navPolys, maxSlopeDeg, cellSize, agentRadius, stepHeight, polyDensity];
    }
  ),

  /* ============================ LIGHTING PG31..PG40 ============================ */
  defineRecipe(
    "PG31",
    "Direct & Indirect Lighting",
    "Lighting",
    "runtime",
    "Balances key/fill/bounce intensities, color temperature, albedo-weighted irradiance and fill ratio.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3131);
      const keyIntensity = snap(range(rng, 1.5, 5), 3);
      const fillIntensity = snap(range(rng, 0.2, 1.2), 3);
      const bounceIntensity = snap(range(rng, 0.1, 0.8), 3);
      const colorTempK = Math.round(range(rng, 2700, 7500));
      const albedo = snap(range(rng, 0.15, 0.85), 3);
      const irradiance = snap((keyIntensity * 0.7 + fillIntensity * 0.2 + bounceIntensity * 0.1) * albedo, 4);
      const fillRatio = snap(fillIntensity / keyIntensity, 4);
      const bounceRatio = snap(bounceIntensity / keyIntensity, 4);
      return [keyIntensity, fillIntensity, bounceIntensity, colorTempK, albedo, irradiance, fillRatio, bounceRatio];
    }
  ),
  defineRecipe(
    "PG32",
    "Environment Lighting",
    "Lighting",
    "load-time",
    "Samples environment intensity, IBL rotation, PMREM cubemap size, mip levels, sky brightness and diffuse irradiance.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3232);
      const envIntensity = snap(range(rng, 0.3, 2.5), 3);
      const rotationRad = snap(range(rng, 0, TAU), 4);
      const pmremSize = 256 * 2 ** int(rng, 0, 3);
      const mipLevels = int(rng, 4, 10);
      const skyBrightness = snap(range(rng, 0.4, 3), 3);
      const diffuseIrradiance = snap(envIntensity * skyBrightness * 0.25, 4);
      const specularIntensity = snap(envIntensity * range(rng, 0.8, 1.4), 4);
      return [envIntensity, rotationRad, pmremSize, mipLevels, skyBrightness, diffuseIrradiance, specularIntensity];
    }
  ),
  defineRecipe(
    "PG33",
    "Shadow Rendering",
    "Lighting",
    "runtime",
    "Computes shadow map size, depth bias, normal bias, cascade count, penumbra and contact softness.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3333);
      const mapSize = 512 * 2 ** int(rng, 0, 3);
      const bias = -snap(range(rng, 0.0001, 0.0009), 5);
      const normalBias = snap(range(rng, 0.005, 0.05), 4);
      const cascadeCount = int(rng, 1, 4);
      const penumbra = snap(range(rng, 0, 1), 4);
      const softness = snap(clamp(range(rng, 0.2, 1) * penumbra + 0.1, 0, 1), 4);
      const maxShadowDistance = snap(range(rng, 30, 180), 1);
      const pcfRadius = snap(clamp(penumbra * range(rng, 1, 4), 0, 4), 3);
      return [mapSize, bias, normalBias, cascadeCount, penumbra, softness, maxShadowDistance, pcfRadius];
    }
  ),
  defineRecipe(
    "PG34",
    "Ambient Occlusion",
    "Lighting",
    "gpu",
    "Samples GTAO/SSAO radius, intensity, bias, sample count and center/crease occlusion response.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3434);
      const radius = snap(range(rng, 0.1, 2.5), 3);
      const intensity = snap(range(rng, 0.4, 3), 3);
      const bias = snap(range(rng, 0.001, 0.08), 4);
      const samples = int(rng, 6, 32);
      const centerOcclusion = snap(clamp(range(rng, 0.1, 0.9) * (samples / 32) ** 0.25, 0, 1), 4);
      const creaseOcclusion = snap(clamp(centerOcclusion * range(rng, 1.15, 1.5), 0, 1), 4);
      const thicknessHeuristic = snap(range(rng, 0.3, 1.5), 3);
      const falloffPower = snap(range(rng, 0.8, 2.2), 3);
      return [radius, intensity, bias, samples, centerOcclusion, creaseOcclusion, thicknessHeuristic, falloffPower];
    }
  ),
  defineRecipe(
    "PG35",
    "Atmospheric Sky",
    "Lighting",
    "runtime",
    "Derives Preetham-style sky parameters: turbidity, Rayleigh/Mie scattering, sun elevation/azimuth and air mass.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3535);
      const turbidity = snap(range(rng, 1, 12), 2);
      const rayleigh = snap(range(rng, 0.5, 4), 3);
      const mieCoefficient = snap(range(rng, 0.001, 0.02), 4);
      const mieDirectionalG = snap(range(rng, 0.6, 0.98), 3);
      const sunElevationDeg = snap(range(rng, 2, 75), 2);
      const sunAzimuthDeg = snap(range(rng, 0, 360), 2);
      const airMass = snap(1 / Math.max(0.05, Math.sin((sunElevationDeg * Math.PI) / 180)), 4);
      const horizonHaze = snap(clamp(turbidity / 12 + (1 - Math.sin((sunElevationDeg * Math.PI) / 180)) * 0.4, 0, 1.4), 4);
      return [turbidity, rayleigh, mieCoefficient, mieDirectionalG, sunElevationDeg, sunAzimuthDeg, airMass, horizonHaze];
    }
  ),
  defineRecipe(
    "PG36",
    "Fog & Volumetric Effects",
    "Lighting",
    "runtime",
    "Computes fog density, near/far range, anisotropy, scattering strength, optical depth and transmittance.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3636);
      const density = snap(range(rng, 0.002, 0.08), 5);
      const near = snap(range(rng, 1, 20), 2);
      const far = snap(near + range(rng, 30, 220), 2);
      const anisotropy = snap(range(rng, 0.1, 0.9), 3);
      const scattering = snap(range(rng, 0.2, 1.5), 3);
      const transmittanceAtFar = snap(Math.exp(-density * far), 5);
      const opticalDepth = snap(density * (far - near), 4);
      const godRaySamples = int(rng, 8, 48);
      return [density, near, far, anisotropy, scattering, transmittanceAtFar, opticalDepth, godRaySamples];
    }
  ),
  defineRecipe(
    "PG37",
    "Water & Reflections",
    "Lighting",
    "runtime",
    "Samples wave height/frequency/speed, refraction ratio, reflectivity, distortion and foam coverage for water.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3737);
      const waveHeight = snap(range(rng, 0.05, 0.8), 3);
      const waveFrequency = snap(range(rng, 0.2, 3), 3);
      const refractionRatio = snap(range(rng, 1.0, 1.333), 4);
      const reflectivity = snap(range(rng, 0.2, 0.95), 4);
      const distortion = snap(range(rng, 0.1, 1.2), 3);
      const foam = snap(clamp(waveHeight * waveFrequency * range(rng, 0.4, 0.9), 0, 1), 4);
      const waveSpeed = snap(range(rng, 0.4, 2.4), 3);
      const fresnelPower = snap(range(rng, 3, 5), 3);
      return [waveHeight, waveFrequency, refractionRatio, reflectivity, distortion, foam, waveSpeed, fresnelPower];
    }
  ),
  defineRecipe(
    "PG38",
    "Tone Mapping & Color Grading",
    "Lighting",
    "runtime",
    "Generates exposure, contrast, saturation, temperature, tint, vignette and a mapped mid-gray response.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3838);
      const exposure = snap(range(rng, 0.5, 2.5), 3);
      const contrast = snap(range(rng, 0.8, 1.4), 3);
      const saturation = snap(range(rng, 0.6, 1.5), 3);
      const temperature = snap(range(rng, -0.3, 0.3), 3);
      const tint = snap(range(rng, -0.2, 0.2), 3);
      const vignette = snap(range(rng, 0, 0.6), 3);
      const mappedMidGray = snap(1 / (1 + Math.exp(-1.2 * exposure * contrast)), 4);
      const shadowLift = snap(clamp(range(rng, 0, 0.12) + (1 - contrast) * 0.1, 0, 0.25), 4);
      return [exposure, contrast, saturation, temperature, tint, vignette, mappedMidGray, shadowLift];
    }
  ),
  defineRecipe(
    "PG39",
    "Bloom & Post-processing",
    "Lighting",
    "runtime",
    "Samples bloom threshold/strength/radius, blur mip levels, chromatic aberration, grain and bloom energy.",
    (seed) => {
      const rng = makeRng(seed ^ 0x3939);
      const threshold = snap(range(rng, 0.4, 0.95), 3);
      const strength = snap(range(rng, 0.1, 1.4), 3);
      const radius = snap(range(rng, 0.1, 0.9), 3);
      const mipBlurLevels = int(rng, 3, 8);
      const chromaticAberration = snap(range(rng, 0, 0.006), 5);
      const grain = snap(range(rng, 0, 0.08), 4);
      const bloomEnergy = snap(strength * (1 - threshold) * radius, 4);
      const smaaEdgeThreshold = snap(range(rng, 0.05, 0.2), 3);
      return [threshold, strength, radius, mipBlurLevels, chromaticAberration, grain, bloomEnergy, smaaEdgeThreshold];
    }
  ),
  defineRecipe(
    "PG40",
    "Camera & Visual Composition",
    "Lighting",
    "runtime",
    "Computes FOV, clip planes, focus distance, rule-of-thirds offset, lead room, DOF strength and aspect ratio.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4040);
      const fovDeg = snap(range(rng, 28, 75), 2);
      const near = snap(range(rng, 0.05, 0.5), 3);
      const far = snap(range(rng, 120, 1200), 1);
      const focusDistance = snap(range(rng, 2, 40), 2);
      const ruleOfThirds = snap(range(rng, -0.15, 0.15), 3);
      const leadRoom = snap(range(rng, 0, 0.25), 3);
      const dofStrength = snap(clamp(range(rng, 0.2, 1) * (fovDeg / 75), 0, 1), 4);
      const aspect = snap(range(rng, 1.2, 2.4), 3);
      const heightAtFocus = snap(2 * focusDistance * Math.tan((fovDeg * Math.PI) / 360), 4);
      return [fovDeg, near, far, focusDistance, ruleOfThirds, leadRoom, dofStrength, aspect, heightAtFocus];
    }
  ),

  /* ============================ ANIMATION PG41..PG50 ============================ */
  defineRecipe(
    "PG41",
    "Parametric Character Modeling",
    "Animation",
    "build-time",
    "Derives character height, shoulder width, head scale, limb proportions, limb lengths and silhouette score.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4141);
      const height = snap(range(rng, 1.2, 2.4), 3);
      const shoulderWidth = snap(height * range(rng, 0.2, 0.3), 3);
      const headScale = snap(height * range(rng, 0.11, 0.15), 3);
      const limbRatio = snap(range(rng, 0.42, 0.52), 3);
      const armLength = snap(height * limbRatio, 3);
      const legLength = snap(height * (1 - limbRatio) * 0.92, 3);
      const silhouetteScore = snap(clamp(range(rng, 0.55, 0.95) * (shoulderWidth / (0.25 * height)), 0.1, 1.2), 4);
      const torsoWidth = snap(shoulderWidth * range(rng, 0.6, 0.8), 3);
      return [height, shoulderWidth, headScale, limbRatio, armLength, legLength, silhouetteScore, torsoWidth];
    }
  ),
  defineRecipe(
    "PG42",
    "Skeleton & Rigging",
    "Animation",
    "build-time",
    "Generates bone count, hierarchy depth, average bone length, root offset, joint limits and bind-pose error.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4242);
      const boneCount = int(rng, 12, 48);
      const hierarchyDepth = int(rng, 3, 7);
      const avgBoneLength = snap(range(rng, 0.12, 0.4), 3);
      const rootOffset = snap(range(rng, 0.05, 0.3), 3);
      const jointLimitDeg = snap(range(rng, 35, 110), 1);
      const bindPoseError = snap(range(rng, 0.0001, 0.004), 5);
      const mirrorSymmetry = snap(range(rng, 0.94, 1), 4);
      const branchesPerJoint = snap(boneCount / Math.max(1, hierarchyDepth * 3), 3);
      return [boneCount, hierarchyDepth, avgBoneLength, rootOffset, jointLimitDeg, bindPoseError, mirrorSymmetry, branchesPerJoint];
    }
  ),
  defineRecipe(
    "PG43",
    "Skinning & Weighting",
    "Animation",
    "load-time",
    "Models per-vertex bone influences, max weight, weight variance, falloff, normalization error and heat diffusion.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4343);
      const influences = int(rng, 2, 4);
      const maxWeight = snap(range(rng, 0.45, 0.9), 4);
      const weightVariance = snap(range(rng, 0.01, 0.12), 4);
      const falloff = snap(range(rng, 1.2, 2.6), 3);
      const normalizeError = snap(range(rng, 0, 0.004), 5);
      const unweightedVertices = int(rng, 0, 18);
      const heatDiffusionIters = int(rng, 8, 40);
      const minWeight = snap(clamp(1 - maxWeight - range(rng, 0.02, 0.12), 0, 1), 4);
      return [influences, maxWeight, weightVariance, falloff, normalizeError, unweightedVertices, heatDiffusionIters, minWeight];
    }
  ),
  defineRecipe(
    "PG44",
    "Animation Clips",
    "Animation",
    "load-time",
    "Samples clip fps, duration, keyframe count, loop closure error, root motion, clip count and bone tracks.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4444);
      const fps = int(rng, 24, 60);
      const durationSec = snap(range(rng, 0.6, 4), 3);
      const keyframeCount = Math.max(2, Math.round(durationSec * fps * range(rng, 0.15, 0.5)));
      const loopClosureError = snap(range(rng, 0, 0.03), 5);
      const rootMotion = snap(range(rng, 0, 6), 3);
      const clipCount = int(rng, 3, 12);
      const boneTracks = int(rng, 8, 32);
      const frameCount = Math.round(durationSec * fps);
      return [fps, durationSec, keyframeCount, loopClosureError, rootMotion, clipCount, boneTracks, frameCount];
    }
  ),
  defineRecipe(
    "PG45",
    "Animation Blending",
    "Animation",
    "runtime",
    "Computes blend weights, crossfade duration, sync phase, layer count, normalized weight and blend acceleration.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4545);
      const blendFrom = snap(range(rng, 0, 1), 4);
      const blendTo = snap(clamp(blendFrom + range(rng, 0.1, 0.6), 0, 1), 4);
      const crossfadeSec = snap(range(rng, 0.08, 0.6), 3);
      const syncPhase = snap(range(rng, 0, 1), 4);
      const layerCount = int(rng, 1, 4);
      const normalizedWeight = snap(blendFrom + (blendTo - blendFrom) * syncPhase, 4);
      const blendAcceleration = snap((blendTo - blendFrom) / crossfadeSec, 4);
      const additiveWeight = snap(clamp(normalizedWeight - blendFrom, 0, 1), 4);
      return [blendFrom, blendTo, crossfadeSec, syncPhase, layerCount, normalizedWeight, blendAcceleration, additiveWeight];
    }
  ),
  defineRecipe(
    "PG46",
    "IK & Attachment",
    "Animation",
    "runtime",
    "Solves chain length, reach, target distance, reachability, iterations, residual error and pole angle for IK.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4646);
      const chainLength = int(rng, 2, 6);
      const totalReach = snap(range(rng, 0.6, 1.6), 3);
      const targetDistance = snap(totalReach * range(rng, 0.35, 1.25), 3);
      const reachable = targetDistance <= totalReach;
      const iterations = int(rng, 4, 24);
      const residualError = reachable ? snap(range(rng, 0.0001, 0.004), 5) : snap(targetDistance - totalReach, 4);
      const poleAngleRad = snap(range(rng, -Math.PI, Math.PI), 4);
      const stretch = snap(reachable ? 1 : targetDistance / totalReach, 4);
      const jointBendDeg = snap(range(rng, 10, 140), 1);
      return [chainLength, totalReach, targetDistance, reachable ? 1 : 0, iterations, residualError, poleAngleRad, stretch, jointBendDeg];
    }
  ),
  defineRecipe(
    "PG47",
    "Procedural Motion",
    "Animation",
    "runtime",
    "Samples damped sinusoidal motion: amplitude, frequency, phase, damping, gait cycle, sway and time probes.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4747);
      const amplitude = snap(range(rng, 0.02, 0.3), 3);
      const frequencyHz = snap(range(rng, 0.4, 3.5), 3);
      const phase = snap(range(rng, 0, TAU), 4);
      const damping = snap(range(rng, 0.05, 0.95), 3);
      const gaitCycle = snap(range(rng, 0.6, 1.3), 3);
      const sway = snap(range(rng, 0, 0.25), 3);
      const probes = [0, 0.17, 0.33, 0.5].map((t) =>
        snap(amplitude * Math.sin(TAU * frequencyHz * t + phase) * Math.exp(-damping * t), 5)
      );
      const swayProbes = [0, 0.25].map((t) => snap(sway * Math.sin(TAU * 0.5 * t * gaitCycle), 5));
      return [amplitude, frequencyHz, phase, damping, gaitCycle, sway, ...probes, ...swayProbes];
    }
  ),
  defineRecipe(
    "PG48",
    "Particle Effects",
    "Animation",
    "runtime",
    "Derives particle count, lifetime, launch velocity, spread, gravity, size, drag and ballistic peak height.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4848);
      const count = int(rng, 50, 4000);
      const lifetimeSec = snap(range(rng, 0.25, 6), 3);
      const velocity = snap(range(rng, 0.5, 14), 3);
      const spreadRad = snap(range(rng, 0.05, Math.PI), 3);
      const gravity = snap(range(rng, -1.5, 9.8), 3);
      const size = snap(range(rng, 0.01, 0.5), 4);
      const drag = snap(range(rng, 0.01, 0.4), 3);
      const peakHeight = snap(gravity > 0 ? (velocity * velocity) / (2 * gravity) : velocity * lifetimeSec * 0.5, 3);
      const spawnRate = snap(count / lifetimeSec, 1);
      return [count, lifetimeSec, velocity, spreadRad, gravity, size, drag, peakHeight, spawnRate];
    }
  ),
  defineRecipe(
    "PG49",
    "Dynamic Weather",
    "Animation",
    "runtime",
    "Generates precipitation, wind speed/direction vector, humidity, cloud cover and lightning rate for weather states.",
    (seed) => {
      const rng = makeRng(seed ^ 0x4949);
      const precipitation = snap(range(rng, 0, 1), 4);
      const windSpeed = snap(range(rng, 0.2, 18), 2);
      const windDirRad = snap(range(rng, 0, TAU), 4);
      const humidity = snap(range(rng, 0.2, 1), 4);
      const cloudCover = snap(clamp(humidity * range(rng, 0.7, 1.15), 0, 1), 4);
      const lightningRate = snap(precipitation > 0.6 ? range(rng, 0.01, 0.15) : 0, 4);
      const windVectorX = snap(Math.cos(windDirRad) * windSpeed, 3);
      const windVectorZ = snap(Math.sin(windDirRad) * windSpeed, 3);
      const fogDensityBoost = snap(clamp(precipitation * humidity * range(rng, 0.4, 0.9), 0, 1), 4);
      return [precipitation, windSpeed, windDirRad, humidity, cloudCover, lightningRate, windVectorX, windVectorZ, fogDensityBoost];
    }
  ),
  defineRecipe(
    "PG50",
    "Interaction Feedback VFX",
    "Animation",
    "runtime",
    "Samples hit-flash intensity, impulse, camera shake amplitude/decay, ring radius, cooldown and ring expansion.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5050);
      const flashIntensity = snap(range(rng, 1.2, 6), 3);
      const impulse = snap(range(rng, 0.4, 9), 3);
      const shakeAmplitude = snap(range(rng, 0.02, 0.35), 4);
      const shakeDecay = snap(range(rng, 2, 14), 2);
      const ringRadius = snap(range(rng, 0.3, 3.5), 3);
      const cooldownSec = snap(range(rng, 0.08, 0.9), 3);
      const ringExpansionRate = snap(ringRadius / cooldownSec, 3);
      const hitStopSec = snap(range(rng, 0.02, 0.12), 3);
      return [flashIntensity, impulse, shakeAmplitude, shakeDecay, ringRadius, cooldownSec, ringExpansionRate, hitStopSec];
    }
  ),

  /* ============================ PRODUCTION PG51..PG60 ============================ */
  defineRecipe(
    "PG51",
    "Instancing & Batching",
    "Production",
    "runtime",
    "Samples instance count, batch capacity, batch/draw-call counts, savings ratio and GPU matrix memory.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5151);
      const instances = int(rng, 64, 20000);
      const batchCapacity = 64 * 2 ** int(rng, 0, 4);
      const batchCount = Math.ceil(instances / batchCapacity);
      const drawCallsWithout = instances;
      const drawCallsWith = batchCount;
      const savedPct = snap(1 - drawCallsWith / drawCallsWithout, 4);
      const matrixStrideBytes = 16 * 4;
      const gpuMemoryKB = snap((instances * matrixStrideBytes) / 1024, 2);
      const instanceColorBytes = instances * 4;
      return [instances, batchCount, drawCallsWithout, drawCallsWith, savedPct, matrixStrideBytes, gpuMemoryKB, instanceColorBytes];
    }
  ),
  defineRecipe(
    "PG52",
    "Level of Detail",
    "Production",
    "runtime",
    "Computes LOD level count, base triangles, switch distances, decimation ratio, screen error and impostor distance.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5252);
      const lodLevels = int(rng, 2, 5);
      const baseTriangles = int(rng, 4000, 80000);
      const firstSwitchDistance = snap(range(rng, 8, 28), 2);
      const ratio = snap(range(rng, 0.35, 0.6), 3);
      // Always return five fixed distance slots; entries at index >= lodLevels - 1
      // are simply beyond the last active switch threshold.
      const distances: number[] = [];
      for (let i = 0; i < 5; i++) {
        distances.push(snap(firstSwitchDistance * (1 + i) ** 1.35, 2));
      }
      const lodTriangles = Math.max(8, Math.round(baseTriangles * ratio ** (lodLevels - 1)));
      const triangleRatioFinal = snap(lodTriangles / baseTriangles, 5);
      const screenErrorPx = snap(range(rng, 0.5, 4), 3);
      const impostorDistance = snap(distances[lodLevels - 1] * range(rng, 1.2, 1.8), 2);
      return [lodLevels, baseTriangles, firstSwitchDistance, ratio, lodTriangles, triangleRatioFinal, screenErrorPx, impostorDistance, ...distances];
    }
  ),
  defineRecipe(
    "PG53",
    "Culling & Spatial Queries",
    "Production",
    "runtime",
    "Samples frustum tests/culls, BVH depth, ray queries/hits, box overlap checks and average query latency.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5353);
      const frustumTests = int(rng, 200, 4000);
      const frustumCulled = int(rng, Math.floor(frustumTests * 0.3), Math.floor(frustumTests * 0.8));
      const bvhDepth = int(rng, 6, 18);
      const rayQueries = int(rng, 100, 2000);
      const rayHits = int(rng, Math.floor(rayQueries * 0.2), Math.floor(rayQueries * 0.9));
      const boxOverlapChecks = int(rng, 500, 8000);
      const avgQueryUs = snap(range(rng, 0.5, 12), 3);
      const cullRate = snap(frustumCulled / frustumTests, 4);
      const hitRate = snap(rayHits / rayQueries, 4);
      return [frustumTests, frustumCulled, cullRate, bvhDepth, rayQueries, rayHits, hitRate, boxOverlapChecks, avgQueryUs];
    }
  ),
  defineRecipe(
    "PG54",
    "Texture Compression",
    "Production",
    "cached",
    "Calculates KTX2/Basis dimensions, mip count, bits-per-pixel, raw/compressed memory, ratio and transcode time.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5454);
      const width = 256 * 2 ** int(rng, 0, 4);
      const height = 256 * 2 ** int(rng, 0, 4);
      const mipCount = Math.floor(Math.log2(Math.max(width, height))) + 1;
      const blockRates = [0.5, 1, 2, 4];
      const bppKtx2 = blockRates[int(rng, 0, 3)];
      const rawBytes = width * height * 4;
      const compressedBytes = Math.max(1, Math.round(((width * height * bppKtx2) / 8) * (4 / 3)));
      const vramKB = snap(compressedBytes / 1024, 2);
      const rawMB = snap(rawBytes / (1024 * 1024), 3);
      const ratio = snap(rawBytes / compressedBytes, 3);
      const transcodeMs = snap(range(rng, 2, 140), 2);
      return [width, height, mipCount, bppKtx2, rawMB, vramKB, ratio, transcodeMs];
    }
  ),
  defineRecipe(
    "PG55",
    "Asset Caching",
    "Production",
    "cached",
    "Models build-cache entries, hits/misses, hit rate, cache size, evictions and build time saved.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5555);
      const entries = int(rng, 100, 5000);
      const hits = int(rng, Math.floor(entries * 0.5), Math.floor(entries * 0.98));
      const hitRate = snap(hits / entries, 4);
      const avgEntryKB = snap(range(rng, 8, 512), 2);
      const cacheSizeMB = snap((entries * avgEntryKB) / 1024, 3);
      const evictions = int(rng, 0, Math.floor(entries * 0.2));
      const buildTimeSavedSec = snap(entries * range(rng, 0.002, 0.01), 2);
      const misses = entries - hits;
      const restoredFromCache = hits;
      return [entries, hits, misses, hitRate, cacheSizeMB, evictions, buildTimeSavedSec, restoredFromCache];
    }
  ),
  defineRecipe(
    "PG56",
    "Deterministic Generation",
    "Production",
    "build-time",
    "Verifies seed-stream repeatability by generating two independent streams, computing checksum and drift.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5656);
      const streamCount = int(rng, 1, 8);
      const lockfileEntries = int(rng, 40, 4000);
      const repeatRuns = int(rng, 2, 6);
      const streamSeed = seed ^ 0x561;
      const sampleStream = (s: number): string => {
        const g = makeRng(s);
        const out: number[] = [];
        for (let i = 0; i < 16; i++) out.push(snap(g(), 6));
        return out.join(",");
      };
      const streamA = sampleStream(streamSeed);
      const streamB = sampleStream(streamSeed);
      const drift = streamA === streamB ? 0 : 1;
      const checksum = parseInt(fnv1a64(streamA).slice(0, 8), 16);
      const repeatability = snap(1 - drift, 4);
      const streamLength = lockfileEntries * streamCount;
      return [streamCount, lockfileEntries, repeatRuns, checksum, drift, repeatability, streamLength];
    }
  ),
  defineRecipe(
    "PG57",
    "Multi-view Asset Review",
    "Production",
    "cached",
    "Samples review view count, coverage, silhouette IoU, defect count, view angle step and composite review score.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5757);
      const views = int(rng, 4, 12);
      const coverage = snap(range(rng, 0.78, 0.99), 4);
      const silhouetteIoU = snap(range(rng, 0.72, 0.99), 4);
      const defectCount = int(rng, 0, 6);
      const viewAngleStepDeg = snap(360 / views, 3);
      const score = snap(clamp((0.5 * silhouetteIoU + 0.3 * coverage + 0.2 * (1 - defectCount / 6)) * 100, 0, 100), 2);
      const elevationStepDeg = snap(range(rng, 15, 45), 1);
      return [views, coverage, silhouetteIoU, defectCount, viewAngleStepDeg, score, elevationStepDeg];
    }
  ),
  defineRecipe(
    "PG58",
    "Runtime Visual Capture",
    "Production",
    "runtime",
    "Models Playwright capture viewport, frame count/interval, capture duration, digest bits, frame size and total output.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5858);
      const widths = [640, 960, 1280, 1600];
      const heights = [360, 540, 720, 900];
      const width = widths[int(rng, 0, 3)];
      const height = heights[int(rng, 0, 3)];
      const framesCaptured = int(rng, 1, 240);
      const frameIntervalMs = snap(range(rng, 16.7, 200), 2);
      const captureMs = snap(framesCaptured * frameIntervalMs * range(rng, 0.2, 0.6), 2);
      const hashBits = 256;
      const avgFrameKB = snap(((width * height * 3) / 1024) * range(rng, 0.25, 0.55), 2);
      const totalMB = snap((avgFrameKB * framesCaptured) / 1024, 3);
      const dpr = snap(range(rng, 1, 2), 2);
      return [width, height, framesCaptured, frameIntervalMs, captureMs, hashBits, avgFrameKB, totalMB, dpr];
    }
  ),
  defineRecipe(
    "PG59",
    "Visual Regression",
    "Production",
    "cached",
    "Samples pixel diff, threshold, pass verdict, FLIP-style error, SSIM, mean abs delta and changed-pixel area.",
    (seed) => {
      const rng = makeRng(seed ^ 0x5959);
      const pixelDiff = snap(range(rng, 0, 0.08), 5);
      const threshold = snap(range(rng, 0.02, 0.05), 4);
      const verdict = pixelDiff <= threshold ? 1 : 0;
      const flipError = snap(Math.sqrt(pixelDiff) * range(rng, 0.8, 1.2), 5);
      const ssim = snap(clamp(1 - pixelDiff * range(rng, 3, 6), 0, 1), 5);
      const meanAbsDelta = snap(pixelDiff * 255, 3);
      const changedPixels = Math.round(pixelDiff * 1920 * 1080);
      const boundingBoxArea = Math.round(changedPixels * range(rng, 1.1, 2.5));
      const edgeDelta = snap(range(rng, 0, 0.04), 5);
      return [pixelDiff, threshold, verdict, flipError, ssim, meanAbsDelta, changedPixels, boundingBoxArea, edgeDelta];
    }
  ),
  defineRecipe(
    "PG60",
    "GPU Performance Profiling",
    "Production",
    "runtime",
    "Samples draw calls, triangles, frame time, fps, GPU memory, shader switches, probe count and CPU/GPU split.",
    (seed) => {
      const rng = makeRng(seed ^ 0x6060);
      const drawCalls = int(rng, 20, 900);
      const triangles = int(rng, 50000, 2500000);
      const frameTimeMs = snap(range(rng, 4, 33.4), 2);
      const fps = snap(1000 / frameTimeMs, 2);
      const gpuMemMB = snap(range(rng, 40, 512), 1);
      const shaderSwitches = int(rng, 2, 60);
      const probeSamples = int(rng, 30, 600);
      const cpuTimeMs = snap(frameTimeMs * range(rng, 0.15, 0.45), 2);
      const gpuTimeMs = snap(frameTimeMs - cpuTimeMs, 2);
      const trianglesPerDraw = Math.round(triangles / drawCalls);
      return [drawCalls, triangles, frameTimeMs, fps, gpuMemMB, shaderSwitches, probeSamples, cpuTimeMs, gpuTimeMs, trianglesPerDraw];
    }
  )
];

const RECIPE_BY_ID: ReadonlyMap<string, RecipeDefinition> = new Map(
  RECIPE_CATALOG.map((recipe) => [recipe.id, recipe] as const)
);

export function evaluateRecipe(recipe: RecipeDefinition, seed: number): RecipeEvaluation {
  const samples = recipe.compute(seed);
  const canonical = `${recipe.id}|${samples.map(formatSample).join(",")}`;
  return {
    id: recipe.id,
    hash: fnv1a64(canonical),
    samples
  };
}

export function getRecipe(id: string): RecipeDefinition | undefined {
  return RECIPE_BY_ID.get(id);
}

export function listRecipesByGroup(group: RecipeGroup): RecipeDefinition[] {
  return RECIPE_CATALOG.filter((recipe) => recipe.group === group);
}

/**
 * Stable 16-hex catalog digest over descriptor metadata and deterministic probe
 * evaluations at fixed seeds. Any change to a recipe's structure or outputs
 * changes the digest.
 */
function computeCatalogHash(): string {
  const probeSeeds = [0, 1, 42, 1337];
  const parts: string[] = [];
  for (const recipe of RECIPE_CATALOG) {
    parts.push(
      `${recipe.id}:${recipe.name}:${recipe.group}:${recipe.timing}:${recipe.description}:${recipe.provenance}`
    );
    for (const probe of probeSeeds) {
      parts.push(evaluateRecipe(recipe, probe).hash);
    }
  }
  return fnv1a64(parts.join("|"));
}

export const CATALOG_HASH: string = computeCatalogHash();
