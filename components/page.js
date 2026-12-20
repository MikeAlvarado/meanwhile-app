// What every script uses. Nothing on this site is sent anywhere.
export const $ = (query, root = document) => root.querySelector(query);
export const $$ = (query, root = document) => [...root.querySelectorAll(query)];
export const words = JSON.parse($("#words").textContent);
export const still = matchMedia("(prefers-reduced-motion: reduce)");
export const paused = () => "paused" in document.documentElement.dataset;

/** Puts values in a sentence: fill("{n} of 20", { n: 4 }). */
export const fill = (text, values) => text.replace(/\{(\w)\}/g, (_, key) => values[key]);

/** Does something once, when a part of the target is in view. */
export const once = (target, part, act) => new IntersectionObserver(([entry], watch) => {
  if (!entry.isIntersecting) return;
  watch.disconnect();
  act();
}, { threshold: part }).observe(target);
