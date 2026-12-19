# -*- coding: utf-8 -*-
"""Pont Python↔JS du labo « Circuit quantique en direct » (Ch. 11).

Le noyau JS n'utilise AUCUNE fonction transcendante : multiplication
complexe MANUELLE (cmul11 : ar·br − ai·bi, ar·bi + ai·br) et Math.sqrt
seulement (s = Math.sqrt(0.5), norme, concurrence) — sqrt est exactement
arrondi IEEE 754, identique glibc↔V8 : le pont est donc PROUVÉ BIT-EXACT
sur tout le bout-en-bout, sans résidu libm à recenser (contrairement au
Ch. 10 où exp/cos/sin laissaient un résidu ≤ 1 ulp).

Trois sections mesurées :
  1. NOYAU (bit-exact attendu) : le noyau JS est EXTRAIT VERBATIM de
     app/app.js (de « const LAB11_S » à la fin de calculeLab11 — zéro
     ressaisie possible), tourné sous node sur les DIX scénarios figés ;
     le miroir Python (mêmes formules, mêmes ORDRES d'opérations) tourne
     sur les mêmes scénarios : etat re/im (8 valeurs), probs (4),
     marginales (2), norme, concurrence, ecart_bell (3) — 17 valeurs ×
     10 scénarios comparées AU BIT (repr float64).
  2. ANCRES (valeurs figées de SPEC_CH11.md §7) : revérifiées au bit sur
     le miroir Python (Bell exacte, HSH, long, uniforme, produit, ZZ H…).
  3. CONVENTION s : Math.sqrt(0.5) = 0.7071067811865476 bit-identique des
     deux côtés, et le PIÈGE 1/√2 = 0.7071067811865475 (1 ulp) documenté ;
     le noyau ne doit contenir AUCUNE fonction transcendante.

Usage : python3 tools/pont_labo11.py   (code de retour 0 = pont réussi)
"""
import json
import math
import pathlib
import subprocess

RACINE = pathlib.Path(__file__).resolve().parents[1]

# Les DIX scénarios figés de la SPEC (§3 labo / §7 pont) — dans l'ordre :
SCENARIOS = [
    ("defaut", "défaut Bell Φ⁺", ["H:0", "C:0>1"]),
    ("hseul", "H seul (produit séparable)", ["H:0"]),
    ("inverse", "CNOT à rôles inversés (inopérant)", ["H:0", "C:1>0"]),
    ("hsh", "H·S·H (interférence de phase)", ["H:0", "S:0", "H:0"]),
    ("vide", "circuit vide", []),
    ("long", "X:0, H:1, S:1, C:0>1 (4 portes)", ["X:0", "H:1", "S:1", "C:0>1"]),
    ("psi", "Bell Ψ⁺", ["X:1", "H:0", "C:0>1"]),
    ("unif", "superposition uniforme", ["H:0", "H:1"]),
    ("prod", "produit séparable H:0 ⊗ X:1", ["H:0", "X:1"]),
    ("zzh", "Z@Z = I puis H", ["Z:0", "Z:1", "H:0"]),
]

S = math.sqrt(0.5)  # 0.7071067811865476 — la convention du chapitre

# ----------------------------------------- miroir Python (mêmes formules)
def cmul11(ar, ai, br, bi):
    return (ar * br - ai * bi, ar * bi + ai * br)


LAB11_S = math.sqrt(0.5)  # JAMAIS 1 / math.sqrt(2) = 0.7071067811865475
LAB11_PORTES = {
    "X": [0, 0, 1, 0, 1, 0, 0, 0],
    "Z": [1, 0, 0, 0, 0, 0, -1, 0],
    "H": [LAB11_S, 0, LAB11_S, 0, LAB11_S, 0, -LAB11_S, 0],
    "Y": [0, 0, 0, -1, 0, 1, 0, 0],
    "S": [1, 0, 0, 0, 0, 0, 0, 1],
    "Sd": [1, 0, 0, 0, 0, 0, 0, -1],  # adjointe de S : interne, jamais posée
}


def porte_lab11(re, im, g, q):
    masque = 1 << (1 - q)
    for i in range(4):
        j = i | masque
        if j == i:
            continue
        t0 = cmul11(g[0], g[1], re[i], im[i])
        t1 = cmul11(g[2], g[3], re[j], im[j])
        t2 = cmul11(g[4], g[5], re[i], im[i])
        t3 = cmul11(g[6], g[7], re[j], im[j])
        re[i] = t0[0] + t1[0]; im[i] = t0[1] + t1[1]
        re[j] = t2[0] + t3[0]; im[j] = t2[1] + t3[1]


def cnot_lab11(re, im, c, t):
    if c == 0 and t == 1:
        i, j = 2, 3
    else:
        i, j = 1, 3
    re[i], re[j] = re[j], re[i]
    im[i], im[j] = im[j], im[i]


