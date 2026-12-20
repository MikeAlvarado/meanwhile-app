const $ = (query, root = document) => root.querySelector(query);
const $$ = (query, root = document) => [...root.querySelectorAll(query)];
const words = JSON.parse($("#words").textContent);
const still = matchMedia("(prefers-reduced-motion: reduce)");
const paused = () => "paused" in document.documentElement.dataset;
const fill = (text, values) => text.replace(/\{(\w)\}/g, (_, key) => values[key]);
const once = (target, part, act) => new IntersectionObserver(([entry], watch) => {
if (!entry.isIntersecting) return;
watch.disconnect();
act();
}, { threshold: part }).observe(target);
{
const buttons = $$("[data-motion]"), root = document.documentElement;
buttons.forEach((button) => button.addEventListener("click", () => {
const paused = root.toggleAttribute("data-paused");
buttons.forEach((one) => one.setAttribute("aria-label", paused ? words.page.resume : words.page.pause));
}));
}
{
const things = "h2, .say > :not(h2), .middle > :not(h2), .show > :not(template), .end .wrap > :not(h2)";
for (const section of $$(".band, .end")) {
const inside = $$(things, section);
inside.forEach((thing, n) => {
thing.style.setProperty("--d", `${n * 90}ms`);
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
}
{
const now = new Date(), hour = now.getHours() + now.getMinutes() / 60;
const screen = $(".play-phone .screen");
if (screen) screen.dataset.sky = hour < 5.5 || hour >= 19 ? "night" : hour < 8 ? "dawn" : "day";
const month = (((now / 864e5 - 10962.76) / 29.530588) % 1 + 1) % 1, growing = month < 0.5;
const edge = (side) => Array.from({ length: 51 }, (_, n) => {
const y = n / 25 - 1;
return [50 + 50 * side * Math.sqrt(Math.max(0, 1 - y * y)), 50 + 50 * y];
});
const limit = Math.cos(month * 2 * Math.PI) * (growing ? 1 : -1);
const shadow = [...edge(growing ? -1 : 1), ...edge(limit).reverse()].map((point) => point.map((n) => n.toFixed(1)).join()).join(" ");
$$(".moon").forEach((moon) => { moon.innerHTML = `<svg viewBox="0 0 100 100" aria-hidden="true"><polygon fill="currentColor" points="${shadow}"/></svg>`; });
}
{
const band = $("#colors"), name = $(".colors-now .display"), buttons = band ? $$(".swatches button", band) : [];
buttons.forEach((button) => button.addEventListener("click", () => {
buttons.forEach((one) => one.setAttribute("aria-pressed", one === button));
band.style.setProperty("--back", button.style.getPropertyValue("--c"));
band.style.setProperty("--ink", button.style.getPropertyValue("--k"));
name.textContent = button.textContent;
}));
}
