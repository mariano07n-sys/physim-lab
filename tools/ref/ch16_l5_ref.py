# Référence Ch.16/L5 — La boussole du capstone
import math

Z_RK4 = 2.785293563405282


def z_limite(methode):
    """Frontière de stabilité sur l'axe réel : 2.0, Z_RK4, None (inconditionnel)."""
    if methode == "explicite":
        return 2.0
    if methode == "rk4":
        return Z_RK4
    if methode == "implicite":
        return None
    raise ValueError(methode)


def pas_min(methode, lam, T):
    """Nombre minimal de pas stables pour intégrer [0, T] : ceil(λ·T / z_limite)."""
    zl = z_limite(methode)
    if zl is None:
        return 1
    return max(1, int(math.ceil(lam * T / zl)))


def cout_stable(methode, lam, T):
    """Coût stable = pas_min × coût par pas (1, 4, 2)."""
    per = {"explicite": 1, "rk4": 4, "implicite": 2}[methode]
    return pas_min(methode, lam, T) * per


def guide():
    """La boussole du capstone : problème → méthode et chapitre."""
    return {
        "raide": {"methode": "implicite", "chapitre": 16},
        "n_corps": {"methode": "barneshut", "chapitre": 15},
        "etat_quantique_grand": {"methode": "mps", "chapitre": 14},
        "edp": {"methode": "differences_finies", "chapitre": 9},
        "stochastique": {"methode": "monte_carlo", "chapitre": 12},
        "integrale_lisse": {"methode": "rk4", "chapitre": 6},
    }


def choisir(probleme):
    """Renvoie une copie du conseil pour un problème (KeyError si inconnu)."""
    g = guide()
    if probleme not in g:
        raise KeyError(probleme)
    return dict(g[probleme])
