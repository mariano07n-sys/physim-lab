import numpy as np

def pas_diffusion(u, r):
    """Une itération du schéma explicite de la diffusion 1D :
    u_new[j] = u[j] + r·(u[j+1] − 2·u[j] + u[j−1]) pour les points intérieurs.
    Bords figés : u_new[0] = u[0] et u_new[-1] = u[-1]. Vectorisé — PAS de boucle sur j."""
    # TODO : copier u, puis mettre à jour u_new[1:-1] en un seul slicing
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
u0 = np.zeros(7); u0[3] = 1.0
print("un pas :", pas_diffusion(u0, 0.5), " (attendu : [0 0 0.5 0 0.5 0 0])")
bosse = np.sin(np.pi * np.linspace(0.0, 1.0, 61)) ** 2
u = bosse.copy()
for _ in range(200):
    u = pas_diffusion(u, 0.35)       # essaie aussi 0.55 puis 0.8 !
print("max |u| après 200 pas à r = 0.35 :", np.abs(u).max())
