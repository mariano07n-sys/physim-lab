# Ch. 16 / Défi — Le rapport final
#
# Le capstone : recopiez les briques des leçons 1-5 et assemblez en CINQ
# familles le bilan du parcours, le TEBD, l'EDO raide, l'audit des sommes
# et la boussole. Aucun temps n'est ancré — le rapport est DÉTERMINISTE.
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


# ---- briques à RECOPIER depuis les leçons 1-5 (inchangées) ----
def parcours():
    """À RECOPIER de la leçon 1 : list(PARCOURS)."""
    ...


def domaines():
    """À RECOPIER de la leçon 1 : DOMAINES."""
    ...


def comptes(parcours):
    """À RECOPIER de la leçon 1 : les comptes par domaine."""
    ...


def chapitres_du_domaine(parcours, domaine):
    """À RECOPIER de la leçon 1."""
    ...


def classement(parcours):
    """À RECOPIER de la leçon 1."""
    ...


def integrite(parcours):
    """À RECOPIER de la leçon 1 : contrat 1..15, domaines valides, total 15."""
    ...


def etat_plus():
    """À RECOPIER de la leçon 2 : ([0.5]*4, [0.0]*4)."""
    ...


def appliquer_zz(re, im, theta):
    """À RECOPIER de la leçon 2 : phase −θ sur 00/11, +θ sur 01/10."""
    ...


def rho_a(re, im):
    """À RECOPIER de la leçon 2 : matrice réduite 2×2."""
    ...


def eigenvalues_rho(rho):
    """À RECOPIER de la leçon 2 : λ± = (T ± √max(0, T²−4D))/2."""
    ...


def entropie_tebd(theta):
    """À RECOPIER de la leçon 2 : S = −Σ λ ln λ."""
    ...


def facteur(methode, z):
    """À RECOPIER de la leçon 3 : 1−z, polynôme RK4, 1/(1+z)."""
    ...


def stable(methode, z):
    """À RECOPIER de la leçon 3 : |R(z)| ≤ 1 (bord inclus)."""
    ...


def integrer(lam, dt, n, methode):
    """À RECOPIER de la leçon 3 : R(λ·dt)^n par multiplications."""
    ...


def cout(methode, n):
    """À RECOPIER de la leçon 3 : n, 4n, 2n."""
    ...


def erreur(lam, dt, n, methode):
    """À RECOPIER de la leçon 3 : |y_n − exp(−λ·dt·n)|."""
    ...


def somme_naive(xs):
    """À RECOPIER de la leçon 4 : somme séquentielle."""
    ...


def somme_neumaier(xs):
    """À RECOPIER de la leçon 4 : somme compensée de Neumaier."""
    ...


def z_limite(methode):
    """À RECOPIER de la leçon 5 : 2.0 / Z_RK4 / None."""
    ...


def pas_min(methode, lam, T):
    """À RECOPIER de la leçon 5 : ceil(λ·T / z_limite), max(1, …)."""
    ...


def cout_stable(methode, lam, T):
    """À RECOPIER de la leçon 5 : pas_min × coût par pas."""
    ...


def guide():
    """À RECOPIER de la leçon 5 : la boussole (6 problèmes)."""
    ...


def choisir(probleme):
    """À RECOPIER de la leçon 5 : conseil par problème."""
    ...


# ---- la brique du défi ----
def rapport(n=10, lam=50, theta=0.4):
    """Le rapport final du capstone : CINQ familles exactement.
    "bilan": {"chapitres": 15, "domaines": 7, "complet": True} ;
    "tebd": {"entropie", "lambda_max", "lambda_min"} ;
    "raide": {"z", "facteur_explicite", "facteur_rk4", "facteur_implicite",
              "stable_explicite", "stable_rk4", "stable_implicite",
              "y_explicite", "y_rk4", "y_implicite"} ;
    "audit": {"somme_naive": 0.0, "somme_neumaier": 1.0, "temps_ancres": False,
              "statut_ops": "exact", "statut_chrono": "vivant"} ;
    "guide": {"raide": "implicite", "n_corps": "barneshut",
              "etat_quantique_grand": "mps"}.
    Ancres défaut (n=10, lam=50, theta=0.4) : z = 5.0,
    facteurs −4.0 / 13.708333333333336 / 0.16666666666666666,
    stables False / False / True, y 1048576.0 / 234340073814.263 /
    1.6538171687920194e-08, S 0.4255547592869223, λ 0.8483533546735826
    et 0.1516466453264173. Miroirs : theta = π/4 → S = ln 2 ; theta = 0 →
    (1.0, 0.0) ; n = 20 → z = 2.5 (rk4 stable) ; lam = 100 → z = 10.0.
    (Résultat attendu : un dict de 5 clés.)
    """
    # TODO : assembler les cinq familles avec les briques des leçons 1-5
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
r = rapport()
print("défaut :", r)
print("miroir theta = π/4 :", rapport(theta=math.pi / 4)["tebd"])
print("miroir n = 20 :", rapport(n=20)["raide"])
