import cProfile
import math
import pstats


# ---- briques à RECOPIER depuis les leçons 1-5 (inchangées) ----
def fps_de(ms):
    """À RECOPIER depuis la leçon 1 (inchangé) : 1000.0/ms."""
    ...


def mediane(xs):
    """À RECOPIER depuis la leçon 1 (inchangé) : l'élément du milieu du tri."""
    ...


def paires(n):
    """À RECOPIER depuis la leçon 2 (inchangé) : n·(n−1)//2."""
    ...


def paires_directes(n):
    """À RECOPIER depuis la leçon 2 (inchangé) : n·(n−1)."""
    ...


def profil(f):
    """À RECOPIER depuis la leçon 3 (inchangé) : cProfile enable/disable
    + pstats.Stats."""
    ...


def ncalls_de(stats, nom):
    """À RECOPIER depuis la leçon 3 (inchangé) : la SOMME des nc par NOM."""
    ...


def amdahl(p, s):
    """À RECOPIER depuis la leçon 4 (inchangé) : 1/((1−p) + p/s)."""
    ...


def plafond_amdahl(p):
    """À RECOPIER depuis la leçon 4 (inchangé) : 1/(1−p) — le mur flottant."""
    ...


def partage(xs, k):
    """À RECOPIER depuis la leçon 5 (inchangé) : base + 1 pour les premiers."""
    ...


def recolle(morceaux):
    """À RECOPIER depuis la leçon 5 (inchangé) : la concaténation ordonnée."""
    ...


def compte_seuil_par_morceaux(xs, seuil, k):
    """À RECOPIER depuis la leçon 5 (inchangé) : le compte morceau par morceau."""
    ...


def temps_parallele(t_seq, k, surcout):
    """À RECOPIER depuis la leçon 5 (inchangé) : t_seq/k + surcout."""
    ...


# ---- le noyau canonique N-corps du chapitre (à implémenter) ----
G13 = 0.5
EPS2_13 = 2.0
DT13 = 0.05


def etat_initial(n):
    """La lattice carrée du chapitre : k = ceil(√n), espacement 1.0,
    positions x = (col − (k−1)·0.5), y = (row − (k−1)·0.5), vitesses
    vx = 0.02·(((i·7)%5)−2), vy = 0.02·(((i·11)%5)−2), masses
    m = 1.0 + 0.25·(i%4) — AUCUNE fonction trigonométrique, aucune
    graine : tout est déterministe. Ancres (n = 200, k = 15) : x[199] =
    −3.0, y[199] = 6.0, m[199] = 1.75.
    (Résultat attendu : cinq listes de n floats.)
    """
    # TODO : k = int(math.ceil(math.sqrt(n)))
    #        ... col = i % k ; row = i // k
    ...
    return x, y, vx, vy, m


def accel_pair(x, y, m, i, j, G=G13, eps2=EPS2_13):
    """La force du corps i attiré par le corps j (facteur G·m[j]) :
    dx = x[j]−x[i], dy = y[j]−y[i], r2 = dx²+dy²+eps², inv3 = 1/(r²·√r²),
    f = G·m[j]·inv3 — rend (f·dx, f·dy). C'est le helper NOMMÉ du moteur
    naïf : le profil compte ses appels (n·(n−1) par pas).
    (Résultat attendu : le tuple (fx, fy) de floats.)
    """
    # TODO : dx = x[j] - x[i] ; dy = y[j] - y[i]
    #        r2 = dx * dx + dy * dy + eps2
    #        inv3 = 1.0 / (r2 * math.sqrt(r2))
    #        f = G * m[j] * inv3
    #        return f * dx, f * dy
    ...


def pas_naif(x, y, vx, vy, m, n, dt=DT13, G=G13, eps2=EPS2_13):
    """Le moteur naïf : double boucle i, j (j ≠ i), helper accel_pair PAR
    PAIRE (n·(n−1) évaluations — double comptage), accumulation dans
    l'ordre j croissant, PUIS Euler symplectique SYNCHRONE : toutes les
    accélérations depuis les positions courantes, puis v += a·dt, puis
    x += v·dt.
    (Résultat attendu : les listes x, y, vx, vy MODIFIÉES en place.)
    """
    # TODO : ax = [0.0]*n ; ay = [0.0]*n
    #        for i in range(n):
    #            s = 0.0 ; t = 0.0
    #            for j in range(n):
    #                if j == i: continue
    #                fx, fy = accel_pair(x, y, m, i, j, G, eps2)
    #                s += fx ; t += fy
    #            ax[i] = s ; ay[i] = t
    #        for i in range(n):
    #            vx[i] += ax[i] * dt ; vy[i] += ay[i] * dt
    #            x[i] += vx[i] * dt ; y[i] += vy[i] * dt
    ...


