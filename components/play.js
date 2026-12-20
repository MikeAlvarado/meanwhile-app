// The app on the iPhone. Its three attributes say it all, and the styles move the pieces.
import { $, $$, once, still, words } from "./page.js";

const phone = $("#play-phone"), band = $("#play"), acts = words.play.acts;
const button = (act) => $(`[data-act=${act}]`), name = (act, text) => { $("span", button(act)).textContent = text; };
let touched = false;

const app = {
  focus(on = phone.dataset.focus !== "on") {
    phone.dataset.focus = band.dataset.focus = on ? "on" : "off";
    // The movement starts again from the beginning.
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

// The iPhone can be touched too. The buttons do the same for the keyboard and for a screen reader.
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
// The Focus turns on once by itself, so that nobody misses what it does.
if (!still.matches) once(phone, 0.6, () => setTimeout(() => { if (!touched) app.focus(true); }, 900));
