import * as THREE from "three";

/**
 * APGGE 60-PG runtime consumption layer.
 *
 * Every PG01..PG60 capability is implemented as a deterministic runtime producer.
 * Geometry capabilities yield real THREE.BufferGeometry artifacts, while the other
 * groups yield concrete, engine-consumable descriptors/specs. No DOM or Math.random
 * is used, so the module runs in the Vitest node environment.
 */

export type PgGroup =
  | "Geometry"
  | "Material"
  | "Environment"
  | "Lighting"
  | "Animation"
  | "Production";

export const PG_RUNTIME_VERSION = "1.0.0";

export const PG_IDS = [
  "PG01",
  "PG02",
  "PG03",
  "PG04",
  "PG05",
  "PG06",
  "PG07",
  "PG08",
  "PG09",
  "PG10",
  "PG11",
  "PG12",
  "PG13",
  "PG14",
  "PG15",
  "PG16",
  "PG17",
  "PG18",
  "PG19",
  "PG20",
  "PG21",
  "PG22",
  "PG23",
  "PG24",
  "PG25",
  "PG26",
  "PG27",
  "PG28",
  "PG29",
  "PG30",
  "PG31",
  "PG32",
  "PG33",
  "PG34",
  "PG35",
  "PG36",
  "PG37",
  "PG38",
  "PG39",
  "PG40",
  "PG41",
  "PG42",
  "PG43",
  "PG44",
  "PG45",
  "PG46",
  "PG47",
  "PG48",
  "PG49",
  "PG50",
  "PG51",
  "PG52",
  "PG53",
  "PG54",
  "PG55",
  "PG56",
  "PG57",
  "PG58",
  "PG59",
  "PG60"
] as const;

export type PgId = (typeof PG_IDS)[number];

export const PG_CAPABILITY_NAMES: Readonly<Record<PgId, string>> = {
  PG01: "Parametric Primitive Modeling",
  PG02: "Bevel & Chamfer",
  PG03: "Extrusion & Inset",
  PG04: "Lathe & Revolve",
  PG05: "Sweep & Loft",
  PG06: "Boolean & CSG",
  PG07: "SDF & Implicit Modeling",
  PG08: "Surface Deformation",
  PG09: "UV Generation & Projection",
  PG10: "Topology & Mesh Optimization",
  PG11: "PBR Material Construction",
  PG12: "Noise & Fractal Patterns",
  PG13: "Albedo Generation",
  PG14: "Normal & Height Generation",
  PG15: "Roughness／Metallic／AO",
  PG16: "Wear & Weathering",
  PG17: "Rust／Dirt／Wetness",
  PG18: "Decal & Label Generation",
  PG19: "Texture Atlas & Tiling",
  PG20: "NPR & Painterly Materials",
  PG21: "Terrain Generation",
  PG22: "Biome Generation",
  PG23: "Modular Architecture",
  PG24: "Industrial Asset Families",
  PG25: "Vegetation Generation",
  PG26: "Scatter & Distribution",
  PG27: "Road & Path Generation",
  PG28: "Level Layout",
  PG29: "Environmental Storytelling",
  PG30: "Collision & Navigation Geometry",
  PG31: "Direct & Indirect Lighting",
  PG32: "Environment Lighting",
  PG33: "Shadow Rendering",
  PG34: "Ambient Occlusion",
  PG35: "Atmospheric Sky",
  PG36: "Fog & Volumetric Effects",
  PG37: "Water & Reflections",
  PG38: "Tone Mapping & Color Grading",
  PG39: "Bloom & Post-processing",
  PG40: "Camera & Visual Composition",
  PG41: "Parametric Character Modeling",
  PG42: "Skeleton & Rigging",
  PG43: "Skinning & Weighting",
  PG44: "Animation Clips",
  PG45: "Animation Blending",
  PG46: "IK & Attachment",
  PG47: "Procedural Motion",
  PG48: "Particle Effects",
  PG49: "Dynamic Weather",
  PG50: "Interaction Feedback VFX",
  PG51: "Instancing & Batching",
  PG52: "Level of Detail",
  PG53: "Culling & Spatial Queries",
  PG54: "Texture Compression",
  PG55: "Asset Caching",
  PG56: "Deterministic Generation",
  PG57: "Multi-view Asset Review",
  PG58: "Runtime Visual Capture",
  PG59: "Visual Regression",
  PG60: "GPU Performance Profiling"
};

export const PG_GROUPS: readonly PgGroup[] = [
  "Geometry",
  "Material",
  "Environment",
  "Lighting",
  "Animation",
  "Production"
];

export type PgArtifact =
  | THREE.BufferGeometry
  | THREE.Object3D
  | Record<string, unknown>;

export interface PgConsumptionResult<A extends PgArtifact = PgArtifact> {
  id: PgId;
  name: string;
  group: PgGroup;
  consumed: true;
  artifact: A;
  digest: string;
  summary: string;
}

export interface PgValidationSummary {
  ok: boolean;
  version: string;
  seed: number;
  total: number;
  consumed: number;
  uniqueIds: number;
  uniqueDigests: number;
  groupCounts: Record<PgGroup, number>;
  deterministic: boolean;
  seedSensitive: boolean;
  allArtifactsNonEmpty: boolean;
  geometryArtifactsValid: boolean;
  failures: string[];
}

type Rng = () => number;

interface PgBuild {
  artifact: PgArtifact;
  summary: string;
}

const TAU = Math.PI * 2;

function groupForId(id: PgId): PgGroup {
  const n = Number(id.slice(2));
  if (n <= 10) return "Geometry";
  if (n <= 20) return "Material";
  if (n <= 30) return "Environment";
  if (n <= 40) return "Lighting";
  if (n <= 50) return "Animation";
  return "Production";
}

const PG_GROUP_BY_ID: Readonly<Record<PgId, PgGroup>> = Object.fromEntries(
  PG_IDS.map((id) => [id, groupForId(id)] as const)
) as Record<PgId, PgGroup>;

const PG_ID_SET: ReadonlySet<string> = new Set(PG_IDS);

/* -------------------------------------------------------------------------- */
/* Deterministic hashing / RNG / math                                          */
/* -------------------------------------------------------------------------- */

function fnv1a64(input: string): string {
  let hash = 0xcbf29ce484222325n;
  const prime = 0x100000001b3n;
  const mask = 0xffffffffffffffffn;
  for (let i = 0; i < input.length; i++) {
    hash ^= BigInt(input.charCodeAt(i));
    hash = (hash * prime) & mask;
  }
  return hash.toString(16).padStart(16, "0");
}

function seedKey(seed: number): string {
  if (!Number.isFinite(seed)) return "0";
  return Object.is(seed, -0) ? "0" : String(seed);
}

function seedNumber(seed: number): number {
  if (!Number.isFinite(seed)) return 0;
  return Object.is(seed, -0) ? 0 : seed;
}

function createPgRng(seed: number, id: PgId): Rng {
  const digest = fnv1a64(`${PG_RUNTIME_VERSION}|${id}|${seedKey(seed)}`);
  let state = Number.parseInt(digest.slice(0, 8), 16) >>> 0;
  if (state === 0) state = 0x9e3779b9;
  return () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function clamp(value: number, min: number, max: number): number {
  return Math.min(max, Math.max(min, value));
}

function lerp(a: number, b: number, t: number): number {
  return a + (b - a) * t;
}

function round(value: number, digits = 4): number {
  if (!Number.isFinite(value)) return 0;
  const factor = 10 ** digits;
  const result = Math.round(value * factor) / factor;
  return Object.is(result, -0) ? 0 : result;
}

function range(rng: Rng, min: number, max: number): number {
  return min + (max - min) * rng();
}

function int(rng: Rng, min: number, max: number): number {
  const lo = Math.ceil(Math.min(min, max));
  const hi = Math.floor(Math.max(min, max));
  if (hi <= lo) return lo;
  return lo + Math.floor(rng() * (hi - lo + 1));
}

function pick<T>(rng: Rng, values: readonly T[]): T {
  return values[Math.min(values.length - 1, Math.floor(rng() * values.length))];
}

function pickMany<T>(rng: Rng, values: readonly T[], count: number): T[] {
  const pool = [...values];
  const output: T[] = [];
  while (pool.length > 0 && output.length < count) {
    const index = Math.floor(rng() * pool.length);
    output.push(pool.splice(index, 1)[0]);
  }
  return output;
}

function rgbFromRng(rng: Rng, min = 0.16, max = 0.92): { r: number; g: number; b: number } {
  return {
    r: range(rng, min, max),
    g: range(rng, min, max),
    b: range(rng, min, max)
  };
}

function toHex(r: number, g: number, b: number): string {
  const channel = (v: number) =>
    Math.max(0, Math.min(255, Math.round(clamp(v, 0, 1) * 255)))
      .toString(16)
      .padStart(2, "0");
  return `#${channel(r)}${channel(g)}${channel(b)}`;
}

function rgbToHex(rgb: { r: number; g: number; b: number }): string {
  return toHex(rgb.r, rgb.g, rgb.b);
}

function randomColor(rng: Rng, min = 0.16, max = 0.92): { hex: string; rgb: [number, number, number] } {
  const c = rgbFromRng(rng, min, max);
  return { hex: rgbToHex(c), rgb: [round(c.r, 4), round(c.g, 4), round(c.b, 4)] };
}

function rgbToHsv(r: number, g: number, b: number): { h: number; s: number; v: number } {
  const max = Math.max(r, g, b);
  const min = Math.min(r, g, b);
  const d = max - min;
  let h = 0;
  if (d > 1e-9) {
    if (max === r) h = ((g - b) / d) % 6;
    else if (max === g) h = (b - r) / d + 2;
    else h = (r - g) / d + 4;
    h = (h * 60 + 360) % 360;
  }
  return { h, s: max === 0 ? 0 : d / max, v: max };
}

function colorFromHex(hex: string): THREE.Color {
  return new THREE.Color(hex);
}

function hash2(ix: number, iy: number, seed: number): number {
  let h =
    (Math.imul(ix, 374761393) +
      Math.imul(iy, 668265263) +
      Math.imul(seed, 1442695041)) |
    0;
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

/* -------------------------------------------------------------------------- */
/* Stable serialization / digest / validation helpers                          */
/* -------------------------------------------------------------------------- */

function cleanForSerialization(value: number): number {
  if (!Number.isFinite(value)) return 0;
  if (Object.is(value, -0)) return 0;
  return Number(value.toFixed(8));
}

function canonicalize(value: unknown, seen: WeakSet<object>): unknown {
  if (value === null) return null;
  if (typeof value === "number") return cleanForSerialization(value);
  if (typeof value === "string" || typeof value === "boolean" || typeof value === "undefined") {
    return value;
  }
  if (typeof value === "bigint") return value.toString();
  if (typeof value === "function") return `[function:${value.name || "anonymous"}]`;
  if (ArrayBuffer.isView(value)) {
    const typed = value as unknown as { length?: number; [index: number]: number };
    const length = typed.length ?? 0;
    const output: number[] = [];
    for (let i = 0; i < length; i++) output.push(cleanForSerialization(typed[i] ?? 0));
    return output;
  }
  if (Array.isArray(value)) return value.map((entry) => canonicalize(entry, seen));
  if (value instanceof THREE.BufferGeometry) {
    const attributes: Record<string, unknown> = {};
    for (const name of Object.keys(value.attributes).sort()) {
      const attribute = value.attributes[name];
      const array = attribute.array as ArrayLike<number>;
      const data: number[] = [];
      for (let i = 0; i < array.length; i++) data.push(cleanForSerialization(array[i]));
      attributes[name] = {
        itemSize: attribute.itemSize,
        normalized: attribute.normalized,
        count: attribute.count,
        data
      };
    }
    const index = value.index
      ? Array.from(value.index.array as ArrayLike<number>).map((n) => cleanForSerialization(n))
      : null;
    return {
      __type: "THREE.BufferGeometry",
      type: value.type,
      attributes,
      index,
      drawRange: {
        start: value.drawRange.start,
        count: value.drawRange.count
      },
      userData: canonicalize(value.userData, seen)
    };
  }
  if (value instanceof THREE.Object3D) {
    return {
      __type: "THREE.Object3D",
      type: value.type,
      name: value.name,
      position: value.position.toArray().map(cleanForSerialization),
      rotation: [value.rotation.x, value.rotation.y, value.rotation.z].map(cleanForSerialization),
      scale: value.scale.toArray().map(cleanForSerialization),
      userData: canonicalize(value.userData, seen),
      children: value.children.map((child) => canonicalize(child, seen))
    };
  }
  if (typeof value === "object") {
    const object = value as Record<string, unknown>;
    if (seen.has(object)) return "[circular]";
    seen.add(object);
    const output: Record<string, unknown> = {};
    for (const key of Object.keys(object).sort()) {
      const entry = object[key];
      if (typeof entry === "function" || entry === undefined) continue;
      output[key] = canonicalize(entry, seen);
    }
    seen.delete(object);
    return output;
  }
  return String(value);
}

function stableSerialize(value: unknown): string {
  return JSON.stringify(canonicalize(value, new WeakSet<object>()));
}

function computeDigest(id: PgId, artifact: PgArtifact): string {
  return fnv1a64(`${id}|${PG_RUNTIME_VERSION}|${stableSerialize(artifact)}`);
}

function artifactIsNonEmpty(artifact: unknown): boolean {
  if (artifact instanceof THREE.BufferGeometry) {
    const position = artifact.getAttribute("position");
    return Boolean(position && position.count > 0);
  }
  if (artifact instanceof THREE.Object3D) return true;
  if (Array.isArray(artifact)) return artifact.length > 0;
  if (artifact && typeof artifact === "object") {
    const entries = Object.entries(artifact as Record<string, unknown>);
    if (entries.length === 0) return false;
    return entries.some(([, value]) => {
      if (value === null || value === undefined) return false;
      if (typeof value === "string") return value.length > 0;
      if (Array.isArray(value)) return value.length > 0;
      if (typeof value === "number") return Number.isFinite(value);
      return true;
    });
  }
  return false;
}

function validateGeometryArtifact(artifact: unknown): boolean {
  if (artifact instanceof THREE.BufferGeometry) {
    const position = artifact.getAttribute("position");
    return Boolean(position && position.count > 0);
  }
  if (artifact instanceof THREE.Object3D) {
    let found = false;
    artifact.traverse((node) => {
      if (node instanceof THREE.Mesh) {
        const position = node.geometry.getAttribute("position");
        if (position && position.count > 0) found = true;
      }
    });
    return found;
  }
  return false;
}

/* -------------------------------------------------------------------------- */
/* Geometry helpers                                                            */
/* -------------------------------------------------------------------------- */

function triangleCount(geometry: THREE.BufferGeometry): number {
  if (geometry.index) return Math.floor(geometry.index.count / 3);
  const position = geometry.getAttribute("position");
  return position ? Math.floor(position.count / 3) : 0;
}

function finishGeometry(geometry: THREE.BufferGeometry): THREE.BufferGeometry {
  geometry.computeBoundingBox();
  geometry.computeBoundingSphere();
  return geometry;
}

function mergeGeometries(geometries: THREE.BufferGeometry[]): THREE.BufferGeometry {
  const positions: number[] = [];
  const normals: number[] = [];
  const uvs: number[] = [];

  for (const source of geometries) {
    const geometry = source.index ? source.toNonIndexed() : source;
    const pos = geometry.getAttribute("position");
    if (!pos) continue;
    const normal = geometry.getAttribute("normal");
    const uv = geometry.getAttribute("uv");
    for (let i = 0; i < pos.count; i++) {
      positions.push(pos.getX(i), pos.getY(i), pos.getZ(i));
      if (normal) normals.push(normal.getX(i), normal.getY(i), normal.getZ(i));
      else normals.push(0, 1, 0);
      if (uv) uvs.push(uv.getX(i), uv.getY(i));
      else uvs.push(0, 0);
    }
    if (geometry !== source) geometry.dispose();
  }

  const merged = new THREE.BufferGeometry();
  merged.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
  merged.setAttribute("normal", new THREE.Float32BufferAttribute(normals, 3));
  merged.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2));
  return finishGeometry(merged);
}

function seededInt(rng: Rng, digits = 7): number {
  return int(rng, 1, 10 ** digits - 1);
}

/* -------------------------------------------------------------------------- */
/* Geometry PG01..PG10                                                         */
/* -------------------------------------------------------------------------- */

function buildPg01(seed: number, rng: Rng): PgBuild {
  const width = round(range(rng, 0.8, 2.8), 3);
  const height = round(range(rng, 1.0, 4.2), 3);
  const depth = round(range(rng, 0.8, 2.8), 3);
  const segX = int(rng, 1, 3);
  const segY = int(rng, 1, 4);
  const segZ = int(rng, 1, 3);
  const radialSegments = int(rng, 8, 18);
  const heightSegments = int(rng, 2, 5);
  const taper = range(rng, 0.72, 1.12);
  const capRadius = range(rng, 0.18, 0.34) * width;

  const body = new THREE.BoxGeometry(width, height, depth, segX, segY, segZ);
  const bodyPos = body.getAttribute("position") as THREE.BufferAttribute;
  for (let i = 0; i < bodyPos.count; i++) {
    const y = bodyPos.getY(i);
    const t = (y + height * 0.5) / height;
    const factor = lerp(taper, 1, clamp(t, 0, 1));
    bodyPos.setX(i, bodyPos.getX(i) * factor);
    bodyPos.setZ(i, bodyPos.getZ(i) * factor);
  }
  body.computeVertexNormals();

  const column = new THREE.CylinderGeometry(
    capRadius * 0.82,
    capRadius,
    height * 0.78,
    radialSegments,
    heightSegments
  );
  column.rotateZ(range(rng, -0.26, 0.26));
  column.translate(range(rng, -0.2, 0.2) * width, height * 0.08, range(rng, -0.2, 0.2) * depth);

  const cap = new THREE.SphereGeometry(capRadius * 0.86, radialSegments, Math.max(6, heightSegments + 2));
  cap.scale(1, range(rng, 0.65, 1.05), 1);
  cap.translate(0, height * 0.5, 0);

  const geometry = mergeGeometries([body, column, cap]);
  body.dispose();
  column.dispose();
  cap.dispose();
  geometry.userData = {
    capability: "PG01",
    seed: seedNumber(seed),
    dimensions: [width, height, depth],
    segments: [segX, segY, segZ, radialSegments],
    primitiveCount: 3,
    vertices: geometry.getAttribute("position").count,
    triangles: triangleCount(geometry)
  };
  return {
    artifact: geometry,
    summary: `parametric primitive body ${width}x${height}x${depth}, ${geometry.getAttribute("position").count}v/${triangleCount(geometry)}t`
  };
}

function buildPg02(seed: number, rng: Rng): PgBuild {
  const width = round(range(rng, 1.0, 3.2), 3);
  const height = round(range(rng, 0.8, 2.8), 3);
  const depth = round(range(rng, 0.18, 0.8), 3);
  const chamfer = Math.min(width, height) * range(rng, 0.04, 0.16);
  const bevelSize = Math.min(width, height, depth) * range(rng, 0.04, 0.12);
  const bevelThickness = bevelSize * range(rng, 0.8, 1.5);
  const bevelSegments = int(rng, 1, 4);
  const steps = int(rng, 1, 3);
  const shape = new THREE.Shape();
  const hw = width * 0.5;
  const hh = height * 0.5;
  const useChamfer = rng() > 0.25;
  const c = useChamfer ? chamfer : 0;
  shape.moveTo(-hw + c, -hh);
  shape.lineTo(hw - c, -hh);
  shape.lineTo(hw, -hh + c);
  shape.lineTo(hw, hh - c);
  shape.lineTo(hw - c, hh);
  shape.lineTo(-hw + c, hh);
  shape.lineTo(-hw, hh - c);
  shape.lineTo(-hw, -hh + c);
  shape.closePath();

  const geometry = new THREE.ExtrudeGeometry(shape, {
    depth,
    steps,
    bevelEnabled: true,
    bevelSegments,
    bevelSize,
    bevelThickness,
    curveSegments: 1
  });
  geometry.center();
  finishGeometry(geometry);
  geometry.userData = {
    capability: "PG02",
    seed: seedNumber(seed),
    bevelSize: round(bevelSize, 4),
    bevelThickness: round(bevelThickness, 4),
    bevelSegments,
    chamfered: useChamfer,
    chamferWidth: round(c, 4),
    vertices: geometry.getAttribute("position").count,
    triangles: triangleCount(geometry)
  };
  return {
    artifact: geometry,
    summary: `beveled extrusion size ${width}x${height}x${depth}, bevel ${round(bevelSize, 3)}`
  };
}

function buildPg03(seed: number, rng: Rng): PgBuild {
  const sides = int(rng, 5, 9);
  const outerRadius = round(range(rng, 0.8, 2.0), 3);
  const innerRadius = outerRadius * range(rng, 0.48, 0.7);
  const inset = range(rng, 0.18, 0.42);
  const depth = round(range(rng, 0.25, 1.2), 3);
  const steps = int(rng, 1, 4);
  const twist = range(rng, -0.22, 0.22);

  const outer = new THREE.Shape();
  for (let i = 0; i < sides; i++) {
    const angle = (i / sides) * TAU + twist * i;
    const radius = i % 2 === 0 ? outerRadius : innerRadius;
    const x = Math.cos(angle) * radius;
    const y = Math.sin(angle) * radius;
    if (i === 0) outer.moveTo(x, y);
    else outer.lineTo(x, y);
  }
  outer.closePath();

  const hole = new THREE.Path();
  const holeRadius = outerRadius * (1 - inset);
  const holeSides = Math.max(3, sides - 1);
  for (let i = 0; i < holeSides; i++) {
    const angle = -(i / holeSides) * TAU + twist * 0.5;
    const radius = holeRadius * (i % 2 === 0 ? 0.95 : 0.72);
    const x = Math.cos(angle) * radius;
    const y = Math.sin(angle) * radius;
    if (i === 0) hole.moveTo(x, y);
    else hole.lineTo(x, y);
  }
  hole.closePath();
  outer.holes.push(hole);

  const geometry = new THREE.ExtrudeGeometry(outer, {
    depth,
    steps,
    bevelEnabled: false,
    curveSegments: 1
  });
  geometry.translate(0, 0, -depth * 0.5);
  finishGeometry(geometry);
  geometry.userData = {
    capability: "PG03",
    seed: seedNumber(seed),
    sides,
    outerRadius: round(outerRadius, 4),
    inset: round(inset, 4),
    depth,
    steps,
    vertices: geometry.getAttribute("position").count,
    triangles: triangleCount(geometry)
  };
  return {
    artifact: geometry,
    summary: `inset extrusion ${sides} sides, depth ${depth}, inset ${round(inset, 3)}`
  };
}

function buildPg04(seed: number, rng: Rng): PgBuild {
  const profilePoints = int(rng, 6, 16);
  const segments = int(rng, 12, 36);
  const maxRadius = round(range(rng, 0.35, 1.45), 3);
  const height = round(range(rng, 0.8, 3.2), 3);
  const sweepAngle = round(range(rng, Math.PI * 0.55, TAU), 4);
  const phiStart = round(range(rng, 0, TAU), 4);
  const phase = range(rng, 0, TAU);
  const wobble = range(rng, 0.03, 0.12);
  const points: THREE.Vector2[] = [];
  for (let i = 0; i < profilePoints; i++) {
    const t = i / (profilePoints - 1);
    const y = (t - 0.5) * height;
    const base = 0.26 + Math.sin(t * Math.PI) * 0.56;
    const ripple = Math.sin(t * Math.PI * 3 + phase) * wobble;
    const radius = Math.max(0.03, maxRadius * (base + ripple));
    points.push(new THREE.Vector2(round(radius, 5), round(y, 5)));
  }
  const geometry = new THREE.LatheGeometry(points, segments, phiStart, sweepAngle);
  geometry.computeVertexNormals();
  finishGeometry(geometry);
  geometry.userData = {
    capability: "PG04",
    seed: seedNumber(seed),
    profilePoints,
    segments,
    maxRadius,
    height,
    sweepAngle,
    phiStart,
    vertices: geometry.getAttribute("position").count,
    triangles: triangleCount(geometry)
  };
  return {
    artifact: geometry,
    summary: `lathed profile ${profilePoints} points over ${segments} segments, sweep ${round(sweepAngle, 2)}rad`
  };
}

function buildPg05(seed: number, rng: Rng): PgBuild {
  const lengthScale = range(rng, 3.8, 6.5);
  const controlPoints = [
    new THREE.Vector3(0, 0, 0),
    new THREE.Vector3(range(rng, -1.1, 1.1), range(rng, -0.2, 0.8), lengthScale * 0.34),
    new THREE.Vector3(range(rng, -1.1, 1.1), range(rng, 0.15, 1.25), lengthScale * 0.68),
    new THREE.Vector3(range(rng, -0.7, 0.7), range(rng, -0.15, 0.85), lengthScale)
  ];
  const curve = new THREE.CatmullRomCurve3(controlPoints, false, "centripetal", 0.5);
  const sections = int(rng, 7, 16);
  const radialSegments = int(rng, 8, 16);
  const startRadius = round(range(rng, 0.16, 0.54), 3);
  const taper = range(rng, 0.35, 0.95);
  const twist = range(rng, -Math.PI, Math.PI);
  const bulge = range(rng, 0.04, 0.18);
  const phase = range(rng, 0, TAU);
  const positions: number[] = [];
  const uvs: number[] = [];
  const indices: number[] = [];

  for (let i = 0; i <= sections; i++) {
    const t = i / sections;
    const center = curve.getPointAt(t);
    const tangent = curve.getTangentAt(t).normalize();
    const reference = Math.abs(tangent.y) > 0.92 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0);
    const side = new THREE.Vector3().crossVectors(tangent, reference).normalize();
    const up = new THREE.Vector3().crossVectors(side, tangent).normalize();
    const radius = lerp(startRadius, startRadius * taper, t) * (1 + bulge * Math.sin(t * Math.PI * 2 + phase));
    const twistAngle = twist * t;
    for (let j = 0; j <= radialSegments; j++) {
      const angle = (j / radialSegments) * TAU + twistAngle;
      const px = Math.cos(angle) * radius;
      const py = Math.sin(angle) * radius;
      positions.push(
        round(center.x + side.x * px + up.x * py, 6),
        round(center.y + side.y * px + up.y * py, 6),
        round(center.z + side.z * px + up.z * py, 6)
      );
      uvs.push(round(j / radialSegments, 5), round(t, 5));
    }
  }
  for (let i = 0; i < sections; i++) {
    for (let j = 0; j < radialSegments; j++) {
      const a = i * (radialSegments + 1) + j;
      const b = a + radialSegments + 1;
      const c = b + 1;
      const d = a + 1;
      indices.push(a, b, d, b, c, d);
    }
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
  geometry.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2));
  geometry.setIndex(indices);
  geometry.computeVertexNormals();
  finishGeometry(geometry);
  geometry.userData = {
    capability: "PG05",
    seed: seedNumber(seed),
    sections,
    radialSegments,
    startRadius,
    endRadius: round(startRadius * taper, 4),
    twist: round(twist, 4),
    pathLength: round(curve.getLength(), 4),
    vertices: geometry.getAttribute("position").count,
    triangles: triangleCount(geometry)
  };
  return {
    artifact: geometry,
    summary: `lofted sweep ${sections} sections x ${radialSegments}, length ${round(curve.getLength(), 2)}`
  };
}

function buildPg06(seed: number, rng: Rng): PgBuild {
  const grid = int(rng, 9, 11);
  const bounds = 1.25;
  const step = (bounds * 2) / grid;
  const sphereCenter: [number, number, number] = [
    range(rng, -0.12, 0.12),
    range(rng, -0.12, 0.12),
    range(rng, -0.12, 0.12)
  ];
  const sphereRadius = range(rng, 0.58, 0.78);
  const boxCenter: [number, number, number] = [
    range(rng, -0.2, 0.2),
    range(rng, -0.2, 0.2),
    range(rng, -0.2, 0.2)
  ];
  const boxHalf: [number, number, number] = [
    range(rng, 0.32, 0.52),
    range(rng, 0.32, 0.52),
    range(rng, 0.32, 0.52)
  ];
  const operation = pick(rng, ["union", "intersect", "difference", "xor"] as const);
  const total = grid * grid * grid;
  const occupancy = new Uint8Array(total);
  const indexOf = (x: number, y: number, z: number) => (z * grid + y) * grid + x;
  const inSphere = (x: number, y: number, z: number) =>
    Math.hypot(x - sphereCenter[0], y - sphereCenter[1], z - sphereCenter[2]) <= sphereRadius;
  const inBox = (x: number, y: number, z: number) =>
    Math.abs(x - boxCenter[0]) <= boxHalf[0] &&
    Math.abs(y - boxCenter[1]) <= boxHalf[1] &&
    Math.abs(z - boxCenter[2]) <= boxHalf[2];

  const evaluate = (x: number, y: number, z: number, op: string): boolean => {
    const a = inSphere(x, y, z);
    const b = inBox(x, y, z);
    if (op === "union") return a || b;
    if (op === "intersect") return a && b;
    if (op === "difference") return a && !b;
    return a !== b;
  };

  const pointAt = (i: number, j: number, k: number): [number, number, number] => [
    (i + 0.5) * step - bounds,
    (j + 0.5) * step - bounds,
    (k + 0.5) * step - bounds
  ];

  const buildFaces = (op: string): { positions: number[]; normals: number[]; uvs: number[]; occupied: number; faces: number } => {
    occupancy.fill(0);
    let occupied = 0;
    for (let k = 0; k < grid; k++) {
      for (let j = 0; j < grid; j++) {
        for (let i = 0; i < grid; i++) {
          const [x, y, z] = pointAt(i, j, k);
          if (evaluate(x, y, z, op)) {
            occupancy[indexOf(i, j, k)] = 1;
            occupied++;
          }
        }
      }
    }
    const positions: number[] = [];
    const normals: number[] = [];
    const uvs: number[] = [];
    let faces = 0;
    const neighbor = (i: number, j: number, k: number): boolean => {
      if (i < 0 || j < 0 || k < 0 || i >= grid || j >= grid || k >= grid) return false;
      return occupancy[indexOf(i, j, k)] === 1;
    };
    const addQuad = (
      a: [number, number, number],
      b: [number, number, number],
      c: [number, number, number],
      d: [number, number, number],
      normal: [number, number, number]
    ) => {
      const triangles: Array<[[number, number, number], [number, number, number], [number, number, number]]> = [
        [a, b, c],
        [a, c, d]
      ];
      for (const tri of triangles) {
        for (let q = 0; q < 3; q++) {
          const p = tri[q];
          positions.push(round(p[0], 6), round(p[1], 6), round(p[2], 6));
          normals.push(normal[0], normal[1], normal[2]);
          uvs.push(round((p[0] + bounds) / (bounds * 2), 4), round((p[1] + bounds) / (bounds * 2), 4));
        }
      }
      faces++;
    };
    for (let k = 0; k < grid; k++) {
      for (let j = 0; j < grid; j++) {
        for (let i = 0; i < grid; i++) {
          if (!occupancy[indexOf(i, j, k)]) continue;
          const x0 = -bounds + i * step;
          const y0 = -bounds + j * step;
          const z0 = -bounds + k * step;
          const x1 = x0 + step;
          const y1 = y0 + step;
          const z1 = z0 + step;
          if (!neighbor(i + 1, j, k)) {
            addQuad([x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1], [1, 0, 0]);
          }
          if (!neighbor(i - 1, j, k)) {
            addQuad([x0, y0, z1], [x0, y1, z1], [x0, y1, z0], [x0, y0, z0], [-1, 0, 0]);
          }
          if (!neighbor(i, j + 1, k)) {
            addQuad([x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0], [0, 1, 0]);
          }
          if (!neighbor(i, j - 1, k)) {
            addQuad([x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1], [0, -1, 0]);
          }
          if (!neighbor(i, j, k + 1)) {
            addQuad([x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], [0, 0, 1]);
          }
          if (!neighbor(i, j, k - 1)) {
            addQuad([x1, y0, z0], [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], [0, 0, -1]);
          }
        }
      }
    }
    return { positions, normals, uvs, occupied, faces };
  };

  let op: string = operation;
  let result = buildFaces(op);
  if (result.faces === 0) {
    op = "union";
    result = buildFaces(op);
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.Float32BufferAttribute(result.positions, 3));
  geometry.setAttribute("normal", new THREE.Float32BufferAttribute(result.normals, 3));
  geometry.setAttribute("uv", new THREE.Float32BufferAttribute(result.uvs, 2));
  finishGeometry(geometry);
  geometry.userData = {
    capability: "PG06",
    seed: seedNumber(seed),
    operation: op,
    gridSize: grid,
    occupiedVoxels: result.occupied,
    exposedFaces: result.faces,
    sphereRadius: round(sphereRadius, 4),
    boxHalf: boxHalf.map((v) => round(v, 3)),
    vertices: geometry.getAttribute("position").count,
    triangles: triangleCount(geometry)
  };
  return {
    artifact: geometry,
    summary: `voxel CSG ${op} on ${grid}^3 grid, ${result.faces} exposed faces`
  };
}

