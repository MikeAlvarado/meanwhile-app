// The first screen follows the scroll. Most browsers do it by themselves, and --p is for the others.
import { $, $$, paused, still, words } from "./page.js";

const scene = $(".scene"), stage = $(".stage"), numbers = $$(".orb-number"), name = $(".orb-sun .orb-name"), alone = CSS.supports("animation-timeline: view()");
// How many days there are at each part of the way.
const stops = [[0, 1], [0.08, 1], [0.64, 7], [1, 7]];
let asked = false, days = 0;

function follow() {
  asked = false;
  const part = Math.min(0.9999, Math.max(0, scrollY / (scene.offsetHeight - stage.offsetHeight)));
  if (!alone) scene.style.setProperty("--p", part.toFixed(4));
  // The sea and the stars rest once the next section begins to come over them.
  scene.classList.toggle("is-late", part > 0.73);
  const next = stops.findIndex(([end]) => part < end), [[a, from], [b, to]] = [stops[next - 1], stops[next]];
  const now = still.matches ? 7 : Math.round(from + ((to - from) * (part - a)) / (b - a));
  if (now === days) return;
  days = now;
  numbers.forEach((number) => { number.textContent = now; });
  name.textContent = now === 1 ? words.scene.day : words.scene.days;
}
addEventListener("scroll", () => {
  if (asked || (scrollY >= scene.offsetHeight && days === 7)) return;
  asked = true;
  requestAnimationFrame(follow);
}, { passive: true });
follow();

// The headline names the apps one after another. A screen reader hears only the first sentence.
const line = $(".hero-line"), turns = [...words.scene.names.map((app) => [app, words.scene.waits]), words.scene.headline.split("\n")];
let turn = 0;
if (!still.matches) setInterval(() => {
  if (document.hidden || paused() || scrollY > innerHeight) return;
  line.classList.add("is-out");
  setTimeout(() => {
    const [first, second] = turns[turn++ % turns.length];
    line.replaceChildren(first, document.createElement("br"), second);
    line.classList.remove("is-out");
  }, 320);
}, 2600);
