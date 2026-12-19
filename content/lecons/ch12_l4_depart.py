import math
import numpy as np


def fabrique_generator(graine):
    """À RECOPIER depuis la leçon 1 (inchangé) : np.random.default_rng(graine)."""
    ...


def pas_metropolis(x, delta, rng):
    """UN pas de Metropolis vers la cible gaussienne N(0, 1) : DEUX tirages
    DANS CET ORDRE, TOUJOURS — 1) la proposition
    prop = x + δ·(2u₁−1), 2) le tirage d'acceptation u₂ (même si le
    log-ratio est ≥ 0 : le flux doit avancer de DEUX crans quel que soit
    le verdict — l'ordre du flux fixe les ancres). Log-ratio des densités :
    log p(prop)/p(x) = −(prop² − x²)/2 ; accepté si log_ratio ≥ 0,
    sinon si u₂ < exp(log_ratio).
    (Résultat attendu : le couple (nouveau_x, accepté) — accepté booléen.)
    """
    # TODO : prop = x + delta * (2.0 * rng.random() - 1.0)
    #        log_ratio = -0.5 * (prop * prop - x * x)
    #        u = rng.random()
    #        if log_ratio >= 0.0 or u < math.exp(log_ratio):
    #            return (prop, True)
    #        return (x, False)
    ...


def marche_metropolis(rng, n, delta, x0=0.0):
    """La chaîne de Markov : n pas de pas_metropolis, la position
    enregistrée APRÈS chaque décision (valeur répétée en cas de refus),
    taux d'acceptation = acceptés/n. Ancres (graine 42, n = 20000) :
    acc = 0.9012 (δ=0.5), 0.63275 (δ=2), 0.3217 (δ=5) ; vals[0] == vals[1]
    au bit (la 2e proposition est refusée).
    (Résultat attendu : le couple (np.ndarray des n valeurs, taux).)
    """
    # TODO : x = x0 ; vals = np.empty(n) ; acc = 0
    #        pour i in range(n) : x, a = pas_metropolis(x, delta, rng)
    #                             acc += a ; vals[i] = x
    #        return (vals, acc / n)
    ...


def rho1(vals):
    """La corrélation des VOISINS : np.corrcoef(vals[:-1], vals[1:])[0, 1]
    — ρ₁ proche de 1 : la chaîne rampe, n échantillons corrélés ne valent
    pas n tirages indépendants. Ancres (burn 1000, graine 42) :
    ρ₁ = 0.9641467485659413 (δ=0.5), 0.6982447004376097 (δ=2),
    0.5784970985144663 (δ=5).
    (Résultat attendu : un float dans [−1, 1].)
    """
    # TODO : return float(np.corrcoef(vals[:-1], vals[1:])[0, 1])
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
vals42, acc42 = marche_metropolis(fabrique_generator(42), 20000, 2.0)
print("δ=2 : acc =", acc42, "   (attendu : 0.63275 — proche de 1 − 1/e = "
      "0.6321205588285577)")
print("vals[0] == vals[1] :", vals42[0] == vals42[1],
      "   (attendu : True — la 2e proposition est REFUSÉE, la position ne "
      "bouge pas : DEUX tirages par pas, toujours)")
print("vals[0..3] :", vals42[:4],
      "   (attendu : ≈ [1.09582419 1.09582419 −0.52746641 0.51709239])")
print("σ de la chaîne (après burn 1000) :", float(vals42[1000:].std(ddof=1)),
      "   (attendu : 1.0059152570110854 ≈ 1 — la cible N(0,1) est retrouvée)")
for d in (0.5, 2.0, 5.0):
    v, a = marche_metropolis(fabrique_generator(42), 20000, d)
    print("δ=%r : acc = %r  ρ₁ = %r" % (d, a, rho1(v[1000:])),
          "   (attendu : acc 0.9012/0.63275/0.3217 décroît ; "
          "ρ₁ 0.9641467485659413/0.6982447004376097/0.5784970985144663 — "
          "les échantillons sont CORRÉLÉS)")
v10, a10 = marche_metropolis(fabrique_generator(42), 20000, 2.0, x0=10.0)
print("burn-in x₀=10 : moyenne des 100 premiers =", float(v10[:100].mean()),
      " après 1000 pas =", float(v10[1000:].mean()),
      "   (attendu : 1.1717533242319995 biaisée contre "
      "0.018738114215771134 — on JETTE le burn-in)")
v7, a7 = marche_metropolis(fabrique_generator(7), 20000, 2.0)
print("graine 7 : acc =", a7, "moyenne =", float(v7[1000:].mean()),
      "   (attendu : 0.6281 et 0.0031774382933490043 — autre trajectoire, "
      "même cible)")
