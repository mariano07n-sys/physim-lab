# Référence Ch.13/L5 — solution parfaite


def partage(xs, k):
    """Le partitionnement : n = len(xs) ; base = n//k pour TOUS les
    morceaux, +1 pour les n % k PREMIERS — 100 en 8 → [13, 13, 13, 13,
    12, 12, 12, 12] ; 100 en 7 → [15, 15, 14, 14, 14, 14, 14] ; 3
    éléments en 5 → [1, 1, 1, 0, 0] (des morceaux VIDES, jamais une
    erreur). Le découpage est séquentiel, l'ordre est préservé."""
    n = len(xs)
    base = n // k
    rest = n % k
    morceaux = []
    p = 0
    for c in range(k):
        taille = base + (1 if c < rest else 0)
        morceaux.append(xs[p:p + taille])
        p += taille
    return morceaux


def recolle(morceaux):
    """Le recollage : la concaténation dans l'ordre —
    recollé(partagé(xs, k)) == xs AU BIT est LE contrat : rien perdu,
    rien dupliqué, rien réordonné."""
    out = []
    for morceau in morceaux:
        out.extend(morceau)
    return out


def compte_seuil_par_morceaux(xs, seuil, k):
    """Le compte morceau par morceau : les comptes entiers sont
    ASSOCIATIFS — compter les v > 0 de la liste fixe donne 46 séquentiel,
    46 par 8 morceaux, 46 par 13 : le contrat de partitionnement ne
    change RIEN au résultat."""
    total = 0
    for morceau in partage(xs, k):
        for v in morceau:
            if v > seuil:
                total += 1
    return total


def temps_parallele(t_seq, k, surcout):
    """Le modèle de coût : t_seq/k + surcout — 10.0/5 sans surcoût → 2.0,
    9.0/3 avec 0.5 → 3.5, et un surcoût de 6.0 MANGE le gain (8.0 au lieu
    de 2.0) : le démarrage, la communication et le recollage peuvent tout
    avaler. Mesurer le surcoût AVANT de promettre."""
    return t_seq / k + surcout
