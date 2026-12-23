import "../../ui/styles.css";
import { createSealedApp } from "./world";

const canvas = document.getElementById("game-canvas") as HTMLCanvasElement;
const hud = document.getElementById("hud") as HTMLElement;
createSealedApp(canvas, hud);
