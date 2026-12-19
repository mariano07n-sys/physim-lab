# --- Suite de validation Ch.15/L1 « Le cahier des charges » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_fam = ("Les familles de critères sont au nombre de 4 : ('physique', 'code', "
            "'performance', 'honnetete') — la grille de Best Practices reformulée.")
_msg_cahier = ("Le cahier des charges doit noter 3 candidats ('A', 'B', 'C') sur les 4 familles. "
               "B (TEBD) échoue au code (< 3), C (EDO raide) échoue à la performance (< 3), "
               "et A (Barnes-Hut) satisfait toutes les familles (>= 3).")
_msg_ret = ("Seul le candidat 'A' satisfait toutes les familles avec une note >= 3 partout : "
            "retenu(cahier) doit renvoyer ['A'].")
_msg_dir = ("La somme directe calcule chaque paire de corps : n·(n−1) interactions. "
            "ops_direct(1) = 0, ops_direct(100) = 9900, ops_direct(2000) = 3998000.")
_msg_gain = ("Le gain d'opérations est ops_direct / ops_bh — le mur direct divisé par le mesuré : "
             "9900/5392 = 1.836053412462908, et 999000/106625 = 9.3692848769050 à n = 1000. "
             "Un gain INVERSE (ops_bh / ops_direct) donnerait des valeurs < 1 et inverserait le rapport de force.")
_msg_cont = ("Le contrat de validation : à theta = 0, l'arbre Barnes-Hut dégénère exactement "
             "en somme directe, donc ops_bh = ops_direct et le gain vaut 1.0 EXACT. "
             "À n = 2000 et theta = 0.5, le gain mesuré atteint 3998000/259419 = 15.4113615425239. "
             "Attention à ne pas inverser (INVERSE) le numérateur et le dénominateur.")

try:
    _chk("les familles : 4 familles du cahier",
         familles() == ("physique", "code", "performance", "honnetete") and len(familles()) == 4, _msg_fam)

    cah = cahier_des_charges()
    cond_cah = (set(cah.keys()) == {"A", "B", "C"}
                and all("nom" in v and "scores" in v for v in cah.values())
                and all(set(v["scores"].keys()) == set(familles()) for v in cah.values())
                and cah["B"]["scores"]["code"] < 3
                and cah["C"]["scores"]["performance"] < 3
                and min(cah["A"]["scores"].values()) >= 3)
    _chk("le cahier : grille de notation à 4 familles", cond_cah, _msg_cahier)

    _chk("le choix : candidat A retenu seul",
         retenu(cah) == ["A"] and retenu({"A": cah["A"]}) == ["A"], _msg_ret)

    _chk("le mur direct : 0 / 9900 / 3998000",
         ops_direct(1) == 0 and ops_direct(100) == 9900
         and ops_direct(2000) == 3998000 and ops_direct(2000) == 2000 * 1999, _msg_dir)

    g100 = gain_ops(100, 5392)
    g1000 = gain_ops(1000, 106625)
    _chk("le gain mesuré : 1.836053412462908 et 9.3692848769050",
         g100 == 9900 / 5392 and abs(g100 - 1.836053412462908) < 1e-12
         and abs(g1000 - 9.3692848769050) < 1e-9 and g1000 == 999000 / 106625, _msg_gain)

    g_th0 = gain_ops(100, 9900)
    g2000 = gain_ops(2000, 259419)
    _chk("le contrat : 1.0 EXACT à theta=0 et 15.4113615425239 à n=2000",
         g_th0 == 1.0 and g_th0 < g100
         and abs(g2000 - 15.4113615425239) < 1e-9 and g2000 == 3998000 / 259419, _msg_cont)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
