# --- Suite de validation Ch.13/L5 « Paralléliser : le contrat de partitionnement » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def partage(xs, k)`, `def recolle(morceaux)`, "
              "`def compte_seuil_par_morceaux(xs, seuil, k)` et "
              "`def temps_parallele(t_seq, k, surcout)` : la suite ne peut "
              "pas s'exécuter.")
_msg_tailles = ("Les tailles : partage(list(range(100)), 8) doit donner "
                "[13, 13, 13, 13, 12, 12, 12, 12] — base = 100//8 = 12 pour "
                "TOUS, +1 pour les 100 % 8 = 4 PREMIERS morceaux ; 8 morceaux, "
                "somme == 100. Un [12]×8 ou [13]×8 signale un reste perdu ou "
                "distribué au mauvais endroit.")
_msg_contrat = ("Le CONTRAT du partitionnement : recollé(partagé(xs, k)) == xs "
                "AU BIT pour k = 7 et k = 3 (comme pour k = 8), avec les "
                "tailles [15, 15, 14, 14, 14, 14, 14] (100/7) et [34, 33, 33] "
                "(100/3) — le reste est DISTRIBUÉ (un au début), jamais perdu "
                "ni dupliqué : si recolle != xs, des éléments ont sauté ou "
                "doublé, et TOUT le calcul parallèle qui suit est invalide.")
_msg_vide = ("k > n : partage([10, 20, 30], 5) donne [1, 1, 1, 0, 0] — des "
             "morceaux VIDES sont permis, jamais une erreur (pas d'exception, "
             "pas de morceau fabriqué de toutes pièces) ; recolle rend "
             "[10, 20, 30] et len == 5.")
_msg_assoc = ("Le compte associatif : la liste fixe (((i·7)%13)−6, i < 100) a "
              "EXACTEMENT 46 valeurs > 0 — séquentiel == 46, ET "
              "compte_seuil_par_morceaux(xs, 0, k) == 46 pour k ∈ {1, 8, 13} : "
              "compter est ASSOCIATIF, le partitionnement ne change RIEN au "
              "résultat. Un compte différent signale un doublon ou une perte "
              "dans le partage (le contrat saute avant même le calcul).")
_msg_surcout = ("Le modèle de coût : temps_parallele(10.0, 5, 0.0) == 2.0 "
                "pile, (9.0, 3, 0.5) == 3.5, (16.0, 8, 0.0) == 2.0, "
                "(10.0, 5, 6.0) == 8.0 — le SURCOÛT s'ajoute au temps "
                "partagé : un surcoût de 6.0 fait tomber le gain de ×5 à "
                "×1.25. La formule est t_seq/k + surcout, le surcoût APRÈS.")
_msg_contrat2 = ("Le contrat à l'échelle : recollé(partagé(list(range(200)), "
                 "8)) == list(range(200)) AU BIT, tailles [25]×8, ET le "
                 "compte par 8 morceaux de la liste fixe (i < 200) == le "
                 "compte séquentiel (égalité stricte, valeur libre) — le "
                 "CONTRAT tient à toute échelle : sans lui, aucun calcul "
                 "parallèle ne mérite de tourner.")


def xs_fixe(n):
    return [((i * 7) % 13) - 6 for i in range(n)]


try:
    m8 = partage(list(range(100)), 8)
    _chk("les tailles 100/8 : [13, 13, 13, 13, 12, 12, 12, 12], somme == 100",
         [len(m) for m in m8] == [13, 13, 13, 13, 12, 12, 12, 12]
         and len(m8) == 8 and sum(len(m) for m in m8) == 100, _msg_tailles)

    m7 = partage(list(range(100)), 7)
    m3 = partage(list(range(100)), 3)
    _chk("les autres partages : [15, 15, 14, 14, 14, 14, 14] et [34, 33, 33], "
         "recolle == 0..99 au bit",
         [len(m) for m in m7] == [15, 15, 14, 14, 14, 14, 14]
         and [len(m) for m in m3] == [34, 33, 33]
         and recolle(m7) == list(range(100))
         and recolle(m3) == list(range(100)), _msg_contrat)

    m5 = partage([10, 20, 30], 5)
    _chk("k > n : [1, 1, 1, 0, 0], recolle == [10, 20, 30], len == 5",
         [len(m) for m in m5] == [1, 1, 1, 0, 0]
         and recolle(m5) == [10, 20, 30] and len(m5) == 5, _msg_vide)

    xsf = xs_fixe(100)
    seq = sum(1 for v in xsf if v > 0)
    _chk("le compte associatif : 46 séquentiel, 46 par k ∈ {1, 8, 13}",
         seq == 46 and compte_seuil_par_morceaux(xsf, 0, 1) == 46
         and compte_seuil_par_morceaux(xsf, 0, 8) == 46
         and compte_seuil_par_morceaux(xsf, 0, 13) == 46, _msg_assoc)

    _chk("le modèle de coût : 2.0 / 3.5 / 2.0 / 8.0 (le surcoût mange le gain)",
         temps_parallele(10.0, 5, 0.0) == 2.0
         and temps_parallele(9.0, 3, 0.5) == 3.5
         and temps_parallele(16.0, 8, 0.0) == 2.0
         and temps_parallele(10.0, 5, 6.0) == 8.0, _msg_surcout)

    xs200 = list(range(200))
    m200 = partage(xs200, 8)
    xsf200 = xs_fixe(200)
    _chk("le contrat échelle : recollé(partagé(0..199, 8)) == 0..199, [25]×8, "
         "compte par morceaux == séquentiel",
         recolle(m200) == xs200
         and [len(m) for m in m200] == [25] * 8
         and compte_seuil_par_morceaux(xsf200, 0, 8)
         == sum(1 for v in xsf200 if v > 0), _msg_contrat2)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
