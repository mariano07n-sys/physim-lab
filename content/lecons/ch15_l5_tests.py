# --- Suite de validation Ch.15/L5 « Ops, poids et chrono » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_casc = ("La cascade des gains mesurés à theta = 0.5 : n = 200 -> gain = 2.8633093525180, "
             "n = 500 -> 5.3310826691737, n = 1000 -> 9.3692848769050, n = 2000 -> 15.4113615425239.")
_msg_poids = ("Le poids structurel en nombre de nœuds : 37 nœuds à n = 16, 1437 à n = 1024.")
_msg_rel = ("Les relations getsizeof : feuille == interne (même schéma de clés) et {} < feuille. "
            "Les valeurs d'octets dépendent de l'environnement et ne sont JAMAIS ancrées.")
_msg_chronos = ("Les chronos de temps d'exécution (time.perf_counter) renvoient des flottants > 0 "
               "mais ne sont JAMAIS ancrés en dur dans les assertions de test.")
_msg_sig = ("Le gain d'opérations doit être strictement croissant avec la taille n : signature du O(N log N).")
_msg_ops = ("Les opérations exactes à n = 200 : directes = 39800, Barnes-Hut = 13900.")

try:
    g200 = gain_mesure(200)
    g500 = gain_mesure(500)
    g1000 = gain_mesure(1000)
    g2000 = gain_mesure(2000)
    _chk("la cascade des gains : n=200..2000",
         g200[0] == 13900 and g200[1] == 39800 and abs(g200[2] - 2.8633093525180) < 1e-12
         and abs(g500[2] - 5.3310826691737) < 1e-9
         and abs(g1000[2] - 9.3692848769050) < 1e-9
         and abs(g2000[2] - 15.4113615425239) < 1e-9, _msg_casc)

    pm16 = poids_modele(lattice(16))
    pm1024 = poids_modele(lattice(1024))
    _chk("le poids en nœuds : 37 et 1437 nœuds",
         pm16 == {"noeuds": 37, "feuilles_occ": 16, "feuilles_vides": 12, "prof_max": 3}
         and pm1024["noeuds"] == 1437, _msg_poids)

    g0, gf, gi = relations_getsizeof()
    _chk("les relations getsizeof : feuille == interne, {} < feuille",
         gf == gi and g0 < gf and relations_getsizeof() == (g0, gf, gi), _msg_rel)

    cd = chrono_direct(lattice(16))
    cbh = chrono_bh(lattice(16))
    _chk("les chronos honnêtes : float > 0 JAMAIS ancrés",
         type(cd) is float and cd > 0 and type(cbh) is float and cbh > 0, _msg_chronos)

    _chk("la signature O(N log N) : gains strictement croissants",
         [g200[2], g500[2], g1000[2], g2000[2]] == sorted([g200[2], g500[2], g1000[2], g2000[2]])
         and g200[2] > 1.0, _msg_sig)

    _chk("les opérations n=200 : 13900 vs 39800",
         g200[0] == 13900 and g200[1] == 39800, _msg_ops)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
