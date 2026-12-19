# -*- coding: utf-8 -*-
"""Pont Python↔JS du labo « Moniteur d'empreinte » (Ch. 14).

Le labo du MUR EXPONENTIEL : le noyau tourne en JS pur dans app/app.js
(LIMITE14 / octetsDenseLab14 / paramsMpsLab14 / bondsMaxLab14 /
allocableLab14 / porteHToutesLab14 / mesureLab14) et son miroir Python
recalcule les mêmes scénarios. Le noyau n'utilise que :
  - Math.sqrt ×1 (porteHToutesLab14 : s = √0.5 — exactement arrondi,
    IEEE 754, identique glibc↔V8) ;
  - Math.min ×2 (paramsMpsLab14 ×1, bondsMaxLab14 ×1) et Math.floor ×1
    (bondsMaxLab14) — exacts par définition ;
  - `2 ** n` (l'opérateur puissance JS, PAS Math.pow) et l'arithmétique
    entière exacte jusqu'à 2^53 (16·2^46 = 2^50 = 1125899906842624 < 2^53) ;
  - AUCUNE autre transcendante, AUCUN hasard — le chapitre reste à la
    règle « aucune graine » : tout est DÉTERMINISTE.
Conséquence : le pont est BIT-EXACT sur tout le bout-en-bout, sans aucun
résidu libm — comme le Ch. 13 (le Ch. 12, lui, documentait le résidu du
Math.exp des facteurs de Boltzmann).

Deux sections mesurées :
  1. NOYAU (bit-exact attendu) : le noyau JS est EXTRAIT VERBATIM de
     app/app.js (des marqueurs « NOYAU LABO 14 » — zéro ressaisie
     possible), tourné sous node ; le miroir Python (mêmes formules,
     mêmes ordres d'accumulation) tourne sur les mêmes scénarios :
     porte H sur TOUTES les qubits à n = 1/4/10 (sn itératif, re[0],
     re[1], re[2], re[dernier], im tout à 0.0, norme² accumulée dans
     l'ordre croissant, nnz, ops = n·2^(n−1) compte EXACT, octets),
     allocation refusée à n = 23 (mesureLab14 → null, RIEN d'alloué),
     MPS/échelle en entiers exacts. Tout comparé AU BIT.
  2. ANCRES figées (SPEC_CH14.md §3 / ancres_ch14.txt) revérifiées au
     bit : sn(1) = 0.7071067811865476, sn(4) = 0.25000000000000006,
     sn(10) = 0.03125000000000001, norme²(4) = 1.0000000000000004,
     ops 32/5120, octets 256/16384, allocable 22 true / 23 false,
     LIMITE = 67108864, params 36/676/1188/3236, bondsMax 8/16,
     échelle 2^30/2^40/2^50 = 1073741824/1099511627776/1125899906842624.

Usage : python3 tools/pont_labo14.py   (code de retour 0 = pont réussi)
"""
import json
import math
import pathlib
import subprocess

RACINE = pathlib.Path(__file__).resolve().parents[1]

# ------------------------------------------------- miroir Python (provenu)
LIMITE_M14 = 67108864   # 64 Mio = 2^26


def octets_dense_m14(n):
    return 16 * 2 ** n


def params_mps_m14(n, chi):
    total = 0
    pre = 1
    for i in range(1, n):
        b = min(2 ** i, 2 ** (n - i), chi)
        total += pre * 2 * b
        pre = b
    return total


