import * as THREE from "three";
import { ProceduralAudio } from "../../engine/audio";
import { clamp, createSeededRandom, publishDebug, safeStorageGet, safeStorageSet } from "../../engine/core";
import { createDrone, createRelay, limitPointLights } from "../../engine/geometry";
import { createEmissiveMaterial, createMaterial, createSkyDome } from "../../engine/materials";
import { createAssetState, loadGeneratedGlb } from "../../engine/assets";
import { attachPgRuntime } from "../../engine/pg-kit";
import { GameRuntime, disposeSceneResources } from "../../engine/runtime";
import { Hud } from "../../ui/hud";
import {
  HOLDOUT_ENEMY_DAMAGE,
  HOLDOUT_GRID_SIZE,
  HOLDOUT_STRIKE_DAMAGE,
  applyHoldoutAction,
  createHoldoutState,
  deserializeHoldout,
  serializeHoldout,
  type HoldoutEnemy,
  type HoldoutState
} from "./state";

const SAVE_KEY = "apgge.holdout.save.v1";
const CELL_SIZE = 2.35;

function gridToWorld(x: number, y: number): THREE.Vector3 {
  const half = (HOLDOUT_GRID_SIZE - 1) / 2;
  return new THREE.Vector3((x - half) * CELL_SIZE, 0.35, (y - half) * CELL_SIZE);
}

function createAvatar(): THREE.Group {
  const group = new THREE.Group();
  const shell = createEmissiveMaterial("#9c88ff", 1.9);
  const metal = createMaterial("steel", 501);
  const body = new THREE.Mesh(new THREE.IcosahedronGeometry(0.66, 1), shell);
  body.position.y = 1.25;
  body.castShadow = true;
  group.add(body);
  const halo = new THREE.Mesh(new THREE.TorusGeometry(0.88, 0.055, 7, 32), metal);
  halo.position.y = 1.3;
  halo.rotation.x = Math.PI / 2;
  group.add(halo);
  const halo2 = halo.clone();
  halo2.rotation.set(Math.PI / 2.6, 0, Math.PI / 5);
  group.add(halo2);
  for (let i = 0; i < 3; i++) {
    const a = (i / 3) * Math.PI * 2;
    const shard = new THREE.Mesh(new THREE.OctahedronGeometry(0.2, 0), shell);
    shard.position.set(Math.cos(a) * 0.95, 1.0 + Math.sin(a * 2) * 0.35, Math.sin(a) * 0.95);
    group.add(shard);
  }
  const base = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.72, 0.22, 12), metal);
  base.position.y = 0.11;
  group.add(base);
  const light = new THREE.PointLight("#a98cff", 2.6, 8, 2);
  light.position.y = 1.4;
  group.add(light);
  return group;
}

