import math
import numpy as np


# ---- briques à RECOPIER depuis les leçons 1-5 (inchangées) ----
def fabrique_generator(graine):
    """À RECOPIER depuis la leçon 1 (inchangé) : np.random.default_rng(graine)."""
    ...


def estime_pi_rejet(rng, n):
    """À RECOPIER depuis la leçon 1 (inchangé) : x puis y, π̂ = 4·dedans/n."""
    ...


def integrale_mc(f, rng, n):
    """À RECOPIER depuis la leçon 2 (inchangé) : (⟨f(u)⟩, σ̂ = std(ddof=1)/√n)."""
    ...


def tirage_g(rng, n):
    """À RECOPIER depuis la leçon 3 (inchangé) : log1p((e−1)·u)."""
    ...


def importance_exacte(rng, n):
    """À RECOPIER depuis la leçon 3 (inchangé) : poids constants e−1."""
    ...


def pas_metropolis(x, delta, rng):
    """À RECOPIER depuis la leçon 4 (inchangé) : DEUX tirages par pas."""
    ...


def marche_metropolis(rng, n, delta, x0=0.0):
    """À RECOPIER depuis la leçon 4 (inchangé) : la chaîne + taux."""
    ...


def tc():
    """À RECOPIER depuis la leçon 5 (inchangé) : 2/ln(1+√2)."""
    ...


def facteurs_boltzmann(T):
    """À RECOPIER depuis la leçon 5 (inchangé) : {4: exp(−4/T), 8: exp(−8/T)}."""
    ...


def simule_ising(l, T, rng, sweeps):
    """À RECOPIER depuis la leçon 5 (inchangé) — avec ses aides internes
    pas_ising (ΔE FRAIS à chaque site) et magnetisation."""
    ...


# ---- LE DÉFI : le diagnostic qui chaîne les cinq outils ----
def diagnostic(graine=42, n_pi=10000, n_int=10000, n_mcmc=20000, delta=2.0,
               l_ising=16, n_sweeps=200):
    """Le diagnostic Monte Carlo complet : r = fabrique_generator(graine),
    puis DANS CET ORDRE π par rejet → intégrale eˣ → importance exacte →
    Metropolis (n_mcmc pas, delta) → Ising à T = 2.0 PUIS T = 3.0 — chaque
    outil CONSOMME le flux r, donc les valeurs DIFFÈRENT des leçons
    isolées (même hasard partagé, c'est voulu). Rapporte le TOUT en
    DIX clés : pi_rejet, erreur_pi, integrale, sigma_integrale,
    importance, ecart_importance, acceptation, mag_froide, mag_chaude,
    tc — tc est CALCULÉE, pas tirée : INVARIANTE à toute graine.
    Ancres (défaut, graine 42) : pi_rejet 3.1256, erreur_pi
    0.015992653589793182, integrale 1.722325370775217 ± 0.0049146928956665505,
    importance 1.7182818284590449 (écart 2.220446049250313e-16),
    acceptation 0.6321, mag_froide 0.859375, mag_chaude 0.0546875,
    tc 2.269185314213022.
    (Résultat attendu : un dict de DIX clés.)
    """
    # TODO : r = fabrique_generator(graine)
    #        pi_hat = estime_pi_rejet(r, n_pi)
    #        integrale, sigma_int = integrale_mc(np.exp, r, n_int)
    #        imp, _ = importance_exacte(r, n_int)
    #        _, acc = marche_metropolis(r, n_mcmc, delta)
    #        _, mf = simule_ising(l_ising, 2.0, r, n_sweeps)
    #        _, mc = simule_ising(l_ising, 3.0, r, n_sweeps)
    #        return le dict des dix clés :
    #        pi_rejet, erreur_pi = abs(pi_hat − π), integrale, sigma_integrale,
    #        importance, ecart_importance = abs(imp − (e−1)), acceptation,
    #        mag_froide = mf[-1], mag_chaude = mc[-1], tc
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
d = diagnostic()
for k in ("pi_rejet", "erreur_pi", "integrale", "sigma_integrale",
          "importance", "ecart_importance", "acceptation", "mag_froide",
          "mag_chaude", "tc"):
    print("%-17s = %r" % (k, d[k]))
print("verdicts : mag_froide > 0.5 (ferro à T=2) :",
      d["mag_froide"] > 0.5, "· mag_chaude < 0.2 (para à T=3) :",
      d["mag_chaude"] < 0.2)
d7 = diagnostic(graine=7)
print("graine 7 : pi_rejet", d7["pi_rejet"], "acceptation",
      d7["acceptation"], "mag_froide", d7["mag_froide"], "mag_chaude",
      d7["mag_chaude"],
      "   (attendu : 3.1364 / 0.63585 / 0.9609375 / 0.09375 — autres "
      "chiffres, MÊMES verdicts)")
print("tc invariant à toute graine :", d7["tc"] == d["tc"],
      "   (attendu : True — tc est une formule, pas un tirage)")
d2 = diagnostic(n_pi=1000)
print("n_pi=1000 : erreur_pi =", d2["erreur_pi"],
      "   (attendu : 0.061592653589793045 — PLUS GRANDE qu'à n_pi=10000)")
d3 = diagnostic(n_sweeps=20)
print("n_sweeps=20 : mag_froide =", d3["mag_froide"],
      "   (attendu : 0.8671875 — l'ordre s'installe VITE sous T_c)")
d4 = diagnostic(l_ising=8)
print("l_ising=8 : mag_froide =", d4["mag_froide"], "mag_chaude =",
      d4["mag_chaude"],
      "   (attendu : 0.90625 / 0.53125 — à petite taille les fluctuations "
      "finies BROUILLENT le verdict binaire)")
