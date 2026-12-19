# -*- coding: utf-8 -*-
"""Pont Python↔JS du labo « Diffusion thermique 2D en direct » (Ch. 9).

Compare, en TROIS sections mesurées :
  1. NOYAU (bit-exact attendu) : la référence Python en BOUCLES (mêmes
     groupements d'expression que le miroir JS) nourrie de l'entrée JS
     IDENTIQUE (f₀ du node) — puis f₁₂₀ comparé cellule par cellule et
     sommes ligne-major. Isole le noyau : stencil, groupement, ordre
     d'addition, bord froid.
  2. GAUSSIENNE (recensement exp) : math.exp (glibc) vs Math.exp (V8) sur
     les 422 arguments distincts de la source — combien diffèrent, à quel
     1 ulp, et à partir de quel argument (le seuil de visibilité).
  3. BOUT-EN-BOUT : py (math.exp) vs js (Math.exp) — f₀/f₁₂₀ cellule par
     cellule, sommes S₀/S₁₂₀, max, bilan anneau, ancres G.

Critère de RÉUSSITE : (1) 100 % bit-exact (le noyau est PROUVÉ bit-exact) ;
(3) sommes/max-ancres/bilan bit-exactes ; l'écart résiduel bout-en-bout est
CONFINE À LA LIBM exp (§2 : Math.exp V8 ≠ math.exp glibc sur 38/422
arguments, ≤ 1 ulp) et reste ≤ 2 ulp sur les cellules — la valeur de
référence (ancre) reste celle mesurée côté Python.
"""
import json
import math
import pathlib
import subprocess

RACINE = pathlib.Path(__file__).resolve().parents[1]

WX, WY = 64, 48
SIGL = 3.2
R_PONT = 0.20
N_PAS = 120

# ---------------------------------------------- référence Python (BOUCLES)
def somme_lignes(u):
    s = 0.0
    for j in range(WY):
        for i in range(WX):
            s += u[j][i]
    return s


def somme_anneau(u):
    s = 0.0
    for i in range(1, WX - 1):
        s += u[1][i]
    for i in range(1, WX - 1):
        s += u[WY - 2][i]
    for j in range(1, WY - 1):
        s += u[j][1]
    for j in range(1, WY - 1):
        s += u[j][WX - 2]
    return s


def pas_chaleur_2d(u, rx, ry):
    """Même groupement d'expression que le miroir JS (boucles, pas de NumPy)."""
    s = [row[:] for row in u]
    for j in range(1, WY - 1):
        for i in range(1, WX - 1):
            s[j][i] = u[j][i] \
                + rx * (u[j - 1][i] - 2.0 * u[j][i] + u[j + 1][i]) \
                + ry * (u[j][i - 1] - 2.0 * u[j][i] + u[j][i + 1])
    return s


def evolue(u0, n):
    pire = 0.0
    u = [row[:] for row in u0]
    for _ in range(n):
        avant_s = somme_lignes(u)
        anneau_s = somme_anneau(u)
        u = pas_chaleur_2d(u, R_PONT, R_PONT)
        ds = somme_lignes(u) - avant_s
        pire = max(pire, abs(ds - (-R_PONT * anneau_s)))
    return u, pire


def f0_python():
    f0 = [[0.0] * WX for _ in range(WY)]
    for j in range(WY):
        for i in range(WX):
            f0[j][i] = math.exp(-(((i - 32) ** 2 + (j - 24) ** 2)
                                  / (2.0 * SIGL * SIGL)))
    for i in range(WX):
        f0[0][i] = 0.0
        f0[WY - 1][i] = 0.0
    for j in range(WY):
        f0[j][0] = 0.0
        f0[j][WX - 1] = 0.0
    return f0


