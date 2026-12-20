// The color around the page. Safari on a phone paints its bars with the color of what touches them, and only looks at
// strips that stay in place. So there is one at each end, with the color of the sky, of the land or of the section there.
import { $, $$ } from "./page.js";

const scene = $(".scene"), stage = $(".stage"), play = $(".play"), sections = $$(".band, .end"), meta = $("meta[name=theme-color]");
const land = $$(".stage .layer").map((layer) => layer.style.color);
// The last part of the way where each color of the sky is at the top.
const sky = [[0.045, "#FFD9C2"], [0.385, "#A9DCFF"], [Infinity, "#0E1136"]];
// Other browsers on a phone have bars of their own, and there the strips would only be in the way.
const isSafari = CSS.supports("-webkit-touch-callout", "none") && !/CriOS|FxiOS|EdgiOS|OPiOS|OPT\/|GSA|DuckDuckGo/.test(navigator.userAgent);
const strips = {};

// Safari looks at a strip once, when it is new.
function strip(side, color) {
  if (strips[side]?.color === color) return;
  const bar = document.createElement("div");
  bar.className = `strip strip-${side}`;
  bar.style.backgroundColor = color;
  document.body.append(bar);
  strips[side]?.bar.remove();
  strips[side] = { bar, color };
}
function ground(section) {
  if (section.matches(".end, .hours")) return "#0E1136";
  if (section === play) return play.dataset.focus === "on" ? "#1F46F0" : "#F2F2F7";
  return section.style.getPropertyValue("--back");
}
function paint() {
  asked = false;
  const part = scrollY / (scene.offsetHeight - stage.offsetHeight), at = (line) => sections.filter((one) => one.getBoundingClientRect().top <= line).pop();
  const high = at(4), low = at(innerHeight - 4);
  // Which band of the land touches the lower edge while they come up.
  const grown = Math.min(1, Math.max(0, (part - 0.08) / 0.54)), row = Math.floor((100 - (79 - 10 * grown)) / (6 - 1.4 * grown));
  const top = high ? ground(high) : sky.find(([last]) => part < last)[1];
  document.body.style.setProperty("--tint", top);
  if (!isSafari) return;
  strip("top", top);
  strip("bottom", low ? ground(low) : land[Math.min(6, Math.max(0, row - 1))]);
  meta.content = top;
}
let asked = false;
const repaint = () => {
  if (asked) return;
  asked = true;
  setTimeout(() => requestAnimationFrame(paint), 90);
};
addEventListener("scroll", repaint, { passive: true });
new MutationObserver(repaint).observe(play, { attributeFilter: ["data-focus"] });
repaint();
