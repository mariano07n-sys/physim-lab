def bonds_exact(n, chi):
    """Le planning de bonds d'un MPS chaîne ouverte : bond_i =
    min(2**i, 2**(n−i), χ) pour i ∈ 1..n−1 — monte, plafonne à
    min(2**(n//2), χ), redescend SYMÉTRIQUEMENT. Ancres : (4, 8) →
    [2, 4, 2] ; (10, 8) → [2, 4, 8, 8, 8, 8, 8, 4, 2] ;
    (20, 8) → [2, 4] + [8]·15 + [4, 2] ; max(14, 16) → 16.
    (Résultat attendu : une liste de n−1 ints.)
    """
    # TODO : return [min(2 ** i, 2 ** (n - i), chi) for i in range(1, n)]
    ...


def parametres_mps(n, chi):
    """Le compte de paramètres : Σ pré·2·b — pré = bond d'ENTRÉE, 1 pour
    le premier site puis le bond précédent. Ancres : (4, 8) → 36 ==
    1·2·2 + 2·2·4 + 4·2·2 ; (10, 8) → 676 ; (20, 8) → 1956 ;
    (30, 8) → 3236 ; (14, 8) → 1188 ; (14, 16) → 3748.
    (Résultat attendu : un int.)
    """
    # TODO : total = 0 ; pre = 1
    #        for b in bonds_exact(n, chi):
    #            total += pre * 2 * b ; pre = b
    #        return total
    ...


def parametres_naifs(n, chi):
    """Le compte d'un tenseur DENSE par site : n·2·χ² — le rival naïf.
    Ancres : (10, 8) → 1280, (30, 8) → 3840.
    (Résultat attendu : un int.)
    """
    # TODO : return n * 2 * chi * chi
    ...


def gain(n, chi):
    """Le gain flottant : 2**n / params. Ancres : (4, 8) →
    0.4444444444444444 (< 1 : l'MPS PAIE l'entête de structure) ;
    (10, 8) → 1.514792899408284 ; (20, 8) → 536.0817995910021 ;
    (30, 8) → 331811.4412855377.
    (Résultat attendu : un float.)
    """
    # TODO : return 2 ** n / parametres_mps(n, chi)
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("bonds_exact(4, 8) :", bonds_exact(4, 8), "   (attendu : [2, 4, 2])")
print("bonds_exact(10, 8) :", bonds_exact(10, 8),
      "   (attendu : [2, 4, 8, 8, 8, 8, 8, 4, 2])")
print("bonds_exact(20, 8) :", bonds_exact(20, 8),
      "   (attendu : [2, 4] + [8]·15 + [4, 2])")
print("max bonds (30, 8) :", max(bonds_exact(30, 8)),
      "   (attendu : 8 = min(2**15, 8))")
print("max bonds (14, 16) :", max(bonds_exact(14, 16)),
      "   (attendu : 16 = min(2**7, 16))")
print("parametres_mps(4, 8) :", parametres_mps(4, 8), "   (attendu : 36)")
print("parametres_mps(10, 8) :", parametres_mps(10, 8), "   (attendu : 676)")
print("parametres_naifs(10, 8) :", parametres_naifs(10, 8),
      "   (attendu : 1280)")
print("parametres_mps(30, 8) :", parametres_mps(30, 8), "   (attendu : 3236)")
print("gain(4, 8) :", gain(4, 8),
      "   (attendu : 0.4444444444444444 — < 1 : l'entête de structure)")
print("gain(30, 8) :", gain(30, 8),
      "   (attendu : 331811.4412855377 — l'exponentiel s'effondre)")
print("parametres_mps(14, 8) :", parametres_mps(14, 8),
      "   (attendu : 1188 — le défaut du défi)")
