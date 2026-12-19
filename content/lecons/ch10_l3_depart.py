import numpy as np


def paquet_gaussien(x0, sigma0, p0, dx, N):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    ...


def norme(psi, dx):
    """À RECOPIER depuis la leçon 1 (inchangé)."""
    ...


def hamiltonien(V, dx):
    """À RECOPIER depuis la leçon 2 (inchangé)."""
    ...


def evolution_spectrale(H, psi0, t):
    """L'évolution SANS AUCUN PAS de temps : décomposer ψ₀ sur les états
    propres de H, faire tourner chaque composante de SA phase, remonter.
    Recette exacte (TROIS lignes, zéro boucle) :
        vals, vecs = np.linalg.eigh(H)          # H réel symétrique
        c = vecs.conj().T @ psi0                # les amplitudes ⟨n|ψ₀⟩
        return vecs @ (np.exp(-1j * vals * t) * c)   # chaque mode tourne
    ψ(t) = Σ_n e^(−iE_n·t)·⟨n|ψ₀⟩·|n⟩ — l'exactitude de l'algèbre linéaire :
    norme et énergie sont conservées à ~1e-15 près (les modules ne bougent pas).
    (Résultat attendu : np.ndarray complexe, même longueur que psi0.)
    """
    # TODO : les trois lignes — np.exp S'APPLIQUE au TABLEAU des phases,
    #        pas à un scalaire
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
H = hamiltonien(np.zeros(100), 0.2)
psi0 = paquet_gaussien(4.0, 0.8, 1.0, 0.2, 100)
for t in (1.0, 4.0, 10.0):
    psi_t = evolution_spectrale(H, psi0, t)
    E0 = float(np.real(np.vdot(psi0, H @ psi0)) * 0.2)
    Et = float(np.real(np.vdot(psi_t, H @ psi_t)) * 0.2)
    print("t = %-5r norme = %r   |E(t) − E0| = %r" % (t, norme(psi_t, 0.2),
                                                     abs(Et - E0)))
print("   (attendu : norme 1 à 4e-16 près, énergie conservée à ~1e-15 près)")
vals, vecs = np.linalg.eigh(H)
psi_25 = evolution_spectrale(H, psi0, 2.5)
proj = vecs[:, 3].conj().T @ psi_25
print("mode 3 : E =", float(vals[3]), " |⟨n|ψ(2.5)⟩ − e^(−iE·t)| =",
      float(np.abs(proj - np.exp(-1j * vals[3] * 2.5))))
print("   (attendu : ~3.7e-16 — un mode isolé TOURNE, il ne fuit ni ne grossit)")
# le paquet avance (grille N = 300, libre)
dx3 = 20.0 / 300.0
H3 = hamiltonien(np.zeros(300), dx3)
psi03 = paquet_gaussien(4.0, 0.8, 1.0, dx3, 300)
x3 = np.arange(300) * dx3
psi2 = evolution_spectrale(H3, psi03, 2.0)
mx = float(np.real(np.sum(x3 * np.abs(psi2) ** 2)) * dx3)
print("⟨x⟩(2) =", mx, "  x₀ + v_g·t =", 4.0 + np.sin(1.0 * dx3) / dx3 * 2.0)
print("   (attendu : ~5.996 les deux — PAS x₀ + p₀·t = 6.0 : la vitesse de")
print("    groupe DISCRÈTE v_g = sin(p₀·dx)/dx règle le mouvement)")
