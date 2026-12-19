# --- Suite de validation Ch.10/défi « Le diagnostic tunnel complet : barrière, puits, miroirs » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie `paquet_gaussien`, `norme`, `hamiltonien`, "
              "`evolution_spectrale` (leçons 1-3) et `transmission`, "
              "`masse_droite` (leçon 5), puis définis `def "
              "diagnostic_tunnel(v0=V0_DEFI, a=A_DEFI, t=T_DEFI)` : la suite "
              "ne peut pas s'exécuter.")
_msg_struct = ("La structure : le dictionnaire doit avoir EXACTEMENT les dix "
               "clés {\"norme_finale\", \"energie_initiale\", "
               "\"energie_finale\", \"T_mesure\", \"T_analytique\", "
               "\"masse_gauche\", \"verdict_tunnel\", \"T_puits_mesure\", "
               "\"R_puits_mesure\", \"verdict_puits\"}, toutes remplies, et "
               "les deux verdicts de type str. Une clé manquante ou un None, "
               "c'est un rapport incomplet : le diagnostic se lit d'un seul "
               "coup d'œil, pas en deux appels.")
_msg_ener = ("L'énergie est conservée : energie_initiale == 2.102178026767525 "
             "à 1e-9 près (E_c = p₀²/2 = 2.0, relevée par le voisinage de la "
             "barrière), |energie_finale − energie_initiale| ≤ 1e-12 "
             "(mesuré 4.440892098500626e-16) et |norme_finale − 1| ≤ 1e-12 "
             "(mesuré 3.9e-16) — l'évolution spectrale ne touche NI aux "
             "modules NI à ⟨Ĥ⟩ : l'unitarité est gratuite, ici.")
_msg_partage = ("Le partage : T_mesure + masse_gauche == 1 à 1e-12 près "
                "(mesuré 0.9999999999999993) — la masse se répartit "
                "ENTIÈREMENT entre les deux côtés du seuil i1 = 206 : ton "
                "diagnostic est cohérent tout seul.")
_msg_tan = ("Le T_analytique : diagnostic_tunnel()[\"T_analytique\"] == "
            "0.2192927164467453 à 1e-12 près — E_c = 2.0 est SOUS la "
            "barrière (V₀ = 2.5) : la branche TUNNEL (sinh, κ = 1). Compare "
            "avec T_mesure = 0.2864232581200776 : le T(E_c) seul ne dit pas "
            "la mesure, le spectre décide.")
_msg_verdicts = ("Les verdicts : \"tunnel\" si T_mesure > 0.1 sinon "
                 "\"bloque\" (mesuré 0.2864 → \"tunnel\") et \"reflechit\" "
                 "si R_puits ≥ 0.05 sinon \"transparent\" (mesuré 0.0839 → "
                 "\"reflechit\") — CHAÎNES EXACTES, sans accents ni "
                 "majuscules : le rapport se lit d'un coup d'œil et une "
                 "machine doit pouvoir le comparer.")
_msg_puits = ("Le puits −V₀ : T_puits_mesure == 0.9160791849262024 et "
              "R_puits_mesure == 0.08392081507379756 à 1e-9 près — le puits "
              "AUSSI réfléchit (R ≥ 0.05) : un potentiel attractif n'est "
              "pas une fenêtre ouverte, la discontinuité V = 0 → −2.5 "
              "réfléchit autant qu'une barrière du même saut.")
_msg_miroir05 = ("Le miroir v₀ = 0.5 : diagnostic_tunnel(v0=0.5) donne "
                 "T_mesure == 0.9030625014705417, T_puits_mesure == "
                 "0.9368835967104859 et R_puits_mesure == "
                 "0.06311640328951407 à 1e-9 près, ET T_analytique == "
                 "0.9843393639234475 à 1e-12 près — E_c = 2.0 AU-DESSUS de "
                 "0.5 : la barrière mince ne retient presque rien, et la "
                 "branche est sin. Si ton T_analytique vaut ~0.756, ta "
                 "transmission a mis sinh POUR TOUT E > 0 : les deux "
                 "branches sont mélangées (0.9843393639234475 est le "
                 "repère).")
_msg_miroirs = ("Les miroirs fins et l'origine des temps : "
                "diagnostic_tunnel(v0=2.5, a=0.2) → T_mesure == "
                "0.8827156808679892 à 1e-9 près (cases CENTRÉES [199, 201) "
                "par round() — int() donnerait [193, 205) et T = "
                "0.8917717435877922 : le piège est démasqué ICI) et "
                "R_puits_mesure == 0.10127988364273166 ; "
                "diagnostic_tunnel(t=0.0) → T_mesure ≤ 1e-20, "
                "verdict_tunnel == \"bloque\", R_puits_mesure == 1.0 et "
                "verdict_puits == \"reflechit\" — à t = 0 RIEN n'a encore "
                "atteint la barrière : les seuils des verdicts sont testés "
                "des DEUX côtés.")


