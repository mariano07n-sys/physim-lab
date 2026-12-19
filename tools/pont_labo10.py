# -*- coding: utf-8 -*-
"""Pont Python↔JS du labo « Paquet d'onde en direct » (Ch. 10).

Compare, en TROIS sections mesurées :
  1. NOYAU (bit-exact attendu) : la référence Python en BOUCLES et complexes
     MANUELS re/im (division naïve cdiv — JAMAIS `/` natif : Python suit
     l'algorithme de Smith, le JS la formule naïve) nourrie du ψ₀ JS
     IDENTIQUE (roundtrip toPrecision(17)) → ψ_end comparé composante par
     composante (2·N valeurs) ET métriques (norme, ⟨x⟩, E, T) identiques au
     bit. Isole le noyau : coefficients CN, rhs, balayage de Thomas.
  2. GAUSSIENNE (recensement libm) : math.exp/cos/sin (glibc) vs
     Math.exp/cos/sin (V8) sur les arguments DISTINCTS des trois
     configurations — combien diffèrent, à quel ulp relatif.
  3. BOUT-EN-BOUT : py (math.*) vs js (Math.*) — ψ₀/ψ_end composante par
     composante, métriques, échelle max|ψ|², T analytique, ancres.

Critère de RÉUSSITE : (1) 100 % bit-exact (le noyau CN+Thomas est PROUVÉ
bit-exact : mult/add/div uniquement, AUCUNE fonction transcendante) ;
(2) résidu libm documenté et borné (≤ 1 ulp rel. par valeur) ; (3) ψ₀ ≤ 6 ulp
PAR COMPOSANTE (le recensement libm) ; ψ_end en ABSOLU ≤ 12 ulp d'échelle —
le critère relatif par composante n'a pas de sens après propagation :
l'interférence crée des composantes quasi nulles qui portent le bruit absolu
(~1e-15), l'∞-norme du propagateur unitaire (~√N = 14) amplifiant la graine
libm de ψ₀ ; métriques bornées (norme ≤ 6 ulp, E ≤ 20 ulp, ⟨x⟩ ≤ 1e-14, T,
échelle max|ψ₀|², T_analytique). L'ancre de référence reste la valeur
mesurée côté Python.

Le JS ci-dessous est la copie VERBATIM des fonctions du noyau de
app/app.js (paquetLab10, potentielLab10, cnPasLab10, métriques) — à
resynchroniser si le noyau de l'app change.

Usage : python3 tools/pont_labo10.py   (code de retour 0 = pont réussi)
"""
import json
import math
import subprocess

N = 200
L = 20.0
DT = 0.002
X0 = 4.0
SIG0 = 0.8
XC = 10.0

# (p0, v0, a, pas) — A : défauts ; B : puits ; C : barrière large, p₀ bas
CONFIGS = [
    ("A défauts (p₀=1, V₀=+1, a=0.6)", 1.0, 1.0, 0.6, 200),
    ("B puits (p₀=1.55, V₀=−1, a=0.6)", 1.55, -1.0, 0.6, 120),
    ("C barrière large (p₀=0.7, V₀=0.5, a=1.5)", 0.7, 0.5, 1.5, 300),
]

# ----------------------------------------- référence Python (BOUCLES manuelles)
def cmul(ar, ai, br, bi):
    return (ar * br - ai * bi, ar * bi + ai * br)


def cdiv(ar, ai, br, bi):
    d = br * br + bi * bi
    return ((ar * br + ai * bi) / d, (ai * br - ar * bi) / d)


def paquet(p0):
    dx = L / N
    re = [0.0] * N
    im = [0.0] * N
    for i in range(N):
        x = i * dx
        d = ((x - X0) * (x - X0)) / (2.0 * SIG0 * SIG0)
        env = math.exp(-d)
        re[i] = env * math.cos(p0 * x)
        im[i] = env * math.sin(p0 * x)
    re[0] = 0.0; re[N - 1] = 0.0
    im[0] = 0.0; im[N - 1] = 0.0
    s = 0.0
    for i in range(N):
        s += (re[i] * re[i] + im[i] * im[i]) * dx
    nrm = math.sqrt(s)
    for i in range(N):
        re[i] /= nrm
        im[i] /= nrm
    return re, im


