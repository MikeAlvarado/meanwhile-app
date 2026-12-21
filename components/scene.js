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
// The words decide where the sky is free. The land starts under them. On a phone the sun goes between them and the land with
// its own words in sight, or waits behind the land when there is no room; on a wide screen the clouds stay to their right.
const chip = $(".hero .store"), probe = stage.appendChild(Object.assign(document.createElement("div"), { className: "probe" })), wide = matchMedia("(min-width: 821px)");
const PLACES = ["free", "d", "rest", "sun-from", "land-from", "land-to", "text-end"];
function place() {
  const S = probe.offsetHeight, rem = parseFloat(getComputedStyle(document.documentElement).fontSize), at = {}, free = chip.offsetTop + chip.offsetHeight, wave = 2.5 * rem;
  if (wide.matches) {
    const range = document.createRange();
    scene.classList.remove("is-cramped");
    at["land-from"] = Math.max(S * 0.77, free + wave);
    at["text-end"] = Math.max(...$$(".hero-line, .hero-lead, .hero .store, .caption h2, .caption p").map((one) => { range.selectNodeContents(one); return range.getBoundingClientRect().right; })) + rem;
  } else {
    const cap = Math.max(...$$(".caption").map((one) => one.offsetTop + one.offsetHeight));
    const step = S * 0.05, low = S - 2.6 * step, normal = Math.min(innerWidth * 0.68, S * 0.36, 24 * rem);
    // From the top of the sun to the land: half of it, half of its words (0.114 of it), and room for the waves.
    const fits = Math.min(normal, (low - wave - free - rem) / 0.614), d = fits >= 9.5 * rem ? fits : normal;
    const rest = Math.max(S * 0.57, cap + 1.5 * rem + d / 2);
    let start = Math.max(rest + S * 0.14, free + rem + d / 2), land = Math.max(S * 0.79, start + 0.114 * d + wave);
    if (fits < 9.5 * rem) { land = Math.max(Math.min(S * 0.79, low), free + wave); start = land + 2 * rem + d / 2; }
    // When the days leave no room for the sun with its number, as on a phone on its side, it rises without the number.
    const ground = Math.max(S * 0.7, rest + 0.25 * d + wave), cramped = ground > S - 2 * S * 0.046;
    scene.classList.toggle("is-cramped", cramped);
    Object.assign(at, { free, d, rest, "sun-from": start - rest, "land-from": land, "land-to": cramped ? Math.max(S * 0.7, cap + wave) : ground });
  }
  for (const name of PLACES) name in at ? scene.style.setProperty(`--${name}`, `${Math.round(at[name])}px`) : scene.style.removeProperty(`--${name}`);
}
new ResizeObserver(() => requestAnimationFrame(place)).observe(probe);
new ResizeObserver(() => requestAnimationFrame(place)).observe(chip);
addEventListener("resize", () => requestAnimationFrame(place));
document.fonts.ready.then(place);
place();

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
}, 4200);
