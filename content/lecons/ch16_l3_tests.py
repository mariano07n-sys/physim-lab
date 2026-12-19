# --- Suite de validation Ch.16/L3 « EDO raide : explicite contre implicite » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_fac = ("Les facteurs d'amplification R(z) à z = 5 : explicite 1−z = −4.0, "
            "RK4 = 13.708333333333336, implicite 1/(1+z) = 0.16666666666666666 ; "
            "à z = 0 les trois valent 1.0.")
_msg_an = ("Ancres R(z) : z = 2 → −1.0 / 0.33333333333333337 / 0.3333333333333333 ; "
           "z = 2.5 → RK4 = 0.6484375000000002 ; z = 0.5 → 0.5 / 0.6067708333333333 / "
           "0.6666666666666666 ; z = 0.1 → 0.9 / 0.9048375000000001 / 0.9090909090909091.")
_msg_stable = ("STABLE signifie |R(z)| ≤ 1, BORD INCLUS : à z = 2.0 explicite vaut −1.0 (stable), "
               "z = 2.0001 instable ; RK4 est STABLE à z = 2.785293563405282 (R = "
               "0.9999999999999996) et instable à z = 2.8 (R = 1.0223999999999998) ; "
               "à z = 5 → (False, False, True).")
_msg_int = ("y_n = R(λ·dt)^n (λ=50, dt=0.1, n=10, z=5) : explicite 1048576.0 (= 2²⁰), "
            "rk4 234340073814.263, implicite 1.6538171687920194e-08.")
_msg_cout = ("Le coût en opérations élémentaires : n (explicite), 4n (rk4), 2n (implicite) — "
             "n = 10 → 10/40/20, n = 100 → 100/400/200.")
_msg_err = ("L'erreur |y_n − exp(−λ·dt·n)| à λ=5, dt=0.1, n=10 (z=0.5) : explicite "
            "0.005761384499085467, rk4 2.6728472295035714e-05, implicite 0.010603582916747139 — "
            "ici RK4 bat l'explicite qui bat l'implicite (pas grossier).")

try:
    _chk("R(z=5) : −4.0 / 13.708333333333336 / 0.16666666666666666",
         facteur("explicite", 5.0) == -4.0
         and abs(facteur("rk4", 5.0) - 13.708333333333336) < 1e-12
         and abs(facteur("implicite", 5.0) - 0.16666666666666666) < 1e-15
         and facteur("explicite", 0.0) == 1.0 and facteur("rk4", 0.0) == 1.0
         and facteur("implicite", 0.0) == 1.0, _msg_fac)

    _chk("R(z) aux pas moyens : 2.0 / 2.5 / 0.5 / 0.1",
         facteur("explicite", 2.0) == -1.0
         and abs(facteur("rk4", 2.0) - 0.33333333333333337) < 1e-15
         and abs(facteur("implicite", 2.0) - 0.3333333333333333) < 1e-15
         and abs(facteur("rk4", 2.5) - 0.6484375000000002) < 1e-15
         and facteur("explicite", 0.5) == 0.5
         and abs(facteur("rk4", 0.5) - 0.6067708333333333) < 1e-15
         and abs(facteur("implicite", 0.5) - 0.6666666666666666) < 1e-15
         and abs(facteur("explicite", 0.1) - 0.9) < 1e-15
         and abs(facteur("rk4", 0.1) - 0.9048375000000001) < 1e-15
         and abs(facteur("implicite", 0.1) - 0.9090909090909091) < 1e-15, _msg_an)

    s5 = tuple(stable(m, 5.0) for m in ("explicite", "rk4", "implicite"))
    s2 = tuple(stable(m, 2.0) for m in ("explicite", "rk4", "implicite"))
    s25 = tuple(stable(m, 2.5) for m in ("explicite", "rk4", "implicite"))
    _chk("stable : bord inclus, RK4 tient jusqu'à 2.785293563405282",
         s5 == (False, False, True) and s2 == (True, True, True)
         and s25 == (False, True, True)
         and stable("explicite", 2.0001) is False
         and abs(facteur("rk4", 2.785293563405282) - 0.9999999999999996) < 1e-15
         and stable("rk4", 2.785293563405282) is True
         and abs(facteur("rk4", 2.8) - 1.0223999999999998) < 1e-15
         and stable("rk4", 2.8) is False, _msg_stable)

    _chk("intégrer (λ=50, dt=0.1, n=10) : 1048576.0 / 234340073814.263 / 1.65e−08",
         integrer(50, 0.1, 10, "explicite") == 1048576.0
         and abs(integrer(50, 0.1, 10, "rk4") - 234340073814.263) < 1e-2
         and abs(integrer(50, 0.1, 10, "implicite") - 1.6538171687920194e-08) < 1e-23, _msg_int)

    _chk("le coût : 10/40/20 et 100/400/200",
         [cout(m, 10) for m in ("explicite", "rk4", "implicite")] == [10, 40, 20]
         and [cout(m, 100) for m in ("explicite", "rk4", "implicite")] == [100, 400, 200], _msg_cout)

    e_exp = erreur(5, 0.1, 10, "explicite")
    e_rk4 = erreur(5, 0.1, 10, "rk4")
    e_imp = erreur(5, 0.1, 10, "implicite")
    _chk("l'erreur (λ=5, z=0.5) : RK4 < explicite < implicite",
         abs(e_exp - 0.005761384499085467) < 1e-15
         and abs(e_rk4 - 2.6728472295035714e-05) < 1e-16
         and abs(e_imp - 0.010603582916747139) < 1e-15
         and e_rk4 < e_exp < e_imp, _msg_err)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
