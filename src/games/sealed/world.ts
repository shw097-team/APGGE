import * as THREE from "three";
import { ProceduralAudio } from "../../engine/audio";
import { publishDebug, safeStorageGet, safeStorageSet } from "../../engine/core";
import { InputController } from "../../engine/input";
import { createEmissiveMaterial, createMaterial, createSkyDome } from "../../engine/materials";
import { createAssetState, loadGeneratedGlb } from "../../engine/assets";
import { attachPgRuntime } from "../../engine/pg-kit";
import { GameRuntime, disposeSceneResources } from "../../engine/runtime";
import { Hud } from "../../ui/hud";
import {
  SEALED_SAVE_KEY,
  applySealedAction,
  createSealedState,
  deserializeSealedState,
  serializeSealedState,
  type SealedState,
} from "./state";

export function createSealedApp(canvas: HTMLCanvasElement, hudRoot: HTMLElement): void {
  document.body.classList.add("game-holdout", "game-sealed");
  const seed = 7331;
  let state: SealedState = createSealedState(seed);
  const runtime = new GameRuntime(canvas);
  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x06131f, 0.028);
  const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 200);
  runtime.trackCamera(camera);
  camera.position.set(6.6, 9.2, 9.8);
  camera.lookAt(0, 0.3, 0);
  const input = new InputController(canvas);
  const audio = new ProceduralAudio();
  const hud = new Hud(hudRoot, {
    gameTitle: "Tideglass Foundry",
    subtitle: "Benchmark C · Sealed Holdout Revealed",
    controls: ["WASD / Arrows Move", "E Collect / Channel", "X Rest +4 stability", "Space End Turn", "R Restart", "M Mute"],
    accent: "#58e0c1",
  });
  scene.add(createSkyDome("#030811", "#0b1d2a", "#2e6d7b"));
  const assets = createAssetState();
  void loadGeneratedGlb(scene, "blender_hero_tower", assets, { position: [2.5, 0, 2.5], scale: 0.55 });
  void loadGeneratedGlb(scene, "relay_beacon", assets, { position: [-2.5, 0.1, 0], scale: 1.0 });
  const pgRuntime = attachPgRuntime(scene, seed, [-10, -0.2, -10]);
  scene.add(new THREE.HemisphereLight("#8fe7e2", "#071014", 0.9));
  const keyLight = new THREE.DirectionalLight("#ffe0a8", 2.1);
  keyLight.position.set(-5, 9, 7);
  keyLight.castShadow = !runtime.softwareRenderer;
  scene.add(keyLight);
  const world = new THREE.Group();
  scene.add(world);
  const boardMat = createMaterial("obsidian", 7331);
  const tileMat = createMaterial("circuit", 7332);
  const hazardMat = createEmissiveMaterial("#ff6b6b", 0.8);
  const shardMat = createEmissiveMaterial("#58e0c1", 1.8);
  const relayMat = createEmissiveMaterial("#ffd166", 1.2);
  const waterGeo = new THREE.PlaneGeometry(80, 80, 24, 24);
  waterGeo.rotateX(-Math.PI / 2);
  const water = new THREE.Mesh(waterGeo, createMaterial("wet", 7333));
  water.position.y = -0.35;
  scene.add(water);

  const tileGroup = new THREE.Group();
  const cellObjects: THREE.Object3D[] = [];
  const shardObjects: THREE.Mesh[] = [];
  const relayObjects: THREE.Mesh[] = [];
  const hazardObjects: THREE.Mesh[] = [];
  const playerObj = new THREE.Group();
  const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.22, 0.55, 4, 8), createEmissiveMaterial("#e8f7ff", 0.4));
  body.position.y = 0.55;
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.045, 6, 24), createEmissiveMaterial("#58e0c1", 1.4));
  ring.rotation.x = Math.PI / 2;
  ring.position.y = 0.12;
  playerObj.add(body, ring);
  playerObj.userData = { kind: "sealed-player" };
  scene.add(playerObj);

  for (let y = 0; y < 6; y++) {
    for (let x = 0; x < 6; x++) {
      const tile = new THREE.Mesh(
        new THREE.BoxGeometry(0.92, 0.12 + ((x * 7 + y * 11) % 5) * 0.02, 0.92),
        (x + y) % 2 ? boardMat : tileMat
      );
      tile.position.set(x, ((x * 7 + y * 11) % 5) * 0.01 - 0.06, y);
      tile.receiveShadow = true;
      tileGroup.add(tile);
      cellObjects.push(tile);
    }
  }
  tileGroup.position.set(-2.5, 0, -2.5);
  world.add(tileGroup);
  const exitPad = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.72, 0.16, 20), createEmissiveMaterial("#58e0c1", 1.1));
  exitPad.position.set(2.5, 0.16, 2.5);
  world.add(exitPad);
  const exitBeacon = new THREE.Mesh(new THREE.ConeGeometry(0.22, 1.5, 12), createEmissiveMaterial("#b9fff2", 1.6));
  exitBeacon.position.set(2.5, 1.2, 2.5);
  world.add(exitBeacon);
  // Tideglass color atelier: distinct emissive palette accents around the terrace
  // (readability/colour variety for the revealed Benchmark C art direction).
  const atelierPalette = ["#58e0c1", "#ffd166", "#ff6b6b", "#a68cff", "#3c86b5", "#8a4fff", "#ff9f5a", "#42f3c4", "#f2c14e", "#e8b45d"];
  for (let i = 0; i < 24; i++) {
    const color = atelierPalette[i % atelierPalette.length];
    const orb = new THREE.Mesh(
      new THREE.SphereGeometry(0.24 + (i % 4) * 0.05, 12, 10),
      createEmissiveMaterial(color, 2.2)
    );
    const side = i % 4;
    const t = (Math.floor(i / 4) / 5) * 5.2 - 2.6;
    orb.position.set(
      side === 0 ? t : side === 1 ? 2.85 : side === 2 ? t : -2.85,
      0.3 + (i % 5) * 0.62,
      side === 0 ? 2.85 : side === 1 ? t : side === 2 ? -2.85 : t
    );
    world.add(orb);
  }
  const atelierStripeMat = createEmissiveMaterial("#ffd166", 0.9);
  for (let i = 0; i < 6; i++) {
    const stripe = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.06, 5.1), createEmissiveMaterial(atelierPalette[(i + 3) % atelierPalette.length], 1.2));
    stripe.position.set(-2.5 + i, 0.3, 0);
    stripe.rotation.y = i % 2 ? 0.08 : -0.08;
    world.add(stripe);
  }
  void atelierStripeMat;

  function point(x: number, y: number): THREE.Vector3 {
    return new THREE.Vector3(x - 2.5, 0.22, y - 2.5);
  }
  state.shards.forEach((_, i) => {
    const mesh = new THREE.Mesh(new THREE.OctahedronGeometry(0.2, 0), shardMat);
    shardObjects.push(mesh);
    world.add(mesh);
    void i;
  });
  state.relays.forEach(() => {
    const mesh = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.28, 0.7, 8), relayMat);
    relayObjects.push(mesh);
    world.add(mesh);
  });
  state.hazards.forEach(() => {
    const mesh = new THREE.Mesh(new THREE.TorusGeometry(0.34, 0.055, 6, 18), hazardMat);
    mesh.rotation.x = Math.PI / 2;
    hazardObjects.push(mesh);
    world.add(mesh);
  });

  let finishedShown = false;
  function syncVisuals(elapsed = 0): void {
    state.shards.forEach((shard, i) => {
      const mesh = shardObjects[i];
      mesh.visible = !shard.collected;
      mesh.position.copy(point(shard.x, shard.y));
      mesh.position.y = 0.65 + Math.sin(elapsed * 2.4 + i) * 0.12;
      mesh.rotation.y = elapsed * 1.3 + i;
    });
    state.relays.forEach((relay, i) => {
      const mesh = relayObjects[i];
      mesh.position.copy(point(relay.x, relay.y));
      (mesh.material as THREE.MeshStandardMaterial).emissive.set(relay.channeled ? "#58e0c1" : "#ffd166");
      mesh.scale.y = relay.channeled ? 1.35 : 1;
    });
    state.hazards.forEach((h, i) => {
      const mesh = hazardObjects[i];
      mesh.position.copy(point(h.x, h.y));
      mesh.position.y = 0.1;
      mesh.rotation.z = elapsed * 0.8 + i;
    });
    playerObj.position.copy(point(state.player.x, state.player.y));
    playerObj.position.y = 0;
  }
  function reset(): void {
    state = createSealedState(seed);
    finishedShown = false;
    hud.hideEnd();
    hud.showPlayHud();
    syncVisuals();
  }
  hud.on("save", () => {
    hud.toast(safeStorageSet(SEALED_SAVE_KEY, serializeSealedState(state)) ? "CHECKPOINT SAVED" : "SAVE UNAVAILABLE");
  });
  hud.on("load", () => {
    const raw = safeStorageGet(SEALED_SAVE_KEY);
    if (!raw) return hud.toast("NO CHECKPOINT FOUND");
    const loaded = deserializeSealedState(raw);
    if (!loaded) return hud.toast("CHECKPOINT INVALID");
    state = loaded;
    finishedShown = false;
    hud.hideEnd();
    hud.showPlayHud();
    syncVisuals();
    hud.toast("CHECKPOINT LOADED");
  });
  hud.on("mute", () => {
    audio.setMuted(!audio.isMuted());
    hud.toast(audio.isMuted() ? "AUDIO MUTED" : "AUDIO ONLINE");
  });
  window.addEventListener("apgge:restart", reset);
  function doAction(action: Parameters<typeof applySealedAction>[1]): void {
    const before = state;
    state = applySealedAction(state, action);
    if (state === before) return;
    audio.tone(320 + (state.score % 200), 0.05, "triangle", 0.04);
    syncVisuals();
  }
  function tryAct(): void {
    const shard = state.shards.find((s) => !s.collected && s.x === state.player.x && s.y === state.player.y);
    if (shard) {
      doAction({ type: "collect" });
      hud.toast(`TIDEGLASS ${state.shardsHeld}/4 SECURED`);
      return;
    }
    const relay = state.relays.find((r) => !r.channeled && r.x === state.player.x && r.y === state.player.y);
    if (relay) {
      if (state.shardsHeld <= 0) return hud.toast("CHANNEL NEEDS A TIDEGLASS SHARD");
      if (state.actionPoints < 2) return hud.toast("CHANNEL NEEDS 2 AP");
      doAction({ type: "channel" });
      hud.toast(`RELAY CHANNELED ${state.relays.filter((r) => r.channeled).length}/3`);
      return;
    }
    hud.toast("NOTHING TO ACTIVATE HERE");
  }
  publishDebug({
    id: "sealed-holdout",
    ready: false,
    getState: () => state,
    getMetrics: () => runtime.metrics(),
    getAssets: () => ({ requested: assets.requested, loaded: assets.loaded, failed: [...assets.failed], names: [...assets.names], triangles: assets.triangles, bytes: assets.bytes, errors: [...assets.errors] }),
    getPgRuntime: () => ({ consumed: pgRuntime.consumed, total: pgRuntime.total, version: pgRuntime.version, digest: pgRuntime.digest, groups: { ...pgRuntime.groups }, worldObjects: pgRuntime.worldObjects }),
    save: () => serializeSealedState(state),
    load: (payload: string) => {
      const loaded = deserializeSealedState(payload);
      if (!loaded) return false;
      state = loaded;
      finishedShown = false;
      hud.hideEnd();
      hud.showPlayHud();
      syncVisuals();
      return true;
    },
    restart: reset,
    debug: { move: (dx: unknown, dy: unknown) => doAction({ type: "move", dx: Number(dx), dy: Number(dy) }), act: tryAct },
  });
  let readySet = false;
  runtime.start((dt, elapsed) => {
    if (!readySet) {
      readySet = true;
      if (window.__APGGE__) window.__APGGE__.ready = true;
    }
    if (input.consumePressed("KeyR")) reset();
    if (input.consumePressed("KeyM")) {
      audio.setMuted(!audio.isMuted());
      hud.toast(audio.isMuted() ? "AUDIO MUTED" : "AUDIO ONLINE");
    }
    if (state.status === "playing") {
      if (input.consumePressed("KeyE", "KeyF")) tryAct();
      if (input.consumePressed("KeyX")) doAction({ type: "rest" });
      if (input.consumePressed("Space")) doAction({ type: "endTurn" });
      if (input.consumePressed("KeyW", "ArrowUp")) doAction({ type: "move", dx: 0, dy: -1 });
      if (input.consumePressed("KeyS", "ArrowDown")) doAction({ type: "move", dx: 0, dy: 1 });
      if (input.consumePressed("KeyA", "ArrowLeft")) doAction({ type: "move", dx: -1, dy: 0 });
      if (input.consumePressed("KeyD", "ArrowRight")) doAction({ type: "move", dx: 1, dy: 0 });
    }
    syncVisuals(elapsed);
    const channeled = state.relays.filter((r) => r.channeled).length;
    hud.setObjective(
      state.relays.every((r) => r.channeled)
        ? "All relays channeled. Reach the lighthouse extraction pad (bottom-right)."
        : `Collect tideglass shards (${state.shardsHeld} held) and channel relay pylons (${channeled}/3). Reach the exit after all relays are live.`
    );
    hud.setStats([
      { label: "TURN", value: `${state.turn}/${state.turnLimit}`, tone: state.turn > state.turnLimit - 5 ? "warn" : "normal" },
      { label: "AP", value: `${state.actionPoints}/3`, tone: state.actionPoints > 0 ? "good" : "warn" },
      { label: "STABILITY", value: `${state.stability}%`, tone: state.stability > 50 ? "good" : "danger" },
      { label: "SHARDS", value: `${state.shardsHeld}/4` },
      { label: "RELAYS", value: `${channeled}/3` },
      { label: "SCORE", value: state.score },
    ]);
    if (state.status !== "playing" && !finishedShown) {
      finishedShown = true;
      hud.showEnd(state.status, state.status === "won" ? "FOUNDRY RECLAIMED" : "TIDE CLAIMED THE FOUNDRY",
        state.status === "won" ? `All relays live and extraction reached. Score ${state.score}.` : "Stability or turn limit exhausted. Re-seal and try again.");
    }
    const pos = waterGeo.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i);
      const z = pos.getZ(i);
      pos.setY(i, Math.sin(x * 0.5 + elapsed * 1.1) * 0.07 + Math.cos(z * 0.42 + elapsed * 0.8) * 0.05);
    }
    pos.needsUpdate = true;
    exitBeacon.rotation.y = elapsed * 0.7;
    exitPad.scale.setScalar(1 + Math.sin(elapsed * 2.2) * 0.04);
    skyRotation(elapsed);
  }, () => runtime.renderer.render(scene, camera));
  function skyRotation(elapsed: number): void {
    world.rotation.y = Math.sin(elapsed * 0.12) * 0.015;
  }
  syncVisuals();
  window.addEventListener("beforeunload", () => {
    window.removeEventListener("apgge:restart", reset);
    input.dispose();
    audio.dispose();
    disposeSceneResources(scene);
    runtime.dispose();
  });
}
