// How tall the sections are, which ones are covered, and where the keyboard goes.
import { $, $$, still } from "./page.js";

const scene = $(".scene"), bands = $$(".band"), end = $(".end"), root = document.documentElement;
const probe = document.createElement("div");
probe.style.cssText = "position:absolute;height:var(--full);width:0;visibility:hidden";
document.body.append(probe);

// A section stays at the top while the next one covers it. Only one that is taller than the screen goes up first, as much
// as it needs to show its end. Its last round corner does not count: it is always under the next one.
const size = new ResizeObserver(() => {
  const height = probe.offsetHeight + parseFloat(getComputedStyle(bands[0]).borderTopLeftRadius);
  bands.forEach((band) => band.style.setProperty("--top", `${Math.min(0, Math.round(height - band.offsetHeight))}px`));
});
[probe, ...bands].forEach((one) => size.observe(one));

// Some browsers on a phone do not say how much their bars take. They show it when the bars get small, which is while the
// first screen is still there, so the sections below can take the right height before anybody sees them.
let width = 0, tall = 0, short = 0;
function measure() {
  const zoomed = (window.visualViewport?.scale ?? 1) > 1.01, below = width && scrollY > scene.offsetHeight - innerHeight * 2.2;
  if (!matchMedia("(hover: none)").matches || zoomed || below) return;
  if (width !== innerWidth) {
    const read = (unit) => { probe.style.height = unit; return probe.offsetHeight; };
    [width, tall, short] = [innerWidth, read("100lvh"), read("100svh")];
    probe.style.height = "var(--full)";
  }
  const high = Math.max(tall, innerHeight), low = Math.min(short, innerHeight);
  if (high === tall && low === short) return;
  [tall, short] = [high, low];
  root.style.setProperty("--full", `${high}px`);
  root.style.setProperty("--safe", `${low}px`);
}
addEventListener("resize", measure, { passive: true });
measure();

// What is far from the screen stands still, and what the next section covers is not drawn.
const parts = [scene, ...bands, end];
const far = new IntersectionObserver((entries) => entries.forEach(({ target, isIntersecting }) => target.classList.toggle("is-far", !isIntersecting)), { rootMargin: "40% 0px" });
const cover = new IntersectionObserver((entries) => entries.forEach((entry) => {
  parts[parts.indexOf(entry.target) - 1].classList.toggle("is-covered", entry.isIntersecting || entry.boundingClientRect.top < 0);
}), { rootMargin: "0px 0px -99.9% 0px" });
parts.forEach((part) => far.observe(part));
parts.slice(1).forEach((part) => cover.observe(part));

// With the keyboard, the section of what has the focus comes to the top. A covered one is already in place for the
// browser, so it would never move by itself.
const start = (band) => {
  let y = 0;
  for (const part of band.parentElement.children) {
    y += parseFloat(getComputedStyle(part).marginTop);
    if (part === band) return y;
    y += part.offsetHeight;
  }
};
addEventListener("focusin", ({ target }) => {
  const band = target.closest(".band");
  if (!band || still.matches || !target.matches(":focus-visible")) return;
  const { left, top, width, height } = target.getBoundingClientRect();
  const inSight = band.contains(document.elementFromPoint(left + width / 2, top + height / 2));
  if (!inSight || band.getBoundingClientRect().top > 1) scrollTo({ top: start(band), behavior: "instant" });
});
