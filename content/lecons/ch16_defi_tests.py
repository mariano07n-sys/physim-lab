# --- Suite de validation Ch.16/Défi « Le rapport final du capstone » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_struct = ("Le rapport final doit contenir exactement 5 familles : 'bilan', 'tebd', 'raide', "
               "'audit', 'guide' — et les sous-clés fixées par la spec.")
_msg_bilan = ("bilan : {'chapitres': 15, 'domaines': 7, 'complet': True} — le parcours est entier.")
_msg_tebd = ("TEBD (θ=0.4) : entropie 0.4255547592869223, lambda_max 0.8483533546735826, "
             "lambda_min 0.1516466453264173.")
_msg_raide = ("EDO raide (n=10, λ=50, z=5.0) : facteurs −4.0 / 13.708333333333336 / "
              "0.16666666666666666, stables False / False / True, y 1048576.0 / "
              "234340073814.263 / 1.6538171687920194e−08.")
_msg_audit = ("audit : somme_naive 0.0, somme_neumaier 1.0, temps_ancres False, "
              "statut_ops 'exact', statut_chrono 'vivant'.")
_msg_guide = ("guide : {'raide': 'implicite', 'n_corps': 'barneshut', "
              "'etat_quantique_grand': 'mps'}.")
_msg_theta = ("Miroir θ : θ=π/4 → S = ln 2 = 0.6931471805599453, λ = (0.5, 0.5) ; "
              "θ=0 → S = 0.0, λ = (1.0, 0.0).")
_msg_mir = ("Miroirs n=20 → z=2.5 (facteur exp −1.5, rk4 0.6484375000000002 stable, "
            "y_exp 3325.256730079651, y_rk4 0.00017272788472660205, y_imp "
            "1.3141323697825341e−11) ; λ=100 → z=10.0 (y_rk4 4.3544157269018615e+24).")

try:
    r = rapport()
    cond_st = (isinstance(r, dict) and set(r.keys()) == {"bilan", "tebd", "raide", "audit", "guide"}
               and set(r["bilan"].keys()) == {"chapitres", "domaines", "complet"}
               and set(r["tebd"].keys()) == {"entropie", "lambda_max", "lambda_min"}
               and set(r["raide"].keys()) == {
                   "z", "facteur_explicite", "facteur_rk4", "facteur_implicite",
                   "stable_explicite", "stable_rk4", "stable_implicite",
                   "y_explicite", "y_rk4", "y_implicite"}
               and set(r["audit"].keys()) == {
                   "somme_naive", "somme_neumaier", "temps_ancres",
                   "statut_ops", "statut_chrono"}
               and set(r["guide"].keys()) == {"raide", "n_corps", "etat_quantique_grand"})
    _chk("structure : 5 familles et leurs sous-clés", cond_st, _msg_struct)

    _chk("bilan : 15 chapitres, 7 domaines, complet True",
         r["bilan"] == {"chapitres": 15, "domaines": 7, "complet": True}, _msg_bilan)

    t = r["tebd"]
    _chk("TEBD : S = 0.4255547592869223, λ = 0.8483 / 0.1516",
         abs(t["entropie"] - 0.4255547592869223) < 1e-12
         and abs(t["lambda_max"] - 0.8483533546735826) < 1e-15
         and abs(t["lambda_min"] - 0.1516466453264173) < 1e-15, _msg_tebd)

    ra = r["raide"]
    _chk("raide (z=5) : facteurs, stables, suites",
         ra["z"] == 5.0 and ra["facteur_explicite"] == -4.0
         and abs(ra["facteur_rk4"] - 13.708333333333336) < 1e-12
         and abs(ra["facteur_implicite"] - 0.16666666666666666) < 1e-15
         and ra["stable_explicite"] is False and ra["stable_rk4"] is False
         and ra["stable_implicite"] is True
         and ra["y_explicite"] == 1048576.0
         and abs(ra["y_rk4"] - 234340073814.263) < 1e-2
         and abs(ra["y_implicite"] - 1.6538171687920194e-08) < 1e-23, _msg_raide)

    a = r["audit"]
    _chk("audit : sommes 0.0 / 1.0, aucun temps ancré",
         a["somme_naive"] == 0.0 and a["somme_neumaier"] == 1.0
         and a["temps_ancres"] is False and a["statut_ops"] == "exact"
         and a["statut_chrono"] == "vivant", _msg_audit)

    _chk("guide : les trois méthodes du capstone",
         r["guide"] == {"raide": "implicite", "n_corps": "barneshut",
                        "etat_quantique_grand": "mps"}, _msg_guide)

    r45 = rapport(theta=math.pi / 4)
    r0 = rapport(theta=0.0)
    _chk("miroir θ : π/4 → ln 2 et (0.5, 0.5) ; 0 → S=0 et (1.0, 0.0)",
         abs(r45["tebd"]["entropie"] - 0.6931471805599453) < 1e-12
         and abs(r45["tebd"]["lambda_max"] - 0.5) < 1e-15
         and abs(r45["tebd"]["lambda_min"] - 0.5) < 1e-15
         and r0["tebd"]["entropie"] == 0.0
         and abs(r0["tebd"]["lambda_max"] - 1.0) < 1e-15
         and abs(r0["tebd"]["lambda_min"]) < 1e-15, _msg_theta)

    r20 = rapport(n=20)
    r100 = rapport(lam=100)
    _chk("miroirs n=20 (z=2.5) et λ=100 (z=10.0)",
         r20["raide"]["z"] == 2.5 and r20["raide"]["facteur_explicite"] == -1.5
         and abs(r20["raide"]["facteur_rk4"] - 0.6484375000000002) < 1e-15
         and r20["raide"]["stable_rk4"] is True
         and abs(r20["raide"]["y_explicite"] - 3325.256730079651) < 1e-9
         and abs(r20["raide"]["y_rk4"] - 0.00017272788472660205) < 1e-17
         and abs(r20["raide"]["y_implicite"] - 1.3141323697825341e-11) < 1e-23
         and r100["raide"]["z"] == 10.0
         and abs(r100["raide"]["y_rk4"] - 4.3544157269018615e+24) < 1e+12, _msg_mir)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
