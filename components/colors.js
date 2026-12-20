// The section takes the color that is touched.
import { $, $$ } from "./page.js";

const band = $("#colors"), name = $(".colors-now .display"), buttons = band ? $$(".swatches button", band) : [];
buttons.forEach((button) => button.addEventListener("click", () => {
  buttons.forEach((one) => one.setAttribute("aria-pressed", one === button));
  band.style.setProperty("--back", button.style.getPropertyValue("--c"));
  band.style.setProperty("--ink", button.style.getPropertyValue("--k"));
  name.textContent = button.textContent;
}));
