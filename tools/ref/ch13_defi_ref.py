# Référence Ch.13/défi — solution parfaite
import cProfile
import math
import pstats


# ---- briques à RECOPIER depuis les leçons 1-5 (inchangées) ----
def fps_de(ms):
    """À RECOPIER depuis la leçon 1 (inchangé) : 1000.0/ms."""
    return 1000.0 / ms


def mediane(xs):
    """À RECOPIER depuis la leçon 1 (inchangé) : l'élément du milieu du tri."""
    t = sorted(xs)
    return t[len(t) // 2]


def paires(n):
    """À RECOPIER depuis la leçon 2 (inchangé) : n·(n−1)//2."""
    return n * (n - 1) // 2


def paires_directes(n):
    """À RECOPIER depuis la leçon 2 (inchangé) : n·(n−1)."""
    return n * (n - 1)


def profil(f):
    """À RECOPIER depuis la leçon 3 (inchangé) : cProfile enable/disable
    + pstats.Stats."""
    pr = cProfile.Profile()
    pr.enable()
    f()
    pr.disable()
    return pstats.Stats(pr)


def ncalls_de(stats, nom):
    """À RECOPIER depuis la leçon 3 (inchangé) : la SOMME des nc par NOM."""
    total = 0
    for (fichier, ligne, fn), (cc, nc, tt, ct, cb) in stats.stats.items():
        if fn == nom:
            total += nc
    return total


def amdahl(p, s):
    """À RECOPIER depuis la leçon 4 (inchangé) : 1/((1−p) + p/s)."""
    return 1.0 / ((1.0 - p) + p / s)


def plafond_amdahl(p):
    """À RECOPIER depuis la leçon 4 (inchangé) : 1/(1−p) — le mur flottant."""
    return 1.0 / (1.0 - p)


def partage(xs, k):
    """À RECOPIER depuis la leçon 5 (inchangé) : base + 1 pour les premiers."""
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


def recolle(morceaux):
    """À RECOPIER depuis la leçon 5 (inchangé) : la concaténation ordonnée."""
    out = []
    for morceau in morceaux:
        out.extend(morceau)
    return out


def compte_seuil_par_morceaux(xs, seuil, k):
    """À RECOPIER depuis la leçon 5 (inchangé) : le compte morceau par
    morceau (associatif)."""
    total = 0
    for morceau in partage(xs, k):
        for v in morceau:
            if v > seuil:
                total += 1
    return total


def temps_parallele(t_seq, k, surcout):
    """À RECOPIER depuis la leçon 5 (inchangé) : t_seq/k + surcout."""
    return t_seq / k + surcout


# ---- le noyau canonique N-corps du chapitre (miroir exact du labo) ----
G13 = 0.5
EPS2_13 = 2.0
DT13 = 0.05


def etat_initial(n):
    """L'état initial en LATTICE carrée : k = ceil(√n), espacement 1.0,
    positions (col − (k−1)·0.5), vitesses patterns entiers ×0.02
    (((i·7)%5)−2 et ((i·11)%5)−2), masses 1.0 + 0.25·(i%4) — AUCUNE
    fonction trigonométrique : tout est déterministe, aucune graine."""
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


def accel_pair(x, y, m, i, j, G=G13, eps2=EPS2_13):
    """La force du corps i attiré par le corps j (facteur G·m[j]) :
    dx, dy, r² = dx²+dy²+eps², inv3 = 1/(r²·√r²), f = G·m[j]·inv3 —
    rend (f·dx, f·dy). C'est le helper NOMMÉ du moteur naïf : le profil
    compte ses appels (n·(n−1) par pas)."""
    dx = x[j] - x[i]
    dy = y[j] - y[i]
    r2 = dx * dx + dy * dy + eps2
    inv3 = 1.0 / (r2 * math.sqrt(r2))
    f = G * m[j] * inv3
    return f * dx, f * dy


def pas_naif(x, y, vx, vy, m, n, dt=DT13, G=G13, eps2=EPS2_13):
    """Le moteur naïf : double boucle i, j (j ≠ i), helper accel_pair PAR
    PAIRE (n·(n−1) évaluations — double comptage), accumulation dans
    l'ordre j croissant, PUIS Euler symplectique SYNCHRONE : toutes les
    accélérations depuis les positions courantes, v += a·dt, x += v·dt."""
    ax = [0.0] * n
    ay = [0.0] * n
    for i in range(n):
        s = 0.0
        t = 0.0
        for j in range(n):
            if j == i:
                continue
            fx, fy = accel_pair(x, y, m, i, j, G, eps2)
            s += fx
            t += fy
        ax[i] = s
        ay[i] = t
    for i in range(n):
        vx[i] += ax[i] * dt
        vy[i] += ay[i] * dt
        x[i] += vx[i] * dt
        y[i] += vy[i] * dt


def pas_specialise(x, y, vx, vy, m, n, dt=DT13, G=G13, eps2=EPS2_13):
    """Le moteur SPÉCIALISÉ : la même boucle avec l'arithmétique INLIGNÉE
    — MÊME association ((G·m[j])·inv3)·dx, MÊME ordre j croissant : le
    résultat est BIT-IDENTIQUE au naïf (l'inlinage est une optimisation
    pure, zéro dispatch)."""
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
            r2 = dx * dx + dy * dy + eps2
            inv3 = 1.0 / (r2 * math.sqrt(r2))
            f = G * m[j] * inv3
            s += f * dx
            t += f * dy
        ax[i] = s
        ay[i] = t
    for i in range(n):
        vx[i] += ax[i] * dt
        vy[i] += ay[i] * dt
        x[i] += vx[i] * dt
        y[i] += vy[i] * dt


def energie(x, y, vx, vy, m, n, G=G13, eps2=EPS2_13):
    """L'énergie mécanique : Σ½·m·v² (cinétique) − Σ_{i<j}
    G·m[i]·m[j]/√(r²+eps²) (potentielle adoucie) — le diagnostic de
    qualité du noyau (le moteur spécialisé doit la rendre AU BIT
    identique au naïf)."""
    ec = 0.0
    for i in range(n):
        ec += 0.5 * m[i] * (vx[i] * vx[i] + vy[i] * vy[i])
    ep = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j] - x[i]
            dy = y[j] - y[i]
            r2 = dx * dx + dy * dy + eps2
            ep -= G * m[i] * m[j] / math.sqrt(r2)
    return ec + ep


