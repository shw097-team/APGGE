import * as THREE from "three";
import { createSeededRandom } from "./core";

export type ProceduralTextureKind =
  | "steel"
  | "rust"
  | "concrete"
  | "wet"
  | "paint"
  | "glass"
  | "brass"
  | "sand"
  | "obsidian"
  | "circuit"
  | "hull"
  | "gold";

const PALETTES: Record<ProceduralTextureKind, [string, string, string]> = {
  steel: ["#48616d", "#92b1bb", "#1d2c36"],
  rust: ["#6d3c29", "#c17847", "#2b1a15"],
  concrete: ["#6d7472", "#a3aaa2", "#363d3e"],
  wet: ["#12313a", "#4d9ca2", "#061218"],
  paint: ["#26566c", "#d1923f", "#122d3b"],
  glass: ["#153644", "#8cd3d8", "#050d13"],
  brass: ["#795a2e", "#e0b86c", "#3b2a16"],
  sand: ["#b58a55", "#f1c987", "#6f4d2e"],
  obsidian: ["#191a28", "#6556a8", "#080811"],
  circuit: ["#0c2b2c", "#60e8cf", "#071414"],
  hull: ["#334654", "#7e9a9f", "#131f28"],
  gold: ["#a77a2e", "#ffe39a", "#4a3014"]
};

export function createProceduralTexture(kind: ProceduralTextureKind, size = 256, seed = 1): THREE.CanvasTexture {
  const canvas = document.createElement("canvas");
  canvas.width = size;
  canvas.height = size;
  const ctx = canvas.getContext("2d");
  if (!ctx) throw new Error("2D canvas unavailable for procedural texture");
  const rng = createSeededRandom(seed + kind.length * 97 + kind.charCodeAt(0));
  const [base, hi, lo] = PALETTES[kind];
  ctx.fillStyle = base;
  ctx.fillRect(0, 0, size, size);

  const image = ctx.getImageData(0, 0, size, size);
  for (let i = 0; i < image.data.length; i += 4) {
    const n = (rng() - 0.5) * 28;
    image.data[i] = Math.max(0, Math.min(255, image.data[i] + n));
    image.data[i + 1] = Math.max(0, Math.min(255, image.data[i + 1] + n));
    image.data[i + 2] = Math.max(0, Math.min(255, image.data[i + 2] + n));
  }
  ctx.putImageData(image, 0, 0);

  const streak = (count: number, vertical = false) => {
    for (let i = 0; i < count; i++) {
      ctx.globalAlpha = 0.08 + rng() * 0.22;
      ctx.fillStyle = rng() > 0.55 ? hi : lo;
      const len = size * (0.12 + rng() * 0.65);
      const width = 1 + rng() * (vertical ? 5 : 2.5);
      if (vertical) ctx.fillRect(rng() * size, rng() * size, width, len);
      else ctx.fillRect(rng() * size, rng() * size, len, width);
    }
    ctx.globalAlpha = 1;
  };

  if (kind === "rust" || kind === "hull" || kind === "steel") streak(90);
  if (kind === "brass" || kind === "gold") streak(140);
  if (kind === "glass" || kind === "obsidian") {
    for (let i = 0; i < 10; i++) {
      ctx.globalAlpha = 0.13;
      ctx.fillStyle = i % 2 ? hi : lo;
      ctx.beginPath();
      ctx.moveTo(rng() * size, 0);
      ctx.lineTo(rng() * size, 0);
      ctx.lineTo(rng() * size, size);
      ctx.lineTo(rng() * size, size);
      ctx.fill();
    }
    ctx.globalAlpha = 1;
  }
  if (kind === "concrete" || kind === "sand") {
    for (let i = 0; i < 70; i++) {
      ctx.globalAlpha = 0.14 + rng() * 0.2;
      ctx.fillStyle = rng() > 0.5 ? hi : lo;
      const r = 1 + rng() * 5;
      ctx.beginPath();
      ctx.arc(rng() * size, rng() * size, r, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalAlpha = 1;
  }
  if (kind === "paint") {
    ctx.globalAlpha = 0.25;
    ctx.strokeStyle = hi;
    ctx.lineWidth = 2;
    for (let x = 0; x <= size; x += size / 4) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, size);
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  }
  if (kind === "circuit") {
    ctx.strokeStyle = hi;
    ctx.lineWidth = 1.5;
    const step = size / 8;
    for (let x = 0; x <= size; x += step) {
      ctx.globalAlpha = 0.18 + rng() * 0.32;
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, size);
      ctx.stroke();
    }
    for (let y = 0; y <= size; y += step) {
      ctx.globalAlpha = 0.15 + rng() * 0.3;
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(size, y);
      ctx.stroke();
    }
    for (let i = 0; i < 28; i++) {
      ctx.globalAlpha = 0.65 + rng() * 0.3;
      ctx.fillStyle = hi;
      ctx.fillRect(Math.floor(rng() * 8) * step - 3, Math.floor(rng() * 8) * step - 3, 6, 6);
    }
    ctx.globalAlpha = 1;
  }

  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.wrapS = THREE.RepeatWrapping;
  texture.wrapT = THREE.RepeatWrapping;
  texture.repeat.set(2, 2);
  texture.anisotropy = 4;
  texture.needsUpdate = true;
  return texture;
}

