# --- Suite de validation Ch.16/L5 « Choisir la méthode : le guide de décision » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_z = ("z_limite : explicite 2.0, rk4 Z_RK4 = 2.785293563405282, implicite None "
          "(inconditionnellement stable sur l'axe réel).")
_msg_pas1 = ("pas_min(λ=50, T=1) : explicite ceil(50/2) = 25, rk4 ceil(50/2.785293563405282) = 18, "
             "implicite 1.")
_msg_pas2 = ("pas_min : (100, 2) → 100 / 72 / 1 ; (5, 1) → 3 / 2 / 1 ; (1, 1) → 1 / 1 / 1 ; "
             "(2, 1) → 1 / 1 / 1 (bord z = 2 pile).")
_msg_cout = ("cout_stable = pas_min × coût par pas (1, 4, 2) : (50, 1) → 25 / 72 / 2 ; "
             "(100, 2) → 100 / 288 / 2 ; (5, 1) → 3 / 8 / 2.")
_msg_guide = ("GUIDE : 6 problèmes → {raide: implicite ch.16, n_corps: barneshut ch.15, "
              "etat_quantique_grand: mps ch.14, edp: differences_finies ch.9, "
              "stochastique: monte_carlo ch.12, integrale_lisse: rk4 ch.6}.")
_msg_choix = ("choisir('raide') == {'methode': 'implicite', 'chapitre': 16} ; la copie renvoyée "
              "ne modifie pas le guide ; un problème inconnu lève KeyError.")

try:
    _chk("z_limite : 2.0 / 2.785293563405282 / None",
         z_limite("explicite") == 2.0
         and z_limite("rk4") == 2.785293563405282
         and z_limite("implicite") is None, _msg_z)

    _chk("pas_min (50, 1) : 25 / 18 / 1",
         [pas_min(m, 50, 1) for m in ("explicite", "rk4", "implicite")] == [25, 18, 1], _msg_pas1)

    _chk("pas_min : (100, 2), (5, 1), (1, 1), (2, 1)",
         [pas_min(m, 100, 2) for m in ("explicite", "rk4", "implicite")] == [100, 72, 1]
         and [pas_min(m, 5, 1) for m in ("explicite", "rk4", "implicite")] == [3, 2, 1]
         and [pas_min(m, 1, 1) for m in ("explicite", "rk4", "implicite")] == [1, 1, 1]
         and [pas_min(m, 2, 1) for m in ("explicite", "rk4", "implicite")] == [1, 1, 1], _msg_pas2)

    _chk("cout_stable : (50, 1) 25/72/2, (100, 2) 100/288/2",
         [cout_stable(m, 50, 1) for m in ("explicite", "rk4", "implicite")] == [25, 72, 2]
         and [cout_stable(m, 100, 2) for m in ("explicite", "rk4", "implicite")] == [100, 288, 2]
         and [cout_stable(m, 5, 1) for m in ("explicite", "rk4", "implicite")] == [3, 8, 2], _msg_cout)

    g = guide()
    _chk("le guide : 6 problèmes et leurs chapitres",
         set(g.keys()) == {"raide", "n_corps", "etat_quantique_grand", "edp",
                           "stochastique", "integrale_lisse"}
         and g["raide"] == {"methode": "implicite", "chapitre": 16}
         and g["n_corps"] == {"methode": "barneshut", "chapitre": 15}
         and g["etat_quantique_grand"] == {"methode": "mps", "chapitre": 14}
         and g["edp"] == {"methode": "differences_finies", "chapitre": 9}
         and g["stochastique"] == {"methode": "monte_carlo", "chapitre": 12}
         and g["integrale_lisse"] == {"methode": "rk4", "chapitre": 6}, _msg_guide)

    c = choisir("raide")
    c["methode"] = "explicite"
    cle = False
    try:
        choisir("inconnu")
    except KeyError:
        cle = True
    _chk("choisir : copie sûre et KeyError si inconnu",
         choisir("raide") == {"methode": "implicite", "chapitre": 16}
         and guide()["raide"]["methode"] == "implicite" and cle, _msg_choix)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
