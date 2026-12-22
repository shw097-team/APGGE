import "../../ui/styles.css";
import { createBreakwaterApp } from "./world";

const canvas = document.getElementById("game-canvas") as HTMLCanvasElement;
const hud = document.getElementById("hud") as HTMLElement;
createBreakwaterApp(canvas, hud);
