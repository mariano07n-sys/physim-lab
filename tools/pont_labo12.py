# -*- coding: utf-8 -*-
"""Pont Python↔JS du labo « Monte Carlo en direct » (Ch. 12).

PREMIER labo STOCHASTIQUE : le noyau JS est un PRNG maison (mulberry32,
bryc canonique : arithmétique entière 32 bits Math.imul / >>> 0) —
TOUT le hasard du labo est SEMÉ (graine 42 Ising / 43 Intégration) et
REPRODUCTIBLE. Le noyau n'utilise que :
  - Math.exp ×1 (fabriqueFacteursLab12 : exp(−4/T), exp(−8/T) précalculés
    par température) — la SEULE libm du noyau ;
  - Math.log ×1 et Math.sqrt ×1 (tcLab12) — exactement arrondis, identiques
    glibc↔V8 ;
  - Math.abs ×1 sur une SOMME ENTIÈRE (magnetisationLab12) — exact.
Conséquence : le pont est BIT-EXACT sur tout le bout-en-bout SAUF le
résidu Math.exp recensé (~25 des 182 facteurs du curseur diffèrent de
1 ulp entre glibc et V8) — MAIS les facteurs aux températures d'ancrage
T = 2.0 et T = 3.0 coïncident bit-à-bit : les ancres Ising du pont sont
bit-exactes (décision calibrée, voir RESSOURCES.md §Ch. 12).

Trois sections mesurées :
  1. NOYAU (bit-exact attendu) : le noyau JS est EXTRAIT VERBATIM de
     app/app.js (des marqueurs « NOYAU LABO 12 » — zéro ressaisie
     possible), tourné sous node ; le miroir Python (mêmes formules,
     mêmes ORDRES de consommation du flux) tourne sur les mêmes
     scénarios : mulberry32 (3 graines × 8 valeurs + djb2 des 10 000
     entiers + reprise), T_c, mode Intégration (23 entrées du scénario
     figé, cap 200 000, chunks partiels), noyau Ising 64×48 (T = 2.0 et
     T = 3.0 à 100 balayages + 1 balayage : |m|, plus, E/spin, trace
     [0]/[1]/[9]/[50]/[99], djb2 de grille) — tout comparé AU BIT.
  2. ANCRES figées (SPEC_CH12.md §202 / ancres_ch12b.txt) revérifiées
     au bit sur le miroir ET sur le JS (djb2 hex des 91 lignes du
     recensement glibc = 939650681, 6 lignes échantillons).
  3. RECENSEMENT Math.exp : les 182 facteurs du curseur T = k/20,
     k ∈ [10, 100] — glibc vs V8 : bit-identiques ou résidu ≤ 1 ulp
     documenté ; T = 2.0 et T = 3.0 OBLIGATOIREMENT bit-identiques.

Usage : python3 tools/pont_labo12.py   (code de retour 0 = pont réussi)
"""
import json
import math
import pathlib
import subprocess

RACINE = pathlib.Path(__file__).resolve().parents[1]
MASK = 0xFFFFFFFF

# ------------------------------------------------- miroir Python (provenu)
def mulberry32(graine):
    a = graine & MASK

    def tirage():
        nonlocal a
        a = (a + 0x6D2B79F5) & MASK                      # a |= 0; a = a + K | 0
        t = ((a ^ (a >> 15)) * (1 | a)) & MASK           # Math.imul(a ^ a>>>15, 1|a)
        t = (((t + (((t ^ (t >> 7)) * (61 | t)) & MASK)) & MASK) ^ t) & MASK
        return ((t ^ (t >> 14)) & MASK) / 4294967296.0

    return tirage


def hash_entiers(ks):
    h = 5381
    for k in ks:
        h = (h * 33 + k) & MASK
    return h


def hash_grille(plats):
    h = 5381
    for s in plats:
        h = (h * 33 + (49 if s == 1 else 48)) & MASK     # '1' = 49, '0' = 48
    return h


def fabrique_facteurs(T):
    return {4: math.exp(-4.0 / T), 8: math.exp(-8.0 / T)}


