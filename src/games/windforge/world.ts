import * as THREE from "three";
import { ProceduralAudio } from "../../engine/audio";
import { clamp, createSeededRandom, publishDebug, safeStorageGet, safeStorageSet } from "../../engine/core";
import {
  createDrone,
  createMech,
  createOre,
  createWindTurbine
} from "../../engine/geometry";
import { InputController } from "../../engine/input";
import { createEmissiveMaterial, createMaterial, createSkyDome } from "../../engine/materials";
import { createAssetState, loadGeneratedGlb } from "../../engine/assets";
import { attachPgRuntime } from "../../engine/pg-kit";
import { GameRuntime, disposeSceneResources } from "../../engine/runtime";
import { Hud } from "../../ui/hud";
import {
  WINDFORGE_ARENA_HALF,
  WINDFORGE_PULSE_RANGE,
  applyWindforgeAction,
  createWindforgeState,
  deserializeWindforge,
  serializeWindforge,
  type WindforgeState
} from "./state";

const SAVE_KEY = "apgge.windforge.save.v1";

function createForgeCore(): { group: THREE.Group; orb: THREE.Mesh; rings: THREE.Mesh[]; light: THREE.PointLight; shell: THREE.MeshStandardMaterial } {
  const group = new THREE.Group();
  const brass = createMaterial("brass", 207);
  const steel = createMaterial("steel", 208);
  const shell = createEmissiveMaterial("#ffb45f", 1.4);
  const base = new THREE.Mesh(new THREE.CylinderGeometry(1.7, 2.1, 1.0, 12), steel);
  base.position.y = 0.5;
  base.castShadow = true;
  base.receiveShadow = true;
  group.add(base);
  const collar = new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.45, 1.1, 12), brass);
  collar.position.y = 1.45;
  collar.castShadow = true;
  group.add(collar);
  const orb = new THREE.Mesh(new THREE.IcosahedronGeometry(0.82, 2), shell);
  orb.position.y = 2.65;
  orb.castShadow = true;
  group.add(orb);
  const rings: THREE.Mesh[] = [];
  for (let i = 0; i < 3; i++) {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(1.3 + i * 0.18, 0.07, 7, 32), brass);
    ring.position.y = 2.65;
    ring.rotation.x = Math.PI / 2 + (i - 1) * 0.55;
    ring.rotation.y = i * 0.8;
    group.add(ring);
    rings.push(ring);
  }
  const light = new THREE.PointLight("#ff9d42", 5, 20, 2);
  light.position.y = 2.65;
  group.add(light);
  return { group, orb, rings, light, shell };
}

