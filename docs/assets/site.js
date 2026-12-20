// The app on the iPhone, the shield to try, the dial, the hour that fills up and the colors. Nothing here is sent anywhere.
const words = JSON.parse(document.getElementById("words").textContent);
const still = matchMedia("(prefers-reduced-motion: reduce)");
const $ = (query, root = document) => root.querySelector(query), $$ = (query, root = document) => [...root.querySelectorAll(query)];

// ---------- The sky outside: the hour of the person who looks, and the moon of tonight.
const hourNow = new Date().getHours() + new Date().getMinutes() / 60;
$(".sc").dataset.sky = hourNow < 5.5 || hourNow >= 19 ? "night" : hourNow < 8 ? "dawn" : "day";
const cycle = (((Date.now() / 864e5 - 10962.76) / 29.530588) % 1 + 1) % 1, waxing = cycle < 0.5;
const points = (side) => Array.from({ length: 51 }, (_, i) => { const y = -1 + i / 25; return [50 + 50 * side * Math.sqrt(Math.max(0, 1 - y * y)), 50 + 50 * y]; });
const shade = points(waxing ? -1 : 1).concat(points(Math.cos(cycle * 2 * Math.PI) * (waxing ? 1 : -1)).reverse()).map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(" ");
$$(".moon").forEach((moon) => { moon.innerHTML = `<svg viewBox="0 0 100 100" aria-hidden="true"><polygon fill="currentColor" points="${shade}"/></svg>`; });

// ---------- The first screen follows the scroll. Most browsers do it by themselves, and this is for the others.
const scene = $(".scene"), numbers = $$(".many b", scene), sunny = $(".sunny .many"), alone = CSS.supports("animation-timeline: view()");
const stops = [[0, 1], [0.08, 1], [0.64, 7], [1, 7]];
let asked = false, days = 0;
const follow = () => {
  asked = false;
  const part = Math.min(0.9999, Math.max(0, scrollY / (scene.offsetHeight - innerHeight)));
  if (!alone) scene.style.setProperty("--p", part.toFixed(4));
  // The sea and the stars rest once the next band begins to come over them.
  scene.classList.toggle("late", part > 0.73);
  const i = stops.findIndex(([end]) => part < end), [[a, from], [b, to]] = [stops[i - 1], stops[i]];
  const now = still.matches ? 7 : Math.round(from + ((to - from) * (part - a)) / (b - a));
  if (now !== days) { days = now; numbers.forEach((number) => { number.textContent = now; }); sunny.lastElementChild.textContent = now === 1 ? sunny.dataset.one : sunny.dataset.row; }
};
addEventListener("scroll", () => { if (!asked && (scrollY < scene.offsetHeight || days < 7)) { asked = true; requestAnimationFrame(follow); } }, { passive: true });
follow();

// Safari on a phone paints its bars with the color of what touches them, and it only looks at strips that stay in
// place. So there is one at each end, with the color of the sky, of the land or of the band that is there.
const skies = [[0.045, "#FFD9C2"], [0.385, "#A9DCFF"], [9, "#0E1136"]], lands = $$(".stage .bn").map((band) => band.style.color);
// Other browsers on a phone have bars of their own, and there the strips would only be in the way.
const isSafari = CSS.supports("-webkit-touch-callout", "none") && !/CriOS|FxiOS|EdgiOS|OPiOS|OPT\/|GSA|DuckDuckGo/.test(navigator.userAgent);
const bars = isSafari ? { top: null, bottom: null } : {}, shades = {};
// Safari looks at a strip once, when it is new.
const strip = (side, color) => {
  if (shades[side] === color) return;
  shades[side] = color;
  const bar = document.createElement("div");
  bar.className = `bar ${side}`;
  bar.style.backgroundColor = color;
  document.body.append(bar);
  bars[side]?.remove();
  bars[side] = bar;
};
const ground = (one) => one.matches(".end") ? "#0E1136" : one.id === "play" ? (play.dataset.focus === "on" ? "#1F46F0" : "#F2F2F7") : one.matches(".hours") ? "#0E1136" : getComputedStyle(one).getPropertyValue("--s");
let due = false;
const paint = () => {
  due = false;
  const part = scrollY / (scene.offsetHeight - innerHeight), stack = bands.concat($(".end"));
  const under = (line) => stack.filter((one) => one.getBoundingClientRect().top <= line).pop();
  const high = under(4), low = under(innerHeight - 4), grown = Math.min(1, Math.max(0, (part - 0.08) / 0.54));
  const row = Math.floor((100 - (79 - 10 * grown)) / (6 - 1.4 * grown));
  const colors = [high ? ground(high) : skies.find(([end]) => part < end)[1], low ? ground(low) : lands[Math.min(6, Math.max(0, row - 1))]];
  document.body.style.setProperty("--tint", colors[0]);
  if ("top" in bars) {
    strip("top", colors[0]);
    strip("bottom", colors[1]);
    $("meta[name=theme-color]").content = colors[0];
  }
};
const repaint = () => { if (!due) { due = true; setTimeout(() => requestAnimationFrame(paint), 90); } };
addEventListener("scroll", repaint, { passive: true });
repaint();