def integrale_miroir(chunks):
    g = mulberry32(43)
    n, dedans = 0, 0
    CAP = 200000
    hist = []
    for c0 in chunks:
        if n >= CAP:
            hist.append((n, dedans, 4.0 * dedans / n))
            continue
        c = min(c0, CAP - n)
        for _ in range(c):
            x = g() * 2.0 - 1.0
            y = g() * 2.0 - 1.0
            if x * x + y * y <= 1.0:
                dedans += 1
        n += c
        hist.append((n, dedans, 4.0 * dedans / n))
    return hist


def ising_miroir(T, sweeps):
    grille = [1] * 3072                                  # Int8Array équivalent, 64×48, départ froid
    g = mulberry32(42)
    facteurs = fabrique_facteurs(T)
    mags = []
    for _ in range(sweeps):
        for i in range(64):
            im = i - 1 if i > 0 else 63
            ip = i + 1 if i < 63 else 0
            row = i * 48
            rowUp = im * 48
            rowDn = ip * 48
            for j in range(48):
                jm = j - 1 if j > 0 else 47
                jp = j + 1 if j < 47 else 0
                idx = row + j
                s = grille[idx]
                som = grille[rowUp + j] + grille[rowDn + j] + grille[row + jm] + grille[row + jp]
                dE = 2 * s * som
                u = g()                                  # UN tirage SYSTÉMATIQUE par site
                if dE <= 0 or u < facteurs[dE]:
                    grille[idx] = -s
        mags.append(abs(sum(grille)) / 3072.0)
    plus = sum(1 for s in grille if s == 1)
    som_voisins = 0
    for i in range(64):
        for j in range(48):
            som_voisins += grille[i * 48 + j] * (
                grille[((i - 1) % 64) * 48 + j] + grille[((i + 1) % 64) * 48 + j]
                + grille[i * 48 + ((j - 1) % 48)] + grille[i * 48 + ((j + 1) % 48)])
    espin = -som_voisins / (2.0 * 3072.0)
    djb = hash_grille(grille)
    return {"m": mags[-1], "plus": plus, "es": espin, "djb": djb, "mags": mags}


# ------------------------------------------------- extraction du noyau JS
src = (RACINE / "app" / "app.js").read_text(encoding="utf-8")
DEBUT = "/* === NOYAU LABO 12 — debut"
FIN = "/* === NOYAU LABO 12 — fin === */"
i0 = src.find(DEBUT)
i1 = src.find(FIN)
if i0 < 0 or i1 < 0 or i1 < i0:
    raise SystemExit("PONT : ÉCHEC — noyau JS introuvable dans app/app.js "
                     "(marqueurs « %s » / « ... fin === */ »)" % DEBUT[:30])
noyau_js = src[i0:i1 + len(FIN)]

PERMISES = {"Math.exp": 2, "Math.log": 1, "Math.sqrt": 1, "Math.abs": 1}
INTERDITES = ["Math.sin", "Math.cos", "Math.tan", "Math.pow", "Math.atan",
              "Math.asin", "Math.acos", "Math.sinh", "Math.cosh", "Math.tanh",
              "Math.log2", "Math.log10", "Math.cbrt", "Math.hypot",
              "Math.round", "Math.floor", "Math.ceil", "Math.sign",
              "Math.min", "Math.max", "Math.random", "Math.trunc"]
compte = {f: noyau_js.count(f) for f in PERMISES}
trouvees = [f for f in INTERDITES if f in noyau_js]
noyau_pur = (not trouvees) and all(noyau_js.count(f) == n for f, n in PERMISES.items())

