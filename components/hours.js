// The dial: 24 hours, two locks, steps of five minutes with the finger and of fifteen with the keyboard.
import { $, $$, fill, words } from "./page.js";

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

/** Moves one end, unless the block would be shorter than fifteen minutes. */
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
  // Only the locks hold the page still under a finger.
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
