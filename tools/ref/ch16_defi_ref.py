# Référence Ch.16/défi — Le rapport final
import math

PARCOURS = [
    (1, "Algèbre linéaire pour la physique", "fondations"),
    (2, "Calcul différentiel et séries de Taylor", "fondations"),
    (3, "Discrétisation et erreurs numériques", "fondations"),
    (4, "Calcul numérique vectorisé", "fondations"),
    (5, "ÉDO et méthode d'Euler", "edo_edp"),
    (6, "Schéma de Runge-Kutta d'ordre 4 (RK4)", "edo_edp"),
    (7, "Mécanique classique simulée", "physique"),
    (8, "Bases de la mécanique quantique", "quantique"),
    (9, "Équations aux dérivées partielles", "edo_edp"),
    (10, "Équation de Schrödinger dépendante du temps (1D)", "quantique"),
    (11, "Circuits quantiques", "quantique"),
    (12, "Méthodes de Monte Carlo et systèmes à plusieurs corps", "stochastique"),
    (13, "Haute Performance", "performance"),
    (14, "Simulation quantique à grande échelle", "performance"),
    (15, "Projet de spécialisation au choix", "projet"),
]
DOMAINES = ("fondations", "edo_edp", "physique", "quantique", "stochastique", "performance", "projet")
Z_RK4 = 2.785293563405282


def parcours():
    return list(PARCOURS)


def domaines():
    return DOMAINES


def comptes(parcours):
    c = {d: 0 for d in DOMAINES}
    for _, _, d in parcours:
        if d in c:
            c[d] += 1
    return c


def chapitres_du_domaine(parcours, domaine):
    return sorted(num for num, _, d in parcours if d == domaine)


def classement(parcours):
    c = comptes(parcours)
    return sorted(DOMAINES, key=lambda d: (-c[d], d))


def integrite(parcours):
    nums = [c[0] for c in parcours]
    if nums != list(range(1, 16)):
        return False
    if any(d not in DOMAINES for _, _, d in parcours):
        return False
    return sum(comptes(parcours).values()) == 15


def etat_plus():
    return [0.5, 0.5, 0.5, 0.5], [0.0, 0.0, 0.0, 0.0]


def appliquer_zz(re, im, theta):
    c = math.cos(theta)
    s = math.sin(theta)
    nre = []
    nim = []
    for i in range(4):
        if i == 0 or i == 3:
            nre.append(re[i] * c + im[i] * s)
            nim.append(im[i] * c - re[i] * s)
        else:
            nre.append(re[i] * c - im[i] * s)
            nim.append(im[i] * c + re[i] * s)
    return nre, nim


def rho_a(re, im):
    r00 = re[0] * re[0] + im[0] * im[0] + re[1] * re[1] + im[1] * im[1]
    r11 = re[2] * re[2] + im[2] * im[2] + re[3] * re[3] + im[3] * im[3]
    re01 = re[0] * re[2] + im[0] * im[2] + re[1] * re[3] + im[1] * im[3]
    im01 = im[0] * re[2] - re[0] * im[2] + im[1] * re[3] - re[1] * im[3]
    return {"r00": r00, "r11": r11, "re01": re01, "im01": im01}


def eigenvalues_rho(rho):
    tr = rho["r00"] + rho["r11"]
    det = rho["r00"] * rho["r11"] - (rho["re01"] * rho["re01"] + rho["im01"] * rho["im01"])
    disc = tr * tr - 4.0 * det
    if disc < 0.0:
        disc = 0.0
    rac = math.sqrt(disc)
    return 0.5 * (tr + rac), 0.5 * (tr - rac)


def entropie_tebd(theta):
    re, im = etat_plus()
    re, im = appliquer_zz(re, im, theta)
    rho = rho_a(re, im)
    l1, l2 = eigenvalues_rho(rho)
    s = 0.0
    for l in (l1, l2):
        if l > 0.0:
            s -= l * math.log(l)
    return s


def facteur(methode, z):
    if methode == "explicite":
        return 1.0 - z
    if methode == "rk4":
        z2 = z * z
        return 1.0 - z + z2 / 2.0 - z2 * z / 6.0 + z2 * z2 / 24.0
    if methode == "implicite":
        return 1.0 / (1.0 + z)
    raise ValueError(methode)


