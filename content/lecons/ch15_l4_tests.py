# --- Suite de validation Ch.15/L4 « Conservation et précision » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_e0 = ("L'énergie initiale sur lattice(100) en rotation solide doit être -1045.882835194802, "
           "et ne dépend pas de theta.")
_msg_rot = ("La rotation solide avec omega = 0.5 autour du centre (6.75, 4.5) donne : "
            "vit[0] = (2.25, -3.375) et vit[1] = (2.25, -2.875).")
_msg_symp = ("L'Euler symplectique contractualise l'ordre des deux boucles : "
             "mise à jour de TOUTES les vitesses (v += a·dt), puis de TOUTES les positions (x += v·dt).")
_msg_dr0 = ("Les dérives d'énergie à theta = 0 après 10, 50, 100 pas doivent valoir : "
            "0.0003505782207586794, 0.00226296912563706, 0.009117140317608463.")
_msg_dr05 = ("Les dérives à theta = 0.5 doivent valoir : 0.0003009401001750067, 0.002486232873668337, "
             "0.011565797473732431. À 10 pas, theta = 0.5 dérive moins qu'à theta = 0 (non-monotonie honnête).")
_msg_prec = ("Erreur relative de force n=100 theta=0.5 : max = 0.01783688136844343, moy = 0.004887425921369286. "
             "À theta = 0, erreur max = 2.928900939993006e-15. Cohérence F/U locale = 1.004008509732587e-07.")

try:
    p100 = lattice(100)
    v100, (cx, cy) = vitesses_rotation(p100)
    e0 = energie(p100, v100)
    _chk("l'énergie initiale : -1045.882835194802",
         abs(e0 - (-1045.882835194802)) < 1e-9, _msg_e0)

    _chk("la rotation solide : centre (6.75, 4.5)",
         (cx, cy) == (6.75, 4.5) and v100[0] == (2.25, -3.375) and v100[1] == (2.25, -2.875), _msg_rot)

    np1, nv1, op1 = pas(p100, v100, 0.5)
    r100 = construire(p100)
    f0, _ = forces_toutes(r100, p100, 0.5)
    _chk("un pas symplectique : v d'abord, x ensuite",
         abs(nv1[0][0] - (v100[0][0] + f0[0][0] * 0.01)) < 1e-14
         and abs(np1[0][0] - (p100[0][0] + nv1[0][0] * 0.01)) < 1e-14 and type(op1) is int, _msg_symp)

    dr0_10 = evolue(p100, v100, 0.0, 10)
    dr0_50 = evolue(p100, v100, 0.0, 50)
    dr0_100 = evolue(p100, v100, 0.0, 100)
    _chk("les drifts theta=0 : 10/50/100 pas",
         abs(dr0_10 - 0.0003505782207586794) < 1e-12
         and abs(dr0_50 - 0.00226296912563706) < 1e-12
         and abs(dr0_100 - 0.009117140317608463) < 1e-12, _msg_dr0)

    dr5_10 = evolue(p100, v100, 0.5, 10)
    dr5_50 = evolue(p100, v100, 0.5, 50)
    dr5_100 = evolue(p100, v100, 0.5, 100)
    _chk("les drifts theta=0.5 : non-monotonie honnête",
         abs(dr5_10 - 0.0003009401001750067) < 1e-12
         and abs(dr5_50 - 0.002486232873668337) < 1e-12
         and abs(dr5_100 - 0.011565797473732431) < 1e-12
         and dr5_10 < dr0_10, _msg_dr05)

    emax05, emoy05 = erreur_forces(p100, 0.5)
    emax0, _ = erreur_forces(p100, 0.0)
    h = 1e-6
    u_h = -1.0 * 2.0 / math.sqrt((0.7 - h) ** 2 + 1.1 ** 2 + 0.1 ** 2)
    u_0 = -1.0 * 2.0 / math.sqrt(0.7 ** 2 + 1.1 ** 2 + 0.1 ** 2)
    dUi = (u_h - u_0) / h
    r2 = 0.7 ** 2 + 1.1 ** 2 + 0.1 ** 2
    ax = 1.0 * 2.0 / (r2 * math.sqrt(r2)) * 0.7
    coh = abs(dUi + ax) / abs(ax)
    _chk("la précision : erreurs de force et cohérence F/U",
         abs(emax05 - 0.01783688136844343) < 1e-12
         and abs(emoy05 - 0.004887425921369286) < 1e-12
         and abs(emax0 - 2.928900939993006e-15) < 1e-20
         and abs(coh - 1.004008509732587e-07) < 1e-14, _msg_prec)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
