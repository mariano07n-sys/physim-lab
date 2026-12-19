# --- Suite de validation Ch.6/L3 « La matrice M₄ et l'énergie » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_rk4_oscillateur(y, dt)` (en recopiant `pas_rk4` de la "
              "leçon 1, f_osc fournie) : la suite ne peut pas s'exécuter.")
_msg_pas = ("La forme matricielle manque : à Δt = 0.25 le pas RK4 de l'oscillateur vaut "
            "M₄ @ y exactement, avec M₄ = [[a, b], [−b, a]], a = 1 − dt²/2 + dt⁴/24 et "
            "b = dt − dt³/6 (écart flottant mesuré ≤ 4.4e-16). Un état qui rate : tes "
            "quatre pentes tableau s'appliquent à des états mélangés (k2 doit repartir "
            "de y + dt·k1/2, k3 de y + dt·k2/2, k4 de y + dt·k3).")
_msg_puissance = ("L'oracle matriciel ne coïncide pas : n pas répétés == "
                  "matrix_power(M₄, k) @ y₀ à chaque k (rtol 1e-9). Si la randonnée "
                  "déraille, un des pas n'est plus une multiplication dedans : "
                  "l'invariance de la forme ([a·x + b·v, −b·x + a·v]) dit tout.")
_msg_facteur = ("Le facteur du pas manque : E(y₊)/E(y) doit valoir a² + b² EXACTEMENT "
                "pour les quatre états figés à Δt = 0.25 (atol 1e-9, ≈ 1 − 3.4e-6). "
                "Un facteur hors jeu : ton E se prend entre états, ou l'énergie "
                "compte la moitié (½·x² par exemple) — E se mesure SUR l'état : "
                "x² + v², E₀ s'annule des deux côtés.")
_msg_serie = ("La formule fermée ne suit plus : sur 300 pas de Δt = 0.5 depuis "
              "[1, 0], E_k/E₀ == (a² + b²)^k à chaque rang (rtol 1e-9 ; écart "
              "flottant mesuré 1.5e-14). La série mesure le pas répété : si elle part "
              "de côté, un pas sur 300 n'était plus le même (ou e₀ ≠ 1 : le premier "
              "état est exactement [1, 0]).")
_msg_fenetre = ("La fenêtre du duel manque : à Δt = 0.5, n = 10, l'énergie RK4 finale "
                "vaut ≈ 0.99790 ∈ [0.99, 1.01] (contre (1.25)^10 = 9.3132 pour "
                "Euler) et reste SOUS (1.25)^10/5. Une énergie > 1.01 : un pas "
                "d'Euler explicite s'est glissé dans ta boucle — c'est le facteur "
                "(1 + dt²) qui enfle, pas celui de RK4 (1 − dt⁶/72, sous 1).")
_msg_nul = ("À dt = 0, le pas est l'identité exacte : pas_rk4_oscillateur renvoie "
            "y INCHANGÉ (NumPy : array_equal, pas allclose).")

try:
    dtm = 0.25
    a25 = 1.0 - dtm * dtm / 2.0 + dtm**4 / 24.0
    b25 = dtm - dtm**3 / 6.0
    mat_m4 = np.array([[a25, b25], [-b25, a25]])
    sys_ok = True
    for x0, v0 in ((0.7, -1.2), (1.0, 0.0), (0.0, 1.0), (-0.5, 0.5)):
        got = np.asarray(pas_rk4_oscillateur(np.array([x0, v0]), dtm), dtype=float)
        want = mat_m4 @ np.array([x0, v0])
        sys_ok = sys_ok and got.shape == (2,) \
            and bool(np.allclose(got, want, rtol=0.0, atol=1e-12))
    _chk("pas matriciel : pas_rk4_oscillateur(y, 0.25) == M₄ @ y sur 4 états (atol 1e-12)",
         sys_ok, _msg_pas)

    fac25 = a25 * a25 + b25 * b25
    fact_ok = True
    for x0, v0 in ((0.7, -1.2), (1.0, 0.0), (0.0, 1.0), (-0.5, 0.5)):
        avant = float(np.array([x0, v0]) @ np.array([x0, v0]))
        apres = np.asarray(pas_rk4_oscillateur(np.array([x0, v0]), dtm), dtype=float)
        e_apres = float(apres @ apres)
        fact_ok = fact_ok and abs(e_apres / avant - fac25) <= 1e-9
    _chk("facteur du pas : E(y₊)/E(y) == a² + b² pour les 4 états figés à Δt = 0.25 "
         "(atol 1e-9)", fact_ok, _msg_facteur)

    dtm = 0.2
    a2 = 1.0 - dtm * dtm / 2.0 + dtm**4 / 24.0
    b2 = dtm - dtm**3 / 6.0
    M2 = np.array([[a2, b2], [-b2, a2]])
    y0 = np.array([1.0, 0.0])
    y = y0
    oracle_ok = True
    for k in range(1, 26):
        y = np.asarray(pas_rk4_oscillateur(y, dtm), dtype=float)
        want = np.linalg.matrix_power(M2, k) @ y0
        oracle_ok = oracle_ok and bool(np.allclose(y, want, rtol=1e-9, atol=0.0))
    _chk("oracle matriciel : 25 pas de Δt = 0.2 == matrix_power(M₄(0.2), k) @ [1, 0] "
         "à chaque rang (rtol 1e-9)", oracle_ok, _msg_puissance)

    dtm = 0.5
    a5 = 1.0 - dtm * dtm / 2.0 + dtm**4 / 24.0
    b5 = dtm - dtm**3 / 6.0
    fac5 = a5 * a5 + b5 * b5
    y = np.array([1.0, 0.0])
    serie_ok = True
    for k in range(301):
        if k > 0:
            y = np.asarray(pas_rk4_oscillateur(y, dtm), dtype=float)
        e_k = float(y @ y)
        serie_ok = serie_ok and abs(e_k / fac5**k - 1.0) <= 1e-9
    _chk("formule sur la série : E_k/E₀ == (a² + b²)^k sur 300 pas de Δt = 0.5 "
         "(rtol 1e-9)", serie_ok, _msg_serie)

    fin10 = np.array([1.0, 0.0])
    for _ in range(10):
        fin10 = np.asarray(pas_rk4_oscillateur(fin10, 0.5), dtype=float)
    e_fin = float(fin10 @ fin10)
    _chk("duel fenêtre : à Δt = 0.5, n = 10 : E/E₀ ≈ 0.99790 ∈ [0.99, 1.01] "
         "et ≤ (1.25)^10/5 = 1.8626",
         0.99 <= e_fin <= 1.01 and e_fin <= (1.25)**10 / 5.0, _msg_fenetre)

    id0 = np.asarray(pas_rk4_oscillateur(np.array([0.7, -2.0]), 0.0), dtype=float)
    id1 = np.asarray(pas_rk4_oscillateur(np.array([1.0, 0.0]), 0.0), dtype=float)
    _chk("dt = 0 : identité exacte (les deux états rendus à l'identique)",
         bool(np.array_equal(id0, np.array([0.7, -2.0])))
         and bool(np.array_equal(id1, np.array([1.0, 0.0]))), _msg_nul)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
