import numpy as np


def fabrique_generator(graine):
    """Le générateur SEMÉ : le hasard est un CALCUL — une graine entre,
    la même suite de nombres sort, TOUJOURS. NumPy le dit avec l'objet
    Generator : np.random.default_rng(graine) fabrique un PCG64 semé.
    JAMAIS np.random.seed(g) + le flux legacy global (np.random.*) : il
    avance tout seul, sans toi — deux exécutions ne rendront jamais la
    même chose (c'est le contrôlé « REPRODUCTIBLE » de la suite).
    (Résultat attendu : un np.random.Generator.)
    """
    # TODO : return np.random.default_rng(graine)
    ...


def uniformes(rng, n):
    """n uniformes dans [0, 1) tirés du rng PASÉ en argument —
    rng.random(n) : le contrat du chapitre est que TOUT tirage passe par
    le Generator qu'on tient entre les mains.
    (Résultat attendu : np.ndarray de n floats dans [0, 1).)
    """
    # TODO : return rng.random(n)
    ...


def estime_pi_rejet(rng, n):
    """π par rejet dans le carré [−1, 1)² : x = 2u−1 PUIS y = 2u−1 DANS
    CET ORDRE (le flux consomme les n premiers uniformes pour x, les n
    suivants pour y — l'ordre FIXE les ancres), dedans si x² + y² ≤ 1,
    π̂ = 4·dedans/n (aire du carré 4, aire du disque π).
    Ancres (graine 42) : π̂ = 3.12 (n=100), 3.08 (n=1000), 3.1256
    (n=10000), 3.14178 (n=1000000) ; graine 7, n=5000 : 3.1248.
    (Résultat attendu : un float.)
    """
    # TODO : x = rng.random(n) * 2.0 - 1.0 ; y = rng.random(n) * 2.0 - 1.0
    #        dedans = int(((x*x + y*y) <= 1.0).sum()) ; return 4.0 * dedans / n
    ...


def freq_somme_des(rng, n):
    """Deux dés tirés du MÊME flux : d1 = rng.integers(1, 7, size=n) PUIS
    d2 = rng.integers(1, 7, size=n) — deux tirages SUCCESSIFS du même
    générateur. PIÈGE mesuré : deux générateurs à la MÊME graine rendent
    des suites IDENTIQUES → somme toujours paire → fréquence du 7 = 0.0.
    Rend le TABLEAU des n sommes d1 + d2 (la fréquence du 7 se lit
    (sommes == 7).mean() — ancre : 0.16884 à n = 100000, graine 42).
    (Résultat attendu : np.ndarray de n entiers dans [2, 12].)
    """
    # TODO : d1 = rng.integers(1, 7, size=n) ; d2 = rng.integers(1, 7, size=n)
    #        return d1 + d2
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
u1 = uniformes(fabrique_generator(42), 4)
u2 = uniformes(fabrique_generator(42), 4)
print("rng.random(4) à graine 42 :", u1)
print("deux générateurs frais, même graine → même suite au bit :",
      np.array_equal(u1, u2),
      "   (attendu : True — la définition d'un PRNG)")
r = uniformes(fabrique_generator(42), 100000)
print("100000 uniformes : min", r.min(), "max", r.max(), "moyenne", r.mean(),
      "   (attendu : 0 ≤ min, max < 1, moyenne ≈ 0.5 à 3σ = "
      "0.0027386127875258306 près)")
print("π̂ n=100 :", estime_pi_rejet(fabrique_generator(42), 100),
      "   (attendu : 3.12 EXACT — graine figée)")
print("π̂ n=1000 :", estime_pi_rejet(fabrique_generator(42), 1000),
      "   (attendu : 3.08 EXACT)")
print("π̂ n=10000 :", estime_pi_rejet(fabrique_generator(42), 10000),
      "   (attendu : 3.1256 EXACT, |π̂−π| ≤ 3·√(π(4−π)/n))")
p42a = estime_pi_rejet(fabrique_generator(42), 5000)
p42b = estime_pi_rejet(fabrique_generator(42), 5000)
p7 = estime_pi_rejet(fabrique_generator(7), 5000)
print("π̂ n=5000 graine 42 :", p42a, "et rejeu :", p42b, "— identiques :",
      p42a == p42b, "   (attendu : True — REPRODUCTIBLE au bit, 3.1464)")
print("π̂ n=5000 graine 7 :", p7,
      "   (attendu : 3.1248 — autre graine, autre valeur, MÊME méthode)")
sommes = freq_somme_des(fabrique_generator(42), 100000)
print("dés : min", sommes.min(), "max", sommes.max(), "— freq(7) =",
      float((sommes == 7).sum()) / 100000,
      "   (attendu : min 2, max 12, 0.16884 — dans 3σ binomiale "
      "0.0035355339059327377)")
