"use strict";

/*
 * physim-lab — application desktop Electron.
 *
 * - Sert les fichiers locaux (app/, content/, vendor/) via le protocole
 *   personnalisé app://bundle/... : les fetch(), les Web Workers et le
 *   chargement de Pyodide/KaTeX fonctionnent sans accès réseau ni file://.
 * - Le code de l'apprenant reste exécuté dans le Worker Pyodide, isolé.
 * - Aucun accès Node n'est exposé à la page (contextIsolation, sandbox).
 * - Mode smoke : PHYSIM_SMOKE=1 vérifie au démarrage le chargement des
 *   16 chapitres, de KaTeX, de Pyodide/NumPy puis exécute un test Python.
 */

const { app, BrowserWindow, protocol, shell } = require("electron");
const path = require("node:path");
const fs = require("node:fs/promises");

const SCHEME = "app";
const HOST = "bundle";
const ROOT = app.isPackaged ? app.getAppPath() : path.join(__dirname, "..");
const ROOT_RESOLU = path.resolve(ROOT);
const CAPTURE = process.env.PHYSIM_CAPTURE || "";
const SMOKE = process.env.PHYSIM_SMOKE === "1" || Boolean(CAPTURE);

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".map": "application/json; charset=utf-8",
  ".wasm": "application/wasm",
  ".zip": "application/zip",
  ".whl": "application/octet-stream",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".svg": "image/svg+xml",
  ".ico": "image/x-icon",
  ".woff": "font/woff",
  ".woff2": "font/woff2",
  ".ttf": "font/ttf",
  ".otf": "font/otf",
  ".txt": "text/plain; charset=utf-8",
};

protocol.registerSchemesAsPrivileged([
  {
    scheme: SCHEME,
    privileges: {
      standard: true,
      secure: true,
      supportFetchAPI: true,
      corsEnabled: true,
      stream: true,
    },
  },
]);

function resoudreFichier(url) {
  let u;
  try {
    u = new URL(url);
  } catch {
    return null;
  }
  if (u.protocol !== SCHEME + ":" || u.host !== HOST) return null;
  let rel = decodeURIComponent(u.pathname || "/");
  if (rel === "/" || rel === "") rel = "/app/index.html";
  const plein = path.resolve(ROOT_RESOLU, "." + rel);
  if (plein !== ROOT_RESOLU && !plein.startsWith(ROOT_RESOLU + path.sep)) return null;
  return plein;
}

async function servirRequete(request) {
  const fichier = resoudreFichier(request.url);
  if (!fichier) return new Response("Forbidden", { status: 403 });
  try {
    const donnees = await fs.readFile(fichier);
    const ext = path.extname(fichier).toLowerCase();
    return new Response(donnees, {
      status: 200,
      headers: {
        "Content-Type": MIME[ext] || "application/octet-stream",
        "Cache-Control": "no-cache",
      },
    });
  } catch (err) {
    if (err && err.code === "ENOENT") return new Response("Not found", { status: 404 });
    return new Response("Erreur interne : " + String((err && err.message) || err), { status: 500 });
  }
}

function creerFenetre() {
  const icone = process.platform === "linux"
    ? path.join(ROOT_RESOLU, "build", "icons", "512x512.png")
    : path.join(ROOT_RESOLU, "build", "icon.ico");
  const win = new BrowserWindow({
    width: 1440,
    height: 920,
    minWidth: 1080,
    minHeight: 700,
    backgroundColor: "#0f1218",
    title: "physim-lab",
    icon: icone,
    show: !SMOKE || Boolean(CAPTURE),
    autoHideMenuBar: true,
    webPreferences: {
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
      webSecurity: true,
      spellcheck: false,
    },
  });

  win.setMenuBarVisibility(false);
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:\/\//i.test(url)) shell.openExternal(url);
    return { action: "deny" };
  });
  win.webContents.on("will-navigate", (event, url) => {
    if (!url.startsWith(SCHEME + "://")) {
      event.preventDefault();
      if (/^https?:\/\//i.test(url)) shell.openExternal(url);
    }
  });

  win.loadURL(`${SCHEME}://${HOST}/app/index.html`);
  return win;
}

const attendre = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function executerSmoke(win) {
  const resultat = {
    url: win.webContents.getURL(),
    titre: "",
    chapitres: 0,
    katex: false,
    moteur: "",
    execution: "",
  };
  try {
    for (let i = 0; i < 180; i++) {
      const etat = await win.webContents.executeJavaScript(`({
        titre: document.title,
        chapitres: document.querySelectorAll("#sel-chapitre option").length,
        katex: typeof window.renderMathInElement === "function",
        moteur: (document.getElementById("etat-moteur") || {}).textContent || "",
      })`);
      Object.assign(resultat, etat);
      if (etat.chapitres === 16 && etat.katex && etat.moteur.includes("prêt")) break;
      await attendre(500);
    }
    if (resultat.chapitres !== 16) throw new Error("16 chapitres attendus, obtenu : " + resultat.chapitres);
    if (!resultat.katex) throw new Error("KaTeX local non chargé");
    if (!resultat.moteur.includes("prêt")) throw new Error("moteur Pyodide non prêt : " + resultat.moteur);

    if (CAPTURE) {
      await attendre(1200);
      const image = await win.webContents.capturePage();
      await fs.mkdir(path.dirname(CAPTURE), { recursive: true });
      await fs.writeFile(CAPTURE, image.toPNG());
      resultat.capture = CAPTURE;
    }

    await win.webContents.executeJavaScript(`(() => {
      const ed = document.getElementById("editeur");
      ed.value = 'import numpy as np\\nprint("SMOKE", float(np.arange(4).sum()))\\n';
      ed.dispatchEvent(new Event("input", { bubbles: true }));
      document.getElementById("btn-exec").click();
      return true;
    })()`);
    for (let i = 0; i < 120; i++) {
      const sortie = await win.webContents.executeJavaScript(
        '(document.getElementById("c-sortie") || {}).textContent || ""'
      );
      if (sortie.includes("SMOKE 6.0")) {
        resultat.execution = "SMOKE 6.0";
        break;
      }
      await attendre(500);
    }
    if (!resultat.execution) throw new Error("exécution Python/NumPy non confirmée");
    console.log("SMOKE_OK " + JSON.stringify(resultat));
    app.exit(0);
  } catch (err) {
    console.error("SMOKE_ECHEC " + JSON.stringify({ ...resultat, erreur: String((err && err.message) || err) }));
    app.exit(1);
  }
}

if (!app.requestSingleInstanceLock()) {
  app.quit();
} else {
  app.on("second-instance", () => {
    const win = BrowserWindow.getAllWindows()[0];
    if (win) {
      if (win.isMinimized()) win.restore();
      win.focus();
    }
  });

  app.whenReady().then(() => {
    protocol.handle(SCHEME, servirRequete);
    const win = creerFenetre();

    if (SMOKE) {
      win.webContents.once("did-finish-load", () => executerSmoke(win).catch((err) => {
        console.error("SMOKE_ECHEC " + String((err && err.message) || err));
        app.exit(1);
      }));
      win.webContents.once("did-fail-load", (_e, code, desc) => {
        console.error("SMOKE_ECHEC did-fail-load " + code + " " + desc);
        app.exit(1);
      });
    }

    app.on("activate", () => {
      if (BrowserWindow.getAllWindows().length === 0) creerFenetre();
    });
  });

  app.on("window-all-closed", () => {
    if (process.platform !== "darwin") app.quit();
  });
}
