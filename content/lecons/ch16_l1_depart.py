# Ch. 16 / Leçon 1 — La carte du parcours
#
# Bilan des 15 chapitres : le parcours, ses 7 domaines, leurs comptes.
# Implémentez les six fonctions demandées.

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
    """Renvoie la liste des 15 triplets (numéro, titre, domaine)."""
    # TODO : return list(PARCOURS)
    ...


def domaines():
    """Renvoie le tuple des 7 domaines."""
    # TODO : return DOMAINES
    ...


def comptes(parcours):
    """Compte les chapitres de chaque domaine (dict à 7 clés).
    Ancres : {'fondations': 4, 'edo_edp': 3, 'physique': 1,
    'quantique': 3, 'stochastique': 1, 'performance': 2, 'projet': 1}.
    (Résultat attendu : un dict.)
    """
    # TODO
    ...


def chapitres_du_domaine(parcours, domaine):
    """Numéros triés des chapitres du domaine ([] si inconnu).
    Ancres : 'quantique' → [8, 10, 11], 'edo_edp' → [5, 6, 9],
    'performance' → [13, 14], 'fondations' → [1, 2, 3, 4].
    (Résultat attendu : une liste.)
    """
    # TODO
    ...


def classement(parcours):
    """Domaines classés par compte décroissant, puis par nom croissant.
    Ancre : ['fondations', 'edo_edp', 'quantique', 'performance',
    'physique', 'projet', 'stochastique'].
    (Résultat attendu : une liste.)
    """
    # TODO
    ...


def integrite(parcours):
    """Contrat : numéros 1..15 uniques dans l'ordre, domaines valides, total 15.
    Ancres : integrite(parcours()) is True ; une copie sans le ch. 15,
    avec un domaine inconnu ou un numéro dupliqué → False.
    (Résultat attendu : un bool.)
    """
    # TODO
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("comptes :", comptes(parcours()))
print("attendu :", {'fondations': 4, 'edo_edp': 3, 'physique': 1, 'quantique': 3,
                    'stochastique': 1, 'performance': 2, 'projet': 1})
print("classement :", classement(parcours()))
print("quantique :", chapitres_du_domaine(parcours(), "quantique"))
print("intégrité :", integrite(parcours()), "   (attendu : True)")
