// A headless Chrome of its own, without packages. Each check gets one.
import { spawn } from "node:child_process";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const CHROME = process.env.CHROME ?? "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
export const sleep = (time) => new Promise((done) => setTimeout(done, time));

export async function chrome() {
  const folder = mkdtempSync(join(tmpdir(), "checks-"));
  const program = spawn(CHROME, ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${folder}`, "--hide-scrollbars", "--no-first-run", "--mute-audio", "about:blank"], { stdio: ["ignore", "ignore", "pipe"] });
  const port = await new Promise((done) => program.stderr.on("data", (text) => { const found = /127\.0\.0\.1:(\d+)/.exec(text); if (found) done(found[1]); }));
  let tab;
  while (!tab) { tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((one) => one.type === "page"); await sleep(50); }
  const socket = new WebSocket(tab.webSocketDebuggerUrl), waiting = new Map(), problems = new Set();
  await new Promise((done) => { socket.onopen = done; });
  let last = 0, loaded;
  socket.onmessage = ({ data }) => {
    const { id, method, params, result, error } = JSON.parse(data);
    if (id) { const [done, fail] = waiting.get(id); waiting.delete(id); error ? fail(new Error(error.message)) : done(result); }
    else if (method === "Page.loadEventFired") loaded?.();
    else if (method === "Runtime.exceptionThrown") problems.add(params.exceptionDetails.exception?.description);
    else if (method === "Log.entryAdded" && params.entry.level === "error") problems.add(`${params.entry.text} ${params.entry.url ?? ""}`);
  };
  const send = (method, params = {}) => new Promise((done, fail) => { waiting.set(++last, [done, fail]); socket.send(JSON.stringify({ id: last, method, params })); });
  const js = async (expression) => {
    const { result, exceptionDetails } = await send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
    if (exceptionDetails) throw new Error(exceptionDetails.exception?.description ?? exceptionDetails.text);
    return result.value;
  };
  await Promise.all(["Page", "Runtime", "Log"].map((name) => send(`${name}.enable`)));
  return {
    js, send, problems,
    async open(url, width, height) {
      await send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile: width < 820 });
      const done = new Promise((go) => { loaded = go; });
      await send("Page.navigate", { url });
      await done;
      await sleep(900);
    },
    async key(key, code, shift = false) {
      for (const type of ["rawKeyDown", "keyUp"]) await send("Input.dispatchKeyEvent", { type, key, code: key, windowsVirtualKeyCode: code, modifiers: shift ? 8 : 0 });
    },
    async click(query) {
      const [x, y] = await js(`(() => { const box = document.querySelector(${JSON.stringify(query)}).getBoundingClientRect(); return [box.left + box.width / 2, box.top + box.height / 2]; })()`);
      for (const type of ["mousePressed", "mouseReleased"]) await send("Input.dispatchMouseEvent", { type, x, y, button: "left", clickCount: 1 });
      await sleep(350);
    },
    async close() { socket.close(); const gone = new Promise((done) => program.on("exit", done)); program.kill(); await gone; rmSync(folder, { recursive: true, force: true, maxRetries: 5 }); },
  };
}