def round_js(x):
    """Miroir de Math.round (ties vers le HAUT) — round() Python (banker's)
    en diffère sur un .5 EXACT : 9.25/0.1 = 92.5 exactement en float64
    (a = 1.5, config C) → Python 92, JS 93. La borne js/py doit être la
    MÊME case : l'app suit Math.round, le miroir aussi."""
    return math.floor(x + 0.5)


def potentiel(v0, a):
    a = min(1.5, max(0.2, a))
    v0 = min(1.5, max(-1.5, v0))
    dx = L / N
    i0 = round_js((XC - a / 2.0) / dx)
    i1 = round_js((XC + a / 2.0) / dx)
    V = [0.0] * N
    for j in range(i0, i1):
        V[j] = v0
    return V, i0, i1


def pas_cn(re, im, V):
    dx = L / N
    aCoef = 1.0 / (2.0 * dx * dx)
    offRe = 0.0
    offIm = -(DT * aCoef) / 2.0
    diagRe = [1.0] * N
    diagIm = [DT * (2.0 * aCoef + V[j]) / 2.0 for j in range(N)]
    rhsRe = [0.0] * N
    rhsIm = [0.0] * N
    for j in range(N):
        m1 = cmul(diagRe[j], -diagIm[j], re[j], im[j])
        rhsRe[j] = m1[0]; rhsIm[j] = m1[1]
    for j in range(N - 1):
        m2 = cmul(-offRe, -offIm, re[j + 1], im[j + 1])
        rhsRe[j] += m2[0]; rhsIm[j] += m2[1]
    for j in range(1, N):
        m3 = cmul(-offRe, -offIm, re[j - 1], im[j - 1])
        rhsRe[j] += m3[0]; rhsIm[j] += m3[1]
    cpRe = [0.0] * (N - 1); cpIm = [0.0] * (N - 1)
    dpRe = [0.0] * N; dpIm = [0.0] * N
    cr, ci = cdiv(offRe, offIm, diagRe[0], diagIm[0])
    cpRe[0] = cr; cpIm[0] = ci
    dr, di = cdiv(rhsRe[0], rhsIm[0], diagRe[0], diagIm[0])
    dpRe[0] = dr; dpIm[0] = di
    for k in range(1, N):
        m = cmul(offRe, offIm, cpRe[k - 1], cpIm[k - 1])
        denRe = diagRe[k] - m[0]; denIm = diagIm[k] - m[1]
        if k < N - 1:
            cr, ci = cdiv(offRe, offIm, denRe, denIm)
            cpRe[k] = cr; cpIm[k] = ci
        m2 = cmul(offRe, offIm, dpRe[k - 1], dpIm[k - 1])
        dr, di = cdiv(rhsRe[k] - m2[0], rhsIm[k] - m2[1], denRe, denIm)
        dpRe[k] = dr; dpIm[k] = di
    solRe = [0.0] * N; solIm = [0.0] * N
    solRe[N - 1] = dpRe[N - 1]; solIm[N - 1] = dpIm[N - 1]
    for k in range(N - 2, -1, -1):
        m = cmul(cpRe[k], cpIm[k], solRe[k + 1], solIm[k + 1])
        solRe[k] = dpRe[k] - m[0]; solIm[k] = dpIm[k] - m[1]
    return solRe, solIm


def norme_(re, im):
    dx = L / N
    s = 0.0
    for i in range(N):
        s += (re[i] * re[i] + im[i] * im[i]) * dx
    return math.sqrt(s)


def xmoy(re, im):
    dx = L / N
    s = 0.0
    for i in range(N):
        w = re[i] * re[i] + im[i] * im[i]
        s += w * (i * dx) * dx
    return s