try:
    res = diagnostic_tunnel()
    cles = ["norme_finale", "energie_initiale", "energie_finale", "T_mesure",
            "T_analytique", "masse_gauche", "verdict_tunnel",
            "T_puits_mesure", "R_puits_mesure", "verdict_puits"]
    struct_ok = (isinstance(res, dict)
                 and sorted(res.keys()) == sorted(cles)
                 and all(res.get(c) is not None for c in cles)
                 and isinstance(res["verdict_tunnel"], str)
                 and isinstance(res["verdict_puits"], str))
    _chk("structure : EXACTEMENT les dix clés, toutes remplies, verdicts de "
         "type str", struct_ok, _msg_struct)

    ener_ok = abs(float(res["energie_initiale"]) - 2.102178026767525) <= 1e-9 \
        and abs(float(res["energie_finale"])
                - float(res["energie_initiale"])) <= 1e-12 \
        and abs(float(res["norme_finale"]) - 1.0) <= 1e-12
    _chk("énergie et norme conservées : energie_initiale == "
         "2.102178026767525 (1e-9), dérive ≤ 1e-12 (mesuré "
         "4.440892098500626e-16), |norme_finale − 1| ≤ 1e-12 (mesuré "
         "3.9e-16)", ener_ok, _msg_ener)

    partage_ok = abs(float(res["T_mesure"]) + float(res["masse_gauche"])
                     - 1.0) <= 1e-12
    _chk("partage : T_mesure + masse_gauche == 1 à 1e-12 près (mesuré "
         "0.9999999999999993)", partage_ok, _msg_partage)

    tan_ok = abs(float(res["T_analytique"]) - 0.2192927164467453) <= 1e-12
    _chk("T_analytique == 0.2192927164467453 (E_c = 2.0 < V₀ = 2.5 : "
         "branche TUNNEL, sinh)", tan_ok, _msg_tan)

    verd_ok = (res["verdict_tunnel"] == "tunnel"
               and res["verdict_puits"] == "reflechit")
    _chk("verdicts : \"tunnel\" (T = 0.2864 > 0.1) et \"reflechit\" "
         "(R = 0.0839 ≥ 0.05) — chaînes exactes", verd_ok, _msg_verdicts)

    puits_ok = abs(float(res["T_puits_mesure"]) - 0.9160791849262024) <= 1e-9 \
        and abs(float(res["R_puits_mesure"]) - 0.08392081507379756) <= 1e-9
    _chk("puits −2.5 : T_puits_mesure == 0.9160791849262024 et "
         "R_puits_mesure == 0.08392081507379756 (le puits AUSSI réfléchit)",
         puits_ok, _msg_puits)

    res5 = diagnostic_tunnel(v0=0.5)
    m5_ok = abs(float(res5["T_mesure"]) - 0.9030625014705417) <= 1e-9 \
        and abs(float(res5["T_puits_mesure"]) - 0.9368835967104859) <= 1e-9 \
        and abs(float(res5["R_puits_mesure"]) - 0.06311640328951407) <= 1e-9 \
        and abs(float(res5["T_analytique"]) - 0.9843393639234475) <= 1e-12
    _chk("miroir v₀ = 0.5 : T_mesure == 0.9030625014705417, T_puits == "
         "0.9368835967104859, R_puits == 0.06311640328951407, T_analytique "
         "== 0.9843393639234475 (E_c = 2.0 AU-DESSUS : branche sin)",
         m5_ok, _msg_miroir05)

    res2 = diagnostic_tunnel(v0=2.5, a=0.2)
    res0 = diagnostic_tunnel(t=0.0)
    m2_ok = abs(float(res2["T_mesure"]) - 0.8827156808679892) <= 1e-9 \
        and abs(float(res2["R_puits_mesure"]) - 0.10127988364273166) <= 1e-9
    m0_ok = float(res0["T_mesure"]) <= 1e-20 \
        and res0["verdict_tunnel"] == "bloque" \
        and abs(float(res0["R_puits_mesure"]) - 1.0) <= 1e-12 \
        and res0["verdict_puits"] == "reflechit"
    _chk("miroirs fins et t = 0 : a = 0.2 → T == 0.8827156808679892 (cases "
         "centrées [199, 201) par round()) et R_puits == "
         "0.10127988364273166 ; t = 0 → T ≤ 1e-20, \"bloque\", R_puits == "
         "1.0, \"reflechit\"", m2_ok and m0_ok, _msg_miroirs)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
