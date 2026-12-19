import numpy as np


def paquet_gaussien(x0, sigma0, p0, dx, N):
    """À RECOPIER depuis la leçon 1 (inchangé) : bosse gaussienne modulée
    exp(i·p₀·x), bords NULS par clipping, normalisation Σ|ψ|²·dx = 1."""
    ...


def norme(psi, dx):
    """À RECOPIER depuis la leçon 1 (inchangé) : sqrt(Σ|ψ|²·dx)."""
    ...


def hamiltonien(V, dx):
    """L'Hamiltonien discret Ĥ = −(1/2)·∂²/∂x² + V(x) sur la grille — le d²
    discret du Ch. 9 au signe ET facteur près. Une matrice TRIDIAGONALE :
        diag(2a + V) sur la diagonale, −a sur les DEUX hors-diagonales,
        avec a = 1/(2·dx²) — le −(1/2)·(ψ[j−1] − 2ψ[j] + ψ[j+1])/dx² devient
        a·ψ[j−1] − 2a·ψ[j] + a·ψ[j+1], d'où diag(2a) − a hors-diagonales.
    Recette (une seule formule, AUCUNE boucle) :
        a = 1.0 / (2.0 * dx * dx)
        H = np.diag(2.0 * a + V) + np.diag(np.full(N - 1, -a), 1)
            + np.diag(np.full(N - 1, -a), -1)
    avec N = len(V). Les DEUX bandes valent −a : H est RÉEL symétrique.
    (Résultat attendu : np.ndarray (N, N) réel.)
    """
    # TODO : a, puis les trois np.diag — ne mets PAS 2a deux fois :
    #        il est déjà DANS la diagonale
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
V0 = np.zeros(100)
H = hamiltonien(V0, 0.2)
print("a =", 1.0 / (2.0 * 0.2 * 0.2),
      "   (attendu : 12.499999999999998 — une seule constante règne)")
print("diag[0] :", H[0, 0], "  off :", H[0, 1], H[1, 0],
      "   (attendu : 25 + V, −a, −a — réel symétrique)")
hors = H - np.diag(np.diag(H)) - np.diag(np.diag(H, 1), 1) \
    - np.diag(np.diag(H, -1), -1)
print("hors des 3 diagonales :", float(np.abs(hors).max()),
      "   (attendu : 0.0 EXACT — tridiagonale, pas de bande fantôme)")
vals = np.linalg.eigvalsh(hamiltonien(np.zeros(100), 0.2))
print("E₁, E₂, E₅ (boîte libre) :", vals[0], vals[1], vals[4])
print("   (attendu : ~0.01209, ~0.04836, ~0.30174 — la théorie n²π²/2L² "
      "donne 0.012337, 0.049348, 0.308425 : erreur O(dx²) de la grille)")
psi = paquet_gaussien(4.0, 0.8, 1.0, 0.2, 100)
print("énergie du paquet :", float(np.real(np.vdot(psi, H @ psi)) * 0.2),
      "   (attendu : 0.8781986523059131 — le garde-fou du chapitre)")