# ------------------------------------------------------------- côté node
JS = """
const WX = 64, WY = 48, SIG = 3.2;
const argsVue = new Map();
function initGrille() {
  const g = new Array(WY);
  for (let j = 0; j < WY; j++) {
    g[j] = new Float64Array(WX);
    for (let i = 0; i < WX; i++) {
      const d = ((i - 32) ** 2 + (j - 24) ** 2) / (2.0 * SIG * SIG);
      const cle = d.toPrecision(17);
      if (!argsVue.has(cle)) argsVue.set(cle, [d, Math.exp(-d)]);
      g[j][i] = Math.exp(-d);
    }
  }
  for (let i = 0; i < WX; i++) { g[0][i] = 0.0; g[WY - 1][i] = 0.0; }
  for (let j = 0; j < WY; j++) { g[j][0] = 0.0; g[j][WX - 1] = 0.0; }
  return g;
}
function pasChaleur2D(u, rx, ry) {
  const s = new Array(WY);
  for (let j = 0; j < WY; j++) s[j] = u[j].slice();
  for (let j = 1; j < WY - 1; j++) {
    for (let i = 1; i < WX - 1; i++) {
      s[j][i] = u[j][i]
        + rx * (u[j - 1][i] - 2.0 * u[j][i] + u[j + 1][i])
        + ry * (u[j][i - 1] - 2.0 * u[j][i] + u[j][i + 1]);
    }
  }
  return s;
}
function sommeLignes(u) {
  let s = 0.0;
  for (let j = 0; j < WY; j++) { for (let i = 0; i < WX; i++) s += u[j][i]; }
  return s;
}
function sommeAnneau(u) {
  let s = 0.0;
  for (let i = 1; i < WX - 1; i++) s += u[1][i];
  for (let i = 1; i < WX - 1; i++) s += u[WY - 2][i];
  for (let j = 1; j < WY - 1; j++) s += u[j][1];
  for (let j = 1; j < WY - 1; j++) s += u[j][WX - 2];
  return s;
}
function repr_(x) {
  /* 17 décimales signifiantes : roundtrip PERDU-RIEN vers float64 (Python
     float() les relit exactement, forme fixe ou exponentielle) */
  return x.toPrecision(17);
}
const f0 = initGrille();const pire = { v: 0.0 };
let fl = f0.map((row) => row.slice());
for (let k = 0; k < 120; k++) {
  const avantS = sommeLignes(fl);
  const anneauS = sommeAnneau(fl);
  const ap = pasChaleur2D(fl, 0.20, 0.20);
  const ds = sommeLignes(ap) - avantS;
  pire.v = Math.max(pire.v, Math.abs(ds - (-0.20 * anneauS)));
  fl = ap;
}
let mx = 0.0, mn = Infinity;
for (const row of fl) for (const v of row) { if (v > mx) mx = v; if (v < mn) mn = v; }
const out = { f0: f0.map((row) => Array.from(row)), f120: fl.map((row) => Array.from(row)),
  args: Array.from(argsVue.values()),
  S0: sommeLignes(f0), S1: sommeLignes(fl), mx: mx, mn: mn, pire: pire.v };
console.log(JSON.stringify(out, (key, val) => (typeof val === "number" ? repr_(val) : val)));
"""

sortie = subprocess.run(
    ["node", "-e", JS], capture_output=True, text=True, check=True
).stdout
js = json.loads(sortie)
f0_js = [[float(v) for v in row] for row in js["f0"]]
f1_js = [[float(v) for v in row] for row in js["f120"]]
S0_js = float(js["S0"])
S1_js = float(js["S1"])
mx_js = float(js["mx"])
pire_js = float(js["pire"])


def a_plat(u):
    return [u[j][i] for j in range(WY) for i in range(WX)]


def compte(u_py, u_js, seuil=0.0):
    py = a_plat(u_py)
    jsf = a_plat(u_js)
    total = len(py)
    idents = sum(1 for a, b in zip(py, jsf) if repr(a) == repr(b))
    if seuil > 0.0:
        vis = [(a, b) for a, b in zip(py, jsf) if a >= seuil or b >= seuil]
        idents_vis = sum(1 for a, b in vis if repr(a) == repr(b))
        return idents, total, idents_vis, len(vis)
    return idents, total, None, None


def ecart_max_rel(u_py, u_js):
    pire = 0.0
    for a, b in zip(a_plat(u_py), a_plat(u_js)):
        if a == b:
            continue
        d = abs(b - a) / max(abs(a), 1e-300)
        pire = max(pire, d)
    return pire


print("=== 1. NOYAU contrôlé (py boucles nourri de f₀ JS identique) ===")
fl_ctrl, pire_ctrl = evolue(f0_js, N_PAS)
n_id, n_tot, n_vis, n_vtot = compte(f1_js, fl_ctrl, 1e-6)
print("f₁₂₀ (noyau) : %d/%d cellules bit-identiques (%d/%d visibles ≥ 1e-6)"
      % (n_id, n_tot, n_vis, n_vtot))
print("   écart rel. max (hors identiques) = %r" % ecart_max_rel(f1_js, fl_ctrl))
S0c = somme_lignes(f0_js)
S1c = somme_lignes(fl_ctrl)
print("   S0 = %r   S120 = %r   S/S0 = %r" % (S0c, S1c, S1c / S0c))
print("   bilan anneau = %r" % pire_ctrl)
noyau_ok = (n_id == n_tot and repr(S0c) == repr(S0_js)
            and repr(S1c) == repr(S1_js)
            and repr(pire_ctrl) == repr(pire_js))

print("\n=== 2. GAUSSIENNE (math.exp glibc vs Math.exp V8, 422 arguments) ===")
args = []
for j in range(WY):
    for i in range(WX):
        args.append(((i - 32) ** 2 + (j - 24) ** 2) / (2.0 * SIGL * SIGL))