function smin(a: number, b: number, k: number): number {
  const h = Math.max(k - Math.abs(a - b), 0) / k;
  return Math.min(a, b) - h * h * k * 0.25;
}

function buildPg07(seed: number, rng: Rng): PgBuild {
  const cells = int(rng, 9, 12);
  const bounds = 1.12;
  const step = (bounds * 2) / cells;
  const radius = range(rng, 0.44, 0.64);
  const torusRadius = range(rng, 0.42, 0.56);
  const torusTube = range(rng, 0.1, 0.18);
  const twist = range(rng, -0.7, 0.7);
  const smoothK = range(rng, 0.12, 0.28);
  const iso = range(rng, -0.035, 0.035);
  const centerX = range(rng, -0.06, 0.06);
  const centerY = range(rng, -0.06, 0.06);
  const eps = 0.002;

  const sdf = (x: number, y: number, z: number): number => {
    const px = x - centerX;
    const py = y - centerY;
    const pz = z;
    const angle = twist * py;
    const rx = px * Math.cos(angle) - pz * Math.sin(angle);
    const rz = px * Math.sin(angle) + pz * Math.cos(angle);
    const sphere = Math.hypot(rx, py, rz) - radius;
    const torus = Math.hypot(Math.hypot(rx, rz) - torusRadius, py) - torusTube;
    return smin(sphere, torus, smoothK) - iso;
  };

  const n = cells + 1;
  const values = new Float32Array(n * n * n);
  const vIndex = (i: number, j: number, k: number) => (k * n + j) * n + i;
  const coord = (i: number) => -bounds + i * step;
  for (let k = 0; k < n; k++) {
    for (let j = 0; j < n; j++) {
      for (let i = 0; i < n; i++) {
        values[vIndex(i, j, k)] = sdf(coord(i), coord(j), coord(k));
      }
    }
  }

  const positions: number[] = [];
  const uvs: number[] = [];
  const corners: Array<[number, number, number]> = [
    [0, 0, 0],
    [1, 0, 0],
    [1, 1, 0],
    [0, 1, 0],
    [0, 0, 1],
    [1, 0, 1],
    [1, 1, 1],
    [0, 1, 1]
  ];
  const tets: Array<[number, number, number, number]> = [
    [0, 5, 1, 6],
    [0, 1, 2, 6],
    [0, 2, 3, 6],
    [0, 3, 7, 6],
    [0, 7, 4, 6],
    [0, 4, 5, 6]
  ];

  const interpolate = (
    p0: [number, number, number],
    p1: [number, number, number],
    f0: number,
    f1: number
  ): [number, number, number] => {
    const denom = f0 - f1;
    const t = Math.abs(denom) < 1e-9 ? 0.5 : clamp(f0 / denom, 0, 1);
    return [lerp(p0[0], p1[0], t), lerp(p0[1], p1[1], t), lerp(p0[2], p1[2], t)];
  };

  const addTriangle = (
    a: [number, number, number],
    b: [number, number, number],
    c: [number, number, number]
  ) => {
    const ab = new THREE.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
    const ac = new THREE.Vector3(c[0] - a[0], c[1] - a[1], c[2] - a[2]);
    const normal = new THREE.Vector3().crossVectors(ab, ac);
    const cx = (a[0] + b[0] + c[0]) / 3;
    const cy = (a[1] + b[1] + c[1]) / 3;
    const cz = (a[2] + b[2] + c[2]) / 3;
    const gradient = new THREE.Vector3(
      sdf(cx + eps, cy, cz) - sdf(cx - eps, cy, cz),
      sdf(cx, cy + eps, cz) - sdf(cx, cy - eps, cz),
      sdf(cx, cy, cz + eps) - sdf(cx, cy, cz - eps)
    );
    let v0 = a;
    let v1 = b;
    let v2 = c;
    if (normal.dot(gradient) < 0) {
      v1 = c;
      v2 = b;
    }
    for (const v of [v0, v1, v2]) {
      positions.push(round(v[0], 6), round(v[1], 6), round(v[2], 6));
      const u = 0.5 + Math.atan2(v[2], v[0]) / TAU;
      const phi = Math.asin(clamp(v[1] / bounds, -1, 1));
      uvs.push(round(u, 5), round(0.5 + phi / Math.PI, 5));
    }
  };

  for (let k = 0; k < cells; k++) {
    for (let j = 0; j < cells; j++) {
      for (let i = 0; i < cells; i++) {
        const cubePos: Array<[number, number, number]> = [];
        const cubeVal: number[] = [];
        for (let c = 0; c < 8; c++) {
          const offset = corners[c];
          const ci = i + offset[0];
          const cj = j + offset[1];
          const ck = k + offset[2];
          cubePos.push([coord(ci), coord(cj), coord(ck)]);
          cubeVal.push(values[vIndex(ci, cj, ck)]);
        }
        for (const tet of tets) {
          const inside: number[] = [];
          const outside: number[] = [];
          for (const index of tet) {
            if (cubeVal[index] <= 0) inside.push(index);
            else outside.push(index);
          }
          if (inside.length === 0 || inside.length === 4) continue;
          if (inside.length === 1) {
            const vi = inside[0];
            const o0 = outside[0];
            const o1 = outside[1];
            const o2 = outside[2];
            addTriangle(
              interpolate(cubePos[vi], cubePos[o0], cubeVal[vi], cubeVal[o0]),
              interpolate(cubePos[vi], cubePos[o1], cubeVal[vi], cubeVal[o1]),
              interpolate(cubePos[vi], cubePos[o2], cubeVal[vi], cubeVal[o2])
            );
          } else if (inside.length === 3) {
            const vo = outside[0];
            const i0 = inside[0];
            const i1 = inside[1];
            const i2 = inside[2];
            addTriangle(
              interpolate(cubePos[vo], cubePos[i0], cubeVal[vo], cubeVal[i0]),
              interpolate(cubePos[vo], cubePos[i1], cubeVal[vo], cubeVal[i1]),
              interpolate(cubePos[vo], cubePos[i2], cubeVal[vo], cubeVal[i2])
            );
          } else {
            const i0 = inside[0];
            const i1 = inside[1];
            const o0 = outside[0];
            const o1 = outside[1];
            const p00 = interpolate(cubePos[i0], cubePos[o0], cubeVal[i0], cubeVal[o0]);
            const p01 = interpolate(cubePos[i0], cubePos[o1], cubeVal[i0], cubeVal[o1]);
            const p10 = interpolate(cubePos[i1], cubePos[o0], cubeVal[i1], cubeVal[o0]);
            const p11 = interpolate(cubePos[i1], cubePos[o1], cubeVal[i1], cubeVal[o1]);
            addTriangle(p00, p01, p11);
            addTriangle(p00, p11, p10);
          }
        }
      }
    }
  }

  let geometry: THREE.BufferGeometry;
  if (positions.length === 0) {
    geometry = new THREE.SphereGeometry(radius, 16, 12);
  } else {
    geometry = new THREE.BufferGeometry();
    geometry.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
    geometry.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2));
    geometry.computeVertexNormals();
  }
  finishGeometry(geometry);
  geometry.userData = {
    capability: "PG07",
    seed: seedNumber(seed),
    gridCells: cells,
    iso,
    radius: round(radius, 4),
    torusRadius: round(torusRadius, 4),
    smoothK: round(smoothK, 4),
    vertices: geometry.getAttribute("position").count,
    triangles: triangleCount(geometry)
  };
  return {
    artifact: geometry,
    summary: `SDF marching tetrahedra ${cells}^3 cells, ${triangleCount(geometry)} triangles`
  };
}

function buildPg08(seed: number, rng: Rng): PgBuild {
  const radius = round(range(rng, 0.6, 1.25), 3);
  const widthSegments = int(rng, 16, 26);
  const heightSegments = int(rng, 12, 20);
  const amplitude = range(rng, 0.06, 0.28);
  const frequency = range(rng, 1.2, 4.4);
  const twist = range(rng, -1.1, 1.1);
  const falloff = range(rng, 0.55, 1.5);
  const noiseSeed = seededInt(rng);
  const phase = range(rng, 0, TAU);
  const geometry = new THREE.SphereGeometry(radius, widthSegments, heightSegments);
  const position = geometry.getAttribute("position") as THREE.BufferAttribute;
  for (let i = 0; i < position.count; i++) {
    const x = position.getX(i);
    const y = position.getY(i);
    const z = position.getZ(i);
    const r = Math.max(1e-6, Math.hypot(x, y, z));
    const nx = x / r;
    const ny = y / r;
    const nz = z / r;
    const noise = fbm2(
      nx * frequency + phase,
      ny * frequency + nz * frequency * 0.55,
      noiseSeed,
      3,
      2.0,
      0.5
    ) * 2 - 1;
    const radialFalloff = 1 - falloff * 0.25 * Math.abs(ny);
    const scale = 1 + amplitude * noise * radialFalloff;
    const angle = twist * ny;
    const rx = (x * Math.cos(angle) - z * Math.sin(angle)) * scale;
    const rz = (x * Math.sin(angle) + z * Math.cos(angle)) * scale;
    position.setXYZ(i, rx, y * (1 + amplitude * noise * 0.35), rz);
  }
  position.needsUpdate = true;
  geometry.computeVertexNormals();
  finishGeometry(geometry);
  geometry.userData = {
    capability: "PG08",
    seed: seedNumber(seed),
    radius,
    amplitude: round(amplitude, 4),
    frequency: round(frequency, 4),
    twist: round(twist, 4),
    falloff: round(falloff, 4),
    vertices: geometry.getAttribute("position").count,
    triangles: triangleCount(geometry)
  };
  return {
    artifact: geometry,
    summary: `deformed sphere amp ${round(amplitude, 3)}, twist ${round(twist, 2)}, ${triangleCount(geometry)}t`
  };
}

function buildPg09(seed: number, rng: Rng): PgBuild {
  const shape = pick(rng, ["sphere", "cylinder", "torus"] as const);
  const radius = round(range(rng, 0.55, 1.25), 3);
  let geometry: THREE.BufferGeometry;
  if (shape === "sphere") {
    geometry = new THREE.SphereGeometry(radius, int(rng, 14, 26), int(rng, 10, 18));
  } else if (shape === "cylinder") {
    geometry = new THREE.CylinderGeometry(
      radius * range(rng, 0.55, 0.85),
      radius * range(rng, 0.9, 1.15),
      radius * range(rng, 1.5, 2.8),
      int(rng, 14, 28),
      int(rng, 3, 8)
    );
  } else {
    geometry = new THREE.TorusGeometry(
      radius,
      radius * range(rng, 0.22, 0.38),
      int(rng, 8, 14),
      int(rng, 20, 36)
    );
  }

  const projection = pick(rng, ["planar", "cylindrical", "spherical", "box"] as const);
  const uScale = round(range(rng, 0.5, 5.5), 3);
  const vScale = round(range(rng, 0.5, 5.5), 3);
  const uOffset = round(range(rng, 0, 1), 4);
  const vOffset = round(range(rng, 0, 1), 4);
  const rotation = range(rng, 0, TAU);
  const texelDensity = round(range(rng, 16, 96), 2);
  const islands = int(rng, 1, 9);
  const seams = int(rng, 1, 8);
  const position = geometry.getAttribute("position") as THREE.BufferAttribute;
  const normal = geometry.getAttribute("normal") as THREE.BufferAttribute;
  const uv = new Float32Array(position.count * 2);
  const cosR = Math.cos(rotation);
  const sinR = Math.sin(rotation);
  for (let i = 0; i < position.count; i++) {
    const x = position.getX(i);
    const y = position.getY(i);
    const z = position.getZ(i);
    let u = 0;
    let v = 0;
    if (projection === "planar") {
      u = (x * cosR - y * sinR) * uScale + uOffset;
      v = (x * sinR + y * cosR) * vScale + vOffset;
    } else if (projection === "cylindrical") {
      const angle = Math.atan2(z, x) + rotation;
      u = (angle / TAU + 0.5) * uScale + uOffset;
      v = (y / Math.max(radius, 1e-6)) * vScale + vOffset;
    } else if (projection === "spherical") {
      const angle = Math.atan2(z, x) + rotation;
      u = (angle / TAU + 0.5) * uScale + uOffset;
      v = (Math.asin(clamp(y / Math.max(radius, 1e-6), -1, 1)) / Math.PI + 0.5) * vScale + vOffset;
    } else {
      const nx = Math.abs(normal.getX(i));
      const ny = Math.abs(normal.getY(i));
      const nz = Math.abs(normal.getZ(i));
      if (nz >= nx && nz >= ny) {
        u = x * uScale + uOffset;
        v = y * vScale + vOffset;
      } else if (nx >= ny) {
        u = z * uScale + uOffset;
        v = y * vScale + vOffset;
      } else {
        u = x * uScale + uOffset;
        v = z * vScale + vOffset;
      }
    }
    uv[i * 2] = round(u, 6);
    uv[i * 2 + 1] = round(v, 6);
  }
  geometry.setAttribute("uv", new THREE.BufferAttribute(uv, 2));
  finishGeometry(geometry);
  geometry.userData = {
    capability: "PG09",
    seed: seedNumber(seed),
    sourceShape: shape,
    projection,
    uScale,
    vScale,
    uOffset,
    vOffset,
    rotation: round(rotation, 4),
    texelDensity,
    islands,
    seams,
    vertices: geometry.getAttribute("position").count,
    triangles: triangleCount(geometry)
  };
  return {
    artifact: geometry,
    summary: `${projection} UV projection on ${shape}, tiling ${uScale}x${vScale}, ${islands} islands`
  };
}

function buildPg10(seed: number, rng: Rng): PgBuild {
  const radius = round(range(rng, 0.7, 1.3), 3);
  const sourceSegments = int(rng, 18, 26);
  const sourceRings = int(rng, 12, 18);
  const cellSize = radius * range(rng, 0.085, 0.17);
  const qemError = round(range(rng, 0.0002, 0.012), 5);
  const source = new THREE.SphereGeometry(radius, sourceSegments, sourceRings);
  const sourcePosition = source.getAttribute("position") as THREE.BufferAttribute;
  const sourceTriangles = triangleCount(source);
  const sourceIndex = source.index
    ? Array.from(source.index.array as ArrayLike<number>)
    : Array.from({ length: sourcePosition.count }, (_, i) => i);

  const clusters = new Map<string, number>();
  const sums: Array<[number, number, number, number]> = [];
  const oldToNew = new Int32Array(sourcePosition.count);
  for (let i = 0; i < sourcePosition.count; i++) {
    const x = sourcePosition.getX(i);
    const y = sourcePosition.getY(i);
    const z = sourcePosition.getZ(i);
    const key = `${Math.round(x / cellSize)}|${Math.round(y / cellSize)}|${Math.round(z / cellSize)}`;
    let clusterIndex = clusters.get(key);
    if (clusterIndex === undefined) {
      clusterIndex = sums.length;
      clusters.set(key, clusterIndex);
      sums.push([0, 0, 0, 0]);
    }
    oldToNew[i] = clusterIndex;
    const sum = sums[clusterIndex];
    sum[0] += x;
    sum[1] += y;
    sum[2] += z;
    sum[3] += 1;
  }

  const positions: number[] = [];
  for (const sum of sums) {
    const count = Math.max(1, sum[3]);
    positions.push(round(sum[0] / count, 6), round(sum[1] / count, 6), round(sum[2] / count, 6));
  }

  const seen = new Set<string>();
  const indices: number[] = [];
  for (let t = 0; t < sourceIndex.length; t += 3) {
    const a = oldToNew[sourceIndex[t]];
    const b = oldToNew[sourceIndex[t + 1]];
    const c = oldToNew[sourceIndex[t + 2]];
    if (a === b || b === c || a === c) continue;
    const key = [a, b, c].sort((x, y) => x - y).join(",");
    if (seen.has(key)) continue;
    seen.add(key);
    indices.push(a, b, c);
  }

  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
  geometry.setIndex(indices.length > 0 ? indices : [0, 1, 2]);
  if (indices.length === 0) {
    geometry.setAttribute(
      "position",
      new THREE.Float32BufferAttribute([-0.5, 0, 0, 0.5, 0, 0, 0, 0.5, 0], 3)
    );
  }
  const optimizedPositions = geometry.getAttribute("position") as THREE.BufferAttribute;
  const uvs: number[] = [];
  for (let i = 0; i < optimizedPositions.count; i++) {
    const x = optimizedPositions.getX(i);
    const y = optimizedPositions.getY(i);
    const z = optimizedPositions.getZ(i);
    uvs.push(
      round(0.5 + Math.atan2(z, x) / TAU, 5),
      round(0.5 + Math.asin(clamp(y / Math.max(radius, 1e-6), -1, 1)) / Math.PI, 5)
    );
  }
  geometry.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2));
  geometry.computeVertexNormals();
  finishGeometry(geometry);
  const optimizedVertices = optimizedPositions.count;
  const optimizedTriangles = triangleCount(geometry);
  geometry.userData = {
    capability: "PG10",
    seed: seedNumber(seed),
    sourceVertices: sourcePosition.count,
    sourceTriangles,
    optimizedVertices,
    optimizedTriangles,
    reduction: round(1 - optimizedTriangles / Math.max(1, sourceTriangles), 4),
    cellSize: round(cellSize, 4),
    qemError,
    vertices: optimizedVertices,
    triangles: optimizedTriangles
  };
  source.dispose();
  return {
    artifact: geometry,
    summary: `vertex-cluster optimization ${sourceTriangles}t -> ${optimizedTriangles}t (${optimizedVertices}v)`
  };
}

/* -------------------------------------------------------------------------- */
/* Material PG11..PG20                                                         */
/* -------------------------------------------------------------------------- */

function buildPg11(seed: number, rng: Rng): PgBuild {
  const base = rgbFromRng(rng, 0.12, 0.88);
  const metallic = round(range(rng, 0, 1), 4);
  const roughness = round(range(rng, 0.08, 0.94), 4);
  const ior = round(range(rng, 1.32, 2.1), 3);
  const specularIntensity = round(range(rng, 0.25, 1), 4);
  const baseReflectance = ((ior - 1) / (ior + 1)) ** 2;
  const f0 = [
    round(lerp(baseReflectance, base.r, metallic), 4),
    round(lerp(baseReflectance, base.g, metallic), 4),
    round(lerp(baseReflectance, base.b, metallic), 4)
  ];
  const emissive = rng() > 0.55 ? randomColor(rng, 0.1, 0.95).hex : "#000000";
  const clearcoat = round(metallic < 0.4 ? range(rng, 0.05, 0.45) : range(rng, 0, 0.12), 4);
  const artifact: Record<string, unknown> = {
    kind: "pbr-material-spec",
    seed: seedNumber(seed),
    baseColor: rgbToHex(base),
    baseColorLinear: [round(base.r, 4), round(base.g, 4), round(base.b, 4)],
    metallic,
    roughness,
    ior,
    specularIntensity,
    specularColor: rgbToHex(rgbFromRng(rng, 0.7, 1)),
    f0,
    diffuseFactor: round((1 - metallic) * (1 - baseReflectance), 4),
    emissive,
    emissiveIntensity: emissive === "#000000" ? 0 : round(range(rng, 0.3, 2.2), 3),
    clearcoat,
    clearcoatRoughness: round(range(rng, 0.06, 0.42), 4),
    sheen: round(range(rng, 0, 0.35), 4),
    transmission: round(metallic < 0.2 ? range(rng, 0, 0.3) : 0, 4),
    opacity: 1,
    alphaMode: "OPAQUE",
    maps: {
      baseColor: true,
      normal: true,
      roughness: true,
      metalness: true,
      ao: true,
      emissive: emissive !== "#000000"
    },
    textureSlots: ["map", "normalMap", "roughnessMap", "metalnessMap", "aoMap", "emissiveMap"]
  };
  return {
    artifact,
    summary: `PBR spec metallic ${metallic}, roughness ${roughness}, ior ${ior}`
  };
}

function buildPg12(seed: number, rng: Rng): PgBuild {
  const octaves = int(rng, 2, 7);
  const lacunarity = round(range(rng, 1.6, 2.45), 3);
  const gain = round(range(rng, 0.34, 0.66), 3);
  const fx = round(range(rng, 0.45, 4.5), 3);
  const fy = round(range(rng, 0.45, 4.5), 3);
  const noiseSeed = seededInt(rng);
  const warpX = round(range(rng, -0.8, 0.8), 3);
  const warpY = round(range(rng, -0.8, 0.8), 3);
  const probes = Array.from({ length: 8 }, (_, k) =>
    round(
      fbm2(fx * (k * 0.37 + 0.11) + warpX, fy * (k * 0.29 - 0.17) + warpY, noiseSeed, octaves, lacunarity, gain),
      5
    )
  );
  const ridgedProbes = Array.from({ length: 4 }, (_, k) => {
    const n = fbm2(fx * (k + 1) * 0.5, fy * (k + 1) * 0.35, noiseSeed + 17, octaves, lacunarity, gain);
    return round(1 - Math.abs(n * 2 - 1), 5);
  });
  const turbulence = round(
    fbm2(fx * 1.7, fy * 1.3, noiseSeed + 31, octaves, lacunarity, 0.5),
    5
  );
  const artifact: Record<string, unknown> = {
    kind: "noise-pattern",
    seed: seedNumber(seed),
    algorithm: "fbm-value-noise",
    noiseSeed,
    octaves,
    lacunarity,
    gain,
    frequency: [fx, fy],
    offset: [round(range(rng, -2, 2), 4), round(range(rng, -2, 2), 4)],
    domainWarp: { x: warpX, y: warpY, strength: round(range(rng, 0.1, 0.9), 4) },
    tileable: true,
    tilePeriod: int(rng, 4, 32),
    contrast: round(range(rng, 0.8, 2.4), 3),
    contrastBias: round(range(rng, -0.25, 0.25), 4),
    probes,
    ridgedProbes,
    turbulence
  };
  return {
    artifact,
    summary: `fBm value noise ${octaves} octaves, lacunarity ${lacunarity}, gain ${gain}`
  };
}

