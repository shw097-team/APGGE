import * as THREE from "three";
import { clamp, type RuntimeMetrics } from "./core";

export class GameRuntime {
  readonly renderer: THREE.WebGLRenderer;
  readonly softwareRenderer: boolean;
  private lastFrameTime = 0;
  private raf = 0;
  private running = false;
  private frames = 0;
  private elapsed = 0;
  private fpsWindowStart = 0;
  private fpsFrames = 0;
  private fps = 0;
  private updateFn: ((dt: number, elapsed: number) => void) | null = null;
  private renderFn: (() => void) | null = null;
  private cameras: THREE.PerspectiveCamera[] = [];

  constructor(readonly canvas: HTMLCanvasElement) {
    this.renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: true,
      alpha: false,
      powerPreference: "high-performance",
      preserveDrawingBuffer: true
    });
    const gl = this.renderer.getContext();
    const debugInfo = gl.getExtension("WEBGL_debug_renderer_info");
    const rendererName = debugInfo ? String(gl.getParameter(debugInfo.UNMASKED_RENDERER_WEBGL)) : "";
    this.softwareRenderer = /swiftshader|llvmpipe|software/i.test(rendererName);
    this.renderer.setPixelRatio(this.softwareRenderer ? 0.5 : Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.setSize(window.innerWidth, window.innerHeight, false);
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.15;
    this.renderer.shadowMap.enabled = !this.softwareRenderer;
    this.renderer.shadowMap.type = THREE.PCFShadowMap;
    window.addEventListener("resize", this.resize);
  }

  private resize = (): void => {
    this.renderer.setPixelRatio(this.softwareRenderer ? 0.5 : Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.setSize(window.innerWidth, window.innerHeight, false);
    for (const camera of this.cameras) {
      updateCameraAspect(camera, window.innerWidth, window.innerHeight);
    }
  };

  trackCamera(camera: THREE.PerspectiveCamera): void {
    if (!this.cameras.includes(camera)) this.cameras.push(camera);
    updateCameraAspect(camera, window.innerWidth, window.innerHeight);
  }

  start(update: (dt: number, elapsed: number) => void, render: () => void): void {
    this.updateFn = update;
    this.renderFn = render;
    this.running = true;
    this.lastFrameTime = performance.now();
    this.fpsWindowStart = performance.now();
    const tick = () => {
      if (!this.running) return;
      this.raf = requestAnimationFrame(tick);
      const now = performance.now();
      const dt = clamp((now - this.lastFrameTime) / 1000, 0, 0.12);
      this.lastFrameTime = now;
      this.elapsed += dt;
      this.frames += 1;
      this.fpsFrames += 1;
      this.updateFn?.(dt, this.elapsed);
      this.renderFn?.();
      if (now - this.fpsWindowStart >= 500) {
        this.fps = (this.fpsFrames * 1000) / (now - this.fpsWindowStart);
        this.fpsFrames = 0;
        this.fpsWindowStart = now;
      }
    };
    this.raf = requestAnimationFrame(tick);
  }

  stop(): void {
    this.running = false;
    cancelAnimationFrame(this.raf);
  }

  metrics(): RuntimeMetrics {
    const info = this.renderer.info.render;
    return {
      fps: Math.round(this.fps * 10) / 10,
      frames: this.frames,
      elapsed: Math.round(this.elapsed * 100) / 100,
      triangles: info.triangles,
      calls: info.calls,
      points: info.points,
      lines: info.lines,
      width: this.canvas.clientWidth,
      height: this.canvas.clientHeight
    };
  }

  dispose(): void {
    this.stop();
    window.removeEventListener("resize", this.resize);
    this.cameras = [];
    this.renderer.dispose();
  }
}

export function updateCameraAspect(
  camera: THREE.PerspectiveCamera,
  width: number,
  height: number
): void {
  if (!Number.isFinite(width) || !Number.isFinite(height) || width <= 0 || height <= 0) return;
  camera.aspect = width / height;
  camera.updateProjectionMatrix();
}

/**
 * Dispose all geometries, materials and material textures under a scene graph.
 * Used on page unload/remount so repeated harness runs do not leak GPU objects.
 */
export function disposeSceneResources(root: THREE.Object3D): void {
  root.traverse((obj) => {
    const renderable = obj as THREE.Object3D & {
      geometry?: THREE.BufferGeometry;
      material?: THREE.Material | THREE.Material[];
    };
    renderable.geometry?.dispose();
    const material = renderable.material;
    const materials = Array.isArray(material) ? material : material ? [material] : [];
    for (const mat of materials) {
      const record = mat as unknown as Record<string, unknown>;
      for (const key of Object.keys(record)) {
        const value = record[key];
        if (value && typeof value === "object" && (value as { isTexture?: boolean }).isTexture) {
          (value as THREE.Texture).dispose();
        }
      }
      mat.dispose();
    }
  });
}
