import numpy as np

def erreurs_par_ordre_exp(xs, n_max):
    """Tableau (n_max+1, len(xs)) : erreur |approx(n) − e^x| pour chaque ordre n.
    Vectorisé : les termes se construisent par diffusion (np.newaxis / ks[:, None]),
    puis les sommes partielles s'obtiennent par np.cumsum sur l'axe 0."""
    # TODO
    ...

# Zone de tests locale
xs = np.linspace(-2.0, 2.0, 41)
matrice = erreurs_par_ordre_exp(xs, 20)
print(matrice.shape, " (attendu : (21, 41))")
print("erreur max à n = 20 :", matrice[-1].max())
