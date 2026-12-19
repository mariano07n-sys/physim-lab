# -*- coding: utf-8 -*-
"""Pont Python↔JS du labo « Banc d'essai des EDO raides » (Ch. 16).

Le laboratoire du capstone : le noyau tourne en JS pur dans app/app.js
(facteurLab16 / stableLab16 / serieLab16) et son miroir Python recalcule
les mêmes scénarios. Le noyau n'utilise que :
  - les quatre opérations IEEE 754 (+ − × ÷) et Math.abs ×1 (exact) ;
  - AUCUNE fonction transcendante (ni sqrt, ni exp, ni log), AUCUN hasard —
    le chapitre reste à la règle « aucune graine » : tout est DÉTERMINISTE.
La valeur exacte e^(−λ) affichée par le rendu (Math.exp) reste HORS du
noyau : elle est décorative et jamais comparée au bit.

Deux sections mesurées :
  1. NOYAU (bit-exact attendu) : le noyau JS est EXTRAIT VERBATIM de
     app/app.js (marqueurs « NOYAU LABO 16 » — zéro ressaisie possible),
     tourné sous node ; le miroir Python (mêmes formules, mêmes ordres
     d'accumulation) tourne sur les mêmes scénarios : cinq couples
     (λ, n) = (50, 20), (50, 10), (100, 20), (5, 20), (15, 12) — z, les
     trois facteurs R(z), les trois verdicts de stabilité et TOUTES les
     valeurs de la série y_k pour k = 0..n. Tout comparé AU BIT via
     struct.pack('>d').
  2. ANCRES figées (SPEC_CH16.md §3) revérifiées au bit : facteurs et
     suites des cinq scénarios, et les bords de stabilité (z = 2.0 stable
     pile, 2.0001 instable, Z_RK4 = 2.785293563405282 stable RK4, 2.8
     instable).

Usage : python3 tools/pont_labo16.py   (code de retour 0 = pont réussi)
"""
import json
import math
import pathlib
import struct
import subprocess

RACINE = pathlib.Path(__file__).resolve().parents[1]
Z_RK4 = 2.785293563405282

# ------------------------------------------------- miroir Python (provenu)
def facteur_m16(methode, z):
    if methode == "explicite":
        return 1.0 - z
    if methode == "rk4":
        z2 = z * z
        return 1.0 - z + z2 / 2.0 - z2 * z / 6.0 + z2 * z2 / 24.0
    if methode == "implicite":
        return 1.0 / (1.0 + z)
    return float("nan")


def stable_m16(methode, z):
    return abs(facteur_m16(methode, z)) <= 1.0


def serie_m16(lam, n, methode):
    dt = 1.0 / n
    z = lam * dt
    f = facteur_m16(methode, z)
    ys = [1.0]
    y = 1.0
    for _ in range(n):
        y *= f
        ys.append(y)
    return ys


# ------------------------------------------------- extraction du noyau JS
src = (RACINE / "app" / "app.js").read_text(encoding="utf-8")
DEBUT = "/* === NOYAU LABO 16 — debut"
FIN = "/* === NOYAU LABO 16 — fin === */"
i0 = src.find(DEBUT)
i1 = src.find(FIN)
if i0 < 0 or i1 < 0 or i1 < i0:
    raise SystemExit("PONT : ÉCHEC — noyau JS introuvable dans app/app.js "
                     "(marqueurs « %s » / « ... fin === */ »)" % DEBUT[:30])
noyau_js = src[i0:i1 + len(FIN)]

PERMISES = {"Math.abs": 1}
INTERDITES = ["Math.sqrt", "Math.sin", "Math.cos", "Math.tan", "Math.pow",
              "Math.atan", "Math.asin", "Math.acos", "Math.sinh", "Math.cosh",
              "Math.tanh", "Math.log", "Math.log2", "Math.log10", "Math.cbrt",
              "Math.hypot", "Math.exp", "Math.round", "Math.sign",
              "Math.random", "Math.trunc", "Math.PI", "Math.max", "Math.min",
              "Math.floor", "Math.ceil"]
compte = {f: noyau_js.count(f) for f in PERMISES}
trouvees = [f for f in INTERDITES if f in noyau_js]
noyau_pur = (not trouvees) and all(noyau_js.count(f) == n for f, n in PERMISES.items())

SCENARIOS = [(50, 20), (50, 10), (100, 20), (5, 20), (15, 12)]
BORDS = [0.0, 0.5, 2.0, 2.0001, 2.5, Z_RK4, 2.8, 5.0, 10.0]

