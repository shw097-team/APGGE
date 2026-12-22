import * as THREE from "three";
import { createSeededRandom } from "./core";
import { createEmissiveMaterial, createMaterial } from "./materials";

export interface ConsoleHandle extends THREE.Group {
  userData: {
    kind: "breaker-console";
    index: number;
    screen: THREE.Mesh;
    indicator: THREE.Mesh;
    light: THREE.PointLight;
    lever: THREE.Object3D;
  };
}

export interface CellHandle extends THREE.Group {
  userData: {
    kind: "energy-cell";
    core: THREE.Mesh;
    rings: THREE.Mesh[];
    light: THREE.PointLight;
  };
}

function shadows(group: THREE.Object3D): void {
  group.traverse((obj) => {
    if (obj instanceof THREE.Mesh) {
      obj.castShadow = true;
      obj.receiveShadow = true;
    }
  });
}

function mesh(
  geometry: THREE.BufferGeometry,
  material: THREE.Material,
  x = 0,
  y = 0,
  z = 0
): THREE.Mesh {
  const m = new THREE.Mesh(geometry, material);
  m.position.set(x, y, z);
  return m;
}

export function createContainer(seed = 1, variant = 0): THREE.Group {
  const rng = createSeededRandom(seed + 313);
  const group = new THREE.Group();
  group.name = "procedural-container";
  const paintKinds = ["paint", "rust", "hull", "steel"] as const;
  const bodyMat = createMaterial(paintKinds[variant % paintKinds.length], seed + variant);
  const trimMat = createMaterial("steel", seed + 5);
  const darkMat = createMaterial("concrete", seed + 9);
  const width = 2.45 + rng() * 0.2;
  const height = 2.55;
  const length = 5.8 + rng() * 0.8;
  group.add(mesh(new THREE.BoxGeometry(width, height, length), bodyMat, 0, height / 2, 0));
  const ribCount = 5;
  for (let side = -1; side <= 1; side += 2) {
    for (let i = 0; i < ribCount; i++) {
      const z = -length / 2 + 0.35 + (i * (length - 0.7)) / (ribCount - 1);
      group.add(mesh(new THREE.BoxGeometry(0.08, height * 0.9, 0.14), trimMat, side * (width / 2 + 0.04), height / 2, z));
    }
  }
  for (const z of [-length / 2 - 0.05, length / 2 + 0.05]) {
    const frame = mesh(new THREE.BoxGeometry(width + 0.16, height + 0.12, 0.12), trimMat, 0, height / 2, z);
    group.add(frame);
    group.add(mesh(new THREE.BoxGeometry(width * 0.7, height * 0.72, 0.06), darkMat, 0, height / 2, z * 1.045));
    for (const x of [-0.32, 0.32]) {
      group.add(mesh(new THREE.CylinderGeometry(0.025, 0.025, height * 0.7, 6), trimMat, x, height / 2, z * 1.09));
    }
  }
  for (const x of [-width / 2, width / 2]) {
    for (const z of [-length / 2, length / 2]) {
      group.add(mesh(new THREE.BoxGeometry(0.24, 0.22, 0.24), trimMat, x, 0.11, z));
    }
  }
  const stripe = mesh(new THREE.BoxGeometry(width + 0.02, 0.16, 0.04), createEmissiveMaterial("#f2c14e", 0.25), 0, 0.45, length / 2 + 0.13);
  group.add(stripe);
  group.rotation.y = (rng() - 0.5) * 0.06;
  shadows(group);
  return group;
}

export function createCrate(seed = 1): THREE.Group {
  const group = new THREE.Group();
  group.name = "procedural-crate";
  const wood = createMaterial("rust", seed, { roughness: 0.82, metalness: 0.1 });
  const trim = createMaterial("steel", seed + 3);
  const size = 1.15;
  group.add(mesh(new THREE.BoxGeometry(size, size, size), wood, 0, size / 2, 0));
  for (const x of [-size / 2, size / 2]) {
    group.add(mesh(new THREE.BoxGeometry(0.08, size + 0.08, 0.08), trim, x, size / 2, size / 2));
    group.add(mesh(new THREE.BoxGeometry(0.08, size + 0.08, 0.08), trim, x, size / 2, -size / 2));
  }
  group.add(mesh(new THREE.BoxGeometry(size * 0.92, 0.08, 0.08), trim, 0, size * 0.78, size / 2 + 0.01));
  group.add(mesh(new THREE.BoxGeometry(size * 0.92, 0.08, 0.08), trim, 0, size * 0.22, size / 2 + 0.01));
  shadows(group);
  return group;
}

