import * as THREE from "three";
import { ProceduralAudio } from "../../engine/audio";
import { clamp, createSeededRandom, publishDebug, safeStorageGet, safeStorageSet } from "../../engine/core";
import {
  createBarrel,
  createBreakerConsole,
  createContainer,
  createCrate,
  createEnergyCell,
  limitPointLights,
  type CellHandle,
  type ConsoleHandle
} from "../../engine/geometry";
import { InputController } from "../../engine/input";
import { createEmissiveMaterial, createMaterial, createSkyDome } from "../../engine/materials";
import { createAssetState, loadGeneratedGlb } from "../../engine/assets";
import { attachPgRuntime } from "../../engine/pg-kit";
import { GameRuntime, disposeSceneResources } from "../../engine/runtime";
import { Hud } from "../../ui/hud";
import {
  BREAKWATER_TOTAL_BREAKERS,
  applyBreakwaterAction,
  createBreakwaterState,
  deserializeBreakwater,
  serializeBreakwater,
  type BreakwaterState
} from "./state";

const SAVE_KEY = "apgge.breakwater.save.v2";
const LEGACY_SAVE_KEY = "apgge.breakwater.save.v1";
const CELL_POSITIONS: Array<[number, number]> = [[-12, 6], [12, 5], [0, 10]];
const CONSOLE_POSITIONS: Array<[number, number]> = [[-8, -5], [8, -6], [0, -12]];
const HAZARDS: Array<{ x: number; z: number; radius: number; label: string }> = [
  { x: -11, z: -1, radius: 2.5, label: "STEAM LEAK" },
  { x: 10, z: 9, radius: 2.2, label: "LIVE CABLE" }
];

function makeCrane(): THREE.Group {
  const group = new THREE.Group();
  const steel = createMaterial("steel", 71);
  const yellow = createMaterial("paint", 73, { color: "#f0b145" });
  const add = (geo: THREE.BufferGeometry, mat: THREE.Material, x: number, y: number, z: number) => {
    const m = new THREE.Mesh(geo, mat);
    m.position.set(x, y, z);
    m.castShadow = true;
    m.receiveShadow = true;
    group.add(m);
  };
  add(new THREE.BoxGeometry(1.0, 9.5, 1.0), yellow, -6, 4.75, 0);
  add(new THREE.BoxGeometry(1.0, 9.5, 1.0), yellow, 6, 4.75, 0);
  add(new THREE.BoxGeometry(13.5, 0.75, 0.85), yellow, 0, 9.2, 0);
  add(new THREE.BoxGeometry(0.65, 1.1, 11), steel, 0, 6.6, 0);
  add(new THREE.BoxGeometry(0.08, 5.2, 0.08), steel, 3.4, 6.7, 0);
  add(new THREE.BoxGeometry(0.55, 0.45, 0.55), yellow, 3.4, 4.0, 0);
  add(new THREE.BoxGeometry(4.5, 0.75, 4.5), createMaterial("concrete", 77), 0, 0.38, 0);
  return group;
}

function makeGate(): { group: THREE.Group; field: THREE.Mesh; light: THREE.PointLight } {
  const group = new THREE.Group();
  const steel = createMaterial("hull", 81);
  const brass = createMaterial("brass", 83);
  for (const x of [-3.2, 3.2]) {
    const pillar = new THREE.Mesh(new THREE.BoxGeometry(0.9, 6.4, 0.9), steel);
    pillar.position.set(x, 3.2, 0);
    pillar.castShadow = true;
    pillar.receiveShadow = true;
    group.add(pillar);
  }
  const top = new THREE.Mesh(new THREE.BoxGeometry(7.3, 0.9, 1.0), brass);
  top.position.set(0, 6.3, 0);
  top.castShadow = true;
  group.add(top);
  const fieldMat = createEmissiveMaterial("#ff4c5e", 0.9);
  fieldMat.transparent = true;
  fieldMat.opacity = 0.38;
  fieldMat.side = THREE.DoubleSide;
  const field = new THREE.Mesh(new THREE.PlaneGeometry(5.5, 5.6), fieldMat);
  field.position.set(0, 2.85, 0);
  group.add(field);
  const light = new THREE.PointLight("#ff4c5e", 2.5, 12, 2);
  light.position.set(0, 4, 0.6);
  group.add(light);
  return { group, field, light };
}

