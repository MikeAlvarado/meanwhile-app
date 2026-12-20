// The sky outside: the hour of the person who looks, and the moon of tonight.
import { $, $$ } from "./page.js";

const now = new Date(), hour = now.getHours() + now.getMinutes() / 60;
const screen = $(".play-phone .screen");
if (screen) screen.dataset.sky = hour < 5.5 || hour >= 19 ? "night" : hour < 8 ? "dawn" : "day";

// Where the moon is in its month, from 0 to 1, counted from a new moon of January 2000.
const month = (((now / 864e5 - 10962.76) / 29.530588) % 1 + 1) % 1, growing = month < 0.5;
const edge = (side) => Array.from({ length: 51 }, (_, n) => {
  const y = n / 25 - 1;
  return [50 + 50 * side * Math.sqrt(Math.max(0, 1 - y * y)), 50 + 50 * y];
});
const limit = Math.cos(month * 2 * Math.PI) * (growing ? 1 : -1);
const shadow = [...edge(growing ? -1 : 1), ...edge(limit).reverse()].map((point) => point.map((n) => n.toFixed(1)).join()).join(" ");
$$(".moon").forEach((moon) => { moon.innerHTML = `<svg viewBox="0 0 100 100" aria-hidden="true"><polygon fill="currentColor" points="${shadow}"/></svg>`; });
