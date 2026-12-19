# --- Suite de validation Ch.11/L5 « CNOT et l'intrication » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def cnot01()`, `def cnot10()`, `def intrication(psi)` "
              "et `def bell()` (recopies l1-l4 attendues) : la suite ne peut "
              "pas s'exécuter.")
_msg_table = ("La table de vérité : cnot01() sur les QUATRE bases : e₀ → e₀, "
              "e₁ → e₁, e₂ → e₃, e₃ → e₂ AU BIT (array_equal ×4) — SI le "
              "qubit CONTRÔLE vaut 1, le qubit CIBLE bascule, sinon rien. Si "
              "e₂ → e₂ (inchangé), ta CNOT est l'identité : les paires (2, 3) "
              "s'échangent — ce sont les |10⟩ et |11⟩, contrôle q0 = 1.")
_msg_inv = ("L'involution et l'autre CNOT : cnot01() @ cnot01() == I₄ AU BIT, "
            "cnot10() : e₁ → e₃, e₃ → e₁, e₀ → e₀, e₂ → e₂ AU BIT, et "
            "cnot10() sur (H⊗I)|00⟩ == (H⊗I)|00⟩ AU BIT (RIEN ne bouge : le "
            "contrôle q1 vaut 0 — rôles inversés, circuit inopérant). Si ta "
            "CNOT 1→0 échange e₂/e₃, tu as recopié cnot01 : les paires sont "
            "(1, 3) — le PREMIER chiffre est le CONTRÔLE.")
_msg_bell = ("L'état de Bell : bell() == (s, 0, 0, s) AU BIT (array_equal) ET "
             "np.linalg.norm(bell()) == 1.0 EXACTEMENT — la recette H sur q0 "
             "PUIS CNOT(0→1) depuis |00⟩. Si ton état vaut (s, 0, s, 0), tu "
             "as appliqué CNOT AVANT H (le CNOT ne fait rien à |00⟩, puis H "
             "donne le PRODUIT) : l'ordre décide.")
_msg_conc = ("La concurrence : intrication(bell()) == 1.0000000000000002 à "
             "1e-12 ET intrication((H⊗I)|00⟩) == 0.0 EXACTEMENT ET "
             "intrication(Ψ⁺) == 1.0000000000000002 à 1e-12, avec Ψ⁺ == (0, s, "
             "s, 0) AU BIT — Bell et Ψ⁺ intriquées au maximum, le produit "
             "séparable à zéro PILE. Si Bell rend 0.0, ta formule "
             "2·|c00·c11 − c01·c10| a perdu un signe (la DIFFÉRENCE des "
             "produits croisés) ; si le produit rend ≠ 0.0, les termes "
             "c01·c10 ou c00·c11 sont mélangés.")
_msg_marg = ("Le piège des marginales : marginales(bell()) == "
             "(0.5000000000000001, 0.5000000000000001) AU BIT contre "
             "marginales((H⊗I)|00⟩) == (0.5000000000000001, "
             "1.0000000000000002) AU BIT — Bell 50/50 sur chaque qubit, mais "
             "le PRODUIT a q1 DÉTERMINISTE (toujours 0). LES MARGINALES NE "
             "DISENT RIEN : la superposition uniforme a les MÊMES marginales "
             "que Bell sans AUCUNE intrication — ce sont les corrélations "
             "qui décident. Si tes deux lignes sont égales, tu as calculé "
             "les marginales sur le mauvais état (p[0] + p[1] et p[0] + p[2]).")
_msg_corr = ("Les corrélations : P(00) + P(11) de bell() == "
             "1.0000000000000002 à 1e-12 ET P(00) + P(11) de (H⊗H)|00⟩ == "
             "0.5000000000000002 à 1e-12 — Bell est TOUJOURS d'accord "
             "(corrélations parfaites), l'uniforme est indépendant : CE qui "
             "distingue l'intrication (le message cite « corrélations »). Si "
             "tes deux sommes sont égales, tu as sommé les mauvaises cases "
             "ou comparé deux états identiques.")