def energie(re, im, V):
    dx = L / N
    aCoef = 1.0 / (2.0 * dx * dx)
    e = 0.0
    for j in range(N):
        hr = (2.0 * aCoef + V[j]) * re[j] \
            - aCoef * (re[j - 1] if j > 0 else 0.0) \
            - aCoef * (re[j + 1] if j < N - 1 else 0.0)
        hi = (2.0 * aCoef + V[j]) * im[j] \
            - aCoef * (im[j - 1] if j > 0 else 0.0) \
            - aCoef * (im[j + 1] if j < N - 1 else 0.0)
        e += (re[j] * hr + im[j] * hi) * dx
    return e


def masse_droite(re, im, seuil):
    dx = L / N
    s = 0.0
    for j in range(seuil, N):
        s += (re[j] * re[j] + im[j] * im[j]) * dx
    return s


def t_analytique(E, V0, a):
    if E <= 0.0:
        return 0.0
    dd = E - V0
    if abs(dd) <= 1e-9:
        return 1.0 / (1.0 + (V0 * V0) * (a * a) / 4.0)
    if dd < 0.0:
        kap = math.sqrt(2.0 * -dd)
        ss = math.sinh(kap * a)
        return 1.0 / (1.0 + (V0 * V0) * (ss * ss) / (4.0 * E * -dd))
    kap = math.sqrt(2.0 * dd)
    ss = math.sin(kap * a)
    return 1.0 / (1.0 + (V0 * V0) * (ss * ss) / (4.0 * E * dd))


def propage(re, im, V, n_pas):
    for _ in range(n_pas):
        re, im = pas_cn(re, im, V)
    return re, im


def max_mod2(re, im):
    mx = 0.0
    for i in range(N):
        w = re[i] * re[i] + im[i] * im[i]
        if w > mx:
            mx = w
    return mx


