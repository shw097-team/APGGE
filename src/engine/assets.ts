/**
 * Runtime consumption of generated GLB assets (APGGE R5).
 *
 * The GLB files under `public/assets/generated/` are produced deterministically
 * by `scripts/build_procedural_assets.py` from repository recipes; no external
 * art asset is imported. Loading is fail-soft for gameplay (a missing asset is
 * recorded as an error, not silently claimed as consumed) and exposes a
 * readback through `window.__APGGE__.getAssets()` for QA evidence.
 */
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";

export interface AssetLoadOptions {
  position?: [number, number, number];
  scale?: number;
  rotationY?: number;
  shadows?: boolean;
  required?: boolean;
}

export interface AssetConsumptionState {
  requested: number;
  loaded: number;
  failed: string[];
  names: string[];
  triangles: number;
  bytes: number;
  errors: string[];
}

export function createAssetState(): AssetConsumptionState {
  return { requested: 0, loaded: 0, failed: [], names: [], triangles: 0, bytes: 0, errors: [] };
}

function countTriangles(root: THREE.Object3D): number {
  let triangles = 0;
  root.traverse((obj) => {
    if (!(obj instanceof THREE.Mesh)) return;
    const geo = obj.geometry as THREE.BufferGeometry;
    const index = geo.getIndex();
    if (index && index.count > 0) triangles += Math.floor(index.count / 3);
    else {
      const pos = geo.getAttribute("position");
      if (pos) triangles += Math.floor(pos.count / 3);
    }
  });
  return triangles;
}

export async function loadGeneratedGlb(
  scene: THREE.Scene,
  name: string,
  state: AssetConsumptionState,
  options: AssetLoadOptions = {}
): Promise<THREE.Group | null> {
  state.requested += 1;
  const url = new URL(`./assets/generated/${name}.glb`, window.location.href).href;
  try {
    const response = await fetch(url);
    if (!response.ok) throw new Error(`HTTP ${response.status} for ${name}.glb`);
    const buffer = await response.arrayBuffer();
    const loader = new GLTFLoader();
    const gltf = await loader.parseAsync(buffer, "");
    const group = new THREE.Group();
    group.name = `generated-glb:${name}`;
    group.userData = { generatedAsset: name, bytes: buffer.byteLength };
    group.add(gltf.scene);
    const [x, y, z] = options.position ?? [0, 0, 0];
    group.position.set(x, y, z);
    if (options.scale !== undefined) group.scale.setScalar(options.scale);
    if (options.rotationY !== undefined) group.rotation.y = options.rotationY;
    const castShadow = options.shadows !== false;
    group.traverse((obj) => {
      if (obj instanceof THREE.Mesh) {
        obj.castShadow = castShadow;
        obj.receiveShadow = true;
      }
    });
    scene.add(group);
    const triangles = countTriangles(group);
    state.loaded += 1;
    state.names.push(name);
    state.triangles += triangles;
    state.bytes += buffer.byteLength;
    return group;
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    state.failed.push(name);
    state.errors.push(`${name}: ${message}`);
    return null;
  }
}
