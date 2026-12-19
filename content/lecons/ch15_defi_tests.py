# --- Suite de validation Ch.15/Défi « La suite de validation » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_struct = ("Le rapport de validation doit contenir exactement les 4 familles : "
               "'physique', 'code', 'performance', 'honnetete'.")
_msg_phys = ("La famille 'physique' chiffrée (n=100, theta=0.5, pas=50) : "
             "erreur_force_max = 0.01783688136844343, drift = 0.002486232873668337, "
             "coherence = 1.004008509732587e-07.")
_msg_code = ("La famille 'code' chiffrée : noeuds = 181, feuilles_occ = 100, feuilles_vides = 36, "
             "prof_max = 4, internes = 45, duplique_fusionne = True, critere_strict = True.")
_msg_perf = ("La famille 'performance' chiffrée : ops_direct = 9900, ops_bh = 5392, "
             "gain = 9900/5392 = 1.836053412462908.")
_msg_honn = ("La famille 'honnetete' chiffrée : erreur_theta0_max = 2.928900939993006e-15, "
             "temps_ancres = False (aucun temps ancré dans le rapport).")
_msg_m_th0 = ("Miroir theta = 0 : ops_bh = 9900, gain = 1.0 EXACT, l'arbre dégénère en somme directe, "
              "drift pas 50 = 0.00226296912563706.")
_msg_m_pas = ("Miroir pas_v = 10 : le drift d'énergie vaut 0.0003009401001750067 (< drift à 50 pas). "
              "La suite répond au curseur.")
_msg_m_n200 = ("Miroir n = 200 : ops_direct = 39800, gain = 2.8633093525180, feuilles_occ = 200. "
               "La suite monte en charge.")

try:
    rep = validation(n=100, theta=0.5, pas_v=50)
    cond_st = (isinstance(rep, dict) and set(rep.keys()) == {"physique", "code", "performance", "honnetete"}
               and set(rep["physique"].keys()) == {"erreur_force_max", "drift", "coherence"}
               and set(rep["code"].keys()) == {"noeuds", "feuilles_occ", "feuilles_vides", "prof_max", "internes", "duplique_fusionne", "critere_strict"}
               and set(rep["performance"].keys()) == {"ops_direct", "ops_bh", "gain"}
               and set(rep["honnetete"].keys()) == {"erreur_theta0_max", "temps_ancres"})
    _chk("structure : dictionnaire à 4 familles", cond_st, _msg_struct)

    p = rep["physique"]
    _chk("la physique chiffrée : erreur 0.0178 / drift 0.00248 / coh ~1e-7",
         abs(p["erreur_force_max"] - 0.01783688136844343) < 1e-12
         and abs(p["drift"] - 0.002486232873668337) < 1e-12
         and abs(p["coherence"] - 1.004008509732587e-07) < 1e-14, _msg_phys)

    c = rep["code"]
    _chk("le code chiffré : 181 nœuds et 2 gardes",
         c["noeuds"] == 181 and c["feuilles_occ"] == 100 and c["feuilles_vides"] == 36
         and c["prof_max"] == 4 and c["internes"] == 45
         and c["noeuds"] == c["feuilles_occ"] + c["feuilles_vides"] + c["internes"]
         and c["duplique_fusionne"] is True and c["critere_strict"] is True, _msg_code)

    perf = rep["performance"]
    _chk("la performance chiffrée : 9900 / 5392 -> gain 1.836053412462908",
         perf["ops_direct"] == 9900 and perf["ops_bh"] == 5392
         and abs(perf["gain"] - 1.836053412462908) < 1e-12, _msg_perf)

    honn = rep["honnetete"]
    _chk("l'honnêteté chiffrée : erreur theta0 au bit près, temps_ancres False",
         abs(honn["erreur_theta0_max"] - 2.928900939993006e-15) < 1e-20
         and honn["temps_ancres"] is False, _msg_honn)

    rep_th0 = validation(theta=0.0)
    _chk("le miroir theta=0 : gain 1.0 EXACT (dégénère)",
         rep_th0["performance"]["ops_bh"] == 9900
         and rep_th0["performance"]["gain"] == 1.0
         and abs(rep_th0["physique"]["drift"] - 0.00226296912563706) < 1e-12, _msg_m_th0)

    rep_p10 = validation(pas_v=10)
    _chk("le miroir pas_v=10 : drift 0.0003009401001750067 (curseur)",
         abs(rep_p10["physique"]["drift"] - 0.0003009401001750067) < 1e-12
         and rep_p10["physique"]["drift"] < p["drift"], _msg_m_pas)

    rep_n200 = validation(n=200)
    _chk("le miroir n=200 : gain 2.8633093525180 (charge)",
         rep_n200["performance"]["ops_direct"] == 39800
         and abs(rep_n200["performance"]["gain"] - 2.8633093525180) < 1e-9
         and rep_n200["code"]["feuilles_occ"] == 200, _msg_m_n200)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
