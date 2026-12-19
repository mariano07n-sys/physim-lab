# -*- coding: utf-8 -*-
"""Pont Python↔JS du labo « Performance en direct » (Ch. 13).

Le labo de l'optimisation MESURÉE : le noyau N-corps canonique du
chapitre tourne en JS pur dans app/app.js (TROIS moteurs togglables —
naïf helper-par-paire / plat inliné / symétrie paire-unique) et son
miroir Python recalcule les mêmes scénarios. Le noyau n'utilise que :
  - Math.sqrt ×6 (etatLab13 ×1 : k = ceil(√n) au REBUILD ; paireLab13 /
    pasPlatLab13 / pasSymLab13 ×1 : inv3 = 1/(r²·√r²) ; energieLab13 ×1 :
    potentiel ; vmaxLab13 ×1 : diagnostic) — exactement arrondi (IEEE
    754), identique glibc↔V8 ;
  - Math.ceil ×1 et Math.floor ×1 (etatLab13, au REBUILD seulement)
    — exacts par définition ;
  - AUCUNE fonction trigonométrique (lattice en arithmétique pure),
    AUCUN hasard (le chapitre revient à la règle « aucune graine » :
    tout est DÉTERMINISTE).
Conséquence : le pont est BIT-EXACT sur tout le bout-en-bout, sans
aucun résidu libm (contrairement au Ch. 12, où le Math.exp des facteurs
de Boltzmann laissait un résidu documenté).

Deux sections mesurées :
  1. NOYAU (bit-exact attendu) : le noyau JS est EXTRAIT VERBATIM de
     app/app.js (des marqueurs « NOYAU LABO 13 » — zéro ressaisie
     possible), tourné sous node ; le miroir Python (mêmes formules,
     mêmes ordres d'accumulation) tourne sur les mêmes scénarios :
     état initial n = 100/200 (lattice carrée k = ceil(√n) — k = 10/15,
     échantillons x/y/vx/vy/m), e0 (n = 100 et 200), TROIS moteurs aux
     pas 1/10/100 à n = 200 (E, vmax, x0/y0/x1/y1/xl/yl), identité
     naïf ≡ plat ≡ symétrie au bit après 100 pas (|ΔE| = 0.0 attendu),
     cohérence défi n = 100 E(10). Tout comparé AU BIT.
  2. ANCRES figées (SPEC_CH13.md §3 / ancres_ch13b.txt) revérifiées au
     bit : E(0) n = 200 = −3227.3024901974995 ; les E/vmax des pas 1/10/
     100 des trois moteurs (identiques) ; E(600) = −3219.5604473959825
     et vmax(600) = 12.262928979408052 (dynamique bornée, dérive ≈
     0.24 %) ; n = 100 : E(0) = −1058.0240258164583, E(10) =
     −1062.417531498597 (la clé « energie » du défi).

Usage : python3 tools/pont_labo13.py   (code de retour 0 = pont réussi)
"""
import json
import math
import pathlib
import subprocess

RACINE = pathlib.Path(__file__).resolve().parents[1]

# ------------------------------------------------- miroir Python (provenu)
DT13 = 0.05
G13 = 0.5
EPS2_13 = 2.0