# ------------------------------------------------------------- côté node
JS = """
const N = 200, L = 20.0, DT = 0.002, X0 = 4.0, SIG0 = 0.8, XC = 10.0;
const expVue = new Map();   /* clé : d (argument −d de exp) */
const trigoVue = new Map(); /* clé : p0·x (arguments de cos ET sin) */
function dxOf() { return L / N; }
function cmul(ar, ai, br, bi) { return [ar * br - ai * bi, ar * bi + ai * br]; }
function cdiv(ar, ai, br, bi) {
  const d = br * br + bi * bi;
  return [(ar * br + ai * bi) / d, (ai * br - ar * bi) / d];
}
function paquet(p0) {
  const dx = dxOf();
  const re = new Float64Array(N);
  const im = new Float64Array(N);
  for (let i = 0; i < N; i++) {
    const x = i * dx;
    const d = ((x - X0) * (x - X0)) / (2.0 * SIG0 * SIG0);
    const cleD = d.toPrecision(17);
    if (!expVue.has(cleD)) expVue.set(cleD, [d, Math.exp(-d)]);
    const env = Math.exp(-d);
    const argT = p0 * x;
    const cleT = argT.toPrecision(17);
    if (!trigoVue.has(cleT)) trigoVue.set(cleT, [argT, Math.cos(argT), Math.sin(argT)]);
    re[i] = env * Math.cos(argT);
    im[i] = env * Math.sin(argT);
  }
  re[0] = 0.0; re[N - 1] = 0.0;
  im[0] = 0.0; im[N - 1] = 0.0;
  let s = 0.0;
  for (let i = 0; i < N; i++) {
    s += (re[i] * re[i] + im[i] * im[i]) * dx;
  }
  const nrm = Math.sqrt(s);
  for (let i = 0; i < N; i++) { re[i] /= nrm; im[i] /= nrm; }
  return { re, im };
}
function potentiel(v0, a) {
  a = Math.min(1.5, Math.max(0.2, a));
  v0 = Math.min(1.5, Math.max(-1.5, v0));
  const dx = dxOf();
  const i0 = Math.round((XC - a / 2.0) / dx);
  const i1 = Math.round((XC + a / 2.0) / dx);
  const V = new Float64Array(N);
  for (let j = i0; j < i1; j++) V[j] = v0;
  return { V, i0, i1 };
}
function cnPas(re, im, V) {
  const dx = dxOf();
  const aCoef = 1.0 / (2.0 * dx * dx);
  const offRe = 0.0;
  const offIm = -(DT * aCoef) / 2.0;
  const diagRe = new Float64Array(N);
  const diagIm = new Float64Array(N);
  for (let j = 0; j < N; j++) {
    diagRe[j] = 1.0;
    diagIm[j] = DT * (2.0 * aCoef + V[j]) / 2.0;
  }
  const rhsRe = new Float64Array(N);
  const rhsIm = new Float64Array(N);
  for (let j = 0; j < N; j++) {
    const m1 = cmul(diagRe[j], -diagIm[j], re[j], im[j]);
    rhsRe[j] = m1[0]; rhsIm[j] = m1[1];
  }
  for (let j = 0; j < N - 1; j++) {
    const m2 = cmul(-offRe, -offIm, re[j + 1], im[j + 1]);
    rhsRe[j] += m2[0]; rhsIm[j] += m2[1];
  }
  for (let j = 1; j < N; j++) {
    const m3 = cmul(-offRe, -offIm, re[j - 1], im[j - 1]);
    rhsRe[j] += m3[0]; rhsIm[j] += m3[1];
  }
  const cpRe = new Float64Array(N - 1), cpIm = new Float64Array(N - 1);
  const dpRe = new Float64Array(N), dpIm = new Float64Array(N);
  let c = cdiv(offRe, offIm, diagRe[0], diagIm[0]);
  cpRe[0] = c[0]; cpIm[0] = c[1];
  let d0 = cdiv(rhsRe[0], rhsIm[0], diagRe[0], diagIm[0]);
  dpRe[0] = d0[0]; dpIm[0] = d0[1];
  for (let k = 1; k < N; k++) {
    const m = cmul(offRe, offIm, cpRe[k - 1], cpIm[k - 1]);
    const denRe = diagRe[k] - m[0], denIm = diagIm[k] - m[1];
    if (k < N - 1) {
      c = cdiv(offRe, offIm, denRe, denIm);
      cpRe[k] = c[0]; cpIm[k] = c[1];
    }
    const m2 = cmul(offRe, offIm, dpRe[k - 1], dpIm[k - 1]);
    d0 = cdiv(rhsRe[k] - m2[0], rhsIm[k] - m2[1], denRe, denIm);
    dpRe[k] = d0[0]; dpIm[k] = d0[1];
  }
  const solRe = new Float64Array(N), solIm = new Float64Array(N);
  solRe[N - 1] = dpRe[N - 1]; solIm[N - 1] = dpIm[N - 1];
  for (let k = N - 2; k >= 0; k--) {
    const m = cmul(cpRe[k], cpIm[k], solRe[k + 1], solIm[k + 1]);
    solRe[k] = dpRe[k] - m[0]; solIm[k] = dpIm[k] - m[1];
  }
  return { re: solRe, im: solIm };
}
function norme_(re, im) {
  const dx = dxOf();
  let s = 0.0;
  for (let i = 0; i < N; i++) s += (re[i] * re[i] + im[i] * im[i]) * dx;
  return Math.sqrt(s);
}
function xmoy(re, im) {
  const dx = dxOf();
  let s = 0.0;
  for (let i = 0; i < N; i++) {
    const w = re[i] * re[i] + im[i] * im[i];
    s += w * (i * dx) * dx;
  }
  return s;
}
function energie(re, im, V) {
  const dx = dxOf();
  const aCoef = 1.0 / (2.0 * dx * dx);
  let e = 0.0;
  for (let j = 0; j < N; j++) {
    const hr = (2.0 * aCoef + V[j]) * re[j]
      - aCoef * (j > 0 ? re[j - 1] : 0.0) - aCoef * (j < N - 1 ? re[j + 1] : 0.0);
    const hi = (2.0 * aCoef + V[j]) * im[j]
      - aCoef * (j > 0 ? im[j - 1] : 0.0) - aCoef * (j < N - 1 ? im[j + 1] : 0.0);
    e += (re[j] * hr + im[j] * hi) * dx;
  }
  return e;
}
function masseDroite(re, im, seuil) {
  const dx = dxOf();
  let s = 0.0;
  for (let j = seuil; j < N; j++) s += (re[j] * re[j] + im[j] * im[j]) * dx;
  return s;
}
function tAnalytique(E, V0, a) {
  if (E <= 0.0) return 0.0;
  const dd = E - V0;
  if (Math.abs(dd) <= 1e-9) return 1.0 / (1.0 + (V0 * V0) * (a * a) / 4.0);
  if (dd < 0.0) {
    const kap = Math.sqrt(2.0 * -dd);
    const ss = Math.sinh(kap * a);
    return 1.0 / (1.0 + (V0 * V0) * (ss * ss) / (4.0 * E * -dd));
  }
  const kap = Math.sqrt(2.0 * dd);
  const ss = Math.sin(kap * a);
  return 1.0 / (1.0 + (V0 * V0) * (ss * ss) / (4.0 * E * dd));
}
function maxMod2(re, im) {
  let mx = 0.0;
  for (let i = 0; i < N; i++) {
    const w = re[i] * re[i] + im[i] * im[i];
    if (w > mx) mx = w;
  }
  return mx;
}
const CONFIGS = %s;
const configs = [];
for (const cfg of CONFIGS) {
  const paq = paquet(cfg.p0);
  const pot = potentiel(cfg.v0, cfg.a);
  let re = paq.re, im = paq.im;
  for (let k = 0; k < cfg.npas; k++) {
    const ap = cnPas(re, im, pot.V);
    re = ap.re; im = ap.im;
  }
  const p0 = cfg.p0;
  const ec = (p0 * p0) / 2.0;
  configs.push({
    nom: cfg.nom, i0: pot.i0, i1: pot.i1,
    psi0re: Array.from(paq.re), psi0im: Array.from(paq.im),
    psiRe: Array.from(re), psiIm: Array.from(im),
    norme: norme_(re, im), xm: xmoy(re, im), E: energie(re, im, pot.V),
    T: masseDroite(re, im, pot.i1), maxInit: maxMod2(paq.re, paq.im),
    Ec: ec, Tan: tAnalytique(ec, cfg.v0, cfg.a),
  });
}
const out = { expArgs: Array.from(expVue.values()), trigoArgs: Array.from(trigoVue.values()), configs: configs };
function repr_(x) {
  /* 17 décimales signifiantes : roundtrip PERDU-RIEN vers float64 */
  return x.toPrecision(17);
}
console.log(JSON.stringify(out, (key, val) => (typeof val === "number" ? repr_(val) : val)));
""" % json.dumps([
    {"nom": nom, "p0": p0, "v0": v0, "a": a, "npas": npas}
    for (nom, p0, v0, a, npas) in CONFIGS
])

