import { describe, expect, it } from "vitest";
import * as THREE from "three";
import { clamp, createSeededRandom, hashString } from "../../src/engine/core";
import { updateCameraAspect } from "../../src/engine/runtime";

describe("engine core", () => {
  it("creates deterministic random sequences per seed", () => {
    const a = createSeededRandom(1337);
    const b = createSeededRandom(1337);
    const av = Array.from({ length: 8 }, () => a());
    const bv = Array.from({ length: 8 }, () => b());
    expect(av).toEqual(bv);
    expect(av.every((v) => v >= 0 && v < 1)).toBe(true);
  });

  it("separates distinct seeds", () => {
    const a = createSeededRandom(1);
    const b = createSeededRandom(2);
    expect(Array.from({ length: 12 }, () => a())).not.toEqual(Array.from({ length: 12 }, () => b()));
  });

  it("clamps values into the inclusive range", () => {
    expect(clamp(5, 0, 3)).toBe(3);
    expect(clamp(-2, 0, 3)).toBe(0);
    expect(clamp(2.5, 0, 3)).toBe(2.5);
  });

  it("produces stable 16-hex hashes", () => {
    expect(hashString("apgge")).toMatch(/^[0-9a-f]{16}$/);
    expect(hashString("apgge")).toBe(hashString("apgge"));
    expect(hashString("apgge")).not.toBe(hashString("apgge-2"));
  });

  it("updates PerspectiveCamera aspect and projection on resize", () => {
    const camera = new THREE.PerspectiveCamera(60, 1, 0.1, 100);
    updateCameraAspect(camera, 1280, 720);
    expect(camera.aspect).toBeCloseTo(1280 / 720, 6);
    const before = camera.projectionMatrix.elements[0];
    updateCameraAspect(camera, 720, 1280);
    expect(camera.aspect).toBeCloseTo(720 / 1280, 6);
    expect(camera.projectionMatrix.elements[0]).not.toBe(before);
    updateCameraAspect(camera, 0, 0);
    expect(camera.aspect).toBeCloseTo(720 / 1280, 6);
  });
});
