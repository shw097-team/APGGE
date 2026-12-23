import { type GameStatus } from "../engine/core";

export interface HudStat {
  label: string;
  value: string | number;
  tone?: "normal" | "good" | "warn" | "danger";
}

export class Hud {
  readonly root: HTMLElement;
  private readonly objectiveEl: HTMLElement;
  private readonly statsEl: HTMLElement;
  private readonly toastEl: HTMLElement;
  private readonly endEl: HTMLElement;
  private readonly topEl: HTMLElement;

  constructor(root: HTMLElement, options: { gameTitle: string; subtitle: string; controls: string[]; accent?: string }) {
    this.root = root;
    this.root.innerHTML = `
      <div class="hud-shell">
        <header class="hud-top">
          <div class="hud-brand">
            <span class="brand-mark">APGGE</span>
            <span class="brand-divider"></span>
            <span class="brand-game">${options.gameTitle}</span>
            <span class="brand-sub">${options.subtitle}</span>
          </div>
          <div class="hud-buttons">
            <button data-hud="save" type="button">SAVE</button>
            <button data-hud="load" type="button">LOAD</button>
            <button data-hud="mute" type="button" aria-pressed="false">SOUND</button>
            <button data-hud="restart" type="button">RESTART</button>
          </div>
        </header>
        <section class="hud-left">
          <div class="panel-label">OBJECTIVE</div>
          <div class="hud-objective" data-hud="objective"></div>
        </section>
        <section class="hud-stats" data-hud="stats"></section>
        <div class="hud-toast" data-hud="toast"></div>
        <footer class="hud-controls">${options.controls.map((c) => `<span>${c}</span>`).join("")}</footer>
        <div class="hud-end hidden" data-hud="end"></div>
      </div>
    `;
    this.topEl = this.root.querySelector(".hud-top") as HTMLElement;
    this.objectiveEl = this.root.querySelector('[data-hud="objective"]') as HTMLElement;
    this.statsEl = this.root.querySelector('[data-hud="stats"]') as HTMLElement;
    this.toastEl = this.root.querySelector('[data-hud="toast"]') as HTMLElement;
    this.endEl = this.root.querySelector('[data-hud="end"]') as HTMLElement;
    if (options.accent) this.root.style.setProperty("--accent", options.accent);
    this.root.querySelector('[data-hud="restart"]')?.addEventListener("click", () => {
      window.dispatchEvent(new CustomEvent("apgge:restart"));
    });
  }

  on(action: "save" | "load" | "mute", handler: () => void, host: EventTarget = window): void {
    const button = this.root.querySelector(`[data-hud="${action}"]`);
    button?.addEventListener("click", () => {
      handler();
      if (action === "mute" && button instanceof HTMLButtonElement) {
        button.setAttribute("aria-pressed", String(button.getAttribute("aria-pressed") !== "true"));
      }
      if (button instanceof HTMLButtonElement) button.blur();
    });
    if (host !== window) host.addEventListener(`apgge:${action}`, handler);
  }

  setObjective(html: string): void {
    if (this.objectiveEl.innerHTML !== html) this.objectiveEl.innerHTML = html;
  }

  setStats(stats: HudStat[]): void {
    const signature = stats.map((s) => `${s.label}:${s.value}:${s.tone ?? ""}`).join("|");
    if (this.statsEl.dataset.signature === signature) return;
    this.statsEl.dataset.signature = signature;
    this.statsEl.innerHTML = stats
      .map((s) => `<div class="stat ${s.tone ?? "normal"}"><span>${s.label}</span><strong>${s.value}</strong></div>`)
      .join("");
  }

  toast(message: string, duration = 1600): void {
    this.toastEl.textContent = message;
    this.toastEl.classList.add("show");
    window.setTimeout(() => this.toastEl.classList.remove("show"), duration);
  }

  showEnd(status: Exclude<GameStatus, "playing">, title: string, detail: string): void {
    this.endEl.className = `hud-end ${status}`;
    this.endEl.innerHTML = `
      <div class="end-card">
        <div class="end-kicker">${status === "won" ? "MISSION COMPLETE" : "SIGNAL LOST"}</div>
        <h1>${title}</h1>
        <p>${detail}</p>
        <div class="end-actions">
          <button type="button" data-end="restart">PLAY AGAIN</button>
        </div>
      </div>
    `;
    this.endEl.querySelector('[data-end="restart"]')?.addEventListener("click", () => {
      window.dispatchEvent(new CustomEvent("apgge:restart"));
    });
  }

  hideEnd(): void {
    this.endEl.className = "hud-end hidden";
    this.endEl.innerHTML = "";
  }

  hidePlayHud(): void {
    this.topEl.classList.add("hidden");
  }

  showPlayHud(): void {
    this.topEl.classList.remove("hidden");
  }
}
