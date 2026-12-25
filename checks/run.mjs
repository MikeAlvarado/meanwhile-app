// Uses the website as people do and says what does not work. Usage: node checks/run.mjs
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join, normalize } from "node:path";
import { chrome, sleep } from "./chrome.mjs";

const DOCS = join(import.meta.dirname, "../docs"), TYPES = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".png": "image/png", ".woff2": "font/woff2" };
const server = createServer(async (request, response) => {
  const path = normalize(new URL(request.url, "http://x").pathname), file = join(DOCS, path.endsWith("/") ? `${path}index.html` : path);
  try { response.setHeader("Content-Type", TYPES[extname(file)] ?? "text/plain"); response.end(await readFile(file)); } catch { response.statusCode = 404; response.end(); }
});
await new Promise((done) => server.listen(0, "127.0.0.1", done));
const SITE = `http://127.0.0.1:${server.address().port}`;

// The third number is how high a phone is with the small bars of the browser, and the fourth with the large ones.
const PHONES = [[320, 568], [375, 600], [402, 682, 758, 682], [402, 758, 758, 682], [440, 860]], OTHERS = [[640, 360], [844, 390], [768, 1024], [1024, 768], [1280, 720], [1920, 1080]];
const STARTS = "(scrollTo({ top: 0, behavior: 'instant' }), [...document.querySelectorAll('.band, .end')].map((one) => one.getBoundingClientRect().top + scrollY))";
const jump = (page, top) => page.js(`scrollTo({ top: ${top}, behavior: 'instant' })`);
const fail = [], say = (name, problems) => { console.log(problems.length ? "FAIL" : "ok  ", name, problems.length ? `\n       ${problems.join("\n       ")}` : ""); fail.push(...problems); };

/** Every section is as tall as the screen, and everything in it fits. While the next one comes over it, its heading stays whole. */
const sections = (sizes) => async (page) => {
  for (const [width, height, full = height, safe = height] of sizes) {
    await page.open(`${SITE}/es/`, width, height);
    await page.js(`document.head.append(Object.assign(document.createElement('style'), { textContent: ':root { --full: ${full}px !important; --safe: ${safe}px !important }' }))`);
    await sleep(500);
    const starts = await page.js(STARTS), problems = [];
    for (let n = 0; n < starts.length; n++) {
      await jump(page, starts[n]);
      await sleep(width < 500 ? 1100 : 900);
      const [name, pitch, above, below, side, hidden] = await page.js(`(() => {
        const one = [...document.querySelectorAll('.band, .end')][${n}], box = one.getBoundingClientRect(), round = one.matches('.end') ? 0 : parseFloat(getComputedStyle(one).borderTopLeftRadius);
        const inside = [...one.querySelectorAll('.wrap > *, .say > *, .show > *, .dial > *')].filter((thing) => thing.getClientRects().length && !thing.matches('.say, .show')).map((thing) => thing.getBoundingClientRect());
        return [one.id || 'end', box.height - round, Math.min(...inside.map((b) => b.top)) - box.top, box.bottom - round - Math.max(...inside.map((b) => b.bottom)), Math.max(...inside.map((b) => Math.max(b.right - innerWidth, -b.left))), one.querySelectorAll('.rises:not(.is-seen), h2:not(.is-seen)').length];
      })()`);
      if (Math.abs(pitch - full) > 8 && height >= 560 && name !== "end") problems.push(`${name} is ${Math.round(pitch)} tall`);
      if (name !== "setup" && name !== "end" && below < full - height) problems.push(`${name} has its end under the bars of the browser`);
      if (above < 8 || side > 0 || (below < 0 && name !== "setup")) problems.push(`${name} does not fit: ${[above, below, side].map(Math.round)}`);
      if (hidden) problems.push(`${name} keeps ${hidden} things hidden`);
      if (n + 1 === starts.length) continue;
      const tops = [];
      for (const part of [0, 0.3, 0.8]) { await jump(page, starts[n] + part * full); await sleep(60); tops.push(await page.js(`document.querySelectorAll('.band h2')[${n}].getBoundingClientRect().top`)); }
      if (height >= 560 && tops.some((top) => Math.abs(top - tops[0]) > 2)) problems.push(`${name} moves its heading: ${tops.map(Math.round)}`);
    }
    if (await page.js("document.documentElement.scrollWidth > innerWidth")) problems.push("the page moves sideways");
    if (await page.js("Math.abs(document.documentElement.scrollHeight - scrollY - document.querySelector('.end').getBoundingClientRect().bottom) > 1")) problems.push("the page does not end with its end");
    say(`sections at ${width}x${height}${full === safe ? "" : " with bars"}`, problems);
  }
};

