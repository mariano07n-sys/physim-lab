# --- Suite de validation Ch.13/défi « Le diagnostic de performance complet » ---
import cProfile
import math
import pstats

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

# ---- ORACLE indépendant : le harnais recalcule les dix valeurs avec ses
# PROPRES recopies du noyau et des briques (suffixe _o).
def _o_fps_de(ms):
    return 1000.0 / ms


def _o_paires(n):
    return n * (n - 1) // 2


def _o_amdahl(p, s):
    return 1.0 / ((1.0 - p) + p / s)


def _o_plafond(p):
    return 1.0 / (1.0 - p)


def _o_partage(xs, k):
    n = len(xs)
    base = n // k
    rest = n % k
    morceaux = []
    p = 0
    for c in range(k):
        taille = base + (1 if c < rest else 0)
        morceaux.append(xs[p:p + taille])
        p += taille
    return morceaux


def _o_compte(xs, seuil, k):
    total = 0
    for morceau in _o_partage(xs, k):
        for v in morceau:
            if v > seuil:
                total += 1
    return total


def _o_etat(n):
    k = int(math.ceil(math.sqrt(n)))
    x = [0.0] * n
    y = [0.0] * n
    vx = [0.0] * n
    vy = [0.0] * n
    m = [0.0] * n
    for i in range(n):
        col = i % k
        row = i // k
        x[i] = (col - (k - 1) * 0.5) * 1.0
        y[i] = (row - (k - 1) * 0.5) * 1.0
        vx[i] = 0.02 * (((i * 7) % 5) - 2)
        vy[i] = 0.02 * (((i * 11) % 5) - 2)
        m[i] = 1.0 + 0.25 * (i % 4)
    return x, y, vx, vy, m


def _o_accel(x, y, m, i, j):
    dx = x[j] - x[i]
    dy = y[j] - y[i]
    r2 = dx * dx + dy * dy + 2.0
    inv3 = 1.0 / (r2 * math.sqrt(r2))
    f = 0.5 * m[j] * inv3
    return f * dx, f * dy


def _o_pas(x, y, vx, vy, m, n, dt=0.05):
    ax = [0.0] * n
    ay = [0.0] * n
    for i in range(n):
        s = 0.0
        t = 0.0
        for j in range(n):
            if j == i:
                continue
            fx, fy = _o_accel(x, y, m, i, j)
            s += fx
            t += fy
        ax[i] = s
        ay[i] = t
    for i in range(n):
        vx[i] += ax[i] * dt
        vy[i] += ay[i] * dt
        x[i] += vx[i] * dt
        y[i] += vy[i] * dt


def _o_pas_specialise(x, y, vx, vy, m, n, dt=0.05):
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
            r2 = dx * dx + dy * dy + 2.0
            inv3 = 1.0 / (r2 * math.sqrt(r2))
            f = 0.5 * m[j] * inv3
            s += f * dx
            t += f * dy
        ax[i] = s
        ay[i] = t
    for i in range(n):
        vx[i] += ax[i] * dt
        vy[i] += ay[i] * dt
        x[i] += vx[i] * dt
        y[i] += vy[i] * dt


def _o_energie(x, y, vx, vy, m, n):
    ec = 0.0
    for i in range(n):
        ec += 0.5 * m[i] * (vx[i] * vx[i] + vy[i] * vy[i])
    ep = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j] - x[i]
            dy = y[j] - y[i]
            ep -= 0.5 * m[i] * m[j] / math.sqrt(dx * dx + dy * dy + 2.0)
    return ec + ep


def _o_diagnostic(n=100, p=0.95, s=100, k=8, dt=0.05, pas=10):
    x, y, vx, vy, m = _o_etat(n)
    for _ in range(pas):
        _o_pas(x, y, vx, vy, m, n, dt)
    e = _o_energie(x, y, vx, vy, m, n)
    x2, y2, vx2, vy2, m2 = _o_etat(n)
    for _ in range(pas):
        _o_pas_specialise(x2, y2, vx2, vy2, m2, n, dt)
    e2 = _o_energie(x2, y2, vx2, vy2, m2, n)
    xp, yp, vxp, vyp, mp = _o_etat(n)
    pr = cProfile.Profile()
    pr.enable()
    _o_pas(xp, yp, vxp, vyp, mp, n, dt)
    pr.disable()
    st = pstats.Stats(pr)
    appels = 0
    for (fichier, ligne, fn), (cc, nc, tt, ct, cb) in st.stats.items():
        if fn == "_o_accel":
            appels += nc
    morceaux = _o_partage(list(range(n)), k)
    xs_fixe = [((i * 7) % 13) - 6 for i in range(n)]
    return {"paires": _o_paires(n), "appels_force": appels,
            "amdahl": _o_amdahl(p, s), "plafond": _o_plafond(p),
            "fps": _o_fps_de(1000.0 / 60.0), "morceaux": k,
            "somme_tailles": sum(len(mo) for mo in morceaux),
            "compte_identique": _o_compte(xs_fixe, 0, k)
            == sum(1 for v in xs_fixe if v > 0),
            "pas_identique": e == e2, "energie": e}


