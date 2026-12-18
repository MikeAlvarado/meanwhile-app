// The iPhone to try, the hour that fills up and the colors. Nothing here is sent anywhere.
const words = JSON.parse(document.getElementById("words").textContent);
const still = matchMedia("(prefers-reduced-motion: reduce)");
const demo = document.getElementById("demo"), step = document.querySelector(".step");
const glass = '<svg class="g" viewBox="0 0 24 30" aria-hidden="true"><path fill="currentColor" d="M2 0h20v3h-1.6c0 6-3 9-6.2 12 3.200 3 6.200 6 6.200 12H22v3H2v-3h1.600c0-6 3-9 6.200-12C6.600 12 3.600 9 3.600 3H2z"/></svg>';
const colors = ["#17161B", "#D6336C", "#4E5C70"];
const fill = (text, values) => text.replace(/\{(\w)\}/g, (_, key) => values[key]);
let used = 3, app = words.app[0], timer;

function show(html, say, focus) {
  clearTimeout(timer);
  demo.innerHTML = html;
  step.textContent = words.steps[say];
  if (focus) demo.querySelector("button")?.focus({ preventScroll: true });
}

function home(say = "home", focus = true) {
  const apps = words.app.map((name, i) => `<button type="button" data-app="${name}"><span class="ic" style="background:${colors[i]}" aria-hidden="true">${name[0]}</span>${name}</button>`).join("");
  show(`<div class="s home"><div class="apps">${apps}</div></div>`, say, focus);
}

function shield(title, text, first, second, say) {
  const small = second ? `<button type="button" data-do="${second[0]}">${second[1]}</button>` : "";
  show(`<div class="s shield">${glass}<b>${title}</b><span>${text}</span><div class="bt"><button type="button" class="big" data-do="${first[0]}">${first[1]}</button>${small}</div></div>`, say, true);
}

const ask = () => used >= 6
  ? shield(words.up, words.upP, ["reset", words.ok], null, "up")
  : shield(fill(words.use, { n: used + 1 }), fill(words.opened, { k: used, m: used > 3 ? words.now : words.before }), ["leave", words.notNow], ["sure", words.want], "ask");

const actions = {
  leave: () => home("left"),
  sure: () => shield(words.one, fill(words.cost, { l: 20 - used - 1 }), ["open", words.go], ["leave", words.notNow], "sure"),
  open() {
    used += 1;
    show(`<div class="s app"><span class="ic" style="background:${colors[words.app.indexOf(app)]}" aria-hidden="true">${app[0]}</span><b style="font-size:1.4rem;margin:1rem 0 .4rem">${fill(words.isOpen, { a: app })}</b><span>${words.mins}</span><div class="bar"><i></i></div></div>`, "open");
    timer = setTimeout(ask, 4600);
  },
  reset() { used = 3; home("home"); },
};

demo.addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  if (button.dataset.app) { app = button.dataset.app; ask(); } else actions[button.dataset.do]();
});
home("home", false);

// Six opens of ten minutes fill the hour as the band comes into view.
const hour = document.querySelector(".hour"), count = document.querySelector(".count b");
new IntersectionObserver(([entry], watch) => {
  if (!entry.isIntersecting) return;
  watch.disconnect();
  [...hour.children].forEach((dot, i) => setTimeout(() => {
    dot.classList.add("on");
    count.textContent = (i + 1) * 10;
  }, still.matches ? 0 : 500 + i * 420));
}, { threshold: 0.7 }).observe(hour);

// The headline names the apps one after another. A screen reader hears only the first sentence.
const title = document.querySelector("h1"), line = title.firstElementChild, first = line.innerHTML;
const turns = JSON.parse(title.dataset.names).map((name) => `${name}<br>${title.dataset.waits}`).concat(first);
let turn = 0;
if (!still.matches) setInterval(() => {
  if (document.hidden) return;
  line.classList.add("out");
  setTimeout(() => { line.innerHTML = turns[turn++ % turns.length]; line.classList.remove("out"); }, 320);
}, 2600);

const band = document.getElementById("color"), now = band.querySelector(".now b");
band.querySelector(".sw").addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  band.querySelectorAll(".sw button").forEach((other) => other.setAttribute("aria-pressed", other === button));
  band.style.setProperty("--s", button.style.getPropertyValue("--c"));
  band.style.setProperty("--i", button.style.getPropertyValue("--k"));
  now.textContent = button.dataset.n;
});

// What comes into view comes up, once. Things that arrive together follow one another.
const targets = document.querySelectorAll("main h2, .end h2, .band p, .hour, .sw, .all, .phone, .end .pill, .end ul, .end small");
if (still.matches || !("IntersectionObserver" in window)) targets.forEach((target) => target.classList.add("seen"));
else {
  const watch = new IntersectionObserver((entries) => {
    entries.filter((entry) => entry.isIntersecting).forEach((entry, i) => {
      entry.target.style.setProperty("--d", `${i * 90}ms`);
      entry.target.classList.add("seen");
      watch.unobserve(entry.target);
    });
  }, { rootMargin: "0px 0px -10% 0px", threshold: 0.15 });
  targets.forEach((target) => watch.observe(target));
}

// What is far from the screen stands still. A phone then only moves the waves a person can see.
if ("IntersectionObserver" in window) {
  const rest = new IntersectionObserver((entries) => entries.forEach((entry) => entry.target.classList.toggle("far", !entry.isIntersecting)), { rootMargin: "60% 0px" });
  document.querySelectorAll("main > section, footer").forEach((part) => rest.observe(part));
}
