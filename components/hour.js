// Six opens of ten minutes fill the hour when the section is in view.
import { $, $$, once, still } from "./page.js";

const dots = $(".hour-dots"), minutes = $(".hour-minutes");
const set = (count) => {
  $$("span", dots).forEach((dot, n) => dot.classList.toggle("is-full", n < count));
  minutes.textContent = count * 10;
};
set(still.matches ? 6 : 0);
if (!still.matches) once(dots, 0.7, () => { for (let n = 1; n <= 6; n++) setTimeout(() => set(n), 80 + n * 420); });