export function createHoldoutApp(canvas: HTMLCanvasElement, hudRoot: HTMLElement): void {
  document.body.classList.add("game-holdout");
  const seed = 8089;
  let state: HoldoutState = createHoldoutState(seed);
  const runtime = new GameRuntime(canvas);
  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x090716, 0.026);
  const camera = new THREE.PerspectiveCamera(46, window.innerWidth / window.innerHeight, 0.1, 180);
  runtime.trackCamera(camera);
  camera.position.set(8.4, 10.8, 10.8);
  camera.lookAt(0, 0.7, 0.2);
  const audio = new ProceduralAudio();
  const hud = new Hud(hudRoot, {
    gameTitle: "Signal Vault",
    subtitle: "Benchmark C · Sealed Holdout Tactics",
    controls: ["Click Tile Move / Strike / Capture", "WASD / Arrows Move", "E / Space Capture", "F Strike", "Enter End Turn"],
    accent: "#a68cff"
  });

  scene.add(createSkyDome("#070512", "#161027", "#4c2c88"));
  const assets = createAssetState();
  void loadGeneratedGlb(scene, "relay_beacon", assets, { position: [0, 0.2, 0], scale: 1.2 });
  void loadGeneratedGlb(scene, "mech", assets, { position: [2, 0, 2], scale: 0.5 });
  const pgRuntime = attachPgRuntime(scene, seed, [-10, -0.2, -10]);
  const hemi = new THREE.HemisphereLight("#b6a6ff", "#080611", 0.95);
  scene.add(hemi);
  const key = new THREE.SpotLight("#c7b8ff", 90, 40, Math.PI / 5, 0.45, 1.4);
  key.position.set(4, 16, 5);
  key.target.position.set(0, 0, 0);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  scene.add(key, key.target);
  const accentLight = new THREE.PointLight("#4ce8d3", 12, 25, 2);
  accentLight.position.set(-8, 5, -6);
  scene.add(accentLight);

  // Floating starfield.
  const starCount = 900;
  const starPositions = new Float32Array(starCount * 3);
  const starRng = createSeededRandom(seed ^ 0x3c9a55);
  for (let i = 0; i < starCount; i++) {
    const r = 26 + starRng() * 48;
    const theta = starRng() * Math.PI * 2;
    const phi = Math.acos(2 * starRng() - 1);
    starPositions[i * 3] = r * Math.sin(phi) * Math.cos(theta);
    starPositions[i * 3 + 1] = r * Math.cos(phi) * 0.75 + 8;
    starPositions[i * 3 + 2] = r * Math.sin(phi) * Math.sin(theta);
  }
  const starGeo = new THREE.BufferGeometry();
  starGeo.setAttribute("position", new THREE.BufferAttribute(starPositions, 3));
  const stars = new THREE.Points(
    starGeo,
    new THREE.PointsMaterial({ color: "#b6a6ff", size: 0.11, transparent: true, opacity: 0.72, depthWrite: false })
  );
  scene.add(stars);

  // Board pedestal and grid tiles.
  const pedestalMat = createMaterial("obsidian", 511);
  const pedestal = new THREE.Mesh(new THREE.BoxGeometry(14.2, 0.6, 14.2), pedestalMat);
  pedestal.position.y = -0.5;
  pedestal.receiveShadow = true;
  pedestal.castShadow = true;
  scene.add(pedestal);
  const boardGlow = new THREE.Mesh(
    new THREE.BoxGeometry(12.8, 0.08, 12.8),
    createEmissiveMaterial("#261b55", 0.55)
  );
  boardGlow.position.y = -0.16;
  scene.add(boardGlow);

  const tileMaterials: THREE.MeshStandardMaterial[] = [];
  const tileMeshes: THREE.Mesh[] = [];
  const tileGroup = new THREE.Group();
  const tileBaseMat = createMaterial("circuit", 513);
  tileBaseMat.map!.repeat.set(1.5, 1.5);
  for (let y = 0; y < HOLDOUT_GRID_SIZE; y++) {
    for (let x = 0; x < HOLDOUT_GRID_SIZE; x++) {
      const mat = tileBaseMat.clone();
      mat.emissiveIntensity = 0.35;
      const tile = new THREE.Mesh(new THREE.BoxGeometry(CELL_SIZE - 0.16, 0.24, CELL_SIZE - 0.16), mat);
      const p = gridToWorld(x, y);
      tile.position.set(p.x, 0.02, p.z);
      tile.receiveShadow = true;
      tile.userData = { x, y, baseY: 0.02 };
      tileGroup.add(tile);
      tileMeshes.push(tile);
      tileMaterials.push(mat);
    }
  }
  scene.add(tileGroup);

  // Corner pylons and orbital rings.
  const trimMat = createMaterial("steel", 517);
  for (const [x, z] of [[-7.2, -7.2], [7.2, -7.2], [-7.2, 7.2], [7.2, 7.2]] as const) {
    const pylon = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.56, 2.2, 6), trimMat);
    pylon.position.set(x, 0.8, z);
    pylon.castShadow = true;
    scene.add(pylon);
    const crystal = new THREE.Mesh(new THREE.OctahedronGeometry(0.3, 0), createEmissiveMaterial("#7af6df", 1.6));
    crystal.position.set(x, 2.15, z);
    scene.add(crystal);
  }
  for (const r of [9.2, 10.5]) {
    const ring = new THREE.Mesh(
      new THREE.TorusGeometry(r, 0.05, 6, 96),
      new THREE.MeshBasicMaterial({ color: "#563db8", transparent: true, opacity: 0.58 })
    );
    ring.rotation.x = Math.PI / 2;
    ring.position.y = -0.22;
    scene.add(ring);
  }

  // Relays, enemies, player.
  const relayVisuals: THREE.Group[] = [];
  state.relays.forEach((relay, i) => {
    const visual = createRelay(seed + i * 23, i);
    visual.scale.setScalar(0.92);
    const p = gridToWorld(relay.x, relay.y);
    visual.position.copy(p);
    scene.add(visual);
    relayVisuals.push(visual);
  });
  const enemyVisuals = new Map<string, THREE.Group>();
  const avatar = createAvatar();
  scene.add(avatar);
  if (runtime.softwareRenderer) limitPointLights(scene, 3);

  const hoverMarker = new THREE.Mesh(
    new THREE.RingGeometry(CELL_SIZE * 0.38, CELL_SIZE * 0.47, 4),
    new THREE.MeshBasicMaterial({ color: "#c6b8ff", transparent: true, opacity: 0.9, side: THREE.DoubleSide })
  );
  hoverMarker.rotation.x = -Math.PI / 2;
  hoverMarker.rotation.z = Math.PI / 4;
  hoverMarker.visible = false;
  scene.add(hoverMarker);

  const raycaster = new THREE.Raycaster();
  const pointer = new THREE.Vector2();
  let hover: { x: number; y: number } | null = null;
  let finishedShown = false;
  let ambientStarted = false;

  function syncEnemyVisuals(): void {
    const live = new Set<string>();
    for (const enemy of state.enemies) {
      if (!enemy.active) continue;
      live.add(enemy.id);
      let visual = enemyVisuals.get(enemy.id);
      if (!visual) {
        visual = createDrone(seed + enemy.id.length * 53 + enemy.x * 11, "#ff4f8b");
        visual.scale.setScalar(0.62);
        scene.add(visual);
        enemyVisuals.set(enemy.id, visual);
      }
      visual.visible = true;
      const p = gridToWorld(enemy.x, enemy.y);
      visual.position.set(p.x, p.y + 0.08, p.z);
    }
    for (const [id, visual] of enemyVisuals) {
      if (!live.has(id)) visual.visible = false;
    }
  }

  function refreshStateVisuals(): void {
    state.relays.forEach((relay, i) => {
      const visual = relayVisuals[i];
      visual.position.copy(gridToWorld(relay.x, relay.y));
      visual.scale.setScalar(relay.captured ? 0.98 : 0.9);
      visual.traverse((obj) => {
        if (obj instanceof THREE.PointLight) obj.intensity = relay.captured ? 4.8 : 1.6;
      });
    });
    syncEnemyVisuals();
    if (runtime.softwareRenderer) limitPointLights(scene, 3);
    hud.hideEnd();
    hud.showPlayHud();
    finishedShown = false;
  }

  function resetRuntime(): void {
    state = createHoldoutState(seed);
    refreshStateVisuals();
  }

  function tileFromEvent(event: PointerEvent): { x: number; y: number } | null {
    const rect = canvas.getBoundingClientRect();
    pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
    pointer.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(pointer, camera);
    const hit = raycaster.intersectObjects(tileMeshes, false)[0];
    if (!hit) return null;
    return { x: hit.object.userData.x as number, y: hit.object.userData.y as number };
  }

  function enemyAt(x: number, y: number): HoldoutEnemy | undefined {
    return state.enemies.find((e) => e.active && e.x === x && e.y === y);
  }

  function isAdjacent(x: number, y: number): boolean {
    return Math.abs(x - state.player.x) + Math.abs(y - state.player.y) === 1;
  }

  function actOnTile(x: number, y: number): void {
    if (state.status !== "playing") return;
    audio.unlock();
    const relay = state.relays.find((r) => r.x === x && r.y === y && !r.captured);
    const enemy = enemyAt(x, y);
    if (enemy) {
      if (!isAdjacent(x, y)) {
        hud.toast("TARGET OUT OF REACH — MOVE ADJACENT FIRST");
        return;
      }
      if (state.actionPoints <= 0) {
        hud.toast("NO ACTION POINTS — END TURN");
        return;
      }
      const before = state.actionPoints;
      state = applyHoldoutAction(state, { type: "strike", enemyId: enemy.id });
      if (state.actionPoints < before) {
        audio.tone(420, 0.14, "sawtooth", 0.1, 120);
        audio.noise(0.16, 0.07, 520);
        hud.toast(`WARDEN STRUCK · ${HOLDOUT_STRIKE_DAMAGE} DAMAGE`);
      } else {
        hud.toast("STRIKE FAILED");
      }
      refreshAfterAction();
      return;
    }
    if (x === state.player.x && y === state.player.y) {
      if (relay) {
        const before = state.relays.filter((r) => r.captured).length;
        state = applyHoldoutAction(state, { type: "capture" });
        if (state.relays.filter((r) => r.captured).length > before) {
          audio.chord([392, 523, 784], 0.3, "sine", 0.09);
          hud.toast(`RELAY CAPTURED · ${state.relays.filter((r) => r.captured).length}/3`);
        } else {
          hud.toast("CAPTURE UNAVAILABLE — NEED 1 AP");
        }
        refreshAfterAction();
      } else {
        hud.toast("NO RELAY ON THIS TILE");
      }
      return;
    }
    if (isAdjacent(x, y) && !enemy) {
      const before = state.player;
      state = applyHoldoutAction(state, { type: "move", x, y });
      if (state.player.x !== before.x || state.player.y !== before.y) {
        audio.tone(260, 0.08, "triangle", 0.05, 300);
        const landedRelay = state.relays.find((r) => r.x === x && r.y === y && !r.captured);
        if (landedRelay) hud.toast("RELAY IN RANGE — PRESS SPACE / CLICK YOUR TILE TO CAPTURE");
      } else {
        hud.toast("MOVE UNAVAILABLE");
      }
      refreshAfterAction();
      return;
    }
    hud.toast("SELECT AN ADJACENT TILE OR AN ADJACENT WARDEN");
  }

  function captureHere(): void {
    if (state.status !== "playing") return;
    const relay = state.relays.find((r) => r.x === state.player.x && r.y === state.player.y && !r.captured);
    if (!relay) {
      hud.toast("NO UNCAPPED RELAY ON THIS TILE");
      return;
    }
    audio.unlock();
    const before = state.relays.filter((r) => r.captured).length;
    state = applyHoldoutAction(state, { type: "capture" });
    const after = state.relays.filter((r) => r.captured).length;
    if (after > before) {
      audio.chord([392, 523, 784], 0.3, "sine", 0.09);
      hud.toast(`RELAY CAPTURED · ${after}/3`);
    } else {
      hud.toast("CAPTURE UNAVAILABLE — NEED 1 AP");
    }
    refreshAfterAction();
  }

  function strikeNearest(): void {
    if (state.status !== "playing") return;
    const target = state.enemies.find((e) => e.active && isAdjacent(e.x, e.y));
    if (!target) {
      hud.toast("NO ADJACENT WARDEN");
      return;
    }
    actOnTile(target.x, target.y);
  }

  function endTurn(): void {
    if (state.status !== "playing") return;
    audio.unlock();
    const beforeHealth = state.health;
    const beforeAP = state.actionPoints;
    state = applyHoldoutAction(state, { type: "endTurn" });
    audio.chord([110, 165], 0.22, "sawtooth", 0.05);
    if (state.health < beforeHealth) hud.toast("WARDEN PHASE — HOSTILE CONTACT");
    else hud.toast("WARDEN PHASE RESOLVED");
    void beforeAP;
    refreshAfterAction();
  }

  function refreshAfterAction(): void {
    refreshStateVisuals();
  }

  hud.setObjective("Move across the 5×5 vault grid, capture three signal relays, and neutralize adjacent wardens before the 12-turn window closes.");
  hud.on("save", () => {
    const ok = safeStorageSet(SAVE_KEY, serializeHoldout(state));
    hud.toast(ok ? "VAULT CHECKPOINT SAVED" : "SAVE UNAVAILABLE");
  });
  hud.on("load", () => {
    const raw = safeStorageGet(SAVE_KEY);
    if (!raw) {
      hud.toast("NO CHECKPOINT FOUND");
      return;
    }
    try {
      state = deserializeHoldout(raw);
      refreshStateVisuals();
      hud.toast("VAULT CHECKPOINT LOADED");
    } catch {
      hud.toast("CHECKPOINT INVALID");
    }
  });
  hud.on("mute", () => {
    audio.setMuted(!audio.isMuted());
    hud.toast(audio.isMuted() ? "AUDIO MUTED" : "AUDIO ONLINE");
  });
  window.addEventListener("apgge:restart", resetRuntime);

  const onPointerMove = (event: PointerEvent): void => {
    hover = tileFromEvent(event);
    if (hover) {
      const p = gridToWorld(hover.x, hover.y);
      hoverMarker.position.set(p.x, p.y + 0.03, p.z);
      hoverMarker.visible = true;
    } else {
      hoverMarker.visible = false;
    }
  };
  canvas.addEventListener("pointermove", onPointerMove);
  const onPointerLeave = (): void => {
    hover = null;
    hoverMarker.visible = false;
  };
  canvas.addEventListener("pointerleave", onPointerLeave);
  const onPointerDown = (event: PointerEvent): void => {
    const tile = tileFromEvent(event);
    if (tile) actOnTile(tile.x, tile.y);
  };
  canvas.addEventListener("pointerdown", onPointerDown);

  const onKeyDown = (event: KeyboardEvent): void => {
    if (event.repeat) return;
    if (state.status !== "playing") return;
    if (event.code === "Enter") {
      endTurn();
      return;
    }
    if (event.code === "Space" || event.code === "KeyE") {
      captureHere();
      return;
    }
    if (event.code === "KeyF") {
      strikeNearest();
      return;
    }
    const delta: Record<string, [number, number]> = {
      KeyW: [0, -1], ArrowUp: [0, -1],
      KeyS: [0, 1], ArrowDown: [0, 1],
      KeyA: [-1, 0], ArrowLeft: [-1, 0],
      KeyD: [1, 0], ArrowRight: [1, 0]
    };
    const d = delta[event.code];
    if (d) {
      event.preventDefault();
      actOnTile(state.player.x + d[0], state.player.y + d[1]);
    }
  };
  window.addEventListener("keydown", onKeyDown);

  publishDebug({
    id: "holdout",
    ready: false,
    getState: () => state,
    getMetrics: () => runtime.metrics(),
    getAssets: () => ({ requested: assets.requested, loaded: assets.loaded, failed: [...assets.failed], names: [...assets.names], triangles: assets.triangles, bytes: assets.bytes, errors: [...assets.errors] }),
    getPgRuntime: () => ({ consumed: pgRuntime.consumed, total: pgRuntime.total, version: pgRuntime.version, digest: pgRuntime.digest, groups: { ...pgRuntime.groups }, worldObjects: pgRuntime.worldObjects }),
    save: () => serializeHoldout(state),
    load: (payload: string) => {
      try {
        state = deserializeHoldout(payload);
        refreshStateVisuals();
        return true;
      } catch {
        return false;
      }
    },
    restart: resetRuntime,
    debug: {
      teleport: (x: unknown, y: unknown) => {
        const px = clamp(Math.round(Number(x)), 0, HOLDOUT_GRID_SIZE - 1);
        const py = clamp(Math.round(Number(y)), 0, HOLDOUT_GRID_SIZE - 1);
        state = applyHoldoutAction({ ...state, player: { x: px, y: py } }, { type: "move", x: px, y: py });
        // Teleport is a QA-only helper; move action is a no-op for the same cell,
        // so apply the position directly if the move helper rejected it.
        state = { ...state, player: { x: px, y: py } };
        refreshStateVisuals();
        return state.player;
      },
      move: (x: unknown, y: unknown) => {
        actOnTile(Number(x), Number(y));
        return state;
      },
      capture: () => {
        captureHere();
        return state;
      },
      strikeNearest: () => {
        strikeNearest();
        return state;
      },
      endTurn: () => {
        endTurn();
        return state;
      }
    }
  });

  let readySet = false;
  let avatarTarget = gridToWorld(state.player.x, state.player.y);
  runtime.start(
    (dt, elapsed) => {
      if (!readySet) {
        readySet = true;
        if (window.__APGGE__) window.__APGGE__.ready = true;
      }
      if (!ambientStarted) {
        ambientStarted = true;
        audio.startAmbient("vault");
      }
      avatarTarget = gridToWorld(state.player.x, state.player.y);
      avatar.position.lerp(new THREE.Vector3(avatarTarget.x, avatarTarget.y + 0.12, avatarTarget.z), clamp(dt * 10, 0, 1));
      avatar.children.forEach((child, i) => {
        if (i === 2 || i === 3) child.rotation.y = elapsed * (0.5 + i * 0.1);
      });
      avatar.rotation.y = Math.sin(elapsed * 0.7) * 0.08;
      relayVisuals.forEach((v, i) => {
        const captured = state.relays[i]?.captured;
        v.rotation.y = elapsed * (captured ? 0.12 : 0.35) + i;
        v.position.y = 0.35 + Math.sin(elapsed * 1.6 + i) * 0.05;
      });
      for (const visual of enemyVisuals.values()) {
        if (!visual.visible) continue;
        visual.rotation.y = elapsed * 0.8;
        visual.position.y = 0.55 + Math.sin(elapsed * 3 + visual.position.x) * 0.08;
      }
      stars.rotation.y = elapsed * 0.012;
      accentLight.intensity = 10 + Math.sin(elapsed * 2.2) * 3;
      tileMeshes.forEach((tile) => {
        const x = tile.userData.x as number;
        const y = tile.userData.y as number;
        const isPlayer = x === state.player.x && y === state.player.y;
        const isHover = hover && hover.x === x && hover.y === y;
        const targetY = isPlayer ? 0.24 : isHover ? 0.12 : 0.02;
        tile.position.y += (targetY - tile.position.y) * clamp(dt * 12, 0, 1);
        const mat = tile.material as THREE.MeshStandardMaterial;
        mat.emissiveIntensity = isPlayer ? 0.95 : isHover ? 0.72 : 0.28;
      });
      stars.position.y = Math.sin(elapsed * 0.3) * 0.2;
      camera.position.x = 8.4 + Math.sin(elapsed * 0.15) * 0.25;
      camera.position.y = 10.8 + Math.sin(elapsed * 0.11) * 0.15;
      camera.lookAt(0, 0.7, 0.2);

      const captured = state.relays.filter((r) => r.captured).length;
      const liveEnemies = state.enemies.filter((e) => e.active).length;
      hud.setObjective(
        captured >= 3
          ? "All three relays secured. The vault signal has been rewritten."
          : `Capture the remaining relays (${captured}/3). Click adjacent tiles to move, strike adjacent wardens, and end each turn with Enter.`
      );
      hud.setStats([
        { label: "HEALTH", value: `${state.health}%`, tone: state.health > 50 ? "good" : state.health > 20 ? "warn" : "danger" },
        { label: "AP", value: `${state.actionPoints}/2`, tone: state.actionPoints > 0 ? "good" : "warn" },
        { label: "TURN", value: `${state.turn}/${state.maxTurns}`, tone: state.turn > state.maxTurns - 3 ? "warn" : "normal" },
        { label: "RELAYS", value: `${captured}/3`, tone: captured === 3 ? "good" : "normal" },
        { label: "WARDENS", value: liveEnemies, tone: liveEnemies > 0 ? "danger" : "good" },
        { label: "SCORE", value: state.score }
      ]);
      if (state.status !== "playing" && !finishedShown) {
        finishedShown = true;
        hud.showEnd(
          state.status,
          state.status === "won" ? "VAULT SIGNAL SECURED" : "SIGNAL ERASED",
          state.status === "won"
            ? `All three relays captured by turn ${state.turn}. Health ${state.health}% · Warden damage ${HOLDOUT_ENEMY_DAMAGE}.`
            : "Health or turn window exhausted. Reposition using AP and clear adjacent wardens before ending turns."
        );
        audio.chord(state.status === "won" ? [523, 659, 784, 1047] : [196, 146, 110], 0.65, "sine", 0.08);
      }
    },
    () => runtime.renderer.render(scene, camera)
  );

  refreshStateVisuals();
  window.addEventListener("beforeunload", () => {
    window.removeEventListener("apgge:restart", resetRuntime);
    window.removeEventListener("keydown", onKeyDown);
    canvas.removeEventListener("pointermove", onPointerMove);
    canvas.removeEventListener("pointerleave", onPointerLeave);
    canvas.removeEventListener("pointerdown", onPointerDown);
    audio.dispose();
    disposeSceneResources(scene);
    runtime.dispose();
  });
}