/** Chrome on an iPhone may say that its window is as high as the whole screen. Nothing can change because of that. */
const wrongHeight = async (page) => {
  await page.send("Page.addScriptToEvaluateOnNewDocument", { source: "Object.defineProperty(window, 'innerHeight', { get: () => 874 })" });
  await page.send("Emulation.setTouchEmulationEnabled", { enabled: true });
  const problems = [];
  for (const [width, height] of PHONES) {
    await page.open(`${SITE}/es/`, width, height);
    const [tall, gap] = await page.js("[document.querySelector('#hours').offsetHeight - parseFloat(getComputedStyle(document.querySelector('#hours')).borderTopLeftRadius), (() => { const range = document.createRange(); range.selectNodeContents(document.querySelector('.orb-first')); return document.querySelector('.cue').getBoundingClientRect().top - range.getBoundingClientRect().bottom; })()]");
    if (Math.abs(tall - height) > 8) problems.push(`a section is ${tall} tall at ${width}x${height}`);
    if (height > 660 && gap < 8) problems.push(`the arrow is over the words of the sun at ${width}x${height}: ${Math.round(gap)}`);
  }
  say("a wrong height of the window", problems);
};

/** The first screen, in both languages: the words, the sun with its words, the land and the arrow each have their place, and
    no cloud passes behind words. */
const first = (sizes) => async (page) => {
  const problems = [];
  for (const lang of ["", "es/"]) for (const [width, height, full = height, safe = height] of sizes) {
    await page.open(`${SITE}/${lang}`, width, height);
    await page.js(`document.head.append(Object.assign(document.createElement('style'), { textContent: ':root { --full: ${full}px !important; --safe: ${safe}px !important }' }))`);
    await sleep(1500);
    const at = await page.js(`(() => {
      const range = document.createRange(), plain = ({ top, bottom, left, right, height }) => ({ top, bottom, left, right, height }), box = (one) => plain(one.getBoundingClientRect()), text = (one) => { range.selectNodeContents(one); return plain(range.getBoundingClientRect()); };
      const words = ['.hero-line', '.hero-lead', '.hero .store'].map((query) => text(document.querySelector(query))), cue = box(document.querySelector('.cue')), layers = [...document.querySelectorAll('.stage .layer')].map(box);
      return { bottom: Math.max(...words.map((one) => one.bottom)), right: Math.max(...words.map((one) => one.right)), sun: box(document.querySelector('.orb-sun')), told: text(document.querySelector('.orb-first')),
        land: box(document.querySelector('.stage .wave')).top, third: layers[2].top, cue: cue.height ? cue : null, clouds: [...document.querySelectorAll('.stage .cloud')].map((one) => box(one).top),
        end: parseFloat(getComputedStyle(document.querySelector('.stage .sky-clouds')).maskImage.match(/rgba?\\([^)]*\\) ([\\d.]+)px/)?.[1] ?? 0) };
    })()`), name = `${lang || "en/"} ${width}x${height}${full === safe ? "" : " with bars"}`, round = (value) => Math.round(value);
    if (at.land < at.bottom + 4) problems.push(`${name}: the land is over the words (${round(at.land - at.bottom)})`);
    if (width <= 820) {
      const shown = at.sun.top < at.land;
      if (shown && at.sun.top < at.bottom + 8) problems.push(`${name}: the sun is over the words (${round(at.sun.top - at.bottom)})`);
      if (shown && at.told.bottom > at.land) problems.push(`${name}: the land is over the words of the sun (${round(at.land - at.told.bottom)})`);
      if (shown && at.cue && at.cue.top < at.told.bottom + 8) problems.push(`${name}: the arrow is over the words of the sun`);
      if (at.cue && at.cue.bottom > safe - 8) problems.push(`${name}: the arrow is under the bars (${round(safe - at.cue.bottom)})`);
      if (at.third > safe) problems.push(`${name}: less than three bands of land in sight`);
      if (at.clouds.some((top) => top < at.bottom)) problems.push(`${name}: a cloud passes behind the words`);
    } else {
      if (at.sun.top < at.bottom && at.sun.left < at.right + 16) problems.push(`${name}: the words reach the sun (${round(at.sun.left - at.right)})`);
      if (at.end < at.right) problems.push(`${name}: a cloud passes behind the words (${round(at.end)} < ${round(at.right)})`);
    }
  }
  say(`the first screen at ${sizes.length} sizes`, problems);
};