def calcule_lab11(circuit):
    re = [1.0, 0.0, 0.0, 0.0]
    im = [0.0, 0.0, 0.0, 0.0]
    for op in circuit:
        if op[0] == "C":
            cnot_lab11(re, im, int(op[2]), int(op[4]))
        else:
            porte_lab11(re, im, LAB11_PORTES[op[0]], int(op[2]))
    p = [
        re[0] * re[0] + im[0] * im[0],
        re[1] * re[1] + im[1] * im[1],
        re[2] * re[2] + im[2] * im[2],
        re[3] * re[3] + im[3] * im[3],
    ]
    norme = math.sqrt(p[0] + p[1] + p[2] + p[3])
    marg = [p[0] + p[1], p[0] + p[2]]
    c03 = cmul11(re[0], im[0], re[3], im[3])
    c12 = cmul11(re[1], im[1], re[2], im[2])
    dr = c03[0] - c12[0]; di = c03[1] - c12[1]
    conc = 2 * math.sqrt(dr * dr + di * di)
    phi = [LAB11_S, 0.0, 0.0, LAB11_S]
    ecart = 0.0
    for k in range(4):
        d = math.sqrt((re[k] - phi[k]) * (re[k] - phi[k]) + im[k] * im[k])
        if d > ecart:
            ecart = d
    return {"re": re, "im": im, "p": p, "norme": norme, "marg": marg,
            "conc": conc, "ecart": ecart, "nb": len(circuit)}


# ------------------------------------------------- extraction du noyau JS
src = (RACINE / "app" / "app.js").read_text(encoding="utf-8")
DEBUT = "const LAB11_S = Math.sqrt(0.5)"
FIN = "return { re, im, p, norme, marg, conc, ecart, nb: circuit.length };\n}"
i0 = src.find(DEBUT)
i1 = src.find(FIN)
if i0 < 0 or i1 < 0 or i1 < i0:
    raise SystemExit("PONT : ÉCHEC — noyau JS introuvable dans app/app.js "
                     "(marqueurs « %s » / « return { re, im, p, ... } »)" % DEBUT[:28])
noyau_js = src[i0:i1 + len(FIN)]

INTERDITES = ["Math.exp", "Math.log", "Math.sin", "Math.cos", "Math.tan",
              "Math.pow", "Math.atan", "Math.asin", "Math.acos", "Math.sinh",
              "Math.cosh", "Math.tanh", "Math.log2", "Math.log10", "Math.cbrt",
              "Math.hypot", "Math.round", "Math.abs"]
trouvees = [f for f in INTERDITES if f in noyau_js]
n_sqrt = noyau_js.count("Math.sqrt")

JS_DRIVER = """
const SCENARIOS = %s;
const out = [];
for (const sc of SCENARIOS) {
  const d = calculeLab11(sc.ops);
  out.push({ cle: sc.cle, nb: d.nb, re: d.re, im: d.im, p: d.p,
             norme: d.norme, marg: d.marg, conc: d.conc, ecart: d.ecart });
}
const conv = { sqrt05: Math.sqrt(0.5), unSsurRacine2: 1 / Math.sqrt(2) };
function repr_(x) { return x.toPrecision(17); }
console.log(JSON.stringify({ scenarios: out, conv: conv },
  (key, val) => (typeof val === "number" ? repr_(val) : val)));
""" % json.dumps([{"cle": cle, "ops": ops} for (cle, _, ops) in SCENARIOS])

sortie = subprocess.run(
    ["node", "-e", noyau_js + "\n" + JS_DRIVER],
    capture_output=True, text=True, check=True,
).stdout
js = json.loads(sortie)

U = 2.220446049250313e-16   # 1 ulp relatif à 1.0 (eps machine / 2)

print("=== 1. NOYAU (JS extrait verbatim de app/app.js vs miroir Python) ===")
print("noyau JS extrait : %d caractères · fonctions transcendantes trouvées : %s · Math.sqrt ×%d"
      % (len(noyau_js), trouvees if trouvees else "AUCUNE ✓", n_sqrt))
noyau_ok = not trouvees
for (cle, nom, ops) in SCENARIOS:
    cfg = next(c for c in js["scenarios"] if c["cle"] == cle)
    py = calcule_lab11(ops)
    paires = (
        [("re[%d]" % k, py["re"][k], float(cfg["re"][k])) for k in range(4)]
        + [("im[%d]" % k, py["im"][k], float(cfg["im"][k])) for k in range(4)]
        + [("p[%d]" % k, py["p"][k], float(cfg["p"][k])) for k in range(4)]
        + [("marg[0]", py["marg"][0], float(cfg["marg"][0])),
           ("marg[1]", py["marg"][1], float(cfg["marg"][1])),
           ("norme", py["norme"], float(cfg["norme"])),
           ("conc", py["conc"], float(cfg["conc"])),
           ("ecart", py["ecart"], float(cfg["ecart"]))]
    )
    diffs = [etq for (etq, a, b) in paires if repr(a) != repr(b)]
    nb_ok = py["nb"] == int(float(cfg["nb"]))
    ok = (not diffs) and nb_ok
    noyau_ok = noyau_ok and ok
    print("[%s] %s : %d/17 valeurs bit-identiques · nb %d ✓"
          % (cle, nom, 17 - len(diffs), py["nb"]))
    if diffs:
        for etq in diffs:
            a = dict((e, (a, b)) for (e, a, b) in paires)[etq]
            print("   ÉCART ✗ %s : py %r vs js %r" % (etq, a[0], a[1]))