# ---- ancres mesurées (verify_ch13.py, défauts n=100, p=0.95, s=100, k=8, pas=10)
_o_anc = {"paires": 4950, "appels_force": 9900,
          "amdahl": 16.806722689075617, "plafond": 19.999999999999982,
          "fps": 59.99999999999999, "morceaux": 8, "somme_tailles": 100,
          "compte_identique": True, "pas_identique": True,
          "energie": -1062.417531498597}

_msg_undef = ("Recopie tes briques (fps_de, mediane, paires, profil, "
              "ncalls_de, amdahl, plafond_amdahl, partage, recolle, "
              "compte_seuil_par_morceaux) puis implémente le noyau "
              "(etat_initial, accel_pair, pas_naif, pas_specialise, energie) "
              "et définis `def diagnostic(n=100, p=0.95, s=100, k=8, dt=0.05, "
              "pas=10)` : la suite ne peut pas s'exécuter.")
_msg_struct = ("La structure : le dictionnaire doit avoir EXACTEMENT les dix "
               "clés {\"paires\", \"appels_force\", \"amdahl\", \"plafond\", "
               "\"fps\", \"morceaux\", \"somme_tailles\", "
               "\"compte_identique\", \"pas_identique\", \"energie\"}, toutes "
               "remplies (non None), avec les bons types : ints pour "
               "paires/appels_force/morceaux/somme_tailles, floats pour "
               "amdahl/plafond/fps/energie, bools pour les deux identiques.")
_msg_compte = ("Le comptage confirmé : d[\"paires\"] == 4950 ET "
               "d[\"appels_force\"] == 9900 == 100·99 ET paires·2 == "
               "appels_force — le PROFIL d'un pas compte EXACTEMENT n·(n−1) "
               "appels d'accel_pair (le double comptage du naïf) : la théorie "
               "O(N²) et la mesure coïncident. Un appels_force différent "
               "signale un profil mal construit (profil de la trajectoire "
               "complète, ou ncalls d'une autre fonction, ou helper "
               "renommé/absent).")
_msg_gain = ("Le gain promis : d[\"amdahl\"] == 16.806722689075617 (1e-12) ET "
             "d[\"plafond\"] == 19.999999999999982 (1e-9) ET amdahl < plafond "
             "ET amdahl > 1.0 — ×100 sur 95 % du code promet ~16.8, SOUS le "
             "mur flottant 19.999999999999982 (le 1−0.95 flottant = "
             "0.050000000000000044). Un « 20.0 pile » est un plafond RONDI : "
             "refusé.")
_msg_budget = ("Le budget honnête : d[\"fps\"] == 59.99999999999999 (1e-12) ET "
               "!= 60.0 ET == fps_de(1000.0/60.0) — c'est une CONVERSION "
               "arithmétique du budget « 60 FPS » (1000/60 = "
               "16.666666666666668 ms), PAS une mesure de temps : les temps "
               "du diagnostic ne sont jamais ancrés, la division l'est.")
_msg_contrat = ("Le CONTRAT : d[\"morceaux\"] == k == 8 ET "
                "d[\"somme_tailles\"] == n == 100 ET d[\"compte_identique\"] "
                "is True — partitionner puis recoller ne change RIEN : la "
                "somme des tailles vaut n et le compte par morceaux vaut le "
                "compte séquentiel. Si somme_tailles < n, ton partage perd le "
                "reste ; si compte_identique est False, il duplique ou "
                "réordonne.")
_msg_bit = ("La spécialisation : d[\"pas_identique\"] is True, ET le harnais "
            "le VÉRIFIE avec ses propres recopies : énergie du naïf == "
            "énergie du spécialisé AU BIT (== exact) après `pas` pas — "
            "l'inlinage est une optimisation pure, l'ordre lexicographique "
            "des paires conserve l'accumulation : la physique ne saute pas "
            "d'un ulp.")
_msg_energie = ("L'énergie : d[\"energie\"] == -1062.417531498597 (1e-12) ET "
                "l'ORACLE indépendant du harnais (ses propres etat_initial / "
                "pas_naif / energie, n = 100, dt = 0.05, 10 pas) == AU BIT — "
                "l'ancre physique du chapitre : Euler symplectique "
                "synchrone, lattice canonique, aucune graine.")
