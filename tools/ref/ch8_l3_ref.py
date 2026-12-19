# Référence Ch.8/L3 — solution parfaite (aucune graine : la mesure
# CONSULTE les probabilités de Born et CONSTRUIT le vecteur de base)
import numpy as np

KET0 = np.array([1.0 + 0j, 0.0 + 0j])
KET1 = np.array([0.0 + 0j, 1.0 + 0j])


def probabilites(psi):
    psi = np.asarray(psi, dtype=complex)
    return np.array([abs(np.vdot(KET0, psi)) ** 2,
                     abs(np.vdot(KET1, psi)) ** 2])


def apres_mesure(psi, k):
    if int(k) == 0:
        return KET0.copy()
    if int(k) == 1:
        return KET1.copy()
    raise ValueError("k doit valoir 0 ou 1")