def stable(methode, z):
    return abs(facteur(methode, z)) <= 1.0


def integrer(lam, dt, n, methode):
    f = facteur(methode, lam * dt)
    y = 1.0
    for _ in range(n):
        y *= f
    return y


def cout(methode, n):
    return {"explicite": n, "rk4": 4 * n, "implicite": 2 * n}[methode]


def erreur(lam, dt, n, methode):
    return abs(integrer(lam, dt, n, methode) - math.exp(-lam * dt * n))


def ratio_convergence(lam, dt, n, methode):
    e1 = erreur(lam, dt, n, methode)
    e2 = erreur(lam, dt / 2.0, 2 * n, methode)
    return e1 / e2


def ordre_observe(lam, dt, n, methode):
    return math.log2(ratio_convergence(lam, dt, n, methode))


def somme_naive(xs):
    s = 0.0
    for x in xs:
        s += x
    return s


def somme_neumaier(xs):
    s = 0.0
    c = 0.0
    for x in xs:
        t = s + x
        if abs(s) >= abs(x):
            c += (s - t) + x
        else:
            c += (x - t) + s
        s = t
    return s + c


def z_limite(methode):
    if methode == "explicite":
        return 2.0
    if methode == "rk4":
        return Z_RK4
    if methode == "implicite":
        return None
    raise ValueError(methode)


def pas_min(methode, lam, T):
    zl = z_limite(methode)
    if zl is None:
        return 1
    return max(1, int(math.ceil(lam * T / zl)))


def cout_stable(methode, lam, T):
    per = {"explicite": 1, "rk4": 4, "implicite": 2}[methode]
    return pas_min(methode, lam, T) * per


def guide():
    return {
        "raide": {"methode": "implicite", "chapitre": 16},
        "n_corps": {"methode": "barneshut", "chapitre": 15},
        "etat_quantique_grand": {"methode": "mps", "chapitre": 14},
        "edp": {"methode": "differences_finies", "chapitre": 9},
        "stochastique": {"methode": "monte_carlo", "chapitre": 12},
        "integrale_lisse": {"methode": "rk4", "chapitre": 6},
    }


def choisir(probleme):
    g = guide()
    if probleme not in g:
        raise KeyError(probleme)
    return dict(g[probleme])


def rapport(n=10, lam=50, theta=0.4):
    """Le rapport final du capstone : cinq familles (bilan, tebd, raide, audit, guide)."""
    pts = parcours()
    re, im = etat_plus()
    re, im = appliquer_zz(re, im, theta)
    rho = rho_a(re, im)
    l1, l2 = eigenvalues_rho(rho)
    s = entropie_tebd(theta)
    dt = 1.0 / n
    z = lam * dt
    return {
        "bilan": {
            "chapitres": len(pts),
            "domaines": len(domaines()),
            "complet": integrite(pts),
        },
        "tebd": {
            "entropie": s,
            "lambda_max": l1,
            "lambda_min": l2,
        },
        "raide": {
            "z": z,
            "facteur_explicite": facteur("explicite", z),
            "facteur_rk4": facteur("rk4", z),
            "facteur_implicite": facteur("implicite", z),
            "stable_explicite": stable("explicite", z),
            "stable_rk4": stable("rk4", z),
            "stable_implicite": stable("implicite", z),
            "y_explicite": integrer(lam, dt, n, "explicite"),
            "y_rk4": integrer(lam, dt, n, "rk4"),
            "y_implicite": integrer(lam, dt, n, "implicite"),
        },
        "audit": {
            "somme_naive": somme_naive([1e16, 1.0, -1e16]),
            "somme_neumaier": somme_neumaier([1e16, 1.0, -1e16]),
            "temps_ancres": False,
            "statut_ops": "exact",
            "statut_chrono": "vivant",
        },
        "guide": {
            "raide": choisir("raide")["methode"],
            "n_corps": choisir("n_corps")["methode"],
            "etat_quantique_grand": choisir("etat_quantique_grand")["methode"],
        },
    }
