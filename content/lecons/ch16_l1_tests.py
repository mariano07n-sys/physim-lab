# --- Suite de validation Ch.16/L1 « Le bilan des 15 chapitres » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_parc = ("Le parcours compte 15 chapitres, numérotés 1..15 dans l'ordre, avec les 7 domaines "
             "du prototype : fondations, edo_edp, physique, quantique, stochastique, performance, projet.")
_msg_dom = ("Les 7 domaines sont ('fondations', 'edo_edp', 'physique', 'quantique', 'stochastique', "
            "'performance', 'projet') — le tuple DOMAINES.")
_msg_comp = ("Les comptes par domaine : fondations 4, edo_edp 3, physique 1, quantique 3, "
             "stochastique 1, performance 2, projet 1 — total 15.")
_msg_chap = ("chapitres_du_domaine : 'quantique' → [8, 10, 11], 'edo_edp' → [5, 6, 9], "
             "'performance' → [13, 14], 'fondations' → [1, 2, 3, 4], inconnu → [].")
_msg_class = ("Le classement par compte décroissant puis nom croissant : "
              "['fondations', 'edo_edp', 'quantique', 'performance', 'physique', 'projet', 'stochastique'].")
_msg_int = ("integrite exige les numéros 1..15 uniques dans l'ordre, des domaines valides et "
            "un total de 15 : True sur le parcours, False dès qu'on retire un chapitre, "
            "qu'on introduit un domaine inconnu, un doublon ou un désordre.")

try:
    p = parcours()
    cond_p = (isinstance(p, list) and len(p) == 15
              and all(isinstance(c, tuple) and len(c) == 3 for c in p)
              and [c[0] for c in p] == list(range(1, 16))
              and p[0] == (1, "Algèbre linéaire pour la physique", "fondations")
              and p[14] == (15, "Projet de spécialisation au choix", "projet")
              and all(c[2] in domaines() for c in p))
    _chk("le parcours : 15 chapitres numérotés 1..15", cond_p, _msg_parc)

    _chk("les domaines : tuple de 7",
         domaines() == ("fondations", "edo_edp", "physique", "quantique",
                        "stochastique", "performance", "projet")
         and isinstance(domaines(), tuple) and len(domaines()) == 7, _msg_dom)

    c = comptes(p)
    _chk("les comptes par domaine : 4/3/1/3/1/2/1",
         c == {"fondations": 4, "edo_edp": 3, "physique": 1, "quantique": 3,
               "stochastique": 1, "performance": 2, "projet": 1}
         and sum(c.values()) == 15, _msg_comp)

    _chk("chapitres par domaine : quantique [8, 10, 11], edo_edp [5, 6, 9]",
         chapitres_du_domaine(p, "quantique") == [8, 10, 11]
         and chapitres_du_domaine(p, "edo_edp") == [5, 6, 9]
         and chapitres_du_domaine(p, "performance") == [13, 14]
         and chapitres_du_domaine(p, "fondations") == [1, 2, 3, 4]
         and chapitres_du_domaine(p, "inconnu") == [], _msg_chap)

    cl = classement(p)
    _chk("le classement : comptes décroissants, puis nom",
         cl == ["fondations", "edo_edp", "quantique", "performance",
                "physique", "projet", "stochastique"]
         and len(cl) == 7, _msg_class)

    sans15 = [x for x in p if x[0] != 15]
    dom_bad = list(p)
    dom_bad[0] = (1, dom_bad[0][1], "inconnu")
    dup = list(p)
    dup[1] = (1, dup[1][1], dup[1][2])
    desordre = list(p)
    desordre[0], desordre[1] = desordre[1], desordre[0]
    _chk("l'intégrité : True sur le parcours, False sur 4 copies fautives",
         integrite(p) is True and integrite(sans15) is False
         and integrite(dom_bad) is False and integrite(dup) is False
         and integrite(desordre) is False, _msg_int)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