/** The Tab key, forward and back: what has the focus is in sight, on top and with a ring. */
const keyboard = (width, height) => async (page) => {
  await page.open(`${SITE}/`, width, height);
  await page.js("document.documentElement.style.scrollBehavior = 'auto'");
  const total = await page.js("[...document.querySelectorAll('a[href], button, [tabindex=\"0\"]')].filter((one) => one.getClientRects().length).length"), problems = [];
  for (let n = 0; n < total * 2 - 1; n++) {
    await page.key("Tab", 9, n >= total);
    await sleep(60);
    const found = await page.js(`(async () => {
      for (let last = -1, quiet = 0; quiet < 3; quiet = last === scrollY ? quiet + 1 : 0) { last = scrollY; await new Promise((done) => setTimeout(done, 40)); }
      const one = document.activeElement, { left, top, width, height } = one.getBoundingClientRect(), on = document.elementFromPoint(left + width / 2, top + height / 2);
      return one === document.body || (one.contains(on) && (one.matches('.lock') || getComputedStyle(one).outlineStyle !== 'none')) ? '' : (one.getAttribute('aria-label') ?? one.textContent).trim();
    })()`);
    if (found) problems.push(`${n < total ? "forward" : "back"}: ${found}`);
  }
  say(`keyboard at ${width}x${height}, ${total} things`, problems);
};

/** At the end of a page on a phone its words are all in sight, over the moon, also when the browser shows less than the end is tall. */
const last = (sizes) => async (page) => {
  const problems = [];
  for (const path of ["", "es/", "privacy/"]) for (const [width, height, full = height, safe = height] of sizes) {
    await page.open(`${SITE}/${path}`, width, height);
    await page.js(`document.head.append(Object.assign(document.createElement('style'), { textContent: ':root { --full: ${full}px !important; --safe: ${safe}px !important }' }))`);
    await sleep(300);
    await page.js("scrollTo({ top: document.documentElement.scrollHeight, behavior: 'instant' })");
    await sleep(1300);
    const [top, bottom, moon, end] = await page.js(`(() => {
      const words = [...document.querySelectorAll('.end .wrap > *')].map((one) => one.getBoundingClientRect()), box = (one) => one.getBoundingClientRect();
      return [Math.min(...words.map((b) => b.top)), Math.max(...words.map((b) => b.bottom)), box(document.querySelector('.end > .moon')).top, box(document.querySelector('.end')).bottom];
    })()`);
    const name = `/${path} at ${width}x${height}${full === height ? "" : ` (${full} tall)`}`;
    if (top < 8) problems.push(`${name}: the words begin above the screen (${Math.round(top)})`);
    if (bottom > moon - 8) problems.push(`${name}: the words reach the moon (${Math.round(bottom)} > ${Math.round(moon)})`);
    if (Math.abs(end - height) > 1) problems.push(`${name}: the end does not touch the bottom (${Math.round(end)})`);
  }
  say(`the end of the page at ${sizes.length} sizes`, problems);
};

