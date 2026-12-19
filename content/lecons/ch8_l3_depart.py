import numpy as np

# Les constantes du chapitre — IMPOSÉES (elles servent aux ancres)
KET0 = np.array([1.0 + 0j, 0.0 + 0j])    # |0>
KET1 = np.array([0.0 + 0j, 1.0 + 0j])    # |1>
PSI_34 = np.array([0.6 + 0j, 0.8 + 0j])  # 3/5·|0> + 4/5·|1> — l'état 3-4-5


def probabilites(psi):
    """Les probabilités de BORN du résultat de mesure, par la règle
    P(k) = |⟨k|ψ⟩|² — le module de l'amplitude au carré.
    La mesure CONSULTE ces nombres, elle ne les tire pas : ici il n'y a
    AUCUN tirage aléatoire, k est fourni à l'appelant.
    (Résultat attendu : np.array([P0, P1]) — deux flottants, Σ = 1.)"""
    # TODO : np.vdot avec les kets de base, puis abs(...)**2
    ...


def apres_mesure(psi, k):
    """L'état APRÈS la mesure du résultat k ∈ {0, 1} : le postulat dit
    que l'état s'effondre SUR LE VECTEUR DE BASE |k> — exactement [1, 0]
    ou [0, 1], construit ici, jamais tiré au sort.
    (Résultat attendu : KET0 si k == 0, KET1 si k == 1.)"""
    # TODO : une construction, pas un tirage
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("P(3-4-5) :", probabilites(PSI_34),
      "   (attendu : [0.36, 0.64] — la somme vaut 1.0 pile)")
print("phase globale :", probabilites(np.exp(1j * np.pi / 3.0) * PSI_34),
      "   (identique à la précédente : la phase globale est invisible à Born)")
mess = apres_mesure(PSI_34, 0)
print("apres_mesure(k=0) :", mess, "   (attendu : [1.+0.j 0.+0.j] au bit près)")
