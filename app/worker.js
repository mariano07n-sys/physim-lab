"use strict";

/* =====================================================================
   physim-lab — worker d'exécution (bac-à-sable)
   Python réel (NumPy) via Pyodide (WebAssembly), isolé dans un thread :
   - pas d'accès au système de fichiers ;
   - pas d'accès réseau (aucune API exposée) ;
   - timeout géré par le thread principal (arrêt brutal + réinitialisation).
   ===================================================================== */

/* Moteur embarqué (vendor/pyodide) : l'application fonctionne hors-ligne,
   aussi bien en navigateur local (http.server) que dans l'application desktop. */
const PYODIDE_URL = new URL("../vendor/pyodide/", self.location.href).href;

let py = null;

function post(msg) { self.postMessage(msg); }

async function initPy() {
  post({ type: "statut", texte: "chargement du moteur Python (WebAssembly)…" });
  importScripts(PYODIDE_URL + "pyodide.js");
  py = await loadPyodide({ indexURL: PYODIDE_URL });
  post({ type: "statut", texte: "chargement de NumPy…" });
  await py.loadPackage("numpy");
  py.setStdout({ batched: (s) => post({ type: "stdout", texte: s }) });
  py.setStderr({ batched: (s) => post({ type: "stdout", texte: s }) });
  post({ type: "pret" });
}

async function executer(msg) {
  post({ type: "statut", texte: "exécution…" });

  /* 1) Code de l'apprenant (erreurs distinguées des erreurs de tests) */
  try {
    await py.runPythonAsync(msg.code);
  } catch (err) {
    post({ type: "erreur_apprenant", texte: String((err && err.message) || err) });
    post({ type: "fin_exec" });
    return;
  }

  /* 2) Suite de validation (exécutée dans le même espace de noms) */
  if (msg.harness) {
    try {
      await py.runPythonAsync(msg.harness);
    } catch (err) {
      post({ type: "erreur_tests", texte: String((err && err.message) || err) });
      post({ type: "fin_exec" });
      return;
    }
    const val = py.globals.get("resultats");
    if (!val) {
      post({ type: "erreur_tests", texte: "la suite n'a pas produit de liste `resultats`" });
      post({ type: "fin_exec" });
      return;
    }
    const brut = (typeof val.toJs === "function")
      ? val.toJs({ dict_converter: (pairs) => Object.fromEntries(pairs) })
      : val;
    val.destroy ? val.destroy() : null;
    const tests = brut.map((t) => ({
      nom: String(t.nom || "?"),
      ok: Boolean(t.ok),
      message: String(t.message || ""),
    }));
    post({ type: "resultats", tests });
    post({ type: "fin_exec" });
    return;
  }

  post({ type: "fin_exec" });
}

self.onmessage = async (e) => {
  const msg = e.data || {};
  if (msg.type === "init") {
    try { await initPy(); }
    catch (err) { post({ type: "erreur_tests", texte: "initialisation impossible : " + String((err && err.message) || err) }); }
    return;
  }
  if (msg.type === "run") {
    if (!py) { post({ type: "erreur_tests", texte: "le moteur n'est pas encore initialisé" }); post({ type: "fin_exec" }); return; }
    await executer(msg);
    return;
  }
  if (msg.type === "labo") {
    /* Benchmark du laboratoire (Ch. 4) : code généré par l'app, NumPy réel,
       résultat lu depuis le global `labo4_donnees`. Découplé du code apprenant. */
    if (!py) { post({ type: "labo-erreur", texte: "le moteur n'est pas encore initialisé" }); return; }
    try {
      await py.runPythonAsync(msg.code);
    } catch (err) {
      post({ type: "labo-erreur", texte: String((err && err.message) || err) });
      return;
    }
    const val = py.globals.get("labo4_donnees");
    if (!val) { post({ type: "labo-erreur", texte: "le code n'a pas produit `labo4_donnees`" }); return; }
    const donnees = val.toJs({ dict_converter: (pairs) => Object.fromEntries(pairs) });
    val.destroy ? val.destroy() : null;
    post({ type: "labo-donnees", donnees });
  }
};