export function createBarrel(seed = 1, color = "#d59635"): THREE.Group {
  const group = new THREE.Group();
  group.name = "procedural-barrel";
  const mat = createMaterial("rust", seed, { color });
  const ringMat = createMaterial("steel", seed + 1);
  group.add(mesh(new THREE.CylinderGeometry(0.38, 0.42, 1.05, 14), mat, 0, 0.525, 0));
  for (const y of [0.22, 0.82]) {
    const ring = mesh(new THREE.TorusGeometry(0.4, 0.035, 6, 18), ringMat, 0, y, 0);
    ring.rotation.x = Math.PI / 2;
    group.add(ring);
  }
  shadows(group);
  return group;
}

export function createBreakerConsole(seed: number, index: number): ConsoleHandle {
  const group = new THREE.Group() as ConsoleHandle;
  group.name = `breaker-console-${index}`;
  const hull = createMaterial("hull", seed + 17);
  const dark = createMaterial("steel", seed + 19);
  const screenMat = createEmissiveMaterial("#ff7a4a", 1.6);
  const indicatorMat = createEmissiveMaterial("#ff4657", 2.3);
  const base = mesh(new THREE.CylinderGeometry(0.9, 1.05, 0.24, 12), dark, 0, 0.12, 0);
  const body = mesh(new THREE.BoxGeometry(1.25, 1.55, 0.85), hull, 0, 1.15, 0);
  const hood = mesh(new THREE.BoxGeometry(1.42, 0.16, 1.02), dark, 0, 2.02, 0);
  group.add(base, body, hood);
  const screen = mesh(new THREE.BoxGeometry(0.72, 0.4, 0.05), screenMat, 0, 1.52, -0.455);
  group.add(screen);
  const indicator = mesh(new THREE.SphereGeometry(0.11, 10, 8), indicatorMat, 0, 2.18, -0.05);
  group.add(indicator);
  const light = new THREE.PointLight("#ff5361", 2.4, 7, 2);
  light.position.set(0, 2.15, -0.2);
  group.add(light);
  const lever = new THREE.Group();
  lever.position.set(0.42, 1.08, -0.49);
  const arm = mesh(new THREE.BoxGeometry(0.09, 0.42, 0.09), dark, 0, 0.18, 0);
  const handle = mesh(new THREE.SphereGeometry(0.085, 8, 6), createEmissiveMaterial("#ffc15a", 0.7), 0, 0.42, 0);
  lever.add(arm, handle);
  lever.rotation.z = -0.65;
  group.add(lever);
  for (const x of [-0.3, -0.08, 0.14]) {
    group.add(mesh(new THREE.BoxGeometry(0.12, 0.07, 0.04), dark, x, 1.18, -0.46));
  }
  const cableCurve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(0.62, 0.25, -0.2),
    new THREE.Vector3(0.95, 0.6, -0.2),
    new THREE.Vector3(1.1, 1.2, -0.2),
    new THREE.Vector3(0.75, 1.82, -0.2)
  ]);
  group.add(mesh(new THREE.TubeGeometry(cableCurve, 16, 0.045, 6, false), dark));
  group.userData = { kind: "breaker-console", index, screen, indicator, light, lever };
  shadows(group);
  return group;
}