JS_DRIVER = r"""
const out = {};
out.scenarios = [];
const paires = [[50, 20], [50, 10], [100, 20], [5, 20], [15, 12]];
for (const paire of paires) {
  const lam = paire[0], n = paire[1];
  const dt = 1.0 / n;
  const z = lam * dt;
  const obj = { lam: lam, n: n, z: z, methodes: {} };
  for (const m of ["explicite", "rk4", "implicite"]) {
    obj.methodes[m] = {
      f: facteurLab16(m, z),
      stable: stableLab16(m, z),
      ys: serieLab16(lam, n, m)
    };
  }
  out.scenarios.push(obj);
}
out.bords = [];
for (const z of [0.0, 0.5, 2.0, 2.0001, 2.5, 2.785293563405282, 2.8, 5.0, 10.0]) {
  const ligne = { z: z };
  for (const m of ["explicite", "rk4", "implicite"]) {
    ligne[m] = { f: facteurLab16(m, z), stable: stableLab16(m, z) };
  }
  out.bords.push(ligne);
}
console.log(JSON.stringify(out));
"""

sortie = subprocess.run(
    ["node", "-e", noyau_js + "\n" + JS_DRIVER],
    capture_output=True, text=True, check=True,
).stdout
js = json.loads(sortie)

print("=== 1. NOYAU (JS extrait verbatim de app/app.js vs miroir Python) ===")
print("noyau JS extrait : %d caractères · transcendantes hors périmètre : %s"
      % (len(noyau_js), trouvees if trouvees else "AUCUNE ✓"))
print("périmètre libm : " + ", ".join(
    "%s ×%d%s" % (f, compte[f], " ✓" if noyau_js.count(f) == n else " ✗")
    for f, n in PERMISES.items()))
noyau_ok = noyau_pur


def bit(a, b):
    return struct.pack(">d", float(a)).hex() == struct.pack(">d", float(b)).hex()


# ------------------------------------------------- comparaison des 5 scénarios
ecarts = []
for entree in js["scenarios"]:
    lam = int(entree["lam"])
    n = int(entree["n"])
    dt = 1.0 / n
    z_py = lam * dt
    if not bit(z_py, float(entree["z"])):
        ecarts.append("(λ=%d,n=%d) z : py %r vs js %r" % (lam, n, z_py, entree["z"]))
    for m in ("explicite", "rk4", "implicite"):
        f_py = facteur_m16(m, z_py)
        f_js = float(entree["methodes"][m]["f"])
        if not bit(f_py, f_js):
            ecarts.append("(λ=%d,n=%d) %s f : py %r vs js %r" % (lam, n, m, f_py, f_js))
        st_py = stable_m16(m, z_py)
        if st_py != bool(entree["methodes"][m]["stable"]):
            ecarts.append("(λ=%d,n=%d) %s stable : py %r vs js %r"
                          % (lam, n, m, st_py, entree["methodes"][m]["stable"]))
        ys_py = serie_m16(lam, n, m)
        ys_js = [float(v) for v in entree["methodes"][m]["ys"]]
        if len(ys_py) != len(ys_js):
            ecarts.append("(λ=%d,n=%d) %s longueur : py %d vs js %d"
                          % (lam, n, m, len(ys_py), len(ys_js)))
            continue
        for k, (a, b) in enumerate(zip(ys_py, ys_js)):
            if not bit(a, b):
                ecarts.append("(λ=%d,n=%d) %s y[%d] : py %r vs js %r"
                              % (lam, n, m, k, a, b))
ok_scen = not ecarts
noyau_ok = noyau_ok and ok_scen
print("[5 scénarios] z, f, stable et TOUTES les séries y_k (k=0..n) : %s"
      % ("TOUT bit-identique ✓" if ok_scen else "ÉCART ✗"))
for e in ecarts[:12]:
    print("   " + e)

# ------------------------------------------------- comparaison des bords
ecarts_bords = []
for ligne in js["bords"]:
    z = float(ligne["z"])
    for m in ("explicite", "rk4", "implicite"):
        f_py = facteur_m16(m, z)
        f_js = float(ligne[m]["f"])
        if not bit(f_py, f_js):
            ecarts_bords.append("z=%r %s f : py %r vs js %r" % (z, m, f_py, f_js))
        st_py = stable_m16(m, z)
        if st_py != bool(ligne[m]["stable"]):
            ecarts_bords.append("z=%r %s stable : py %r vs js %r"
                                % (z, m, st_py, ligne[m]["stable"]))
ok_bords = not ecarts_bords
noyau_ok = noyau_ok and ok_bords
print("[bords z] 0, 0.5, 2.0, 2.0001, 2.5, Z_RK4, 2.8, 5.0, 10.0 : %s"
      % ("TOUT bit-identique ✓" if ok_bords else "ÉCART ✗"))
for e in ecarts_bords[:12]:
    print("   " + e)