// A band that is taller than the screen waits with its end in sight while the next one slides over it.
const bands = $$(".band"), probe = document.createElement("div");
// A band stays at the top while the next one covers it. Only one that is taller than the screen goes up first, as
// much as it needs to show its end. Its last round corner does not count: it is always under the next band.
probe.style.cssText = "position:absolute;height:var(--full);width:0;visibility:hidden";
document.body.append(probe);
const place = () => { const height = probe.offsetHeight + parseFloat(getComputedStyle(bands[0]).borderTopLeftRadius); bands.forEach((band) => band.style.setProperty("--top", `${Math.min(0, Math.round(height - band.offsetHeight))}px`)); };
if ("ResizeObserver" in window) { const size = new ResizeObserver(place); bands.forEach((band) => size.observe(band)); size.observe(probe); } else place();
// Some browsers on a phone do not say how much their bars take. They show it when the bars get small, which is while
// the first screen is still there, so the bands below can take the right height before anybody sees them.
let wide = 0, tall = 0, short = 0;
const measure = () => {
  if (!matchMedia("(hover: none)").matches || (wide && scrollY > scene.offsetHeight - innerHeight * 2.2) || (window.visualViewport?.scale ?? 1) > 1.01) return;
  const root = document.documentElement, size = (unit) => { probe.style.height = unit; const height = probe.offsetHeight; probe.style.height = "var(--full)"; return height; };
  if (wide !== innerWidth) { wide = innerWidth; tall = size("100lvh"); short = size("100svh"); }
  const high = Math.max(tall, innerHeight), low = Math.min(short, innerHeight);
  if (high === tall && low === short) return;
  [tall, short] = [high, low];
  root.style.setProperty("--full", `${high}px`);
  root.style.setProperty("--safe", `${low}px`);
};
addEventListener("resize", measure, { passive: true });
measure();

// ---------- The app. Its three attributes say it all, and the styles move the pieces.
const live = $("#live"), play = $("#play"), acts = Object.fromEntries($$("[data-act]").map((button) => [button.dataset.act, button]));
const say = (button, text) => { $("span", button).textContent = text; };
let touched = false;
const app = {
  focus(on = live.dataset.focus !== "on") {
    live.dataset.focus = play.dataset.focus = on ? "on" : "off";
    live.classList.remove("swell"); void live.offsetWidth; live.classList.add("swell");
    acts.focus.setAttribute("aria-pressed", on);
    say(acts.focus, on ? words.acts.focusOff : words.acts.focus);
    repaint();
  },
  open(yes = live.dataset.open !== "yes") {
    if (yes) app.face("today");
    live.dataset.open = yes ? "yes" : "no";
    say(acts.sun, yes ? words.acts.close : words.acts.sun);
  },
  face(name = live.dataset.face === "today" ? "profiles" : "today") {
    if (name === "profiles" && live.dataset.open === "yes") app.open(false);
    live.dataset.face = name;
    say(acts.face, name === "today" ? words.acts.profiles : words.acts.today);
  },
};
acts.focus.onclick = () => { touched = true; app.focus(); };
acts.sun.onclick = () => { touched = true; app.open(); };
acts.face.onclick = () => { touched = true; app.face(); };
live.addEventListener("click", (event) => {
  touched = true;
  if (event.target.closest(".psun")) app.open(true);
  else if (event.target.closest(".x")) app.open(false);
  else if (event.target.closest(".btn")) app.focus(false);
  else if (event.target.closest(".tabs")) {
    const tab = [...$$(".tabs span", live)].indexOf(event.target.closest("span"));
    if (tab === 0) app.face("today"); else if (tab === 1) app.face("profiles");
  }
});
// The Focus turns on once by itself, so that nobody misses what it does.
if (!still.matches) new IntersectionObserver(([entry], watch) => {
  if (!entry.isIntersecting) return;
  watch.disconnect();
  setTimeout(() => { if (!touched) app.focus(true); }, 900);
}, { threshold: 0.6 }).observe(live);