JS_DRIVER = """
const out = { mulberry: {}, facteurs: [], integ: [] };
for (const graine of [42, 7, 43]) {
  const g = mulberry32(graine);
  const v = [];
  for (let k = 0; k < 8; k++) v.push(g());
  out.mulberry["s" + graine] = v;
}
function djb2Entiers() {
  const g = mulberry32(42);
  let h = 5381;
  const k4 = [];
  for (let k = 0; k < 10000; k++) {
    const m = Math.trunc(g() * 4294967296);
    if (k < 4) k4.push(m);
    h = ((h * 33 + m) & 0xFFFFFFFF) >>> 0;
  }
  return { h, k4 };
}
const dA = djb2Entiers();
const dB = djb2Entiers();
out.mulberry.djb2 = dA.h;
out.mulberry.djb2b = dB.h;
out.mulberry.k4 = dA.k4;
out.tc = tcLab12();
for (let k = 10; k <= 100; k++) {
  const T = k / 20.0;
  const f = fabriqueFacteursLab12(T);
  out.facteurs.push([T, f[4], f[8]]);
}
{
  const g = mulberry32(43);
  let n = 0, dedans = 0;
  const CAP = 200000;
  const chunks = [1000];
  for (let i = 0; i < 20; i++) chunks.push(10000);
  chunks.push(10000); chunks.push(1000);
  for (const c0 of chunks) {
    if (n >= CAP) { out.integ.push([n, dedans, 4.0 * dedans / n]); continue; }
    const c = Math.min(c0, CAP - n);
    dedans += chunkIntegraleLab12(g, c);
    n += c;
    out.integ.push([n, dedans, 4.0 * dedans / n]);
  }
}
function isingRun(T, sweeps) {
  const grille = new Int8Array(3072);
  grille.fill(1);
  const g = mulberry32(42);
  const f = fabriqueFacteursLab12(T);
  const mags = [];
  for (let s = 0; s < sweeps; s++) {
    pasIsingLab12(grille, f, g);
    mags.push(magnetisationLab12(grille));
  }
  let plus = 0;
  for (let k = 0; k < 3072; k++) if (grille[k] === 1) plus++;
  let djb = 5381;
  for (let k = 0; k < 3072; k++) djb = ((djb * 33 + (grille[k] === 1 ? 49 : 48)) & 0xFFFFFFFF) >>> 0;
  return { m: mags[sweeps - 1], plus, es: energieSpinLab12(grille), djb,
           t0: mags[0], t1: sweeps > 1 ? mags[1] : null, t9: sweeps > 9 ? mags[9] : null,
           t50: sweeps > 50 ? mags[50] : null, t99: mags[sweeps - 1], mags };
}
out.ising = { t2: isingRun(2.0, 100), t3: isingRun(3.0, 100), t2_1: isingRun(2.0, 1) };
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


# --- mulberry32 : 3 graines × 8 valeurs, djb2, reprise, k[0..3] ---
for graine in (42, 7, 43):
    g = mulberry32(graine)
    py_vals = [g() for _ in range(8)]
    js_vals = [float(v) for v in js["mulberry"]["s%d" % graine]]
    ecarts = diff_liste(py_vals, js_vals, ["u%d" % k for k in range(8)])
    ok = not ecarts and all(0.0 <= v < 1.0 for v in py_vals)
    noyau_ok = noyau_ok and ok
    print("[mulberry32 seed %d] 8 premières : %s%s"
          % (graine, "TOUTES bit-identiques ✓" if not ecarts else "ÉCART ✗",
             " · toutes dans [0, 1) ✓" if ok or not ecarts else ""))
    for e in ecarts:
        print("   " + e)
g = mulberry32(42)
py_ks = [int(g() * 4294967296.0) & MASK for _ in range(10000)]
py_djb = hash_entiers(py_ks)
js_djb = int(float(js["mulberry"]["djb2"]))
js_djb2b = int(float(js["mulberry"]["djb2b"]))
js_k4 = [int(float(v)) for v in js["mulberry"]["k4"]]
ok_djb = (py_djb == js_djb == js_djb2b) and js_k4 == py_ks[:4]
noyau_ok = noyau_ok and ok_djb
print("[mulberry32 seed 42] djb2 des 10 000 entiers : py %d · js %d · reprise js %d — %s · k[0..3] %s"
      % (py_djb, js_djb, js_djb2b, "identiques + reprise ✓" if ok_djb else "ÉCART ✗", js_k4))

# --- T_c ---
py_tc = 2.0 / math.log(1.0 + math.sqrt(2.0))
js_tc = float(js["tc"])
ok_tc = bit(py_tc, js_tc)
noyau_ok = noyau_ok and ok_tc
print("[tcLab12] py %r · js %r — %s" % (py_tc, js_tc, "bit-identique ✓" if ok_tc else "ÉCART ✗"))

# --- mode Intégration : scénario figé, 23 entrées ---
chunks = [1000] + [10000] * 20 + [10000, 1000]
py_integ = integrale_miroir(chunks)
js_integ = [(int(float(a)), int(float(b)), float(c)) for (a, b, c) in js["integ"]]
ecarts_integ = []
for idx, ((n1, d1, p1), (n2, d2, p2)) in enumerate(zip(py_integ, js_integ)):
    if n1 != n2 or d1 != d2 or not bit(p1, p2):
        ecarts_integ.append("entrée %d : py (%d, %d, %r) vs js (%d, %d, %r)" % (idx, n1, d1, p1, n2, d2, p2))
cap_ok = (py_integ[-1] == py_integ[-2] == py_integ[-3] and py_integ[-1][0] == 200000
          and js_integ[-1] == js_integ[-2] == js_integ[-3])
ok_integ = not ecarts_integ and cap_ok
noyau_ok = noyau_ok and ok_integ
print("[Intégration seed 43] %d entrées : %s · cap 200 000 (3 dernières identiques) %s"
      % (len(py_integ), "TOUTES bit-identiques ✓" if not ecarts_integ else "ÉCARTS ✗",
         "✓" if cap_ok else "✗"))
for e in ecarts_integ[:6]:
    print("   " + e)

# --- noyau Ising 64×48 : T = 2.0, T = 3.0 (100 balayages) + 1 balayage ---
def compare_ising(cle, T, sweeps, jsr):
    pyr = ising_miroir(T, sweeps)
    paires = [("m", pyr["m"], float(jsr["m"])),
              ("plus", pyr["plus"], int(float(jsr["plus"]))),
              ("es", pyr["es"], float(jsr["es"])),
              ("djb2", pyr["djb"], int(float(jsr["djb"]))),
              ("t0", pyr["mags"][0], float(jsr["t0"])),
              ("t99", pyr["mags"][-1], float(jsr["t99"]))]
    if sweeps > 50:
        paires += [("t1", pyr["mags"][1], float(jsr["t1"])),
                   ("t9", pyr["mags"][9], float(jsr["t9"])),
                   ("t50", pyr["mags"][50], float(jsr["t50"]))]
    ecarts = ["%s : py %r vs js %r" % (e, a, b) for (e, a, b) in paires if e in ("plus", "djb2")
              and a != b] + ["%s : py %r vs js %r" % (e, a, b) for (e, a, b) in paires
                             if e not in ("plus", "djb2") and not bit(a, b)]
    ok = not ecarts
    print("[%s] T = %r · %d balayages · graine 42 : %s" % (cle, T, sweeps, "TOUT bit-identique ✓" if ok else "ÉCART ✗"))
    for e in ecarts:
        print("   " + e)
    return ok, pyr


ok2, py_t2 = compare_ising("ising.t2", 2.0, 100, js["ising"]["t2"])
ok3, py_t3 = compare_ising("ising.t3", 3.0, 100, js["ising"]["t3"])
ok21, _ = compare_ising("ising.t2_1", 2.0, 1, js["ising"]["t2_1"])
noyau_ok = noyau_ok and ok2 and ok3 and ok21

print("\n=== 2. ANCRES figées (SPEC_CH12.md §202 / ancres_ch12b.txt, revérifiées au bit) ===")
ANCRES_MUL = {
    42: [0.6011037519201636, 0.44829055899754167, 0.8524657934904099, 0.6697340414393693,
         0.17481389874592423, 0.5265925421845168, 0.2732279943302274, 0.6247446539346129],
    7: [0.011704753153026104, 0.06195825757458806, 0.97690763277933, 0.6990287057124078,
        0.5214452685322613, 0.4055216880515218, 0.4662326325196773, 0.23992518591694534],
    43: [0.9998110907617956, 0.2764023437630385, 0.5294158514589071, 0.05911232368089259,
         0.06335184047929943, 0.7444168063811958, 0.04357191896997392, 0.06202760012820363],
}
ancres_ok = True
for graine, vals in ANCRES_MUL.items():
    g = mulberry32(graine)
    mesure = [g() for _ in range(8)]
    bad = [k for k in range(8) if not bit(mesure[k], vals[k])]
    ancres_ok = ancres_ok and not bad
    print("[mulberry32 seed %d] ancres : %s" % (graine, "TOUTES au bit ✓" if not bad else "ÉCART ✗ aux indices %s" % bad))
bad_djb = [] if (py_djb == 212815113 and py_ks[:4] == [2581720956, 1925393290, 3661312704, 2876485805]) \
    else ["djb2/k4"]
ancres_ok = ancres_ok and not bad_djb
print("[djb2 entiers + k[0..3]] ancres : %s" % ("au bit ✓ (212815113)" if not bad_djb else "ÉCART ✗"))
ancres_ok = ancres_ok and bit(py_tc, 2.269185314213022)
print("[T_c] ancre 2.269185314213022 : %s" % ("au bit ✓" if bit(py_tc, 2.269185314213022) else "ÉCART ✗"))
for (nA, dA_, pA), etq in [((1000, 770, 3.08), "n=1000"), ((11000, 8657, 3.148), "n=11000"),
                           ((191000, 149989, 3.1411308900523562), "n=191000"),
                           ((200000, 157086, 3.14172), "cap n=200000")]:
    trouve = [e for e in py_integ if e[0] == nA and e[1] == dA_]
    okA = bool(trouve) and bit(trouve[0][2], pA)
    ancres_ok = ancres_ok and okA
    print("[Intégration %s] ancre (dedans %d, π̂ %r) : %s" % (etq, dA_, pA, "au bit ✓" if okA else "ÉCART ✗"))
ANCRES_ISING = {
    "T=2.0/100": (py_t2, {"m": 0.8977864583333334, "plus": 2915, "es": -1.73828125, "djb": 766066408,
                          "t0": 0.958984375, "t1": 0.91015625, "t9": 0.9075520833333334,
                          "t50": 0.8606770833333334, "t99": 0.8977864583333334}),
    "T=3.0/100": (py_t3, {"m": 0.0013020833333333333, "plus": 1534, "es": -0.8580729166666666,
                          "djb": 1249657059, "t0": 0.6953125, "t1": 0.4264322916666667,
                          "t9": 0.11263020833333333, "t50": 0.022786458333333332,
                          "t99": 0.0013020833333333333}),
    "T=2.0/1": (ising_miroir(2.0, 1), {"m": 0.958984375, "djb": 1407773862}),
}
for cle, (pyr, attendu) in ANCRES_ISING.items():
    bad = []
    for etq, val in attendu.items():
        if etq == "m":
            okv = bit(pyr["m"], val)
        elif etq in ("plus", "djb"):
            okv = (pyr[etq] == val)
        elif etq == "es":
            okv = bit(pyr["es"], val)
        elif etq == "t0":
            okv = bit(pyr["mags"][0], val)
        elif etq == "t99":
            okv = bit(pyr["mags"][-1], val)
        else:
            okv = bit(pyr["mags"][int(etq[1:])], val)
        if not okv:
            bad.append(etq)
    ancres_ok = ancres_ok and not bad
    print("[Ising %s] ancres (%d valeurs) : %s" % (cle, len(attendu), "TOUTES au bit ✓" if not bad else "ÉCART ✗ " + " · ".join(bad)))

print("\n=== 3. RECENSEMENT Math.exp — 182 facteurs du curseur T = k/20 (glibc vs V8) ===")
py_facteurs = []
lignes_hex = []
for k in range(10, 101):
    T = k / 20.0
    f = fabrique_facteurs(T)
    py_facteurs.append((T, f[4], f[8]))
    lignes_hex.append("T=%04.2f exp4=%s exp8=%s" % (T, f[4].hex(), f[8].hex()))
h = 5381
for ligne in lignes_hex:
    for ch in ligne:
        h = (h * 33 + ord(ch)) & MASK
ok_djb_hex = (h == 939650681)
ancres_ok = ancres_ok and ok_djb_hex
print("[recensement glibc] djb2 des 91 lignes hex = %d — ancre 939650681 : %s"
      % (h, "au bit ✓ (l'exp d'aujourd'hui = l'exp de la calibration)" if ok_djb_hex else "ÉCART ✗"))
ECHELLE = [(0.50, "0x1.5fc21041027adp-12", "0x1.e355bbaee85cbp-24"),
           (0.55, "0x1.6bf81b5387749p-11", "0x1.02bcc6f9eb72dp-21"),
           (0.60, "0x1.4d9d0239e543ap-10", "0x1.b2c1d816597a2p-20"),
           (0.65, "0x1.1690f5d0fc882p-9", "0x1.2f1f27f75b9d8p-18"),
           (4.95, "0x1.c868e5e1cfd50p-2", "0x1.96daeef80526bp-3"),
           (5.00, "0x1.cc1ce4581db88p-2", "0x1.9d7bebefb4e15p-3")]
bad_hex = []
for (T, h4, h8) in ECHELLE:
    f = fabrique_facteurs(T)
    if f[4].hex() != h4 or f[8].hex() != h8:
        bad_hex.append("T=%04.2f" % T)
ancres_ok = ancres_ok and not bad_hex
print("[recensement glibc] 6 lignes échantillons de l'archive : %s"
      % ("TOUTES identiques ✓" if not bad_hex else "ÉCART ✗ " + " · ".join(bad_hex)))

nb_bit = 0
nb_residu = 0
ecarts_ulp = []
ancres_critiques_ok = True
for idx, (T, e4py, e8py) in enumerate(py_facteurs):
    e4js = float(js["facteurs"][idx][1])
    e8js = float(js["facteurs"][idx][2])
    for nom, a, b in (("exp4", e4py, e4js), ("exp8", e8py, e8js)):
        if bit(a, b):
            nb_bit += 1
        else:
            nb_residu += 1
            ulp = 2.0 ** (math.floor(math.log2(abs(b))) - 52)
            d = abs(a - b) / ulp
            if d > 1.0000001:
                ecarts_ulp.append("T=%r %s : %r vs %r (%.3f ulp)" % (T, nom, a, b, d))
        if repr(T) == repr(2.0) or repr(T) == repr(3.0):
            if not bit(a, b):
                ancres_critiques_ok = False
residu_ok = not ecarts_ulp and ancres_critiques_ok
noyau_ok = noyau_ok and residu_ok
print("91 T × 2 facteurs = %d valeurs : bit-identiques %d · résidu ≤ 1 ulp %d (%.0f %% — documenté)"
      % (2 * len(py_facteurs), nb_bit, nb_residu, 100.0 * nb_residu / (2 * len(py_facteurs))))
print("T = 2.0 et T = 3.0 (ancres Ising) : %s"
      % ("bit-identiques glibc↔V8 ✓ — le pont Ising est bit-exact" if ancres_critiques_ok else "ÉCART ✗"))
print("résidu documenté : %s" % ("aucun écart > 1 ulp ✓" if not ecarts_ulp else "ÉCART ✗ " + " · ".join(ecarts_ulp[:4])))

ok = noyau_ok and ancres_ok
print("\nNOYAU      :", "BIT-EXACT ✓ (mulberry32 + Intégration + Ising, zéro ressaisie)" if noyau_ok else "ÉCART ✗")
print("ANCRES     :", "figées revérifiées ✓" if ancres_ok else "ÉCART ✗")
print("RECENSEMENT:", "résidu ≤ 1 ulp documenté, ancres T=2/T=3 bit-exactes ✓" if residu_ok else "ÉCART ✗")
print("PONT :", "RÉUSSI" if ok else "ÉCHEC")
raise SystemExit(0 if ok else 1)