print("\n=== 2. ANCRES figées (SPEC_CH11.md §7, revérifiées au bit sur le miroir) ===")
ANCRES = {
    "defaut": {"re": [S, 0.0, 0.0, S], "im": [0.0, 0.0, 0.0, 0.0],
               "p": [0.5000000000000001, 0.0, 0.0, 0.5000000000000001],
               "marg": [0.5000000000000001, 0.5000000000000001],
               "norme": 1.0, "conc": 1.0000000000000002, "ecart": 0.0},
    "hseul": {"re": [S, 0.0, S, 0.0], "im": [0.0, 0.0, 0.0, 0.0],
              "p": [0.5000000000000001, 0.0, 0.5000000000000001, 0.0],
              "marg": [0.5000000000000001, 1.0000000000000002],
              "norme": 1.0, "conc": 0.0, "ecart": S},
    "hsh": {"p": [0.5000000000000002, 0.0, 0.5000000000000002, 0.0],
            "norme": 1.0000000000000002},
    "vide": {"re": [1.0, 0.0, 0.0, 0.0], "im": [0.0, 0.0, 0.0, 0.0],
             "p": [1.0, 0.0, 0.0, 0.0], "marg": [1.0, 1.0],
             "norme": 1.0, "conc": 0.0, "ecart": S, "nb": 0},
    "long": {"re": [0.0, 0.0, 0.0, S], "im": [0.0, 0.0, S, 0.0],
             "marg": [0.0, 0.5000000000000001], "norme": 1.0},
    "psi": {"re": [0.0, S, S, 0.0], "im": [0.0, 0.0, 0.0, 0.0],
            "conc": 1.0000000000000002},
    "unif": {"p": [0.2500000000000001] * 4,
             "marg": [0.5000000000000002, 0.5000000000000002],
             "norme": 1.0000000000000002, "conc": 0.0},
    "prod": {"re": [0.0, S, 0.0, S], "im": [0.0, 0.0, 0.0, 0.0],
             "marg": [0.5000000000000001, 0.0], "conc": 0.0},
    "zzh": {"re": [S, 0.0, S, 0.0], "im": [0.0, 0.0, 0.0, 0.0]},
}
ancres_ok = True
for cle, attendu in ANCRES.items():
    ops = next(o for (c, _, o) in SCENARIOS if c == cle)
    py = calcule_lab11(ops)
    bad = []
    for etq, val in attendu.items():
        if etq == "nb":
            if py["nb"] != val:
                bad.append(etq)
        elif isinstance(val, list):
            for k, v in enumerate(val):
                if py[etq][k] != v:
                    bad.append("%s[%d] py %r ≠ %r" % (etq, k, py[etq][k], v))
        elif py[etq] != val:
            bad.append("%s py %r ≠ %r" % (etq, py[etq], val))
    ancres_ok = ancres_ok and not bad
    print("[%s] ancres : %s" % (cle, "TOUTES au bit ✓" if not bad else "ÉCART ✗ " + " · ".join(bad)))

print("\n=== 3. CONVENTION s (racine carrée, PAS 1/√2) ===")
s_js = float(js["conv"]["sqrt05"])
sjs2 = float(js["conv"]["unSsurRacine2"])
conv_ok = (repr(S) == repr(s_js) == repr(LAB11_S)
           and repr(S) == repr(math.sqrt(0.5))
           and S != sjs2
           and repr(sjs2) == repr(1 / math.sqrt(2)))
print("s = sqrt(0.5) : py %r · js %r — bit-identiques : %s"
      % (S, s_js, "✓" if repr(S) == repr(s_js) else "ÉCART ✗"))
print("piège 1/√2   : py %r · js %r (1 ulp SOUS s, bien DIFFÉRENT : %s)"
      % (1 / math.sqrt(2), sjs2, "✓" if S != sjs2 else "✗"))

ok = noyau_ok and ancres_ok and conv_ok
print("\nNOYAU      :", "BIT-EXACT ✓ (10 scénarios × 17 valeurs, zéro transcendante)" if noyau_ok else "ÉCART ✗")
print("ANCRES     :", "figées revérifiées ✓" if ancres_ok else "ÉCART ✗")
print("CONVENTION :", "s = sqrt(0.5) des deux côtés ✓" if conv_ok else "ÉCART ✗")
print("PONT :", "RÉUSSI" if ok else "ÉCHEC")
raise SystemExit(0 if ok else 1)
