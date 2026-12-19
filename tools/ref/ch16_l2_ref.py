# Référence Ch.16/L2 — TEBD : la porte à deux sites
import math


def etat_plus():
    """|+⟩|+⟩ = (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2 : (re, im) de longueur 4."""
    return [0.5, 0.5, 0.5, 0.5], [0.0, 0.0, 0.0, 0.0]


def appliquer_zz(re, im, theta):
    """Porte diagonale exp(−i·θ·Z⊗Z/2) : phase −θ/2 sur 00/11, +θ/2 sur 01/10."""
    c = math.cos(theta)
    s = math.sin(theta)
    nre = []
    nim = []
    for i in range(4):
        if i == 0 or i == 3:
            nre.append(re[i] * c + im[i] * s)
            nim.append(im[i] * c - re[i] * s)
        else:
            nre.append(re[i] * c - im[i] * s)
            nim.append(im[i] * c + re[i] * s)
    return nre, nim


def rho_a(re, im):
    """Matrice réduite 2×2 du qubit A (trace partielle sur B)."""
    r00 = re[0] * re[0] + im[0] * im[0] + re[1] * re[1] + im[1] * im[1]
    r11 = re[2] * re[2] + im[2] * im[2] + re[3] * re[3] + im[3] * im[3]
    re01 = re[0] * re[2] + im[0] * im[2] + re[1] * re[3] + im[1] * im[3]
    im01 = im[0] * re[2] - re[0] * im[2] + im[1] * re[3] - re[1] * im[3]
    return {"r00": r00, "r11": r11, "re01": re01, "im01": im01}


def eigenvalues_rho(rho):
    """Valeurs propres de la matrice 2×2 hermitienne : (λ₁, λ₂)."""
    tr = rho["r00"] + rho["r11"]
    det = rho["r00"] * rho["r11"] - (rho["re01"] * rho["re01"] + rho["im01"] * rho["im01"])
    disc = tr * tr - 4.0 * det
    if disc < 0.0:
        disc = 0.0
    rac = math.sqrt(disc)
    return 0.5 * (tr + rac), 0.5 * (tr - rac)


def entropie_tebd(theta):
    """Entropie d'intrication S = −Σ λᵢ ln λᵢ (0 si λᵢ ≤ 0)."""
    re, im = etat_plus()
    re, im = appliquer_zz(re, im, theta)
    rho = rho_a(re, im)
    l1, l2 = eigenvalues_rho(rho)
    s = 0.0
    for l in (l1, l2):
        if l > 0.0:
            s -= l * math.log(l)
    return s