def pas_specialise(x, y, vx, vy, m, n, dt=DT13, G=G13, eps2=EPS2_13):
    """Le moteur SPÉCIALISÉ : la même boucle avec l'arithmétique INLIGNÉE
    (copiez le corps et remplacez l'appel d'accel_pair par ses quatre
    lignes) — MÊME association ((G·m[j])·inv3)·dx, MÊME ordre j croissant
    : BIT-IDENTIQUE au naïf (l'inlinage est une optimisation pure).
    (Résultat attendu : les listes MODIFIÉES, identiques au naïf au bit.)
    """
    # TODO : comme pas_naif, mais avec dx/dy/r2/inv3/f EN LIGNE
    ...


def energie(x, y, vx, vy, m, n, G=G13, eps2=EPS2_13):
    """L'énergie mécanique : Σ½·m·v² − Σ_{i<j} G·m[i]·m[j]/√(r²+eps²) —
    le diagnostic de qualité du noyau. Ancres : n = 100 → E(0) =
    −1058.0240258164583, E(10 pas) = −1062.417531498597 ; n = 200 →
    E(0) = −3227.3024901974995.
    (Résultat attendu : un float.)
    """
    # TODO : ec = 0.0 ; for i in range(n): ec += 0.5*m[i]*(vx[i]**2 + vy[i]**2)
    #        ep = 0.0 ; double boucle i < j :
    #        ep -= G*m[i]*m[j]/math.sqrt((x[j]-x[i])**2 + (y[j]-y[i])**2 + eps2)
    #        return ec + ep
    ...


# ---- LE DÉFI : le diagnostic de performance complet ----
def diagnostic(n=100, p=0.95, s=100, k=8, dt=0.05, pas=10):
    """Le diagnostic complet : trajectoire ANCRÉE (moteur naïf, `pas`
    pas), MÊMES pas rejoués par le moteur spécialisé (identité AU BIT),
    PROFIL d'un pas sur un état JETABLE (le profil ne touche pas la
    trajectoire), contrat de partitionnement sur la liste canonique,
    conversions et gains — DIX clés : paires, appels_force (ncalls de
    accel_pair sur un pas == n·(n−1)), amdahl, plafond, fps (la
    CONVERSION fps_de(1000.0/60.0), pas une mesure), morceaux (k),
    somme_tailles (== n), compte_identique (bool), pas_identique (bool),
    energie.
    Ancres (défaut) : paires 4950, appels_force 9900, amdahl
    16.806722689075617, plafond 19.999999999999982, fps
    59.99999999999999, morceaux 8, somme_tailles 100, compte_identique
    True, pas_identique True, energie -1062.417531498597.
    (Résultat attendu : un dict de DIX clés.)
    """
    # TODO : x, y, vx, vy, m = etat_initial(n)
    #        for _ in range(pas): pas_naif(x, y, vx, vy, m, n, dt)
    #        e = energie(x, y, vx, vy, m, n)
    #        x2, ... = etat_initial(n)
    #        for _ in range(pas): pas_specialise(x2, y2, vx2, vy2, m2, n, dt)
    #        e2 = energie(x2, y2, vx2, vy2, m2, n)
    #        état JETABLE + profil d'UN pas : appels = ncalls de "accel_pair"
    #        morceaux = partage(list(range(n)), k)
    #        xs_fixe = [((i * 7) % 13) - 6 for i in range(n)]
    #        compte_par = compte_seuil_par_morceaux(xs_fixe, 0, k)
    #        compte_seq = sum(1 for v in xs_fixe if v > 0)
    #        return le dict des dix clés
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
d = diagnostic()
print("paires :", d["paires"], "   (attendu : 4950)")
print("appels_force :", d["appels_force"],
      "   (attendu : 9900 = 100·99 — le profil CONFIRME le comptage)")
print("amdahl :", d["amdahl"], "   (attendu : 16.806722689075617)")
print("plafond :", d["plafond"],
      "   (attendu : 19.999999999999982 — le mur flottant)")
print("fps :", d["fps"], "   (attendu : 59.99999999999999 — la conversion "
      "du budget, PAS une mesure)")
print("morceaux :", d["morceaux"], "somme_tailles :", d["somme_tailles"],
      "   (attendu : 8 et 100)")
print("compte_identique :", d["compte_identique"],
      "   (attendu : True — les comptes entiers sont associatifs)")
print("pas_identique :", d["pas_identique"],
      "   (attendu : True — le moteur spécialisé suit le naïf AU BIT)")
print("energie :", d["energie"], "   (attendu : -1062.417531498597)")
d50 = diagnostic(n=50)
print("miroir n=50 : paires", d50["paires"], "appels_force",
      d50["appels_force"], "energie", d50["energie"],
      "   (attendu : 1225, 2450, -330.5206540112097)")
