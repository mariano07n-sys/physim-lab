# Référence Ch.14/L4 — solution parfaite


def bonds_exact(n, chi):
    """Le planning de bonds d'un MPS chaîne ouverte : bond_i =
    min(2**i, 2**(n−i), χ) pour i ∈ 1..n−1 — il monte, plafonne à
    min(2**(n//2), χ), redescend SYMÉTRIQUEMENT (bonds(4, 8) = [2, 4, 2])."""
    return [min(2 ** i, 2 ** (n - i), chi) for i in range(1, n)]


def parametres_mps(n, chi):
    """Le compte de paramètres : Σ pré·2·b — pré = bond d'ENTRÉE, 1 pour
    le premier site puis le bond précédent : à n = 4, 1·2·2 + 2·2·4 +
    4·2·2 = 36."""
    total = 0
    pre = 1
    for b in bonds_exact(n, chi):
        total += pre * 2 * b
        pre = b
    return total


def parametres_naifs(n, chi):
    """Le compte d'un tenseur DENSE par site : n·2·χ² — le rival naïf que
    l'MPS bat dès que les bonds plafonnent."""
    return n * 2 * chi * chi


def gain(n, chi):
    """Le gain flottant : 2**n / params — 16/36 = 0.4444444444444444 < 1 à
    n = 4 (l'MPS PAIE l'entête de structure), 2**30/3236 =
    331811.4412855377 à n = 30 (l'exponentiel s'effondre)."""
    return 2 ** n / parametres_mps(n, chi)
