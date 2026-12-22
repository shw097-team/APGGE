import "../../ui/styles.css";
import { createWindforgeApp } from "./world";

const canvas = document.getElementById("game-canvas") as HTMLCanvasElement;
const hud = document.getElementById("hud") as HTMLElement;
createWindforgeApp(canvas, hud);