// ---------- The shield to try.
const demo = $("#demo"), step = $(".step");
const glass = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M5 2h14v2.4h-1.3c0 4-2 6-4.2 7.6 2.2 1.6 4.2 3.6 4.2 7.6H19V22H5v-2.4h1.3c0-4 2-6 4.2-7.6-2.2-1.6-4.2-3.6-4.2-7.6H5z"/></svg>';
const shore = $(".shore").innerHTML;
const fill = (text, values) => text.replace(/\{(\w)\}/g, (_, key) => values[key]);
let used = 3, name = words.app[0], timer;

function show(html, what, focus) {
  clearTimeout(timer);
  demo.innerHTML = html;
  step.textContent = words.steps[what];
  if (focus) $("button", demo)?.focus({ preventScroll: true });
}
const icon = (title, kind = "big-app") => `<svg class="${kind}" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-${title.toLowerCase()}"/></svg>`;
function home(what = "home", focus = true) {
  const tray = words.app.map((title) => `<button type="button" data-app="${title}">${icon(title)}${title}</button>`).join("");
  show(`<div class="s home">${shore}<div class="tray">${tray}</div></div>`, what, focus);
}
function shield(title, text, first, second, what) {
  const small = second ? `<button type="button" data-do="${second[0]}">${second[1]}</button>` : "";
  show(`<div class="s shield">${glass}<b>${title}</b><span>${text}</span><div class="bt"><button type="button" class="big" data-do="${first[0]}">${first[1]}</button>${small}</div></div>`, what, true);
}
const ask = () => used >= 6
  ? shield(words.up, words.upP, ["reset", words.ok], null, "up")
  : shield(fill(words.use, { n: used + 1 }), fill(words.opened, { k: used, m: used > 3 ? words.now : words.before }), ["leave", words.notNow], ["sure", words.want], "ask");
const actions = {
  leave: () => home("left"),
  sure: () => shield(words.one, fill(words.cost, { l: 20 - used - 1 }), ["open", words.go], ["leave", words.notNow], "sure"),
  open() {
    used += 1;
    show(`<div class="s inside">${icon(name)}<b style="font-size:1.4rem;margin:1rem 0 .4rem">${fill(words.isOpen, { a: name })}</b><span>${words.mins}</span><div class="bar"><i></i></div></div>`, "open");
    timer = setTimeout(ask, 4600);
  },
  reset() { used = 3; home("home"); },
};
demo.addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  if (button.dataset.app) { name = button.dataset.app; ask(); } else actions[button.dataset.do]();
});
home("home", false);

// ---------- The dial: 24 hours, two locks, steps of five minutes.
const dial = $("#dial"), face = $("svg", dial), turn = (minute) => (minute / 720) * Math.PI;
const spot = (minute, r = 139) => [165 + r * Math.sin(turn(minute)), 165 - r * Math.cos(turn(minute))];
const clock = new Intl.DateTimeFormat(words.lang, { hour: "numeric", minute: "2-digit" });
const time = (minute) => clock.format(new Date(2026, 0, 1, 0, minute));
const hours = { from: 22 * 60, to: 8 * 60 };
let drawn = false;
function draw() {
  drawn = false;
  const length = (hours.to - hours.from + 1440) % 1440, text = words.dial;
  const arc = $(".arc", dial);
  arc.style.strokeDasharray = `${length} 1440`;
  arc.style.rotate = `${hours.from / 4 - 90}deg`;
  let lines = "";
  for (let at = 45; at <= length - 45; at += 10) { const [a, b] = spot(hours.from + at, 130), [c, d] = spot(hours.from + at, 148); lines += `M${a.toFixed(1)},${b.toFixed(1)}L${c.toFixed(1)},${d.toFixed(1)}`; }
  $(".stripes", dial).setAttribute("d", lines);
  for (const end of ["from", "to"]) {
    const knob = document.getElementById(end), [x, y] = spot(hours[end]);
    knob.setAttribute("transform", `translate(${x.toFixed(1)} ${y.toFixed(1)})`);
    knob.setAttribute("aria-valuenow", hours[end]);
    knob.setAttribute("aria-valuetext", time(hours[end]));
  }
  $("#a").textContent = time(hours.from);
  $("#b").textContent = time(hours.to);
  $("#len").textContent = [length >= 60 && fill(text.h, { h: Math.floor(length / 60) }), length % 60 && fill(text.m, { m: length % 60 })].filter(Boolean).join(" ");
  $("#sen").textContent = fill(hours.from > hours.to ? text.over : text.same, { a: time(hours.from), b: time(hours.to) });
}
function move(end, minute) {
  const next = (Math.round(minute / 5) * 5 + 1440) % 1440, other = end === "from" ? hours.to : hours.from;
  const length = end === "from" ? (other - next + 1440) % 1440 : (next - other + 1440) % 1440;
  if (length < 15 || next === hours[end]) return;
  hours[end] = next;
  if (!drawn) { drawn = true; requestAnimationFrame(draw); }
}
for (const end of ["from", "to"]) {
  const knob = document.getElementById(end);
  knob.addEventListener("pointerdown", (event) => { knob.setPointerCapture(event.pointerId); event.preventDefault(); knob.focus({ preventScroll: true }); });
  // Only the locks hold the page still under a finger.
  knob.addEventListener("touchstart", (event) => event.preventDefault(), { passive: false });
  knob.addEventListener("pointermove", (event) => {
    if (!knob.hasPointerCapture(event.pointerId)) return;
    const box = face.getBoundingClientRect();
    move(end, (Math.atan2(event.clientX - box.left - box.width / 2, box.top + box.height / 2 - event.clientY) / Math.PI) * 720 + 1440);
  });
  knob.addEventListener("keydown", (event) => {
    const way = { ArrowRight: 15, ArrowUp: 15, ArrowLeft: -15, ArrowDown: -15 }[event.key];
    if (way) { event.preventDefault(); move(end, hours[end] + way + 1440); }
  });
}
draw();

