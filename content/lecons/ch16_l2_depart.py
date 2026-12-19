# Ch. 16 / Leçon 2 — TEBD : la porte à deux sites
#
# Candidat B prolongé : un état à deux qubits, une porte diagonale
# exp(−i·θ·Z⊗Z/2), la matrice réduite 2×2, ses valeurs propres et
# l'entropie d'intrication S = −Σ λ ln λ — SANS SVD, par la formule
# quadratique d'une matrice hermitienne 2×2.
import math


def etat_plus():
    """|+⟩|+⟩ = (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2 : (re, im), longueur 4.
    Ancre : ([0.5, 0.5, 0.5, 0.5], [0.0, 0.0, 0.0, 0.0]), norme² = 1.0 exact.
    (Résultat attendu : un couple de deux listes.)
    """
    # TODO
    ...


def appliquer_zz(re, im, theta):
    """Porte diagonale exp(−i·θ·Z⊗Z/2) sur (re, im) :
    indices 0 et 3 (z = +1) : (re·c + im·s, im·c − re·s) ;
    indices 1 et 2 (z = −1) : (re·c − im·s, im·c + re·s), c = cos θ, s = sin θ.
    Ancres à θ = 0.4 : re = [0.46053049700144255]×4,
    im = [−0.19470917115432526, +0.19470917115432526, +0.19470917115432526,
    −0.19470917115432526] ; θ = 0 → identité AU BIT.
    (Résultat attendu : un couple (nre, nim).)
    """
    # TODO
    ...


def rho_a(re, im):
    """Matrice réduite 2×2 du qubit A par trace partielle sur B.
    Clés : r00 = |ψ00|² + |ψ01|², r11 = |ψ10|² + |ψ11|²,
    re01 = ψ00·conj(ψ10) + ψ01·conj(ψ11) (partie réelle),
    im01 = la partie imaginaire correspondante.
    Ancre θ = 0.4 : {'r00': 0.5, 'r11': 0.5, 're01': 0.3483533546735827, 'im01': 0.0}.
    (Résultat attendu : un dict de 4 clés.)
    """
    # TODO
    ...


def eigenvalues_rho(rho):
    """Valeurs propres (λ₁, λ₂) de la matrice 2×2 hermitienne : trace T,
    déterminant D = r00·r11 − (re01² + im01²), λ± = (T ± √max(0, T²−4D))/2.
    Ancres θ = 0.4 : (0.8483533546735826, 0.1516466453264173) ; θ = 0 : (1.0, 0.0).
    (Résultat attendu : un couple de deux floats.)
    """
    # TODO
    ...


def entropie_tebd(theta):
    """Entropie d'intrication S = −Σ λᵢ ln λᵢ (termes λᵢ ≤ 0 ignorés).
    Ancres : S(0.0) = 0.0 EXACT, S(0.4) = 0.4255547592869223,
    S(π/4) = ln 2 = 0.6931471805599453, S(π/2) = 0.0, S(−θ) = S(θ).
    (Résultat attendu : un float ≥ 0.)
    """
    # TODO
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
re, im = appliquer_zz(*etat_plus(), 0.4)
print("re(0.4) :", re)
print("rho_a(0.4) :", rho_a(re, im))
print("valeurs propres :", eigenvalues_rho(rho_a(re, im)))
print("S(0.4) :", entropie_tebd(0.4), "   (attendu : 0.4255547592869223)")
print("S(0) :", entropie_tebd(0.0), "   S(pi/4) :", entropie_tebd(math.pi / 4))
print("attendu S(pi/4) = ln 2 :", math.log(2.0))
