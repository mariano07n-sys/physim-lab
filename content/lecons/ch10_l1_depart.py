import numpy as np


def paquet_gaussien(x0, sigma0, p0, dx, N):
    """Le paquet d'onde gaussien sur une grille de N points (l'état quantique
    d'UNE particule 1D) : une bosse gaussienne centrée x₀, de largeur σ₀,
    MODULÉE par la phase exp(i·p₀·x) — le paquet porte l'impulsion moyenne p₀.
    Recette exacte (à reproduire) :
        i = np.arange(N), x = i·dx
        g = np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x)
    puis les DEUX BORDS sont NULS par CLIPPING (la queue gaussienne y vaut
    ~1e-12 de masse : rien de physique n'est perdu), et le reste est
    NORMALISÉ : psi = g / sqrt(Σ|g|²·dx) — la norme PHYSIQUE (Σ|ψ|²·dx = 1 :
    « il y a UNE particule quelque part »), PAS la norme euclidienne.
    (Résultat attendu : np.ndarray complexe de longueur N.)
    """
    # TODO : grille x, gaussienne modulée g, clip psi[0] = psi[-1] = 0.0,
    #        puis normaliser par sqrt(Σ|psi|²·dx)
    ...


def norme(psi, dx):
    """La norme PHYSIQUE du vecteur d'onde : sqrt(Σ|ψ|²·dx).
    C'est ELLE qui vaut 1 après normalisation — pas np.linalg.norm(psi),
    qui vaudrait sqrt(Σ|ψ|²) = 1/sqrt(dx).
    (Résultat attendu : un float.)
    """
    # TODO : np.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
psi = paquet_gaussien(4.0, 0.8, 1.0, 0.2, 100)
print("bords :", psi[0], psi[-1], "   (attendu : 0j 0j — CLIPPÉS)")
print("norme :", norme(psi, 0.2),
      "   (attendu : 1.0 à 1e-16 près — UNE particule quelque part)")
print("max|psi| :", float(np.abs(psi).max()), "à x =",
      float(np.argmax(np.abs(psi))) * 0.2,
      "   (attendu : ~0.8398 à x = 4.0 = x₀)")
print("arg(psi au pic) :", float(np.angle(psi[20])),
      "   (attendu : −2.28318… = p₀·x₀ = 4.0 rad ramené dans (−π, π])")
print("forme |psi(x₀±1)|/|psi(x₀)| :", abs(psi[15]) / abs(psi[20]),
      abs(psi[25]) / abs(psi[20]))
print("   (attendu : exp(−1/(2σ₀²)) = 0.4578… DES DEUX CÔTÉS — "
      "la normalisation ne déforme rien)")
