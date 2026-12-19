# --- Suite de validation Ch.5/L3 « L'oscillateur déraille » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_oscillateur(y, dt)` (et recopie `f_osc` + `euler_pas` "
              "du départ) : la suite ne peut pas s'exécuter.")
_msg_matrice = ("La boucle doit être EXACTEMENT la multiplication matricielle "
                "M @ y avec M = [[1, dt], [-dt, 1]] (oracle : np.linalg.matrix_power). "
                "Si tu mets à jour x avec la NOUVELLE v (ordre semi-implicite), la "
                "trajectoire diverge dès le pas 2 — Euler explicite évalue TOUT "
                "l'état AVANT d'avancer.")
_msg_pas = ("Le pas s'applique au couple : y = np.array([x, v]) → "
            "np.array([x + dt·v, v − dt·x]). De [1, 0] à dt = 0.1 : [1.0, −0.1] ; "
            "de [0, 1] : [0.1, 1.0], forme (2,).")
_msg_energie = ("E = 0.5·(x·x + v·v) CROÎT dès le premier pas (facteur 1 + dt²) : "
                "si ton E baisse ou reste fixe, tu écrases x avant de calculer v "
                "ou tu mesures autre chose.")
_msg_formule = ("La série d'énergie doit suivre (1 + dt²)^k à 1e-9 près (relatif) : "
                "si ta divergence est plus lente, tu comptes E sur y[0] / y[1] seuls "
                "ou tu changes le dt en cours de route.")
_msg_facteur = ("UN SEUL pas multiplie E par (1 + dt²) EXACTEMENT : 1 + 0.4² = 1.16. "
                "Pas (1 + dt²)², pas la moitié : le pas ENTRELACE x et v, l'étirement "
                "des normes est uniforme.")

def _energie(z):
    z = np.asarray(z, dtype=float)
    return 0.5 * (z[0] ** 2 + z[1] ** 2)

try:
    p1 = np.asarray(pas_oscillateur(np.array([1.0, 0.0]), 0.1), dtype=float)
    _chk("pas de [1, 0], dt = 0.1 → [1.0, −0.1] (atol 1e-15)",
         p1.shape == (2,) and bool(np.allclose(p1, [1.0, -0.1], rtol=0.0, atol=1e-15)),
         _msg_pas)

    p2 = np.asarray(pas_oscillateur(np.array([0.0, 1.0]), 0.1), dtype=float)
    _chk("pas de [0, 1], dt = 0.1 → [0.1, 1.0] (atol 1e-15)",
         p2.shape == (2,) and bool(np.allclose(p2, [0.1, 1.0], rtol=0.0, atol=1e-15)),
         _msg_pas)

    dt = 0.1
    M = np.array([[1.0, dt], [-dt, 1.0]])
    oracle = np.linalg.matrix_power(M, 10) @ np.array([1.0, 0.0])
    y = np.array([1.0, 0.0])
    for k in range(10):
        y = np.asarray(pas_oscillateur(y, dt), dtype=float)
    _chk("10 pas, dt = 0.1 == M^10 @ [1, 0] (oracle matriciel, atol 1e-12)",
         bool(np.allclose(y, oracle, rtol=0.0, atol=1e-12)), _msg_matrice)

    E0a = _energie(np.array([1.0, 0.0])); E1a = _energie(pas_oscillateur(np.array([1.0, 0.0]), 0.1))
    E0b = _energie(np.array([0.5, 0.5])); E1b = _energie(pas_oscillateur(np.array([0.5, 0.5]), 0.1))
    _chk("énergie en hausse dès le pas 1 : E(y₁) > E(y₀) depuis [1, 0] ET [0.5, 0.5]",
         E1a > E0a and E1b > E0b, _msg_energie)

    dt = 0.3
    y = np.array([1.0, 0.0])
    E0 = _energie(y)
    ratios = [1.0]
    for k in range(25):
        y = np.asarray(pas_oscillateur(y, dt), dtype=float)
        ratios.append(_energie(y) / E0)
    formule = (1.0 + dt * dt) ** np.arange(26)
    _chk("formule fermée : E_k/E₀ = (1 + dt²)^k sur 25 pas de dt = 0.3 (rtol 1e-9)",
         bool(np.allclose(np.array(ratios), formule, rtol=1e-9, atol=0.0)), _msg_formule)

    dt = 0.4
    y1 = np.asarray(pas_oscillateur(np.array([1.0, 0.0]), dt), dtype=float)
    facteur = _energie(y1) / _energie(np.array([1.0, 0.0]))
    _chk("facteur d'un pas : E₁/E₀ = 1 + dt² = 1.16 (rel 1e-12)",
         abs(facteur - 1.16) <= 1e-12 * 1.16, _msg_facteur)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
