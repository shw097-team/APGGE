import "../../ui/styles.css";
import { createHoldoutApp } from "./world";

const canvas = document.getElementById("game-canvas") as HTMLCanvasElement;
const hud = document.getElementById("hud") as HTMLElement;
createHoldoutApp(canvas, hud);
