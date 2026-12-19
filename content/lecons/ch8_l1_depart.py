import numpy as np


def ket(nom):
    """Les cinq kets de base du chapitre : nom ∈ {"0", "1", "+", "-", "y+"}.
    Renvoie un tableau NumPy de DEUX nombres complexes, de norme 1 :
      |0> = [1, 0]   |1> = [0, 1]
      |+> = (|0> + |1>)/sqrt(2)      |-> = (|0> - |1>)/sqrt(2)
      |y+> = (|0> + i·|1>)/sqrt(2)   — le i porte sur la SECONDE amplitude
    (Résultat attendu : np.array de 2 complexes.)
    """
    # TODO : construis les cinq kets (un dictionnaire interne est le plus simple)
    ...


def braket(a, b):
    """Le produit scalaire hermitien <a|b> = Σ conj(a_i)·b_i.
    NumPy le sait : np.vdot(a, b) CONJUGUE LE PREMIER argument.
    P{iège répété du chapitre : np.dot(a, b) ne conjugue PAS — sur un état
    complexe la norme disparaît (np.dot(|y+>, |y+>) = 0 !) et le signe de
    la partie imaginaire s'inverse.
    (Résultat attendu : un nombre complexe.)"""
    # TODO : une ligne — mais la BONNE ligne
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("ket('0')  :", ket("0"), "  (attendu : [1.+0.j 0.+0.j])")
print("ket('y+') :", ket("y+"), "  (attendu : [0.70710678+0.j 0.+0.70710678j])")
ky = ket("y+")
print("norme de |y+> : <y+|y+> =", braket(ky, ky),
      "   (attendu : ~1.0 — np.dot brut donnerait 0, la norme disparaît !)")
kp = ket("+")
print("<y+|+> =", braket(ky, kp),
      "   (attendu : 0.5-0.5j — np.dot brut donnerait 0.5+0.5j, signe inversé)")
print("symétrie : <y+|+> - conj(<+|y+>) =", braket(ky, kp) - np.conj(braket(kp, ky)),
      "   (attendu : 0 au bit près)")