export function createEnergyCell(seed = 1): CellHandle {
  const group = new THREE.Group() as CellHandle;
  group.name = "procedural-energy-cell";
  const coreMat = createEmissiveMaterial("#4df6df", 2.2);
  const ringMat = createMaterial("gold", seed);
  const core = mesh(new THREE.OctahedronGeometry(0.34, 0), coreMat, 0, 1.15, 0);
  const rings: THREE.Mesh[] = [];
  for (let i = 0; i < 2; i++) {
    const ring = mesh(new THREE.TorusGeometry(0.46 + i * 0.08, 0.025, 6, 24), ringMat, 0, 1.15, 0);
    ring.rotation.x = i ? Math.PI / 2.4 : Math.PI / 1.6;
    rings.push(ring);
    group.add(ring);
  }
  group.add(core);
  group.add(mesh(new THREE.CylinderGeometry(0.62, 0.76, 0.18, 10), createMaterial("steel", seed + 4), 0, 0.09, 0));
  const light = new THREE.PointLight("#55f7df", 3.0, 8, 2);
  light.position.set(0, 1.2, 0);
  group.add(light);
  group.userData = { kind: "energy-cell", core, rings, light };
  shadows(group);
  return group;
}

export function createMech(seed = 1): THREE.Group {
  const group = new THREE.Group();
  group.name = "procedural-mech";
  const hull = createMaterial("brass", seed);
  const steel = createMaterial("steel", seed + 2);
  const glass = createMaterial("glass", seed + 3);
  const glow = createEmissiveMaterial("#ffb24d", 2.4);
  group.add(mesh(new THREE.CylinderGeometry(0.55, 0.75, 0.55, 8), hull, 0, 0.85, 0));
  const torso = mesh(new THREE.BoxGeometry(1.1, 0.65, 1.25), hull, 0, 1.35, 0);
  torso.rotation.x = -0.15;
  group.add(torso);
  const cockpit = mesh(new THREE.SphereGeometry(0.42, 12, 8), glass, 0, 1.72, -0.25);
  cockpit.scale.set(1, 0.72, 1.2);
  group.add(cockpit);
  for (const x of [-0.8, 0.8]) {
    const leg = mesh(new THREE.CylinderGeometry(0.14, 0.2, 0.85, 6), steel, x, 0.46, 0.15);
    leg.rotation.z = x * -0.22;
    group.add(leg);
    const foot = mesh(new THREE.BoxGeometry(0.42, 0.14, 0.62), steel, x * 1.08, 0.08, 0.05);
    group.add(foot);
    const engine = mesh(new THREE.CylinderGeometry(0.16, 0.22, 0.75, 8), steel, x * 0.72, 1.15, 0.8);
    engine.rotation.x = Math.PI / 2;
    group.add(engine);
    group.add(mesh(new THREE.SphereGeometry(0.11, 8, 6), glow, x * 0.72, 1.15, 1.17));
  }
  const mast = mesh(new THREE.CylinderGeometry(0.025, 0.04, 0.9, 6), steel, 0.35, 2.25, 0.1);
  group.add(mast);
  group.add(mesh(new THREE.SphereGeometry(0.065, 8, 6), glow, 0.35, 2.73, 0.1));
  const light = new THREE.PointLight("#ffb24d", 2.4, 8, 2);
  light.position.set(0, 1.6, 0.8);
  group.add(light);
  shadows(group);
  return group;
}

export function createDrone(seed = 1, accent = "#ff5361"): THREE.Group {
  const group = new THREE.Group();
  group.name = "procedural-drone";
  const hull = createMaterial("obsidian", seed);
  const steel = createMaterial("steel", seed + 3);
  const glow = createEmissiveMaterial(accent, 2.5);
  group.add(mesh(new THREE.OctahedronGeometry(0.44, 0), hull, 0, 0.9, 0));
  const ring = mesh(new THREE.TorusGeometry(0.62, 0.055, 6, 20), steel, 0, 0.9, 0);
  ring.rotation.x = Math.PI / 2;
  group.add(ring);
  for (let i = 0; i < 3; i++) {
    const a = (i / 3) * Math.PI * 2;
    const arm = mesh(new THREE.BoxGeometry(0.12, 0.08, 0.72), steel, Math.sin(a) * 0.55, 0.9, Math.cos(a) * 0.55);
    arm.rotation.y = a;
    group.add(arm);
  }
  group.add(mesh(new THREE.SphereGeometry(0.16, 10, 8), glow, 0, 0.82, -0.38));
  const light = new THREE.PointLight(accent, 1.7, 6, 2);
  light.position.set(0, 0.85, -0.45);
  group.add(light);
  shadows(group);
  return group;
}

