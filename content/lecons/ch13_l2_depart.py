def paires(n):
    """Le nombre de PAIRES UNIQUES : n·(n−1)//2 — la division EST entière
    (//) : 100 → 4950, 200 → 19900, 1000 → 499500. C'est le mur O(N²)
    que le labo affiche à côté du curseur N.
    (Résultat attendu : un int.)
    """
    # TODO : return n * (n - 1) // 2
    ...


def paires_directes(n):
    """Le nombre d'ÉVALUATIONS de force du moteur naïf : n·(n−1) — chaque
    paire traitée DEUX fois ((i, j) puis (j, i)) : 100 → 9900, ratio 2.0
    EXACT avec paires(n).
    (Résultat attendu : un int.)
    """
    # TODO : return n * (n - 1)
    ...


def facteur_croissance(compte, n):
    """La signature expérimentale du grand O : le facteur compte(2·n)/
    compte(n) — ×2 sur un doublement = linéaire O(N), ×4 = quadratique
    O(N²). Ancres : compte = lambda n: n → 2.0 pile ;
    compte = lambda n: n*n → 4.0 pile ; compte = paires →
    4.002002002002002 (le terme −n laisse une trace). Division
    FLOTTANTE (/) : le facteur est un ratio.
    (Résultat attendu : un float.)
    """
    # TODO : return compte(2 * n) / compte(n)
    ...


def poids_octets(n):
    """L'ESPACE du noyau : cinq tableaux de n flottants (x, y, vx, vy, m)
    à 8 octets chacun — poids_octets(n) = n·8 : EXACTEMENT
    np.zeros(n).nbytes (float64 itemsize = 8). L'espace est LINÉAIRE
    quand le temps ne l'est pas.
    (Résultat attendu : un int.)
    """
    # TODO : return n * 8
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
import numpy as np

print("paires(10) :", paires(10), "   (attendu : 45)")
print("paires(100) :", paires(100), "   (attendu : 4950)")
print("paires(200) :", paires(200), "   (attendu : 19900)")
print("paires(1000) :", paires(1000), "   (attendu : 499500)")
print("paires_directes(100) :", paires_directes(100),
      "   (attendu : 9900 — ratio 2.0 avec paires(100) : le double "
      "comptage du naïf)")
print("facteur linéaire :", facteur_croissance(lambda n: n, 1000),
      "   (attendu : 2.0 pile — taille ×2, coût ×2)")
print("facteur quadratique :", facteur_croissance(lambda n: n * n, 1000),
      "   (attendu : 4.0 pile — ×4 sur un doublement = O(N²))")
print("facteur des paires :", facteur_croissance(paires, 1000),
      "   (attendu : 4.002002002002002)")
print("poids_octets(1000) :", poids_octets(1000), "vs np.zeros(1000).nbytes :",
      np.zeros(1000).nbytes, "   (attendu : 8000 des deux côtés)")
print("itemsize float64 :", np.dtype(np.float64).itemsize,
      "   (attendu : 8)")
print("ratio d'espace 1e5/1e3 :",
      np.zeros(100000).nbytes / np.zeros(1000).nbytes,
      "   (attendu : 100.0 — l'espace est linéaire)")
