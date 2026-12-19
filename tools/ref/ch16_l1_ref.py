# Référence Ch.16/L1 — La carte du parcours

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


def parcours():
    """Les 15 chapitres du prototype : (numéro, titre, domaine)."""
    return list(PARCOURS)


def domaines():
    """Le tuple des 7 domaines du parcours."""
    return DOMAINES


def comptes(parcours):
    """Compte les chapitres de chaque domaine (dict à 7 clés)."""
    c = {d: 0 for d in DOMAINES}
    for _, _, d in parcours:
        if d in c:
            c[d] += 1
    return c


def chapitres_du_domaine(parcours, domaine):
    """Numéros triés du domaine (liste vide si domaine inconnu)."""
    return sorted(num for num, _, d in parcours if d == domaine)


def classement(parcours):
    """Domaines classés par compte décroissant, puis par nom croissant."""
    c = comptes(parcours)
    return sorted(DOMAINES, key=lambda d: (-c[d], d))


def integrite(parcours):
    """Contrat : numéros 1..15 uniques dans l'ordre, domaines valides, total 15."""
    nums = [c[0] for c in parcours]
    if nums != list(range(1, 16)):
        return False
    if any(d not in DOMAINES for _, _, d in parcours):
        return False
    return sum(comptes(parcours).values()) == 15