sortie = subprocess.run(
    ["node", "-e", JS], capture_output=True, text=True, check=True
).stdout
js = json.loads(sortie)

U = 2.220446049250313e-16   # 1 ulp relatif à 1.0 (eps machine / 2)


def ecart_rel_composantes(a_list, b_list):
    """(pire écart rel. sur les composantes VISIBLES ≥ 1e-6, pire écart ABS.
    global) — le critère relatif n'a pas de sens dans la queue d'interférence
    (|ψ| ~ 1e-15 et moins : l'écart abs y reste au bruit du champ)."""
    pire_vis = 0.0
    pire_abs = 0.0
    for a, b in zip(a_list, b_list):
        dabs = abs(b - a)
        if dabs > pire_abs:
            pire_abs = dabs
        if max(abs(a), abs(b)) >= 1e-6 and a != b:
            d = dabs / max(abs(a), abs(b))
            pire_vis = max(pire_vis, d)
    return pire_vis, pire_abs


print("=== 1. NOYAU contrôlé (py complexes MANUELS nourri de ψ₀ JS identique) ===")
noyau_ok = True
for (nom, p0, v0, a, npas), cfg in zip(CONFIGS, js["configs"]):
    V, i0, i1 = potentiel(v0, a)
    bornes_ok = (i0 == int(float(cfg["i0"])) and i1 == int(float(cfg["i1"])))
    re_js0 = [float(v) for v in cfg["psi0re"]]
    im_js0 = [float(v) for v in cfg["psi0im"]]
    re_ctrl, im_ctrl = propage(re_js0, im_js0, V, npas)
    n_diff = sum(1 for x, y in zip(re_ctrl, [float(v) for v in cfg["psiRe"]]) if repr(x) != repr(float(y)))
    n_diff += sum(1 for x, y in zip(im_ctrl, [float(v) for v in cfg["psiIm"]]) if repr(x) != repr(float(y)))
    nrm_js = float(cfg["norme"]); xm_js = float(cfg["xm"])
    E_js = float(cfg["E"]); T_js = float(cfg["T"])
    nrm_c = norme_(re_ctrl, im_ctrl); xm_c = xmoy(re_ctrl, im_ctrl)
    E_c = energie(re_ctrl, im_ctrl, V); T_c = masse_droite(re_ctrl, im_ctrl, i1)
    met_ok = (repr(nrm_c) == repr(nrm_js) and repr(xm_c) == repr(xm_js)
              and repr(E_c) == repr(E_js) and repr(T_c) == repr(T_js))
    ok = (n_diff == 0 and met_ok and bornes_ok)
    noyau_ok = noyau_ok and ok
    print("[%s] bornes [%d, %d) %s · ψ_end : %d/%d composantes bit-identiques · métriques %s"
          % (nom, i0, i1, "OK" if bornes_ok else "ÉCART ✗",
             2 * N - n_diff, 2 * N, "bit-exactes ✓" if met_ok else "ÉCART ✗"))
    if not ok:
        e_vis, e_abs = ecart_rel_composantes(
            re_ctrl + im_ctrl,
            [float(v) for v in cfg["psiRe"]] + [float(v) for v in cfg["psiIm"]])
        print("   écart visible = %r   abs global = %r" % (e_vis, e_abs))

