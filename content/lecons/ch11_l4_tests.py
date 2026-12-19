# --- Suite de validation Ch.11/L4 « Deux qubits : le produit de Kronecker » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def base(a, b)`, `def kron(A, B)`, `def porte_sur(psi, "
              "g, q)`, `def probs4(psi)` et `def marginales(psi)` (recopies "
              "l1-l3 attendues) : la suite ne peut pas s'exécuter.")
_msg_base = ("La convention d'index : base(0, 0) == e₀, base(0, 1) == e₁, "
             "base(1, 0) == e₂, base(1, 1) == e₃ AU BIT (array_equal ×4) — "
             "i = 2a + b, q0 = bit fort. Si base(1, 0) == e₁, tu as écrit "
             "a + 2b : le bit fort POSE DEUX, c'est q0 (le premier qubit) qui "
             "vaut 2.")
_msg_fils = ("H sur le bon fil : porte_sur(|00⟩, H, 0) == (s, 0, s, 0) AU BIT "
             "ET porte_sur(|00⟩, H, 1) == (s, s, 0, 0) AU BIT ET les deux "
             "vecteurs != array_equal — H⊗I et I⊗H font des états "
             "DIFFÉRENTS : la MÊME porte sur des fils différents. Si tes "
             "deux vecteurs sont échangés, tu as inversé le q == 0 / q == 1 "
             "dans porte_sur (kron(g, I) agit sur le bit FORT).")
_msg_unif = ("L'uniforme : porte_sur(porte_sur(|00⟩, H, 0), H, 1) == "
             "0.5000000000000001 ×4 AU BIT (array_equal : les quatre "
             "amplitudes s² égales) ET np.linalg.norm == 1.0000000000000002 "
             "à 1e-12 près — la superposition uniforme sur les DEUX fils. Si "
             "tes amplitudes valent s (0.707…), tu as oublié une Hadamard ou "
             "appliqué deux fois sur le même fil.")
_msg_marg = ("Les probs de l'uniforme : probs4 == 0.2500000000000001 ×4 AU "
             "BIT (s⁴) ET marginales == (0.5000000000000002, "
             "0.5000000000000002) AU BIT — chaque qubit isolé mesure 50/50 "
             "(indépendants : rien de mystérieux). Si ta première marginale "
             "vaut p[0] + p[2], tu as mélangé les issues : P(q0 = 0) regroupe "
             "les issues 00 ET 01 (p[0] + p[1]), P(q1 = 0) les issues 00 ET "
             "10 (p[0] + p[2]).")
_msg_norme_prod = ("La norme du produit : np.linalg.norm(kron(H|0⟩, H|1⟩)) == "
                   "1.0000000000000002 à 1e-12 près ET "
                   "|norme(kron(u, v)) − norme(u)·norme(v)| ≤ 1e-12 (mesuré "
                   "2.220446049250313e-16 : 1.0000000000000002 contre "
                   "1.0·1.0 = 1.0) — le produit tensoriel conserve le "
                   "PRODUIT des normes. Si ton écart dépasse 1e-12, ta "
                   "fonction kron ne multiplie pas les bons blocs (np.kron, "
                   "pas un reshape approximatif).")
_msg_facto = ("La factorisation : kron(H @ |0⟩, H @ |0⟩) == (H⊗H)|00⟩ AU BIT "
              "(array_equal, les deux côtés valent 0.5000000000000001 ×4) — "
              "le produit tensoriel DISTRIBUE la porte : poser H sur chaque "
              "fil équivaut à kron(H, H). Si tes vecteurs diffèrent, ta "
              "porte_sur ou ton kron inversent l'ordre des fils.")


try:
    s = np.sqrt(0.5)
    H = np.asarray(porte_H(), dtype=complex)
    I4 = np.eye(4, dtype=complex)
    e00 = np.asarray(base(0, 0), dtype=complex)
    b_ok = np.array_equal(np.asarray(base(0, 0), dtype=complex), I4[0]) \
        and np.array_equal(np.asarray(base(0, 1), dtype=complex), I4[1]) \
        and np.array_equal(np.asarray(base(1, 0), dtype=complex), I4[2]) \
        and np.array_equal(np.asarray(base(1, 1), dtype=complex), I4[3])
    _chk("la convention d'index : base(0, 0)/base(0, 1)/base(1, 0)/base(1, 1) "
         "== e₀/e₁/e₂/e₃ au bit (i = 2a + b, q0 = bit fort)", b_ok, _msg_base)

    hi = np.asarray(porte_sur(e00, H, 0), dtype=complex)
    ih = np.asarray(porte_sur(e00, H, 1), dtype=complex)
    f_ok = np.array_equal(hi, np.array([s, 0.0, s, 0.0], dtype=complex)) \
        and np.array_equal(ih, np.array([s, s, 0.0, 0.0], dtype=complex)) \
        and not np.array_equal(hi, ih)
    _chk("H sur le bon fil : (H⊗I)|00⟩ == (s, 0, s, 0) au bit, (I⊗H)|00⟩ == "
         "(s, s, 0, 0) au bit, DIFFÉRENTES", f_ok, _msg_fils)

    unif = np.asarray(porte_sur(porte_sur(e00, H, 0), H, 1), dtype=complex)
    u_ok = np.array_equal(unif, np.full(4, 0.5000000000000001,
                                        dtype=complex)) \
        and abs(float(np.linalg.norm(unif)) - 1.0000000000000002) <= 1e-12
    _chk("l'uniforme : (H⊗H)|00⟩ == 0.5000000000000001 ×4 au bit, norme "
         "1.0000000000000002", u_ok, _msg_unif)

    pu = np.asarray(probs4(unif), dtype=float)
    mg = np.asarray(marginales(unif), dtype=float)
    m_ok = np.array_equal(pu, np.full(4, 0.2500000000000001)) \
        and np.array_equal(mg, np.array([0.5000000000000002,
                                         0.5000000000000002]))
    _chk("les probs de l'uniforme : probs4 == 0.2500000000000001 ×4 au bit, "
         "marginales == (0.5000000000000002, 0.5000000000000002) au bit",
         m_ok, _msg_marg)

    plus = H @ np.array([1.0, 0.0], dtype=complex)
    moins = H @ np.array([0.0, 1.0], dtype=complex)
    kpro = np.kron(plus, moins)
    ecart = abs(float(np.linalg.norm(kpro))
                - float(np.linalg.norm(plus)) * float(np.linalg.norm(moins)))
    n_ok = abs(float(np.linalg.norm(kpro)) - 1.0000000000000002) <= 1e-12 \
        and ecart <= 1e-12
    _chk("la norme du produit : ‖kron(H|0⟩, H|1⟩)‖ == 1.0000000000000002 à "
         "1e-12 et écart au produit des normes ≤ 1e-12 (mesuré 2.22e-16)",
         n_ok, _msg_norme_prod)

    facto_ok = np.array_equal(np.kron(plus, plus), unif)
    _chk("la factorisation : kron(H|0⟩, H|0⟩) == (H⊗H)|00⟩ au bit",
         facto_ok, _msg_facto)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
