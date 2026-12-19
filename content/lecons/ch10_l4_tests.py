# --- Suite de validation Ch.10/L4 « Le pas de Crank-Nicolson : pourquoi Euler explicite ne peut PAS marcher » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie `paquet_gaussien`, `norme`, `hamiltonien` (leçons "
              "1-2) et `euler_pas` (FOURNIE dans le depart), puis définis "
              "`def cn_coeffs(V, dx, dt)` et `def pas_cn(psi, diag_c, "
              "off_c)` : la suite ne peut pas s'exécuter.")
_msg_coeff = ("Les coefficients : diag_c == 1 + i·Δt·(2a + V)/2 (complexe) "
              "et off_c == −i·Δt·a/2 CONSTANT de longueur 99 (|off_c[0]| == "
              "Δt·a/2) — le facteur DEMI (le /2) est DANS les deux "
              "coefficients : c'est LUI qui fait de A = I + iΔtH/2 la "
              "moyenne avant/arrière de Crank-Nicolson. Sans le DEMI, tu "
              "résous A = I + iΔtH : une AUTRE équation, et l'état dérive "
              "(max|ψ − ψ_ref| = 0.33262129727375034 après 200 pas).")
_msg_pas = ("Un pas == np.linalg.solve : max|pas_cn(ψ₀, …) − solve(A, B@ψ₀)| "
            "≤ 1e-12 sur le paquet (mesuré ~1e-16) — le Thomas résout le "
            "MÊME système linéaire que A = diag(diag_c) ± off_c contre "
            "B·ψ = diag(conj(diag_c)) ± (−off_c)·ψ. Attention : la "
            "SOUS-diagonale de A est off_c, PAS off_c.conj() — A = "
            "I + iΔtH/2 est complexe SYMÉTRIQUE (H réelle symétrique).")
_msg_200 = ("200 pas == boucle solve : max|ψ_thomas(200) − ψ_ref(200)| ≤ "
            "1e-12 (mesuré 9.034002840565942e-15) et norme finale == "
            "0.9999999999999645 à 1e-12 près — le pas implicite est "
            "reproductible au 1e-15 près. Si ton 200 pas diverge de la "
            "référence, ton facteur DEMI est en cause (coefficients sans "
            "le /2) ou ton balayage de Thomas a inversé un niveau.")
_msg_unit = ("L'unitarité longue : N = 300, Δt = 0.002, 400 pas (barrière "
             "int(12/dx) : +int(1/dx) cases) — max|norme − 1| ≤ 1e-12 "
             "(mesuré 2.0872192862952943e-14) ET max|E − E₀| ≤ 1e-12 "
             "(mesuré 3.907985046680551e-14, E₀ = 0.8892339730281852) — CN "
             "est unitaire QUEL QUE SOIT le nombre de pas, parce que "
             "A† == B par construction (off_c imaginaire pur).")
_msg_fermee = ("La fermée d'Euler : sur le mode propre 2 (E == "
               "0.11990591255519943 à 1e-12 près), Δt = 0.05, 20 pas : le "
               "ratio norme(t)/norme(0) == (1 + E²·Δt²)^(20/2) à 1e-12 près "
               "(écart mesuré 1.7763568394002505e-15) — chaque mode est "
               "amplifié par sqrt(1 + E²·Δt²) > 1 POUR TOUT Δt > 0 : "
               "l'argument qui tue Euler explicite.")
_msg_explo = ("L'explosion et le salut : euler_pas sur le paquet, Δt = 0.05, "
              "300 pas → norme > 1e100 (mesuré 2.077828032024744e+121 — la "
              "contamination d'arrondi du pire mode λ_max = 4a = 50 grossit "
              "de sqrt(1 + 50²·0.05²) = 2.69 par pas), ET ton pas_cn au "
              "MÊME Δt, 400 pas : |norme − 1| ≤ 1e-12 (mesuré 3.1e-15) et "
              "|E − 0.8781986523059131| ≤ 1e-11 (mesuré 2.7e-15) — Euler "
              "explicite ne peut pas marcher, Crank-Nicolson marche "
              "exactement. Si ton CN dérive aussi, ton facteur DEMI est "
              "sauté : A = I + iΔtH amplifie pareil que Euler.")