export function createWindforgeApp(canvas: HTMLCanvasElement, hudRoot: HTMLElement): void {
  document.body.classList.add("game-windforge");
  const seed = 40271;
  let state: WindforgeState = createWindforgeState(seed);
  const runtime = new GameRuntime(canvas);
  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(0x321f1b, 0.0135);
  const camera = new THREE.PerspectiveCamera(52, window.innerWidth / window.innerHeight, 0.1, 360);
  runtime.trackCamera(camera);
  const input = new InputController(canvas);
  const audio = new ProceduralAudio();
  const hud = new Hud(hudRoot, {
    gameTitle: "Windforge: Ember Line",
    subtitle: "Benchmark B · Desert Workshop Defense",
    controls: ["WASD Move Mech", "E Collect Ore", "R Repair Forge", "F / Space Pulse", "Shift Sprint"],
    accent: "#ffb15c"
  });

  scene.add(createSkyDome("#121128", "#7e3d2c", "#ff9f5a"));
  const assets = createAssetState();
  void loadGeneratedGlb(scene, "wind_turbine", assets, { position: [0, 0.5, -4], scale: 1.4 });
  void loadGeneratedGlb(scene, "forge_core", assets, { position: [0, 1.5, 0], scale: 1.0 });
  const pgRuntime = attachPgRuntime(scene, seed, [-12, -0.2, -8]);
  const sunDisc = new THREE.Mesh(
    new THREE.CircleGeometry(9, 32),
    new THREE.MeshBasicMaterial({ color: "#ffc36c", transparent: true, opacity: 0.85 })
  );
  sunDisc.position.set(-42, 30, -95);
  scene.add(sunDisc);
  const hemi = new THREE.HemisphereLight("#ffbd86", "#29171c", 0.92);
  scene.add(hemi);
  const sun = new THREE.DirectionalLight("#ffb36b", 2.6);
  sun.position.set(-15, 22, 11);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  sun.shadow.camera.left = -28;
  sun.shadow.camera.right = 28;
  sun.shadow.camera.top = 28;
  sun.shadow.camera.bottom = -28;
  sun.shadow.camera.far = 65;
  scene.add(sun);
  const fill = new THREE.DirectionalLight("#6d7ee8", 0.85);
  fill.position.set(18, 9, -18);
  scene.add(fill);

  const sandMat = createMaterial("sand", 211);
  sandMat.map!.repeat.set(12, 12);
  const ground = new THREE.Mesh(new THREE.CircleGeometry(36, 64), sandMat);
  ground.rotation.x = -Math.PI / 2;
  ground.position.y = -0.03;
  ground.receiveShadow = true;
  scene.add(ground);
  const arenaRingMat = createEmissiveMaterial("#d78945", 0.35);
  const arenaRing = new THREE.Mesh(new THREE.TorusGeometry(18.2, 0.12, 6, 90), arenaRingMat);
  arenaRing.rotation.x = Math.PI / 2;
  arenaRing.position.y = 0.05;
  scene.add(arenaRing);
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * Math.PI * 2;
    const marker = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.08, 1.4), arenaRingMat);
    marker.position.set(Math.cos(a) * 18.2, 0.06, Math.sin(a) * 18.2);
    marker.rotation.y = -a;
    scene.add(marker);
  }

  // Distant mesas and standing stones.
  const stoneMat = createMaterial("obsidian", 213);
  const stoneGlow = createEmissiveMaterial("#ff9a4a", 0.65);
  for (let i = 0; i < 14; i++) {
    const a = (i / 14) * Math.PI * 2 + 0.3;
    const radius = 25 + (i % 4) * 2.8;
    const h = 4.5 + (i % 5) * 1.8;
    const mesa = new THREE.Mesh(new THREE.CylinderGeometry(2.4 + (i % 3), 3.6 + (i % 2), h, 7), stoneMat);
    mesa.position.set(Math.cos(a) * radius, h / 2, Math.sin(a) * radius);
    mesa.rotation.y = i * 0.7;
    mesa.castShadow = true;
    mesa.receiveShadow = true;
    scene.add(mesa);
    if (i % 3 === 0) {
      const shard = new THREE.Mesh(new THREE.ConeGeometry(0.28, 2.2, 5), stoneGlow);
      shard.position.set(mesa.position.x * 0.93, h + 1.1, mesa.position.z * 0.93);
      scene.add(shard);
    }
  }
  const turbines: THREE.Group[] = [];
  for (const [x, z, s] of [[-15, 14, 1], [16, 13, 0.9], [17, -12, 1.05]] as const) {
    const turbine = createWindTurbine(seed + Math.round(x * z));
    turbine.position.set(x, 0, z);
    turbine.scale.setScalar(s);
    turbine.rotation.y = Math.atan2(-x, -z);
    scene.add(turbine);
    turbines.push(turbine);
  }
  const forge = createForgeCore();
  scene.add(forge.group);

  const mech = createMech(seed + 5);
  mech.scale.setScalar(0.95);
  scene.add(mech);
  const playerLight = new THREE.PointLight("#ffb15c", 2.3, 9, 2);
  playerLight.position.set(0, 2, 1.2);
  mech.add(playerLight);

  // Sand particles.
  const dustCount = 800;
  const dustPositions = new Float32Array(dustCount * 3);
  const dustRng = createSeededRandom(seed ^ 0x5d12a7);
  for (let i = 0; i < dustCount; i++) {
    dustPositions[i * 3] = (dustRng() - 0.5) * 64;
    dustPositions[i * 3 + 1] = dustRng() * 11;
    dustPositions[i * 3 + 2] = (dustRng() - 0.5) * 64;
  }
  const dustGeo = new THREE.BufferGeometry();
  dustGeo.setAttribute("position", new THREE.BufferAttribute(dustPositions, 3));
  const dust = new THREE.Points(
    dustGeo,
    new THREE.PointsMaterial({ color: "#ffd39b", size: 0.07, transparent: true, opacity: 0.36, depthWrite: false })
  );
  scene.add(dust);

  const oreVisuals: THREE.Group[] = [];
  for (const ore of state.ore) {
    const visual = createOre(seed + ore.id.length * 13 + ore.x);
    visual.position.set(ore.x, 0, ore.z);
    scene.add(visual);
    oreVisuals.push(visual);
  }
  const enemyVisuals = new Map<string, THREE.Group>();
  const pulseEffects: Array<{ mesh: THREE.Mesh; age: number }> = [];
  const pulseMatBase = new THREE.MeshBasicMaterial({ color: "#ffbf6a", transparent: true, opacity: 0.85, side: THREE.DoubleSide, depthWrite: false });

  let finishedShown = false;
  let ambientStarted = false;
  let facing = 0;
  let repairFlash = 0;

  function resetRuntime(): void {
    state = createWindforgeState(seed);
    // Rebuild ore visuals and remove enemy visuals.
    oreVisuals.forEach((v, i) => {
      v.visible = true;
      v.position.set(state.ore[i].x, 0, state.ore[i].z);
    });
    enemyVisuals.forEach((v) => scene.remove(v));
    enemyVisuals.clear();
    finishedShown = false;
    facing = 0;
    hud.hideEnd();
    hud.showPlayHud();
  }

  function pulseEffect(radius = WINDFORGE_PULSE_RANGE): void {
    const mesh = new THREE.Mesh(
      new THREE.RingGeometry(0.3, 0.5, 40),
      pulseMatBase.clone()
    );
    mesh.rotation.x = -Math.PI / 2;
    mesh.position.set(state.player.x, 0.16, state.player.z);
    scene.add(mesh);
    pulseEffects.push({ mesh, age: 0 });
    audio.chord([196, 294, 392], 0.22, "sawtooth", 0.075);
    audio.noise(0.18, 0.08, 500, "lowpass");
    void radius;
  }

  function doCollect(): void {
    if (state.status !== "playing") return;
    const before = state.energy;
    state = applyWindforgeAction(state, { type: "collect" });
    if (state.energy > before) {
      audio.tone(560, 0.12, "triangle", 0.12, 880);
      audio.tone(840, 0.14, "sine", 0.08, 1120);
      hud.toast("EMBER ORE +1 ENERGY");
    } else {
      hud.toast("MOVE CLOSER TO AN EMBER SHARD");
    }
  }

  function doRepair(): void {
    if (state.status !== "playing") return;
    const before = state.coreIntegrity;
    const beforeEnergy = state.energy;
    if (state.energy <= 0) {
      hud.toast("NO ENERGY TO REPAIR THE FORGE");
      return;
    }
    if (before >= 100) {
      hud.toast("FORGE CORE IS AT FULL INTEGRITY");
      return;
    }
    state = applyWindforgeAction(state, { type: "repair" });
    if (state.coreIntegrity > before && state.energy < beforeEnergy) {
      repairFlash = 0.7;
      audio.chord([330, 440, 660], 0.28, "sine", 0.075);
      hud.toast("FORGE CORE REPAIRED");
    }
  }

  function doPulse(): void {
    if (state.status !== "playing") return;
    if (state.energy <= 0) {
      hud.toast("NO ENERGY — COLLECT EMBER ORE");
      return;
    }
    const beforeEnergy = state.energy;
    state = applyWindforgeAction(state, { type: "pulse" });
    if (state.energy < beforeEnergy) pulseEffect();
    else hud.toast("NO DRONE IN PULSE RANGE");
  }

  hud.setObjective("Harvest ember ore to charge the mech. Repel three drone waves with pulse bursts and keep the forge core above zero integrity.");
  hud.on("save", () => {
    const ok = safeStorageSet(SAVE_KEY, serializeWindforge(state));
    hud.toast(ok ? "FORGE CHECKPOINT SAVED" : "SAVE UNAVAILABLE");
  });
  hud.on("load", () => {
    const raw = safeStorageGet(SAVE_KEY);
    if (!raw) {
      hud.toast("NO CHECKPOINT FOUND");
      return;
    }
    try {
      state = deserializeWindforge(raw);
      enemyVisuals.forEach((v) => scene.remove(v));
      enemyVisuals.clear();
      oreVisuals.forEach((v, i) => {
        v.visible = !state.ore[i]?.collected;
        if (state.ore[i]) v.position.set(state.ore[i].x, 0, state.ore[i].z);
      });
      finishedShown = false;
      hud.hideEnd();
      hud.showPlayHud();
      hud.toast("FORGE CHECKPOINT LOADED");
    } catch {
      hud.toast("CHECKPOINT INVALID");
    }
  });
  hud.on("mute", () => {
    audio.setMuted(!audio.isMuted());
    hud.toast(audio.isMuted() ? "AUDIO MUTED" : "AUDIO ONLINE");
  });
  window.addEventListener("apgge:restart", resetRuntime);
  const onKeyDown = (event: KeyboardEvent): void => {
    if (event.repeat) return;
    if (event.code === "KeyE") {
      audio.unlock();
      doCollect();
    }
    if (event.code === "KeyR") doRepair();
    if (event.code === "KeyF" || event.code === "Space") doPulse();
    if (event.code === "KeyM") {
      audio.setMuted(!audio.isMuted());
      hud.toast(audio.isMuted() ? "AUDIO MUTED" : "AUDIO ONLINE");
    }
  };
  window.addEventListener("keydown", onKeyDown);

  publishDebug({
    id: "windforge",
    ready: false,
    getState: () => state,
    getMetrics: () => runtime.metrics(),
    getAssets: () => ({ requested: assets.requested, loaded: assets.loaded, failed: [...assets.failed], names: [...assets.names], triangles: assets.triangles, bytes: assets.bytes, errors: [...assets.errors] }),
    getPgRuntime: () => ({ consumed: pgRuntime.consumed, total: pgRuntime.total, version: pgRuntime.version, digest: pgRuntime.digest, groups: { ...pgRuntime.groups }, worldObjects: pgRuntime.worldObjects }),
    save: () => serializeWindforge(state),
    load: (payload: string) => {
      try {
        state = deserializeWindforge(payload);
        return true;
      } catch {
        return false;
      }
    },
    restart: resetRuntime,
    debug: {
      teleport: (x: unknown, z: unknown) => {
        state = { ...state, player: { x: clamp(Number(x), -18, 18), z: clamp(Number(z), -18, 18) } };
        return state.player;
      },
      collect: () => {
        doCollect();
        return state;
      },
      pulse: () => {
        doPulse();
        return state;
      },
      repair: () => {
        doRepair();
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
      if (!ambientStarted && input.isDown("KeyW", "KeyA", "KeyS", "KeyD")) {
        ambientStarted = true;
        audio.startAmbient("desert");
      }
      if (state.status === "playing") {
        const dx = (input.isDown("KeyD") ? 1 : 0) - (input.isDown("KeyA") ? 1 : 0);
        const dz = (input.isDown("KeyS") ? 1 : 0) - (input.isDown("KeyW") ? 1 : 0);
        if (dx !== 0 || dz !== 0) {
          const len = Math.hypot(dx, dz);
          const speed = input.isDown("ShiftLeft", "ShiftRight") ? 7.6 : 5.4;
          state = applyWindforgeAction(state, { type: "move", dx: (dx / len) * speed * dt, dz: (dz / len) * speed * dt });
          facing = Math.atan2(dx, dz);
        }
        state = applyWindforgeAction(state, { type: "tick", seconds: dt });
      }
      mech.position.set(state.player.x, 0, state.player.z);
      mech.position.y = Math.sin(elapsed * 2.2) * 0.06;
      mech.rotation.y = facing + Math.sin(elapsed * 0.8) * 0.015;
      // Keep mech facing camera-forward by default.
      if (state.status === "playing" && facing === 0) mech.rotation.y = Math.PI;

      // Ore visuals.
      oreVisuals.forEach((v, i) => {
        const ore = state.ore[i];
        if (!ore) return;
        v.visible = !ore.collected;
        v.position.set(ore.x, Math.sin(elapsed * 2.1 + i) * 0.08, ore.z);
        v.rotation.y = elapsed * 0.45 + i * 0.8;
      });
      // Enemy visuals.
      const activeIds = new Set<string>();
      for (const enemy of state.enemies) {
        if (!enemy.active) continue;
        activeIds.add(enemy.id);
        let visual = enemyVisuals.get(enemy.id);
        if (!visual) {
          visual = createDrone(seed + enemy.id.length * 97, enemy.hp > 1 ? "#ff5868" : "#ff844f");
          scene.add(visual);
          enemyVisuals.set(enemy.id, visual);
        }
        visual.visible = true;
        visual.position.set(enemy.x, 0.32 + Math.sin(elapsed * 3 + enemy.x) * 0.08, enemy.z);
        visual.rotation.y = Math.atan2(-enemy.x, -enemy.z);
      }
      for (const [id, visual] of enemyVisuals) {
        if (!activeIds.has(id)) visual.visible = false;
      }

      // Core visuals.
      forge.orb.position.y = 2.65 + Math.sin(elapsed * 1.8) * 0.1;
      forge.orb.rotation.y = elapsed * 0.6;
      forge.rings.forEach((ring, i) => {
        ring.rotation.z = elapsed * (0.35 + i * 0.14) * (i % 2 ? -1 : 1);
      });
      const integrity = clamp(state.coreIntegrity / 100, 0, 1);
      forge.light.intensity = 2 + integrity * 5 + repairFlash * 6;
      forge.shell.emissive.setRGB(1, 0.35 + integrity * 0.35, 0.15 + integrity * 0.25);
      if (repairFlash > 0) repairFlash = Math.max(0, repairFlash - dt);
      turbines.forEach((t, i) => {
        const rotor = t.userData.rotor as THREE.Object3D | undefined;
        if (rotor) rotor.rotation.z = elapsed * (0.7 + i * 0.16);
      });
      // Pulse expansion.
      for (let i = pulseEffects.length - 1; i >= 0; i--) {
        const fx = pulseEffects[i];
        fx.age += dt;
        const k = fx.age / 0.65;
        fx.mesh.scale.setScalar(1 + k * 22);
        const mat = fx.mesh.material as THREE.MeshBasicMaterial;
        mat.opacity = Math.max(0, 0.9 * (1 - k));
        if (k >= 1) {
          scene.remove(fx.mesh);
          fx.mesh.geometry.dispose();
          mat.dispose();
          pulseEffects.splice(i, 1);
        }
      }
      // Dust drift.
      const dp = dustGeo.attributes.position as THREE.BufferAttribute;
      for (let i = 0; i < dustCount; i++) {
        let x = dp.getX(i) + dt * 1.5;
        if (x > 32) x -= 64;
        dp.setX(i, x);
      }
      dp.needsUpdate = true;

      // Camera: elevated third-person follow with subtle look-ahead.
      const targetX = state.player.x * 0.68;
      const targetZ = state.player.z * 0.68;
      camera.position.set(targetX, 13.2, targetZ + 14.5);
      camera.lookAt(state.player.x * 0.7, 1.4, state.player.z * 0.7);

      const activeEnemies = state.enemies.filter((e) => e.active).length;
      const remainingOre = state.ore.filter((o) => !o.collected).length;
      hud.setObjective(
        state.wavesCleared >= state.maxWaves
          ? "All three drone waves neutralized. The Ember Line is secure."
          : `Charge pulses from ember ore, fire with F/Space, and defend the forge core through ${state.maxWaves} waves.`
      );
      hud.setStats([
        { label: "CORE", value: `${Math.round(state.coreIntegrity)}%`, tone: state.coreIntegrity > 55 ? "good" : state.coreIntegrity > 25 ? "warn" : "danger" },
        { label: "ENERGY", value: state.energy, tone: state.energy > 0 ? "good" : "warn" },
        { label: "WAVE", value: `${state.wavesCleared}/${state.maxWaves}`, tone: "normal" },
        { label: "DRONES", value: activeEnemies, tone: activeEnemies > 0 ? "danger" : "normal" },
        { label: "ORE LEFT", value: remainingOre, tone: "normal" },
        { label: "SCORE", value: state.score }
      ]);
      if (state.status !== "playing" && !finishedShown) {
        finishedShown = true;
        hud.showEnd(
          state.status,
          state.status === "won" ? "EMBER LINE SECURED" : "FORGE CORE LOST",
          state.status === "won"
            ? `Three drone waves neutralized with forge integrity ${Math.round(state.coreIntegrity)}%. Score ${state.score}.`
            : "The drone swarm overwhelmed the forge. Harvest ore earlier and use pulse bursts to clear each wave."
        );
        audio.chord(state.status === "won" ? [392, 523, 659, 784] : [196, 146, 98], 0.65, "triangle", 0.075);
      }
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
