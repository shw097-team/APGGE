import { describe, expect, it } from "vitest";
import {
  CATALOG_HASH,
  RECIPE_CATALOG,
  evaluateRecipe,
  getRecipe,
  listRecipesByGroup
} from "../../src/engine/recipes";

describe("60-PG executable procedural recipe catalog", () => {
  it("contains exactly PG01..PG60", () => {
    expect(RECIPE_CATALOG).toHaveLength(60);
    expect(RECIPE_CATALOG.map((r) => r.id)).toEqual(
      Array.from({ length: 60 }, (_, i) => `PG${String(i + 1).padStart(2, "0")}`)
    );
  });

  it("maps six 10-capability groups", () => {
    expect(listRecipesByGroup("Geometry")).toHaveLength(10);
    expect(listRecipesByGroup("Material")).toHaveLength(10);
    expect(listRecipesByGroup("Environment")).toHaveLength(10);
    expect(listRecipesByGroup("Lighting")).toHaveLength(10);
    expect(listRecipesByGroup("Animation")).toHaveLength(10);
    expect(listRecipesByGroup("Production")).toHaveLength(10);
  });

  it("actually computes deterministic finite outputs", () => {
    for (const recipe of RECIPE_CATALOG) {
      const a = evaluateRecipe(recipe, 42);
      const b = evaluateRecipe(recipe, 42);
      expect(a.hash).toBe(b.hash);
      expect(a.hash).toMatch(/^[0-9a-f]{16}$/);
      expect(a.samples.length).toBeGreaterThan(0);
      expect(a.samples.every((n) => Number.isFinite(n))).toBe(true);
      expect(a.samples).toEqual(recipe.compute(42));
    }
  });

  it("exposes lookup and a stable catalog digest", () => {
    expect(getRecipe("PG01")?.group).toBe("Geometry");
    expect(getRecipe("PG60")?.group).toBe("Production");
    expect(CATALOG_HASH).toMatch(/^[0-9a-f]{16}$/);
  });
});