def _cn_coeffs(V, dx, dt):
    """Coefficients de référence du harnais (AVEC le facteur demi)."""
    N = V.shape[0]
    a = 1.0 / (2.0 * dx * dx)
    diag_c = 1.0 + 1j * dt * (2.0 * a + V) / 2.0
    off_c = (-1j * dt * a / 2.0) * np.ones(N - 1, dtype=complex)
    return diag_c, off_c


def _thomas(diag_c, off, rhs):
    """Thomas de référence du harnais (A complexe symétrique)."""
    N = diag_c.shape[0]
    sub = off
    cp = np.zeros(N - 1, dtype=complex)
    dp = np.zeros(N, dtype=complex)
    denom = diag_c[0]
    cp[0] = off[0] / denom
    dp[0] = rhs[0] / denom
    for k in range(1, N):
        denom = diag_c[k] - sub[k - 1] * cp[k - 1]
        if k < N - 1:
            cp[k] = off[k] / denom
        dp[k] = (rhs[k] - sub[k - 1] * dp[k - 1]) / denom
    sol = np.zeros(N, dtype=complex)
    sol[-1] = dp[-1]
    for k in range(N - 2, -1, -1):
        sol[k] = dp[k] - cp[k] * sol[k + 1]
    return sol


try:
    dx = 0.2
    dt = 0.002
    Vb = np.zeros(100)
    Vb[60:65] = 1.0
    H = np.asarray(hamiltonien(Vb, dx), dtype=float)
    psi0 = np.asarray(paquet_gaussien(4.0, 0.8, 1.0, dx, 100), dtype=complex)
    a_ref = 1.0 / (2.0 * dx * dx)

    diag_c, off_c = cn_coeffs(Vb, dx, dt)
    coeff_ok = bool(np.allclose(diag_c, 1.0 + 1j * dt * (2.0 * a_ref + Vb) / 2.0,
                                rtol=0.0, atol=1e-12)) \
        and bool(np.allclose(off_c, (-1j * dt * a_ref / 2.0)
                             * np.ones(99, dtype=complex), rtol=0.0, atol=1e-12)) \
        and abs(float(np.abs(off_c[0])) - dt * a_ref / 2.0) <= 1e-12
    _chk("coefficients : diag_c == 1 + i·Δt·(2a + V)/2, off_c == −i·Δt·a/2 "
         "constant (|off_c[0]| == Δt·a/2) — le facteur DEMI est dans les "
         "coefficients", coeff_ok, _msg_coeff)

    A = np.diag(diag_c) + np.diag(off_c, 1) + np.diag(off_c, -1)
    B = np.diag(diag_c.conj()) + np.diag(-off_c, 1) + np.diag(-off_c, -1)
    un = np.asarray(pas_cn(psi0, diag_c, off_c), dtype=complex)
    ref = np.linalg.solve(A, B @ psi0)
    _chk("un pas == np.linalg.solve : max|pas_cn − solve| ≤ 1e-12 (mesuré "
         "~1e-16) — A est complexe SYMÉTRIQUE (sous-diagonale = off_c)",
         un.shape == (100,) and float(np.abs(un - ref).max()) <= 1e-12,
         _msg_pas)

    diag_r, off_r = _cn_coeffs(Vb, dx, dt)
    B_r = np.diag(diag_r.conj()) + np.diag(-off_r, 1) + np.diag(-off_r, -1)
    psi_r = psi0.copy()
    for _ in range(200):
        psi_r = _thomas(diag_r, off_r, B_r @ psi_r)
    psi_s = psi0.copy()
    for _ in range(200):
        psi_s = np.asarray(pas_cn(psi_s, diag_c, off_c), dtype=complex)
    ecart = float(np.abs(psi_s - psi_r).max())
    _chk("200 pas == référence : max|Δψ| ≤ 1e-12 (mesuré 9.034002840565942e-15) "
         "et norme == 0.9999999999999645 à 1e-12 près",
         ecart <= 1e-12 and abs(norme(psi_s, dx) - 0.9999999999999645)
         <= 1e-12, _msg_200)

    dx3 = 20.0 / 300.0
    V3 = np.zeros(300)
    V3[int(12.0 / dx3):int(12.0 / dx3) + int(1.0 / dx3)] = 1.0
    H3 = np.asarray(hamiltonien(V3, dx3), dtype=float)
    psi3 = np.asarray(paquet_gaussien(4.0, 0.8, 1.0, dx3, 300), dtype=complex)
    E03 = float(np.real(np.vdot(psi3, H3 @ psi3)) * dx3)
    diag3, off3 = cn_coeffs(V3, dx3, dt)
    pire_n, pire_E = 0.0, 0.0
    for _ in range(400):
        psi3 = np.asarray(pas_cn(psi3, diag3, off3), dtype=complex)
        pire_n = max(pire_n, abs(norme(psi3, dx3) - 1.0))
        Et = float(np.real(np.vdot(psi3, H3 @ psi3)) * dx3)
        pire_E = max(pire_E, abs(Et - E03))
    _chk("unitarité longue (N = 300, 400 pas) : max|norme − 1| ≤ 1e-12 "
         "(mesuré 2.0872192862952943e-14), max|E − E₀| ≤ 1e-12 (mesuré "
         "3.907985046680551e-14, E₀ = 0.8892339730281852)",
         pire_n <= 1e-12 and pire_E <= 1e-12
         and abs(E03 - 0.8892339730281852) <= 1e-9, _msg_unit)

    vals, vecs = np.linalg.eigh(H)
    E2 = float(vals[2])
    mode = vecs[:, 2].astype(complex)
    nrm0 = norme(mode, dx)
    psi_e = mode.copy()
    for _ in range(20):
        psi_e = np.asarray(euler_pas(psi_e, H, 0.05), dtype=complex)
    ratio = norme(psi_e, dx) / nrm0
    fermee = (1.0 + E2 ** 2 * 0.05 ** 2) ** (20 / 2.0)
    _chk("fermée d'Euler : mode 2 (E = 0.11990591255519943), Δt = 0.05, "
         "20 pas : ratio == (1 + E²·Δt²)^10 à 1e-12 près (écart mesuré "
         "1.7763568394002505e-15)",
         abs(E2 - 0.11990591255519943) <= 1e-12 and abs(ratio - fermee)
         <= 1e-12, _msg_fermee)

    psi_e = psi0.copy()
    for _ in range(300):
        psi_e = np.asarray(euler_pas(psi_e, H, 0.05), dtype=complex)
    nrm_explo = norme(psi_e, dx)
    diag5, off5 = cn_coeffs(Vb, dx, 0.05)
    psi_c = psi0.copy()
    for _ in range(400):
        psi_c = np.asarray(pas_cn(psi_c, diag5, off5), dtype=complex)
    E_c = float(np.real(np.vdot(psi_c, H @ psi_c)) * dx)
    _chk("explosion vs CN : Euler 300 pas à Δt = 0.05 → norme > 1e100 "
         "(mesuré 2.077828032024744e+121) ET ton CN, même Δt, 400 pas : "
         "|norme − 1| ≤ 1e-12 (mesuré 3.1e-15) et |E − E₀| ≤ 1e-11 "
         "(mesuré 2.7e-15)",
         nrm_explo > 1e100 and abs(norme(psi_c, dx) - 1.0) <= 1e-12
         and abs(E_c - 0.8781986523059131) <= 1e-11, _msg_explo)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