# ------------------------------------------------- ancres figées (SPEC §3)
print("\n=== 2. ANCRES figées (SPEC_CH16.md §3, revérifiées au bit) ===")
ANCRES = {
    (50, 20): {
        "z": 2.5,
        "explicite": {"f": -1.5, "y_fin": 3325.256730079651, "stable": False},
        "rk4": {"f": 0.6484375000000002, "y_fin": 0.00017272788472660205, "stable": True},
        "implicite": {"f": 0.2857142857142857, "y_fin": 1.3141323697825341e-11, "stable": True},
    },
    (50, 10): {
        "z": 5.0,
        "explicite": {"f": -4.0, "y_fin": 1048576.0, "stable": False},
        "rk4": {"f": 13.708333333333336, "y_fin": 234340073814.263, "stable": False},
        "implicite": {"f": 0.16666666666666666, "y_fin": 1.6538171687920194e-08, "stable": True},
    },
    (100, 20): {
        "z": 5.0,
        "explicite": {"f": -4.0, "y_fin": 1099511627776.0, "stable": False},
        "rk4": {"f": 13.708333333333336, "y_fin": 5.491527019527422e+22, "stable": False},
        "implicite": {"f": 0.16666666666666666, "y_fin": 2.735111227791251e-16, "stable": True},
    },
    (5, 20): {
        "z": 0.25,
        "explicite": {"f": 0.75, "y_fin": 0.0031712119389339932, "stable": True},
        "rk4": {"f": 0.77880859375, "y_fin": 0.006739298640071324, "stable": True},
        "implicite": {"f": 0.8, "y_fin": 0.011529215046068483, "stable": True},
    },
    (15, 12): {
        "z": 1.25,
        "explicite": {"f": -0.25, "y_fin": 5.960464477539063e-08, "stable": True},
        "rk4": {"f": 0.30745442708333337, "y_fin": 7.134589835748491e-07, "stable": True},
        "implicite": {"f": 0.4444444444444444, "y_fin": 5.94031920635491e-05, "stable": True},
    },
}

ancres_ok = True
for entree in js["scenarios"]:
    lam, n = int(entree["lam"]), int(entree["n"])
    att = ANCRES[(lam, n)]
    z = float(entree["z"])
    ok = bit(z, att["z"])
    for m in ("explicite", "rk4", "implicite"):
        yf = float(entree["methodes"][m]["ys"][-1])
        ok = (ok and bit(float(entree["methodes"][m]["f"]), att[m]["f"])
              and bit(yf, att[m]["y_fin"])
              and bool(entree["methodes"][m]["stable"]) == att[m]["stable"])
    ancres_ok = ancres_ok and ok
    print("[λ=%3d n=%2d] z = %s · f = %r / %r / %r · y_fin = %r / %r / %r : %s"
          % (lam, n, z, float(entree["methodes"]["explicite"]["f"]),
             float(entree["methodes"]["rk4"]["f"]),
             float(entree["methodes"]["implicite"]["f"]),
             float(entree["methodes"]["explicite"]["ys"][-1]),
             float(entree["methodes"]["rk4"]["ys"][-1]),
             float(entree["methodes"]["implicite"]["ys"][-1]),
             "au bit ✓" if ok else "ÉCART ✗"))

# bords de stabilité ancrés
att_bords = {
    0.0: (1.0, 1.0, 1.0, (True, True, True)),
    0.5: (0.5, 0.6067708333333333, 0.6666666666666666, (True, True, True)),
    2.0: (-1.0, 0.33333333333333337, 0.3333333333333333, (True, True, True)),
    2.0001: (-1.0001000000000002, 0.3333666716668334, 0.3333222225925802, (False, True, True)),
    2.5: (-1.5, 0.6484375000000002, 0.2857142857142857, (False, True, True)),
    Z_RK4: (-1.7852935634052818, 0.9999999999999996, 0.2641803028614752, (False, True, True)),
    2.8: (-1.7999999999999998, 1.0223999999999998, 0.2631578947368421, (False, False, True)),
    5.0: (-4.0, 13.708333333333336, 0.16666666666666666, (False, False, True)),
    10.0: (-9.0, 291.0, 0.09090909090909091, (False, False, True)),
}
ok_b = True
for ligne in js["bords"]:
    z = float(ligne["z"])
    fe, fr, fi, st = att_bords[z]
    ok = (bit(float(ligne["explicite"]["f"]), fe)
          and bit(float(ligne["rk4"]["f"]), fr)
          and bit(float(ligne["implicite"]["f"]), fi)
          and tuple(bool(ligne[m]["stable"]) for m in ("explicite", "rk4", "implicite")) == st)
    if not ok:
        ok_b = False
        print("   ÉCART bord z=%r : %r" % (z, ligne))
ancres_ok = ancres_ok and ok_b
print("[bords de stabilité] z = 2.0 stable pile (explicite −1.0), 2.0001 instable, "
      "RK4 stable à Z_RK4 (0.9999999999999996) et instable à 2.8 : %s"
      % ("au bit ✓" if ok_b else "ÉCART ✗"))

print()
if noyau_ok and ancres_ok:
    print("PONT LABO 16 : RÉUSSI — noyau JS ≡ miroir Python AU BIT "
          "(zéro résidu libm : arithmétique IEEE + Math.abs exact).")
    raise SystemExit(0)
print("PONT LABO 16 : ÉCHEC — voir les sections marquées ✗.")
raise SystemExit(1)
