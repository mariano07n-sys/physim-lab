# --- Suite de validation Ch.11/L3 « Mesurer : la règle de Born » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def probs(psi)`, `def porte_S()` et `def porte_Y()` "
              "(recopies l1-l2 attendues) : la suite ne peut pas s'exécuter.")
_msg_p = ("P(|+⟩) aux ulps : probs(H|0⟩) == (0.5000000000000001, "
          "0.5000000000000001) AU BIT (array_equal : s² chacun) et la somme "
          "vaut 1.0000000000000002 à 1e-12 près — la règle de Born "
          "P(k) = |amp_k|² = re² + im². Si tes valeurs diffèrent d'un ulp, "
          "tu as peut-être utilisé (np.abs(psi).real ** 2) : la règle de "
          "Born COMPLETE est le module du complexe au carré — re² PLUS "
          "im².")
_msg_z = ("La phase invisible (Z) : probs(Z @ |+⟩) == probs(|+⟩) AU BIT "
          "(array_equal : (s, −s) mesure comme (s, s)) — le SIGNE est une "
          "phase, il ne se voit PAS à la mesure directe. Si tes probs "
          "bougent, tu as pris np.abs(...).real ou un signe dans le carré : "
          "le carré du module est TOUJOURS positif.")
_msg_s = ("La phase invisible (S) : porte_S() @ |+⟩ == (s, s·i) AU BIT "
          "(composante imaginaire s exacte) ET probs(S|+⟩) == probs(|+⟩) AU "
          "BIT — la phase de quart de tour ne se voit pas PLUS (le message "
          "cite « invisible »). Si S|+⟩ vaut (s, −s) ou (s, −s·i), ton "
          "diag(1, i) a un signe faux ; si ses probs bougent, tu as perdu "
          "la partie IMAGINAIRE du module.")
_msg_hzh = ("L'interférence : probs(H @ Z @ H @ |0⟩) : la première composante "
            "== 0.0 AU BIT (DEUX amplitudes opposées s'annulent PILE) et "
            "P(1) == 1.0000000000000004 à 1e-12 près (mesurée exacte, "
            "DÉPASSE 1 d'un ulp) — HZH|0⟩ = (0, 1.0000000000000002). Si ta "
            "première composante n'est pas 0.0, tes Hadamard ou ton Z sont "
            "faux ; si P(1) vaut 0.36 ou 0.0, tu as calculé re² SANS la "
            "partie IMAGINAIRE du module.")
_msg_y = ("Y et l'imaginaire : porte_Y() @ |0⟩ == (0, i) AU BIT, "
          "probs(Y|0⟩)[1] == 1.0 EXACTEMENT (|i|² = 0² + 1² = 1 : une "
          "amplitude imaginaire pure a une probabilité RÉELLE pleine) et "
          "Y@Y == I au bit. Si P(1) vaut 0.0, tu as oublié la partie "
          "IMAGINAIRE dans re² + im² ; si Y|0⟩ vaut (0, −i), ton signe est "
          "inversé.")
_msg_c = ("L'état complexe : probs((0.6, 0.8i)) == (0.36, 0.6400000000000001) "
          "AU BIT, la somme == 1.0 PILE (0.36 + 0.6400000000000001 = 1.0 : "
          "l'arrondi tie-even tombe juste) et np.linalg.norm(psi) == 1.0 — "
          "0.8² = 0.6400000000000001 (un ulp au-dessus de 0.64). Si ta "
          "deuxième valeur vaut 0.0 ou 0.64, tu as perdu la partie "
          "IMAGINAIRE du carré du module.")


try:
    k0 = np.array([1.0, 0.0], dtype=complex)
    k1 = np.array([0.0, 1.0], dtype=complex)
    H = np.asarray(porte_H(), dtype=complex)
    s = np.sqrt(0.5)
    plus = H @ k0
    p = np.asarray(probs(plus), dtype=float)
    somme = float(p[0] + p[1])
    p_ok = np.array_equal(p, np.array([0.5000000000000001, 0.5000000000000001])) \
        and abs(somme - 1.0000000000000002) <= 1e-12
    _chk("P(|+⟩) aux ulps : == (0.5000000000000001, 0.5000000000000001) au "
         "bit, somme 1.0000000000000002", p_ok, _msg_p)

    zp = probs(porte_Z() @ plus)
    z_ok = np.array_equal(np.asarray(zp, dtype=float), p)
    _chk("la phase invisible (Z) : probs(Z|+⟩) == probs(|+⟩) au bit",
         z_ok, _msg_z)

    sp = np.asarray(porte_S() @ plus, dtype=complex)
    s_ok = np.array_equal(sp, np.array([s, s * 1j], dtype=complex)) \
        and np.array_equal(np.asarray(probs(sp), dtype=float), p)
    _chk("la phase invisible (S) : S|+⟩ == (s, s·i) au bit ET ses probs "
         "== probs(|+⟩) au bit (invisible)", s_ok, _msg_s)

    hzh = H @ porte_Z() @ H @ k0
    phzh = np.asarray(probs(hzh), dtype=float)
    hzh_ok = phzh[0] == 0.0 and abs(float(phzh[1]) - 1.0000000000000004) \
        <= 1e-12
    _chk("l'interférence : probs(HZH|0⟩)[0] == 0.0 au bit ET P(1) == "
         "1.0000000000000004 (dépasse 1 d'un ulp)", hzh_ok, _msg_hzh)

    y0 = np.asarray(porte_Y() @ k0, dtype=complex)
    py0 = np.asarray(probs(y0), dtype=float)
    y_ok = np.array_equal(y0, np.array([0, 1j], dtype=complex)) \
        and py0[1] == 1.0 \
        and np.array_equal(np.asarray(porte_Y(), dtype=complex)
                           @ np.asarray(porte_Y(), dtype=complex), np.eye(2))
    _chk("Y et l'imaginaire : Y|0⟩ == (0, i) au bit, P(1) == 1.0 pile, "
         "Y@Y == I au bit", y_ok, _msg_y)

    psic = np.array([0.6, 0.8j], dtype=complex)
    pc = np.asarray(probs(psic), dtype=float)
    c_ok = np.array_equal(pc, np.array([0.36, 0.6400000000000001])) \
        and float(pc[0] + pc[1]) == 1.0 \
        and float(np.linalg.norm(psic)) == 1.0
    _chk("l'état complexe : probs((0.6, 0.8i)) == (0.36, 0.6400000000000001) "
         "au bit, somme == 1.0 PILE, norme == 1.0", c_ok, _msg_c)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