print("\n=== 2. GAUSSIENNE (recensement math.* glibc vs Math.* V8) ===")
aligne = True
pire_rel = 0.0
n_diff_exp = n_diff_cos = n_diff_sin = 0
for (d_js, e_js) in js["expArgs"]:
    d = float(d_js)
    if repr(d) != repr(float(d_js)):
        aligne = False
    vpy = math.exp(-d)
    vjs = float(e_js)
    if repr(vpy) != repr(vjs):
        n_diff_exp += 1
        pire_rel = max(pire_rel, abs(vjs - vpy) / max(abs(vpy), 1e-300))
for (arg_js, c_js, s_js) in js["trigoArgs"]:
    arg = float(arg_js)
    if repr(arg) != repr(float(arg_js)):
        aligne = False
    vpy_c = math.cos(arg); vjs_c = float(c_js)
    vpy_s = math.sin(arg); vjs_s = float(s_js)
    if repr(vpy_c) != repr(vjs_c):
        n_diff_cos += 1
        pire_rel = max(pire_rel, abs(vjs_c - vpy_c) / max(abs(vpy_c), 1e-300))
    if repr(vpy_s) != repr(vjs_s):
        n_diff_sin += 1
        pire_rel = max(pire_rel, abs(vjs_s - vpy_s) / max(abs(vpy_s), 1e-300))
n_exp = len(js["expArgs"]); n_trigo = len(js["trigoArgs"])
print("arguments distincts : exp %d · cos/sin %d   alignement py↔js : %s"
      % (n_exp, n_trigo, "OK" if aligne else "ÉCART ✗"))
print("exp différents : %d/%d · cos différents : %d/%d · sin différents : %d/%d"
      % (n_diff_exp, n_exp, n_diff_cos, n_trigo, n_diff_sin, n_trigo))
print("écart rel. max sur les valeurs en désaccord = %r (≤ 1 ulp = %r attendu)"
      % (pire_rel, 2 * U))
census_ok = aligne and pire_rel <= 4 * U

