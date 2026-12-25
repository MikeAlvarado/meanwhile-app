// The iPhone to try. Each screen is in the page already, and here it only gets its words.
import { $, $$, fill, words } from "./page.js";

const phone = $("#ask-phone"), step = $(".ask-step"), text = words.ask;
const home = $(".ask-home", phone), TEN_MINUTES = 8000, MOST = 6;
let used = 3, name = text.apps[0], timers = [];

/** Puts a screen on the iPhone and says what it is. The focus goes with it, so the keyboard never gets lost. */
function show(screen, what) {
  timers.forEach(clearTimeout);
  timers = [];
  phone.replaceChildren(screen);
  step.textContent = text.steps[what];
  ($("button", screen) ?? phone).focus({ preventScroll: true });
}
const copy = (id) => $(id).content.firstElementChild.cloneNode(true);

/** The question of a blocked app. The first button is the easy one. */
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

/** The app is open for its ten minutes, which are a few seconds here. Then it closes, and the iPhone is back at home. */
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
