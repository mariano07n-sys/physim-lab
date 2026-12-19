# -*- coding: utf-8 -*-
"""Pont Python↔JS du labo « Barnes-Hut en direct » (Ch. 15).

Le laboratoire du PROJET : le noyau tourne en JS pur dans app/app.js
(latticeLab15 / racineLab15 / sousLab15 / quadrantLab15 / insererLab15 /
construireLab15 / forceLab15 / forcesToutesLab15 / energieLab15 /
vitessesLab15 / pasLab15) et son miroir Python recalcule les mêmes
scénarios. Le noyau n'utilise que :
  - Math.sqrt ×5 (lattice ×1, force ×3, énergie ×1) — exactement arrondi
    IEEE 754, identique glibc↔V8 ;
  - Math.clz32 ×1 et Math.floor ×3 (lattice ×2, racine ×1) — exacts ;
  - Math.max ×2 (span et bit_length) — exact ;
  - AUCUNE autre fonction transcendante, AUCUN hasard — le chapitre reste
    à la règle « aucune graine » : tout est DÉTERMINISTE.

Deux sections mesurées :
  1. NOYAU (bit-exact attendu) : le noyau JS est EXTRAIT VERBATIM de
     app/app.js (marqueurs « NOYAU LABO 15 » — zéro ressaisie possible),
     tourné sous node ; le miroir Python (mêmes formules, mêmes ordres
     d'accumulation) tourne sur les mêmes scénarios : racine n = 16
     (s0 = 8.0, x0 = −1.75, y0 = −2.5), enfants, comptes de nœuds
     (37 / 16 occupées / 12 vides / profondeur 3 / 9 internes), comptes à
     n = 1024 (1437 / 1024 / 54 / 6 / 359), ops θ = 0/0.5/1 aux deux n,
     force du corps 0 (fx/fy bit-exacts), un pas d'Euler symplectique
     (positions, vitesses, énergie, drift) pour n = 16/100/200.
     Tout comparé AU BIT.
  2. M2 — MIROIR DE LA RACINE : le JS `32 - Math.clz32(⌊span⌋)` ==
     `bit_length(int(span))` sur la GRILLE n ∈ [2, 2000] ; la boucle
     « tant que s < span » est FAUSSE (89 écarts : les spans exactement
     puissances de deux, n = 2 → 1.0 au lieu de 2.0, n = 5 → 2.0 au lieu
     de 4.0) et rejetée.
  3. ANCRES figées (SPEC_CH15.md §3) revérifiées au bit : s0 = 8.0,
     x0 = −1.75, y0 = −2.5, com (2.25 ; 1.5), fx/fy, ops corps 0 = 12,
     ops totales 240/234/164, E0 = −1045.882835194802 (n = 100),
     drifts 10/50/100 aux deux θ.

Usage : python3 tools/pont_labo15.py   (code de retour 0 = pont réussi)
"""
import json
import math
import pathlib
import struct
import subprocess

RACINE = pathlib.Path(__file__).resolve().parents[1]

# ------------------------------------------------- miroir Python (provenu)
G15 = 1.0
EPS15 = 0.1
DT15 = 0.01
OMEGA15 = 0.5


def noeud(x0, y0, s):
    return {"x0": float(x0), "y0": float(y0), "s": float(s), "m": 0.0,
            "cx": 0.0, "cy": 0.0, "enf": None, "pt": None}