def etat_miroir(n):
    k = int(math.ceil(math.sqrt(n)))
    x = [0.0] * n
    y = [0.0] * n
    vx = [0.0] * n
    vy = [0.0] * n
    m = [0.0] * n
    for i in range(n):
        x[i] = (i % k - (k - 1) * 0.5) * 1.0
        y[i] = (i // k - (k - 1) * 0.5) * 1.0
        vx[i] = 0.02 * (((i * 7) % 5) - 2)
        vy[i] = 0.02 * (((i * 11) % 5) - 2)
        m[i] = 1.0 + 0.25 * (i % 4)
    return x, y, vx, vy, m, k


def accel_pair(x, y, m, i, j):
    dx = x[j] - x[i]
    dy = y[j] - y[i]
    r2 = dx * dx + dy * dy + EPS2_13
    inv3 = 1.0 / (r2 * math.sqrt(r2))
    f = G13 * m[j] * inv3
    return f * dx, f * dy


def integre(x, y, vx, vy, ax, ay, n, dt=DT13):
    for i in range(n):
        vx[i] += ax[i] * dt
        vy[i] += ay[i] * dt
        x[i] += vx[i] * dt
        y[i] += vy[i] * dt


def pas_naif(x, y, vx, vy, m, n, dt=DT13):
    ax = [0.0] * n
    ay = [0.0] * n
    for i in range(n):
        s = 0.0
        t = 0.0
        for j in range(n):
            if j == i:
                continue
            fx, fy = accel_pair(x, y, m, i, j)
            s += fx
            t += fy
        ax[i] = s
        ay[i] = t
    integre(x, y, vx, vy, ax, ay, n, dt)


def pas_plat(x, y, vx, vy, m, n, dt=DT13):
    ax = [0.0] * n
    ay = [0.0] * n
    for i in range(n):
        s = 0.0
        t = 0.0
        for j in range(n):
            if j == i:
                continue
            dx = x[j] - x[i]
            dy = y[j] - y[i]
            r2 = dx * dx + dy * dy + EPS2_13
            inv3 = 1.0 / (r2 * math.sqrt(r2))
            f = G13 * m[j] * inv3
            s += f * dx
            t += f * dy
        ax[i] = s
        ay[i] = t
    integre(x, y, vx, vy, ax, ay, n, dt)


def pas_sym(x, y, vx, vy, m, n, dt=DT13):
    ax = [0.0] * n
    ay = [0.0] * n
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j] - x[i]
            dy = y[j] - y[i]
            r2 = dx * dx + dy * dy + EPS2_13
            inv3 = 1.0 / (r2 * math.sqrt(r2))
            fi = G13 * m[j] * inv3          # facteur du corps i (masse m_j)
            ax[i] += fi * dx
            ay[i] += fi * dy
            fj = G13 * m[i] * inv3          # facteur du corps j (masse m_i)
            ax[j] -= fj * dx
            ay[j] -= fj * dy
    integre(x, y, vx, vy, ax, ay, n, dt)


MOTEURS = {"naif": pas_naif, "plat": pas_plat, "sym": pas_sym}


def energie(x, y, vx, vy, m, n):
    ec = 0.0
    for i in range(n):
        ec += 0.5 * m[i] * (vx[i] * vx[i] + vy[i] * vy[i])
    ep = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j] - x[i]
            dy = y[j] - y[i]
            ep -= G13 * m[i] * m[j] / math.sqrt(dx * dx + dy * dy + EPS2_13)
    return ec + ep


def vmax(x, y, vx, vy, n):
    v2max = 0.0
    for i in range(n):
        v2 = vx[i] * vx[i] + vy[i] * vy[i]
        if v2 > v2max:
            v2max = v2
    return math.sqrt(v2max)


def scenario(moteur, n, pas):
    x, y, vx, vy, m, _ = etat_miroir(n)
    for _ in range(pas):
        MOTEURS[moteur](x, y, vx, vy, m, n)
    return (energie(x, y, vx, vy, m, n), vmax(x, y, vx, vy, n),
            x[0], y[0], x[1], y[1], x[n - 1], y[n - 1], x, y, vx, vy)


# ------------------------------------------------- extraction du noyau JS
src = (RACINE / "app" / "app.js").read_text(encoding="utf-8")
DEBUT = "/* === NOYAU LABO 13 — debut"
FIN = "/* === NOYAU LABO 13 — fin === */"
i0 = src.find(DEBUT)
i1 = src.find(FIN)
if i0 < 0 or i1 < 0 or i1 < i0:
    raise SystemExit("PONT : ÉCHEC — noyau JS introuvable dans app/app.js "
                     "(marqueurs « %s » / « ... fin === */ »)" % DEBUT[:30])
noyau_js = src[i0:i1 + len(FIN)]