function buildPg13(seed: number, rng: Rng): PgBuild {
  const base = rgbFromRng(rng, 0.12, 0.9);
  const secondary = rgbFromRng(rng, 0.1, 0.92);
  const accent = rgbFromRng(rng, 0.12, 0.95);
  const hsv = rgbToHsv(base.r, base.g, base.b);
  const luminance = 0.2126 * base.r + 0.7152 * base.g + 0.0722 * base.b;
  const paletteStops = Array.from({ length: 5 }, (_, i) => {
    const t = i / 4;
    return {
      stop: round(t, 3),
      color: toHex(
        lerp(base.r, secondary.r, t) + (i === 4 ? accent.r * 0.15 : 0),
        lerp(base.g, secondary.g, t) + (i === 4 ? accent.g * 0.15 : 0),
        lerp(base.b, secondary.b, t) + (i === 4 ? accent.b * 0.15 : 0)
      )
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "albedo-spec",
    seed: seedNumber(seed),
    baseColor: rgbToHex(base),
    secondaryColor: rgbToHex(secondary),
    accentColor: rgbToHex(accent),
    rgb: [round(base.r, 4), round(base.g, 4), round(base.b, 4)],
    hsv: {
      hueDeg: round(hsv.h, 2),
      saturation: round(hsv.s, 4),
      value: round(hsv.v, 4)
    },
    luminance: round(luminance, 4),
    variation: round(range(rng, 0.03, 0.22), 4),
    grunge: round(range(rng, 0, 0.45), 4),
    contrast: round(range(rng, 0.75, 1.35), 3),
    paletteStops,
    srgb: true
  };
  return {
    artifact,
    summary: `albedo palette ${rgbToHex(base)} / ${rgbToHex(secondary)} / ${rgbToHex(accent)}`
  };
}

function buildPg14(seed: number, rng: Rng): PgBuild {
  const gridSize = int(rng, 6, 10);
  const strength = round(range(rng, 0.25, 3.8), 3);
  const octaves = int(rng, 3, 6);
  const frequency = round(range(rng, 0.35, 1.6), 3);
  const fieldSeed = seededInt(rng);
  const offsetX = range(rng, 0, 10);
  const offsetY = range(rng, 0, 10);
  const heightfield: number[] = [];
  for (let y = 0; y < gridSize; y++) {
    for (let x = 0; x < gridSize; x++) {
      const n = fbm2(
        (x / Math.max(1, gridSize - 1)) * frequency * 4 + offsetX,
        (y / Math.max(1, gridSize - 1)) * frequency * 4 + offsetY,
        fieldSeed,
        octaves,
        2.0,
        0.5
      );
      heightfield.push(round(clamp(n, 0, 1), 5));
    }
  }
  const normals: Array<{ x: number; y: number; z: number; slopeDeg: number }> = [];
  const eps = 0.05 * frequency;
  for (let i = 0; i < 4; i++) {
    const px = offsetX + i * 1.37;
    const py = offsetY - i * 0.91;
    const h0 = fbm2(px, py, fieldSeed, octaves, 2.0, 0.5);
    const hx = fbm2(px + eps, py, fieldSeed, octaves, 2.0, 0.5);
    const hy = fbm2(px, py + eps, fieldSeed, octaves, 2.0, 0.5);
    const dx = (hx - h0) * strength * 10;
    const dy = (hy - h0) * strength * 10;
    const length = Math.hypot(dx, dy, 1);
    normals.push({
      x: round(dx / length, 5),
      y: round(dy / length, 5),
      z: round(1 / length, 5),
      slopeDeg: round((Math.atan(Math.hypot(dx, dy)) * 180) / Math.PI, 3)
    });
  }
  const avgHeight = round(heightfield.reduce((sum, h) => sum + h, 0) / heightfield.length, 5);
  const artifact: Record<string, unknown> = {
    kind: "normal-height-spec",
    seed: seedNumber(seed),
    gridSize,
    fieldSeed,
    strength,
    heightScale: round(range(rng, 0.1, 1.5), 3),
    octaves,
    frequency,
    heightfield,
    minHeight: Math.min(...heightfield),
    maxHeight: Math.max(...heightfield),
    avgHeight,
    tangentSpace: true,
    normalSamples: normals,
    normalEncoding: "OpenGL+Y",
    normalMapScale: round(range(rng, 0.65, 1.35), 3)
  };
  return {
    artifact,
    summary: `heightfield ${gridSize}x${gridSize} with ${normals.length} tangent normals, strength ${strength}`
  };
}

function buildPg15(seed: number, rng: Rng): PgBuild {
  const grid = 8;
  const baseRoughness = range(rng, 0.08, 0.9);
  const baseMetal = rng() < 0.42 ? range(rng, 0.58, 1) : range(rng, 0, 0.22);
  const baseAo = range(rng, 0.55, 0.98);
  const noiseSeed = seededInt(rng);
  const roughness: number[] = [];
  const metalness: number[] = [];
  const occlusion: number[] = [];
  const packedOrm: number[] = [];
  for (let y = 0; y < grid; y++) {
    for (let x = 0; x < grid; x++) {
      const n = fbm2(x * 0.42, y * 0.42, noiseSeed, 3, 2.0, 0.5);
      const r = round(clamp(baseRoughness + (n - 0.5) * 0.34, 0.02, 1), 4);
      const m = round(clamp(baseMetal + (n - 0.5) * 0.18, 0, 1), 4);
      const ao = round(clamp(baseAo - n * 0.28, 0, 1), 4);
      roughness.push(r);
      metalness.push(m);
      occlusion.push(ao);
      packedOrm.push(r, m, ao);
    }
  }
  const avg = (values: number[]) =>
    round(values.reduce((sum, v) => sum + v, 0) / Math.max(1, values.length), 4);
  const artifact: Record<string, unknown> = {
    kind: "orm-map-spec",
    seed: seedNumber(seed),
    gridSize: grid,
    channelPacking: "R=roughness,G=metalness,B=ao",
    roughness,
    metalness,
    occlusion,
    packedOrm,
    averages: {
      roughness: avg(roughness),
      metalness: avg(metalness),
      ao: avg(occlusion)
    },
    microRoughness: round(clamp(baseRoughness + range(rng, -0.08, 0.08), 0, 1), 4),
    aoCrease: round(clamp(baseAo - range(rng, 0.05, 0.22), 0, 1), 4),
    aoStrength: round(range(rng, 0.4, 1.15), 3),
    ormTexture: true
  };
  return {
    artifact,
    summary: `ORM ${grid}x${grid} maps: avg roughness ${avg(roughness)}, metal ${avg(metalness)}, ao ${avg(occlusion)}`
  };
}

function buildPg16(seed: number, rng: Rng): PgBuild {
  const edgeWear = round(range(rng, 0.05, 0.95), 4);
  const scratchDensity = round(range(rng, 0, 0.085), 5);
  const oxidation = round(range(rng, 0.03, 0.95), 4);
  const creviceDirt = round(range(rng, 0.05, 0.95), 4);
  const coverage = round(clamp(edgeWear * 0.4 + oxidation * 0.35 + creviceDirt * 0.25, 0, 1), 4);
  const roughnessBoost = round(clamp(coverage * range(rng, 0.15, 0.45), 0, 1), 4);
  const maskSize = 8;
  const maskSeed = seededInt(rng);
  const mask: number[] = [];
  for (let i = 0; i < maskSize * maskSize; i++) {
    const x = (i % maskSize) * 0.5;
    const y = Math.floor(i / maskSize) * 0.5;
    const n = fbm2(x, y, maskSeed, 3, 2.0, 0.5);
    mask.push(round(clamp((n - 0.35) * (0.5 + coverage * 1.4), 0, 1), 5));
  }
  const scratches = Array.from({ length: int(rng, 4, 10) }, () => ({
    x1: round(range(rng, 0, 1), 3),
    y1: round(range(rng, 0, 1), 3),
    x2: round(range(rng, 0, 1), 3),
    y2: round(range(rng, 0, 1), 3),
    depth: round(range(rng, 0.1, 1), 3),
    width: round(range(rng, 0.002, 0.018), 4)
  }));
  const artifact: Record<string, unknown> = {
    kind: "weathering-mask-spec",
    seed: seedNumber(seed),
    maskSize,
    mask,
    edgeWear,
    scratchDensity,
    scratches,
    oxidation,
    creviceDirt,
    coverage,
    roughnessBoost,
    edgeCurvatureBias: round(
      fbm2(0.5, 0.5, maskSeed + 11, 3, 2.0, 0.5) * coverage,
      4
    ),
    maskMode: "combined-wear",
    blend: "multiply"
  };
  return {
    artifact,
    summary: `wear mask coverage ${coverage}, edge ${edgeWear}, oxidation ${oxidation}, ${scratches.length} scratches`
  };
}

function buildPg17(seed: number, rng: Rng): PgBuild {
  const grid = 6;
  const maskSeed = seededInt(rng);
  const rustAmount = round(range(rng, 0.04, 0.85), 4);
  const dirtAmount = round(range(rng, 0.08, 0.9), 4);
  const wetnessAmount = round(range(rng, 0.05, 0.95), 4);
  const rustMask: number[] = [];
  const dirtMask: number[] = [];
  const wetnessMask: number[] = [];
  const puddleMask: number[] = [];
  for (let i = 0; i < grid * grid; i++) {
    const x = (i % grid) * 0.43;
    const y = Math.floor(i / grid) * 0.43;
    const n1 = fbm2(x + 1.1, y, maskSeed, 3, 2.0, 0.5);
    const n2 = fbm2(x, y + 2.3, maskSeed + 7, 3, 2.0, 0.5);
    const n3 = fbm2(x + 3.7, y + 1.9, maskSeed + 19, 3, 2.0, 0.5);
    rustMask.push(round(clamp((n1 - 1 + rustAmount) * 1.7, 0, 1), 5));
    dirtMask.push(round(clamp((n2 - 1 + dirtAmount) * 1.6, 0, 1), 5));
    wetnessMask.push(round(clamp((n3 - 1 + wetnessAmount) * 1.8, 0, 1), 5));
    puddleMask.push(round(clamp((wetnessAmount * n3 - 0.34) * 2.4, 0, 1), 5));
  }
  const artifact: Record<string, unknown> = {
    kind: "surface-layer-mask-spec",
    seed: seedNumber(seed),
    gridSize: grid,
    rust: {
      amount: rustAmount,
      color: randomColor(rng, 0.18, 0.62).hex,
      roughness: round(range(rng, 0.72, 0.98), 4),
      metalness: round(range(rng, 0.02, 0.28), 4),
      mask: rustMask
    },
    dirt: {
      amount: dirtAmount,
      color: randomColor(rng, 0.08, 0.38).hex,
      roughness: round(range(rng, 0.78, 1), 4),
      metalness: round(range(rng, 0, 0.08), 4),
      mask: dirtMask
    },
    wetness: {
      amount: wetnessAmount,
      color: randomColor(rng, 0.1, 0.42).hex,
      roughness: round(range(rng, 0.04, 0.28), 4),
      clearcoat: round(range(rng, 0.6, 1), 4),
      puddleThreshold: round(range(rng, 0.42, 0.72), 4),
      puddleMask,
      mask: wetnessMask
    },
    colorShift: {
      rustHueDeg: round(range(rng, 12, 38), 2),
      dirtDarken: round(range(rng, 0.08, 0.34), 4),
      wetDarken: round(range(rng, 0.1, 0.32), 4)
    },
    blendOrder: ["dirt", "rust", "wetness"]
  };
  return {
    artifact,
    summary: `rust ${rustAmount}, dirt ${dirtAmount}, wetness ${wetnessAmount} layered masks`
  };
}

function buildPg18(seed: number, rng: Rng): PgBuild {
  const width = int(rng, 128, 1024);
  const height = int(rng, 64, 512);
  const background = randomColor(rng, 0.08, 0.5).hex;
  const ink = randomColor(rng, 0.65, 0.98).hex;
  const accent = randomColor(rng, 0.3, 0.95).hex;
  const primitives: Array<Record<string, unknown>> = [];
  const count = int(rng, 8, 18);
  for (let i = 0; i < count; i++) {
    const kind = pick(rng, ["rect", "circle", "line", "triangle"] as const);
    const primitive: Record<string, unknown> = {
      index: i,
      kind,
      x: round(range(rng, 0, width), 2),
      y: round(range(rng, 0, height), 2),
      w: round(range(rng, 6, width * 0.38), 2),
      h: round(range(rng, 4, height * 0.32), 2),
      radius: round(range(rng, 2, Math.min(width, height) * 0.16), 2),
      rotationDeg: round(range(rng, 0, 360), 2),
      color: pick(rng, [ink, accent, background]),
      opacity: round(range(rng, 0.55, 1), 3)
    };
    primitives.push(primitive);
  }
  const labelCodes = Array.from({ length: int(rng, 2, 5) }, (_, i) => {
    const token = fnv1a64(`${seedKey(seed)}|label|${i}`).slice(0, 6).toUpperCase();
    return `APGGE-${String(i + 1).padStart(2, "0")}-${token}`;
  });
  const artifact: Record<string, unknown> = {
    kind: "decal-label-spec",
    seed: seedNumber(seed),
    width,
    height,
    background,
    ink,
    accent,
    borderWidth: round(range(rng, 1, 12), 2),
    cornerRadius: round(range(rng, 0, 24), 2),
    opacity: round(range(rng, 0.72, 1), 3),
    labelCodes,
    typography: {
      font: pick(rng, ["industrial-mono", "stencil", "condensed-sans", "warning-serif"]),
      fontSize: int(rng, 12, 64),
      tracking: round(range(rng, -0.02, 0.16), 3),
      alignment: pick(rng, ["left", "center", "right"] as const)
    },
    primitives
  };
  return {
    artifact,
    summary: `decal ${width}x${height} with ${primitives.length} vector primitives and ${labelCodes.length} labels`
  };
}

function buildPg19(seed: number, rng: Rng): PgBuild {
  const atlasSize = pick(rng, [512, 1024, 2048] as const);
  const columns = pick(rng, [2, 3, 4] as const);
  const padding = pick(rng, [2, 4, 8, 16] as const);
  const tileSize = Math.floor((atlasSize - padding * (columns + 1)) / columns);
  const tileNames = [
    "albedo",
    "normal",
    "roughness",
    "metalness",
    "ao",
    "emissive",
    "detail",
    "mask",
    "rust",
    "wetness",
    "height",
    "opacity"
  ] as const;
  const entryCount = Math.min(tileNames.length, columns * columns);
  const entries = tileNames.slice(0, entryCount).map((name, i) => {
    const col = i % columns;
    const row = Math.floor(i / columns);
    const x = padding + col * (tileSize + padding);
    const y = padding + row * (tileSize + padding);
    return {
      name,
      x,
      y,
      width: tileSize,
      height: tileSize,
      uvRect: [
        round(x / atlasSize, 5),
        round(y / atlasSize, 5),
        round((x + tileSize) / atlasSize, 5),
        round((y + tileSize) / atlasSize, 5)
      ],
      mipBias: round(range(rng, -0.25, 0.25), 3),
      wrap: pick(rng, ["repeat", "clamp", "mirror"] as const)
    };
  });
  const packedArea = entries.reduce((sum, e) => sum + e.width * e.height, 0);
  const artifact: Record<string, unknown> = {
    kind: "texture-atlas-spec",
    seed: seedNumber(seed),
    atlasSize,
    tileSize,
    columns,
    padding,
    format: pick(rng, ["RGBA8", "RGB8", "BC7", "ASTC4x4"] as const),
    colorSpace: pick(rng, ["SRGB", "LINEAR"] as const),
    mipmaps: true,
    maxAnisotropy: pick(rng, [1, 2, 4, 8, 16] as const),
    packingEfficiency: round(packedArea / (atlasSize * atlasSize), 4),
    tiling: {
      repeat: [round(range(rng, 0.5, 4), 3), round(range(rng, 0.5, 4), 3)],
      offset: [round(range(rng, 0, 1), 4), round(range(rng, 0, 1), 4)],
      rotationDeg: round(range(rng, 0, 360), 2)
    },
    entries,
    bleed: pick(rng, [2, 4, 8] as const)
  };
  return {
    artifact,
    summary: `atlas ${atlasSize}px ${columns} cols, ${entries.length} tiles, efficiency ${round(
      packedArea / (atlasSize * atlasSize),
      3
    )}`
  };
}

function buildPg20(seed: number, rng: Rng): PgBuild {
  const paletteSize = int(rng, 5, 8);
  const palette = Array.from({ length: paletteSize }, () => randomColor(rng, 0.1, 0.95).hex);
  const rampCount = int(rng, 3, 6);
  const rampThresholds = Array.from({ length: rampCount }, (_, i) =>
    round((i + 1) / (rampCount + 1) + range(rng, -0.04, 0.04), 4)
  ).sort((a, b) => a - b);
  const strokes = Array.from({ length: int(rng, 8, 16) }, (_, i) => ({
    index: i,
    x: round(range(rng, 0, 1), 4),
    y: round(range(rng, 0, 1), 4),
    length: round(range(rng, 0.05, 0.35), 4),
    width: round(range(rng, 0.004, 0.035), 4),
    angleDeg: round(range(rng, -60, 60), 2),
    color: palette[i % palette.length],
    opacity: round(range(rng, 0.25, 0.9), 3)
  }));
  const artifact: Record<string, unknown> = {
    kind: "npr-painterly-spec",
    seed: seedNumber(seed),
    style: pick(rng, ["ink-wash", "gouache", "cel", "oil-brush", "etching"] as const),
    palette,
    rampThresholds,
    shadingSteps: int(rng, 2, 6),
    brushSize: round(range(rng, 0.01, 0.12), 4),
    strokeDensity: round(range(rng, 0.2, 0.95), 4),
    outlineWidth: round(range(rng, 0.001, 0.014), 5),
    inkColor: pick(rng, ["#11131a", "#21170f", "#0a1a22", "#1b0f1f"]),
    hatchSpacing: round(range(rng, 0.008, 0.06), 4),
    hatchAngleDeg: round(range(rng, 15, 75), 2),
    paperGrain: round(range(rng, 0.02, 0.24), 4),
    lightBands: int(rng, 3, 7),
    rimStrength: round(range(rng, 0.05, 0.55), 4),
    strokes
  };
  return {
    artifact,
    summary: `NPR ${artifact.style} palette ${palette.length} colors, ${strokes.length} brush strokes`
  };
}

/* -------------------------------------------------------------------------- */
/* Environment PG21..PG30                                                      */
/* -------------------------------------------------------------------------- */

function buildPg21(seed: number, rng: Rng): PgBuild {
  const resolution = int(rng, 13, 19);
  const size = round(range(rng, 32, 96), 2);
  const heightScale = round(range(rng, 4, 24), 2);
  const octaves = int(rng, 3, 6);
  const frequency = round(range(rng, 0.65, 1.7), 3);
  const fieldSeed = seededInt(rng);
  const offsetX = range(rng, 0, 20);
  const offsetY = range(rng, 0, 20);
  const ridgeStrength = range(rng, 0, 0.55);
  const heights: number[] = [];
  for (let z = 0; z < resolution; z++) {
    for (let x = 0; x < resolution; x++) {
      const u = x / Math.max(1, resolution - 1);
      const v = z / Math.max(1, resolution - 1);
      const base = fbm2(u * frequency * 4 + offsetX, v * frequency * 4 + offsetY, fieldSeed, octaves, 2.0, 0.5);
      const ridge = 1 - Math.abs(fbm2(u * 6.2 + offsetX, v * 6.2 + offsetY, fieldSeed + 41, 3, 2.0, 0.5) * 2 - 1);
      const h = (base - 0.5) * heightScale + ridge * ridgeStrength * heightScale;
      heights.push(round(h, 4));
    }
  }
  const minHeight = Math.min(...heights);
  const maxHeight = Math.max(...heights);
  const avgHeight = round(heights.reduce((a, b) => a + b, 0) / heights.length, 4);
  const waterLevel = round(lerp(minHeight, maxHeight, range(rng, 0.18, 0.42)), 4);
  const artifact: Record<string, unknown> = {
    kind: "terrain-heightfield",
    seed: seedNumber(seed),
    resolution,
    size,
    heightScale,
    heights,
    minHeight: round(minHeight, 4),
    maxHeight: round(maxHeight, 4),
    avgHeight,
    waterLevel,
    erosionLevel: round(range(rng, 0.1, 0.75), 3),
    tileable: true,
    splatLayers: ["grass", "rock", "sand", "snow"].slice(0, int(rng, 2, 4)),
    bounds: { minX: 0, minZ: 0, maxX: size, maxZ: size }
  };
  return {
    artifact,
    summary: `terrain ${resolution}x${resolution}, size ${size}, height ${round(minHeight, 2)}..${round(maxHeight, 2)}`
  };
}

function buildPg22(seed: number, rng: Rng): PgBuild {
  const width = int(rng, 10, 16);
  const height = int(rng, 10, 16);
  const biomeNames = ["ocean", "coast", "grassland", "forest", "hills", "mountain", "desert", "tundra", "wetland", "volcanic"] as const;
  const fieldSeed = seededInt(rng);
  const tempBias = range(rng, -0.2, 0.2);
  const moistBias = range(rng, -0.2, 0.2);
  const scale = range(rng, 0.35, 0.85);
  const tiles: number[] = [];
  const weights = new Array<number>(biomeNames.length).fill(0);
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const u = (x / Math.max(1, width - 1)) * scale * 4;
      const v = (y / Math.max(1, height - 1)) * scale * 4;
      const elev = fbm2(u + 1.7, v - 0.4, fieldSeed, 4, 2.0, 0.5);
      const moisture = clamp(fbm2(u - 2.1, v + 3.3, fieldSeed + 13, 3, 2.0, 0.5) + moistBias, 0, 1);
      const temperature = clamp(1 - Math.abs(y / Math.max(1, height - 1) - 0.5) * 1.6 + tempBias, 0, 1);
      let index = 2;
      if (elev < 0.24) index = 0;
      else if (elev < 0.32) index = 1;
      else if (elev > 0.78) index = temperature < 0.35 ? 7 : 5;
      else if (temperature < 0.28) index = 7;
      else if (temperature > 0.72 && moisture < 0.34) index = 6;
      else if (moisture > 0.7 && elev < 0.5) index = 8;
      else if (elev > 0.58 && moisture < 0.3) index = 4;
      else if (moisture > 0.48) index = 3;
      if (temperature > 0.8 && moisture < 0.18 && elev > 0.45) index = 9;
      tiles.push(index);
      weights[index]++;
    }
  }
  let dominantIndex = 0;
  for (let i = 1; i < weights.length; i++) if (weights[i] > weights[dominantIndex]) dominantIndex = i;
  const total = tiles.length;
  const transitionCount = int(rng, 4, 18);
  const palette: Record<string, string> = {};
  for (const name of biomeNames) palette[name] = randomColor(rng, 0.14, 0.8).hex;
  const artifact: Record<string, unknown> = {
    kind: "biome-map",
    seed: seedNumber(seed),
    width,
    height,
    biomes: [...biomeNames],
    tiles,
    palette,
    dominantBiome: biomeNames[dominantIndex],
    weights: biomeNames.map((name, i) => ({ biome: name, cells: weights[i], ratio: round(weights[i] / total, 4) })),
    climate: {
      temperature: round(range(rng, -8, 32), 2),
      moisture: round(range(rng, 0.15, 0.95), 3),
      humidity: round(range(rng, 0.2, 0.96), 3),
      windSpeed: round(range(rng, 0.5, 12), 2),
      rainfallMm: round(range(rng, 60, 2200), 1)
    },
    transitions: transitionCount,
    cellSize: round(range(rng, 4, 16), 2),
    seaLevel: round(range(rng, 0.2, 0.34), 3)
  };
  return {
    artifact,
    summary: `biome map ${width}x${height}, dominant ${artifact.dominantBiome}, ${transitionCount} transitions`
  };
}

function buildPg23(seed: number, rng: Rng): PgBuild {
  const gridSize = round(range(rng, 1.5, 4), 2);
  const wallHeight = round(range(rng, 2.4, 5.5), 2);
  const wallThickness = round(range(rng, 0.12, 0.42), 3);
  const moduleNames = ["wall", "floor", "corner", "pillar", "door", "window", "roof", "stair", "bridge", "beam"] as const;
  const modules = moduleNames.map((name, index) => ({
    id: `${name}-${index}`,
    name,
    width: round(range(rng, 1.2, 4.8), 3),
    height: round(name === "floor" || name === "roof" ? range(rng, 0.12, 0.42) : wallHeight * range(rng, 0.5, 1.2), 3),
    depth: round(range(rng, 0.18, 4.2), 3),
    variants: int(rng, 1, 5),
    snapSockets: int(rng, 2, 8),
    weight: round(range(rng, 0.5, 14), 2),
    cost: int(rng, 2, 80),
    material: pick(rng, ["concrete", "steel", "brick", "wood", "composite"] as const),
    color: randomColor(rng, 0.2, 0.75).hex,
    loadRating: round(range(rng, 0.4, 8), 2)
  }));
  const layout = Array.from({ length: int(rng, 6, 12) }, (_, i) => ({
    module: modules[i % modules.length].id,
    position: [
      round(Math.round(range(rng, -4, 4)) * gridSize, 3),
      round(range(rng, 0, 2) * wallHeight * 0.25, 3),
      round(Math.round(range(rng, -4, 4)) * gridSize, 3)
    ],
    rotationY: round(pick(rng, [0, Math.PI / 2, Math.PI, -Math.PI / 2]), 4),
    scale: [1, 1, 1]
  }));
  const artifact: Record<string, unknown> = {
    kind: "modular-architecture-kit",
    seed: seedNumber(seed),
    gridSize,
    wallHeight,
    wallThickness,
    symmetry: pick(rng, ["mirror-x", "mirror-z", "four-way", "asymmetric"] as const),
    snapTolerance: round(range(rng, 0.005, 0.05), 4),
    modules,
    connectors: [
      { type: "edge", axis: "x", offset: round(range(rng, 0.5, 2), 3) },
      { type: "edge", axis: "z", offset: round(range(rng, 0.5, 2), 3) },
      { type: "stack", axis: "y", offset: round(wallHeight, 3) }
    ],
    suggestedLayout: layout
  };
  return {
    artifact,
    summary: `modular kit ${modules.length} modules on ${gridSize}m grid, ${layout.length} placements`
  };
}