/** The iPhones, the dial and the button that stops the motion. */
const touch = (lang) => async (page) => {
  await page.open(`${SITE}/${lang}`, 1440, 900);
  const starts = await page.js(STARTS), ids = await page.js("[...document.querySelectorAll('.band')].map((one) => one.id)"), problems = [];
  const go = async (id) => { await jump(page, starts[ids.indexOf(id)]); await sleep(1300); };
  const is = async (name, test) => { if (!(await page.js(test))) problems.push(name); };
  const phone = "document.querySelector('#play-phone').dataset", step = "document.querySelector('.ask-step').textContent", steps = "JSON.parse(document.querySelector('#words').textContent).ask.steps";
  await go("setup");
  await page.click("[data-motion]");
  await is("the motion stops", "document.documentElement.hasAttribute('data-paused') && getComputedStyle(document.querySelector('.stage .wave')).animationPlayState === 'paused'");
  await page.click("[data-motion]");
  await go("hours");
  const hour = await page.js("document.querySelector('[data-hour=from]').textContent");
  await page.click("[data-end=from] circle");
  await page.key("ArrowRight", 39); await sleep(100);
  await is("a lock moves with the keyboard", `document.querySelector('[data-hour=from]').textContent !== ${JSON.stringify(hour)}`);
  await go("ask");
  await page.click("#ask-phone [data-app]"); await is("the app asks", `${step} === ${steps}.ask`);
  await page.click("#ask-phone button:nth-child(2)"); await is("it asks twice", `${step} === ${steps}.sure`);
  await page.click("#ask-phone button:nth-child(2)"); await is("the app opens", `${step} === ${steps}.open`);
  await sleep(8600); await is("the app closes by itself and the iPhone is at home", `${step} === ${steps}.over && !!document.querySelector('#ask-phone .ask-home')`);
  await go("play"); await sleep(900);
  await is("the Focus turns on by itself", `${phone}.focus === 'on'`);
  await page.click(".phone-sun"); await sleep(900); await is("the sun opens the days", `${phone}.open === 'yes'`);
  await page.click(".phone-close"); await sleep(900); await is("the cross closes them", `${phone}.open === 'no'`);
  await page.click("[data-act=face]"); await sleep(900); await is("the button goes to Profiles", `${phone}.face === 'profiles'`);
  await page.click("[data-act=focus]"); await is("the button turns the Focus off", `${phone}.focus === 'off'`);
  for (const link of await page.js("[...new Set([...document.querySelectorAll('a[href]')].map((one) => one.href.split('#')[0]).filter((to) => to.startsWith('http')))]")) if (!(await fetch(link)).ok) problems.push(`link ${link}`);
  await page.open(`${SITE}/${lang}accessibility/`, 1280, 720);
  await page.js("document.querySelector('#colors').scrollIntoView({ behavior: 'instant' })"); await sleep(300);
  await page.click(".swatches button:nth-child(9)");
  await is("a color changes the section", "getComputedStyle(document.querySelector('#colors')).getPropertyValue('--back') === '#FF7467'");
  say(`touch in ${lang || "en/"}`, problems);
};

const checks = [last([...PHONES, [402, 757, 874, 682], [768, 1024]]), first([...PHONES, [640, 360], [768, 1024]]), first(OTHERS.slice(1).concat([[1440, 900]])), wrongHeight, sections(PHONES.slice(0, 2)), sections(PHONES.slice(2)), sections(OTHERS.slice(0, 3)), sections(OTHERS.slice(3)), keyboard(1280, 720), keyboard(402, 758), touch(""), touch("es/")];
// Four at a time, so that the computer has room for each one.
await Promise.all([0, 1, 2, 3].map(async () => {
  for (let check = checks.pop(); check; check = checks.pop()) {
    const page = await chrome();
    try { await check(page); if (page.problems.size) say("the console", [...page.problems]); } catch (error) { say("a check", [error.stack]); }
    await page.close();
  }
}));
server.close();
console.log(fail.length ? `${fail.length} problems` : "Everything works.");
process.exit(fail.length ? 1 : 0);
