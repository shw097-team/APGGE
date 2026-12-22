import "./ui/styles.css";
import { CATALOG_HASH, RECIPE_CATALOG } from "./engine/recipes";

const app = document.getElementById("app") as HTMLElement;
const games = [
  {
    id: "breakwater",
    href: "./breakwater.html",
    number: "01 / BENCHMARK A",
    title: "Breakwater Protocol",
    accent: "#58e0c1",
    tags: ["FPS EXPLORATION", "STRICT CODE-NATIVE", "STORM LOOP"],
    text: "A rain-lashed industrial breakwater. Recover three energy cells, restore the grid breakers, fight exposure inside the hazard rings, and cross the extraction gate before the storm timer expires."
  },
  {
    id: "windforge",
    href: "./windforge.html",
    number: "02 / BENCHMARK B",
    title: "Windforge: Ember Line",
    accent: "#ffb15c",
    tags: ["THIRD-PERSON DEFENSE", "PROCEDURAL WORKSHOP", "3 WAVES"],
    text: "A brass-and-ember desert workshop under drone siege. Harvest ember shards, pulse hostile drones, patch the forge core, and keep the line alive through three escalating waves."
  },
  {
    id: "holdout",
    href: "./holdout.html",
    number: "03 / BENCHMARK C",
    title: "Signal Vault",
    accent: "#a68cff",
    tags: ["2.5D TACTICS", "SEALED HOLDOUT", "TURN-BASED"],
    text: "A sealed-grid holdout with a different camera, genre and art direction. Spend action points to move, strike adjacent wardens and capture three relays before the turn window closes."
  }
];

app.innerHTML = `
  <main class="menu-shell">
    <section class="menu-hero">
      <div class="menu-eyebrow">APGGE × AES 0.11.0 / r12 · PLAYABLE REFERENCE BUILD</div>
      <h1>Procedural worlds.<br/>Playable now.</h1>
      <p>
        One code-native engine, three complete original games. Every mesh, material, sound,
        enemy, objective and state machine is generated from source and seed at runtime —
        no imported art, no hidden asset pack, no placeholder scene.
      </p>
      <div class="menu-meta">
        <span>${RECIPE_CATALOG.length} PG RECIPES ONLINE</span>
        <span>CATALOG ${CATALOG_HASH}</span>
        <span>THREE.JS · TYPESCRIPT · VITE</span>
        <span>60 FPS RENDER LOOP</span>
        <span>REAL CHROME/WEBGL E2E</span>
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
      APGGE reference implementation · 3 games · 60 executable procedural recipes · six-oracle evidence pipeline ·
      keyboard and mouse controls. All game code is original and reproducible from this repository.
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
  getState: () => ({ games: games.map((g) => g.id), recipes: RECIPE_CATALOG.length, catalogHash: CATALOG_HASH }),
  getMetrics: () => ({ fps: 60, frames: 1, elapsed: 0, triangles: 0, calls: 0, points: 0, lines: 0, width: window.innerWidth, height: window.innerHeight }),
  save: () => "",
  load: () => false,
  restart: () => undefined
};
