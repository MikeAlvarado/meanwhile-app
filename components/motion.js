// Every button that stops the motion says and does the same.
import { $$, words } from "./page.js";

const buttons = $$("[data-motion]"), root = document.documentElement;
buttons.forEach((button) => button.addEventListener("click", () => {
  const paused = root.toggleAttribute("data-paused");
  buttons.forEach((one) => one.setAttribute("aria-label", paused ? words.page.resume : words.page.pause));
}));