const MATERIAL_PARAMS: Record<ProceduralTextureKind, Partial<THREE.MeshStandardMaterialParameters>> = {
  steel: { roughness: 0.36, metalness: 0.84 },
  rust: { roughness: 0.88, metalness: 0.25 },
  concrete: { roughness: 0.94, metalness: 0.04 },
  wet: { roughness: 0.24, metalness: 0.58 },
  paint: { roughness: 0.57, metalness: 0.32 },
  glass: { roughness: 0.1, metalness: 0.12, transparent: true, opacity: 0.62 },
  brass: { roughness: 0.34, metalness: 0.86 },
  sand: { roughness: 0.96, metalness: 0.02 },
  obsidian: { roughness: 0.18, metalness: 0.4 },
  circuit: { roughness: 0.48, metalness: 0.38, emissive: new THREE.Color("#0e564b"), emissiveIntensity: 0.55 },
  hull: { roughness: 0.45, metalness: 0.68 },
  gold: { roughness: 0.28, metalness: 0.9 }
};

export function createMaterial(
  kind: ProceduralTextureKind,
  seed = 1,
  options: Partial<THREE.MeshStandardMaterialParameters> = {}
): THREE.MeshStandardMaterial {
  return new THREE.MeshStandardMaterial({
    map: createProceduralTexture(kind, 256, seed),
    ...MATERIAL_PARAMS[kind],
    ...options
  });
}

export function createEmissiveMaterial(color: string, intensity = 2): THREE.MeshStandardMaterial {
  return new THREE.MeshStandardMaterial({
    color,
    emissive: new THREE.Color(color),
    emissiveIntensity: intensity,
    roughness: 0.3,
    metalness: 0.2
  });
}

export function createSkyDome(top: string, bottom: string, horizon = "#ffb36b"): THREE.Mesh {
  const geometry = new THREE.SphereGeometry(180, 32, 18);
  const material = new THREE.ShaderMaterial({
    side: THREE.BackSide,
    depthWrite: false,
    uniforms: {
      topColor: { value: new THREE.Color(top) },
      bottomColor: { value: new THREE.Color(bottom) },
      horizonColor: { value: new THREE.Color(horizon) },
      offset: { value: 18 },
      exponent: { value: 0.72 }
    },
    vertexShader: `
      varying vec3 vWorldPosition;
      void main() {
        vec4 worldPosition = modelMatrix * vec4(position, 1.0);
        vWorldPosition = worldPosition.xyz;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: `
      uniform vec3 topColor;
      uniform vec3 bottomColor;
      uniform vec3 horizonColor;
      uniform float offset;
      uniform float exponent;
      varying vec3 vWorldPosition;
      void main() {
        float h = normalize(vWorldPosition + vec3(0.0, offset, 0.0)).y;
        float t = pow(max(h, 0.0), exponent);
        vec3 lower = mix(bottomColor, horizonColor, smoothstep(-0.15, 0.12, h));
        vec3 color = mix(lower, topColor, t);
        gl_FragColor = vec4(color, 1.0);
      }
    `
  });
  const mesh = new THREE.Mesh(geometry, material);
  mesh.name = "procedural-sky";
  mesh.renderOrder = -10;
  mesh.frustumCulled = false;
  return mesh;
}