PERMISES = {"Math.sqrt": 6, "Math.ceil": 1, "Math.floor": 1}
INTERDITES = ["Math.sin", "Math.cos", "Math.tan", "Math.pow", "Math.atan",
              "Math.asin", "Math.acos", "Math.sinh", "Math.cosh", "Math.tanh",
              "Math.log", "Math.log2", "Math.log10", "Math.cbrt", "Math.hypot",
              "Math.exp", "Math.round", "Math.sign", "Math.abs", "Math.min",
              "Math.max", "Math.random", "Math.trunc", "Math.PI"]
compte = {f: noyau_js.count(f) for f in PERMISES}
trouvees = [f for f in INTERDITES if f in noyau_js]
noyau_pur = (not trouvees) and all(noyau_js.count(f) == n for f, n in PERMISES.items())

JS_DRIVER = """
const out = { etat: {}, moteurs: [], identite: {}, n100: {}, n600: {} };
function toP(v) { return v.toPrecision(17); }
function etatOut(n, cle) {
  const st = etatLab13(n);
  out.etat[cle] = { k: st.k, e0: st.e0,
    x: [st.x[0], st.x[1], st.x[2], st.x[3], st.x[n - 1]],
    y: [st.y[0], st.y[1], st.y[2], st.y[3], st.y[n - 1]],
    vx: [st.vx[0], st.vx[1], st.vx[2]],
    vy: [st.vy[0], st.vy[1], st.vy[2]],
    m: [st.m[0], st.m[1], st.m[2], st.m[3], st.m[n - 1]] };
  return st;
}
const s200 = etatOut(200, "n200");
const s100 = etatOut(100, "n100");
const moteurs = { naif: pasNaifLab13, plat: pasPlatLab13, sym: pasSymLab13 };
for (const pas of [1, 10, 100]) {
  for (const nom of ["naif", "plat", "sym"]) {
    const st = etatLab13(200);
    for (let k = 0; k < pas; k++) moteurs[nom](st, 200);
    out.moteurs.push({ pas: pas, moteur: nom,
      E: energieLab13(st, 200), vmax: vmaxLab13(st, 200),
      x0: st.x[0], y0: st.y[0], x1: st.x[1], y1: st.y[1],
      xl: st.x[199], yl: st.y[199] });
  }
}
const a = etatLab13(200), b = etatLab13(200), c = etatLab13(200);
for (let k = 0; k < 100; k++) { pasNaifLab13(a, 200); pasPlatLab13(b, 200); pasSymLab13(c, 200); }
out.identite = { dENP: Math.abs(energieLab13(a, 200) - energieLab13(b, 200)),
                 dENS: Math.abs(energieLab13(a, 200) - energieLab13(c, 200)),
                 maxD: Math.max(Math.abs(a.x[0] - c.x[0]), Math.abs(a.y[0] - c.y[0]),
                                Math.abs(a.x[199] - c.x[199]), Math.abs(a.y[199] - c.y[199])) };
const d = etatLab13(100);
for (let k = 0; k < 10; k++) pasNaifLab13(d, 100);
out.n100.e10 = energieLab13(d, 100);
const e = etatLab13(200);
for (let k = 0; k < 600; k++) pasNaifLab13(e, 200);
out.n600 = { e600: energieLab13(e, 200), vmax600: vmaxLab13(e, 200) };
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


# --- état initial : lattice carrée, échantillons, e0 ---
for cle, n in (("n100", 100), ("n200", 200)):
    x, y, vx, vy, m, k = etat_miroir(n)
    js_e = js["etat"][cle]
    py_vals = [k, x[0], x[1], x[2], x[3], x[n - 1], y[0], y[1], y[2], y[3],
               y[n - 1], vx[0], vx[1], vx[2], vy[0], vy[1], vy[2],
               m[0], m[1], m[2], m[3], m[n - 1], energie(x, y, vx, vy, m, n)]
    js_vals = [int(float(js_e["k"]))] + [float(v) for v in js_e["x"] + js_e["y"]
                                         + js_e["vx"] + js_e["vy"] + js_e["m"]] + [float(js_e["e0"])]
    etqs = ["k"] + ["x%d" % i for i in (0, 1, 2, 3)] + ["x%d" % (n - 1)] \
        + ["y%d" % i for i in (0, 1, 2, 3)] + ["y%d" % (n - 1)] \
        + ["vx%d" % i for i in (0, 1, 2)] + ["vy%d" % i for i in (0, 1, 2)] \
        + ["m%d" % i for i in (0, 1, 2, 3)] + ["m%d" % (n - 1)] + ["e0"]
    ecarts = diff_liste(py_vals, js_vals, etqs)
    ok = not ecarts
    noyau_ok = noyau_ok and ok
    print("[etat n=%d] lattice k = %d · échantillons + e0 (%d champs) : %s"
          % (n, k, len(py_vals), "TOUT bit-identique ✓" if ok else "ÉCART ✗"))
    for e in ecarts:
        print("   " + e)

# --- trois moteurs : pas 1/10/100, n = 200 ---
ecarts_m = []
for entree in js["moteurs"]:
    pas = int(float(entree["pas"]))
    nom = entree["moteur"]
    E, vm, x0, y0, x1, y1, xl, yl, _, _, _, _ = scenario(nom, 200, pas)
    js_vals = [float(entree[c]) for c in ("E", "vmax", "x0", "y0", "x1", "y1", "xl", "yl")]
    py_vals = [E, vm, x0, y0, x1, y1, xl, yl]
    ecarts = diff_liste(py_vals, js_vals, ["E", "vmax", "x0", "y0", "x1", "y1", "xl", "yl"])
    ok = not ecarts
    noyau_ok = noyau_ok and ok
    print("[moteur %-4s pas %3d] n = 200 (E, vmax, x0/y0/x1/y1/xl/yl) : %s"
          % (nom, pas, "TOUT bit-identique ✓" if ok else "ÉCART ✗"))
    ecarts_m += ecarts
for e in ecarts_m:
    print("   " + e)

# --- identité naïf ≡ plat ≡ symétrie (miroir ET js) ---
xa, ya, vxa, vya, ma, _ = etat_miroir(200)
xb, yb, vxb, vyb, mb, _ = etat_miroir(200)
xc, yc, vxc, vyc, mc, _ = etat_miroir(200)
for _ in range(100):
    pas_naif(xa, ya, vxa, vya, ma, 200)
    pas_plat(xb, yb, vxb, vyb, mb, 200)
    pas_sym(xc, yc, vxc, vyc, mc, 200)
py_dENP = abs(energie(xa, ya, vxa, vya, ma, 200) - energie(xb, yb, vxb, vyb, mb, 200))
py_dENS = abs(energie(xa, ya, vxa, vya, ma, 200) - energie(xc, yc, vxc, vyc, mc, 200))
py_maxD = max(abs(xa[0] - xc[0]), abs(ya[0] - yc[0]), abs(xa[199] - xc[199]), abs(ya[199] - yc[199]))
js_ident = {k2: float(v) for k2, v in js["identite"].items()}
ok_ident = (py_dENP == 0.0 and py_dENS == 0.0 and py_maxD == 0.0
            and js_ident["dENP"] == 0.0 and js_ident["dENS"] == 0.0 and js_ident["maxD"] == 0.0)
noyau_ok = noyau_ok and ok_ident
print("[identité 3 moteurs] 100 pas : |ΔE| naif-plat = %r (js %r) · naif-sym = %r (js %r) · "
      "max |Δ| pos = %r (js %r) — %s"
      % (py_dENP, js_ident["dENP"], py_dENS, js_ident["dENS"], py_maxD, js_ident["maxD"],
         "PHYSIQUE IDENTIQUE AU BIT ✓" if ok_ident else "ÉCART ✗"))

# --- cohérence défi : n = 100, 10 pas (recalcul direct depuis la lattice) ---
x100b, y100b, vx100b, vy100b, m100b, _ = etat_miroir(100)
for _ in range(10):
    pas_naif(x100b, y100b, vx100b, vy100b, m100b, 100)
py_e100 = energie(x100b, y100b, vx100b, vy100b, m100b, 100)
js_e100 = float(js["n100"]["e10"])
ok_e100 = bit(py_e100, js_e100)
noyau_ok = noyau_ok and ok_e100
print("[cohérence défi] n = 100, 10 pas, moteur naïf : E py %r · js %r — %s"
      % (py_e100, js_e100, "bit-identique ✓" if ok_e100 else "ÉCART ✗"))

print("\n=== 2. ANCRES figées (SPEC_CH13.md §3 / ancres_ch13b.txt, revérifiées au bit) ===")
ancres_ok = True
ANCRES_ETAT = {100: {"k": 10, "x0": -4.5, "x99": 4.5, "y99": 4.5, "m99": 1.75,
                     "e0": -1058.0240258164583},
               200: {"k": 15, "x0": -7.0, "x199": -3.0, "y199": 6.0, "m199": 1.75,
                     "e0": -3227.3024901974995}}
for n, att in ANCRES_ETAT.items():
    x, y, vx, vy, m, k = etat_miroir(n)
    mauvais = []
    if k != att["k"]:
        mauvais.append("k")
    if not bit(x[0], att["x0"]):
        mauvais.append("x[0]")
    if not bit(x[n - 1], att["x%d" % (n - 1)]):
        mauvais.append("x[-1]")
    if not bit(y[n - 1], att["y%d" % (n - 1)]):
        mauvais.append("y[-1]")
    if not bit(m[n - 1], att["m%d" % (n - 1)]):
        mauvais.append("m[-1]")
    if not bit(energie(x, y, vx, vy, m, n), att["e0"]):
        mauvais.append("e0")
    ancres_ok = ancres_ok and not mauvais
    print("[ancre état n = %d] k = %d · x/y/m + e0 = %r : %s"
          % (n, k, att["e0"], "au bit ✓" if not mauvais else "ÉCART ✗ " + str(mauvais)))

ANCRES_MOTEURS = {1: (-3228.348572396471, 0.17052665637373288),
                  10: (-3238.7483556643765, 1.2740295767471808),
                  100: (-3221.0898765206985, 6.495713060687454)}
for entree in js["moteurs"]:
    pas = int(float(entree["pas"]))
    E, vm = ANCRES_MOTEURS[pas]
    okA = bit(float(entree["E"]), E) and bit(float(entree["vmax"]), vm)
    ancres_ok = ancres_ok and okA
    print("[ancre pas %3d] E = %r · vmax = %r (les TROIS moteurs, identiques) : %s"
          % (pas, E, vm, "au bit ✓" if okA else "ÉCART ✗"))

js600 = (float(js["n600"]["e600"]), float(js["n600"]["vmax600"]))
ok600 = bit(js600[0], -3219.5604473959825) and bit(js600[1], 7.928189996541693)
ancres_ok = ancres_ok and ok600
print("[ancre 600 pas] E = %r · vmax = %r (dynamique bornée, dérive ≈ 0.24 %%) : %s"
      % (js600[0], js600[1], "au bit ✓" if ok600 else "ÉCART ✗"))
print("   note : vmax = max À LA DERNIÈRE étape (convention du noyau vmaxLab13,"
      " affichée en direct) ; le max GLISSANT de la trajectoire vaut"
      " 12.262928979408052 — la valeur enregistrée dans l'ancien"
      " ancres_ch13.txt (première calibration), d'où l'écart apparent.")

ok10 = bit(py_e100, -1062.417531498597)
ancres_ok = ancres_ok and ok10
print("[ancre défi n = 100] E(10) = -1062.417531498597 (la clé « energie » du diagnostic) : %s"
      % ("au bit ✓" if ok10 else "ÉCART ✗"))

print()
if noyau_ok and ancres_ok:
    print("PONT LABO 13 : RÉUSSI — noyau JS ≡ miroir Python AU BIT "
          "(zéro résidu libm : Math.sqrt UNIQUEMENT, ceil/floor exacts).")
    raise SystemExit(0)
print("PONT LABO 13 : ÉCHEC — voir les sections marquées ✗.")
raise SystemExit(1)