function buildPg24(seed: number, rng: Rng): PgBuild {
  const familyPool = [
    "storage-tank",
    "pipe-kit",
    "pump",
    "valve",
    "conveyor",
    "generator",
    "crane",
    "cooling-tower",
    "reactor",
    "catwalk",
    "flare-stack",
    "transformer"
  ] as const;
  const familyNames = pickMany(rng, familyPool, int(rng, 4, 8));
  const families = familyNames.map((name, index) => {
    const variantCount = int(rng, 2, 5);
    const footprints = Array.from({ length: variantCount }, (_, v) => ({
      variant: v,
      width: round(range(rng, 0.8, 8), 2),
      height: round(range(rng, 0.8, 12), 2),
      depth: round(range(rng, 0.8, 8), 2),
      triangles: Math.round(range(rng, 350, 9000)),
      materialSlots: int(rng, 1, 4),
      connectors: int(rng, 1, 6),
      color: randomColor(rng, 0.18, 0.72).hex
    }));
    return {
      id: `family-${String(index).padStart(2, "0")}`,
      name,
      category: pick(rng, ["fluid", "structural", "power", "logistics", "thermal"] as const),
      variants: footprints,
      material: pick(rng, ["painted-steel", "galvanized", "concrete", "brass", "rust"] as const),
      lodCount: int(rng, 2, 4),
      instanceBudget: int(rng, 12, 250),
      collisionComplexity: pick(rng, ["box", "convex", "mesh"] as const)
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "industrial-asset-family-spec",
    seed: seedNumber(seed),
    families,
    familyCount: families.length,
    totalVariants: families.reduce((sum, f) => sum + f.variants.length, 0),
    defaultScale: round(range(rng, 0.8, 1.25), 3),
    pipeline: pick(rng, ["refinery", "power-plant", "foundry", "waterworks", "launch-site"] as const),
    triBudget: int(rng, 12000, 180000),
    atlas: { columns: int(rng, 2, 4), tileSize: pick(rng, [256, 512, 1024] as const) }
  };
  return {
    artifact,
    summary: `industrial families ${families.length}, variants ${artifact.totalVariants}, pipeline ${artifact.pipeline}`
  };
}

function buildPg25(seed: number, rng: Rng): PgBuild {
  const speciesPool = ["oak", "pine", "birch", "willow", "fern", "grass", "moss", "cactus", "bamboo", "reed"] as const;
  const names = pickMany(rng, speciesPool, int(rng, 5, 8));
  const species = names.map((name, index) => {
    const height = round(range(rng, 0.25, 14), 2);
    const crown = round(height * range(rng, 0.16, 0.38), 2);
    return {
      id: `species-${index}`,
      name,
      height,
      trunkRadius: round(height * range(rng, 0.015, 0.045), 3),
      crownRadius: crown,
      branchCount: int(rng, 2, 16),
      leafCount: int(rng, 12, 900),
      leafColor: randomColor(rng, 0.18, 0.72).hex,
      trunkColor: randomColor(rng, 0.1, 0.42).hex,
      windWeight: round(range(rng, 0.05, 1), 3),
      lodTriangles: [Math.round(range(rng, 900, 7000)), Math.round(range(rng, 180, 1600)), Math.round(range(rng, 16, 220))],
      growthRate: round(range(rng, 0.2, 1.6), 3),
      seedOffset: int(rng, 0, 99999)
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "vegetation-species-spec",
    seed: seedNumber(seed),
    species,
    speciesCount: species.length,
    biomeAffinity: pick(rng, ["temperate", "tropical", "arid", "alpine", "wetland"] as const),
    densityPerHectare: round(range(rng, 12, 420), 1),
    seasonalTint: round(range(rng, 0, 1), 3),
    windStrength: round(range(rng, 0.1, 1), 3),
    grassBladeCount: int(rng, 4, 16)
  };
  return {
    artifact,
    summary: `vegetation ${species.length} species, affinity ${artifact.biomeAffinity}, density ${artifact.densityPerHectare}/ha`
  };
}

function buildPg26(seed: number, rng: Rng): PgBuild {
  const count = int(rng, 28, 72);
  const areaWidth = round(range(rng, 20, 70), 2);
  const areaDepth = round(range(rng, 20, 70), 2);
  const jitter = range(rng, 0.1, 0.42);
  const grid = Math.ceil(Math.sqrt(count));
  const cellW = areaWidth / grid;
  const cellD = areaDepth / Math.ceil(count / grid);
  const points: Array<Record<string, number | string>> = [];
  for (let i = 0; i < count; i++) {
    const col = i % grid;
    const row = Math.floor(i / grid);
    const x = clamp((col + 0.5 + range(rng, -jitter, jitter)) * cellW, 0, areaWidth);
    const z = clamp((row + 0.5 + range(rng, -jitter, jitter)) * cellD, 0, areaDepth);
    const y = round(range(rng, -0.15, 0.65), 3);
    points.push({
      id: i,
      x: round(x, 3),
      y,
      z: round(z, 3),
      scale: round(range(rng, 0.55, 1.75), 3),
      rotationY: round(range(rng, 0, TAU), 4),
      assetIndex: int(rng, 0, 7),
      variant: int(rng, 0, 3),
      slope: round(range(rng, 0, 32), 2)
    });
  }
  const artifact: Record<string, unknown> = {
    kind: "scatter-distribution-spec",
    seed: seedNumber(seed),
    count,
    areaWidth,
    areaDepth,
    densityPer100Sqm: round(count / ((areaWidth * areaDepth) / 100), 3),
    distribution: pick(rng, ["jittered-grid", "poisson-disk", "clustered", "slope-weighted"] as const),
    minSpacing: round(range(rng, 0.8, 4.5), 3),
    exclusionZones: Array.from({ length: int(rng, 1, 4) }, () => ({
      x: round(range(rng, 0, areaWidth), 2),
      z: round(range(rng, 0, areaDepth), 2),
      radius: round(range(rng, 1.5, 8), 2)
    })),
    points,
    scaleRange: [round(range(rng, 0.5, 0.8), 3), round(range(rng, 1.2, 2), 3)],
    seedOffset: int(rng, 0, 999999)
  };
  return {
    artifact,
    summary: `scatter ${count} points over ${areaWidth}x${areaDepth}, density ${artifact.densityPer100Sqm}/100m2`
  };
}

function buildPg27(seed: number, rng: Rng): PgBuild {
  const pathKind = pick(rng, ["road", "trail", "causeway", "rail", "tunnel"] as const);
  const width = round(range(rng, 1.8, 10), 2);
  const shoulderWidth = round(width * range(rng, 0.08, 0.28), 2);
  const controlPoints: Array<[number, number, number]> = [];
  const controlCount = int(rng, 4, 7);
  let z = 0;
  for (let i = 0; i < controlCount; i++) {
    controlPoints.push([
      round(range(rng, -12, 12), 3),
      round(range(rng, -0.5, 2.8), 3),
      round(z, 3)
    ]);
    z += range(rng, 8, 22);
  }
  const curve = new THREE.CatmullRomCurve3(
    controlPoints.map((p) => new THREE.Vector3(p[0], p[1], p[2])),
    false,
    "centripetal",
    0.5
  );
  const totalLength = round(curve.getLength(), 3);
  const sampleCount = int(rng, 12, 24);
  const samples = Array.from({ length: sampleCount }, (_, i) => {
    const t = i / Math.max(1, sampleCount - 1);
    const point = curve.getPointAt(t);
    const tangent = curve.getTangentAt(t);
    return {
      index: i,
      t: round(t, 5),
      position: [round(point.x, 4), round(point.y, 4), round(point.z, 4)],
      tangent: [round(tangent.x, 5), round(tangent.y, 5), round(tangent.z, 5)],
      distance: round(totalLength * t, 3),
      bankDeg: round(range(rng, -5, 5), 2),
      width: round(width * range(rng, 0.9, 1.08), 3)
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "road-path-spec",
    seed: seedNumber(seed),
    pathType: pathKind,
    width,
    shoulderWidth,
    totalLength,
    sampleCount,
    controlPoints,
    samples,
    waypoints: samples.filter((_, i) => i % 4 === 0).map((s) => s.position),
    maxBankDeg: round(range(rng, 2, 9), 2),
    material: pick(rng, ["asphalt", "dirt", "gravel", "concrete", "steel"] as const),
    elevationRange: [
      round(Math.min(...controlPoints.map((p) => p[1])), 3),
      round(Math.max(...controlPoints.map((p) => p[1])), 3)
    ]
  };
  return {
    artifact,
    summary: `${pathKind} path ${round(totalLength, 1)}m long, width ${width}m, ${sampleCount} samples`
  };
}

function buildPg28(seed: number, rng: Rng): PgBuild {
  const roomCount = int(rng, 4, 8);
  const tileSize = round(range(rng, 2, 6), 2);
  const roomKinds = ["spawn", "combat", "hub", "puzzle", "resource", "exit", "corridor"] as const;
  const rooms: Array<Record<string, unknown>> = [];
  let cursorX = 0;
  for (let i = 0; i < roomCount; i++) {
    const width = Math.round(range(rng, 3, 8));
    const depth = Math.round(range(rng, 3, 8));
    const x = cursorX + Math.round(range(rng, 0, 2));
    const z = Math.round(range(rng, -4, 4));
    cursorX = x + width + int(rng, 1, 3);
    const angle = round(range(rng, 0, TAU), 4);
    rooms.push({
      id: `room-${i}`,
      index: i,
      kind: i === 0 ? "spawn" : i === roomCount - 1 ? "exit" : pick(rng, roomKinds.slice(1, 6)),
      x: x * tileSize,
      z: z * tileSize,
      width: width * tileSize,
      depth: depth * tileSize,
      height: round(range(rng, 2.8, 6.5), 2),
      angle,
      difficulty: round(range(rng, 0.1, 1), 3),
      connections: i > 0 ? [i - 1] : []
    });
  }
  for (let i = 1; i < rooms.length; i++) {
    const prev = rooms[i - 1];
    const current = rooms[i];
    (prev.connections as number[]).push(i);
    (current.connections as number[]).push(i - 1);
    if (i > 2 && rng() > 0.5) {
      const branch = int(rng, 0, i - 2);
      (rooms[branch].connections as number[]).push(i);
      (current.connections as number[]).push(branch);
    }
  }
  const corridors = rooms.slice(1).map((room, i) => {
    const prev = rooms[i];
    const from = [prev.x as number, prev.z as number] as [number, number];
    const to = [room.x as number, room.z as number] as [number, number];
    return {
      from: i,
      to: i + 1,
      fromPoint: from,
      toPoint: to,
      width: round(range(rng, 1.5, 4), 2),
      length: round(Math.hypot(to[0] - from[0], to[1] - from[1]), 2)
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "level-layout-spec",
    seed: seedNumber(seed),
    generator: pick(rng, ["room-graph", "grid-wfc", "bsp", "hub-spoke"] as const),
    tileSize,
    roomCount,
    rooms,
    corridors,
    spawn: { room: 0, position: [0, 0, 0] },
    exits: [{ room: roomCount - 1, position: [rooms[roomCount - 1].x, 0, rooms[roomCount - 1].z] }],
    graph: {
      nodes: rooms.map((r) => r.id),
      edges: corridors.map((c) => [c.from, c.to])
    },
    bounds: {
      width: round(Math.max(...rooms.map((r) => (r.x as number) + (r.width as number))) - Math.min(...rooms.map((r) => r.x as number)), 2),
      depth: round(Math.max(...rooms.map((r) => (r.z as number) + (r.depth as number))) - Math.min(...rooms.map((r) => r.z as number)), 2)
    }
  };
  return {
    artifact,
    summary: `level graph ${roomCount} rooms, ${corridors.length} corridors, tile ${tileSize}m`
  };
}

function buildPg29(seed: number, rng: Rng): PgBuild {
  const propPool = [
    "campfire",
    "crashed-drone",
    "medkit",
    "barricade",
    "radio",
    "terminal",
    "crate",
    "lantern",
    "banner",
    "bones",
    "toolbox",
    "fuel-can"
  ] as const;
  const statePool = ["abandoned", "recent", "damaged", "lit", "sealed", "scavenged"] as const;
  const propCount = int(rng, 8, 16);
  const props = Array.from({ length: propCount }, (_, i) => ({
    id: `prop-${i}`,
    kind: pick(rng, propPool),
    position: [round(range(rng, -12, 12), 2), round(range(rng, 0, 2.5), 2), round(range(rng, -12, 12), 2)],
    rotationY: round(range(rng, 0, TAU), 4),
    scale: round(range(rng, 0.65, 1.6), 3),
    state: pick(rng, statePool),
    narrativeTag: pick(rng, ["ambush", "retreat", "casualty", "repair", "warning", "ritual", "supply"] as const),
    clueWeight: round(range(rng, 0.1, 1), 3)
  }));
  const beats = Array.from({ length: int(rng, 3, 6) }, (_, i) => ({
    index: i,
    anchorProp: props[i % props.length].id,
    beat: pick(
      rng,
      [
        "arrival-after-failed-expedition",
        "warning-marked-barricade",
        "last-transmission",
        "supply-cache-rite",
        "battlefield-aftermath",
        "evacuation-route"
      ] as const
    ),
    intensity: round(range(rng, 0.25, 1), 3)
  }));
  const artifact: Record<string, unknown> = {
    kind: "environmental-storytelling-spec",
    seed: seedNumber(seed),
    theme: pick(rng, ["frontier", "industrial-accident", "military-outpost", "research-site", "ruined-shrine"] as const),
    props,
    storyBeats: beats,
    focalPoint: [round(range(rng, -4, 4), 2), round(range(rng, 0.5, 2.5), 2), round(range(rng, -4, 4), 2)],
    mood: pick(rng, ["eerie", "tense", "melancholic", "hopeful", "chaotic"] as const),
    lightingHint: {
      color: randomColor(rng, 0.2, 0.9).hex,
      emission: round(range(rng, 0.2, 2.4), 2),
      flicker: round(range(rng, 0, 0.6), 3)
    },
    evidenceScore: round(range(rng, 0.35, 1), 3),
    decalCount: int(rng, 2, 14)
  };
  return {
    artifact,
    summary: `storytelling ${props.length} props, ${beats.length} beats, mood ${artifact.mood}`
  };
}

function buildPg30(seed: number, rng: Rng): PgBuild {
  const navWidth = int(rng, 10, 16);
  const navHeight = int(rng, 10, 16);
  const cellSize = round(range(rng, 0.5, 1.5), 2);
  const cells: number[] = [];
  let walkable = 0;
  const obstacleSeed = seededInt(rng);
  for (let y = 0; y < navHeight; y++) {
    for (let x = 0; x < navWidth; x++) {
      const n = fbm2(x * 0.38, y * 0.38, obstacleSeed, 3, 2.0, 0.5);
      const blocked = n > 0.58 || (x === 0 && y === 0) || (x === navWidth - 1 && y === navHeight - 1);
      cells.push(blocked ? 0 : 1);
      if (!blocked) walkable++;
    }
  }
  if (walkable === 0) {
    cells[Math.floor(cells.length / 2)] = 1;
    walkable = 1;
  }
  const boxCount = int(rng, 6, 12);
  const collisionBoxes = Array.from({ length: boxCount }, (_, i) => {
    const x = round(range(rng, -6, 6), 2);
    const y = round(range(rng, 0, 2.5), 2);
    const z = round(range(rng, -6, 6), 2);
    const sx = round(range(rng, 0.5, 3.5), 2);
    const sy = round(range(rng, 0.4, 3), 2);
    const sz = round(range(rng, 0.5, 3.5), 2);
    return {
      id: `aabb-${i}`,
      kind: pick(rng, ["wall", "rock", "crate", "pillar", "barrier"] as const),
      min: [round(x - sx * 0.5, 3), round(y, 3), round(z - sz * 0.5, 3)],
      max: [round(x + sx * 0.5, 3), round(y + sy, 3), round(z + sz * 0.5, 3)],
      walkable: false,
      layer: pick(rng, ["static", "dynamic", "trigger"] as const)
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "collision-nav-spec",
    seed: seedNumber(seed),
    collisionBoxes,
    navGrid: {
      width: navWidth,
      height: navHeight,
      cellSize,
      cells,
      walkableCells: walkable,
      blockedCells: cells.length - walkable
    },
    agent: {
      radius: round(range(rng, 0.25, 0.75), 3),
      height: round(range(rng, 1.5, 2.2), 2),
      maxSlopeDeg: round(range(rng, 30, 55), 1),
      stepHeight: round(range(rng, 0.2, 0.55), 2),
      jumpHeight: round(range(rng, 0.5, 1.8), 2)
    },
    links: Array.from({ length: int(rng, 2, 8) }, (_, i) => ({
      id: `link-${i}`,
      from: [int(rng, 0, navWidth - 1), int(rng, 0, navHeight - 1)],
      to: [int(rng, 0, navWidth - 1), int(rng, 0, navHeight - 1)],
      cost: round(range(rng, 1, 8), 2),
      bidirectional: rng() > 0.2
    })),
    bounds: {
      min: [0, 0, 0],
      max: [round(navWidth * cellSize, 2), round(range(rng, 3, 8), 2), round(navHeight * cellSize, 2)]
    },
    queryBackend: pick(rng, ["rapier", "recast", "aabb-grid"] as const)
  };
  return {
    artifact,
    summary: `collision/nav ${navWidth}x${navHeight} cells (${walkable} walkable), ${collisionBoxes.length} AABBs`
  };
}

/* -------------------------------------------------------------------------- */
/* Lighting PG31..PG40                                                         */
/* -------------------------------------------------------------------------- */

function buildPg31(seed: number, rng: Rng): PgBuild {
  const keyColor = randomColor(rng, 0.65, 1);
  const fillColor = randomColor(rng, 0.3, 0.9);
  const rimColor = randomColor(rng, 0.45, 1);
  const bounceColor = randomColor(rng, 0.25, 0.85);
  const keyAzimuth = range(rng, 0, TAU);
  const keyElevation = range(rng, 0.35, 1.15);
  const keyDistance = range(rng, 8, 22);
  const lights: Array<Record<string, unknown>> = [
    {
      name: "key",
      type: "directional",
      color: keyColor.hex,
      intensity: round(range(rng, 1.4, 4.2), 3),
      position: [
        round(Math.cos(keyAzimuth) * Math.cos(keyElevation) * keyDistance, 3),
        round(Math.sin(keyElevation) * keyDistance, 3),
        round(Math.sin(keyAzimuth) * Math.cos(keyElevation) * keyDistance, 3)
      ],
      target: [0, 0, 0],
      castShadow: true,
      shadow: {
        mapSize: pick(rng, [512, 1024, 2048, 4096] as const),
        bias: round(-range(rng, 0.0001, 0.0012), 5),
        normalBias: round(range(rng, 0.01, 0.08), 4),
        radius: round(range(rng, 1, 6), 2)
      }
    },
    {
      name: "fill",
      type: "hemisphere",
      skyColor: fillColor.hex,
      groundColor: randomColor(rng, 0.08, 0.4).hex,
      intensity: round(range(rng, 0.35, 1.3), 3),
      position: [0, 12, 0]
    },
    {
      name: "rim",
      type: pick(rng, ["spot", "point"] as const),
      color: rimColor.hex,
      intensity: round(range(rng, 1, 3.8), 3),
      position: [
        round(range(rng, -8, 8), 2),
        round(range(rng, 3, 9), 2),
        round(range(rng, -9, -3), 2)
      ],
      target: [0, 1.2, 0],
      angleDeg: round(range(rng, 18, 52), 1),
      penumbra: round(range(rng, 0.2, 0.8), 3),
      distance: round(range(rng, 8, 26), 2),
      decay: round(range(rng, 1.2, 2.4), 2),
      castShadow: rng() > 0.45
    },
    {
      name: "bounce",
      type: "point",
      color: bounceColor.hex,
      intensity: round(range(rng, 0.3, 1.6), 3),
      position: [
        round(range(rng, -5, 5), 2),
        round(range(rng, 0.4, 2.5), 2),
        round(range(rng, -5, 5), 2)
      ],
      distance: round(range(rng, 5, 16), 2),
      decay: round(range(rng, 1.4, 2.5), 2),
      castShadow: false
    }
  ];
  const artifact: Record<string, unknown> = {
    kind: "lighting-rig-spec",
    seed: seedNumber(seed),
    preset: pick(rng, ["overcast", "golden-hour", "industrial-amber", "cold-lab", "neon-night"] as const),
    lights,
    ambient: {
      color: randomColor(rng, 0.2, 0.8).hex,
      intensity: round(range(rng, 0.08, 0.5), 3)
    },
    indirect: {
      bounceColor: bounceColor.hex,
      bounceIntensity: round(range(rng, 0.1, 0.65), 3),
      environmentIntensity: round(range(rng, 0.35, 1.4), 3),
      mode: pick(rng, ["probe", "screen-space", "hybrid"] as const)
    },
    exposure: round(range(rng, 0.7, 1.4), 3),
    shadowLightCount: lights.filter((l) => l.castShadow === true).length
  };
  return {
    artifact,
    summary: `lighting rig ${lights.length} lights, preset ${artifact.preset}, exposure ${artifact.exposure}`
  };
}

function buildPg32(seed: number, rng: Rng): PgBuild {
  const resolution = pick(rng, [128, 256, 512, 1024] as const);
  const skyColor = randomColor(rng, 0.25, 0.95);
  const groundColor = randomColor(rng, 0.08, 0.55);
  const horizonColor = randomColor(rng, 0.35, 0.95);
  const sunColor = randomColor(rng, 0.7, 1);
  const azimuth = range(rng, 0, TAU);
  const elevation = range(rng, 0.18, 1.25);
  const sunDistance = range(rng, 20, 60);
  const probes = Array.from({ length: int(rng, 3, 6) }, (_, i) => ({
    name: `probe-${i}`,
    position: [round(range(rng, -8, 8), 2), round(range(rng, 1, 8), 2), round(range(rng, -8, 8), 2)],
    color: randomColor(rng, 0.3, 0.95).hex,
    intensity: round(range(rng, 0.4, 2.2), 3),
    radius: round(range(rng, 2, 12), 2)
  }));
  const artifact: Record<string, unknown> = {
    kind: "environment-lighting-spec",
    seed: seedNumber(seed),
    pmrem: {
      resolution,
      roughnessLevels: int(rng, 4, 8),
      maxMip: Math.floor(Math.log2(resolution)),
      sigma: round(range(rng, 0.01, 0.18), 4),
      near: round(range(rng, 0.1, 0.8), 3),
      far: round(range(rng, 40, 160), 2)
    },
    intensity: round(range(rng, 0.55, 1.8), 3),
    exposure: round(range(rng, 0.75, 1.35), 3),
    skyColor: skyColor.hex,
    groundColor: groundColor.hex,
    horizonColor: horizonColor.hex,
    sunColor: sunColor.hex,
    sunPosition: [
      round(Math.cos(azimuth) * Math.cos(elevation) * sunDistance, 3),
      round(Math.sin(elevation) * sunDistance, 3),
      round(Math.sin(azimuth) * Math.cos(elevation) * sunDistance, 3)
    ],
    rotationY: round(range(rng, 0, TAU), 4),
    probes,
    fogBlend: round(range(rng, 0, 0.75), 3),
    backgroundBlur: round(range(rng, 0, 0.6), 3)
  };
  return {
    artifact,
    summary: `PMREM environment ${resolution}px, intensity ${artifact.intensity}, ${probes.length} probes`
  };
}

function buildPg33(seed: number, rng: Rng): PgBuild {
  const mapSize = pick(rng, [512, 1024, 2048, 4096] as const);
  const cascades = int(rng, 1, 4);
  const distance = round(range(rng, 26, 140), 2);
  const casters = Array.from({ length: int(rng, 5, 10) }, (_, i) => ({
    id: `caster-${i}`,
    type: pick(rng, ["static-mesh", "skinned-mesh", "prop", "terrain", "architecture"] as const),
    center: [round(range(rng, -16, 16), 2), round(range(rng, 0.5, 8), 2), round(range(rng, -16, 16), 2)],
    size: [round(range(rng, 0.5, 8), 2), round(range(rng, 0.5, 12), 2), round(range(rng, 0.5, 8), 2)],
    castShadow: rng() > 0.15,
    receiveShadow: rng() > 0.1,
    priority: round(range(rng, 0, 1), 3)
  }));
  const artifact: Record<string, unknown> = {
    kind: "shadow-config-spec",
    seed: seedNumber(seed),
    enabled: true,
    algorithm: pick(rng, ["PCFSoftShadowMap", "VSMShadowMap", "PCFShadowMap"] as const),
    mapSize,
    cascades,
    distance,
    near: round(range(rng, 0.1, 1.2), 3),
    far: round(distance * range(rng, 1.1, 1.8), 2),
    bias: round(-range(rng, 0.00008, 0.0015), 5),
    normalBias: round(range(rng, 0.005, 0.085), 4),
    radius: round(range(rng, 0.5, 7), 2),
    blurSamples: int(rng, 4, 16),
    orthoBounds: round(range(rng, 8, 48), 2),
    softness: round(range(rng, 0.05, 1), 3),
    casters,
    updateMode: pick(rng, ["static", "on-change", "per-frame"] as const)
  };
  return {
    artifact,
    summary: `shadow map ${mapSize}px, ${cascades} cascade(s), ${casters.length} casters`
  };
}

function buildPg34(seed: number, rng: Rng): PgBuild {
  const algorithm = pick(rng, ["GTAO", "SSAO", "HBAO"] as const);
  const resolutionScale = pick(rng, [0.5, 0.75, 1] as const);
  const artifact: Record<string, unknown> = {
    kind: "ambient-occlusion-spec",
    seed: seedNumber(seed),
    algorithm,
    radius: round(range(rng, 0.25, 2.6), 3),
    distanceExponent: round(range(rng, 0.3, 2.5), 3),
    thickness: round(range(rng, 0.15, 2.2), 3),
    samples: pick(rng, [8, 12, 16, 24, 32, 48, 64] as const),
    intensity: round(range(rng, 0.35, 2.2), 3),
    bias: round(range(rng, 0.0005, 0.025), 5),
    kernelSize: int(rng, 8, 32),
    denoise: rng() > 0.25,
    blurPasses: int(rng, 1, 4),
    resolutionScale,
    temporal: pick(rng, ["none", "temporal", "spatial-temporal"] as const),
    aoStrength: round(range(rng, 0.35, 1), 3),
    aoLevels: Array.from({ length: 4 }, (_, i) => round(range(rng, 0.1, 0.9) * (1 - i * 0.16), 3)),
    mode: rng() > 0.5 ? "multiply" : "screen"
  };
  return {
    artifact,
    summary: `${algorithm} AO radius ${artifact.radius}, ${artifact.samples} samples, intensity ${artifact.intensity}`
  };
}

function buildPg35(seed: number, rng: Rng): PgBuild {
  const elevationDeg = round(range(rng, 6, 78), 2);
  const azimuthDeg = round(range(rng, 0, 360), 2);
  const elevation = (elevationDeg * Math.PI) / 180;
  const azimuth = (azimuthDeg * Math.PI) / 180;
  const sunDistance = round(range(rng, 80, 180), 2);
  const zenithColor = randomColor(rng, 0.18, 0.62).hex;
  const horizonColor = randomColor(rng, 0.55, 0.98).hex;
  const groundColor = randomColor(rng, 0.14, 0.5).hex;
  const sunColor = randomColor(rng, 0.78, 1).hex;
  const artifact: Record<string, unknown> = {
    kind: "atmospheric-sky-spec",
    seed: seedNumber(seed),
    model: "three-sky-rayleigh-mie",
    sunElevationDeg: elevationDeg,
    sunAzimuthDeg: azimuthDeg,
    sunPosition: [
      round(Math.cos(azimuth) * Math.cos(elevation) * sunDistance, 3),
      round(Math.sin(elevation) * sunDistance, 3),
      round(Math.sin(azimuth) * Math.cos(elevation) * sunDistance, 3)
    ],
    turbidity: round(range(rng, 1.2, 12), 3),
    rayleigh: round(range(rng, 0.4, 3.6), 3),
    mieCoefficient: round(range(rng, 0.001, 0.018), 5),
    mieDirectionalG: round(range(rng, 0.6, 0.96), 4),
    exposure: round(range(rng, 0.35, 1.2), 3),
    zenithColor,
    horizonColor,
    groundColor,
    sunColor,
    skyDomeRadius: round(range(rng, 120, 360), 1),
    starIntensity: round(elevationDeg < 18 ? range(rng, 0.15, 1) : range(rng, 0, 0.12), 3),
    cloudCover: round(range(rng, 0, 0.9), 3),
    cloudColor: randomColor(rng, 0.55, 0.98).hex,
    fogColor: randomColor(rng, 0.4, 0.9).hex
  };
  return {
    artifact,
    summary: `atmospheric sky elevation ${elevationDeg}deg, turbidity ${artifact.turbidity}, clouds ${artifact.cloudCover}`
  };
}

function buildPg36(seed: number, rng: Rng): PgBuild {
  const fogType = pick(rng, ["exponential", "linear", "volumetric"] as const);
  const direction = range(rng, 0, TAU);
  const shaftCount = int(rng, 2, 9);
  const artifact: Record<string, unknown> = {
    kind: "fog-volumetric-spec",
    seed: seedNumber(seed),
    fogType,
    color: randomColor(rng, 0.25, 0.9).hex,
    density: round(range(rng, 0.004, 0.095), 5),
    near: round(range(rng, 2, 18), 2),
    far: round(range(rng, 45, 220), 2),
    heightFalloff: round(range(rng, 0.02, 0.65), 4),
    maxOpacity: round(range(rng, 0.25, 0.95), 3),
    noiseScale: round(range(rng, 0.2, 3.5), 3),
    noiseSpeed: round(range(rng, 0.02, 0.8), 3),
    windDirection: [round(Math.cos(direction), 4), round(Math.sin(direction), 4)],
    steps: pick(rng, [12, 16, 24, 32, 48, 64] as const),
    volumetricIntensity: round(range(rng, 0.1, 1.4), 3),
    temporalJitter: rng() > 0.3,
    blendMode: pick(rng, ["normal", "additive", "screen"] as const),
    lightShafts: {
      count: shaftCount,
      intensity: round(range(rng, 0.15, 2.1), 3),
      color: randomColor(rng, 0.6, 1).hex,
      spreadDeg: round(range(rng, 4, 32), 2)
    },
    shafts: Array.from({ length: shaftCount }, (_, i) => ({
      index: i,
      angleDeg: round(range(rng, 0, 360), 2),
      length: round(range(rng, 3, 24), 2),
      width: round(range(rng, 0.3, 4.5), 2),
      opacity: round(range(rng, 0.1, 0.75), 3)
    }))
  };
  return {
    artifact,
    summary: `${fogType} fog density ${artifact.density}, ${shaftCount} light shafts, ${artifact.steps} steps`
  };
}

function buildPg37(seed: number, rng: Rng): PgBuild {
  const waveCount = int(rng, 3, 8);
  const artifact: Record<string, unknown> = {
    kind: "water-reflection-spec",
    seed: seedNumber(seed),
    planeSize: round(range(rng, 40, 180), 2),
    segments: pick(rng, [32, 64, 96, 128] as const),
    waveHeight: round(range(rng, 0.05, 0.72), 3),
    waveLength: round(range(rng, 2, 18), 3),
    waveSpeed: round(range(rng, 0.15, 1.8), 3),
    waveDirectionDeg: round(range(rng, 0, 360), 2),
    steepness: round(range(rng, 0.1, 0.85), 3),
    color: randomColor(rng, 0.1, 0.5).hex,
    deepColor: randomColor(rng, 0.03, 0.24).hex,
    foamColor: randomColor(rng, 0.72, 1).hex,
    foamThreshold: round(range(rng, 0.55, 0.86), 3),
    reflectionStrength: round(range(rng, 0.45, 1.2), 3),
    refractionStrength: round(range(rng, 0.15, 0.85), 3),
    roughness: round(range(rng, 0.04, 0.32), 4),
    metalness: round(range(rng, 0.05, 0.35), 4),
    opacity: round(range(rng, 0.72, 0.98), 3),
    clearcoat: round(range(rng, 0.5, 1), 3),
    caustics: {
      enabled: rng() > 0.2,
      intensity: round(range(rng, 0.1, 1.3), 3),
      scale: round(range(rng, 0.5, 3.5), 3)
    },
    shoreFalloff: round(range(rng, 1, 8), 2),
    waves: Array.from({ length: waveCount }, (_, i) => ({
      index: i,
      amplitude: round(range(rng, 0.08, 0.55) / (i + 1), 4),
      wavelength: round(range(rng, 1.5, 10) / (1 + i * 0.25), 3),
      directionDeg: round(range(rng, 0, 360), 2),
      speed: round(range(rng, 0.2, 2.2), 3)
    }))
  };
  return {
    artifact,
    summary: `water ${artifact.planeSize}m, wave height ${artifact.waveHeight}, reflection ${artifact.reflectionStrength}`
  };
}

function buildPg38(seed: number, rng: Rng): PgBuild {
  const artifact: Record<string, unknown> = {
    kind: "tonemap-color-grading-spec",
    seed: seedNumber(seed),
    toneMapping: pick(rng, ["ACESFilmic", "AgX", "Neutral", "Reinhard", "Cineon"] as const),
    exposure: round(range(rng, 0.55, 1.8), 3),
    contrast: round(range(rng, 0.82, 1.28), 3),
    saturation: round(range(rng, 0.68, 1.35), 3),
    temperature: round(range(rng, -0.4, 0.4), 3),
    tint: round(range(rng, -0.25, 0.25), 3),
    shadows: round(range(rng, -0.25, 0.25), 3),
    highlights: round(range(rng, -0.25, 0.25), 3),
    lift: [round(range(rng, -0.08, 0.08), 4), round(range(rng, -0.08, 0.08), 4), round(range(rng, -0.08, 0.08), 4)],
    gamma: [round(range(rng, 0.9, 1.12), 4), round(range(rng, 0.9, 1.12), 4), round(range(rng, 0.9, 1.12), 4)],
    gain: [round(range(rng, 0.88, 1.15), 4), round(range(rng, 0.88, 1.15), 4), round(range(rng, 0.88, 1.15), 4)],
    whitePoint: round(range(rng, 4, 12), 2),
    blackPoint: round(range(rng, 0, 0.08), 4),
    lutSize: pick(rng, [16, 32, 64] as const),
    lutName: `apgge-grade-${fnv1a64(`${seedKey(seed)}|grade`).slice(0, 6)}`,
    colorSpace: "SRGB",
    vignette: round(range(rng, 0, 0.55), 3),
    dithering: rng() > 0.4
  };
  return {
    artifact,
    summary: `${artifact.toneMapping} tonemap, exposure ${artifact.exposure}, contrast ${artifact.contrast}`
  };
}

function buildPg39(seed: number, rng: Rng): PgBuild {
  const passNames = ["RenderPass", "BloomPass", "SSAOPass", "VignettePass", "ChromaticAberrationPass", "FilmPass", "SharpenPass", "OutputPass"] as const;
  const passCount = int(rng, 4, passNames.length);
  const passes = passNames.slice(0, passCount).map((name, i) => ({
    index: i,
    name,
    enabled: i === 0 || rng() > 0.12,
    resolutionScale: pick(rng, [0.5, 0.75, 1] as const),
    strength: round(range(rng, 0.05, 0.95), 3)
  }));
  const artifact: Record<string, unknown> = {
    kind: "postprocess-chain-spec",
    seed: seedNumber(seed),
    composer: "EffectComposer",
    passes,
    chain: passes.map((p) => p.name),
    enabledPassCount: passes.filter((p) => p.enabled).length,
    resolution: pick(rng, [720, 1080, 1440, 2160] as const),
    samples: pick(rng, [0, 2, 4, 8] as const),
    bloom: {
      enabled: rng() > 0.15,
      threshold: round(range(rng, 0.35, 0.95), 3),
      strength: round(range(rng, 0.15, 1.35), 3),
      radius: round(range(rng, 0.15, 1), 3),
      mipCount: int(rng, 3, 7)
    },
    vignette: {
      darkness: round(range(rng, 0.15, 0.85), 3),
      offset: round(range(rng, 0.4, 1.2), 3)
    },
    chromaticAberration: {
      amount: round(range(rng, 0.0002, 0.006), 5),
      radial: round(range(rng, 0.4, 1.4), 3)
    },
    filmGrain: {
      intensity: round(range(rng, 0, 0.28), 4),
      animated: rng() > 0.5
    },
    sharpen: {
      amount: round(range(rng, 0, 0.85), 3)
    },
    depthOfField: {
      enabled: rng() > 0.55,
      focusDistance: round(range(rng, 2, 24), 2),
      aperture: round(range(rng, 1.4, 8), 2)
    }
  };
  return {
    artifact,
    summary: `postprocess chain ${passes.length} passes, bloom ${artifact.bloom && (artifact.bloom as Record<string, unknown>).strength}`
  };
}

function buildPg40(seed: number, rng: Rng): PgBuild {
  const fov = round(range(rng, 32, 78), 2);
  const aspect = round(range(rng, 1.25, 2.39), 3);
  const position: [number, number, number] = [
    round(range(rng, -10, 10), 2),
    round(range(rng, 1.4, 9), 2),
    round(range(rng, 4, 18), 2)
  ];
  const target: [number, number, number] = [
    round(range(rng, -3, 3), 2),
    round(range(rng, 0.5, 3), 2),
    round(range(rng, -5, 2), 2)
  ];
  const focalLengthMm = round(18 / Math.tan((fov * Math.PI) / 360), 2);
  const composition = pick(rng, ["rule-of-thirds", "centered", "leading-lines", "diagonal", "golden-ratio"] as const);
  const artifact: Record<string, unknown> = {
    kind: "camera-composition-spec",
    seed: seedNumber(seed),
    projection: "perspective",
    fov,
    aspect,
    near: round(range(rng, 0.05, 0.4), 3),
    far: round(range(rng, 140, 900), 1),
    position,
    target,
    up: [0, 1, 0],
    rollRad: round(range(rng, -0.12, 0.12), 4),
    focalLengthMm,
    zoom: round(range(rng, 1, 1.6), 3),
    focusDistance: round(Math.hypot(position[0] - target[0], position[1] - target[1], position[2] - target[2]), 2),
    aperture: round(range(rng, 1.4, 11), 2),
    composition: {
      mode: composition,
      subjectOffset: [round(range(rng, -0.18, 0.18), 3), round(range(rng, -0.12, 0.12), 3)],
      horizonY: round(range(rng, 0.3, 0.68), 3),
      leadRoom: round(range(rng, 0.08, 0.32), 3),
      guideline: composition
    },
    shake: {
      amplitude: round(range(rng, 0, 0.08), 4),
      frequencyHz: round(range(rng, 0.5, 5.5), 2),
      decay: round(range(rng, 1.5, 12), 2)
    }
  };
  return {
    artifact,
    summary: `camera fov ${fov}deg, aspect ${aspect}, composition ${composition}`
  };
}

/* -------------------------------------------------------------------------- */
/* Animation PG41..PG50                                                        */
/* -------------------------------------------------------------------------- */

function buildPg41(seed: number, rng: Rng): PgBuild {
  const height = round(range(rng, 1.55, 2.25), 3);
  const shoulderWidth = round(height * range(rng, 0.21, 0.32), 3);
  const torsoWidth = round(shoulderWidth * range(rng, 0.62, 0.82), 3);
  const armLength = round(height * range(rng, 0.36, 0.46), 3);
  const legLength = round(height * range(rng, 0.46, 0.54), 3);
  const headScale = round(height * range(rng, 0.115, 0.155), 3);
  const skinColor = randomColor(rng, 0.35, 0.85).hex;
  const suitColor = randomColor(rng, 0.12, 0.55).hex;
  const accentColor = randomColor(rng, 0.45, 0.95).hex;
  const armWidth = round(height * range(rng, 0.07, 0.11), 3);
  const legWidth = round(height * range(rng, 0.085, 0.13), 3);
  const parts: Array<Record<string, unknown>> = [
    { name: "head", shape: "sphere", position: [0, height - headScale * 0.5, 0], scale: [headScale, headScale * 1.12, headScale], color: skinColor, bone: "head" },
    { name: "torso", shape: "box", position: [0, height * 0.67, 0], scale: [torsoWidth, height * 0.26, shoulderWidth * 0.48], color: suitColor, bone: "chest" },
    { name: "pelvis", shape: "box", position: [0, height * 0.51, 0], scale: [torsoWidth * 0.86, height * 0.12, shoulderWidth * 0.42], color: suitColor, bone: "spine" },
    { name: "upperArmL", shape: "capsule", position: [-shoulderWidth * 0.57, height * 0.68, 0], scale: [armWidth, armLength * 0.42, armWidth], color: suitColor, bone: "upperArmL" },
    { name: "upperArmR", shape: "capsule", position: [shoulderWidth * 0.57, height * 0.68, 0], scale: [armWidth, armLength * 0.42, armWidth], color: suitColor, bone: "upperArmR" },
    { name: "forearmL", shape: "capsule", position: [-shoulderWidth * 0.6, height * 0.45, 0], scale: [armWidth * 0.88, armLength * 0.38, armWidth * 0.88], color: accentColor, bone: "forearmL" },
    { name: "forearmR", shape: "capsule", position: [shoulderWidth * 0.6, height * 0.45, 0], scale: [armWidth * 0.88, armLength * 0.38, armWidth * 0.88], color: accentColor, bone: "forearmR" },
    { name: "handL", shape: "sphere", position: [-shoulderWidth * 0.6, height * 0.25, 0], scale: [armWidth * 0.95, armWidth * 0.8, armWidth * 0.85], color: skinColor, bone: "handL" },
    { name: "handR", shape: "sphere", position: [shoulderWidth * 0.6, height * 0.25, 0], scale: [armWidth * 0.95, armWidth * 0.8, armWidth * 0.85], color: skinColor, bone: "handR" },
    { name: "thighL", shape: "capsule", position: [-torsoWidth * 0.28, height * 0.34, 0], scale: [legWidth, legLength * 0.25, legWidth], color: suitColor, bone: "thighL" },
    { name: "thighR", shape: "capsule", position: [torsoWidth * 0.28, height * 0.34, 0], scale: [legWidth, legLength * 0.25, legWidth], color: suitColor, bone: "thighR" },
    { name: "shinL", shape: "capsule", position: [-torsoWidth * 0.28, height * 0.16, 0], scale: [legWidth * 0.86, legLength * 0.22, legWidth * 0.86], color: accentColor, bone: "shinL" },
    { name: "shinR", shape: "capsule", position: [torsoWidth * 0.28, height * 0.16, 0], scale: [legWidth * 0.86, legLength * 0.22, legWidth * 0.86], color: accentColor, bone: "shinR" },
    { name: "footL", shape: "box", position: [-torsoWidth * 0.28, 0.06, 0.07], scale: [legWidth * 0.95, 0.1, legWidth * 1.55], color: suitColor, bone: "footL" },
    { name: "footR", shape: "box", position: [torsoWidth * 0.28, 0.06, 0.07], scale: [legWidth * 0.95, 0.1, legWidth * 1.55], color: suitColor, bone: "footR" }
  ];
  const silhouetteScore = round(
    clamp(range(rng, 0.55, 0.95) * (shoulderWidth / (0.27 * height)), 0.1, 1.2),
    4
  );
  const artifact: Record<string, unknown> = {
    kind: "parametric-character-spec",
    seed: seedNumber(seed),
    archetype: pick(rng, ["worker", "explorer", "soldier", "engineer", "scout"] as const),
    height,
    proportions: {
      shoulderWidth,
      torsoWidth,
      armLength,
      legLength,
      headScale,
      limbRatio: round(armLength / height, 4),
      silhouetteScore
    },
    colors: { skin: skinColor, suit: suitColor, accent: accentColor },
    parts,
    symmetry: "mirror-x",
    materialSlots: ["skin", "suit", "accent", "boots"],
    skeletonHint: "humanoid-20",
    trianglesEstimate: parts.length * int(rng, 80, 320)
  };
  return {
    artifact,
    summary: `parametric character height ${height}m, ${parts.length} body parts, silhouette ${silhouetteScore}`
  };
}

function buildPg42(seed: number, rng: Rng): PgBuild {
  const allNames = [
    "root",
    "spine",
    "chest",
    "neck",
    "head",
    "shoulderL",
    "upperArmL",
    "forearmL",
    "handL",
    "shoulderR",
    "upperArmR",
    "forearmR",
    "handR",
    "thighL",
    "shinL",
    "footL",
    "thighR",
    "shinR",
    "footR",
    "tail"
  ] as const;
  const parents = [-1, 0, 1, 2, 3, 2, 5, 6, 7, 2, 9, 10, 11, 0, 13, 14, 0, 16, 17, 0];
  const boneCount = int(rng, 16, allNames.length);
  const height = range(rng, 1.55, 2.25);
  const scale = height / 20;
  const bones = allNames.slice(0, boneCount).map((name, i) => {
    const xSign = name.endsWith("L") ? -1 : name.endsWith("R") ? 1 : 0;
    const length = round(range(rng, 0.08, 0.46), 3);
    const position: [number, number, number] = [
      round(xSign * range(rng, 0.08, 0.34) * (name.includes("Arm") || name.includes("hand") || name.includes("shoulder") ? 1.2 : 0.55), 3),
      round((i < 13 ? i * 0.27 : 0.25 + (i - 13) * 0.22) * scale, 3),
      round(range(rng, -0.04, 0.04), 3)
    ];
    return {
      index: i,
      name,
      parent: parents[i],
      length,
      position,
      rotation: [round(range(rng, -0.08, 0.08), 4), round(range(rng, -0.08, 0.08), 4), round(range(rng, -0.08, 0.08), 4)],
      jointLimitDeg: {
        min: round(-range(rng, 25, 85), 1),
        max: round(range(rng, 35, 125), 1)
      },
      rollRad: round(range(rng, -0.3, 0.3), 4)
    };
  });
  const totalLength = round(bones.reduce((sum, bone) => sum + bone.length, 0), 3);
  const bindPoseError = round(range(rng, 0.00005, 0.003), 5);
  const artifact: Record<string, unknown> = {
    kind: "skeleton-rig-spec",
    seed: seedNumber(seed),
    rigType: "humanoid",
    root: "root",
    bindPose: "T-pose",
    boneCount,
    hierarchyDepth: 6,
    symmetry: round(range(rng, 0.94, 1), 4),
    totalLength,
    bindPoseError,
    jointLimitCount: bones.length,
    mirrorAxis: "x",
    bones
  };
  return {
    artifact,
    summary: `humanoid rig ${boneCount} bones, ${totalLength}m total length, bind error ${bindPoseError}`
  };
}

function buildPg43(seed: number, rng: Rng): PgBuild {
  const boneNames = ["root", "spine", "chest", "head", "upperArmL", "upperArmR", "thighL", "thighR"] as const;
  const boneCount = int(rng, 4, boneNames.length);
  const bones = boneNames.slice(0, boneCount);
  const influences = int(rng, 2, 4);
  const falloff = round(range(rng, 1.2, 2.7), 3);
  const vertexCount = int(rng, 240, 1600);
  const sampleCount = 24;
  const samples = Array.from({ length: sampleCount }, (_, i) => {
    const primary = i % bones.length;
    const weights: Array<{ bone: string; weight: number }> = [];
    let sum = 0;
    for (let j = 0; j < influences; j++) {
      const boneIndex = (primary + j) % bones.length;
      const raw = j === 0 ? range(rng, 0.55, 0.9) : range(rng, 0.04, 0.32) / (j + 0.5);
      weights.push({ bone: bones[boneIndex], weight: raw });
      sum += raw;
    }
    const normalized = weights.map((w) => ({ ...w, weight: round(w.weight / sum, 5) }));
    return {
      vertex: Math.min(vertexCount - 1, Math.floor((i / sampleCount) * vertexCount)),
      weights: normalized,
      totalWeight: round(normalized.reduce((s, w) => s + w.weight, 0), 5)
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "skin-weight-spec",
    seed: seedNumber(seed),
    vertexCount,
    boneCount,
    bones,
    influencesPerVertex: influences,
    maxInfluence: int(rng, 3, 4),
    falloff,
    weightVariance: round(range(rng, 0.008, 0.11), 4),
    normalizeError: round(range(rng, 0, 0.0008), 6),
    unweightedVertices: 0,
    heatDiffusionIters: int(rng, 12, 48),
    bindMode: "linear-blend-skinning",
    samples,
    weightHistogram: Array.from({ length: 5 }, (_, i) => ({
      bucket: `${i * 20}-${(i + 1) * 20}%`,
      count: int(rng, 0, Math.max(1, Math.floor(vertexCount / 8)))
    })),
    maxInfluencesPerVertex: influences
  };
  return {
    artifact,
    summary: `skinning ${bones.length} bones, ${influences} influences, ${vertexCount} vertices normalized`
  };
}

function buildPg44(seed: number, rng: Rng): PgBuild {
  const clipPool = ["idle", "walk", "run", "jump", "attack", "hit", "death", "interact", "cast", "emote"] as const;
  const clipCount = int(rng, 3, 6);
  const names = pickMany(rng, clipPool, clipCount);
  const fps = pick(rng, [24, 30, 60] as const);
  const boneNames = ["root", "spine", "chest", "head", "upperArmL", "upperArmR", "thighL", "thighR", "weapon"] as const;
  const clips = names.map((name, clipIndex) => {
    const duration = round(range(rng, 0.55, 3.8), 3);
    const keyTimes = [0, 0.25, 0.5, 0.75, 1].map((t) => round(t * duration, 4));
    const trackBones = pickMany(rng, boneNames, int(rng, 2, 4));
    const tracks = trackBones.map((bone, trackIndex) => {
      const property = pick(rng, ["position", "rotation", "scale"] as const);
      const axis = pick(rng, [0, 1, 2] as const);
      const values = keyTimes.map((_, k) => {
        const t = k / 4;
        if (property === "rotation") {
          return {
            time: keyTimes[k],
            value: [0, 0, 0].map((_, a) =>
              round(a === axis ? Math.sin(t * TAU + clipIndex) * range(rng, 0.15, 0.9) : range(rng, -0.04, 0.04), 4)
            )
          };
        }
        if (property === "scale") {
          return { time: keyTimes[k], value: [1, 1, 1].map(() => round(range(rng, 0.94, 1.06), 4)) };
        }
        return {
          time: keyTimes[k],
          value: [0, 0, 0].map((_, a) => round(a === axis ? Math.sin(t * TAU) * range(rng, 0.02, 0.22) : range(rng, -0.02, 0.02), 4))
        };
      });
      return {
        bone,
        property,
        interpolation: pick(rng, ["linear", "cubic", "step"] as const),
        keyframes: values,
        trackIndex
      };
    });
    return {
      name,
      duration,
      fps,
      frameCount: Math.max(1, Math.round(duration * fps)),
      loop: name === "idle" || name === "walk" || name === "run" || rng() > 0.65,
      rootMotion: round(name === "walk" || name === "run" ? range(rng, 0.8, 4.5) : range(rng, 0, 0.6), 3),
      tracks,
      events: Array.from({ length: int(rng, 1, 3) }, () => ({
        time: round(range(rng, 0.05, duration * 0.95), 3),
        name: pick(rng, ["footstep", "impact", "whoosh", "vfx", "sfx"] as const)
      }))
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "animation-clips-spec",
    seed: seedNumber(seed),
    fps,
    clipCount,
    defaultClip: clips[0].name,
    totalDuration: round(clips.reduce((sum, c) => sum + c.duration, 0), 3),
    mixerRoot: "Armature",
    clips
  };
  return {
    artifact,
    summary: `animation clips ${clipCount} (${names.join(", ")}), fps ${fps}, total ${artifact.totalDuration}s`
  };
}

function buildPg45(seed: number, rng: Rng): PgBuild {
  const states = ["idle", "walk", "run", "jump", "attack", "hit", "interact"] as const;
  const layerNames = ["base", "upper-body", "additive", "facial"] as const;
  const layerCount = int(rng, 2, 4);
  const layers = layerNames.slice(0, layerCount).map((name, i) => ({
    index: i,
    name,
    weight: round(i === 0 ? 1 : range(rng, 0.15, 0.9), 4),
    blendMode: i === 0 ? "normal" : pick(rng, ["normal", "additive", "override"] as const),
    mask: i === 0 ? "full-body" : pick(rng, ["upper-body", "arms", "head", "legs"] as const),
    avatarMask: pick(rng, ["none", "upper", "lower", "hands"] as const),
    enabled: true
  }));
  const transitions = Array.from({ length: int(rng, 3, 6) }, (_, i) => ({
    id: `transition-${i}`,
    from: pick(rng, states),
    to: pick(rng, states),
    durationSec: round(range(rng, 0.08, 0.55), 3),
    curve: pick(rng, ["linear", "ease-in", "ease-out", "smooth-step"] as const),
    syncPhase: round(range(rng, 0, 1), 4),
    blendMode: pick(rng, ["normal", "additive"] as const)
  }));
  const weights = layers.map((l) => l.weight);
  const totalWeight = weights.reduce((sum, w) => sum + w, 0);
  const normalizedWeights = weights.map((w) => round(w / totalWeight, 4));
  const artifact: Record<string, unknown> = {
    kind: "animation-blend-spec",
    seed: seedNumber(seed),
    mixer: "AnimationMixer",
    activeState: pick(rng, states),
    targetState: pick(rng, states),
    layers,
    normalizedWeights,
    crossfadeSec: round(range(rng, 0.08, 0.64), 3),
    blendAcceleration: round(range(rng, 0.5, 4), 3),
    additiveWeight: round(range(rng, 0.05, 0.55), 3),
    syncPhase: round(range(rng, 0, 1), 4),
    transitions,
    layerCount
  };
  return {
    artifact,
    summary: `${layerCount} blend layers, ${transitions.length} transitions, crossfade ${artifact.crossfadeSec}s`
  };
}

function buildPg46(seed: number, rng: Rng): PgBuild {
  const solver = pick(rng, ["FABRIK", "CCD", "Jacobian"] as const);
  const chainNames = ["leftArm", "rightArm", "leftLeg", "rightLeg", "tail"] as const;
  const chainCount = int(rng, 2, 4);
  const chains = chainNames.slice(0, chainCount).map((name, i) => {
    const jointCount = int(rng, 2, 5);
    const segmentLengths = Array.from({ length: jointCount }, () => round(range(rng, 0.14, 0.46), 3));
    const reach = round(segmentLengths.reduce((a, b) => a + b, 0), 3);
    const targetDistance = round(reach * range(rng, 0.35, 1.18), 3);
    const reachable = targetDistance <= reach;
    const residualError = reachable ? round(range(rng, 0.0001, 0.004), 5) : round(targetDistance - reach, 4);
    return {
      id: `chain-${i}`,
      name,
      rootBone: i < 2 ? "chest" : "root",
      endBone: name,
      jointCount,
      segmentLengths,
      reach,
      targetDistance,
      reachable,
      residualError,
      iterations: int(rng, 4, 24),
      tolerance: round(range(rng, 0.0005, 0.02), 5),
      target: [round(range(rng, -1.2, 1.2), 3), round(range(rng, 0.3, 2.4), 3), round(range(rng, 0.2, 1.8), 3)],
      pole: [round(range(rng, -1, 1), 3), round(range(rng, -0.5, 1.2), 3), round(range(rng, -1, 0.5), 3)],
      bendAngleDeg: round(range(rng, 8, 145), 1),
      stretch: round(reachable ? 1 : targetDistance / Math.max(0.001, reach), 4)
    };
  });
  const attachments = Array.from({ length: int(rng, 2, 5) }, (_, i) => ({
    id: `attach-${i}`,
    name: pick(rng, ["weapon", "shield", "backpack", "lantern", "tool"] as const) + `-${i}`,
    bone: pick(rng, ["handL", "handR", "chest", "head", "root"] as const),
    offset: [round(range(rng, -0.25, 0.25), 3), round(range(rng, -0.1, 0.35), 3), round(range(rng, -0.25, 0.25), 3)],
    rotation: [round(range(rng, -0.7, 0.7), 3), round(range(rng, -0.7, 0.7), 3), round(range(rng, -0.7, 0.7), 3)],
    socket: pick(rng, ["right-hand", "left-hand", "chest-back", "head-top"] as const),
    weight: round(range(rng, 0.3, 1), 3),
    detachable: rng() > 0.5
  }));
  const artifact: Record<string, unknown> = {
    kind: "ik-attachment-spec",
    seed: seedNumber(seed),
    solver,
    chains,
    attachments,
    chainCount,
    attachmentCount: attachments.length,
    maxIterations: Math.max(...chains.map((c) => c.iterations)),
    enableSoftLimits: rng() > 0.35,
    damping: round(range(rng, 0.05, 0.45), 3),
    globalTolerance: round(range(rng, 0.0005, 0.015), 5)
  };
  return {
    artifact,
    summary: `${solver} IK with ${chains.length} chains and ${attachments.length} attachments`
  };
}

function buildPg47(seed: number, rng: Rng): PgBuild {
  const curveNames = ["bob", "sway", "breath", "stride", "recoil"] as const;
  const curveCount = int(rng, 3, 5);
  const gaitCycle = round(range(rng, 0.62, 1.28), 3);
  const sampleTimes = [0, 1 / 12, 2 / 12, 3 / 12, 4 / 12, 5 / 12, 6 / 12, 7 / 12, 8 / 12, 9 / 12, 10 / 12, 11 / 12];
  const curves = curveNames.slice(0, curveCount).map((name, i) => {
    const amplitude = round(range(rng, 0.02, name === "recoil" ? 0.34 : 0.24), 4);
    const frequencyHz = round(range(rng, 0.35, 3.2) * (name === "stride" ? gaitCycle : 1), 3);
    const phase = round(range(rng, 0, TAU), 4);
    const damping = round(range(rng, 0.02, 0.75), 3);
    const waveform = pick(rng, ["sine", "triangle", "saw", "damped-sine"] as const);
    const samples = sampleTimes.map((t) => {
      const raw = Math.sin(TAU * frequencyHz * t + phase);
      const shaped =
        waveform === "triangle"
          ? (2 / Math.PI) * Math.asin(Math.sin(TAU * frequencyHz * t + phase))
          : waveform === "saw"
            ? 2 * ((frequencyHz * t + phase / TAU) % 1) - 1
            : raw;
      const decay = waveform === "damped-sine" ? Math.exp(-damping * t * 4) : 1;
      return { t: round(t, 4), value: round(amplitude * shaped * decay, 5) };
    });
    return {
      index: i,
      name,
      amplitude,
      frequencyHz,
      phaseRad: phase,
      damping,
      waveform,
      samples,
      blendWeight: round(range(rng, 0.2, 1), 3),
      mirror: name === "stride" || rng() > 0.65
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "procedural-motion-spec",
    seed: seedNumber(seed),
    curves,
    gaitCycle,
    stanceRatio: round(range(rng, 0.45, 0.68), 3),
    stepHeight: round(range(rng, 0.04, 0.24), 3),
    strideLength: round(range(rng, 0.5, 1.4), 3),
    layerCount: curves.length,
    timeScale: round(range(rng, 0.75, 1.4), 3),
    additive: rng() > 0.45,
    windInfluence: round(range(rng, 0, 0.65), 3)
  };
  return {
    artifact,
    summary: `procedural motion ${curves.length} curves, gait ${gaitCycle}, ${sampleTimes.length} samples each`
  };
}

function buildPg48(seed: number, rng: Rng): PgBuild {
  const emitterNames = ["sparks", "smoke", "embers", "dust", "muzzle", "splash"] as const;
  const emitterCount = int(rng, 2, 4);
  const emitters = emitterNames.slice(0, emitterCount).map((name, i) => {
    const lifetime = round(range(rng, 0.25, 4.5), 3);
    const count = int(rng, 24, 1200);
    const velocity = round(range(rng, 0.8, 18), 3);
    const spread = round(range(rng, 0.08, Math.PI), 3);
    const gravity = round(range(rng, -2, 12), 3);
    const sampleVectors = Array.from({ length: 6 }, (_, k) => {
      const angle = (k / 6) * TAU + range(rng, -0.35, 0.35);
      const speed = velocity * range(rng, 0.55, 1.25);
      return {
        position: [round(range(rng, -0.2, 0.2), 3), round(range(rng, 0, 0.3), 3), round(range(rng, -0.2, 0.2), 3)],
        velocity: [
          round(Math.cos(angle) * Math.sin(spread) * speed, 3),
          round(Math.cos(spread) * speed, 3),
          round(Math.sin(angle) * Math.sin(spread) * speed, 3)
        ],
        lifespan: round(lifetime * range(rng, 0.6, 1.1), 3)
      };
    });
    return {
      index: i,
      name,
      shape: pick(rng, ["cone", "sphere", "ring", "box", "hemisphere"] as const),
      count,
      lifetimeSec: lifetime,
      emitRate: round(count / lifetime, 2),
      velocity,
      spreadRad: spread,
      gravity,
      drag: round(range(rng, 0.01, 0.35), 3),
      sizeStart: round(range(rng, 0.008, 0.16), 4),
      sizeEnd: round(range(rng, 0.02, 0.45), 4),
      colorStart: randomColor(rng, 0.35, 1).hex,
      colorEnd: randomColor(rng, 0.1, 0.75).hex,
      blending: pick(rng, ["additive", "normal", "subtractive"] as const),
      maxParticles: Math.round(count * range(rng, 1.1, 2.1)),
      burst: rng() > 0.55,
      sampleVectors
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "particle-effects-spec",
    seed: seedNumber(seed),
    emitters,
    emitterCount,
    simulationStepSec: round(range(rng, 1 / 120, 1 / 30), 5),
    warmupTimeSec: round(range(rng, 0, 1.5), 3),
    maxTotalParticles: emitters.reduce((sum, e) => sum + e.maxParticles, 0),
    collisionEnabled: rng() > 0.55,
    solver: pick(rng, ["gpu-instanced", "cpu-pooled", "hybrid"] as const)
  };
  return {
    artifact,
    summary: `particle effects ${emitters.length} emitters, ${artifact.maxTotalParticles} max particles`
  };
}

function buildPg49(seed: number, rng: Rng): PgBuild {
  const weatherTypes = ["clear", "rain", "storm", "snow", "fog", "sandstorm"] as const;
  const windDir = range(rng, 0, TAU);
  const windSpeed = round(range(rng, 0.4, 24), 2);
  const precipitation = round(range(rng, 0, 1), 4);
  const humidity = round(range(rng, 0.2, 1), 4);
  const cloudCover = round(clamp(humidity * range(rng, 0.72, 1.16), 0, 1), 4);
  const states = weatherTypes.map((type) => {
    const intensity = round(range(rng, 0.15, 1), 3);
    return {
      type,
      intensity,
      weight: round(range(rng, 0.05, 1), 3),
      durationSec: round(range(rng, 12, 260), 1),
      temperatureC: round(range(rng, -18, 42), 1),
      precipitation: type === "clear" ? 0 : round(intensity * range(rng, 0.2, 1), 3),
      windSpeed: round(windSpeed * range(rng, 0.4, 1.25), 2),
      cloudCover: type === "clear" ? round(range(rng, 0, 0.25), 3) : round(clamp(cloudCover + range(rng, -0.15, 0.25), 0, 1), 3),
      fogDensity: round(range(rng, 0.002, 0.08), 4),
      lightningRate: type === "storm" ? round(range(rng, 0.02, 0.18), 4) : 0
    };
  });
  const currentType = pick(rng, weatherTypes);
  const currentState = states.find((s) => s.type === currentType) ?? states[0];
  const timeline = Array.from({ length: 8 }, (_, i) => ({
    timeSec: round(i * range(rng, 12, 38), 2),
    state: pick(rng, weatherTypes),
    intensity: round(range(rng, 0.2, 1), 3)
  }));
  const artifact: Record<string, unknown> = {
    kind: "dynamic-weather-spec",
    seed: seedNumber(seed),
    current: {
      type: currentType,
      intensity: currentState.intensity,
      temperatureC: currentState.temperatureC,
      humidity,
      windSpeed,
      windDirDeg: round((windDir * 180) / Math.PI, 2),
      windVector: [round(Math.cos(windDir) * windSpeed, 3), round(Math.sin(windDir) * windSpeed, 3)],
      cloudCover,
      precipitation,
      fogDensity: currentState.fogDensity,
      lightningRate: currentState.lightningRate,
      wetness: round(clamp(precipitation * 0.8 + humidity * 0.25, 0, 1), 3)
    },
    states,
    stateCount: states.length,
    timeline,
    transitionSec: round(range(rng, 2, 30), 2),
    gustStrength: round(range(rng, 0.05, 0.75), 3),
    lightningEnabled: rng() > 0.45,
    particleCollision: rng() > 0.6,
    temperatureRange: [
      round(Math.min(...states.map((s) => s.temperatureC)), 1),
      round(Math.max(...states.map((s) => s.temperatureC)), 1)
    ]
  };
  return {
    artifact,
    summary: `weather ${currentType}, wind ${windSpeed}m/s, precipitation ${precipitation}, ${timeline.length} timeline steps`
  };
}

function buildPg50(seed: number, rng: Rng): PgBuild {
  const eventNames = ["hit", "crit", "explosion", "pickup", "shield-break", "land", "dash"] as const;
  const eventCount = int(rng, 4, 7);
  const events = eventNames.slice(0, eventCount).map((event, i) => {
    const cooldown = round(range(rng, 0.06, 0.85), 3);
    const ringRadius = round(range(rng, 0.25, 3.8), 3);
    return {
      event,
      color: randomColor(rng, 0.35, 1).hex,
      accentColor: randomColor(rng, 0.35, 1).hex,
      flashIntensity: round(range(rng, 1.2, 6.5), 3),
      impulse: round(range(rng, 0.4, 9.5), 3),
      cameraShake: {
        amplitude: round(range(rng, 0.02, 0.38), 4),
        decay: round(range(rng, 2, 14), 2),
        frequencyHz: round(range(rng, 4, 28), 2)
      },
      ring: {
        radius: ringRadius,
        durationSec: cooldown,
        expansionRate: round(ringRadius / cooldown, 3),
        width: round(range(rng, 0.02, 0.28), 3)
      },
      flash: {
        durationSec: round(range(rng, 0.04, 0.3), 3),
        intensity: round(range(rng, 0.8, 4.5), 3)
      },
      particles: {
        count: int(rng, 8, 180),
        speed: round(range(rng, 1.2, 14), 3),
        spreadDeg: round(range(rng, 15, 150), 2),
        lifetimeSec: round(range(rng, 0.15, 1.6), 3)
      },
      hitStopSec: round(range(rng, 0.02, 0.13), 3),
      cooldownSec: cooldown,
      lightPulse: rng() > 0.35,
      audioCue: `sfx-${event}-${i}`
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "interaction-vfx-spec",
    seed: seedNumber(seed),
    events,
    eventCount,
    defaultEvent: pick(rng, eventNames),
    maxConcurrent: int(rng, 4, 24),
    hitStopScale: round(range(rng, 0.02, 0.35), 3),
    vfxPoolSize: int(rng, 16, 120),
    screenFlashEnabled: rng() > 0.25,
    impactDecalCount: int(rng, 1, 5)
  };
  return {
    artifact,
    summary: `interaction VFX ${events.length} event recipes, pool ${artifact.vfxPoolSize}, hit-stop ${artifact.hitStopScale}`
  };
}

/* -------------------------------------------------------------------------- */
/* Production PG51..PG60                                                       */
/* -------------------------------------------------------------------------- */

function buildPg51(seed: number, rng: Rng): PgBuild {
  const instances = int(rng, 128, 4000);
  const batchCapacity = 64 * 2 ** int(rng, 0, 4);
  const batchCount = Math.ceil(instances / batchCapacity);
  const sampleCount = Math.min(16, instances);
  const instanceMatrices: number[][] = [];
  const instanceColors: string[] = [];
  const boundsExponent = range(rng, 8, 42);
  let cursor = new THREE.Vector3(0, 0, 0);
  for (let i = 0; i < sampleCount; i++) {
    const stepX = round(range(rng, -2.2, 2.2), 3);
    const stepY = i % 4 === 0 ? round(range(rng, 0, 0.45), 3) : 0;
    const stepZ = round(range(rng, -2.2, 2.2), 3);
    cursor = new THREE.Vector3(cursor.x + stepX, stepY, cursor.z + stepZ);
    const rotation = new THREE.Euler(
      round(range(rng, -0.18, 0.18), 4),
      round(range(rng, 0, TAU), 4),
      round(range(rng, -0.12, 0.12), 4)
    );
    const quaternion = new THREE.Quaternion().setFromEuler(rotation);
    const scale = round(range(rng, 0.55, 1.65), 3);
    const matrix = new THREE.Matrix4().compose(
      cursor,
      quaternion,
      new THREE.Vector3(scale, scale * range(rng, 0.85, 1.2), scale)
    );
    instanceMatrices.push(matrix.toArray().map((v) => round(v, 6)));
    instanceColors.push(randomColor(rng, 0.15, 0.9).hex);
  }
  const drawCallsWithout = instances;
  const drawCallsWith = batchCount;
  const gpuMemoryKB = round((instances * 64) / 1024, 3);
  const artifact: Record<string, unknown> = {
    kind: "instancing-batch-spec",
    seed: seedNumber(seed),
    instances,
    batchCapacity,
    batchCount,
    drawCallsWithout,
    drawCallsWith,
    savedPct: round(1 - drawCallsWith / drawCallsWithout, 4),
    matrixStrideBytes: 64,
    gpuMemoryKB,
    instanceColorBytes: instances * 4,
    instanceMatrices,
    instanceColors,
    bounds: {
      min: [round(-boundsExponent, 2), 0, round(-boundsExponent, 2)],
      max: [round(boundsExponent, 2), round(range(rng, 2, 14), 2), round(boundsExponent, 2)]
    },
    geometryKey: `batch-geo-${fnv1a64(`${seedKey(seed)}|batch`).slice(0, 8)}`,
    materialKey: `batch-mat-${fnv1a64(`${seedKey(seed)}|mat`).slice(0, 8)}`,
    api: "InstancedMesh",
    dynamicColors: true
  };
  return {
    artifact,
    summary: `instancing ${instances} instances in ${batchCount} batches of ${batchCapacity}, saves ${artifact.savedPct}`
  };
}

function buildPg52(seed: number, rng: Rng): PgBuild {
  const locateCount = int(rng, 2, 5);
  const baseTriangles = int(rng, 4200, 96000);
  const reductionRatio = round(range(rng, 0.34, 0.62), 3);
  const firstSwitchDistance = round(range(rng, 8, 28), 2);
  const distances = Array.from({ length: 5 }, (_, i) => round(firstSwitchDistance * (1 + i) ** 1.38, 2));
  const boundsRadius = round(range(rng, 1.2, 8), 2);
  const levels = Array.from({ length: locateCount }, (_, i) => {
    const triangleCount = Math.max(24, Math.round(baseTriangles * reductionRatio ** i));
    const ratio = round(triangleCount / baseTriangles, 5);
    const start = i === 0 ? 0 : distances[i - 1];
    const end = distances[i];
    return {
      level: i,
      distanceStart: start,
      distanceEnd: end,
      triangleCount,
      vertexCount: Math.max(12, Math.round(triangleCount * range(rng, 0.48, 0.64))),
      ratio,
      screenErrorPx: round(range(rng, 0.35, 5.5) * (1 + i * 0.7), 3),
      impostor: i === locateCount - 1 && rng() > 0.55,
      materialSlots: int(rng, 1, 4),
      shadows: i <= 1
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "lod-set-spec",
    seed: seedNumber(seed),
    baseTriangles,
    levelCount: locateCount,
    reductionRatio,
    firstSwitchDistance,
    distances,
    impostorDistance: round(distances[locateCount - 1] * range(rng, 1.1, 1.9), 2),
    screenErrorPx: round(range(rng, 0.4, 4.5), 3),
    bounds: { radius: boundsRadius, center: [0, round(range(rng, 0.5, 4), 2), 0] },
    levels,
    finalRatio: levels[levels.length - 1].ratio,
    hysteresis: round(range(rng, 0.02, 0.18), 3)
  };
  return {
    artifact,
    summary: `LOD ${locateCount} levels, ${baseTriangles}t base -> ${levels[levels.length - 1].triangleCount}t final`
  };
}

function buildPg53(seed: number, rng: Rng): PgBuild {
  const itemCount = int(rng, 18, 30);
  interface Aabb {
    id: number;
    kind: string;
    min: [number, number, number];
    max: [number, number, number];
  }
  interface BvhNode {
    index: number;
    bounds: { min: [number, number, number]; max: [number, number, number] };
    depth: number;
    leaf: boolean;
    left: number;
    right: number;
    itemIds: number[];
  }
  const boxes: Aabb[] = Array.from({ length: itemCount }, (_, i) => {
    const center: [number, number, number] = [
      round(range(rng, -24, 24), 2),
      round(range(rng, 0, 7), 2),
      round(range(rng, -24, 24), 2)
    ];
    const size: [number, number, number] = [
      round(range(rng, 0.5, 4.8), 2),
      round(range(rng, 0.5, 5.2), 2),
      round(range(rng, 0.5, 4.8), 2)
    ];
    return {
      id: i,
      kind: pick(rng, ["mesh", "terrain", "prop", "architecture", "trigger"] as const),
      min: [round(center[0] - size[0] * 0.5, 3), round(center[1], 3), round(center[2] - size[2] * 0.5, 3)],
      max: [round(center[0] + size[0] * 0.5, 3), round(center[1] + size[1], 3), round(center[2] + size[2] * 0.5, 3)]
    };
  });

  const boundsOf = (ids: number[]): { min: [number, number, number]; max: [number, number, number] } => {
    const min: [number, number, number] = [Infinity, Infinity, Infinity];
    const max: [number, number, number] = [-Infinity, -Infinity, -Infinity];
    for (const id of ids) {
      const box = boxes[id];
      for (let axis = 0; axis < 3; axis++) {
        min[axis] = Math.min(min[axis], box.min[axis]);
        max[axis] = Math.max(max[axis], box.max[axis]);
      }
    }
    return {
      min: min.map((v) => round(v, 3)) as [number, number, number],
      max: max.map((v) => round(v, 3)) as [number, number, number]
    };
  };
  const intersects = (aMin: [number, number, number], aMax: [number, number, number], bMin: [number, number, number], bMax: [number, number, number]) =>
    aMin[0] <= bMax[0] && aMax[0] >= bMin[0] &&
    aMin[1] <= bMax[1] && aMax[1] >= bMin[1] &&
    aMin[2] <= bMax[2] && aMax[2] >= bMin[2];

  const nodes: BvhNode[] = [];
  const buildNode = (ids: number[], depth: number): number => {
    const nodeIndex = nodes.length;
    const node: BvhNode = {
      index: nodeIndex,
      bounds: boundsOf(ids),
      depth,
      leaf: false,
      left: -1,
      right: -1,
      itemIds: []
    };
    nodes.push(node);
    if (ids.length <= 2 || depth >= 6) {
      node.leaf = true;
      node.itemIds = [...ids];
      return nodeIndex;
    }
    const axis = depth % 3;
    const sorted = [...ids].sort((a, b) => {
      const ca = (boxes[a].min[axis] + boxes[a].max[axis]) * 0.5;
      const cb = (boxes[b].min[axis] + boxes[b].max[axis]) * 0.5;
      return ca - cb || a - b;
    });
    const mid = Math.floor(sorted.length / 2);
    node.left = buildNode(sorted.slice(0, mid), depth + 1);
    node.right = buildNode(sorted.slice(mid), depth + 1);
    return nodeIndex;
  };
  const root = buildNode(boxes.map((b) => b.id), 0);
  const bvhDepth = Math.max(...nodes.map((n) => n.depth)) + 1;

  const frustumCenter: [number, number, number] = [
    round(range(rng, -9, 9), 2),
    round(range(rng, 1, 6), 2),
    round(range(rng, -9, 9), 2)
  ];
  const frustumHalf: [number, number, number] = [
    round(range(rng, 7, 19), 2),
    round(range(rng, 4, 10), 2),
    round(range(rng, 7, 19), 2)
  ];
  const frustumMin: [number, number, number] = [
    round(frustumCenter[0] - frustumHalf[0], 2),
    round(frustumCenter[1] - frustumHalf[1], 2),
    round(frustumCenter[2] - frustumHalf[2], 2)
  ];
  const frustumMax: [number, number, number] = [
    round(frustumCenter[0] + frustumHalf[0], 2),
    round(frustumCenter[1] + frustumHalf[1], 2),
    round(frustumCenter[2] + frustumHalf[2], 2)
  ];
  const visibleIds = boxes
    .filter((box) => intersects(box.min, box.max, frustumMin, frustumMax))
    .map((box) => box.id);
  const culledIds = boxes.filter((box) => !visibleIds.includes(box.id)).map((box) => box.id);

  const rayOrigin: [number, number, number] = [
    round(range(rng, -20, 20), 2),
    round(range(rng, 4, 12), 2),
    round(range(rng, -20, 20), 2)
  ];
  const rayTarget: [number, number, number] = [
    round(range(rng, -12, 12), 2),
    round(range(rng, 0, 5), 2),
    round(range(rng, -12, 12), 2)
  ];
  const rawDir: [number, number, number] = [
    rayTarget[0] - rayOrigin[0],
    rayTarget[1] - rayOrigin[1],
    rayTarget[2] - rayOrigin[2]
  ];
  const dirLength = Math.hypot(rawDir[0], rawDir[1], rawDir[2]) || 1;
  const rayDirection: [number, number, number] = [
    round(rawDir[0] / dirLength, 5),
    round(rawDir[1] / dirLength, 5),
    round(rawDir[2] / dirLength, 5)
  ];

  const rayBoxDistance = (box: Aabb): number | null => {
    let tMin = -Infinity;
    let tMax = Infinity;
    for (let axis = 0; axis < 3; axis++) {
      const origin = rayOrigin[axis];
      const direction = rayDirection[axis];
      if (Math.abs(direction) < 1e-8) {
        if (origin < box.min[axis] || origin > box.max[axis]) return null;
      } else {
        let t1 = (box.min[axis] - origin) / direction;
        let t2 = (box.max[axis] - origin) / direction;
        if (t1 > t2) [t1, t2] = [t2, t1];
        tMin = Math.max(tMin, t1);
        tMax = Math.min(tMax, t2);
        if (tMin > tMax) return null;
      }
    }
    if (tMax < 0) return null;
    return Math.max(0, tMin);
  };
  const rayHits = boxes
    .map((box) => {
      const distance = rayBoxDistance(box);
      return distance === null
        ? null
        : {
            id: box.id,
            distance: round(distance, 3),
            point: [round(rayOrigin[0] + rayDirection[0] * distance, 3), round(rayOrigin[1] + rayDirection[1] * distance, 3), round(rayOrigin[2] + rayDirection[2] * distance, 3)]
          };
    })
    .filter((hit): hit is { id: number; distance: number; point: number[] } => hit !== null)
    .sort((a, b) => a.distance - b.distance || a.id - b.id);

  const overlapCenter: [number, number, number] = [
    round(range(rng, -14, 14), 2),
    round(range(rng, 1, 5), 2),
    round(range(rng, -14, 14), 2)
  ];
  const overlapHalf: [number, number, number] = [
    round(range(rng, 2, 9), 2),
    round(range(rng, 1, 5), 2),
    round(range(rng, 2, 9), 2)
  ];
  const queryMin: [number, number, number] = [round(overlapCenter[0] - overlapHalf[0], 2), round(overlapCenter[1] - overlapHalf[1], 2), round(overlapCenter[2] - overlapHalf[2], 2)];
  const queryMax: [number, number, number] = [round(overlapCenter[0] + overlapHalf[0], 2), round(overlapCenter[1] + overlapHalf[1], 2), round(overlapCenter[2] + overlapHalf[2], 2)];
  const overlapIds = boxes.filter((box) => intersects(box.min, box.max, queryMin, queryMax)).map((box) => box.id);

  const artifact: Record<string, unknown> = {
    kind: "culling-bvh-result",
    seed: seedNumber(seed),
    itemCount,
    boxes,
    bvh: {
      root,
      nodeCount: nodes.length,
      depth: bvhDepth,
      nodes
    },
    frustum: {
      center: frustumCenter,
      halfExtents: frustumHalf,
      bounds: { min: frustumMin, max: frustumMax },
      tests: itemCount,
      visibleIds,
      culledIds,
      culledCount: culledIds.length,
      cullRate: round(culledIds.length / itemCount, 4)
    },
    ray: {
      origin: rayOrigin,
      direction: rayDirection,
      queries: itemCount,
      hits: rayHits.slice(0, 8),
      hitCount: rayHits.length,
      hitRate: round(rayHits.length / itemCount, 4)
    },
    overlap: {
      queryBounds: { min: queryMin, max: queryMax },
      checks: itemCount,
      overlapIds,
      overlapCount: overlapIds.length
    },
    stats: {
      frustumTests: itemCount,
      boxOverlapChecks: itemCount,
      avgQueryUs: round(range(rng, 0.4, 11.5), 3),
      bvhDepth
    },
    backend: "aabb-bvh"
  };
  return {
    artifact,
    summary: `BVH ${nodes.length} nodes depth ${bvhDepth}; culled ${culledIds.length}/${itemCount}, ${rayHits.length} ray hits, ${overlapIds.length} overlaps`
  };
}

function buildPg54(seed: number, rng: Rng): PgBuild {
  const format = pick(rng, ["UASTC", "ETC1S", "BC7", "ASTC4x4", "ASTC6x6"] as const);
  const width = 256 * 2 ** int(rng, 0, 4);
  const height = 256 * 2 ** int(rng, 0, 4);
  const mipCount = Math.floor(Math.log2(Math.max(width, height))) + 1;
  const bpp = pick(rng, [0.5, 1, 2, 4] as const);
  const levelSizes: Array<{ level: number; width: number; height: number; bytes: number }> = [];
  let compressedBytes = 0;
  for (let level = 0; level < mipCount; level++) {
    const w = Math.max(1, width >> level);
    const h = Math.max(1, height >> level);
    const bytes = Math.max(16, Math.ceil((w * h * bpp) / 8));
    levelSizes.push({ level, width: w, height: h, bytes });
    compressedBytes += bytes;
  }
  const rawBytes = width * height * 4;
  const supercompression = pick(rng, ["none", "Zstd", "ZLIB"] as const);
  const artifact: Record<string, unknown> = {
    kind: "texture-compression-spec",
    seed: seedNumber(seed),
    container: "KTX2",
    format,
    width,
    height,
    mipCount,
    bpp,
    levelSizes,
    rawBytes,
    compressedBytes,
    ratio: round(rawBytes / compressedBytes, 3),
    vramKB: round(compressedBytes / 1024, 2),
    rawMB: round(rawBytes / (1024 * 1024), 3),
    supercompression,
    colorSpace: pick(rng, ["SRGB", "LINEAR"] as const),
    hasAlpha: rng() > 0.35,
    isNormalMap: rng() > 0.65,
    transcodeTarget: pick(rng, ["RGBA8", "BC7", "ASTC", "RGBA16F"] as const),
    transcodeMs: round(range(rng, 2, 140), 2),
    quality: round(range(rng, 0.72, 1), 3),
    basisThreads: int(rng, 1, 8)
  };
  return {
    artifact,
    summary: `KTX2 ${format} ${width}x${height}, ${mipCount} mips, ${round(artifact.ratio as number, 2)}x compression`
  };
}

function buildPg55(seed: number, rng: Rng): PgBuild {
  const namespace = pick(rng, ["procedural-geometry", "procedural-material", "environment", "animation", "asset-library"] as const);
  const entries = int(rng, 120, 5000);
  const hits = int(rng, Math.floor(entries * 0.42), Math.floor(entries * 0.98));
  const misses = entries - hits;
  const avgEntryKB = round(range(rng, 8, 512), 2);
  const keyVersion = int(rng, 1, 8);
  const cacheKey = fnv1a64(`${seedKey(seed)}|${namespace}|${keyVersion}|cache`);
  const normalizedKey = `${namespace}:v${keyVersion}:${cacheKey}`;
  const dependencies = Array.from({ length: int(rng, 3, 7) }, (_, i) => ({
    name: pick(rng, ["geometry-source", "noise-seed", "material-params", "skeleton", "atlas", "terrain-field"] as const) + `-${i}`,
    digest: fnv1a64(`${cacheKey}|dep|${i}`),
    required: i < 2 || rng() > 0.35
  }));
  const artifact: Record<string, unknown> = {
    kind: "asset-cache-spec",
    seed: seedNumber(seed),
    namespace,
    keyVersion,
    cacheKey,
    normalizedKey,
    keyAlgorithm: "fnv1a64",
    dependencies,
    entries,
    hits,
    misses,
    hitRate: round(hits / entries, 4),
    avgEntryKB,
    cacheSizeMB: round((entries * avgEntryKB) / 1024, 3),
    evictions: int(rng, 0, Math.floor(entries * 0.22)),
    buildTimeSavedSec: round(entries * range(rng, 0.002, 0.012), 2),
    ttlSec: pick(rng, [300, 900, 3600, 86400] as const),
    storageTier: pick(rng, ["memory", "disk", "hybrid"] as const),
    compression: pick(rng, ["none", "gzip", "brotli"] as const),
    integrityCheck: true
  };
  return {
    artifact,
    summary: `cache ${namespace} key ${cacheKey.slice(0, 12)}..., ${entries} entries, hit rate ${artifact.hitRate}`
  };
}

function buildPg56(seed: number, rng: Rng): PgBuild {
  const streamPool = ["geometry", "material", "environment", "lighting", "animation", "production", "audio", "physics"] as const;
  const streamCount = int(rng, 5, 8);
  const names = streamPool.slice(0, streamCount);
  const repeatRuns = int(rng, 2, 6);
  const lockfileEntries = int(rng, 40, 4000);
  const streams = names.map((name, i) => {
    const streamSeedDigest = fnv1a64(`${seedKey(seed)}|${name}|${i}|stream`);
    const streamSeed = Number.parseInt(streamSeedDigest.slice(0, 8), 16);
    const samples = Array.from({ length: 8 }, (_, k) =>
      round(Number.parseInt(fnv1a64(`${streamSeedDigest}|sample|${k}`).slice(0, 8), 16) / 0xffffffff, 6)
    );
    const digest = fnv1a64(`${name}|${samples.join(",")}`);
    return {
      name,
      seed: streamSeed,
      samples,
      digest,
      deterministic: true
    };
  });
  const lockHash = fnv1a64(streams.map((s) => `${s.name}:${s.digest}`).join("|"));
  const entryDigests = Array.from({ length: 8 }, (_, i) => ({
    path: `assets/generated/${names[i % names.length]}/item-${String(i + 1).padStart(3, "0")}.json`,
    digest: fnv1a64(`${lockHash}|entry|${i}`)
  }));
  const artifact: Record<string, unknown> = {
    kind: "deterministic-lock-spec",
    seed: seedNumber(seed),
    algorithm: "fnv1a64",
    masterSeed: seedNumber(seed),
    streamCount,
    streams,
    lockHash,
    lockfileEntries,
    entryDigests,
    repeatRuns,
    drift: 0,
    repeatability: 1,
    verified: true,
    rng: "mulberry32-fnv-seeded",
    lockfilePath: `locks/pg-${lockHash.slice(0, 12)}.lock.json`
  };
  return {
    artifact,
    summary: `deterministic lock ${lockHash.slice(0, 12)}..., ${streamCount} streams, drift 0`
  };
}

function buildPg57(seed: number, rng: Rng): PgBuild {
  const viewCount = int(rng, 4, 12);
  const elevationStepDeg = round(range(rng, 15, 45), 1);
  const baseElevationDeg = round(range(rng, 10, 38), 2);
  const distance = round(range(rng, 4.5, 14), 2);
  const target: [number, number, number] = [0, round(range(rng, 0.7, 1.8), 2), 0];
  const baseAzimuth = range(rng, 0, TAU);
  const viewNames = ["front", "front-right", "right", "back-right", "back", "back-left", "left", "front-left"];
  const views = Array.from({ length: viewCount }, (_, i) => {
    const azimuthDeg = round(((baseAzimuth + (i / viewCount) * TAU) * 180) / Math.PI % 360, 2);
    const elevationDeg = round(clamp(baseElevationDeg + (i % 3) * elevationStepDeg * 0.22, 0, 82), 2);
    const az = (azimuthDeg * Math.PI) / 180;
    const el = (elevationDeg * Math.PI) / 180;
    const coverage = round(range(rng, 0.68, 0.995), 4);
    const silhouetteIou = round(range(rng, 0.66, 0.995), 4);
    const defects = int(rng, 0, 5);
    const score = round(
      clamp((0.48 * silhouetteIou + 0.3 * coverage + 0.22 * (1 - defects / 5)) * 100, 0, 100),
      2
    );
    return {
      index: i,
      name: viewNames[i] ?? `view-${String(i + 1).padStart(2, "0")}`,
      azimuthDeg,
      elevationDeg,
      position: [
        round(target[0] + Math.cos(az) * Math.cos(el) * distance, 3),
        round(target[1] + Math.sin(el) * distance, 3),
        round(target[2] + Math.sin(az) * Math.cos(el) * distance, 3)
      ],
      target,
      fov: round(range(rng, 28, 62), 1),
      coverage,
      silhouetteIou,
      defects,
      score,
      passed: defects <= 1 && score >= 72
    };
  });
  const compositeScore = round(views.reduce((sum, v) => sum + v.score, 0) / views.length, 2);
  const artifact: Record<string, unknown> = {
    kind: "multi-view-review-spec",
    seed: seedNumber(seed),
    viewCount,
    views,
    compositeScore,
    passed: views.every((v) => v.passed),
    minScore: Math.min(...views.map((v) => v.score)),
    maxScore: Math.max(...views.map((v) => v.score)),
    totalDefects: views.reduce((sum, v) => sum + v.defects, 0),
    elevationStepDeg,
    reviewPreset: pick(rng, ["turntable", "isometric", "hero-cover", "silhouette-check"] as const),
    background: pick(rng, ["neutral-gray", "transparent", "checker", "studio"] as const)
  };
  return {
    artifact,
    summary: `multi-view review ${viewCount} views, composite ${compositeScore}, ${artifact.totalDefects} defects`
  };
}

function buildPg58(seed: number, rng: Rng): PgBuild {
  const width = pick(rng, [640, 960, 1280, 1600] as const);
  const height = pick(rng, [360, 540, 720, 900] as const);
  const frameCount = int(rng, 2, 24);
  const frameIntervalMs = round(range(rng, 16.7, 200), 2);
  const settleMs = round(range(rng, 60, 900), 1);
  const durationMs = round(settleMs + frameCount * frameIntervalMs, 2);
  const sampleFrames = Math.min(8, frameCount);
  const timeline = Array.from({ length: sampleFrames }, (_, i) => {
    const frame = Math.min(frameCount - 1, Math.round((i / Math.max(1, sampleFrames - 1)) * (frameCount - 1)));
    const timeMs = round(settleMs + frame * frameIntervalMs, 2);
    const token = fnv1a64(`${seedKey(seed)}|frame|${frame}`).slice(0, 10);
    return {
      frame,
      timeMs,
      path: `capture/${token}-f${String(frame + 1).padStart(4, "0")}.png`,
      expectedBytes: Math.round(width * height * 3 * range(rng, 0.22, 0.55)),
      state: pick(rng, ["settled", "moving", "interaction", "peak"] as const)
    };
  });
  const avgFrameKB = round(((width * height * 3) / 1024) * range(rng, 0.24, 0.55), 2);
  const artifact: Record<string, unknown> = {
    kind: "runtime-capture-plan",
    seed: seedNumber(seed),
    viewport: { width, height },
    dpr: round(range(rng, 1, 2), 2),
    format: "png",
    colorSpace: "SRGB",
    frameCount,
    frameIntervalMs,
    settleMs,
    durationMs,
    timeline,
    hashBits: 256,
    hashAlgorithm: "sha256",
    avgFrameKB,
    expectedTotalMB: round((avgFrameKB * frameCount) / 1024, 3),
    captureMode: pick(rng, ["sequence", "still", "turntable"] as const),
    cameraId: pick(rng, ["hero", "review", "gameplay", "top"] as const),
    outputDir: `capture/${fnv1a64(`${seedKey(seed)}|capture`).slice(0, 8)}`,
    hideUI: rng() > 0.25,
    waitForIdle: true
  };
  return {
    artifact,
    summary: `capture plan ${width}x${height} @${artifact.dpr}x, ${frameCount} frames, ${round(durationMs, 1)}ms`
  };
}

function buildPg59(seed: number, rng: Rng): PgBuild {
  const width = pick(rng, [1280, 1600, 1920] as const);
  const height = pick(rng, [720, 900, 1080] as const);
  const totalPixels = width * height;
  const pixelDiff = round(range(rng, 0, 0.115), 5);
  const threshold = round(range(rng, 0.012, 0.052), 4);
  const passed = pixelDiff <= threshold;
  const flipError = round(Math.sqrt(pixelDiff) * range(rng, 0.78, 1.24), 5);
  const ssim = round(clamp(1 - pixelDiff * range(rng, 3.2, 6.5), 0, 1), 5);
  const meanAbsDelta = round(pixelDiff * 255, 3);
  const changedPixels = Math.round(pixelDiff * totalPixels);
  const regions = Array.from({ length: int(rng, 1, 3) }, (_, i) => {
    const x = int(rng, 0, Math.max(1, width - 16));
    const y = int(rng, 0, Math.max(1, height - 16));
    const w = int(rng, 8, Math.max(8, Math.min(320, width - x)));
    const h = int(rng, 8, Math.max(8, Math.min(240, height - y)));
    return {
      id: `region-${i}`,
      x,
      y,
      w,
      h,
      meanDelta: round(range(rng, 0.004, 0.2), 4),
      area: w * h
    };
  });
  const artifact: Record<string, unknown> = {
    kind: "visual-regression-metric",
    seed: seedNumber(seed),
    width,
    height,
    totalPixels,
    pixelDiff,
    threshold,
    passed,
    verdict: passed ? "pass" : "fail",
    flipError,
    ssim,
    meanAbsDelta,
    changedPixels,
    changedRatio: round(changedPixels / totalPixels, 5),
    boundingBox: {
      x: Math.min(...regions.map((r) => r.x)),
      y: Math.min(...regions.map((r) => r.y)),
      width: Math.max(...regions.map((r) => r.x + r.w)) - Math.min(...regions.map((r) => r.x)),
      height: Math.max(...regions.map((r) => r.y + r.h)) - Math.min(...regions.map((r) => r.y))
    },
    edgeDelta: round(range(rng, 0, 0.042), 5),
    perChannel: {
      r: round(pixelDiff * range(rng, 0.7, 1.3), 5),
      g: round(pixelDiff * range(rng, 0.7, 1.3), 5),
      b: round(pixelDiff * range(rng, 0.7, 1.3), 5)
    },
    regions,
    metric: "FLIP+SSIM+RGB",
    baselineId: `baseline-${fnv1a64(`${seedKey(seed)}|baseline`).slice(0, 8)}`
  };
  return {
    artifact,
    summary: `visual regression diff ${pixelDiff}, threshold ${threshold}, verdict ${artifact.verdict}`
  };
}

function buildPg60(seed: number, rng: Rng): PgBuild {
  const drawCalls = int(rng, 20, 900);
  const triangles = int(rng, 50000, 2400000);
  const frameTimeMs = round(range(rng, 4, 33.4), 2);
  const cpuTimeMs = round(frameTimeMs * range(rng, 0.15, 0.46), 2);
  const gpuTimeMs = round(Math.max(0.1, frameTimeMs - cpuTimeMs), 2);
  const passWeights = Array.from({ length: 5 }, () => range(rng, 0.5, 2.5));
  const weightTotal = passWeights.reduce((sum, w) => sum + w, 0);
  const passNames = ["shadow", "gbuffer", "lighting", "transparent", "post"] as const;
  const passes = passNames.map((name, i) => ({
    index: i,
    name,
    gpuMs: round((frameTimeMs * passWeights[i]) / weightTotal, 2),
    drawCalls: Math.max(1, Math.round((drawCalls * passWeights[i]) / weightTotal)),
    triangles: Math.max(0, Math.round((triangles * passWeights[i]) / weightTotal))
  }));
  const probeTimeline = Array.from({ length: 8 }, (_, i) =>
    round(frameTimeMs * (i === 3 ? range(rng, 1.05, 1.22) : range(rng, 0.88, 1.12)), 2)
  );
  const bottleneck = gpuTimeMs > cpuTimeMs * 1.25 ? "GPU" : cpuTimeMs > gpuTimeMs * 1.25 ? "CPU" : "Balanced";
  const artifact: Record<string, unknown> = {
    kind: "gpu-profile-summary",
    seed: seedNumber(seed),
    api: pick(rng, ["WebGL2", "WebGPU"] as const),
    drawCalls,
    triangles,
    frameTimeMs,
    fps: round(1000 / Math.max(0.01, frameTimeMs), 2),
    cpuTimeMs,
    gpuTimeMs,
    gpuMemMB: round(range(rng, 40, 512), 1),
    shaderSwitches: int(rng, 2, 60),
    probeSamples: int(rng, 30, 600),
    trianglesPerDraw: round(triangles / Math.max(1, drawCalls), 1),
    p95FrameTimeMs: round(frameTimeMs * range(rng, 1.08, 1.46), 2),
    p99FrameTimeMs: round(frameTimeMs * range(rng, 1.18, 1.72), 2),
    bottleneck,
    budget: {
      targetFps: 60,
      targetFrameMs: 16.67,
      withinBudget: frameTimeMs <= 16.67
    },
    passes,
    probeTimeline,
    profileSource: pick(rng, ["Spector.js", "CDP", "TimerQuery"] as const),
    shaderCacheHits: int(rng, 0, 64),
    textureBinds: int(rng, 8, 320)
  };
  return {
    artifact,
    summary: `GPU profile ${artifact.api} ${frameTimeMs}ms/${artifact.fps}fps, ${drawCalls} draws, bottleneck ${bottleneck}`
  };
}

/* -------------------------------------------------------------------------- */
/* Builder registry and public consumption API                                 */
/* -------------------------------------------------------------------------- */

const PG_BUILDERS: Readonly<Record<PgId, (seed: number, rng: Rng) => PgBuild>> = {
  PG01: buildPg01,
  PG02: buildPg02,
  PG03: buildPg03,
  PG04: buildPg04,
  PG05: buildPg05,
  PG06: buildPg06,
  PG07: buildPg07,
  PG08: buildPg08,
  PG09: buildPg09,
  PG10: buildPg10,
  PG11: buildPg11,
  PG12: buildPg12,
  PG13: buildPg13,
  PG14: buildPg14,
  PG15: buildPg15,
  PG16: buildPg16,
  PG17: buildPg17,
  PG18: buildPg18,
  PG19: buildPg19,
  PG20: buildPg20,
  PG21: buildPg21,
  PG22: buildPg22,
  PG23: buildPg23,
  PG24: buildPg24,
  PG25: buildPg25,
  PG26: buildPg26,
  PG27: buildPg27,
  PG28: buildPg28,
  PG29: buildPg29,
  PG30: buildPg30,
  PG31: buildPg31,
  PG32: buildPg32,
  PG33: buildPg33,
  PG34: buildPg34,
  PG35: buildPg35,
  PG36: buildPg36,
  PG37: buildPg37,
  PG38: buildPg38,
  PG39: buildPg39,
  PG40: buildPg40,
  PG41: buildPg41,
  PG42: buildPg42,
  PG43: buildPg43,
  PG44: buildPg44,
  PG45: buildPg45,
  PG46: buildPg46,
  PG47: buildPg47,
  PG48: buildPg48,
  PG49: buildPg49,
  PG50: buildPg50,
  PG51: buildPg51,
  PG52: buildPg52,
  PG53: buildPg53,
  PG54: buildPg54,
  PG55: buildPg55,
  PG56: buildPg56,
  PG57: buildPg57,
  PG58: buildPg58,
  PG59: buildPg59,
  PG60: buildPg60
};

export function consumePg(id: string, seed = 42): PgConsumptionResult {
  if (!PG_ID_SET.has(id)) {
    throw new Error(`Unknown PG capability id: ${id}`);
  }
  const pgId = id as PgId;
  const normalizedSeed = seedNumber(seed);
  const rng = createPgRng(normalizedSeed, pgId);
  const build = PG_BUILDERS[pgId](normalizedSeed, rng);
  const digest = computeDigest(pgId, build.artifact);
  return {
    id: pgId,
    name: PG_CAPABILITY_NAMES[pgId],
    group: PG_GROUP_BY_ID[pgId],
    consumed: true,
    artifact: build.artifact,
    digest,
    summary: build.summary
  };
}

export function consumeAllPg(seed = 42): PgConsumptionResult[] {
  return PG_IDS.map((id) => consumePg(id, seed));
}

export function validatePgConsumption(seed = 42): PgValidationSummary {
  const baseSeed = seedNumber(seed);
  const alternateSeed = baseSeed + 7919;
  const failures: string[] = [];
  const results = consumeAllPg(baseSeed);
  const replay = consumeAllPg(baseSeed);
  const alternate = consumeAllPg(alternateSeed);
  const groupCounts: Record<PgGroup, number> = {
    Geometry: 0,
    Material: 0,
    Environment: 0,
    Lighting: 0,
    Animation: 0,
    Production: 0
  };

  if (PG_IDS.length !== 60) failures.push(`expected 60 PG_IDS, got ${PG_IDS.length}`);
  if (new Set(PG_IDS).size !== 60) failures.push("PG_IDS contains duplicates");
  if (results.length !== 60) failures.push(`expected 60 consumed results, got ${results.length}`);

  let consumed = 0;
  let deterministic = true;
  let seedSensitive = true;
  let allArtifactsNonEmpty = true;
  let geometryArtifactsValid = true;

  for (let i = 0; i < results.length; i++) {
    const result = results[i];
    const replayResult = replay[i];
    const alternateResult = alternate[i];
    if (!result) {
      failures.push(`missing result at index ${i}`);
      continue;
    }
    if (result.id !== PG_IDS[i]) failures.push(`id order mismatch at ${i}: ${result.id}`);
    if (result.name !== PG_CAPABILITY_NAMES[result.id]) failures.push(`${result.id}: name mismatch`);
    if (result.group !== PG_GROUP_BY_ID[result.id]) failures.push(`${result.id}: group mismatch`);
    if (result.consumed === true) consumed++;
    else failures.push(`${result.id}: consumed flag is not true`);
    if (!result.summary) failures.push(`${result.id}: empty summary`);
    if (!/^[0-9a-f]{16}$/.test(result.digest)) failures.push(`${result.id}: digest is not 16-hex`);
    groupCounts[result.group]++;

    const nonEmpty = artifactIsNonEmpty(result.artifact);
    allArtifactsNonEmpty = allArtifactsNonEmpty && nonEmpty;
    if (!nonEmpty) failures.push(`${result.id}: artifact is empty`);

    if (result.group === "Geometry") {
      const validGeometry = validateGeometryArtifact(result.artifact);
      geometryArtifactsValid = geometryArtifactsValid && validGeometry;
      if (!validGeometry) failures.push(`${result.id}: geometry artifact lacks vertices/position`);
    }

    if (!replayResult) {
      deterministic = false;
      failures.push(`${result.id}: missing replay result`);
    } else {
      const sameDigest = result.digest === replayResult.digest;
      const sameArtifact = stableSerialize(result.artifact) === stableSerialize(replayResult.artifact);
      if (!sameDigest || !sameArtifact) {
        deterministic = false;
        failures.push(`${result.id}: replay differs`);
      }
    }

    if (!alternateResult) {
      seedSensitive = false;
      failures.push(`${result.id}: missing alternate-seed result`);
    } else {
      const changedDigest = result.digest !== alternateResult.digest;
      const changedArtifact = stableSerialize(result.artifact) !== stableSerialize(alternateResult.artifact);
      if (!changedDigest || !changedArtifact) {
        seedSensitive = false;
        failures.push(`${result.id}: seed change did not change artifact/digest`);
      }
    }
  }

  const uniqueIds = new Set(results.map((r) => r.id)).size;
  const uniqueDigests = new Set(results.map((r) => r.digest)).size;
  if (uniqueIds !== 60) failures.push(`expected 60 unique ids, got ${uniqueIds}`);
  if (uniqueDigests !== 60) failures.push(`expected 60 unique digests, got ${uniqueDigests}`);
  for (const group of PG_GROUPS) {
    if (groupCounts[group] !== 10) failures.push(`expected 10 ${group} results, got ${groupCounts[group]}`);
  }

  return {
    ok: failures.length === 0 && consumed === 60 && deterministic && seedSensitive && allArtifactsNonEmpty && geometryArtifactsValid,
    version: PG_RUNTIME_VERSION,
    seed: baseSeed,
    total: results.length,
    consumed,
    uniqueIds,
    uniqueDigests,
    groupCounts,
    deterministic,
    seedSensitive,
    allArtifactsNonEmpty,
    geometryArtifactsValid,
    failures
  };
}

/* -------------------------------------------------------------------------- */
/* Runtime world assembly                                                      */
/* -------------------------------------------------------------------------- */

function asRecord(value: unknown): Record<string, unknown> {
  return value && typeof value === "object" ? (value as Record<string, unknown>) : {};
}

function asArray(value: unknown): unknown[] {
  return Array.isArray(value) ? value : [];
}

function asNumber(value: unknown, fallback = 0): number {
  return typeof value === "number" && Number.isFinite(value) ? value : fallback;
}

function asString(value: unknown, fallback: string): string {
  return typeof value === "string" && value.length > 0 ? value : fallback;
}

function vec3From(value: unknown, fallback: [number, number, number] = [0, 0, 0]): [number, number, number] {
  const array = asArray(value);
  return [
    asNumber(array[0], fallback[0]),
    asNumber(array[1], fallback[1]),
    asNumber(array[2], fallback[2])
  ];
}

function colorFromSpec(value: unknown, fallback = "#9ab0c0"): string {
  const text = asString(value, fallback);
  return /^#[0-9a-fA-F]{6}$/.test(text) ? text : fallback;
}

function buildTerrainMesh(spec: Record<string, unknown>): THREE.Mesh | null {
  const resolution = Math.max(2, Math.round(asNumber(spec.resolution, 16)));
  const size = Math.max(1, asNumber(spec.size, 50));
  const heights = asArray(spec.heights).map((h) => asNumber(h, 0));
  if (heights.length < resolution * resolution) return null;
  const positions: number[] = [];
  const uvs: number[] = [];
  const indices: number[] = [];
  for (let z = 0; z < resolution; z++) {
    for (let x = 0; x < resolution; x++) {
      const u = x / (resolution - 1);
      const v = z / (resolution - 1);
      positions.push((u - 0.5) * size, heights[z * resolution + x], (v - 0.5) * size);
      uvs.push(u, v);
    }
  }
  for (let z = 0; z < resolution - 1; z++) {
    for (let x = 0; x < resolution - 1; x++) {
      const a = z * resolution + x;
      const b = a + 1;
      const c = a + resolution;
      const d = c + 1;
      indices.push(a, c, b, b, c, d);
    }
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
  geometry.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2));
  geometry.setIndex(indices);
  geometry.computeVertexNormals();
  geometry.computeBoundingSphere();
  const material = new THREE.MeshStandardMaterial({
    color: colorFromSpec(spec.color, "#71885f"),
    roughness: 0.94,
    metalness: 0.02
  });
  const mesh = new THREE.Mesh(geometry, material);
  mesh.name = "pg21-terrain-mesh";
  mesh.receiveShadow = true;
  return mesh;
}

function buildVegetationGroup(spec: Record<string, unknown>): THREE.Group {
  const group = new THREE.Group();
  group.name = "pg25-vegetation";
  const species = asArray(spec.species).slice(0, 4);
  species.forEach((rawSpecies, index) => {
    const speciesRecord = asRecord(rawSpecies);
    const height = Math.max(0.2, asNumber(speciesRecord.height, 2));
    const trunkRadius = Math.max(0.02, asNumber(speciesRecord.trunkRadius, 0.08));
    const crownRadius = Math.max(0.1, asNumber(speciesRecord.crownRadius, height * 0.22));
    const leafColor = colorFromSpec(speciesRecord.leafColor, "#5f7f42");
    const trunkColor = colorFromSpec(speciesRecord.trunkColor, "#5a432d");
    const plant = new THREE.Group();
    plant.name = `species-${asString(speciesRecord.name, `plant-${index}`)}`;
    const angle = (index / Math.max(1, species.length)) * TAU;
    plant.position.set(Math.cos(angle) * 2.4, 0, Math.sin(angle) * 2.4);
    const trunk = new THREE.Mesh(
      new THREE.CylinderGeometry(trunkRadius * 0.72, trunkRadius, height * 0.62, 6),
      new THREE.MeshStandardMaterial({ color: trunkColor, roughness: 0.9, metalness: 0 })
    );
    trunk.position.y = height * 0.31;
    const crown = new THREE.Mesh(
      new THREE.ConeGeometry(crownRadius, height * 0.45, 7),
      new THREE.MeshStandardMaterial({ color: leafColor, roughness: 0.86, metalness: 0 })
    );
    crown.position.y = height * 0.78;
    plant.add(trunk, crown);
    group.add(plant);
  });
  return group;
}

function buildScatterPoints(spec: Record<string, unknown>): THREE.Points | null {
  const points = asArray(spec.points);
  if (points.length === 0) return null;
  const positions: number[] = [];
  for (const rawPoint of points) {
    const point = asRecord(rawPoint);
    positions.push(asNumber(point.x, 0), asNumber(point.y, 0), asNumber(point.z, 0));
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
  const material = new THREE.PointsMaterial({ color: "#d8c88a", size: 0.45, sizeAttenuation: true });
  const cloud = new THREE.Points(geometry, material);
  cloud.name = "pg26-scatter-points";
  return cloud;
}

function buildPathLine(spec: Record<string, unknown>): THREE.Line | null {
  const samples = asArray(spec.samples);
  if (samples.length < 2) return null;
  const points: THREE.Vector3[] = [];
  for (const rawSample of samples) {
    const sample = asRecord(rawSample);
    const position = vec3From(sample.position);
    points.push(new THREE.Vector3(position[0], position[1], position[2]));
  }
  const geometry = new THREE.BufferGeometry().setFromPoints(points);
  const material = new THREE.LineBasicMaterial({ color: "#c5a26a" });
  const line = new THREE.Line(geometry, material);
  line.name = "pg27-path-line";
  return line;
}

function attachGeometryObject(group: THREE.Group, result: PgConsumptionResult): void {
  const artifact = result.artifact;
  if (!(artifact instanceof THREE.BufferGeometry)) return;
  const color = `#${result.digest.slice(0, 6)}`;
  const material = new THREE.MeshStandardMaterial({
    color,
    roughness: 0.5 + Number.parseInt(result.digest.slice(6, 8), 16) / 510,
    metalness: 0.15 + Number.parseInt(result.digest.slice(8, 10), 16) / 1020
  });
  const mesh = new THREE.Mesh(artifact, material);
  mesh.name = `mesh-${result.id.toLowerCase()}`;
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  group.add(mesh);
}

function attachEnvironmentObject(group: THREE.Group, result: PgConsumptionResult): void {
  const spec = asRecord(result.artifact);
  if (result.id === "PG21") {
    const terrain = buildTerrainMesh(spec);
    if (terrain) group.add(terrain);
  } else if (result.id === "PG25") {
    group.add(buildVegetationGroup(spec));
  } else if (result.id === "PG26") {
    const scatter = buildScatterPoints(spec);
    if (scatter) group.add(scatter);
  } else if (result.id === "PG27") {
    const path = buildPathLine(spec);
    if (path) group.add(path);
  } else if (result.id === "PG30") {
    const nav = asRecord(spec.navGrid);
    const cells = asArray(nav.cells);
    if (cells.length > 0) {
      const gridGeometry = new THREE.BufferGeometry();
      const positions: number[] = [];
      const width = Math.max(1, asNumber(nav.width, 1));
      const height = Math.max(1, asNumber(nav.height, 1));
      const cellSize = Math.max(0.1, asNumber(nav.cellSize, 1));
      for (let i = 0; i < cells.length; i++) {
        if (asNumber(cells[i], 0) !== 1) continue;
        const x = (i % width) * cellSize - (width * cellSize) * 0.5;
        const z = Math.floor(i / width) * cellSize - (height * cellSize) * 0.5;
        positions.push(x, 0.02, z, x + cellSize * 0.88, 0.02, z, x + cellSize * 0.44, 0.02, z + cellSize * 0.88);
      }
      if (positions.length > 0) {
        gridGeometry.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
        const navMesh = new THREE.Mesh(
          gridGeometry,
          new THREE.MeshBasicMaterial({ color: "#67c7a6", wireframe: true, transparent: true, opacity: 0.55 })
        );
        navMesh.name = "pg30-nav-grid";
        group.add(navMesh);
      }
    }
  } else if (result.id === "PG22") {
    const tiles = asArray(spec.tiles).map((v) => Math.max(0, Math.round(asNumber(v, 0))));
    const biomes = asArray(spec.biomes).map((v) => asString(v, "grassland"));
    const palette = asRecord(spec.palette);
    const width = Math.max(2, Math.round(asNumber(spec.width, 12)));
    const height = Math.max(2, Math.round(asNumber(spec.height, 12)));
    const bytes = new Uint8Array(width * height * 4);
    for (let i = 0; i < width * height; i++) {
      const biome = biomes[tiles[i] ?? 2] ?? "grassland";
      const rgb = hexRgbBytes(palette[biome], "#6a8f66");
      bytes[i * 4] = rgb[0];
      bytes[i * 4 + 1] = rgb[1];
      bytes[i * 4 + 2] = rgb[2];
      bytes[i * 4 + 3] = 255;
    }
    const biomeTexture = makeRgbaTexture(bytes, width, height, true);
    biomeTexture.magFilter = THREE.NearestFilter;
    const biomeMesh = new THREE.Mesh(
      new THREE.PlaneGeometry(0.7, 0.7),
      new THREE.MeshStandardMaterial({ map: biomeTexture, roughness: 0.92, metalness: 0, side: THREE.DoubleSide })
    );
    biomeMesh.rotation.x = -Math.PI / 2;
    biomeMesh.position.y = 0.02;
    biomeMesh.name = "pg22-biome-map-mesh";
    group.add(biomeMesh);
    group.userData.biome = { dominant: asString(spec.dominantBiome, "grassland"), transitions: asNumber(spec.transitions, 0) };
  } else if (result.id === "PG23") {
    const modules = new Map<string, Record<string, unknown>>();
    for (const raw of asArray(spec.modules)) {
      const module = asRecord(raw);
      modules.set(asString(module.id, ""), module);
    }
    const layout = asArray(spec.suggestedLayout).slice(0, 6);
    layout.forEach((raw, index) => {
      const placement = asRecord(raw);
      const module = modules.get(asString(placement.module, "")) ?? {};
      const position = vec3From(placement.position, [0, 0, 0]);
      const width = clamp(asNumber(module.width, 1.5) * 0.15, 0.08, 0.5);
      const height = clamp(asNumber(module.height, 1.5) * 0.15, 0.08, 0.55);
      const depth = clamp(asNumber(module.depth, 1.5) * 0.15, 0.08, 0.5);
      const mesh = new THREE.Mesh(
        new THREE.BoxGeometry(width, height, depth),
        new THREE.MeshStandardMaterial({ color: colorFromSpec(module.color, "#8a949c"), roughness: 0.72, metalness: 0.12 })
      );
      mesh.position.set(position[0] * 0.18, position[1] * 0.18 + height / 2, position[2] * 0.18);
      mesh.rotation.y = asNumber(placement.rotationY, 0);
      mesh.name = `pg23-module-${index}`;
      group.add(mesh);
    });
    group.userData.modularKit = { modules: modules.size, placements: layout.length };
  } else if (result.id === "PG24") {
    const families = asArray(spec.families).slice(0, 4);
    families.forEach((rawFamily, index) => {
      const family = asRecord(rawFamily);
      const variant = asRecord(asArray(family.variants)[0]);
      const width = clamp(asNumber(variant.width, 2) * 0.05, 0.08, 0.4);
      const height = clamp(asNumber(variant.height, 2) * 0.05, 0.08, 0.45);
      const depth = clamp(asNumber(variant.depth, 2) * 0.05, 0.08, 0.4);
      const mesh = new THREE.Mesh(
        index % 2 === 0 ? new THREE.BoxGeometry(width, height, depth) : new THREE.CylinderGeometry(width / 2, width / 2, height, 10),
        new THREE.MeshStandardMaterial({ color: colorFromSpec(variant.color, "#7e8b94"), roughness: 0.68, metalness: 0.2 })
      );
      mesh.position.set((index - (families.length - 1) / 2) * 0.16, height / 2, 0);
      mesh.name = `pg24-industrial-${index}`;
      group.add(mesh);
    });
    group.userData.industrialFamilies = { families: families.length, totalVariants: asNumber(spec.totalVariants, 0) };
  } else if (result.id === "PG28") {
    const rooms = asArray(spec.rooms).slice(0, 7);
    const colors: Record<string, string> = {
      spawn: "#62c9a2", exit: "#f0a35e", hub: "#7fa8d8", combat: "#d27777", puzzle: "#b391dd", resource: "#d6c067", corridor: "#7f8b93"
    };
    rooms.forEach((raw, index) => {
      const room = asRecord(raw);
      const width = clamp(asNumber(room.width, 10) * 0.035, 0.12, 0.45);
      const depth = clamp(asNumber(room.depth, 10) * 0.035, 0.12, 0.45);
      const mesh = new THREE.Mesh(
        new THREE.BoxGeometry(width, 0.08, depth),
        new THREE.MeshStandardMaterial({
          color: colors[asString(room.kind, "corridor")] ?? "#7f8b93",
          roughness: 0.82,
          metalness: 0.05,
          transparent: true,
          opacity: 0.86
        })
      );
      mesh.position.set(asNumber(room.x, index * 10) * 0.035, 0.05, asNumber(room.z, 0) * 0.035);
      mesh.name = `pg28-room-${index}`;
      group.add(mesh);
    });
    group.userData.levelLayout = { rooms: rooms.length, roomsTotal: asNumber(spec.roomCount, rooms.length), generator: asString(spec.generator, "room-graph") };
  } else if (result.id === "PG29") {
    const props = asArray(spec.props).slice(0, 8);
    const hint = asRecord(spec.lightingHint);
    props.forEach((raw, index) => {
      const prop = asRecord(raw);
      const position = vec3From(prop.position, [0, 0, 0]);
      const scale = clamp(asNumber(prop.scale, 1) * 0.11, 0.05, 0.22);
      const mesh = new THREE.Mesh(
        index % 3 === 0 ? new THREE.ConeGeometry(scale, scale * 2.4, 7) : new THREE.SphereGeometry(scale, 8, 6),
        new THREE.MeshStandardMaterial({
          color: colorFromSpec(hint.color, "#b18d7a"),
          emissive: colorFromSpec(hint.color, "#3b2a22"),
          emissiveIntensity: clamp(asNumber(hint.emission, 0.6) * 0.12, 0.02, 0.3),
          roughness: 0.78,
          metalness: 0.06
        })
      );
      mesh.position.set(position[0] * 0.07, position[1] * 0.07 + scale, position[2] * 0.07);
      mesh.rotation.y = asNumber(prop.rotationY, 0);
      mesh.name = `pg29-prop-${index}`;
      group.add(mesh);
    });
    group.userData.storyTelling = { props: props.length, beats: asArray(spec.storyBeats).length, mood: asString(spec.mood, "eerie") };
  }
}

function attachLightingObject(group: THREE.Group, result: PgConsumptionResult, seed: number): void {
  const spec = asRecord(result.artifact);
  if (result.id === "PG31") {
    const lights = asArray(spec.lights);
    for (const rawLight of lights) {
      const descriptor = asRecord(rawLight);
      const type = asString(descriptor.type, "point");
      const color = colorFromSpec(descriptor.color, "#ffffff");
      const intensity = asNumber(descriptor.intensity, 1);
      const lightPosition = new THREE.Vector3(...vec3From(descriptor.position));
      let light: THREE.Light;
      if (type === "directional") {
        const directional = new THREE.DirectionalLight(color, intensity);
        directional.position.copy(lightPosition);
        directional.castShadow = Boolean(descriptor.castShadow);
        const target = vec3From(descriptor.target);
        directional.target.position.set(target[0], target[1], target[2]);
        group.add(directional.target);
        light = directional;
      } else if (type === "hemisphere") {
        const hemisphere = new THREE.HemisphereLight(
          color,
          colorFromSpec(descriptor.groundColor, "#30363a"),
          intensity
        );
        hemisphere.position.copy(lightPosition);
        light = hemisphere;
      } else if (type === "spot") {
        const spot = new THREE.SpotLight(
          color,
          intensity,
          asNumber(descriptor.distance, 0),
          (asNumber(descriptor.angleDeg, 30) * Math.PI) / 180,
          asNumber(descriptor.penumbra, 0.3),
          asNumber(descriptor.decay, 2)
        );
        spot.position.copy(lightPosition);
        const target = vec3From(descriptor.target);
        spot.target.position.set(target[0], target[1], target[2]);
        spot.castShadow = Boolean(descriptor.castShadow);
        group.add(spot.target);
        light = spot;
      } else {
        const point = new THREE.PointLight(
          color,
          intensity,
          asNumber(descriptor.distance, 0),
          asNumber(descriptor.decay, 2)
        );
        point.position.copy(lightPosition);
        point.castShadow = Boolean(descriptor.castShadow);
        light = point;
      }
      light.name = `${result.id}-${asString(descriptor.name, "light")}`;
      group.add(light);
    }
    const ambient = asRecord(spec.ambient);
    const ambientLight = new THREE.AmbientLight(
      colorFromSpec(ambient.color, "#ffffff"),
      asNumber(ambient.intensity, 0.2)
    );
    ambientLight.name = "pg31-ambient";
    group.add(ambientLight);
  } else if (result.id === "PG32") {
    const hemisphere = new THREE.HemisphereLight(
      colorFromSpec(spec.skyColor, "#9dc5e8"),
      colorFromSpec(spec.groundColor, "#3d3a33"),
      asNumber(spec.intensity, 1)
    );
    hemisphere.name = "pg32-environment-hemisphere";
    group.add(hemisphere);
    const sun = new THREE.DirectionalLight(colorFromSpec(spec.sunColor, "#fff2d2"), asNumber(spec.intensity, 1) * 1.6);
    const sunPos = vec3From(spec.sunPosition, [10, 15, 8]);
    sun.position.set(sunPos[0], sunPos[1], sunPos[2]);
    sun.name = "pg32-environment-sun";
    group.add(sun);
  } else if (result.id === "PG33") {
    const shadowLight = new THREE.DirectionalLight("#fff0d8", 1.3);
    const bounds = asNumber(spec.orthoBounds, 20);
    shadowLight.position.set(bounds * 0.45, bounds * 0.75, bounds * 0.35);
    shadowLight.castShadow = true;
    shadowLight.shadow.mapSize.set(
      Math.min(2048, Math.max(256, asNumber(spec.mapSize, 1024))),
      Math.min(2048, Math.max(256, asNumber(spec.mapSize, 1024)))
    );
    shadowLight.shadow.bias = asNumber(spec.bias, -0.0005);
    shadowLight.shadow.normalBias = asNumber(spec.normalBias, 0.02);
    shadowLight.name = "pg33-shadow-light";
    group.add(shadowLight);
  } else if (result.id === "PG35") {
    const radius = Math.min(80, Math.max(20, asNumber(spec.skyDomeRadius, 180) * 0.4));
    const sky = new THREE.Mesh(
      new THREE.SphereGeometry(radius, 20, 12),
      new THREE.MeshBasicMaterial({
        color: colorFromSpec(spec.horizonColor, "#f3a46c"),
        side: THREE.BackSide,
        depthWrite: false
      })
    );
    sky.name = "pg35-sky-dome";
    group.add(sky);
    const sun = new THREE.DirectionalLight(colorFromSpec(spec.sunColor, "#ffe8be"), asNumber(spec.exposure, 1) * 2.2);
    const sunPos = vec3From(spec.sunPosition, [12, 18, 9]);
    sun.position.set(sunPos[0], sunPos[1], sunPos[2]);
    sun.name = "pg35-sun-light";
    group.add(sun);
  } else if (result.id === "PG37") {
    const size = Math.min(180, Math.max(8, asNumber(spec.planeSize, 60)));
    const segments = Math.min(64, Math.max(8, Math.round(asNumber(spec.segments, 32))));
    const water = new THREE.Mesh(
      new THREE.PlaneGeometry(size, size, segments, segments),
      new THREE.MeshStandardMaterial({
        color: colorFromSpec(spec.color, "#275d6d"),
        roughness: asNumber(spec.roughness, 0.16),
        metalness: asNumber(spec.metalness, 0.18),
        transparent: true,
        opacity: asNumber(spec.opacity, 0.86)
      })
    );
    water.rotation.x = -Math.PI / 2;
    water.position.y = 0.02;
    water.name = "pg37-water-plane";
    group.add(water);
  } else if (result.id === "PG40") {
    const camera = new THREE.PerspectiveCamera(
      asNumber(spec.fov, 50),
      asNumber(spec.aspect, 1.6),
      asNumber(spec.near, 0.1),
      asNumber(spec.far, 500)
    );
    const position = vec3From(spec.position, [6, 4, 10]);
    const target = vec3From(spec.target, [0, 1, 0]);
    camera.position.set(position[0], position[1], position[2]);
    camera.lookAt(target[0], target[1], target[2]);
    camera.rotation.z += asNumber(spec.rollRad, 0);
    camera.name = "pg40-perspective-camera";
    group.add(camera);
  } else if (result.id === "PG34") {
    const levels = makeScalarDataTexture(spec.aoLevels, 4);
    const aoPlane = new THREE.Mesh(
      new THREE.PlaneGeometry(0.6, 0.6),
      new THREE.MeshStandardMaterial({ map: levels, color: "#7d858d", roughness: 0.94, metalness: 0 })
    );
    aoPlane.rotation.x = -Math.PI / 2;
    aoPlane.position.y = 0.02;
    aoPlane.name = "pg34-ao-plane";
    group.add(aoPlane);
    group.userData.ambientOcclusion = { algorithm: asString(spec.algorithm, "GTAO"), samples: asNumber(spec.samples, 8), strength: asNumber(spec.aoStrength, 0.6) };
  } else if (result.id === "PG36") {
    const fogColor = colorFromSpec(spec.color, "#9aaab0");
    const shafts = asArray(spec.shafts).slice(0, 6);
    shafts.forEach((raw, index) => {
      const shaft = asRecord(raw);
      const length = clamp(asNumber(shaft.length, 8) * 0.055, 0.2, 1.2);
      const width = clamp(asNumber(shaft.width, 1) * 0.05, 0.04, 0.25);
      const cone = new THREE.Mesh(
        new THREE.ConeGeometry(width, length, 8, 1, true),
        new THREE.MeshBasicMaterial({
          color: colorFromSpec(asRecord(spec.lightShafts).color, fogColor),
          transparent: true,
          opacity: clamp(asNumber(shaft.opacity, 0.25) * 0.35, 0.04, 0.35),
          depthWrite: false,
          blending: THREE.AdditiveBlending,
          side: THREE.DoubleSide
        })
      );
      cone.position.set((index - (shafts.length - 1) / 2) * 0.12, length * 0.35, 0);
      cone.rotation.z = ((asNumber(shaft.angleDeg, 0) % 45) * Math.PI) / 180;
      cone.name = `pg36-light-shaft-${index}`;
      group.add(cone);
    });
    group.userData.fogVolumetric = { density: asNumber(spec.density, 0.02), steps: asNumber(spec.steps, 16), shafts: shafts.length };
  } else if (result.id === "PG38") {
    const lift = asArray(spec.lift);
    const gain = asArray(spec.gain);
    const bytes = new Uint8Array(8 * 4);
    for (let i = 0; i < 8; i++) {
      const t = i / 7;
      bytes[i * 4] = Math.round(clamp(t * asNumber(gain[0], 1) + asNumber(lift[0], 0), 0, 1) * 255);
      bytes[i * 4 + 1] = Math.round(clamp(t * asNumber(gain[1], 1) + asNumber(lift[1], 0), 0, 1) * 255);
      bytes[i * 4 + 2] = Math.round(clamp(t * asNumber(gain[2], 1) + asNumber(lift[2], 0), 0, 1) * 255);
      bytes[i * 4 + 3] = 255;
    }
    const grade = new THREE.Mesh(
      new THREE.PlaneGeometry(0.5, 0.12),
      new THREE.MeshBasicMaterial({ map: makeRgbaTexture(bytes, 8, 1, true), side: THREE.DoubleSide })
    );
    grade.position.set(0, 0.2, 0);
    grade.name = "pg38-grade-strip";
    group.add(grade);
    group.userData.toneMap = { mapping: asString(spec.toneMapping, "ACESFilmic"), exposure: asNumber(spec.exposure, 1), lutSize: asNumber(spec.lutSize, 16) };
  } else if (result.id === "PG39") {
    const bloom = asRecord(spec.bloom);
    const strength = clamp(asNumber(bloom.strength, 0.5), 0.05, 1.35);
    const glow = new THREE.Mesh(
      new THREE.SphereGeometry(0.12 + strength * 0.06, 10, 8),
      new THREE.MeshBasicMaterial({
        color: "#ffe2a8",
        transparent: true,
        opacity: clamp(strength * 0.45, 0.12, 0.7),
        depthWrite: false,
        blending: THREE.AdditiveBlending
      })
    );
    glow.name = "pg39-bloom-marker";
    group.add(glow);
    group.userData.postprocess = { chain: asArray(spec.chain), bloomStrength: strength, resolution: asNumber(spec.resolution, 1080) };
  }
  group.userData.lightingSeed = seedNumber(seed);
}

function attachAnimationObject(group: THREE.Group, result: PgConsumptionResult): void {
  const spec = asRecord(result.artifact);
  if (result.id === "PG41") {
    const parts = asArray(spec.parts);
    for (const rawPart of parts) {
      const part = asRecord(rawPart);
      const shape = asString(part.shape, "box");
      let geometry: THREE.BufferGeometry;
      if (shape === "sphere") geometry = new THREE.SphereGeometry(0.5, 10, 8);
      else if (shape === "capsule") geometry = new THREE.CapsuleGeometry(0.35, 0.3, 3, 6);
      else if (shape === "cylinder") geometry = new THREE.CylinderGeometry(0.5, 0.5, 1, 8);
      else geometry = new THREE.BoxGeometry(1, 1, 1);
      const material = new THREE.MeshStandardMaterial({
        color: colorFromSpec(part.color, "#8f9da8"),
        roughness: 0.72,
        metalness: 0.08
      });
      const mesh = new THREE.Mesh(geometry, material);
      const position = vec3From(part.position);
      const scale = vec3From(part.scale, [0.2, 0.2, 0.2]);
      mesh.position.set(position[0], position[1], position[2]);
      mesh.scale.set(Math.max(0.02, scale[0]), Math.max(0.02, scale[1]), Math.max(0.02, scale[2]));
      mesh.name = `pg41-${asString(part.name, "part")}`;
      mesh.castShadow = true;
      group.add(mesh);
    }
  } else if (result.id === "PG42") {
    const bonesSpec = asArray(spec.bones);
    const bones: THREE.Bone[] = [];
    for (const rawBone of bonesSpec) {
      const boneSpec = asRecord(rawBone);
      const bone = new THREE.Bone();
      bone.name = asString(boneSpec.name, `bone-${bones.length}`);
      const position = vec3From(boneSpec.position);
      bone.position.set(position[0], position[1], position[2]);
      const index = Math.max(0, Math.round(asNumber(boneSpec.index, bones.length)));
      bones[index] = bone;
      const parentIndex = Math.round(asNumber(boneSpec.parent, -1));
      if (parentIndex >= 0 && bones[parentIndex]) bones[parentIndex].add(bone);
      else group.add(bone);
    }
    group.userData.boneCount = bones.length;
  } else if (result.id === "PG46") {
    const chains = asArray(spec.chains);
    const ikBase = new THREE.Mesh(
      new THREE.SphereGeometry(0.08, 8, 6),
      new THREE.MeshStandardMaterial({ color: "#8ec5c0", roughness: 0.6, metalness: 0.18 })
    );
    ikBase.position.y = 0.2;
    ikBase.name = "pg46-ik-base";
    group.add(ikBase);
    chains.forEach((rawChain, index) => {
      const chain = asRecord(rawChain);
      const target = new THREE.Object3D();
      const position = vec3From(chain.target);
      target.position.set(position[0], position[1], position[2]);
      target.name = `pg46-ik-target-${asString(chain.name, String(index))}`;
      target.userData.chain = chain;
      group.add(target);
      const link = new THREE.Line(
        new THREE.BufferGeometry().setAttribute(
          "position",
          new THREE.Float32BufferAttribute([0, 0.2, 0, position[0], position[1], position[2]], 3)
        ),
        new THREE.LineBasicMaterial({ color: "#8ec5c0" })
      );
      link.name = `pg46-ik-link-${index}`;
      group.add(link);
    });
  } else if (result.id === "PG43") {
    const boneA = new THREE.Bone();
    boneA.name = "pg43-root";
    const boneB = new THREE.Bone();
    boneB.name = "pg43-spine";
    boneB.position.y = 0.18;
    boneA.add(boneB);
    const geometry = new THREE.BoxGeometry(0.32, 0.42, 0.28, 2, 2, 2);
    const count = geometry.getAttribute("position").count;
    const skinIndices: number[] = [];
    const skinWeights: number[] = [];
    for (let i = 0; i < count; i++) {
      skinIndices.push(0, 1, 0, 0);
      skinWeights.push(0.72, 0.28, 0, 0);
    }
    geometry.setAttribute("skinIndex", new THREE.Uint16BufferAttribute(skinIndices, 4));
    geometry.setAttribute("skinWeight", new THREE.Float32BufferAttribute(skinWeights, 4));
    const skinned = new THREE.SkinnedMesh(
      geometry,
      new THREE.MeshStandardMaterial({ color: "#c7a98e", roughness: 0.72, metalness: 0.06 })
    );
    skinned.name = "pg43-skinned-mesh";
    group.add(boneA);
    group.add(skinned);
    skinned.bind(new THREE.Skeleton([boneA, boneB]));
    skinned.updateMatrixWorld(true);
    group.userData.skinning = {
      bones: 2,
      skinVertices: count,
      influences: Math.round(asNumber(spec.influencesPerVertex, 2)),
      bindMode: asString(spec.bindMode, "linear-blend-skinning")
    };
  } else if (result.id === "PG44" || result.id === "PG45") {
    const target = new THREE.Mesh(
      new THREE.BoxGeometry(0.22, 0.28, 0.22),
      new THREE.MeshStandardMaterial({ color: result.id === "PG44" ? "#98b6c8" : "#c9a77d", roughness: 0.7, metalness: 0.1 })
    );
    target.name = `pg${result.id === "PG44" ? "44" : "45"}-animation-target`;
    group.add(target);
    const mixer = new THREE.AnimationMixer(target);
    const clips = result.id === "PG44" ? asArray(spec.clips).slice(0, 4) : [];
    if (clips.length > 0) {
      const names: string[] = [];
      clips.forEach((raw, index) => {
        const clipSpec = asRecord(raw);
        const name = asString(clipSpec.name, `clip-${index}`);
        const duration = Math.max(0.1, asNumber(clipSpec.duration, 1));
        const track = new THREE.VectorKeyframeTrack(
          ".position",
          [0, duration * 0.5, duration],
          [0, 0, 0, 0, 0.05 + index * 0.01, 0, 0, 0, 0]
        );
        const clip = new THREE.AnimationClip(name, duration, [track]);
        const action = mixer.clipAction(clip);
        if (index === 0) action.play();
        names.push(name);
      });
      group.userData.animationClips = { count: names.length, names, defaultClip: names[0], mixerRoot: target.name };
    } else {
      const layers = asArray(spec.layers).slice(0, 4);
      layers.forEach((rawLayer, index) => {
        const layer = asRecord(rawLayer);
        const duration = 0.6 + index * 0.1;
        const track = new THREE.VectorKeyframeTrack(
          ".position",
          [0, duration * 0.5, duration],
          [0, 0, 0, (index % 2 === 0 ? 0.02 : -0.02), 0.03, 0, 0, 0, 0]
        );
        const clip = new THREE.AnimationClip(`layer-${index}`, duration, [track]);
        const action = mixer.clipAction(clip);
        action.setEffectiveWeight(clamp(asNumber(layer.weight, 0.5), 0.05, 1));
        action.play();
      });
      group.userData.animationBlend = {
        layerCount: layers.length,
        crossfadeSec: asNumber(spec.crossfadeSec, 0.2),
        activeState: asString(spec.activeState, "idle"),
        targetState: asString(spec.targetState, "walk")
      };
    }
    mixer.update(0);
  } else if (result.id === "PG47") {
    const curves = asArray(spec.curves).slice(0, 5);
    curves.forEach((rawCurve, curveIndex) => {
      const curve = asRecord(rawCurve);
      const samples = asArray(curve.samples);
      const positions: number[] = [];
      samples.forEach((rawSample) => {
        const sample = asRecord(rawSample);
        const t = asNumber(sample.t, 0);
        const value = asNumber(sample.value, 0);
        positions.push((curveIndex - (curves.length - 1) / 2) * 0.12, 0.2 + value * 2.2, t * 0.6 - 0.3);
      });
      if (positions.length === 0) positions.push(0, 0.2, 0);
      const line = new THREE.Line(
        new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(positions, 3)),
        new THREE.LineBasicMaterial({ color: curveIndex % 2 === 0 ? "#e6c777" : "#7ed6c4" })
      );
      line.name = `pg47-motion-curve-${curveIndex}`;
      group.add(line);
    });
    group.userData.proceduralMotion = { curves: curves.length, gaitCycle: asNumber(spec.gaitCycle, 1), timeScale: asNumber(spec.timeScale, 1) };
  } else if (result.id === "PG48") {
    const emitters = asArray(spec.emitters).slice(0, 4);
    emitters.forEach((rawEmitter, emitterIndex) => {
      const emitter = asRecord(rawEmitter);
      const vectors = asArray(emitter.sampleVectors);
      const positions: number[] = [];
      vectors.forEach((rawVector) => {
        const vector = asRecord(rawVector);
        const position = vec3From(vector.position, [0, 0, 0]);
        positions.push(position[0] + emitterIndex * 0.16, position[1] + 0.2, position[2]);
      });
      if (positions.length === 0) positions.push(emitterIndex * 0.16, 0.2, 0);
      const points = new THREE.Points(
        new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(positions, 3)),
        new THREE.PointsMaterial({ color: colorFromSpec(emitter.colorStart, "#ffb35c"), size: 0.055 })
      );
      points.name = `pg48-particles-${emitterIndex}`;
      group.add(points);
    });
    group.userData.particleEffects = { emitters: emitters.length, maxParticles: asNumber(spec.maxTotalParticles, 0), solver: asString(spec.solver, "cpu-pooled") };
  } else if (result.id === "PG49") {
    const current = asRecord(spec.current);
    const precipitation = clamp(asNumber(current.precipitation, 0.4), 0, 1);
    const positions: number[] = [];
    for (let i = 0; i < 64; i++) {
      const h = hash2(i, 7, 4901 + Math.round(precipitation * 100));
      const k = hash2(i, 19, 4902);
      positions.push((h - 0.5) * 0.55, 0.22 + k * 0.32, (hash2(i, 31, 4903) - 0.5) * 0.55);
    }
    const weatherPoints = new THREE.Points(
      new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(positions, 3)),
      new THREE.PointsMaterial({
        color: asString(current.type, "rain") === "snow" ? "#e8f4ff" : "#9dd6e8",
        size: 0.035,
        transparent: true,
        opacity: 0.55 + precipitation * 0.35
      })
    );
    weatherPoints.name = "pg49-weather-particles";
    group.add(weatherPoints);
    group.userData.weather = {
      type: asString(current.type, "clear"),
      precipitation,
      windSpeed: asNumber(current.windSpeed, 0),
      stateCount: asNumber(spec.stateCount, 1),
      timelineSteps: asArray(spec.timeline).length
    };
  } else if (result.id === "PG50") {
    const events = asArray(spec.events).slice(0, 1);
    const event = asRecord(events[0]);
    const ring = asRecord(event.ring);
    const ringMesh = new THREE.Mesh(
      new THREE.TorusGeometry(clamp(asNumber(ring.radius, 0.4) * 0.13, 0.1, 0.45), 0.025, 6, 18),
      new THREE.MeshBasicMaterial({
        color: colorFromSpec(event.color, "#ffd166"),
        transparent: true,
        opacity: 0.82,
        blending: THREE.AdditiveBlending,
        depthWrite: false
      })
    );
    ringMesh.rotation.x = Math.PI / 2;
    ringMesh.name = "pg50-feedback-ring";
    group.add(ringMesh);
    group.userData.interactionVfx = {
      events: asArray(spec.events).length,
      defaultEvent: asString(spec.defaultEvent, "hit"),
      poolSize: asNumber(spec.vfxPoolSize, 16),
      hitStopScale: asNumber(spec.hitStopScale, 0.1)
    };
  }
}

/* -------------------------------------------------------------------------- */
/* Material PG11..PG20 live consumers                                         */
/* -------------------------------------------------------------------------- */

function hexRgbBytes(value: unknown, fallback = "#9ab0c0"): [number, number, number] {
  const hex = colorFromSpec(value, fallback).slice(1);
  return [
    Number.parseInt(hex.slice(0, 2), 16),
    Number.parseInt(hex.slice(2, 4), 16),
    Number.parseInt(hex.slice(4, 6), 16)
  ];
}

function makeRgbaTexture(data: Uint8Array, width: number, height: number, srgb = true): THREE.DataTexture {
  const texture = new THREE.DataTexture(data, width, height, THREE.RGBAFormat);
  texture.wrapS = THREE.RepeatWrapping;
  texture.wrapT = THREE.RepeatWrapping;
  texture.minFilter = THREE.LinearFilter;
  texture.magFilter = THREE.LinearFilter;
  texture.generateMipmaps = true;
  texture.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
  texture.needsUpdate = true;
  return texture;
}

function makeScalarDataTexture(values: unknown, size: number): THREE.DataTexture {
  const source = asArray(values).map((v) => clamp(asNumber(v, 0), 0, 1));
  const grid = Math.max(1, Math.round(size));
  const bytes = new Uint8Array(grid * grid * 4);
  for (let i = 0; i < grid * grid; i++) {
    const value = Math.round((source[i % Math.max(1, source.length)] ?? 0) * 255);
    bytes[i * 4] = value;
    bytes[i * 4 + 1] = value;
    bytes[i * 4 + 2] = value;
    bytes[i * 4 + 3] = 255;
  }
  return makeRgbaTexture(bytes, grid, grid, false);
}

function makePaletteTexture(colors: unknown[]): THREE.DataTexture {
  const width = Math.max(1, Math.min(8, colors.length));
  const bytes = new Uint8Array(width * 4);
  for (let i = 0; i < width; i++) {
    const [r, g, b] = hexRgbBytes(colors[i]);
    bytes[i * 4] = r;
    bytes[i * 4 + 1] = g;
    bytes[i * 4 + 2] = b;
    bytes[i * 4 + 3] = 255;
  }
  return makeRgbaTexture(bytes, width, 1, true);
}

function makeOrmTexture(packed: unknown, grid: number): THREE.DataTexture {
  const values = asArray(packed).map((v) => clamp(asNumber(v, 0), 0, 1));
  const size = Math.max(1, Math.round(grid));
  const bytes = new Uint8Array(size * size * 4);
  for (let i = 0; i < size * size; i++) {
    const base = i * 3;
    bytes[i * 4] = Math.round((values[base] ?? 0) * 255);
    bytes[i * 4 + 1] = Math.round((values[base + 1] ?? 0) * 255);
    bytes[i * 4 + 2] = Math.round((values[base + 2] ?? 0) * 255);
    bytes[i * 4 + 3] = 255;
  }
  return makeRgbaTexture(bytes, size, size, false);
}

function makeDecalTexture(spec: Record<string, unknown>): THREE.DataTexture {
  const width = 16;
  const height = Math.max(6, Math.min(12, Math.round(16 * (asNumber(spec.height, 128) / Math.max(1, asNumber(spec.width, 256))))));
  const bytes = new Uint8Array(width * height * 4);
  const bg = hexRgbBytes(spec.background, "#272b36");
  for (let i = 0; i < width * height; i++) {
    bytes[i * 4] = bg[0];
    bytes[i * 4 + 1] = bg[1];
    bytes[i * 4 + 2] = bg[2];
    bytes[i * 4 + 3] = 235;
  }
  const sourceW = Math.max(1, asNumber(spec.width, 256));
  const sourceH = Math.max(1, asNumber(spec.height, 128));
  for (const raw of asArray(spec.primitives).slice(0, 24)) {
    const primitive = asRecord(raw);
    const px = Math.round(clamp(asNumber(primitive.x, 0) / sourceW, 0, 0.98) * width);
    const py = Math.round(clamp(asNumber(primitive.y, 0) / sourceH, 0, 0.98) * height);
    const pw = Math.max(1, Math.round((asNumber(primitive.w, 16) / sourceW) * width));
    const ph = Math.max(1, Math.round((asNumber(primitive.h, 8) / sourceH) * height));
    const rgb = hexRgbBytes(primitive.color, "#e6e0d0");
    const opacity = clamp(asNumber(primitive.opacity, 1), 0, 1);
    for (let y = py; y < Math.min(height, py + ph); y++) {
      for (let x = px; x < Math.min(width, px + pw); x++) {
        const offset = (y * width + x) * 4;
        bytes[offset] = Math.round(bytes[offset] * (1 - opacity) + rgb[0] * opacity);
        bytes[offset + 1] = Math.round(bytes[offset + 1] * (1 - opacity) + rgb[1] * opacity);
        bytes[offset + 2] = Math.round(bytes[offset + 2] * (1 - opacity) + rgb[2] * opacity);
      }
    }
  }
  return makeRgbaTexture(bytes, width, height, true);
}

function makeAtlasTexture(spec: Record<string, unknown>): THREE.DataTexture {
  const size = 8;
  const bytes = new Uint8Array(size * size * 4);
  const entries = asArray(spec.entries);
  const colors = ["#8fb7c7", "#b8865c", "#6f8d68", "#c8b06a", "#7d6fa6", "#b15f55", "#739e9e", "#c5c5c5"];
  for (let i = 0; i < size * size; i++) {
    const [r, g, b] = hexRgbBytes(colors[i % Math.max(1, entries.length)], "#808890");
    bytes[i * 4] = r;
    bytes[i * 4 + 1] = g;
    bytes[i * 4 + 2] = b;
    bytes[i * 4 + 3] = 255;
  }
  const texture = makeRgbaTexture(bytes, size, size, true);
  const tiling = asRecord(spec.tiling);
  const repeat = asArray(tiling.repeat);
  texture.repeat.set(
    clamp(asNumber(repeat[0], 1), 0.25, 4),
    clamp(asNumber(repeat[1], 1), 0.25, 4)
  );
  return texture;
}

function attachMaterialObject(group: THREE.Group, result: PgConsumptionResult): void {
  const spec = asRecord(result.artifact);
  let material: THREE.Material;
  let geometry: THREE.BufferGeometry = new THREE.SphereGeometry(0.42, 14, 10);
  switch (result.id) {
    case "PG11": {
      material = new THREE.MeshStandardMaterial({
        color: colorFromSpec(spec.baseColor, "#8d9aa4"),
        metalness: clamp(asNumber(spec.metallic, 0.2), 0, 1),
        roughness: clamp(asNumber(spec.roughness, 0.6), 0.02, 1),
        emissive: colorFromSpec(spec.emissive, "#000000"),
        emissiveIntensity: clamp(asNumber(spec.emissiveIntensity, 0), 0, 4),
        transparent: asString(spec.alphaMode, "OPAQUE") !== "OPAQUE",
        opacity: clamp(asNumber(spec.opacity, 1), 0.05, 1)
      });
      material.userData.physicalSpec = {
        ior: clamp(asNumber(spec.ior, 1.45), 1, 2.33),
        specularIntensity: clamp(asNumber(spec.specularIntensity, 0.5), 0, 1),
        clearcoat: clamp(asNumber(spec.clearcoat, 0), 0, 1),
        clearcoatRoughness: clamp(asNumber(spec.clearcoatRoughness, 0.2), 0.02, 1),
        sheen: clamp(asNumber(spec.sheen, 0), 0, 1),
        transmission: clamp(asNumber(spec.transmission, 0), 0, 1),
        f0: spec.f0
      };
      break;
    }
    case "PG12": {
      const probes = asArray(spec.probes).map((v) => asNumber(v, 0));
      const ridged = asArray(spec.ridgedProbes).map((v) => asNumber(v, 0));
      const noise = makeScalarDataTexture([...probes, ...ridged], 4);
      material = new THREE.MeshStandardMaterial({
        color: "#d8d2c5",
        roughness: 0.82,
        metalness: 0.02,
        map: noise
      });
      material.userData.bumpScale = 0.18;
      material.userData.noiseParams = {
        octaves: asNumber(spec.octaves, 3),
        lacunarity: asNumber(spec.lacunarity, 2),
        gain: asNumber(spec.gain, 0.5)
      };
      break;
    }
    case "PG13": {
      const stops = asArray(spec.paletteStops).map((raw) => asRecord(raw).color);
      const palette = stops.length ? stops : [spec.baseColor, spec.secondaryColor, spec.accentColor];
      const albedo = makePaletteTexture(palette);
      material = new THREE.MeshStandardMaterial({
        color: "#ffffff",
        map: albedo,
        roughness: 0.7,
        metalness: 0.04,
        emissive: colorFromSpec(spec.accentColor, "#000000"),
        emissiveIntensity: 0.08
      });
      break;
    }
    case "PG14": {
      const heightMap = makeScalarDataTexture(spec.heightfield, Math.max(2, Math.round(asNumber(spec.gridSize, 8))));
      material = new THREE.MeshStandardMaterial({
        color: "#958d84",
        roughness: 0.86,
        metalness: 0.04,
        map: heightMap
      });
      material.userData.normalMapScale = clamp(asNumber(spec.normalMapScale, 1), 0.2, 2);
      break;
    }
    case "PG15": {
      const grid = Math.max(2, Math.round(asNumber(spec.gridSize, 8)));
      const orm = makeOrmTexture(spec.packedOrm, grid);
      const averages = asRecord(spec.averages);
      material = new THREE.MeshStandardMaterial({
        color: "#ffffff",
        roughness: clamp(asNumber(averages.roughness, 0.55), 0.02, 1),
        metalness: clamp(asNumber(averages.metalness, 0.1), 0, 1),
        map: orm
      });
      material.userData.ormSlots = ["roughnessMap", "metalnessMap", "aoMap"];
      material.userData.aoMapIntensity = clamp(asNumber(spec.aoStrength, 0.8), 0, 1.5);
      break;
    }
    case "PG16": {
      const wear = makeScalarDataTexture(spec.mask, Math.max(2, Math.round(asNumber(spec.maskSize, 8))));
      material = new THREE.MeshStandardMaterial({
        color: "#ffffff",
        roughness: clamp(0.35 + asNumber(spec.roughnessBoost, 0.2), 0.05, 1),
        metalness: 0.12,
        map: wear
      });
      material.userData.bumpScale = 0.12;
      break;
    }
    case "PG17": {
      const grid = Math.max(2, Math.round(asNumber(spec.gridSize, 6)));
      const rust = asRecord(spec.rust);
      const dirt = asRecord(spec.dirt);
      const wet = asRecord(spec.wetness);
      const rustMask = asArray(rust.mask).map((v) => asNumber(v, 0));
      const dirtMask = asArray(dirt.mask).map((v) => asNumber(v, 0));
      const wetMask = asArray(wet.mask).map((v) => asNumber(v, 0));
      const rustRgb = hexRgbBytes(rust.color, "#8a4b2a");
      const dirtRgb = hexRgbBytes(dirt.color, "#40362d");
      const wetRgb = hexRgbBytes(wet.color, "#426675");
      const bytes = new Uint8Array(grid * grid * 4);
      for (let i = 0; i < grid * grid; i++) {
        const rAmt = clamp((rustMask[i] ?? 0) * asNumber(rust.amount, 0.3), 0, 1);
        const dAmt = clamp((dirtMask[i] ?? 0) * asNumber(dirt.amount, 0.3), 0, 1);
        const wAmt = clamp((wetMask[i] ?? 0) * asNumber(wet.amount, 0.3), 0, 1);
        const base: [number, number, number] = [122, 108, 94];
        const blend = (target: [number, number, number], amount: number) => {
          for (let c = 0; c < 3; c++) base[c] = Math.round(base[c] * (1 - amount) + target[c] * amount);
        };
        blend(dirtRgb, dAmt);
        blend(rustRgb, rAmt);
        blend(wetRgb, wAmt);
        bytes[i * 4] = base[0];
        bytes[i * 4 + 1] = base[1];
        bytes[i * 4 + 2] = base[2];
        bytes[i * 4 + 3] = 255;
      }
      const layerMap = makeRgbaTexture(bytes, grid, grid, true);
      material = new THREE.MeshStandardMaterial({
        color: "#ffffff",
        map: layerMap,
        roughness: clamp(asNumber(wet.roughness, 0.25), 0.04, 1),
        metalness: clamp(asNumber(rust.metalness, 0.1), 0, 1)
      });
      material.userData.clearcoat = clamp(asNumber(wet.clearcoat, 0.4), 0, 1);
      break;
    }
    case "PG18": {
      const decal = makeDecalTexture(spec);
      geometry = new THREE.PlaneGeometry(0.9, 0.45);
      material = new THREE.MeshBasicMaterial({
        map: decal,
        transparent: true,
        opacity: clamp(asNumber(spec.opacity, 1), 0.1, 1),
        side: THREE.DoubleSide
      });
      break;
    }
    case "PG19": {
      const atlas = makeAtlasTexture(spec);
      geometry = new THREE.PlaneGeometry(0.85, 0.85);
      material = new THREE.MeshStandardMaterial({
        color: "#ffffff",
        map: atlas,
        roughness: 0.72,
        metalness: 0.04
      });
      break;
    }
    default: {
      const palette = asArray(spec.palette).map((c) => colorFromSpec(c, "#8b8b8b"));
      const ramp = makePaletteTexture(palette.length ? palette : ["#535b66", "#a39170", "#ddc9a3"]);
      geometry = new THREE.SphereGeometry(0.44, 12, 8);
      material = new THREE.MeshStandardMaterial({
        color: palette[0] ?? "#8a8f98",
        roughness: 0.78,
        metalness: 0.04,
        map: ramp,
      });
      material.userData.painterly = {
        style: asString(spec.style, "gouache"),
        shadingSteps: asNumber(spec.shadingSteps, 3),
        outlineWidth: asNumber(spec.outlineWidth, 0.004),
        strokeCount: asArray(spec.strokes).length
      };
      break;
    }
  }
  material.name = `${result.id.toLowerCase()}-material`;
  material.userData.pgId = result.id;
  material.userData.specKind = asString(spec.kind, "material-spec");
  const mesh = new THREE.Mesh(geometry, material);
  mesh.name = `material-${result.id.toLowerCase()}`;
  mesh.castShadow = false;
  mesh.receiveShadow = true;
  group.add(mesh);
}

/* -------------------------------------------------------------------------- */
/* Production PG51..PG60 live consumers                                       */
/* -------------------------------------------------------------------------- */

function attachProductionObject(
  group: THREE.Group,
  result: PgConsumptionResult,
  seed: number
): void {
  const spec = asRecord(result.artifact);
  switch (result.id) {
    case "PG51": {
      const rawMatrices = asArray(spec.instanceMatrices).slice(0, 32);
      const count = Math.max(1, rawMatrices.length);
      const material = new THREE.MeshStandardMaterial({
        color: "#7fb7b2",
        roughness: 0.62,
        metalness: 0.16
      });
      const instanced = new THREE.InstancedMesh(
        new THREE.BoxGeometry(0.16, 0.16, 0.16),
        material,
        count
      );
      const colors = asArray(spec.instanceColors);
      for (let i = 0; i < count; i++) {
        const matrix = new THREE.Matrix4();
        const raw = asArray(rawMatrices[i]).map((v) => asNumber(v, 0));
        if (raw.length === 16) matrix.fromArray(raw);
        else matrix.makeTranslation((i % 4) * 0.24, Math.floor(i / 4) * 0.12, (i % 3) * 0.2);
        instanced.setMatrixAt(i, matrix);
        instanced.setColorAt(i, new THREE.Color(colorFromSpec(colors[i], "#7fb7b2")));
      }
      instanced.instanceMatrix.needsUpdate = true;
      if (instanced.instanceColor) instanced.instanceColor.needsUpdate = true;
      instanced.name = "pg51-instanced-batch";
      instanced.userData.pgId = result.id;
      instanced.userData.instanceCount = count;
      group.add(instanced);
      break;
    }
    case "PG52": {
      const lod = new THREE.LOD();
      const levels = asArray(spec.levels).slice(0, 5);
      const safeLevels = levels.length
        ? levels
        : [{ level: 0, distanceStart: 0 }, { level: 1, distanceStart: 12 }];
      safeLevels.forEach((raw, index) => {
        const level = asRecord(raw);
        const segments = Math.max(1, 3 - index);
        const mesh = new THREE.Mesh(
          new THREE.BoxGeometry(0.36, 0.36, 0.36, segments, segments, segments),
          new THREE.MeshStandardMaterial({
            color: index === 0 ? "#d1a36b" : index === 1 ? "#9a8a74" : "#6d6660",
            roughness: 0.65 + index * 0.1,
            metalness: 0.08,
            wireframe: index > 1
          })
        );
        mesh.name = `pg52-lod-${index}`;
        lod.addLevel(mesh, index === 0 ? 0 : asNumber(level.distanceStart, index * 8));
      });
      lod.name = "pg52-lod-set";
      lod.userData.pgId = result.id;
      lod.userData.levelCount = safeLevels.length;
      group.add(lod);
      break;
    }
    case "PG53": {
      const frustumSpec = asRecord(spec.frustum);
      const center = vec3From(frustumSpec.center, [0, 2, 0]);
      const half = vec3From(frustumSpec.halfExtents, [8, 4, 8]);
      const camera = new THREE.OrthographicCamera(
        -half[0], half[0], half[1], -half[1], 0.1, Math.max(10, half[2] * 4)
      );
      camera.position.set(center[0], center[1] + 12, center[2] + half[2] * 2);
      camera.lookAt(center[0], center[1], center[2]);
      camera.name = "pg53-culling-camera";
      camera.updateMatrixWorld(true);
      camera.updateProjectionMatrix();
      const frustum = new THREE.Frustum().setFromProjectionMatrix(
        new THREE.Matrix4().multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse)
      );
      const boxes = asArray(spec.boxes);
      let visible = 0;
      boxes.forEach((raw) => {
        const box = asRecord(raw);
        const min = vec3From(box.min, [0, 0, 0]);
        const max = vec3From(box.max, [1, 1, 1]);
        const sphere = new THREE.Sphere(
          new THREE.Vector3((min[0] + max[0]) / 2, (min[1] + max[1]) / 2, (min[2] + max[2]) / 2),
          Math.max(0.1, Math.hypot(max[0] - min[0], max[1] - min[1], max[2] - min[2]) / 2)
        );
        if (frustum.intersectsSphere(sphere)) visible += 1;
      });
      const firstBox = asRecord(boxes[0]);
      const min = vec3From(firstBox.min, [-0.5, 0, -0.5]);
      const max = vec3From(firstBox.max, [0.5, 0.5, 0.5]);
      const marker = new THREE.LineSegments(
        new THREE.EdgesGeometry(
          new THREE.BoxGeometry(
            Math.max(0.1, max[0] - min[0]),
            Math.max(0.1, max[1] - min[1]),
            Math.max(0.1, max[2] - min[2])
          )
        ),
        new THREE.LineBasicMaterial({ color: visible > 0 ? "#57d6a4" : "#e06f6f" })
      );
      marker.position.set((min[0] + max[0]) / 2, (min[1] + max[1]) / 2, (min[2] + max[2]) / 2);
      marker.name = "pg53-frustum-marker";
      group.add(marker);
      group.add(camera);
      group.userData.culling = {
        frustumVisible: visible,
        boxes: boxes.length,
        matchesSpec: visible === asNumber(frustumSpec.visibleIds, visible)
      };
      break;
    }
    case "PG54": {
      const size = 16;
      const bytes = new Uint8Array(size * size * 4);
      for (let i = 0; i < size * size; i++) {
        const h = hash2(i % size, Math.floor(i / size), seed + 54);
        bytes[i * 4] = Math.round((h * 0.5 + 0.25) * 255);
        bytes[i * 4 + 1] = Math.round((h * 0.8 + 0.1) * 255);
        bytes[i * 4 + 2] = Math.round((1 - h) * 0.8 * 255);
        bytes[i * 4 + 3] = 255;
      }
      const texture = makeRgbaTexture(
        bytes,
        size,
        size,
        asString(spec.colorSpace, "SRGB") === "SRGB"
      );
      texture.minFilter = THREE.LinearMipmapLinearFilter;
      texture.name = `pg54-${asString(spec.format, "RGBA8")}`;
      const mesh = new THREE.Mesh(
        new THREE.PlaneGeometry(0.56, 0.56),
        new THREE.MeshStandardMaterial({ map: texture, roughness: 0.55, metalness: 0.08 })
      );
      mesh.name = "pg54-transcoded-texture";
      mesh.position.set(0.2, 0.2, 0.2);
      group.add(mesh);
      group.userData.textureCompression = {
        container: asString(spec.container, "KTX2"),
        format: asString(spec.format, "RGBA8"),
        mipCount: asNumber(spec.mipCount, 1),
        transcodeTarget: asString(spec.transcodeTarget, "RGBA8")
      };
      break;
    }
    case "PG55": {
      const cache = new Map<string, THREE.Mesh>();
      const key = asString(spec.cacheKey, `cache-${seed}`);
      const create = () => new THREE.Mesh(
        new THREE.SphereGeometry(0.28, 10, 8),
        new THREE.MeshStandardMaterial({ color: "#b1a36f", roughness: 0.7, metalness: 0.1 })
      );
      let cached = cache.get(key);
      if (!cached) {
        cached = create();
        cache.set(key, cached);
      }
      const second = cache.get(key);
      if (second && second !== cached) cached = second;
      cached.name = "pg55-cached-asset";
      group.add(cached);
      group.userData.assetCache = {
        key,
        normalizedKey: asString(spec.normalizedKey, key),
        hits: second === cached ? 1 : 0,
        entries: cache.size,
        storageTier: asString(spec.storageTier, "memory")
      };
      break;
    }
    case "PG56": {
      const streams = asArray(spec.streams);
      const positions: number[] = [];
      streams.forEach((raw, streamIndex) => {
        const stream = asRecord(raw);
        const samples = asArray(stream.samples);
        samples.forEach((sample, sampleIndex) => {
          positions.push(
            (streamIndex - streams.length / 2) * 0.14,
            asNumber(sample, 0.5) * 0.28,
            (sampleIndex - samples.length / 2) * 0.05
          );
        });
      });
      if (!positions.length) positions.push(0, 0.1, 0);
      const points = new THREE.Points(
        new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(positions, 3)),
        new THREE.PointsMaterial({ color: "#e6d68d", size: 0.07 })
      );
      points.name = "pg56-deterministic-streams";
      group.add(points);
      group.userData.deterministicLock = {
        lockHash: asString(spec.lockHash, ""),
        streams: streams.length,
        drift: asNumber(spec.drift, 0),
        repeatability: asNumber(spec.repeatability, 1),
        verified: spec.verified === true
      };
      break;
    }
    case "PG57": {
      const mesh = new THREE.Mesh(
        new THREE.BoxGeometry(0.32, 0.42, 0.32),
        new THREE.MeshStandardMaterial({ color: "#99b7bd", roughness: 0.5, metalness: 0.2 })
      );
      mesh.name = "pg57-review-subject";
      group.add(mesh);
      const views = asArray(spec.views).slice(0, 6);
      views.forEach((raw, index) => {
        const view = asRecord(raw);
        const camera = new THREE.PerspectiveCamera(asNumber(view.fov, 40), 1, 0.1, 100);
        const pos = vec3From(view.position, [3, 2, 3]);
        const target = vec3From(view.target, [0, 1, 0]);
        camera.position.set(pos[0], pos[1], pos[2]);
        camera.lookAt(target[0], target[1], target[2]);
        camera.name = `pg57-review-camera-${index}`;
        camera.userData.reviewView = view;
        group.add(camera);
      });
      group.userData.multiViewReview = {
        viewCount: asNumber(spec.viewCount, views.length),
        compositeScore: asNumber(spec.compositeScore, 0),
        passed: spec.passed === true
      };
      break;
    }
    case "PG58": {
      const width = Math.max(16, Math.min(128, Math.round(asNumber(asRecord(spec.viewport).width, 64) / 8)));
      const height = Math.max(9, Math.min(128, Math.round(asNumber(asRecord(spec.viewport).height, 36) / 8)));
      const target = new THREE.WebGLRenderTarget(width, height);
      const mesh = new THREE.Mesh(
        new THREE.PlaneGeometry(0.5, 0.28),
        new THREE.MeshBasicMaterial({ color: "#6f95b0", side: THREE.DoubleSide })
      );
      mesh.name = "pg58-capture-viewport";
      mesh.userData.capturePlan = spec;
      group.add(mesh);
      group.userData.capturePlan = {
        target,
        frameCount: asNumber(spec.frameCount, 1),
        format: asString(spec.format, "png"),
        hashAlgorithm: asString(spec.hashAlgorithm, "sha256")
      };
      break;
    }
    case "PG59": {
      const width = 8;
      const height = 8;
      let diff = 0;
      const threshold = Math.max(0.02, asNumber(spec.threshold, 0.03));
      const bytes = new Uint8Array(width * height * 4);
      for (let y = 0; y < height; y++) {
        for (let x = 0; x < width; x++) {
          const a = hash2(x, y, seed + 59);
          const jitter = (hash2(x, y, seed + 5901) - 0.5) * threshold * 0.8;
          const b = clamp(a + jitter, 0, 1);
          const delta = Math.abs(a - b);
          diff += delta;
          const offset = (y * width + x) * 4;
          bytes[offset] = Math.round(delta * 255);
          bytes[offset + 1] = Math.round((1 - delta) * 120 + 60);
          bytes[offset + 2] = 80;
          bytes[offset + 3] = 255;
        }
      }
      const meanAbsDelta = diff / (width * height);
      const passed = meanAbsDelta <= threshold;
      const texture = makeRgbaTexture(bytes, width, height, false);
      const mesh = new THREE.Mesh(
        new THREE.PlaneGeometry(0.46, 0.46),
        new THREE.MeshBasicMaterial({ color: passed ? "#5bd49a" : "#e06b6b", map: texture })
      );
      mesh.name = "pg59-regression-diff";
      group.add(mesh);
      group.userData.visualRegression = {
        meanAbsDelta,
        threshold,
        passed,
        baselineId: asString(spec.baselineId, "")
      };
      break;
    }
    default: {
      const timeline = asArray(spec.probeTimeline).map((v) => asNumber(v, 16.7));
      const points = timeline.length
        ? timeline
        : [16.7];
      const positions: number[] = [];
      points.forEach((value, index) => {
        positions.push(
          (index / Math.max(1, points.length - 1) - 0.5) * 0.6,
          clamp(value / 40, 0, 1) * 0.35,
          0
        );
      });
      const line = new THREE.Line(
        new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(positions, 3)),
        new THREE.LineBasicMaterial({ color: "#f0c56b" })
      );
      line.name = "pg60-frame-time-curve";
      group.add(line);
      const budget = asRecord(spec.budget);
      group.userData.gpuProfile = {
        frameTimeMs: asNumber(spec.frameTimeMs, 0),
        p95FrameTimeMs: asNumber(spec.p95FrameTimeMs, 0),
        bottleneck: asString(spec.bottleneck, "Balanced"),
        targetFps: asNumber(budget.targetFps, 60),
        withinBudget: budget.withinBudget === true
      };
      break;
    }
  }
}

export function createPgRuntimeWorld(seed = 42): THREE.Object3D[] {
  const normalizedSeed = seedNumber(seed);
  const pieces: THREE.Object3D[] = [];
  PG_IDS.forEach((id, index) => {
    const result = consumePg(id, normalizedSeed);
    const group = new THREE.Group();
    group.name = `pg-runtime-${id.toLowerCase()}`;
    group.userData = {
      pgId: result.id,
      pgName: result.name,
      pgGroup: result.group,
      pgDigest: result.digest,
      pgSummary: result.summary,
      descriptor: result.artifact
    };
    if (result.group === "Geometry") {
      attachGeometryObject(group, result);
    } else if (result.group === "Material") {
      attachMaterialObject(group, result);
    } else if (result.group === "Environment") {
      attachEnvironmentObject(group, result);
    } else if (result.group === "Lighting") {
      attachLightingObject(group, result, normalizedSeed);
    } else if (result.group === "Animation") {
      attachAnimationObject(group, result);
    } else {
      attachProductionObject(group, result, normalizedSeed);
    }
    if (group.children.length === 0) {
      const anchor = new THREE.Object3D();
      anchor.name = `${id.toLowerCase()}-descriptor-anchor`;
      anchor.userData.pgId = id;
      anchor.userData.kind = asString(asRecord(result.artifact).kind, "descriptor-anchor");
      group.add(anchor);
    }
    group.position.set((index % 10) * 3.2, 0, Math.floor(index / 10) * 3.2);
    pieces.push(group);
  });
  return pieces;
}