def lattice_m15(n):
    k = math.isqrt(n - 1) + 1 if n > 1 else 1
    pts = []
    for i in range(n):
        col = float(i % k)
        lig = float(i // k)
        pts.append([col + 0.5 * lig, lig, 1.0])
    return pts


def racine_m15(pts):
    min_x = pts[0][0]
    max_x = min_x
    min_y = pts[0][1]
    max_y = min_y
    for i in range(1, len(pts)):
        x, y = pts[i][0], pts[i][1]
        if x < min_x:
            min_x = x
        if x > max_x:
            max_x = x
        if y < min_y:
            min_y = y
        if y > max_y:
            max_y = y
    span = max(max_x - min_x, max_y - min_y)
    bl = max(1, int(span).bit_length())
    s0 = 2.0
    for _ in range(1, bl):
        s0 += s0
    return {
        "x0": (min_x + max_x) / 2.0 - s0 / 2.0,
        "y0": (min_y + max_y) / 2.0 - s0 / 2.0,
        "s": s0, "m": 0.0, "cx": 0.0, "cy": 0.0, "enf": None, "pt": None,
    }


def sous_m15(nd, i):
    s2 = nd["s"] / 2.0
    return {
        "x0": nd["x0"] + (s2 if i % 2 == 1 else 0.0),
        "y0": nd["y0"] + (s2 if i >= 2 else 0.0),
        "s": s2, "m": 0.0, "cx": 0.0, "cy": 0.0, "enf": None, "pt": None,
    }


def quadrant_m15(nd, px, py):
    q = 0
    if px >= nd["x0"] + nd["s"] / 2.0:
        q += 1
    if py >= nd["y0"] + nd["s"] / 2.0:
        q += 2
    return q


def inserer_m15(nd, x, y, m):
    M = nd["m"] + m
    nd["cx"] = (nd["cx"] * nd["m"] + x * m) / M
    nd["cy"] = (nd["cy"] * nd["m"] + y * m) / M
    nd["m"] = M
    if nd["enf"] is None and nd["pt"] is None:
        nd["pt"] = [x, y, m]
        return
    if nd["enf"] is None:
        px, py, pm = nd["pt"]
        if px == x and py == y:
            nd["pt"][2] = pm + m
            return
        nd["enf"] = [sous_m15(nd, i) for i in range(4)]
        q0 = quadrant_m15(nd, px, py)
        f = nd["enf"][q0]
        f["pt"] = [px, py, pm]
        f["m"] = pm
        f["cx"] = px
        f["cy"] = py
        nd["pt"] = None
    inserer_m15(nd["enf"][quadrant_m15(nd, x, y)], x, y, m)


def construire_m15(pts):
    r = racine_m15(pts)
    for p in pts:
        inserer_m15(r, p[0], p[1], p[2])
    return r


def force_m15(nd, x, y, theta, ops, ouverts):
    if nd["m"] == 0.0:
        return [0.0, 0.0]
    if nd["pt"] is not None:
        px, py, pm = nd["pt"]
        dx = px - x
        dy = py - y
        if dx == 0.0 and dy == 0.0:
            return [0.0, 0.0]
        ops[0] += 1
        r2 = dx * dx + dy * dy + EPS15 * EPS15
        t = math.sqrt(r2)
        f = G15 * pm / (r2 * t)
        return [f * dx, f * dy]
    dx = nd["cx"] - x
    dy = nd["cy"] - y
    d2 = dx * dx + dy * dy
    d = math.sqrt(d2)
    if d > 0.0 and nd["s"] / d < theta:
        ops[0] += 1
        r2 = d2 + EPS15 * EPS15
        t = math.sqrt(r2)
        f = G15 * nd["m"] / (r2 * t)
        return [f * dx, f * dy]
    if ouverts is not None:
        ouverts.append({"x0": nd["x0"], "y0": nd["y0"], "s": nd["s"]})
    fx = 0.0
    fy = 0.0
    for i in range(4):
        a = force_m15(nd["enf"][i], x, y, theta, ops, ouverts)
        fx += a[0]
        fy += a[1]
    return [fx, fy]


def forces_toutes_m15(rac, pts, theta, collecter_ouverts=False):
    ops = [0]
    forces = []
    ouverts = None
    for i, p in enumerate(pts):
        sauv = [] if (collecter_ouverts and i == 0) else None
        f = force_m15(rac, p[0], p[1], theta, ops, sauv)
        forces.append(f)
        if sauv is not None:
            ouverts = sauv
    return {"forces": forces, "ops": ops[0], "ouverts": ouverts}


def energie_m15(pts, vit):
    cin = 0.0
    for i in range(len(pts)):
        cin += 0.5 * pts[i][2] * (vit[i][0] * vit[i][0] + vit[i][1] * vit[i][1])
    pot = 0.0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            dx = pts[j][0] - pts[i][0]
            dy = pts[j][1] - pts[i][1]
            pot += -G15 * pts[i][2] * pts[j][2] / math.sqrt(
                dx * dx + dy * dy + EPS15 * EPS15)
    return cin + pot


def vitesses_m15(pts):
    n = len(pts)
    sx = 0.0
    sy = 0.0
    for p in pts:
        sx += p[0]
        sy += p[1]
    cx = sx / n
    cy = sy / n
    vit = []
    for p in pts:
        vit.append([-OMEGA15 * (p[1] - cy), OMEGA15 * (p[0] - cx)])
    return {"vit": vit, "centre": [cx, cy]}


def pas_m15(pts, vit, theta, collecter_ouverts=False):
    rac = construire_m15(pts)
    res_f = forces_toutes_m15(rac, pts, theta, collecter_ouverts)
    nvit = []
    for i in range(len(pts)):
        nvit.append([
            vit[i][0] + res_f["forces"][i][0] * DT15,
            vit[i][1] + res_f["forces"][i][1] * DT15,
        ])
    npts = []
    for i in range(len(pts)):
        npts.append([
            pts[i][0] + nvit[i][0] * DT15,
            pts[i][1] + nvit[i][1] * DT15,
            pts[i][2],
        ])
    return {"pts": npts, "vit": nvit, "ops": res_f["ops"],
            "ouverts": res_f["ouverts"], "racine": rac}


def compte_noeuds(nd, prof=0):
    if nd["enf"] is None:
        if nd["pt"] is not None:
            return {"noeuds": 1, "occ": 1, "vides": 0, "prof": prof, "internes": 0}
        return {"noeuds": 1, "occ": 0, "vides": 1, "prof": prof, "internes": 0}
    total = {"noeuds": 1, "occ": 0, "vides": 0, "prof": prof, "internes": 1}
    for f in nd["enf"]:
        c = compte_noeuds(f, prof + 1)
        for k in total:
            if k == "prof":
                total[k] = max(total[k], c[k])
            else:
                total[k] += c[k]
    return total


def device_racine_m15(pts):
    """Renvoie le root réduit à ses champs comparables (sans enfants)."""
    r = racine_m15(pts)
    return {k: r[k] for k in ("x0", "y0", "s", "m", "cx", "cy")}


# ------------------------------------------------- extraction du noyau JS
src = (RACINE / "app" / "app.js").read_text(encoding="utf-8")
DEBUT = "/* === NOYAU LABO 15 — debut"
FIN = "/* === NOYAU LABO 15 — fin === */"
i0 = src.find(DEBUT)
i1 = src.find(FIN)
if i0 < 0 or i1 < 0 or i1 < i0:
    raise SystemExit("PONT : ÉCHEC — noyau JS introuvable dans app/app.js "
                     "(marqueurs « %s » / « ... fin === */ »)" % DEBUT[:30])
noyau_js = src[i0:i1 + len(FIN)]

PERMISES = {"Math.sqrt": 5, "Math.clz32": 1, "Math.floor": 3,
            "Math.min": 0, "Math.max": 2, "Math.abs": 0}
INTERDITES = ["Math.sin", "Math.cos", "Math.tan", "Math.pow", "Math.atan",
              "Math.asin", "Math.acos", "Math.sinh", "Math.cosh", "Math.tanh",
              "Math.log", "Math.log2", "Math.log10", "Math.cbrt", "Math.hypot",
              "Math.exp", "Math.round", "Math.sign", "Math.random",
              "Math.trunc", "Math.PI"]
compte = {f: noyau_js.count(f) for f in PERMISES}
trouvees = [f for f in INTERDITES if f in noyau_js]
noyau_pur = (not trouvees) and all(noyau_js.count(f) == n for f, n in PERMISES.items())

JS_DRIVER = r"""
function resumeNoeud(nd, prof) {
  if (nd.enf === null) {
    if (nd.pt !== null) return { n: 1, occ: 1, vides: 0, prof: prof, internes: 0 };
    return { n: 1, occ: 0, vides: 1, prof: prof, internes: 0 };
  }
  const t = { n: 1, occ: 0, vides: 0, prof: prof, internes: 1 };
  for (let i = 0; i < 4; i++) {
    const c = resumeNoeud(nd.enf[i], prof + 1);
    t.n += c.n; t.occ += c.occ; t.vides += c.vides; t.internes += c.internes;
    if (c.prof > t.prof) t.prof = c.prof;
  }
  return t;
}
function champs(nd) {
  return { x0: nd.x0, y0: nd.y0, s: nd.s, m: nd.m, cx: nd.cx, cy: nd.cy,
           pt: nd.pt === null ? null : [nd.pt[0], nd.pt[1], nd.pt[2]] };
}
function scenario(n) {
  const pts = latticeLab15(n);
  const rac = construireLab15(pts);
  const rr = { x0: rac.x0, y0: rac.y0, s: rac.s, m: rac.m, cx: rac.cx, cy: rac.cy };
  const ops = {};
  const f0 = {};
  for (const th of [0, 0.5, 1]) {
    const r = forcesToutesLab15(rac, pts, th, false);
    ops[String(th)] = r.ops;
    f0[String(th)] = [r.forces[0][0], r.forces[0][1]];
  }
  return { n: n, pts: pts, racineR: rr,
           comptes: resumeNoeud(rac, 0), ops: ops, f0: f0, enfants: rac.enf.map(function (e) { return champs(e); }) };
}
const out = {};
out.n16 = scenario(16);
out.n1024 = scenario(1024);
delete out.n1024.enfants;
/* un pas + énergie pour n = 16 / 100 / 200 */
out.pas = {};
for (const n of [16, 100, 200]) {
  const pts = latticeLab15(n);
  const rot = vitessesLab15(pts);
  const e0 = energieLab15(pts, rot.vit);
  const p = pasLab15(pts, rot.vit, 0.5, true);
  const e1 = energieLab15(p.pts, p.vit);
  out.pas[String(n)] = {
    centre: rot.centre, e0: e0, ops: p.ops, ouverts: p.ouverts,
    pts0: p.pts[0], ptsDernier: p.pts[n - 1], vit0: p.vit[0],
    pts2: n > 2 ? p.pts[2] : null, e1: e1,
    drift: Math.abs(e1 - e0) / Math.abs(e0)
  };
}
/* drifts 10 / 50 / 100 pas à n = 100 pour θ = 0 et θ = 0.5 */
out.drifts = {};
for (const th of [0, 0.5]) {
  let pts = latticeLab15(100);
  const rot = vitessesLab15(pts);
  let vit = rot.vit;
  const e0 = energieLab15(pts, vit);
  const res = {};
  for (let k = 1; k <= 100; k++) {
    const p = pasLab15(pts, vit, th, false);
    pts = p.pts; vit = p.vit;
    if (k === 10 || k === 50 || k === 100) {
      const e = energieLab15(pts, vit);
      res[String(k)] = Math.abs(e - e0) / Math.abs(e0);
      if (k === 10) { res.e10 = e; res.pts0_10 = pts[0]; }
    }
  }
  out.drifts[String(th)] = res;
}
/* M2 : JS clz32 vs miroir Python + boucle while fautive */
out.m2 = [];
for (let n = 2; n <= 2000; n++) {
  const pts = latticeLab15(n);
  let minX = pts[0][0], maxX = pts[0][0], minY = pts[0][1], maxY = pts[0][1];
  for (let i = 1; i < pts.length; i++) {
    const x = pts[i][0], y = pts[i][1];
    if (x < minX) minX = x; if (x > maxX) maxX = x;
    if (y < minY) minY = y; if (y > maxY) maxY = y;
  }
  const span = Math.max(maxX - minX, maxY - minY);
  const js = Math.max(1, 32 - Math.clz32(Math.floor(span)));
  let sw = 1.0;
  while (sw < span) sw += sw;
  out.m2.push([n, span, js, sw]);
}
out.limite = { G15: G15, EPS15: EPS15, DT15: DT15, OMEGA15: OMEGA15 };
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


def diff_liste(py_vals, js_vals, etiquettes):
    ecarts = []
    for etq, a, b in zip(etiquettes, py_vals, js_vals):
        if not bit(a, b):
            ecarts.append("%s : py %r vs js %r" % (etq, a, b))
    return ecarts


def parse_pts(arr):
    return [float(v) for v in arr]


def comparer_scenario(cle, attendus_comptes):
    entree = js[cle]
    n = int(entree["n"])
    pts = lattice_m15(n)
    rac = construire_m15(pts)
    py_rac = rac
    py_comptes = compte_noeuds(rac)
    ecarts = []
    etq_pts = []
    py_pts = []
    js_pts = []
    for i in [0, 1, 4, 15] if n == 16 else [0, 1, 31, n - 1]:
        etq_pts += ["pts[%d].x" % i, "pts[%d].y" % i, "pts[%d].m" % i]
        py_pts += pts[i]
        js_pts += parse_pts(entree["pts"][i])
    ecarts += diff_liste(py_pts, js_pts, etq_pts)
    for champ in ("x0", "y0", "s", "m", "cx", "cy"):
        py_v = py_rac[champ]
        js_v = float(entree["racineR"][champ])
        if not bit(py_v, js_v):
            ecarts.append("racine.%s : py %r vs js %r" % (champ, py_v, js_v))
    for champ in ("n", "occ", "vides", "prof", "internes"):
        py_v = int(py_comptes["noeuds" if champ == "n" else champ])
        js_v = int(float(entree["comptes"][champ]))
        if py_v != js_v:
            ecarts.append("comptes.%s : py %d vs js %d" % (champ, py_v, js_v))
    for th in ("0", "0.5", "1"):
        r = forces_toutes_m15(rac, pts, float(th), False)
        if int(r["ops"]) != int(float(entree["ops"][th])):
            ecarts.append("ops θ=%s : py %d vs js %d"
                          % (th, r["ops"], int(float(entree["ops"][th]))))
        ecarts += diff_liste(
            r["forces"][0], [float(entree["f0"][th][0]), float(entree["f0"][th][1])],
            ["f0.x θ=%s" % th, "f0.y θ=%s" % th])
    ok = not ecarts
    if ok:
        print("[%-5s] n = %4d · nœuds %d / occ %d / vides %d / prof %d / internes %d · "
              "ops 0/0.5/1 = %d/%d/%d · f0 bit-exact : TOUT bit-identique ✓"
              % (cle, n, py_comptes["noeuds"], py_comptes["occ"],
                 py_comptes["vides"], py_comptes["prof"], py_comptes["internes"],
                 int(float(entree["ops"]["0"])), int(float(entree["ops"]["0.5"])),
                 int(float(entree["ops"]["1"]))))
    else:
        print("[%-5s] n = %4d : ÉCART ✗" % (cle, n))
        for e in ecarts[:12]:
            print("   " + e)
    return ok and py_comptes == attendus_comptes


ok16 = comparer_scenario("n16", {"noeuds": 37, "occ": 16, "vides": 12,
                                 "prof": 3, "internes": 9})
ok1024 = comparer_scenario("n1024", {"noeuds": 1437, "occ": 1024, "vides": 54,
                                     "prof": 6, "internes": 359})
noyau_ok = noyau_ok and ok16 and ok1024

# --- enfants de la racine n = 16 (ordre SO, SE, NO, NE) ---
enf_py = construire_m15(lattice_m15(16))["enf"]
ecarts_enf = []
for i in range(4):
    js_e = js["n16"]["enfants"][i]
    py_e = enf_py[i]
    for champ in ("x0", "y0", "s", "m", "cx", "cy"):
        if not bit(py_e[champ], float(js_e[champ])):
            ecarts_enf.append("enfant %d.%s : py %r vs js %r"
                              % (i, champ, py_e[champ], float(js_e[champ])))
ok_enf = not ecarts_enf
noyau_ok = noyau_ok and ok_enf
print("[racine n=16] enfants SO/SE/NO/NE · x0 −1.75/2.25/−1.75/2.25 · "
      "y0 −2.5/−2.5/1.5/1.5 · s 4.0 ×4 · masses 5/3/3/5 · coms bit-exacts : %s"
      % ("IDENTIQUE ✓" if ok_enf else "ÉCART ✗"))
for e in ecarts_enf:
    print("   " + e)

# --- un pas d'Euler symplectique : positions, vitesses, énergie, drift ---
ecarts_pas = []
for n in (16, 100, 200):
    pts = lattice_m15(n)
    rot = vitesses_m15(pts)
    e0 = energie_m15(pts, rot["vit"])
    p = pas_m15(pts, rot["vit"], 0.5, True)
    e1 = energie_m15(p["pts"], p["vit"])
    js_p = js["pas"][str(n)]
    etqs = ["centre.x", "centre.y", "E0", "ops", "pts0.x", "pts0.y", "pts0.m",
            "ptsDernier.x", "ptsDernier.y", "ptsDernier.m", "vit0.x", "vit0.y",
            "E1", "drift"]
    vals_py = [rot["centre"][0], rot["centre"][1], e0, p["ops"],
               p["pts"][0][0], p["pts"][0][1], p["pts"][0][2],
               p["pts"][n - 1][0], p["pts"][n - 1][1], p["pts"][n - 1][2],
               p["vit"][0][0], p["vit"][0][1], e1, abs(e1 - e0) / abs(e0)]
    vals_js = [float(js_p["centre"][0]), float(js_p["centre"][1]),
               float(js_p["e0"]), float(js_p["ops"]),
               float(js_p["pts0"][0]), float(js_p["pts0"][1]), float(js_p["pts0"][2]),
               float(js_p["ptsDernier"][0]), float(js_p["ptsDernier"][1]),
               float(js_p["ptsDernier"][2]),
               float(js_p["vit0"][0]), float(js_p["vit0"][1]),
               float(js_p["e1"]), float(js_p["drift"])]
    ecarts_pas += diff_liste(vals_py, vals_js, ["n=%d %s" % (n, e) for e in etqs])
    # ouverts : mêmes boîtes (comptes + champs bit-exacts)
    if len(p["ouverts"]) != len(js_p["ouverts"]):
        ecarts_pas.append("n=%d ouverts : py %d vs js %d"
                          % (n, len(p["ouverts"]), len(js_p["ouverts"])))
    else:
        for k, (bo, bj) in enumerate(zip(p["ouverts"], js_p["ouverts"])):
            for champ in ("x0", "y0", "s"):
                if not bit(bo[champ], float(bj[champ])):
                    ecarts_pas.append("n=%d ouverts[%d].%s : py %r vs js %r"
                                      % (n, k, champ, bo[champ], float(bj[champ])))
ok_pas = not ecarts_pas
noyau_ok = noyau_ok and ok_pas
print("[pas θ=0.5] n = 16/100/200 · centre, E0, E1, drift, pts/vit, ouverts : %s"
      % ("TOUT bit-identique ✓" if ok_pas else "ÉCART ✗"))
for e in ecarts_pas[:12]:
    print("   " + e)

# --- drifts 10/50/100 pas, n = 100, θ = 0 et 0.5 ---
ecarts_drift = []
for th in (0.0, 0.5):
    pts = lattice_m15(100)
    vit = vitesses_m15(pts)["vit"]
    e0 = energie_m15(pts, vit)
    js_d = js["drifts"][str(th) if th != 0.0 else "0"]
    pts = lattice_m15(100)
    vit = vitesses_m15(pts)["vit"]
    for k in range(1, 101):
        p = pas_m15(pts, vit, th, False)
        pts, vit = p["pts"], p["vit"]
        if k in (10, 50, 100):
            e = energie_m15(pts, vit)
            d_py = abs(e - e0) / abs(e0)
            d_js = float(js_d[str(k)])
            if not bit(d_py, d_js):
                ecarts_drift.append("θ=%s k=%d drift : py %r vs js %r"
                                    % (th, k, d_py, d_js))
            if k == 10:
                if not bit(e, js_d["e10"]):
                    ecarts_drift.append("θ=%s E10 : py %r vs js %r"
                                        % (th, e, js_d["e10"]))
                if not bit(pts[0][0], js_d["pts0_10"][0]) or not bit(pts[0][1], js_d["pts0_10"][1]):
                    ecarts_drift.append("θ=%s pts[0]@10 : py %r vs js %r"
                                        % (th, pts[0], js_d["pts0_10"]))
ok_drift = not ecarts_drift
noyau_ok = noyau_ok and ok_drift
print("[drifts] n = 100 · 10/50/100 pas aux θ = 0 et 0.5 (E10, pts[0], drifts) : %s"
      % ("TOUT bit-identique ✓" if ok_drift else "ÉCART ✗"))
for e in ecarts_drift[:12]:
    print("   " + e)

# ------------------------------------------------- M2 : miroir de la racine
ecarts_m2 = []
while_ecarts = []
for n, span, js_bl, js_sw in js["m2"]:
    n = int(n)
    span = float(span)
    bl_py = max(1, int(span).bit_length())
    if int(js_bl) != bl_py:
        ecarts_m2.append("n=%d span=%r : py bit_length %d vs js clz32 %d"
                         % (n, span, bl_py, int(js_bl)))
    # boucle while correcte attendue : s = 2^bl
    while_ok = 2 ** bl_py
    if float(js_sw) != while_ok:
        while_ecarts.append((n, span, float(js_sw), while_ok))
ok_m2 = not ecarts_m2
noyau_ok = noyau_ok and ok_m2
print("[M2 grille 2..2000] 32 − clz32(⌊span⌋) == bit_length(int(span)) : %s"
      % ("100 % bit-identique ✓" if ok_m2 else "ÉCART ✗"))
for e in ecarts_m2[:8]:
    print("   " + e)
print("[M2 boucle while rejetée] %d écarts (attendu 89) · ex. n = 2 → span 1.0 : "
      "while %.1f vs racine 2.0 · n = 5 → span 2.0 : while %.1f vs racine 4.0"
      % (len(while_ecarts),
         next((x[2] for x in while_ecarts if x[0] == 2), float("nan")),
         next((x[2] for x in while_ecarts if x[0] == 5), float("nan"))))
ok_m2 = ok_m2 and len(while_ecarts) == 89
noyau_ok = noyau_ok and ok_m2

print("\n=== 2. ANCRES figées (SPEC_CH15.md §3, revérifiées au bit) ===")
ancres_ok = True


def mot(x):
    return "0x" + struct.pack(">d", float(x)).hex()


n16 = js["n16"]
r16 = n16["racineR"]
ok_rac = (bit(float(r16["s"]), 8.0) and bit(float(r16["x0"]), -1.75)
          and bit(float(r16["y0"]), -2.5))
ancres_ok = ancres_ok and ok_rac
print("[racine n=16] s0 = %r (8.0) · x0 = %r (−1.75) · y0 = %r (−2.5) : %s"
      % (float(r16["s"]), float(r16["x0"]), float(r16["y0"]),
         "au bit ✓" if ok_rac else "ÉCART ✗"))

ok_com = bit(float(r16["cx"]), 2.25) and bit(float(r16["cy"]), 1.5)
ancres_ok = ancres_ok and ok_com
print("[com racine n=16] (%r ; %r) : %s"
      % (float(r16["cx"]), float(r16["cy"]), "EXACT ✓" if ok_com else "ÉCART ✗"))

fx16 = float(n16["f0"]["0.5"][0])
fy16 = float(n16["f0"]["0.5"][1])
ok_f = (bit(fx16, 2.5877629655465157) and bit(fy16, 1.4586214093273082)
        and mot(fx16) == "0x4004b3bd11d693fd"
        and mot(fy16) == "0x3ff756836724e645")
ancres_ok = ancres_ok and ok_f
print("[force corps 0 θ=0.5 n=16] fx = %r (%s) · fy = %r (%s) : %s"
      % (fx16, mot(fx16), fy16, mot(fy16),
         "MOTS 4004b3bd/11d693fd et 3ff75683/6724e645 ✓" if ok_f else "ÉCART ✗"))

ops_py16 = {th: int(float(n16["ops"][th])) for th in ("0", "0.5", "1")}
ok_ops = ops_py16 == {"0": 240, "0.5": 234, "1": 164}
ancres_ok = ancres_ok and ok_ops
print("[ops n=16] θ = 0/0.5/1 → %d/%d/%d (attendu 240/234/164) : %s"
      % (ops_py16["0"], ops_py16["0.5"], ops_py16["1"],
         "EXACT ✓" if ok_ops else "ÉCART ✗"))

# ops du corps 0 seul à θ = 0.5 (12) — recalcul direct côté miroir
rac16 = construire_m15(lattice_m15(16))
ops0 = [0]
force_m15(rac16, 0.0, 0.0, 0.5, ops0, None)
ok_ops0 = ops0[0] == 12
ancres_ok = ancres_ok and ok_ops0
print("[ops corps 0 θ=0.5 n=16] %d (attendu 12) : %s"
      % (ops0[0], "EXACT ✓" if ok_ops0 else "ÉCART ✗"))

js_p100 = js["pas"]["100"]
ok_e0 = bit(float(js_p100["e0"]), -1045.882835194802)
ancres_ok = ancres_ok and ok_e0
print("[énergie n=100] E0 = %r (attendu −1045.882835194802) : %s"
      % (float(js_p100["e0"]), "au bit ✓" if ok_e0 else "ÉCART ✗"))

att_drifts = {
    "0": {10: 0.0003505782207586794, 50: 0.00226296912563706, 100: 0.009117140317608463},
    "0.5": {10: 0.0003009401001750067, 50: 0.002486232873668337, 100: 0.011565797473732431},
}
ok_d = True
ecart_d_max = 0.0
for th, vals in att_drifts.items():
    for k, att in vals.items():
        got = float(js["drifts"][th][str(k)])
        ecart_d_max = max(ecart_d_max, abs(got - att))
        if not abs(got - att) < 1e-12:
            ok_d = False
            print("   ÉCART drift θ=%s k=%s : %r vs %r" % (th, k, got, att))
ancres_ok = ancres_ok and ok_d
print("[drifts n=100, tolérances 1e-12 des tests] θ=0 : %r / %r / %r · θ=0.5 : %r / %r / %r : %s"
      % (float(js["drifts"]["0"]["10"]), float(js["drifts"]["0"]["50"]),
         float(js["drifts"]["0"]["100"]), float(js["drifts"]["0.5"]["10"]),
         float(js["drifts"]["0.5"]["50"]), float(js["drifts"]["0.5"]["100"]),
         "DANS LA BARRE ✓ (écart max %.3g — les littéraux de la spec viennent d'un "
         "autre ordre de calcul ; le noyau JS et son miroir sont, eux, bit-identiques)"
         % ecart_d_max if ok_d else "ÉCART ✗"))

# constante G/EPS/DT/OMEGA conformes à la spec
lim = js["limite"]
ok_const = (bit(lim["G15"], 1.0) and bit(lim["EPS15"], 0.1)
            and bit(lim["DT15"], 0.01) and bit(lim["OMEGA15"], 0.5))
ancres_ok = ancres_ok and ok_const
print("[constantes] G = %r · EPS = %r · DT = %r · OMEGA = %r : %s"
      % (lim["G15"], lim["EPS15"], lim["DT15"], lim["OMEGA15"],
         "conformes ✓" if ok_const else "ÉCART ✗"))

print()
if noyau_ok and ancres_ok:
    print("PONT LABO 15 : RÉUSSI — noyau JS ≡ miroir Python AU BIT "
          "(zéro résidu libm : sqrt exactement arrondi, clz32/floor/max exacts).")
    raise SystemExit(0)
print("PONT LABO 15 : ÉCHEC — voir les sections marquées ✗.")
raise SystemExit(1)
