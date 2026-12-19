def partage(xs, k):
    """Le partitionnement : n = len(xs) ; base = n//k pour TOUS, +1 pour
    les n % k PREMIERS morceaux — 100 en 8 → [13, 13, 13, 13, 12, 12,
    12, 12] ; 100 en 7 → [15, 15, 14, 14, 14, 14, 14] ; 100 en 3 →
    [34, 33, 33] ; 3 éléments en 5 → [1, 1, 1, 0, 0] (des morceaux VIDES,
    jamais une erreur). Découpage séquentiel, ordre préservé.
    (Résultat attendu : une liste de k listes.)
    """
    # TODO : n = len(xs) ; base = n // k ; rest = n % k
    #        morceaux = [] ; p = 0
    #        for c in range(k):
    #            taille = base + (1 if c < rest else 0)
    #            morceaux.append(xs[p:p + taille])
    #            p += taille
    #        return morceaux
    ...


def recolle(morceaux):
    """Le recollage : la concaténation DANS L'ORDRE —
    recollé(partagé(xs, k)) == xs AU BIT est LE contrat : rien perdu,
    rien dupliqué, rien réordonné.
    (Résultat attendu : une liste.)
    """
    # TODO : out = [] ; for morceau in morceaux : out.extend(morceau)
    #        return out
    ...


def compte_seuil_par_morceaux(xs, seuil, k):
    """Le compte morceau par morceau : compter les v > seuil en passant
    par partage — les comptes entiers sont ASSOCIATIFS : la liste fixe
    donne 46 séquentiel, 46 par 8 morceaux, 46 par 13.
    (Résultat attendu : un int.)
    """
    # TODO : total = 0
    #        for morceau in partage(xs, k):
    #            for v in morceau:
    #                if v > seuil:
    #                    total += 1
    #        return total
    ...


def temps_parallele(t_seq, k, surcout):
    """Le modèle de coût : t_seq/k + surcout — le surcoût s'AJOUTE au
    temps partagé. Ancres : (10.0, 5, 0.0) → 2.0, (9.0, 3, 0.5) → 3.5,
    (16.0, 8, 0.0) → 2.0, (10.0, 5, 6.0) → 8.0 (le surcoût MANGE le
    gain : 8.0 au lieu de 2.0).
    (Résultat attendu : un float.)
    """
    # TODO : return t_seq / k + surcout
    ...


# La liste fixe du chapitre (FOURNIE) : xs[i] = ((i·7) % 13) − 6
xs_fixe = [((i * 7) % 13) - 6 for i in range(100)]

# Zone de tests locale : tu peux modifier et exécuter librement
m8 = partage(list(range(100)), 8)
print("tailles 100/8 :", [len(m) for m in m8],
      "   (attendu : [13, 13, 13, 13, 12, 12, 12, 12] — base+1 pour les "
      "n % k premiers)")
print("tailles 100/7 :", [len(m) for m in partage(list(range(100)), 7)],
      "   (attendu : [15, 15, 14, 14, 14, 14, 14])")
print("tailles 100/3 :", [len(m) for m in partage(list(range(100)), 3)],
      "   (attendu : [34, 33, 33])")
print("k > n : tailles 3 éléments/5 :",
      [len(m) for m in partage([10, 20, 30], 5)],
      "   (attendu : [1, 1, 1, 0, 0] — des morceaux vides, jamais une erreur)")
print("le contrat au bit : recollé(partagé(0..99, 8)) == 0..99 :",
      recolle(m8) == list(range(100)))
seq = sum(1 for v in xs_fixe if v > 0)
print("compte séquentiel des v > 0 :", seq, "   (attendu : 46)")
for kk in (1, 8, 13):
    print("  par", kk, "morceaux :", compte_seuil_par_morceaux(xs_fixe, 0, kk),
          "   (attendu : 46 — les comptes entiers sont associatifs)")
print("temps_parallele(10.0, 5, 0.0) :", temps_parallele(10.0, 5, 0.0),
      "   (attendu : 2.0 pile)")
print("temps_parallele(9.0, 3, 0.5) :", temps_parallele(9.0, 3, 0.5),
      "   (attendu : 3.5 — le surcoût se paye)")
print("temps_parallele(10.0, 5, 6.0) :", temps_parallele(10.0, 5, 6.0),
      "   (attendu : 8.0 — un surcoût de 6.0 mange presque tout le gain)")
