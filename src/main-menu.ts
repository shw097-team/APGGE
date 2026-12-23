import "./ui/styles.css";
import { CATALOG_HASH, RECIPE_CATALOG } from "./engine/recipes";

const app = document.getElementById("app") as HTMLElement;
const games = [
  {
    id: "breakwater",
    href: "./breakwater.html",
    number: "01 / ORIGINAL WEB DEMO",
    title: "Breakwater Protocol",
    accent: "#58e0c1",
    tags: ["FPS EXPLORATION", "CODE-NATIVE PROTOTYPE", "STORM LOOP"],
    text: "A rain-lashed industrial breakwater. Recover three energy cells, restore the grid breakers, fight exposure inside the hazard rings, and cross the extraction gate before the storm timer expires."
  },
  {
    id: "windforge",
    href: "./windforge.html",
    number: "02 / EXTRA WEB PROTOTYPE",
    title: "Windforge: Ember Line",
    accent: "#ffb15c",
    tags: ["THIRD-PERSON DEFENSE", "ORIGINAL WEB GAME", "NOT BENCHMARK B"],
    text: "An original brass-and-ember desert workshop defense prototype. It does not implement the authorized Godot legacy Windforge remake required by AMBP Benchmark B."
  },
  {
    id: "holdout",
    href: "./holdout.html",
    number: "03 / IN-REPO TACTICS PROTOTYPE",
    title: "Signal Vault",
    accent: "#a68cff",
    tags: ["2.5D TACTICS", "IN-REPO PROTOTYPE", "NOT SEALED HOLDOUT"],
    text: "An in-repository 2.5D tactics prototype with a different camera, genre and palette. It was authored in the same repository and is not an externally sealed unseen Benchmark C."
  }
];

app.innerHTML = `
  <main class="menu-shell">
    <section class="menu-hero">
      <div class="menu-eyebrow">APGGE × AES 0.11.0 / r12 · PLAYABLE REFERENCE SLICE</div>
      <h1>Procedural worlds.<br/>Playable prototype.</h1>
      <p>
        One code-native Three.js engine and three original playable web prototypes. Geometry,
        procedural materials, world visuals and state machines are generated from source;
        audio is synthesized at runtime. This is a local reference slice, not full AMBP acceptance.
      </p>
      <div class="menu-meta">
        <span>${RECIPE_CATALOG.length} PG NUMERIC RECIPES · NOT CONSUMED</span>
        <span>CATALOG ${CATALOG_HASH}</span>
        <span>THREE.JS · TYPESCRIPT · VITE</span>
        <span>SWIFTSHADER E2E · NO GPU 60FPS CLAIM</span>
        <span>LOCAL CHROME/WEBGL SMOKE EVIDENCE</span>
      </div>
    </section>
    <section class="menu-grid">
      ${games.map((game) => `
        <article class="menu-card" data-game="${game.id}" style="--card-accent:${game.accent}">
          <div class="card-number">${game.number}</div>
          <h2>${game.title}</h2>
          <p>${game.text}</p>
          <div class="card-tags">${game.tags.map((tag) => `<span>${tag}</span>`).join("")}</div>
          <button type="button" data-launch="${game.id}">LAUNCH ${game.title.toUpperCase()} →</button>
        </article>
      `).join("")}
    </section>
    <footer class="menu-foot">
      APGGE reference slice · 3 original web prototypes · 60 PG numeric recipe calculators (not yet consumed by runtime) ·
      local structural/smoke evidence only · keyboard controls. Full-scope AMBP gates and external qualification remain open.
    </footer>
  </main>
`;

document.querySelectorAll<HTMLButtonElement>("[data-launch]").forEach((button) => {
  button.addEventListener("click", () => {
    const id = button.dataset.launch;
    const game = games.find((g) => g.id === id);
    if (game) window.location.href = game.href;
  });
});

document.querySelectorAll<HTMLElement>(".menu-card").forEach((card) => {
  card.addEventListener("dblclick", () => {
    const id = card.dataset.game;
    const game = games.find((g) => g.id === id);
    if (game) window.location.href = game.href;
  });
});

window.__APGGE__ = {
  id: "menu",
  ready: true,
  getState: () => ({
    games: games.map((g) => g.id),
    recipes: RECIPE_CATALOG.length,
    recipeStatus: "NOT_CONSUMED",
    catalogHash: CATALOG_HASH
  }),
  getMetrics: () => ({ fps: 0, frames: 1, elapsed: 0, triangles: 0, calls: 0, points: 0, lines: 0, width: window.innerWidth, height: window.innerHeight }),
  save: () => "",
  load: () => false,
  restart: () => undefined
};
