export class InputController {
  private readonly keys = new Set<string>();
  private readonly pressed = new Set<string>();
  private lookX = 0;
  private lookY = 0;
  private dragging = false;
  private locked = false;
  private disposers: Array<() => void> = [];

  constructor(private readonly target: HTMLElement) {
    const add = <K extends keyof WindowEventMap>(
      targetObj: Window | HTMLElement | Document,
      type: K | string,
      handler: (event: Event) => void
    ) => {
      targetObj.addEventListener(type, handler as EventListener);
      this.disposers.push(() => targetObj.removeEventListener(type, handler as EventListener));
    };
    add(window, "keydown", (event) => {
      const e = event as KeyboardEvent;
      const code = e.code || e.key;
      if (!this.keys.has(code)) this.pressed.add(code);
      this.keys.add(code);
      if (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "Space"].includes(code)) e.preventDefault();
    });
    add(window, "keyup", (event) => {
      const e = event as KeyboardEvent;
      this.keys.delete(e.code || e.key);
    });
    add(window, "blur", () => {
      this.keys.clear();
      this.dragging = false;
    });
    add(this.target, "pointerdown", (event) => {
      const e = event as PointerEvent;
      this.dragging = true;
      if (!this.locked && typeof this.target.requestPointerLock === "function" && e.button === 0) {
        try {
          const result = this.target.requestPointerLock() as unknown as Promise<void> | undefined;
          if (result && typeof result.catch === "function") result.catch(() => undefined);
        } catch {
          // automated browsers can deny pointer lock; drag-look still works
        }
      }
    });
    add(window, "pointerup", () => {
      this.dragging = false;
    });
    add(document, "pointerlockchange", () => {
      this.locked = document.pointerLockElement === this.target;
    });
    add(window, "mousemove", (event) => {
      const e = event as MouseEvent;
      if (this.locked) {
        this.lookX += e.movementX;
        this.lookY += e.movementY;
      } else if (this.dragging) {
        this.lookX += e.movementX;
        this.lookY += e.movementY;
      }
    });
  }

  isDown(...codes: string[]): boolean {
    return codes.some((code) => this.keys.has(code));
  }

  consumePressed(...codes: string[]): boolean {
    for (const code of codes) {
      if (this.pressed.has(code)) {
        this.pressed.delete(code);
        return true;
      }
    }
    return false;
  }

  consumeLook(): { x: number; y: number } {
    const result = { x: this.lookX, y: this.lookY };
    this.lookX = 0;
    this.lookY = 0;
    return result;
  }

  dispose(): void {
    for (const fn of this.disposers) fn();
    this.disposers = [];
    this.keys.clear();
    this.pressed.clear();
  }
}
