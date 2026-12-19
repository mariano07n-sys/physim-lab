import math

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
    """À RECOPIER depuis la leçon 3 (inchangé)."""
    ...


def transmission(E, V0, a):
    """Le coefficient de transmission de la barrière rectangulaire — DEUX
    branches, jamais une seule formule :
        E ≤ 0  → 0.0 exactement (rien de négatif ne traverse)
        E < V₀ → 1/(1 + V₀²·sinh²(κa)/(4E(V₀−E))) avec κ = sqrt(2(V₀−E))
                 — la branche TUNNEL : l'onde décroît dans la barrière mais
                   T reste NON NUL (l'effet tunnel)
        E > V₀ → la MÊME avec sin et κ = sqrt(2(E−V₀))
                 — la branche AU-DESSUS : réflexion PARTIELLE (T < 1)
    (E = V₀ exclu : la limite 1/(1 + V₀²a²/4) existe mais aucune des deux
    branches ne la couvre.)
    (Résultat attendu : un float dans [0, 1].)
    """
    # TODO : trois branches — la clé est le sinh/sin selon E < V0 ou E > V0
    ...


def masse_droite(psi, dx, i_seuil):
    """La masse à droite du seuil : Σ_{j ≥ i_seuil} |ψ[j]|²·dx.
    C'est la MESURE de la transmission : après propagation, on COMPTE la
    masse passée au-delà de la barrière (seuil INCLUS).
    (Résultat attendu : un float.)
    """
    # TODO : float(np.sum(np.abs(psi[i_seuil:]) ** 2) * dx)
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("T(0.5, 2.5, 1.2) =", transmission(0.5, 2.5, 1.2),
      "   (attendu : 0.02097… — tunnel, sous la barrière)")
print("T(2.0, 2.5, 1.2) =", transmission(2.0, 2.5, 1.2),
      "   (attendu : 0.21929… — au-dessus : réflexion PARTIELLE, pas 1)")
print("T(2.0, 1.0, 1.0) =", transmission(2.0, 1.0, 1.0),
      "   (attendu : 0.89129…) ; T(0.0, …) =", transmission(0.0, 2.5, 1.2),
      "   (attendu : 0.0)")
# le scénario du défi : L = 40, N = 400, x₀ = 8, σ₀ = 1.5, p₀ = 2,
# barrière de 12 cases [194, 206) = a = 1.2, V₀ = 2.5, évolution t = 10
dx = 40.0 / 400
Vb = np.zeros(400)
Vb[194:206] = 2.5
H = hamiltonien(Vb, dx)
psi0 = paquet_gaussien(8.0, 1.5, 2.0, dx, 400)
psi_f = evolution_spectrale(H, psi0, 10.0)
T_m = masse_droite(psi_f, dx, 206)
print("T mesuré =", T_m, "  T analytique =", transmission(2.0, 2.5, 1.2))
print("   (attendu : 0.28642… vs 0.21929… — le T̄ du SPECTRE vaut 0.29203 :")
print("    un paquet dispersé échantillonne tout son éventail d'énergies)")
Vw = np.zeros(400)
Vw[194:206] = -2.5
psi_w = evolution_spectrale(hamiltonien(Vw, dx), psi0, 10.0)
print("puits −2.5 : T mesuré =", masse_droite(psi_w, dx, 206),
      "  R =", 1.0 - masse_droite(psi_w, dx, 206))
print("   (attendu : T ~0.916, R ~0.084 ≥ 0.05 — le puits AUSSI réfléchit)")
