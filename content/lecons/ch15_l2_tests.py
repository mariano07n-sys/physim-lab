# --- Suite de validation Ch.15/L2 « Le quadtree à la main » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_lat = ("La lattice cisailée est 100% déterministe (aucune graine aléatoire) : "
            "pts[0]=(0.0, 0.0, 1.0), pts[1]=(1.0, 0.0, 1.0), pts[4]=(0.5, 1.0, 1.0), "
            "pts[15]=(4.5, 3.0, 1.0) et pts[99]=(13.5, 9.0, 1.0).")
_msg_rac = ("La racine carrée puissance de deux doit être centrée sur la boîte englobante : "
            "s0 = 2^bit_length(int(span)) ; à n = 16, span = 4.5 -> s0 = 8.0, x0 = -1.75, y0 = -2.5. "
            "À n = 100, s0 = 16.0. Pour un seul point, s0 = 2.0.")
_msg_trace = ("Le tracé d'insertions 1/2/4/8/16 sur lattice(16) doit produire exactement : "
              "(1, 1, 0, 0), (9, 2, 5, 2), (13, 4, 6, 3), (21, 8, 8, 3), (37, 16, 12, 3) "
              "en (noeuds, feuilles_occ, feuilles_vides, prof_max).")
_msg_enf = ("Les 4 enfants de la racine [SO, SE, NO, NE] doivent avoir s = 4.0, "
            "x0 = [-1.75, 2.25, -1.75, 2.25], y0 = [-2.5, -2.5, 1.5, 1.5], "
            "masses [5.0, 3.0, 3.0, 5.0] et coms exacts.")
_msg_dup = ("En cas de points à la même position exacte, la masse doit fusionner dans le point "
            "existant sans scinder indéfiniment en sous-quadrants : pt=(0.5, 0.5, 2.0) et enf=None.")
_msg_1024 = ("À n = 1024, le quadtree doit rester linéaire dans n : exactement 1437 nœuds, "
             "1024 feuilles occupées, 54 vides, prof_max = 6 et 359 nœuds internes.")

try:
    p16 = lattice(16)
    p100 = lattice(100)
    _chk("la lattice : cisaillement déterministe",
         p16[0] == (0.0, 0.0, 1.0) and p16[1] == (1.0, 0.0, 1.0)
         and p16[4] == (0.5, 1.0, 1.0) and p16[15] == (4.5, 3.0, 1.0)
         and p100[99] == (13.5, 9.0, 1.0) and lattice(16) == p16, _msg_lat)

    r16 = racine(p16)
    _chk("la racine : puissance de deux centrée",
         r16["s"] == 8.0 and r16["x0"] == -1.75 and r16["y0"] == -2.5
         and racine(p100)["s"] == 16.0 and racine([(1.0, 1.0, 1.0)])["s"] == 2.0, _msg_rac)

    traces = []
    for kk in (1, 2, 4, 8, 16):
        rr = racine(p16)
        for p in p16[:kk]:
            inserer(rr, p[0], p[1], p[2])
        acc = {"noeuds": 0, "feuilles_occ": 0, "feuilles_vides": 0, "prof_max": 0}
        compte(rr, 0, acc)
        traces.append((acc["noeuds"], acc["feuilles_occ"], acc["feuilles_vides"], acc["prof_max"]))
    att_traces = [(1, 1, 0, 0), (9, 2, 5, 2), (13, 4, 6, 3), (21, 8, 8, 3), (37, 16, 12, 3)]
    _chk("le tracé d'insertions : 1/2/4/8/16 nœuds", traces == att_traces, _msg_trace)

    c16 = construire(p16)
    enf = c16["enf"]
    cond_enf = (c16["m"] == 16.0 and c16["cx"] == 2.25 and c16["cy"] == 1.5
                and [e["x0"] for e in enf] == [-1.75, 2.25, -1.75, 2.25]
                and [e["y0"] for e in enf] == [-2.5, -2.5, 1.5, 1.5]
                and [e["s"] for e in enf] == [4.0] * 4
                and [e["m"] for e in enf] == [5.0, 3.0, 3.0, 5.0]
                and [e["cx"] for e in enf] == [1.0, 3.0, 1.5, 3.5]
                and [e["cy"] for e in enf] == [0.4, 2.0 / 3.0, 7.0 / 3.0, 2.6])
    _chk("les enfants : masses et coms SO/SE/NO/NE", cond_enf, _msg_enf)

    rd = racine([(0.5, 0.5, 1.0)])
    inserer(rd, 0.5, 0.5, 1.0)
    inserer(rd, 0.5, 0.5, 1.0)
    _chk("la garde dupliqué : fusion de masse",
         rd["pt"] == (0.5, 0.5, 2.0) and rd["enf"] is None, _msg_dup)

    acc1024 = {"noeuds": 0, "feuilles_occ": 0, "feuilles_vides": 0, "prof_max": 0}
    compte(construire(lattice(1024)), 0, acc1024)
    _chk("l'échelle 1024 : 1437 nœuds (linéaire)",
         acc1024["noeuds"] == 1437 and acc1024["feuilles_occ"] == 1024
         and acc1024["feuilles_vides"] == 54 and acc1024["prof_max"] == 6
         and (acc1024["noeuds"] - acc1024["feuilles_occ"] - acc1024["feuilles_vides"]) == 359, _msg_1024)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
