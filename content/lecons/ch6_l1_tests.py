# --- Suite de validation Ch.6/L1 « Les quatre pentes » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = "Définis `def pas_rk4(f, t, y, dt)` : la suite ne peut pas s'exécuter."
_msg_const = ("Sur une f CONSTANTE les quatre pentes coïncident (2.5 partout) : le pas "
              "vaut y + dt·f(t, y) = 1.3 + 0.2·2.5 = 1.8, exactement comme Euler — "
              "il n'y a rien à mal capturer sur un polynôme de degré 0.")
_msg_pen = ("L'enchaînement des PENTES est raté : sur y' = −y depuis 2.0 à dt = 0.25, "
            "RK4 donne 1.5576171875 = 2·R(−0.25) avec R(z) = 1 + z + z²/2 + z³/6 + "
            "z⁴/24. Si tu renvoies 1.5 = 2·(1 − dt), tu as utilisé UNE SEULE pente "
            "(celle du début) : c'est Euler, pas RK4. Chaque pente part de l'état "
            "construit avec la PRÉCÉDENTE : k2 depuis y + dt·k1/2, k3 depuis "
            "y + dt·k2/2, k4 depuis y + dt·k3, puis la pondération 1-2-2-1.")
_msg_quad = ("Quadrature attendue : sur f(t, y) = t le pas RK4 vaut EXACTEMENT "
             "y + (b² − a²)/2 avec a = 1.3 et b = 1.67 (la règle de Simpson "
             "déguisée : tout polynôme de degré ≤ 3 en t est avalé, atol 1e-9). "
             "Un écart net trahit une synthèse fausse : soit une seule PENTE "
             "(remis à l'échelle Euler), soit une pondération 1-2-2-1 mal portée — "
             "les deux pentes du MILIEU comptent DOUBLE, le tout divisé par 6.")
_msg_sys = ("Sur le système y = np.array([x, v]) à Δt = 0.25, le pas RK4 vaut "
            "M₄ @ y avec M₄ = [[a, b], [−b, a]], a = 1 − dt²/2 + dt⁴/24 et "
            "b = dt − dt³/6 (écart flottant mesuré ≤ 4.4e-16). Si tes états ne "
            "collent pas, tes PENTES tableau ne s'enchaînent pas : chaque k est un "
            "tableau NumPy de même forme que y, calculé AVEC le précédent (et f "
            "reçoit bien le temps en premier argument, même quand elle l'ignore).")
_msg_nul = ("À dt = 0, le pas est l'identité : pas_rk4 renvoie y INCHANGÉ "
            "(même nature exacte — nombre ou tableau).")
_msg_vite = ("Compromis sur un pas : sur y' = −y depuis 2.0 à dt = 0.25, l'erreur "
             "RK4 (1.56e-5) doit rester au moins 100 fois SOUS l'erreur d'Euler "
             "(5.76e-2, ratio réel 3687). Aucun schéma à une seule pente n'y arrive : "
             "si ton écart vaut celui d'Euler, tes k2/k3/k4 ne repartent pas des "
             "PENTES précédentes, ou la synthèse s'est réduite à dt·k1 au lieu de "
             "dt/6·(k1 + 2·k2 + 2·k3 + k4).")

try:
    c = pas_rk4(lambda t, y: 2.5, 0.7, 1.3, 0.2)
    _chk("f constante : pas exact = 1.8 (atol 1e-12 — quatre pentes coïncident)",
         abs(float(np.asarray(c, dtype=float)) - 1.8) <= 1e-12, _msg_const)

    d = pas_rk4(f_decroissance, 0.0, 2.0, 0.25)
    _chk("décroissance : pas_rk4 = 1.5576171875 = 2·R(−0.25) (atol 1e-12)",
         abs(float(np.asarray(d, dtype=float)) - 1.5576171875) <= 1e-12, _msg_pen)

    q = pas_rk4(f_temps, 1.3, 0.9, 0.37)
    exact_q = 0.9 + (1.67**2 - 1.3**2) / 2.0
    _chk("quadrature : f = t → pas = 0.9 + (1.67² − 1.3²)/2 = 1.44945 (atol 1e-9)",
         abs(float(np.asarray(q, dtype=float)) - exact_q) <= 1e-9, _msg_quad)

    fosc = lambda t, y: np.array([y[1], -y[0]])
    dtm = 0.25
    a = 1.0 - dtm * dtm / 2.0 + dtm**4 / 24.0
    b = dtm - dtm**3 / 6.0
    mat_m4 = np.array([[a, b], [-b, a]])
    sys_ok = True
    for x0, v0 in ((0.7, -1.2), (1.0, 0.0), (0.0, 1.0), (-0.5, 0.5)):
        got = np.asarray(pas_rk4(fosc, 0.0, np.array([x0, v0]), dtm), dtype=float)
        want = mat_m4 @ np.array([x0, v0])
        sys_ok = sys_ok and got.shape == (2,) \
            and bool(np.allclose(got, want, rtol=0.0, atol=1e-12))
    _chk("système : pas_rk4(f_osc, ·, y, 0.25) == M₄ @ y sur 4 états figés (atol 1e-12)",
         sys_ok, _msg_sys)

    ident = pas_rk4(f_decroissance, 1.0, 2.5, 0.0)
    idta = pas_rk4(fosc, 0.0, np.array([0.7, -2.0]), 0.0)
    _chk("dt = 0 : identité exacte (scalaire ET tableau)",
         float(np.asarray(ident, dtype=float)) == 2.5
         and bool(np.array_equal(np.asarray(idta, dtype=float),
                                 np.array([0.7, -2.0]))),
         _msg_nul)

    fin = pas_rk4(f_decroissance, 0.0, 2.0, 0.25)
    err_rk4 = abs(float(np.asarray(fin, dtype=float)) - 2.0 * np.exp(-0.25))
    err_eu = abs(2.0 * (1.0 - 0.25) - 2.0 * np.exp(-0.25))
    _chk("RK4 ≪ Euler sur un pas : erreur 1.56e-5 ≤ erreur Euler/100 (5.76e-2)",
         err_rk4 <= err_eu / 100.0, _msg_vite)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