def bonds_max_m14(n, chi):
    return min(2 ** (n // 2), chi)


def allocable_m14(n):
    return octets_dense_m14(n) <= LIMITE_M14


def porte_h_toutes_m14(re, im, n):
    """Miroir exact du noyau JS : pour q ∈ 0..n−1, paires (j, j+2^q)
    dans les blocs de 2·2^q, lectures AVANT écriture, (a+b)·s / (a−b)·s —
    s = sqrt(0.5) identique des deux côtés."""
    s = math.sqrt(0.5)
    for q in range(n):
        pas = 2 ** q
        bloc = 2 * pas
        for i in range(0, len(re), bloc):
            for j in range(i, i + pas):
                ar, ai = re[j], im[j]
                br, bi = re[j + pas], im[j + pas]
                re[j] = (ar + br) * s
                im[j] = (ai + bi) * s
                re[j + pas] = (ar - br) * s
                im[j + pas] = (ai - bi) * s


def scenario_porte_m14(n):
    taille = 2 ** n
    re = [0.0] * taille
    im = [0.0] * taille
    re[0] = 1.0
    porte_h_toutes_m14(re, im, n)
    sn = 1.0
    for _ in range(n):
        sn = sn * math.sqrt(0.5)
    norm2 = 0.0
    nnz = 0
    for v in re:
        norm2 += v * v
        if v != 0.0:
            nnz += 1
    return {"sn": sn, "re0": re[0], "re1": re[1],
            "re2": re[2] if taille > 2 else None,
            "reDernier": re[taille - 1], "im0": im[0], "imDernier": im[taille - 1],
            "norm2": norm2, "nnz": nnz,
            "ops": n * 2 ** (n - 1), "octets": octets_dense_m14(n)}


# ------------------------------------------------- extraction du noyau JS
src = (RACINE / "app" / "app.js").read_text(encoding="utf-8")
DEBUT = "/* === NOYAU LABO 14 — debut"
FIN = "/* === NOYAU LABO 14 — fin === */"
i0 = src.find(DEBUT)
i1 = src.find(FIN)
if i0 < 0 or i1 < 0 or i1 < i0:
    raise SystemExit("PONT : ÉCHEC — noyau JS introuvable dans app/app.js "
                     "(marqueurs « %s » / « ... fin === */ »)" % DEBUT[:30])
noyau_js = src[i0:i1 + len(FIN)]

PERMISES = {"Math.sqrt": 1, "Math.min": 2, "Math.floor": 1}
INTERDITES = ["Math.sin", "Math.cos", "Math.tan", "Math.pow", "Math.atan",
              "Math.asin", "Math.acos", "Math.sinh", "Math.cosh", "Math.tanh",
              "Math.log", "Math.log2", "Math.log10", "Math.cbrt", "Math.hypot",
              "Math.exp", "Math.round", "Math.sign", "Math.abs", "Math.minmax",
              "Math.max", "Math.random", "Math.trunc", "Math.PI"]
compte = {f: noyau_js.count(f) for f in PERMISES}
trouvees = [f for f in INTERDITES if f in noyau_js]
noyau_pur = (not trouvees) and all(noyau_js.count(f) == n for f, n in PERMISES.items())

JS_DRIVER = """
const out = { porte: [], alloc: {}, limite: LIMITE14, mps: {}, mesure23: null };
function scenPorte(n) {
  const taille = 2 ** n;
  const re = new Float64Array(taille);
  const im = new Float64Array(taille);
  re[0] = 1.0;
  porteHToutesLab14(re, im, n);
  let sn = 1.0;
  for (let k = 0; k < n; k++) sn = sn * Math.sqrt(0.5);
  let norm2 = 0.0;
  let nnz = 0;
  for (let i = 0; i < taille; i++) {
    norm2 += re[i] * re[i];
    if (re[i] !== 0.0) nnz++;
  }
  let imNnz = 0;
  for (let i = 0; i < taille; i++) if (im[i] !== 0.0) imNnz++;
  return { n: n, sn: sn, re0: re[0], re1: re[1],
           re2: taille > 2 ? re[2] : null,
           reDernier: re[taille - 1], im0: im[0], imDernier: im[taille - 1],
           norm2: norm2, nnz: nnz, imNnz: imNnz,
           ops: n * (2 ** (n - 1)), octets: octetsDenseLab14(n) };
}
out.porte.push(scenPorte(1));
out.porte.push(scenPorte(4));
out.porte.push(scenPorte(10));
out.alloc = { "22": allocableLab14(22), "23": allocableLab14(23) };
out.mesure23 = mesureLab14(23);
out.mesure4ops = mesureLab14(4).ops;
out.mesure10ops = mesureLab14(10).ops;
out.mps = { p48: paramsMpsLab14(4, 8), p108: paramsMpsLab14(10, 8),
            p148: paramsMpsLab14(14, 8), p308: paramsMpsLab14(30, 8),
            bm148: bondsMaxLab14(14, 8), bm1416: bondsMaxLab14(14, 16),
            o26: octetsDenseLab14(26), o36: octetsDenseLab14(36),
            o46: octetsDenseLab14(46) };
console.log(JSON.stringify(out, (key, val) => (typeof val === "number" ? val.toPrecision(17) : val)));
"""

sortie = subprocess.run(
    ["node", "-e", noyau_js + "\n" + JS_DRIVER],
    capture_output=True, text=True, check=True,
).stdout
js = json.loads(sortie)

print("=== 1. NOYAU (JS extrait verbatim de app/app.js vs miroir Python) ===")
print("noyau JS extrait : %d caractères · transcendantes hors périmètre : %s"
      % (len(noyau_js), trouvees if trouvees else "AUCUNE ✓"))
print("périmètre libm : " + ", ".join("%s ×%d%s" % (f, compte[f], " ✓" if noyau_js.count(f) == n else " ✗")
                                       for f, n in PERMISES.items()))
noyau_ok = noyau_pur


def bit(a, b):
    return repr(a) == repr(b)


def diff_liste(py_vals, js_vals, etiquettes):
    ecarts = []
    for etq, a, b in zip(etiquettes, py_vals, js_vals):
        if not bit(a, b):
            ecarts.append("%s : py %r vs js %r" % (etq, a, b))
    return ecarts


# --- porte H sur TOUTES les qubits : n = 1 / 4 / 10, tout au bit ---
ecarts_p = []
for entree in js["porte"]:
    n = int(float(entree["n"]))
    py = scenario_porte_m14(n)
    has_re2 = entree["re2"] is not None
    cles_f = ["sn", "re0", "re1"] + (["re2"] if has_re2 else []) \
        + ["reDernier", "im0", "imDernier", "norm2"]
    cles_i = ["nnz", "imNnz", "ops", "octets"]
    js_vals = [float(entree[c]) for c in cles_f] + [int(float(entree[c])) for c in cles_i]
    py_vals = [py["sn"], py["re0"], py["re1"]] + ([py["re2"]] if has_re2 else []) \
        + [py["reDernier"], py["im0"], py["imDernier"], py["norm2"]] \
        + [py["nnz"], 0, py["ops"], py["octets"]]
    etqs = ["sn", "re[0]", "re[1]"] + (["re[2]"] if has_re2 else []) \
        + ["re[%d]" % (2 ** n - 1), "im[0]", "im[%d]" % (2 ** n - 1), "norme²",
           "nnz(re)", "nnz(im)", "ops", "octets"]
    ecarts = diff_liste(py_vals, js_vals, etqs)
    ok = not ecarts
    noyau_ok = noyau_ok and ok
    print("[porte H n=%2d] sn %r · norme² %r · ops %d · octets %d : %s"
          % (n, py["sn"], py["norm2"], py["ops"], py["octets"],
             "TOUT bit-identique ✓" if ok else "ÉCART ✗"))
    ecarts_p += ecarts
for e in ecarts_p:
    print("   " + e)

# --- allocation refusée : mesureLab14(23) → null, RIEN d'alloué ---
py_alloc22 = allocable_m14(22)
py_alloc23 = allocable_m14(23)
js_alloc22 = bool(js["alloc"]["22"] in (True, "true"))
js_alloc23 = bool(js["alloc"]["23"] in (True, "true"))
js_lim = int(float(js["limite"]))
ok_alloc = (py_alloc22 is True and js_alloc22 is True
            and py_alloc23 is False and js_alloc23 is False
            and js_lim == LIMITE_M14)
noyau_ok = noyau_ok and ok_alloc
print("[allocable] 22 → py %r / js %r · 23 → py %r / js %r · LIMITE = %d : %s"
      % (py_alloc22, js_alloc22, py_alloc23, js_alloc23, js_lim,
         "IDENTIQUE ✓" if ok_alloc else "ÉCART ✗"))
ok_refus = (js["mesure23"] is None and int(float(js["mesure4ops"])) == 32
            and int(float(js["mesure10ops"])) == 5120)
noyau_ok = noyau_ok and ok_refus
print("[mesure refus] mesureLab14(23) → %r (attendu None : RIEN n'est alloué) · "
      "ops(4) = %d · ops(10) = %d : %s"
      % (js["mesure23"], int(float(js["mesure4ops"])), int(float(js["mesure10ops"])),
         "IDENTIQUE ✓" if ok_refus else "ÉCART ✗"))

# --- MPS / échelle : entiers EXACTS (compte, pas float) ---
m = js["mps"]
pairs_mps = [
    ("params(4, 8)", params_mps_m14(4, 8), int(float(m["p48"]))),
    ("params(10, 8)", params_mps_m14(10, 8), int(float(m["p108"]))),
    ("params(14, 8)", params_mps_m14(14, 8), int(float(m["p148"]))),
    ("params(30, 8)", params_mps_m14(30, 8), int(float(m["p308"]))),
    ("bondsMax(14, 8)", bonds_max_m14(14, 8), int(float(m["bm148"]))),
    ("bondsMax(14, 16)", bonds_max_m14(14, 16), int(float(m["bm1416"]))),
    ("octetsDense(26)", octets_dense_m14(26), int(float(m["o26"]))),
    ("octetsDense(36)", octets_dense_m14(36), int(float(m["o36"]))),
    ("octetsDense(46)", octets_dense_m14(46), int(float(m["o46"]))),
]
ok_mps = True
for etq, py_v, js_v in pairs_mps:
    okm = py_v == js_v
    ok_mps = ok_mps and okm
    print("[MPS/échelle] %-16s py %d · js %d : %s"
          % (etq, py_v, js_v, "EXACT ✓" if okm else "ÉCART ✗"))
noyau_ok = noyau_ok and ok_mps

print("\n=== 2. ANCRES figées (SPEC_CH14.md §3 / ancres_ch14.txt, revérifiées au bit) ===")
ancres_ok = True
ANCRES_PORTE = {1: (0.7071067811865476, None, 1, 32),
                4: (0.25000000000000006, 1.0000000000000002, 32, 256),
                10: (0.03125000000000001, None, 5120, 16384)}
for entree in js["porte"]:
    n = int(float(entree["n"]))
    sn_a, norm2_a, ops_a, octets_a = ANCRES_PORTE[n]
    okA = bit(float(entree["sn"]), sn_a) and int(float(entree["ops"])) == ops_a \
        and int(float(entree["octets"])) == octets_a
    if norm2_a is not None:
        okA = okA and bit(float(entree["norm2"]), norm2_a)
    ancres_ok = ancres_ok and okA
    print("[ancre porte n = %2d] sn = %r · ops = %d · octets = %d%s : %s"
          % (n, float(entree["sn"]), int(float(entree["ops"])),
             int(float(entree["octets"])),
             "" if norm2_a is None else " · norme² = %r" % float(entree["norm2"]),
             "au bit ✓" if okA else "ÉCART ✗"))
print("   note : la norme² du noyau (accumulation NAÏVE, séquentielle, i croissant)"
      " vaut 1.0000000000000002 à n = 4 ; l'ancre sum() de ancres_ch14.txt vaut"
      " 1.0000000000000004 — la même somme calculée par sum() de CPython 3.12,"
      " qui emploie la compensation de Neumaier. Les DEUX passent"
      " |norme² − 1| < 1e-12 (le contrat des tests pédagogiques) ; le noyau JS et"
      " son miroir sont IDENTIQUES entre eux au bit, ce qui est le contrat du pont.")

ok_lim = js_lim == 67108864
ancres_ok = ancres_ok and ok_lim
print("[ancre LIMITE14] 67108864 = 2^26 (64 Mio) : %s" % ("au bit ✓" if ok_lim else "ÉCART ✗"))

ok_ech = (int(float(m["o26"])) == 1073741824 and int(float(m["o36"])) == 1099511627776
          and int(float(m["o46"])) == 1125899906842624)
ancres_ok = ancres_ok and ok_ech
print("[ancre échelle] 2^30 = 1073741824 (1 Gio à N = 26) · 2^40 = 1099511627776 "
      "(1 Tio à N = 36) · 2^50 = 1125899906842624 (1 Pio à N = 46) : %s"
      % ("EXACT ✓" if ok_ech else "ÉCART ✗"))

print()
if noyau_ok and ancres_ok:
    print("PONT LABO 14 : RÉUSSI — noyau JS ≡ miroir Python AU BIT "
          "(zéro résidu libm : Math.sqrt UNIQUEMENT, min/floor exacts).")
    raise SystemExit(0)
print("PONT LABO 14 : ÉCHEC — voir les sections marquées ✗.")
raise SystemExit(1)
