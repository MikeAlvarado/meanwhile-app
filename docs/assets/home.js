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
const scene = $(".scene"), stage = $(".stage"), numbers = $$(".orb-number"), name = $(".orb-sun .orb-name"), alone = CSS.supports("animation-timeline: view()");
const stops = [[0, 1], [0.08, 1], [0.64, 7], [1, 7]];
let asked = false, days = 0;
function follow() {
asked = false;
const part = Math.min(0.9999, Math.max(0, scrollY / (scene.offsetHeight - stage.offsetHeight)));
if (!alone) scene.style.setProperty("--p", part.toFixed(4));
scene.classList.toggle("is-late", part > 0.73);
const next = stops.findIndex(([end]) => part < end), [[a, from], [b, to]] = [stops[next - 1], stops[next]];
const now = still.matches ? 7 : Math.round(from + ((to - from) * (part - a)) / (b - a));
if (now === days) return;
days = now;
numbers.forEach((number) => { number.textContent = now; });
name.textContent = now === 1 ? words.scene.day : words.scene.days;
}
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
const fits = Math.min(normal, (low - wave - free - rem) / 0.614), d = fits >= 9.5 * rem ? fits : normal;
const rest = Math.max(S * 0.57, cap + 1.5 * rem + d / 2);
let start = Math.max(rest + S * 0.14, free + rem + d / 2), land = Math.max(S * 0.79, start + 0.114 * d + wave);
if (fits < 9.5 * rem) { land = Math.max(Math.min(S * 0.79, low), free + wave); start = land + 2 * rem + d / 2; }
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
}
{
const scene = $(".scene"), bands = $$(".band"), end = $(".end"), root = document.documentElement;
const probe = document.createElement("div");
probe.style.cssText = "position:absolute;height:var(--full);width:0;visibility:hidden";
document.body.append(probe);
const size = new ResizeObserver(() => {
const height = probe.offsetHeight + parseFloat(getComputedStyle(bands[0]).borderTopLeftRadius);
bands.forEach((band) => band.style.setProperty("--top", `${Math.min(0, Math.round(height - band.offsetHeight))}px`));
});
[probe, ...bands].forEach((one) => size.observe(one));
function measure() {
if (!matchMedia("(hover: none)").matches || (window.visualViewport?.scale ?? 1) > 1.01) return;
const read = (height) => { probe.style.height = height; return probe.offsetHeight; };
root.style.removeProperty("--safe");
const full = read("var(--full)"), safe = read("var(--safe)"), seen = window.visualViewport?.height ?? innerHeight;
probe.style.height = "var(--full)";
smallest = width === innerWidth ? Math.min(smallest, safe, seen) : Math.min(safe, seen);
width = innerWidth;
if (smallest < safe && smallest > full * 0.8) root.style.setProperty("--safe", `${Math.round(smallest)}px`);
}
let width = 0, smallest = Infinity;
addEventListener("resize", measure, { passive: true });
measure();
const parts = [scene, ...bands, end];
const far = new IntersectionObserver((entries) => entries.forEach(({ target, isIntersecting }) => target.classList.toggle("is-far", !isIntersecting)), { rootMargin: "40% 0px" });
const cover = new IntersectionObserver((entries) => entries.forEach((entry) => {
parts[parts.indexOf(entry.target) - 1].classList.toggle("is-covered", entry.isIntersecting || entry.boundingClientRect.top < 0);
}), { rootMargin: "0px 0px -99.9% 0px" });
parts.forEach((part) => far.observe(part));
parts.slice(1).forEach((part) => cover.observe(part));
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
}
{
const scene = $(".scene"), stage = $(".stage"), play = $(".play"), sections = $$(".band, .end"), meta = $("meta[name=theme-color]");
const land = $$(".stage .layer").map((layer) => layer.style.color);
const sky = [[0.045, "#FFD9C2"], [0.385, "#A9DCFF"], [Infinity, "#0E1136"]];
const isSafari = CSS.supports("-webkit-touch-callout", "none") && !/CriOS|FxiOS|EdgiOS|OPiOS|OPT\/|GSA|DuckDuckGo/.test(navigator.userAgent);
const strips = {};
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
}
{
const phone = $("#play-phone"), band = $("#play"), acts = words.play.acts;
const button = (act) => $(`[data-act=${act}]`), name = (act, text) => { $("span", button(act)).textContent = text; };
let touched = false;
const app = {
focus(on = phone.dataset.focus !== "on") {
phone.dataset.focus = band.dataset.focus = on ? "on" : "off";
phone.classList.remove("is-swelling");
void phone.offsetWidth;
phone.classList.add("is-swelling");
name("focus", on ? acts.focusOff : acts.focus);
},
sun(open = phone.dataset.open !== "yes") {
if (open) app.face("today");
phone.dataset.open = open ? "yes" : "no";
name("sun", open ? acts.close : acts.sun);
},
face(face = phone.dataset.face === "today" ? "profiles" : "today") {
if (face === "profiles") app.sun(false);
phone.dataset.face = face;
name("face", face === "today" ? acts.profiles : acts.today);
},
};
for (const act of Object.keys(app)) button(act).addEventListener("click", () => { touched = true; app[act](); });
phone.addEventListener("click", ({ target }) => {
touched = true;
if (target.closest(".phone-sun")) app.sun(true);
else if (target.closest(".phone-close")) app.sun(false);
else if (target.closest(".phone-action")) app.focus(false);
else if (target.closest(".phone-tab")) {
const tab = $$(".phone-tab", phone).indexOf(target.closest(".phone-tab"));
if (tab < 2) app.face(["today", "profiles"][tab]);
}
});
if (!still.matches) once(phone, 0.6, () => setTimeout(() => { if (!touched) app.focus(true); }, 900));
}
{
const row = $(".ways-row");
if (row) new ResizeObserver(() => { row.scrollWidth > row.clientWidth + 1 ? row.setAttribute("tabindex", "0") : row.removeAttribute("tabindex"); }).observe(row);
}
{
const phone = $("#ask-phone"), step = $(".ask-step"), text = words.ask;
const home = $(".ask-home", phone), TEN_MINUTES = 8000, MOST = 6;
let used = 3, name = text.apps[0], timers = [];
function show(screen, what) {
timers.forEach(clearTimeout);
timers = [];
phone.replaceChildren(screen);
step.textContent = text.steps[what];
($("button", screen) ?? phone).focus({ preventScroll: true });
}
const copy = (id) => $(id).content.firstElementChild.cloneNode(true);
function shield(title, words, buttons, what) {
const screen = copy("#ask-shield");
$(".ask-title", screen).textContent = title;
$(".ask-text", screen).textContent = words;
$$("button", screen).forEach((button, n) => {
if (!buttons[n]) return button.remove();
button.textContent = buttons[n][0];
button.addEventListener("click", buttons[n][1]);
});
show(screen, what);
}
const leave = () => show(home, "left");
function ask() {
if (used >= MOST) return shield(text.up, text.upText, [[text.ok, () => { used = 3; show(home, "home"); }]], "up");
const last = used > 3 ? text.now : text.before;
shield(fill(text.use, { n: 20 - used }), fill(text.opened, { k: used, m: last }), [[text.notNow, leave], [text.want, sure]], "ask");
}
function sure() {
shield(fill(text.one, { n: 20 - used }), fill(text.cost, { l: 20 - used - 1 }), [[text.notNow, leave], [text.go, open]], "sure");
}
function open() {
used += 1;
const screen = copy("#ask-app"), minutes = $(".ask-minutes", screen), out = $("button", screen);
$("use", screen).setAttribute("href", `#i-${name.toLowerCase()}`);
$(".ask-title", screen).textContent = fill(text.isOpen, { a: name });
out.textContent = fill(text.leave, { a: name });
out.addEventListener("click", () => show(home, "out"));
screen.style.setProperty("--ten", `${TEN_MINUTES}ms`);
show(screen, "open");
for (let left = 10; left >= 0; left--) timers.push(setTimeout(() => { minutes.textContent = fill(text.left, { m: left }); }, (TEN_MINUTES / 10) * (10 - left)));
timers.push(setTimeout(() => (used >= MOST ? ask() : show(home, "over")), TEN_MINUTES + 400));
}
$$("button", home).forEach((button) => button.addEventListener("click", () => { name = button.dataset.app; ask(); }));
}
{
const dial = $("#dial"), face = $(".dial-face", dial), text = words.hours, DAY = 1440;
const clock = new Intl.DateTimeFormat(words.locale, { hour: "numeric", minute: "2-digit" }), time = (minute) => clock.format(new Date(2026, 0, 1, 0, minute));
const hours = { from: 22 * 60, to: 8 * 60 }, locks = Object.fromEntries($$(".lock", dial).map((lock) => [lock.dataset.end, lock]));
const length = ({ from, to }) => (to - from + DAY) % DAY;
let asked = false;
const at = (minute, radius) => {
const turn = (minute / 720) * Math.PI;
return [165 + radius * Math.sin(turn), 165 - radius * Math.cos(turn)].map((n) => n.toFixed(1));
};
function draw() {
asked = false;
const long = length(hours), arc = $(".dial-arc", dial), stripes = [];
arc.style.strokeDasharray = `${long} ${DAY}`;
arc.style.rotate = `${hours.from / 4 - 90}deg`;
for (let minute = 45; minute <= long - 45; minute += 10) stripes.push(`M${at(hours.from + minute, 130)}L${at(hours.from + minute, 148)}`);
$(".dial-stripes", dial).setAttribute("d", stripes.join(""));
for (const [end, lock] of Object.entries(locks)) {
lock.setAttribute("transform", `translate(${at(hours[end], 139).join(" ")})`);
lock.setAttribute("aria-valuenow", hours[end]);
lock.setAttribute("aria-valuetext", time(hours[end]));
$(`[data-hour=${end}]`, dial).textContent = time(hours[end]);
}
const h = Math.floor(long / 60), m = long % 60;
$(".dial-length", dial).textContent = [h && fill(text.h, { h }), m && fill(text.m, { m })].filter(Boolean).join(" ");
$(".dial-sentence", dial).textContent = fill(hours.from > hours.to ? text.over : text.same, { a: time(hours.from), b: time(hours.to) });
}
function move(end, minute) {
const next = { ...hours, [end]: (Math.round(minute / 5) * 5 + DAY) % DAY };
if (length(next) < 15 || next[end] === hours[end]) return;
Object.assign(hours, next);
if (!asked) requestAnimationFrame(draw);
asked = true;
}
const keys = { ArrowRight: 15, ArrowUp: 15, ArrowLeft: -15, ArrowDown: -15, PageUp: 60, PageDown: -60 };
for (const [end, lock] of Object.entries(locks)) {
lock.addEventListener("pointerdown", (event) => {
lock.setPointerCapture(event.pointerId);
event.preventDefault();
lock.focus({ preventScroll: true });
});
lock.addEventListener("touchstart", (event) => event.preventDefault(), { passive: false });
lock.addEventListener("pointermove", (event) => {
if (!lock.hasPointerCapture(event.pointerId)) return;
const box = face.getBoundingClientRect(), x = event.clientX - box.left - box.width / 2, y = box.top + box.height / 2 - event.clientY;
move(end, (Math.atan2(x, y) / Math.PI) * 720 + DAY);
});
lock.addEventListener("keydown", (event) => {
if (!keys[event.key]) return;
event.preventDefault();
move(end, hours[end] + keys[event.key] + DAY);
});
}
draw();
}
{
const dots = $(".hour-dots"), minutes = $(".hour-minutes");
const set = (count) => {
$$("span", dots).forEach((dot, n) => dot.classList.toggle("is-full", n < count));
minutes.textContent = count * 10;
};
set(still.matches ? 6 : 0);
if (!still.matches) once(dots, 0.7, () => { for (let n = 1; n <= 6; n++) setTimeout(() => set(n), 80 + n * 420); });
}
