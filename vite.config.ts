import { defineConfig } from "vite";
import { resolve } from "node:path";

export default defineConfig({
  root: ".",
  base: "./",
  build: {
    outDir: "dist",
    emptyOutDir: true,
    sourcemap: true,
    target: "es2022",
    rollupOptions: {
      input: {
        menu: resolve(import.meta.dirname, "index.html"),
        breakwater: resolve(import.meta.dirname, "breakwater.html"),
        windforge: resolve(import.meta.dirname, "windforge.html"),
        holdout: resolve(import.meta.dirname, "holdout.html"),
        sealedHoldout: resolve(import.meta.dirname, "sealed-holdout.html")
      }
    }
  },
  server: { host: "127.0.0.1", port: 4173, strictPort: true },
  preview: { host: "127.0.0.1", port: 4173, strictPort: true }
});