export function createBreakwaterApp(canvas: HTMLCanvasElement, hudRoot: HTMLElement): void {
  document.body.classList.add("game-breakwater");
  const seed = 20261223;
  let state: BreakwaterState = createBreakwaterState(seed);
  const runtime = new GameRuntime(canvas);
  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x07141b, 0.021);
  const camera = new THREE.PerspectiveCamera(68, window.innerWidth / window.innerHeight, 0.1, 420);
  runtime.trackCamera(camera);
  camera.rotation.order = "YXZ";
  const input = new InputController(canvas);
  const audio = new ProceduralAudio();
  const hud = new Hud(hudRoot, {
    gameTitle: "Breakwater Protocol",
    subtitle: "Benchmark A · Strict Code-Native",
    controls: ["WASD Move", "Mouse / Arrows Look", "Shift Sprint", "E Interact / Repair", "Esc Release"],
    accent: "#58e0c1"
  });

  // Sky, fog, lights.
  scene.add(createSkyDome("#040b15", "#102b31", "#b06a45"));
  const assets = createAssetState();
  void loadGeneratedGlb(scene, "gate_arch", assets, { position: [0, 1.2, -16.5], scale: 1.2 });
  void loadGeneratedGlb(scene, "blender_hero_tower", assets, { position: [-19, 0, 3], scale: 0.8 });
  const pgRuntime = attachPgRuntime(scene, seed, [-12, -0.2, -8]);
  const hemi = new THREE.HemisphereLight("#8cc9d8", "#071014", 0.72);
  scene.add(hemi);
  const sun = new THREE.DirectionalLight("#ffd0a0", 2.5);
  sun.position.set(-16, 24, 14);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  sun.shadow.camera.left = -30;
  sun.shadow.camera.right = 30;
  sun.shadow.camera.top = 30;
  sun.shadow.camera.bottom = -30;
  sun.shadow.camera.far = 70;
  sun.shadow.bias = -0.0004;
  scene.add(sun);
  const rim = new THREE.DirectionalLight("#3c86b5", 1.1);
  rim.position.set(16, 9, -20);
  scene.add(rim);

  // Dock deck and animated water.
  const deckMat = createMaterial("concrete", 11);
  deckMat.map!.repeat.set(9, 9);
  const deck = new THREE.Mesh(new THREE.BoxGeometry(48, 0.7, 46), deckMat);
  deck.position.set(0, -0.35, 0);
  deck.receiveShadow = true;
  scene.add(deck);
  const hazardPaint = createMaterial("wet", 12, { color: "#174955", roughness: 0.24, metalness: 0.68 });
  hazardPaint.map!.repeat.set(12, 12);
  const waterGeo = new THREE.PlaneGeometry(160, 160, 48, 48);
  waterGeo.rotateX(-Math.PI / 2);
  const waterBase = (waterGeo.attributes.position as THREE.BufferAttribute).array.slice();
  const water = new THREE.Mesh(waterGeo, hazardPaint);
  water.position.y = -0.62;
  water.receiveShadow = true;
  scene.add(water);
  const waterMesh = new THREE.Mesh(
    new THREE.PlaneGeometry(46, 44),
    new THREE.MeshStandardMaterial({ color: "#0d2d36", roughness: 0.22, metalness: 0.55, transparent: true, opacity: 0.42 })
  );
  waterMesh.rotation.x = -Math.PI / 2;
  waterMesh.position.y = 0.02;
  scene.add(waterMesh);

  // Painted dock markings.
  const lineMat = createEmissiveMaterial("#e8b45d", 0.25);
  for (const z of [-15, 0, 15]) {
    const stripe = new THREE.Mesh(new THREE.BoxGeometry(32, 0.025, 0.14), lineMat);
    stripe.position.set(0, 0.02, z);
    scene.add(stripe);
  }
  for (const x of [-18, 18]) {
    const stripe = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.025, 26), lineMat);
    stripe.position.set(x, 0.02, 0);
    scene.add(stripe);
  }

  // Colliders for major structures.
  const colliders: Array<{ x: number; z: number; rx: number; rz: number }> = [];
  const addContainer = (x: number, z: number, rot: number, variant: number) => {
    const c = createContainer(seed + variant * 101, variant);
    c.position.set(x, 0, z);
    c.rotation.y = rot;
    scene.add(c);
    const alongZ = Math.abs(Math.cos(rot)) > Math.abs(Math.sin(rot));
    const sx = alongZ ? 1.45 : 3.3;
    const sz = alongZ ? 3.3 : 1.45;
    colliders.push({ x, z, rx: sx, rz: sz });
  };
  addContainer(-17, -12, Math.PI / 2, 0);
  addContainer(-17, -7, Math.PI / 2, 1);
  addContainer(17, -13, Math.PI / 2, 2);
  addContainer(17, -8, Math.PI / 2, 3);
  addContainer(-15, 12, 0, 4);
  addContainer(15, 12, 0, 5);
  addContainer(-8, 17, 0, 6);
  addContainer(8, 17, 0, 7);
  for (const [x, z, s] of [[-6, 8, 1], [6, 9, 2], [-14, 3, 3], [14, -1, 4]] as const) {
    const crate = createCrate(seed + s * 13);
    crate.position.set(x, 0, z);
    crate.scale.setScalar(0.85 + s * 0.08);
    scene.add(crate);
    colliders.push({ x, z, rx: 0.8, rz: 0.8 });
  }
  for (const [x, z] of [[-4, 4], [5, 3], [11, -3], [-12, 11]] as const) {
    const barrel = createBarrel(seed + x * 7);
    barrel.position.set(x, 0, z);
    scene.add(barrel);
    colliders.push({ x, z, rx: 0.55, rz: 0.55 });
  }
  const crane = makeCrane();
  crane.position.set(-19, 0, 3);
  crane.rotation.y = 0.1;
  scene.add(crane);
  colliders.push({ x: -19, z: 3, rx: 7, rz: 2.4 });
  const warehouse = new THREE.Group();
  const warehouseMat = createMaterial("hull", 93);
  const roof = new THREE.Mesh(new THREE.BoxGeometry(10, 0.45, 9), warehouseMat);
  roof.position.y = 6.2;
  roof.castShadow = true;
  warehouse.add(roof);
  for (const x of [-4.6, 4.6]) {
    for (const z of [-4.2, 4.2]) {
      const post = new THREE.Mesh(new THREE.BoxGeometry(0.5, 6.2, 0.5), warehouseMat);
      post.position.set(x, 3.1, z);
      post.castShadow = true;
      warehouse.add(post);
    }
  }
  warehouse.position.set(21, 0, 2);
  scene.add(warehouse);
  colliders.push({ x: 21, z: 2, rx: 5.2, rz: 4.8 });
  const lampMat = createEmissiveMaterial("#ffc77a", 3);
  for (const [x, z] of [[-10, 0], [10, 0], [0, -9], [0, 13]] as const) {
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.13, 5.4, 8), createMaterial("steel", 95));
    pole.position.set(x, 2.7, z);
    pole.castShadow = true;
    scene.add(pole);
    const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.18, 10, 8), lampMat);
    lamp.position.set(x, 5.35, z);
    scene.add(lamp);
    const light = new THREE.PointLight("#ffb86a", 2.5, 12, 2);
    light.position.set(x, 5.1, z);
    scene.add(light);
  }

  // Hazard rings.
  for (const h of HAZARDS) {
    const ring = new THREE.Mesh(
      new THREE.RingGeometry(h.radius - 0.18, h.radius, 32),
      new THREE.MeshBasicMaterial({ color: "#ff7955", side: THREE.DoubleSide, transparent: true, opacity: 0.65 })
    );
    ring.rotation.x = -Math.PI / 2;
    ring.position.set(h.x, 0.03, h.z);
    scene.add(ring);
    const haze = new THREE.Mesh(
      new THREE.CylinderGeometry(h.radius * 0.72, h.radius, 1.4, 20, 1, true),
      new THREE.MeshBasicMaterial({ color: "#ff7048", transparent: true, opacity: 0.12, side: THREE.DoubleSide })
    );
    haze.position.set(h.x, 0.75, h.z);
    scene.add(haze);
    const label = new THREE.Mesh(new THREE.TorusGeometry(h.radius * 0.52, 0.04, 6, 25), createEmissiveMaterial("#ff8c56", 1.3));
    label.rotation.x = Math.PI / 2;
    label.position.set(h.x, 0.9, h.z);
    scene.add(label);
  }

  // Consoles, cells, gate.
  const consoles: ConsoleHandle[] = [];
  CONSOLE_POSITIONS.forEach(([x, z], i) => {
    const c = createBreakerConsole(seed + i * 31, i);
    c.position.set(x, 0, z);
    c.rotation.y = i === 2 ? 0 : (i === 0 ? 0.35 : -0.35);
    scene.add(c);
    consoles.push(c);
    colliders.push({ x, z, rx: 1.0, rz: 0.8 });
  });
  const cells: CellHandle[] = CELL_POSITIONS.map(([x, z], i) => {
    const cell = createEnergyCell(seed + i * 47);
    cell.position.set(x, 0, z);
    scene.add(cell);
    return cell;
  });
  const cellActive = [true, true, true];
  const gateObj = makeGate();
  gateObj.group.position.set(0, 0, -16.5);
  scene.add(gateObj.group);
  colliders.push({ x: 0, z: -16.5, rx: 4.0, rz: 0.8 });
  if (runtime.softwareRenderer) limitPointLights(scene, 3);

  // Rain.
  const rainCount = 1200;
  const rainPositions = new Float32Array(rainCount * 3);
  const rainRng = createSeededRandom(seed ^ 0x7a1f3c);
  for (let i = 0; i < rainCount; i++) {
    rainPositions[i * 3] = (rainRng() - 0.5) * 70;
    rainPositions[i * 3 + 1] = rainRng() * 26;
    rainPositions[i * 3 + 2] = (rainRng() - 0.5) * 70;
  }
  const rainGeo = new THREE.BufferGeometry();
  rainGeo.setAttribute("position", new THREE.BufferAttribute(rainPositions, 3));
  const rain = new THREE.Points(
    rainGeo,
    new THREE.PointsMaterial({ color: "#9ddbe2", size: 0.055, transparent: true, opacity: 0.42, depthWrite: false })
  );
  scene.add(rain);

  // Player state and camera.
  const player = new THREE.Vector3(0, 0, 13);
  let yaw = 0;
  let pitch = -0.05;
  let tickAccum = 0;
  let hazardAccum = 0;
  let ambientStarted = false;
  let finishedShown = false;
  const eyeHeight = 1.72;

  function applyVisualState(): void {
    state.breakers.forEach((repaired, i) => {
      const c = consoles[i];
      const screenMat = c.userData.screen.material as THREE.MeshStandardMaterial;
      const indMat = c.userData.indicator.material as THREE.MeshStandardMaterial;
      screenMat.color.set(repaired ? "#38e9b8" : "#ff7a4a");
      screenMat.emissive.set(repaired ? "#2ff0ba" : "#ff5a36");
      indMat.color.set(repaired ? "#38e9b8" : "#ff4657");
      indMat.emissive.set(repaired ? "#2ff0ba" : "#ff334a");
      c.userData.light.color.set(repaired ? "#4af2c4" : "#ff5361");
      c.userData.lever.rotation.z = repaired ? 0.72 : -0.65;
    });
    cellActive.forEach((active, i) => {
      cells[i].visible = active;
    });
    const fieldMat = gateObj.field.material as THREE.MeshStandardMaterial;
    fieldMat.color.set(state.gateOpen ? "#42f3c4" : "#ff4c5e");
    fieldMat.emissive.set(state.gateOpen ? "#2bf0b9" : "#ff2f48");
    fieldMat.opacity = state.gateOpen ? 0.12 : 0.38;
    gateObj.light.color.set(state.gateOpen ? "#52f6cc" : "#ff4c5e");
  }

  function syncCellVisuals(): void {
    cellActive.forEach((active, i) => {
      cells[i].visible = active;
    });
  }

  function resetRuntime(): void {
    state = createBreakwaterState(seed);
    player.set(0, 0, 13);
    yaw = 0;
    pitch = -0.05;
    tickAccum = 0;
    hazardAccum = 0;
    finishedShown = false;
    cellActive.fill(true);
    hud.hideEnd();
    hud.showPlayHud();
    applyVisualState();
  }

  function interact(): void {
    if (state.status !== "playing") return;
    audio.unlock();
    if (!ambientStarted) {
      ambientStarted = true;
      audio.startAmbient("harbor");
    }
    for (let i = 0; i < cells.length; i++) {
      if (!cellActive[i]) continue;
      const p = cells[i].position;
      if (Math.hypot(player.x - p.x, player.z - p.z) < 2.35) {
        cellActive[i] = false;
        state = applyBreakwaterAction(state, { type: "collectCell", index: i });
        syncCellVisuals();
        audio.chord([420, 630, 840], 0.24, "triangle", 0.08);
        hud.toast(`ENERGY CELL ${i + 1} ACQUIRED · CARRY ${state.cells}/3`);
        applyVisualState();
        return;
      }
    }
    for (let i = 0; i < consoles.length; i++) {
      if (state.breakers[i]) continue;
      const p = consoles[i].position;
      if (Math.hypot(player.x - p.x, player.z - p.z) < 2.7) {
        if (state.cells <= 0) {
          hud.toast("BREAKER LOCKED · FIND AN ENERGY CELL FIRST");
          audio.tone(120, 0.15, "sawtooth", 0.07, 80);
          return;
        }
        state = applyBreakwaterAction(state, { type: "repairBreaker", index: i });
        audio.chord([260, 390, 520], 0.35, "triangle", 0.07);
        hud.toast(`BREAKER ${i + 1} RESTORED · GRID ${state.breakers.filter(Boolean).length}/3`);
        applyVisualState();
        return;
      }
    }
    if (state.gateOpen && Math.hypot(player.x - 0, player.z + 16.5) < 3.4) {
      state = applyBreakwaterAction(state, { type: "reachExtraction" });
      audio.chord([330, 495, 660, 990], 0.5, "sine", 0.09);
      applyVisualState();
      return;
    }
    hud.toast("NO INTERACTABLE IN REACH");
  }

  hud.setObjective("Find <b>3 energy cells</b>, restore the three <b>grid breakers</b>, then cross the extraction gate. Avoid orange hazard rings and the rising storm timer.");
  function serializeBreakwaterSave(): string {
    return JSON.stringify({
      version: 2,
      state: JSON.parse(serializeBreakwater(state)),
      cellActive: [...cellActive]
    });
  }

  function parseBreakwaterSave(raw: string): { state: BreakwaterState; cellActive: boolean[] } {
    const parsed: unknown = JSON.parse(raw);
    if (
      parsed !== null &&
      typeof parsed === "object" &&
      !Array.isArray(parsed) &&
      (parsed as Record<string, unknown>).version === 2
    ) {
      const wrapper = parsed as Record<string, unknown>;
      const flags = wrapper.cellActive;
      if (
        !Array.isArray(flags) ||
        flags.length !== 3 ||
        !flags.every((value) => typeof value === "boolean")
      ) {
        throw new Error("Invalid Breakwater save: malformed cellActive");
      }
      const loadedState = deserializeBreakwater(JSON.stringify(wrapper.state));
      const expectedActive = loadedState.collectedCells.map((collected) => !collected);
      if (flags.some((active, index) => active !== expectedActive[index])) {
        throw new Error("Invalid Breakwater save: cellActive/state mismatch");
      }
      return { state: loadedState, cellActive: expectedActive };
    }
    const legacyState = deserializeBreakwater(raw);
    return {
      state: legacyState,
      cellActive: legacyState.collectedCells.map((collected) => !collected)
    };
  }

  function applyLoadedBreakwaterSave(raw: string): boolean {
    try {
      const loaded = parseBreakwaterSave(raw);
      state = loaded.state;
      loaded.cellActive.forEach((active, index) => {
        cellActive[index] = active;
      });
      finishedShown = false;
      hud.hideEnd();
      hud.showPlayHud();
      applyVisualState();
      return true;
    } catch {
      return false;
    }
  }

  hud.on("save", () => {
    const ok = safeStorageSet(SAVE_KEY, serializeBreakwaterSave());
    hud.toast(ok ? "SIMULATION CHECKPOINT SAVED" : "SAVE UNAVAILABLE");
  });
  hud.on("load", () => {
    const raw = safeStorageGet(SAVE_KEY) ?? safeStorageGet(LEGACY_SAVE_KEY);
    if (!raw) {
      hud.toast("NO CHECKPOINT FOUND");
      return;
    }
    if (applyLoadedBreakwaterSave(raw)) {
      hud.toast("CHECKPOINT LOADED");
    } else {
      hud.toast("CHECKPOINT INVALID");
    }
  });
  hud.on("mute", () => {
    audio.setMuted(!audio.isMuted());
    hud.toast(audio.isMuted() ? "AUDIO MUTED" : "AUDIO ONLINE");
  });
  window.addEventListener("apgge:restart", resetRuntime);

  // Optional keyboard shortcuts for light/audio controls.
  const onKeyDown = (event: KeyboardEvent): void => {
    if (event.code === "KeyM") {
      audio.setMuted(!audio.isMuted());
      hud.toast(audio.isMuted() ? "AUDIO MUTED" : "AUDIO ONLINE");
    }
    if (event.code === "KeyR" && (state.status !== "playing" || event.shiftKey)) resetRuntime();
    if (event.code === "F5") {
      const ok = safeStorageSet(SAVE_KEY, serializeBreakwaterSave());
      hud.toast(ok ? "SIMULATION CHECKPOINT SAVED" : "SAVE UNAVAILABLE");
    }
    if (event.code === "F9") {
      const raw = safeStorageGet(SAVE_KEY) ?? safeStorageGet(LEGACY_SAVE_KEY);
      if (!raw) {
        hud.toast("NO CHECKPOINT FOUND");
      } else if (applyLoadedBreakwaterSave(raw)) {
        hud.toast("CHECKPOINT LOADED");
      } else {
        hud.toast("CHECKPOINT INVALID");
      }
    }
  };
  window.addEventListener("keydown", onKeyDown);

  applyVisualState();
  publishDebug({
    id: "breakwater",
    ready: false,
    getState: () => state,
    getMetrics: () => runtime.metrics(),
    getAssets: () => ({ requested: assets.requested, loaded: assets.loaded, failed: [...assets.failed], names: [...assets.names], triangles: assets.triangles, bytes: assets.bytes, errors: [...assets.errors] }),
    getPgRuntime: () => ({ consumed: pgRuntime.consumed, total: pgRuntime.total, version: pgRuntime.version, digest: pgRuntime.digest, groups: { ...pgRuntime.groups }, worldObjects: pgRuntime.worldObjects }),
    save: () => serializeBreakwaterSave(),
    load: (payload: string) => applyLoadedBreakwaterSave(payload),
    restart: resetRuntime,
    debug: {
      position: () => ({ x: player.x, z: player.z, yaw }),
      cellVisuals: () => [...cellActive],
      teleport: (x: unknown, z: unknown) => {
        player.x = clamp(Number(x), -21, 21);
        player.z = clamp(Number(z), -21, 21);
        player.y = 0;
        return { x: player.x, z: player.z };
      },
      interact: () => {
        interact();
        return state;
      }
    }
  });

  let readySet = false;
  runtime.start(
    (dt, elapsed) => {
      if (!readySet) {
        readySet = true;
        if (window.__APGGE__) window.__APGGE__.ready = true;
      }
      if (!ambientStarted && (input.isDown("KeyW", "KeyA", "KeyS", "KeyD") || input.isDown("ArrowLeft", "ArrowRight"))) {
        ambientStarted = true;
        audio.startAmbient("harbor");
      }
      if (state.status === "playing") {
        const look = input.consumeLook();
        yaw -= look.x * 0.0022;
        pitch = clamp(pitch - look.y * 0.0018, -1.15, 1.05);
        if (input.isDown("ArrowLeft")) yaw += dt * 1.65;
        if (input.isDown("ArrowRight")) yaw -= dt * 1.65;
        if (input.isDown("ArrowUp")) pitch = clamp(pitch + dt * 1.1, -1.15, 1.05);
        if (input.isDown("ArrowDown")) pitch = clamp(pitch - dt * 1.1, -1.15, 1.05);

        const forward = new THREE.Vector3(-Math.sin(yaw), 0, -Math.cos(yaw));
        const right = new THREE.Vector3(Math.cos(yaw), 0, -Math.sin(yaw));
        const move = new THREE.Vector3();
        if (input.isDown("KeyW")) move.add(forward);
        if (input.isDown("KeyS")) move.sub(forward);
        if (input.isDown("KeyD")) move.add(right);
        if (input.isDown("KeyA")) move.sub(right);
        if (move.lengthSq() > 0) {
          move.normalize();
          const speed = input.isDown("ShiftLeft", "ShiftRight") ? 8.4 : 5.4;
          const nx = clamp(player.x + move.x * speed * dt, -21, 21);
          const nz = clamp(player.z + move.z * speed * dt, -21, 21);
          let blocked = false;
          for (const c of colliders) {
            if (Math.abs(nx - c.x) < c.rx + 0.35 && Math.abs(player.z - c.z) < c.rz + 0.35) blocked = true;
            if (Math.abs(player.x - c.x) < c.rx + 0.35 && Math.abs(nz - c.z) < c.rz + 0.35) blocked = true;
          }
          if (!blocked) {
            player.x = nx;
            player.z = nz;
          }
        }
        if (input.consumePressed("KeyE", "KeyF")) interact();

        // Gate auto-extract if the player walks through an open gate.
        if (state.gateOpen && Math.hypot(player.x, player.z + 18) < 3.0) {
          state = applyBreakwaterAction(state, { type: "reachExtraction" });
        }

        // The storm timer ticks once per second; hazard exposure drains stability.
        tickAccum += dt;
        if (tickAccum >= 1) {
          state = applyBreakwaterAction(state, { type: "tick", seconds: 1 });
          tickAccum -= 1;
        }
        const inHazard = HAZARDS.some((h) => Math.hypot(player.x - h.x, player.z - h.z) < h.radius);
        if (inHazard) {
          hazardAccum += dt;
          if (hazardAccum >= 0.5) {
            state = applyBreakwaterAction(state, { type: "damage", amount: 6 });
            hazardAccum -= 0.5;
          }
        } else if (hazardAccum > 0) {
          hazardAccum = Math.max(0, hazardAccum - dt * 0.5);
        }
      }

      const time = Math.round(state.timeRemaining);
      const repaired = state.breakers.filter(Boolean).length;
      hud.setObjective(
        state.gateOpen
          ? "Extraction gate unlocked. Reach the northern archway and leave the breakwater."
          : `Collect energy cells (${state.cells} carried) and repair grid breakers (${repaired}/3). The storm timer is running.`
      );
      hud.setStats([
        { label: "STABILITY", value: `${Math.round(state.stability)}%`, tone: state.stability > 55 ? "good" : state.stability > 25 ? "warn" : "danger" },
        { label: "STORM TIMER", value: `${Math.floor(time / 60)}:${String(time % 60).padStart(2, "0")}`, tone: time > 60 ? "normal" : "warn" },
        { label: "CELLS", value: `${state.cells}/3`, tone: state.cells > 0 ? "good" : "normal" },
        { label: "BREAKERS", value: `${repaired}/3`, tone: repaired === 3 ? "good" : "normal" },
        { label: "SCORE", value: state.score }
      ]);
      if (state.status !== "playing" && !finishedShown) {
        finishedShown = true;
        hud.showEnd(
          state.status,
          state.status === "won" ? "BREAKWATER SECURED" : "STATION LOST",
          state.status === "won"
            ? `All three grid breakers held and extraction succeeded. Score ${state.score}.`
            : "Stability or storm time reached zero. Re-route through the dock and try again."
        );
        audio.chord(state.status === "won" ? [440, 660, 880] : [180, 130, 90], 0.6, "sine", 0.08);
      }

      // Camera follows player.
      camera.position.set(player.x, player.y + eyeHeight, player.z);
      camera.rotation.y = yaw;
      camera.rotation.x = pitch;

      // Water and prop animation.
      const pos = waterGeo.attributes.position as THREE.BufferAttribute;
      for (let i = 0; i < pos.count; i++) {
        const x = waterBase[i * 3];
        const z = waterBase[i * 3 + 2];
        pos.setY(i, Math.sin(x * 0.24 + elapsed * 1.2) * 0.11 + Math.cos(z * 0.19 + elapsed * 0.9) * 0.09);
      }
      pos.needsUpdate = true;
      cells.forEach((cell, i) => {
        if (!cell.visible) return;
        cell.userData.core.rotation.y = elapsed * (0.7 + i * 0.13);
        cell.userData.core.position.y = 1.15 + Math.sin(elapsed * 2 + i) * 0.1;
        cell.userData.rings[0].rotation.z = elapsed * 0.5 + i;
        cell.userData.rings[1].rotation.y = elapsed * 0.4;
      });
      consoles.forEach((c, i) => {
        const active = state.breakers[i];
        c.userData.screen.scale.y = active ? 1 : 0.85 + Math.sin(elapsed * 9 + i) * 0.06;
      });
      const rp = rainGeo.attributes.position as THREE.BufferAttribute;
      for (let i = 0; i < rainCount; i++) {
        let y = rp.getY(i) - dt * 17;
        if (y < 0) y += 26;
        rp.setY(i, y);
      }
      rp.needsUpdate = true;
      waterMesh.rotation.z = Math.sin(elapsed * 0.25) * 0.02;
      gateObj.field.rotation.y = Math.sin(elapsed * 0.8) * 0.05;
    },
    () => runtime.renderer.render(scene, camera)
  );

  window.addEventListener("beforeunload", () => {
    window.removeEventListener("apgge:restart", resetRuntime);
    window.removeEventListener("keydown", onKeyDown);
    input.dispose();
    audio.dispose();
    disposeSceneResources(scene);
    runtime.dispose();
  });
}