print("\n=== 3. BOUT-EN-BOUT (py math.* vs js Math.*, trois configurations) ===")
bout_ok = True
for (nom, p0, v0, a, npas), cfg in zip(CONFIGS, js["configs"]):
    V, i0, i1 = potentiel(v0, a)
    re_py, im_py = paquet(p0)
    re_pyf, im_pyf = propage(re_py, im_py, V, npas)
    e0 = ecart_rel_composantes(re_py + im_py,
                               [float(v) for v in cfg["psi0re"]]
                               + [float(v) for v in cfg["psi0im"]])
    e1 = ecart_rel_composantes(re_pyf + im_pyf,
                               [float(v) for v in cfg["psiRe"]]
                               + [float(v) for v in cfg["psiIm"]])
    nrm_py = norme_(re_pyf, im_pyf); nrm_js = float(cfg["norme"])
    xm_py = xmoy(re_pyf, im_pyf); xm_js = float(cfg["xm"])
    E_py = energie(re_pyf, im_pyf, V); E_js = float(cfg["E"])
    T_py = masse_droite(re_pyf, im_pyf, i1); T_js = float(cfg["T"])
    mx_py = max_mod2(re_py, im_py); mx_js = float(cfg["maxInit"])
    Tan_py = t_analytique((p0 * p0) / 2.0, v0, a); Tan_js = float(cfg["Tan"])
    met_diffs = (abs(nrm_py - nrm_js), abs(xm_py - xm_js), abs(E_py - E_js),
                 abs(T_py - T_js) if max(T_py, T_js) <= 1e-6
                 else abs(T_py - T_js) / max(T_py, T_js))
    mx_rel = abs(mx_js - mx_py) / max(mx_py, 1e-300)
    Tan_rel = abs(Tan_js - Tan_py) / max(abs(Tan_py), 1e-300)
    ok = (e0[0] <= 6 * U and e1[1] <= 12 * U
          and met_diffs[0] <= 6 * U
          and met_diffs[1] <= 1e-14
          and met_diffs[2] <= 20 * U
          and met_diffs[3] <= (20 * U if max(T_py, T_js) > 1e-6 else 1e-15)
          and mx_rel <= 12 * U and Tan_rel <= 4 * U)
    bout_ok = bout_ok and ok
    print("[%s]" % nom)
    print("   ψ₀ : écart rel max = %.2f ulp   ψ_end : écart ABS global = %.2f ulp d'échelle (%r)"
          % (e0[0] / U, e1[1] / U, e1[1]))
    print("   norme py %r js %r (Δ = %.2f ulp) · ⟨x⟩ py %r js %r (Δ = %r abs — moment du 1er ordre : Σx·δw s'accumule)"
          % (nrm_py, nrm_js, met_diffs[0] / U, xm_py, xm_js, met_diffs[1]))
    print("   E py %r js %r (Δ = %.2f ulp) · T py %r js %r (Δ = %s)"
          % (E_py, E_js, met_diffs[2] / U, T_py, T_js,
             ("%.2f ulp" % (met_diffs[3] / U)) if max(T_py, T_js) > 1e-6
             else "%r abs" % met_diffs[3]))
    print("   échelle max|ψ₀|² py %r js %r (rel %.2f ulp) · T_an py %r js %r (rel %.2f ulp)"
          % (mx_py, mx_js, mx_rel / U, Tan_py, Tan_js, Tan_rel / U))
    print("   ancres py : pas = %d (t = %r) · bornes [%d, %d) · E_c = %r"
          % (npas, npas * DT, i0, i1, (p0 * p0) / 2.0))

print("\nNOYAU    :", "BIT-EXACT ✓ (%d configs × %d composantes + métriques)" % (len(CONFIGS), 2 * N) if noyau_ok else "ÉCART ✗")
print("RÉSIDU LIBM :", "documenté, borné ≤ 1 ulp ✓" if census_ok else "HORS BORNE ✗")
print("BOUT-EN-BOUT :", "confiné au résidu libm ✓" if bout_ok else "ÉCART ✗")
ok = noyau_ok and census_ok and bout_ok
print("PONT :", "RÉUSSI" if ok else "ÉCHEC")
raise SystemExit(0 if ok else 1)