// ---------- Six opens of ten minutes fill the hour as the band comes into view.
const hour = $(".hour"), count = $(".count b");
new IntersectionObserver(([entry], watch) => {
  if (!entry.isIntersecting) return;
  watch.disconnect();
  [...hour.children].forEach((dot, i) => setTimeout(() => {
    dot.classList.add("on");
    count.textContent = (i + 1) * 10;
  }, still.matches ? 0 : 500 + i * 420));
}, { threshold: 0.7 }).observe(hour);

// The headline names the apps one after another. A screen reader hears only the first sentence.
const title = $("h1"), line = title.firstElementChild, first = line.innerHTML;
const turns = JSON.parse(title.dataset.names).map((app) => `${app}<br>${title.dataset.waits}`).concat(first);
let at = 0;
if (!still.matches) setInterval(() => {
  if (document.hidden || scrollY > innerHeight) return;
  line.classList.add("out");
  setTimeout(() => { line.innerHTML = turns[at++ % turns.length]; line.classList.remove("out"); }, 320);
}, 2600);

// ---------- What a band holds comes up once, one thing after another, when the band is in view.
const plain = $$(".band .say > p, .acts, .band.day p, .hour, .priv p, .rest p, .rest .week, .end .pill, .end ul, .end small, .band .phone, .dial, .cal");
plain.forEach((target) => target.classList.add("up-in"));
const targets = plain.concat($$(".band h2, .end h2"));
if (still.matches || !("IntersectionObserver" in window)) targets.forEach((target) => target.classList.add("seen"));
else {
  const watch = new IntersectionObserver((entries) => {
    entries.filter((entry) => entry.isIntersecting).forEach((entry) => {
      watch.unobserve(entry.target);
      $$("*", entry.target).filter((one) => targets.includes(one)).forEach((target, i) => {
        target.style.setProperty("--d", `${i * 90}ms`);
        target.classList.add("seen");
      });
    });
  }, { threshold: 0.3 });
  new Set(targets.map((target) => target.closest(".band, .end"))).forEach((part) => watch.observe(part));
}

// What is far from the screen or covered by the next band stands still, and is not drawn.
if ("IntersectionObserver" in window) {
  const rest = new IntersectionObserver((entries) => entries.forEach((entry) => entry.target.classList.toggle("far", !entry.isIntersecting)), { rootMargin: "40% 0px" });
  $$("main > section, footer").forEach((part) => rest.observe(part));
  const parts = [scene].concat(bands, $(".end"));
  const cover = new IntersectionObserver((entries) => entries.forEach((entry) => {
    const before = parts[parts.indexOf(entry.target) - 1];
    before.classList.toggle("covered", entry.isIntersecting || entry.boundingClientRect.top < 0);
  }), { rootMargin: "0px 0px -99.9% 0px" });
  parts.slice(1).forEach((part) => cover.observe(part));
}
