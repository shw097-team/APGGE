import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, relative, resolve } from "node:path";
import { describe, expect, it } from "vitest";
import {
  deterministicNoiseSample,
  fillDeterministicNoise,
} from "../../src/engine/audio";

function walkTs(root: string): string[] {
  const files: string[] = [];
  for (const name of readdirSync(root)) {
    const full = join(root, name);
    if (statSync(full).isDirectory()) files.push(...walkTs(full));
    else if (name.endsWith(".ts")) files.push(full);
  }
  return files;
}

describe("runtime determinism", () => {
  it("engine and game TypeScript contain no Math.random call", () => {
    const cwd = process.cwd();
    const files = ["src/engine", "src/games"].flatMap((dir) =>
      walkTs(resolve(cwd, dir))
    );
    expect(files.length).toBeGreaterThan(10);
    const offenders = files.filter((file) =>
      /Math\s*\.\s*random\s*\(/.test(readFileSync(file, "utf8"))
    );
    expect(
      offenders.map((file) => relative(cwd, file).replaceAll("\\", "/")),
      "runtime code must be seeded/deterministic"
    ).toEqual([]);
  });

  it("procedural audio noise is replay-stable and seed-sensitive", () => {
    const a = new Float32Array(512);
    const b = new Float32Array(512);
    const c = new Float32Array(512);
    fillDeterministicNoise(a, 1234);
    fillDeterministicNoise(b, 1234);
    fillDeterministicNoise(c, 1235);
    expect(Array.from(a)).toEqual(Array.from(b));
    expect(Array.from(a)).not.toEqual(Array.from(c));
    expect(a.some((v) => v !== 0)).toBe(true);
    expect(a.every((v) => v >= -1 && v <= 1)).toBe(true);
    expect(deterministicNoiseSample(7, 9)).toBe(deterministicNoiseSample(7, 9));
    expect(deterministicNoiseSample(7, 9)).not.toBe(deterministicNoiseSample(7, 10));
  });
});