try:
    s = np.sqrt(0.5)
    H = np.asarray(porte_H(), dtype=complex)
    I4 = np.eye(4, dtype=complex)
    e00, e01, e10, e11 = I4[0], I4[1], I4[2], I4[3]
    C01 = np.asarray(cnot01(), dtype=complex)
    t_ok = np.array_equal(C01 @ e00, e00) and np.array_equal(C01 @ e01, e01) \
        and np.array_equal(C01 @ e10, e11) and np.array_equal(C01 @ e11, e10)
    _chk("la table de vérité : CNOT01 : e₀ → e₀, e₁ → e₁, e₂ → e₃, e₃ → e₂ "
         "au bit", t_ok, _msg_table)

    C10 = np.asarray(cnot10(), dtype=complex)
    sep = np.asarray(porte_sur(np.asarray(base(0, 0), dtype=complex), H, 0),
                     dtype=complex)
    inv_ok = np.array_equal(C01 @ C01, np.eye(4)) \
        and np.array_equal(C10 @ e01, e11) and np.array_equal(C10 @ e11, e01) \
        and np.array_equal(C10 @ e00, e00) and np.array_equal(C10 @ e10, e10) \
        and np.array_equal(C10 @ sep, sep)
    _chk("l'involution et l'autre CNOT : CNOT01@CNOT01 == I au bit, CNOT10 : "
         "e₁ ↔ e₃, e₀/e₂ inchangés, et CNOT10 sur (H⊗I)|00⟩ : RIEN ne bouge",
         inv_ok, _msg_inv)

    b = np.asarray(bell(), dtype=complex)
    b_ok = np.array_equal(b, np.array([s, 0.0, 0.0, s], dtype=complex)) \
        and float(np.linalg.norm(b)) == 1.0
    _chk("l'état de Bell : bell() == (s, 0, 0, s) au bit, norme == 1.0 pile",
         b_ok, _msg_bell)

    conc_b = float(intrication(b))
    conc_p = float(intrication(sep))
    psi_p = np.asarray(cnot01() @ porte_sur(porte_sur(
        np.asarray(base(0, 0), dtype=complex),
        np.asarray(porte_X(), dtype=complex), 1), H, 0), dtype=complex)
    conc_psip = float(intrication(psi_p))
    c_ok = abs(conc_b - 1.0000000000000002) <= 1e-12 and conc_p == 0.0 \
        and abs(conc_psip - 1.0000000000000002) <= 1e-12 \
        and np.array_equal(psi_p, np.array([0.0, s, s, 0.0], dtype=complex))
    _chk("la concurrence : Bell 1.0000000000000002, produit 0.0 pile, Ψ⁺ (0, s, "
         "s, 0) au bit avec concurrence 1.0000000000000002", c_ok, _msg_conc)

    pb = np.asarray(probs4(b), dtype=float)
    pp = np.asarray(probs4(sep), dtype=float)
    mb = np.asarray(marginales(b), dtype=float)
    mp = np.asarray(marginales(sep), dtype=float)
    m_ok = np.array_equal(mb, np.array([0.5000000000000001,
                                        0.5000000000000001])) \
        and np.array_equal(mp, np.array([0.5000000000000001,
                                         1.0000000000000002]))
    _chk("le piège des marginales : Bell (0.5000000000000001, "
         "0.5000000000000001) au bit contre produit (0.5000000000000001, "
         "1.0000000000000002) au bit (q1 déterministe)", m_ok, _msg_marg)

    unif = np.asarray(porte_sur(porte_sur(np.asarray(base(0, 0), dtype=complex),
                                          H, 0), H, 1), dtype=complex)
    pu = np.asarray(probs4(unif), dtype=float)
    corr_b = float(pb[0] + pb[3])
    corr_u = float(pu[0] + pu[3])
    corr_ok = abs(corr_b - 1.0000000000000002) <= 1e-12 \
        and abs(corr_u - 0.5000000000000002) <= 1e-12
    _chk("les corrélations : P(00)+P(11) Bell == 1.0000000000000002 contre "
         "uniforme 0.5000000000000002 (les corrélations distinguent)",
         corr_ok, _msg_corr)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