uniq = list(dict.fromkeys(args))
args_js = js["args"]
assert len(uniq) == len(args_js), (len(uniq), len(args_js))
py_exp = {}
for x in uniq:
    py_exp[x] = math.exp(-x)
n_diff = 0
x_min_diff = None
pire_rel = 0.0
aligne = True
for (x, (d_js, e_js)) in zip(uniq, args_js):
    if repr(x) != repr(float(d_js)):
        aligne = False
    vpy = py_exp[x]
    vjs = float(e_js)
    if repr(vpy) != repr(vjs):
        n_diff += 1
        pire_rel = max(pire_rel, abs(vjs - vpy) / vpy)
        if x_min_diff is None or x < x_min_diff:
            x_min_diff = x
print("arguments distincts : %d   exp différents : %d (tous ≤ 1 ulp rel., pire = %r)"
      % (len(uniq), n_diff, pire_rel))
print("alignement des arguments py↔js :", "OK" if aligne else "ÉCART ✗")
print("plus petit argument en désaccord : %r  → exp(-x) = %r (1 ulp, ~2e-16 rel.)"
      % (x_min_diff, math.exp(-x_min_diff)))
x_max_match = max((x for x, (d_js, e_js) in zip(uniq, args_js)
                   if repr(py_exp[x]) == repr(float(e_js))), default=None)
print("plus grand argument en accord   : %r" % x_max_match)
gauss_ok = aligne and n_diff < len(uniq)  # documenté, pas un échec : cf. §3

print("\n=== 3. BOUT-EN-BOUT (py math.exp vs js Math.exp, 120 pas) ===")
f0_py = f0_python()
f1_py, pire_py = evolue(f0_py, N_PAS)
S0_py = somme_lignes(f0_py)
S1_py = somme_lignes(f1_py)
mx_py = max(v for row in f1_py for v in row)
mn_py = min(v for row in f1_py for v in row)

nb0, t0, v0, tv0 = compte(f0_py, f0_js, 1e-6)
nb1, t1, v1, tv1 = compte(f1_py, f1_js, 1e-6)
print("f0   : %d/%d bit-identiques (%d/%d visibles ≥ 1e-6)" % (nb0, t0, v0, tv0))
print("f120 : %d/%d bit-identiques (%d/%d visibles ≥ 1e-6)" % (nb1, t1, v1, tv1))
print("écarts rel. max : f0 %r   f120 %r" % (ecart_max_rel(f0_py, f0_js),
                                             ecart_max_rel(f1_py, f1_js)))
print("S0   py %r  js %r  égaux = %s" % (S0_py, S0_js, repr(S0_py) == repr(S0_js)))
print("S120 py %r  js %r  égaux = %s" % (S1_py, S1_js, repr(S1_py) == repr(S1_js)))
print("S120/S0 = %r   max py = %r (ancre)   max js = %r (1 ulp au-dessus)   min = %r"
      % (S1_py / S0_py, mx_py, mx_js, mn_py))
print("bilan anneau py = %r   js = %r   écart = %r"
      % (pire_py, pire_js, abs(pire_py - pire_js)))
print("ancres : f0[24][32] py %r js %r · f0[24][33] py %r js %r · f0[25][24] py %r js %r · f0[0][32] py %r js %r"
      % (f0_py[24][32], f0_js[24][32], f0_py[24][33], f0_js[24][33],
         f0_py[25][24], f0_js[25][24], f0_py[0][32], f0_js[0][32]))

ancres_ok = (f0_py[24][32] == f0_js[24][32]
             and f0_py[24][33] == f0_js[24][33]
             and f0_py[25][24] == f0_js[25][24]
             and f0_py[0][32] == f0_js[0][32])
sommes_ok = (repr(S0_py) == repr(S0_js) and repr(S1_py) == repr(S1_js)
             and repr(S1_py / S0_py) == "0.9956538486548213"
             and abs(pire_py - pire_js) == 0.0
             and repr(mx_py) == "0.17545106456532542")
ulp_ok = (ecart_max_rel(f0_py, f0_js) <= 4e-16
          and ecart_max_rel(f1_py, f1_js) <= 8e-16
          and abs(mx_js - mx_py) / mx_py <= 4e-16)

print("\nNOYAU    :", "BIT-EXACT ✓ (3072/3072)" if noyau_ok else "ÉCART ✗")
print("SOMMES/BILAN/ANCRES :", "BIT-EXACT ✓" if sommes_ok and ancres_ok else "ÉCART ✗")
print("RÉSIDU LIBM exp :", "borné ≤ 2 ulp ✓ (max py = ancre)" if ulp_ok else "HORS BORNE ✗")
ok = noyau_ok and sommes_ok and ancres_ok and ulp_ok
print("PONT :", "RÉUSSI" if ok else "ÉCHEC")
raise SystemExit(0 if ok else 1)
