// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Runs a page in a headless Chrome, driven over its DevTools protocol, for the checks that need a real browser.
// Node's own modules only; the browser is the one installed on the machine, found on the PATH.

const childProcess = require("child_process");
const fileSystem = require("fs");
const operatingSystem = require("os");
const path = require("path");

// The browsers tried, in this order, by the name of their program.
const browserNames = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser"];

const sleep = (milliseconds) => new Promise((resolve) => setTimeout(resolve, milliseconds));

// The path of the first browser of browserNames on the PATH, or null.
function findBrowser() {
    for (const name of browserNames) {
        for (const folder of (process.env.PATH || "").split(path.delimiter)) {
            const candidate = path.join(folder, name);
            if (fileSystem.existsSync(candidate)) {
                return candidate;
            }
        }
    }
    return null;
}

// Opens `url` in a new headless browser, `width` by `height` CSS pixels. Resolves to the page:
//   evaluate(expression): the expression's value in the page, awaited if it is a promise
//   chooseFiles(selector, files): sets the files of the <input type=file> `selector`, as a person choosing them
//   mouse(type, x, y): a mouse event at (x, y), left button: "mouseMoved", "mousePressed" or "mouseReleased"
//   screenshot(file): the page as a PNG; errors: what the page threw; close(): the browser ends
async function openPage(browser, url, width, height) {
    const profile = fileSystem.mkdtempSync(path.join(operatingSystem.tmpdir(), "tsp-viewer-browser-"));
    const port = 9300 + Math.floor(Math.random() * 600);
    const browserProcess = childProcess.spawn(browser, ["--headless=new", "--no-first-run", "--hide-scrollbars",
        "--remote-debugging-port=" + port, "--user-data-dir=" + profile, "about:blank"], { stdio: "ignore" });
    let version = null;
    for (let attempt = 0; attempt < 50 && version === null; attempt++) {
        await sleep(200);
        version = await fetch("http://127.0.0.1:" + port + "/json/version").then((answer) => answer.json(), () => null);
    }
    const socket = new WebSocket(version.webSocketDebuggerUrl);
    await new Promise((resolve) => socket.addEventListener("open", resolve));
    const waiting = new Map();
    const errors = [];
    let nextId = 1;
    socket.addEventListener("message", (event) => {
        const message = JSON.parse(event.data);
        if (message.method === "Runtime.exceptionThrown") {
            errors.push(message.params.exceptionDetails.exception?.description || message.params.exceptionDetails.text);
        }
        if (waiting.has(message.id)) {
            waiting.get(message.id)(message);
            waiting.delete(message.id);
        }
    });
    const send = (method, params, sessionId) => new Promise((resolve, reject) => {
        const id = nextId++;
        waiting.set(id, (message) => message.error ? reject(new Error(method + ": " + message.error.message)) : resolve(message.result));
        socket.send(JSON.stringify({ id: id, method: method, params: params || {}, sessionId: sessionId }));
    });
    const { targetId } = await send("Target.createTarget", { url: "about:blank" });
    const { sessionId } = await send("Target.attachToTarget", { targetId: targetId, flatten: true });
    const command = (method, params) => send(method, params, sessionId);
    await command("Emulation.setDeviceMetricsOverride", { width: width, height: height, deviceScaleFactor: 1, mobile: false });
    await command("Runtime.enable");
    await command("Page.navigate", { url: url });
    await sleep(1500);
    return {
        errors: errors,
        evaluate: async (expression) => {
            const result = await command("Runtime.evaluate", { expression: expression, returnByValue: true, awaitPromise: true });
            if (result.exceptionDetails) {
                throw new Error("the page threw: " + (result.exceptionDetails.exception?.description || result.exceptionDetails.text));
            }
            return result.result.value;
        },
        chooseFiles: async (selector, files) => {
            const { root } = await command("DOM.getDocument", { depth: -1 });
            const { nodeId } = await command("DOM.querySelector", { nodeId: root.nodeId, selector: selector });
            await command("DOM.setFileInputFiles", { nodeId: nodeId, files: files });
        },
        mouse: (type, x, y) => command("Input.dispatchMouseEvent", {
            type: type, x: x, y: y, button: "left", buttons: type === "mouseReleased" ? 0 : 1, clickCount: 1
        }),
        screenshot: async (file) => {
            const { data } = await command("Page.captureScreenshot", { format: "png" });
            fileSystem.writeFileSync(file, Buffer.from(data, "base64"));
        },
        close: () => {
            socket.close();
            browserProcess.on("exit", () => fileSystem.rmSync(profile, { recursive: true, force: true }));
            browserProcess.kill();
        }
    };
}

module.exports = { findBrowser: findBrowser, openPage: openPage, sleep: sleep };
