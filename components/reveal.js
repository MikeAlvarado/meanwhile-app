// What a section holds comes up once, one thing after another, when the section is in view.
import { $$, still } from "./page.js";

const things = "h2, .say > :not(h2), .middle > :not(h2), .show > :not(template), .end .wrap > :not(h2)";
for (const section of $$(".band, .end")) {
  const inside = $$(things, section);
  inside.forEach((thing, n) => {
    thing.style.setProperty("--d", `${n * 90}ms`);
    // The lines of a heading come up by themselves.
    if (!thing.matches("h2")) thing.classList.add("rises");
  });
  const show = () => inside.forEach((thing) => thing.classList.add("is-seen"));
  if (still.matches) show();
  else new IntersectionObserver((entries, watch) => {
    if (!entries.some((entry) => entry.isIntersecting)) return;
    watch.disconnect();
    show();
  }, { threshold: [0.15, 0.3] }).observe(section);
}
