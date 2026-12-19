# Référence Ch.13/L2 — solution parfaite


def paires(n):
    """Le nombre de PAIRES UNIQUES : n·(n−1)//2 — 100 → 4950, 200 → 19900,
    1000 → 499500. La division EST entière (//) : le résultat est un int,
    le labo l'affiche à côté du curseur N."""
    return n * (n - 1) // 2


def paires_directes(n):
    """Le nombre d'ÉVALUATIONS de force du moteur naïf : n·(n−1) — chaque
    paire est traitée DEUX fois ((i, j) puis (j, i)) : 100 → 9900, ratio
    2.0 EXACT avec paires(n). C'est le double comptage que le profil
    confirme au chapitre (leçon 4 du défi)."""
    return n * (n - 1)


def facteur_croissance(compte, n):
    """La signature expérimentale du grand O : le facteur f(2n)/f(n) —
    ×2 sur un doublement = linéaire O(N), ×4 = quadratique O(N²).
    facteur_croissance(lambda n: n, 1000) = 2.0 pile ;
    facteur_croissance(lambda n: n*n, 1000) = 4.0 pile ;
    facteur_croissance(paires, 1000) = 4.002002002002002 — le terme −n
    devient négligeable mais laisse une trace mesurable. Division
    FLOTTANTE (/) : le facteur est un ratio."""
    return compte(2 * n) / compte(n)


def poids_octets(n):
    """L'ESPACE du noyau : cinq tableaux de n flottants (x, y, vx, vy, m)
    à 8 octets chacun — poids_octets(n) = n·8, EXACTEMENT
    np.zeros(n).nbytes (float64 itemsize = 8) : l'espace est LINÉAIRE
    quand le temps ne l'est pas."""
    return n * 8