_msg_miroirs = ("Les miroirs : diagnostic(n=50) → paires 1225, appels_force "
                "2450, energie -330.5206540112097 ; diagnostic(s=10) → "
                "amdahl 6.896551724137929 (< plafond) ; diagnostic(pas=1) → "
                "energie -1058.4207624525181 (≠ l'ancienne) ; diagnostic(k=3) "
                "→ morceaux 3, somme_tailles 100, compte_identique True — le "
                "diagnostic répond aux quatre curseurs, les VERDICTS "
                "restent.")


try:
    d = diagnostic()
    types_ok = (isinstance(d["paires"], int)
                and isinstance(d["appels_force"], int)
                and isinstance(d["morceaux"], int)
                and isinstance(d["somme_tailles"], int)
                and isinstance(d["amdahl"], float)
                and isinstance(d["plafond"], float)
                and isinstance(d["fps"], float)
                and isinstance(d["energie"], float)
                and isinstance(d["compte_identique"], bool)
                and isinstance(d["pas_identique"], bool))
    _chk("structure : EXACTEMENT les dix clés, non None, bons types",
         set(d.keys()) == set(_o_anc.keys())
         and all(d[c] is not None for c in _o_anc) and types_ok, _msg_struct)

    _chk("le comptage confirmé : paires 4950, appels_force 9900 = 100·99 = "
         "paires·2",
         d["paires"] == 4950 and d["appels_force"] == 9900
         and d["appels_force"] == 100 * 99
         and d["paires"] * 2 == d["appels_force"], _msg_compte)

    _chk("le gain promis : amdahl 16.806722689075617 sous le plafond "
         "19.999999999999982",
         abs(d["amdahl"] - 16.806722689075617) <= 1e-12
         and abs(d["plafond"] - 19.999999999999982) <= 1e-9
         and d["amdahl"] < d["plafond"] and d["amdahl"] > 1.0, _msg_gain)

    _chk("le budget honnête : fps == 59.99999999999999 (≠ 60.0), la "
         "conversion du budget",
         abs(d["fps"] - 59.99999999999999) <= 1e-12 and d["fps"] != 60.0
         and d["fps"] == _o_fps_de(1000.0 / 60.0), _msg_budget)

    _chk("le contrat : morceaux == 8, somme_tailles == 100, "
         "compte_identique is True",
         d["morceaux"] == 8 and d["somme_tailles"] == 100
         and d["compte_identique"] is True, _msg_contrat)

    x_o, y_o, vx_o, vy_o, m_o = _o_etat(100)
    for _ in range(10):
        _o_pas(x_o, y_o, vx_o, vy_o, m_o, 100)
    x_o2, y_o2, vx_o2, vy_o2, m_o2 = _o_etat(100)
    for _ in range(10):
        _o_pas_specialise(x_o2, y_o2, vx_o2, vy_o2, m_o2, 100)
    e_o = _o_energie(x_o, y_o, vx_o, vy_o, m_o, 100)
    e_o2 = _o_energie(x_o2, y_o2, vx_o2, vy_o2, m_o2, 100)
    _chk("la spécialisation : pas_identique is True ET l'oracle le "
         "re-vérifie au bit",
         d["pas_identique"] is True and e_o == e_o2, _msg_bit)

    _chk("l'énergie : -1062.417531498597 ET l'oracle indépendant == au bit",
         abs(d["energie"] - (-1062.417531498597)) <= 1e-12
         and d["energie"] == e_o, _msg_energie)

    d50 = diagnostic(n=50)
    ds10 = diagnostic(s=10)
    dp1 = diagnostic(pas=1)
    dk3 = diagnostic(k=3)
    _chk("les miroirs : n=50 → (1225, 2450, -330.5206540112097) ; s=10 → "
         "amdahl 6.896551724137929 ; pas=1 → -1058.4207624525181 ; k=3 → "
         "morceaux 3",
         d50["paires"] == 1225 and d50["appels_force"] == 2450
         and abs(d50["energie"] - (-330.5206540112097)) <= 1e-12
         and abs(ds10["amdahl"] - 6.896551724137929) <= 1e-12
         and ds10["amdahl"] < ds10["plafond"]
         and abs(dp1["energie"] - (-1058.4207624525181)) <= 1e-12
         and dp1["energie"] != d["energie"]
         and dk3["morceaux"] == 3 and dk3["somme_tailles"] == 100
         and dk3["compte_identique"] is True, _msg_miroirs)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