# ---- LE DÉFI : le diagnostic de performance complet ----
def diagnostic(n=100, p=0.95, s=100, k=8, dt=0.05, pas=10):
    """Le diagnostic complet : construit la lattice canonique (n corps,
    dt = 0.05, G = 0.5, eps² = 2.0), fait avancer `pas` pas avec le
    moteur naïf (la trajectoire ANCRÉE), rejoue les mêmes pas avec le
    moteur spécialisé (identité AU BIT), PROFILE un pas sur un état
    JETABLE (le profil ne touche pas la trajectoire), compte la
    complexité, calcule les gains promis, tient le contrat de
    partitionnement — et rapporte le TOUT en DIX clés.
    Ancres (défaut n=100, p=0.95, s=100, k=8, pas=10) : paires 4950,
    appels_force 9900 = n·(n−1), amdahl 16.806722689075617, plafond
    19.999999999999982, fps 59.99999999999999, morceaux 8,
    somme_tailles 100, compte_identique True, pas_identique True,
    energie -1062.417531498597.
    (Résultat attendu : un dict de DIX clés.)
    """
    # 1) la trajectoire ancrée : moteur naïf sur un état frais
    x, y, vx, vy, m = etat_initial(n)
    for _ in range(pas):
        pas_naif(x, y, vx, vy, m, n, dt)
    e = energie(x, y, vx, vy, m, n)
    # 2) la spécialisation : les MÊMES pas sur un DEUXIÈME état frais,
    #    moteur inliné — l'énergie doit coïncider AU BIT
    x2, y2, vx2, vy2, m2 = etat_initial(n)
    for _ in range(pas):
        pas_specialise(x2, y2, vx2, vy2, m2, n, dt)
    e2 = energie(x2, y2, vx2, vy2, m2, n)
    # 3) le profil d'UN pas sur un état JETABLE (ne touche pas la
    #    trajectoire) : le compteur CONFIRME le comptage théorique
    xp, yp, vxp, vyp, mp = etat_initial(n)
    pr = cProfile.Profile()
    pr.enable()
    pas_naif(xp, yp, vxp, vyp, mp, n, dt)
    pr.disable()
    appels = ncalls_de(pstats.Stats(pr), "accel_pair")
    # 4) le contrat de partitionnement sur la liste canonique
    morceaux = partage(list(range(n)), k)
    xs_fixe = [((i * 7) % 13) - 6 for i in range(n)]
    compte_par = compte_seuil_par_morceaux(xs_fixe, 0, k)
    compte_seq = sum(1 for v in xs_fixe if v > 0)
    # 5) les dix clés
    return {
        "paires": paires(n),
        "appels_force": appels,
        "amdahl": amdahl(p, s),
        "plafond": plafond_amdahl(p),
        "fps": fps_de(1000.0 / 60.0),
        "morceaux": k,
        "somme_tailles": sum(len(morceau) for morceau in morceaux),
        "compte_identique": compte_par == compte_seq,
        "pas_identique": e == e2,
        "energie": e,
    }
