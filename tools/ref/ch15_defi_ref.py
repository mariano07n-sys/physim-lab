import math

def lattice(n):
    k = int(math.isqrt(n - 1)) + 1 if n > 1 else 1
    return [(float(i % k) + 0.5 * float(i // k), float(i // k), 1.0) for i in range(n)]

def sous(nd, i):
    s2 = nd["s"] / 2.0
    return {
        "x0": nd["x0"] + (s2 if i % 2 == 1 else 0.0),
        "y0": nd["y0"] + (s2 if i >= 2 else 0.0),
        "s": s2,
        "m": 0.0,
        "cx": 0.0,
        "cy": 0.0,
        "enf": None,
        "pt": None,
    }

def quadrant(nd, px, py):
    q = 0
    if px >= nd["x0"] + nd["s"] / 2.0:
        q += 1
    if py >= nd["y0"] + nd["s"] / 2.0:
        q += 2
    return q

def inserer(nd, x, y, m):
    M = nd["m"] + m
    nd["cx"] = (nd["cx"] * nd["m"] + x * m) / M
    nd["cy"] = (nd["cy"] * nd["m"] + y * m) / M
    nd["m"] = M
    if nd["enf"] is None and nd["pt"] is None:
        nd["pt"] = (x, y, m)
        return
    if nd["enf"] is None:
        px, py, pm = nd["pt"]
        if px == x and py == y:
            nd["pt"] = (px, py, pm + m)
            return
        nd["enf"] = [sous(nd, i) for i in range(4)]
        f = nd["enf"][quadrant(nd, px, py)]
        f["pt"] = (px, py, pm)
        f["m"] = pm
        f["cx"] = px
        f["cy"] = py
        nd["pt"] = None
    inserer(nd["enf"][quadrant(nd, x, y)], x, y, m)

def racine(pts):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    s0 = float(1 << max(1, int(span).bit_length()))
    return {
        "x0": (min(xs) + max(xs)) / 2.0 - s0 / 2.0,
        "y0": (min(ys) + max(ys)) / 2.0 - s0 / 2.0,
        "s": s0,
        "m": 0.0,
        "cx": 0.0,
        "cy": 0.0,
        "enf": None,
        "pt": None,
    }

def construire(pts):
    r = racine(pts)
    for p in pts:
        inserer(r, p[0], p[1], p[2])
    return r

def compte(nd, prof, acc):
    acc["noeuds"] += 1
    if prof > acc["prof_max"]:
        acc["prof_max"] = prof
    if nd["enf"] is None:
        if nd["pt"] is not None:
            acc["feuilles_occ"] += 1
        else:
            acc["feuilles_vides"] += 1
        return
    for e in nd["enf"]:
        compte(e, prof + 1, acc)

G = 1.0
EPS = 0.1

def force(nd, x, y, theta, ops):
    if nd["m"] == 0.0:
        return 0.0, 0.0
    if nd["pt"] is not None:
        px, py, pm = nd["pt"]
        dx = px - x
        dy = py - y
        if dx == 0.0 and dy == 0.0:
            return 0.0, 0.0
        ops[0] += 1
        r2 = dx * dx + dy * dy + EPS * EPS
        t = math.sqrt(r2)
        f = G * pm / (r2 * t)
        return f * dx, f * dy
    dx = nd["cx"] - x
    dy = nd["cy"] - y
    d2 = dx * dx + dy * dy
    d = math.sqrt(d2)
    if d > 0.0 and nd["s"] / d < theta:
        ops[0] += 1
        r2 = d2 + EPS * EPS
        t = math.sqrt(r2)
        f = G * nd["m"] / (r2 * t)
        return f * dx, f * dy
    fx = fy = 0.0
    for e in nd["enf"]:
        ax, ay = force(e, x, y, theta, ops)
        fx += ax
        fy += ay
    return fx, fy

def forces_toutes(rac, pts, theta):
    ops = [0]
    out = []
    for (x, y, m) in pts:
        ax, ay = force(rac, x, y, theta, ops)
        out.append((ax, ay))
    return out, ops[0]

def forces_directes(pts):
    n = len(pts)
    out = []
    for i in range(n):
        x, y, m = pts[i]
        fx = fy = 0.0
        for j in range(n):
            if j == i:
                continue
            px, py, pm = pts[j]
            dx = px - x
            dy = py - y
            r2 = dx * dx + dy * dy + EPS * EPS
            t = math.sqrt(r2)
            f = G * pm / (r2 * t)
            fx += f * dx
            fy += f * dy
        out.append((fx, fy))
    return out

def arbre_tie():
    nd = {"x0": -0.5, "y0": -0.5, "s": 1.0, "m": 1.0, "cx": 0.0, "cy": 0.0, "pt": None, "enf": []}
    coords = [(-0.25, -0.25), (0.25, -0.25), (-0.25, 0.25), (0.25, 0.25)]
    for (cx, cy) in coords:
        nd["enf"].append({
            "x0": cx - 0.25,
            "y0": cy - 0.25,
            "s": 0.5,
            "m": 0.25,
            "cx": cx,
            "cy": cy,
            "enf": None,
            "pt": (cx, cy, 0.25),
        })
    return nd

DT = 0.01
OMEGA = 0.5

def energie(pts, vit):
    cin = 0.0
    for i in range(len(pts)):
        cin += 0.5 * pts[i][2] * (vit[i][0] * vit[i][0] + vit[i][1] * vit[i][1])
    pot = 0.0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            dx = pts[j][0] - pts[i][0]
            dy = pts[j][1] - pts[i][1]
            pot += -G * pts[i][2] * pts[j][2] / math.sqrt(dx * dx + dy * dy + EPS * EPS)
    return cin + pot

def vitesses_rotation(pts):
    n = len(pts)
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n
    return [(-OMEGA * (p[1] - cy), OMEGA * (p[0] - cx)) for p in pts], (cx, cy)

def pas(pts, vit, theta):
    rac = construire(pts)
    F, ops = forces_toutes(rac, pts, theta)
    nv = []
    for i in range(len(pts)):
        nv.append((vit[i][0] + F[i][0] * DT, vit[i][1] + F[i][1] * DT))
    npts = []
    for i, p in enumerate(pts):
        npts.append((p[0] + nv[i][0] * DT, p[1] + nv[i][1] * DT, p[2]))
    return npts, nv, ops

def evolue(pts, vit, theta, npas):
    e0 = energie(pts, vit)
    p_cur = list(pts)
    v_cur = list(vit)
    for _ in range(npas):
        p_cur, v_cur, _ = pas(p_cur, v_cur, theta)
    e_fin = energie(p_cur, v_cur)
    return e_fin / e0 - 1.0

def erreur_forces(pts, theta):
    rac = construire(pts)
    fbh, _ = forces_toutes(rac, pts, theta)
    fdir = forces_directes(pts)
    errs = []
    for i in range(len(pts)):
        nrm = math.sqrt(fdir[i][0] * fdir[i][0] + fdir[i][1] * fdir[i][1])
        dif = math.sqrt((fbh[i][0] - fdir[i][0]) ** 2 + (fbh[i][1] - fdir[i][1]) ** 2)
        errs.append(dif / nrm)
    return max(errs), sum(errs) / len(errs)

import sys
import time

def gain_mesure(n, theta=0.5):
    pts = lattice(n)
    rac = construire(pts)
    _, ops_bh = forces_toutes(rac, pts, theta)
    ops_dir = n * (n - 1)
    return ops_bh, ops_dir, ops_dir / ops_bh

def poids_modele(pts):
    rac = construire(pts)
    acc = {"noeuds": 0, "feuilles_occ": 0, "feuilles_vides": 0, "prof_max": 0}
    compte(rac, 0, acc)
    return acc

def relations_getsizeof():
    feuille = {"x0": 0.0, "y0": 0.0, "s": 1.0, "m": 1.0, "cx": 0.0, "cy": 0.0, "enf": None, "pt": (1.0, 2.0, 1.0)}
    interne = {"x0": 0.0, "y0": 0.0, "s": 1.0, "m": 2.0, "cx": 0.5, "cy": 0.5, "enf": [feuille] * 4, "pt": None}
    return sys.getsizeof({}), sys.getsizeof(feuille), sys.getsizeof(interne)

def chrono_direct(pts):
    t0 = time.perf_counter()
    forces_directes(pts)
    return time.perf_counter() - t0

def chrono_bh(pts, theta=0.5):
    rac = construire(pts)
    t0 = time.perf_counter()
    forces_toutes(rac, pts, theta)
    return time.perf_counter() - t0

def validation(n=100, theta=0.5, pas_v=50):
    pts = lattice(n)
    vit, _ = vitesses_rotation(pts)
    rac = construire(pts)

    # 1. Physique
    err_max, _ = erreur_forces(pts, theta)
    drift = evolue(pts, vit, theta, pas_v)
    h = 1e-6
    u_h = -G * 2.0 / math.sqrt((0.7 - h) ** 2 + 1.1 ** 2 + EPS ** 2)
    u_0 = -G * 2.0 / math.sqrt(0.7 ** 2 + 1.1 ** 2 + EPS ** 2)
    dUi = (u_h - u_0) / h
    r2 = 0.7 ** 2 + 1.1 ** 2 + EPS ** 2
    ax = G * 2.0 / (r2 * math.sqrt(r2)) * 0.7
    coherence = abs(dUi + ax) / abs(ax)

    # 2. Code
    acc = {"noeuds": 0, "feuilles_occ": 0, "feuilles_vides": 0, "prof_max": 0}
    compte(rac, 0, acc)
    internes = acc["noeuds"] - acc["feuilles_occ"] - acc["feuilles_vides"]

    # Garde dupliqué
    rd = racine([(0.5, 0.5, 1.0)])
    inserer(rd, 0.5, 0.5, 1.0)
    inserer(rd, 0.5, 0.5, 1.0)
    duplique_fusionne = (rd["pt"] == (0.5, 0.5, 2.0) and rd["enf"] is None)

    # Garde critère strict
    arb = arbre_tie()
    o1 = [0]
    force(arb, 1.0, 0.0, 1.0, o1)
    o2 = [0]
    force(arb, 1.0, 0.0, 1.0 + 1e-12, o2)
    critere_strict = (o1[0] == 4 and o2[0] == 1)

    # 3. Performance
    _, ops_bh = forces_toutes(rac, pts, theta)
    ops_dir = n * (n - 1)
    gain = ops_dir / ops_bh

    # 4. Honnêteté
    err_th0_max, _ = erreur_forces(pts, 0.0)

    return {
        "physique": {
            "erreur_force_max": err_max,
            "drift": drift,
            "coherence": coherence,
        },
        "code": {
            "noeuds": acc["noeuds"],
            "feuilles_occ": acc["feuilles_occ"],
            "feuilles_vides": acc["feuilles_vides"],
            "prof_max": acc["prof_max"],
            "internes": internes,
            "duplique_fusionne": duplique_fusionne,
            "critere_strict": critere_strict,
        },
        "performance": {
            "ops_direct": ops_dir,
            "ops_bh": ops_bh,
            "gain": gain,
        },
        "honnetete": {
            "erreur_theta0_max": err_th0_max,
            "temps_ancres": False,
        },
    }