export function createOre(seed = 1): THREE.Group {
  const group = new THREE.Group();
  group.name = "procedural-ore";
  const rng = createSeededRandom(seed + 41);
  const crystal = createMaterial("gold", seed, { roughness: 0.22, metalness: 0.55 });
  const ember = createEmissiveMaterial("#ffad4d", 1.4);
  for (let i = 0; i < 5; i++) {
    const m = mesh(new THREE.DodecahedronGeometry(0.22 + rng() * 0.16, 0), i % 2 ? ember : crystal, (rng() - 0.5) * 0.8, 0.25 + rng() * 0.35, (rng() - 0.5) * 0.8);
    m.scale.y = 1.5 + rng();
    m.rotation.set(rng(), rng(), rng());
    group.add(m);
  }
  const light = new THREE.PointLight("#ffb45f", 1.8, 5, 2);
  light.position.y = 0.6;
  group.add(light);
  shadows(group);
  return group;
}

export function createRelay(seed: number, index: number): THREE.Group {
  const group = new THREE.Group();
  group.name = `signal-relay-${index}`;
  const base = createMaterial("obsidian", seed + index);
  const trim = createMaterial("steel", seed + 7);
  const glow = createEmissiveMaterial(index % 2 ? "#7bf5dd" : "#a68cff", 2.4);
  group.add(mesh(new THREE.CylinderGeometry(0.7, 0.84, 0.18, 8), trim, 0, 0.09, 0));
  group.add(mesh(new THREE.CylinderGeometry(0.22, 0.32, 1.15, 8), base, 0, 0.8, 0));
  const ring1 = mesh(new THREE.TorusGeometry(0.5, 0.045, 6, 24), glow, 0, 1.35, 0);
  ring1.rotation.x = Math.PI / 2;
  const ring2 = mesh(new THREE.TorusGeometry(0.36, 0.04, 6, 20), trim, 0, 1.55, 0);
  ring2.rotation.x = Math.PI / 2;
  group.add(ring1, ring2);
  group.add(mesh(new THREE.OctahedronGeometry(0.22, 0), glow, 0, 1.82, 0));
  const light = new THREE.PointLight(index % 2 ? "#7bf5dd" : "#a68cff", 2.2, 7, 2);
  light.position.y = 1.75;
  group.add(light);
  shadows(group);
  return group;
}

export function createWindTurbine(seed = 1): THREE.Group {
  const group = new THREE.Group();
  group.name = "procedural-wind-turbine";
  const steel = createMaterial("steel", seed);
  const brass = createMaterial("brass", seed + 2);
  group.add(mesh(new THREE.CylinderGeometry(0.13, 0.26, 5.2, 10), steel, 0, 2.6, 0));
  const housing = mesh(new THREE.BoxGeometry(0.55, 0.5, 0.75), brass, 0, 5.2, 0.12);
  group.add(housing);
  const rotor = new THREE.Group();
  rotor.position.set(0, 5.2, -0.35);
  for (let i = 0; i < 3; i++) {
    const blade = mesh(new THREE.BoxGeometry(0.16, 2.15, 0.08), steel, 0, 0, 0);
    blade.position.y = 1.0;
    const holder = new THREE.Group();
    holder.rotation.z = (i / 3) * Math.PI * 2;
    holder.add(blade);
    rotor.add(holder);
  }
  rotor.add(mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.2, 12), brass, 0, 0, 0));
  group.add(rotor);
  group.userData = { kind: "turbine", rotor };
  shadows(group);
  return group;
}

export function setShadows(group: THREE.Object3D): void {
  shadows(group);
}

export function limitPointLights(root: THREE.Object3D, maxLights: number): void {
  const lights: THREE.PointLight[] = [];
  root.traverse((obj) => {
    if (obj instanceof THREE.PointLight) lights.push(obj);
  });
  for (let i = maxLights; i < lights.length; i++) {
    lights[i].removeFromParent();
  }
}
