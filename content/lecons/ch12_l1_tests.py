# --- Suite de validation Ch.12/L1 « Dés reproductibles : l'objet Generator » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def fabrique_generator(graine)` puis `def uniformes(rng, n)`, "
              "`def estime_pi_rejet(rng, n)` et `def freq_somme_des(rng, n)` : "
              "la suite ne peut pas s'exécuter.")
_msg_suite = ("Même graine → même suite : uniformes(fabrique_generator(42), 4) doit "
              "être ARRAY_EQUAL à uniformes(fabrique_generator(42), 4) (deux "
              "générateurs FRAIS) et toutes les valeurs dans [0, 1) — un "
              "générateur pseudo-aléatoire est une formule : même graine, même "
              "suite, toujours. Si array_equal rend False, tu fabriques deux "
              "générateurs DIFFÉRENTS (graine absente ou tirée de l'horloge) ou "
              "tu avances le même générateur entre les deux appels.")
_msg_bornes = ("Des uniformes honnêtes : sur uniformes(fabrique_generator(42), "
               "100000), (min ≥ 0) == True et (max < 1) == True ET "
               "|moyenne − 0.5| ≤ 3/√(12·100000) = 0.0027386127875258306 "
               "(mesuré 0.5006249366621588 − 0.5 = 0.0006249366621588). Si la "
               "moyenne sort de la bande, tes tirages ne sont pas uniformes "
               "(rng.integers au lieu de rng.random, ou un 2.0·u−1 qui décale).")
_msg_pi = ("π̂ par rejet : estime_pi_rejet(fabrique_generator(42), 10000) doit "
           "valoir 3.1256 EXACTEMENT (== au bit, la graine est figée) ET "
           "|π̂ − π| ≤ 3·√(π(4−π)/n) = 0.04926550103208972 (mesuré "
           "0.015992653589793182). Recette : x = rng.random(n) * 2.0 - 1.0 PUIS "
           "y = rng.random(n) * 2.0 - 1.0 (l'ORDRE des tirages fixe les "
           "ancres), dedans = (x*x + y*y) <= 1.0, π̂ = 4.0 * dedans / n. Si ta "
           "valeur est différente mais « plausible », tu as permuté x et y, "
           "pris rng.uniform au lieu de rng.random, ou arrondi trop tôt.")
_msg_conv = ("La convergence 1/√n : π̂(graine 42) == 3.12 à n = 100, == 3.08 à "
             "n = 1000, == 3.14178 à n = 1000000 (tous == exactement, "
             "déterministes), ET |π̂(1000000) − π| < |π̂(100) − π| / 10 — "
             "l'erreur tombe comme 1/√n : 100 fois plus de tirages, 10 fois "
             "moins d'erreur. Si π̂(100) ne vaut pas 3.12 pile, ton estimateur "
             "ne consomme pas le flux dans le même ordre (x d'abord, y ensuite).")
_msg_des = ("Les dés sur UN flux : freq_somme_des(fabrique_generator(42), 100000) "
            "rend le tableau des sommes — min == 2, max == 12, ET freq(7) == "
            "0.16884 EXACTEMENT (1e-12) ET |freq(7) − 1/6| ≤ "
            "3·√((1/6)(5/6)/100000) = 0.0035355339059327377 (mesuré "
            "0.0021733333333333327). Recette : d1 = rng.integers(1, 7, size=n) "
            "PUIS d2 = rng.integers(1, 7, size=n) sur le MÊME rng. PIÈGE "
            "mesuré : deux générateurs à la même graine rendraient des suites "
            "IDENTIQUES → somme toujours paire → freq(7) = 0.0 — un seul "
            "flux, deux tirages successifs.")
_msg_repro = ("REPRODUCTIBLE au bit : estime_pi_rejet(fabrique_generator(42), 5000) "
              "== 3.1464 exactement, un DEUXIÈME appel identique rend EXACTEMENT "
              "le même float (== au bit), et la graine 7 rend 3.1248 (≠ 3.1464) "
              "— même graine, même résultat ; autre graine, autre résultat. Si "
              "deux appels à même graine divergent, tu ne passes PAS par le "
              "Generator semé : le flux legacy global (np.random.uniform sans "
              "objet) avance tout seul et ton estimateur n'est pas "
              "REPRODUCTIBLE — tout tirage doit venir du rng PASÉ en argument.")


try:
    u1 = np.asarray(uniformes(fabrique_generator(42), 4), dtype=float)
    u2 = np.asarray(uniformes(fabrique_generator(42), 4), dtype=float)
    _chk("même graine → même suite : array_equal AU BIT et toutes les "
         "valeurs dans [0, 1)", np.array_equal(u1, u2)
         and (u1 >= 0.0).all() and (u1 < 1.0).all(), _msg_suite)

    r = np.asarray(uniformes(fabrique_generator(42), 100000), dtype=float)
    _chk("uniformes honnêtes : min ≥ 0, max < 1, moyenne dans "
         "3/√(12·100000) = 0.0027386127875258306",
         (r >= 0.0).all() == True and (r < 1.0).all() == True
         and abs(float(r.mean()) - 0.5) <= 3.0 / math.sqrt(12.0 * 100000.0),
         _msg_bornes)

    p = estime_pi_rejet(fabrique_generator(42), 10000)
    sig = math.sqrt(math.pi * (4.0 - math.pi) / 10000.0)
    _chk("π̂ par rejet : == 3.1256 EXACTEMENT (graine figée) ET |π̂−π| ≤ "
         "3·√(π(4−π)/10000) = 0.04926550103208972",
         p == 3.1256 and abs(p - math.pi) <= 3.0 * sig, _msg_pi)

    p100 = estime_pi_rejet(fabrique_generator(42), 100)
    p1000 = estime_pi_rejet(fabrique_generator(42), 1000)
    p1m = estime_pi_rejet(fabrique_generator(42), 1000000)
    _chk("la convergence 1/√n : π̂ == 3.12 (n=100), == 3.08 (n=1000), "
         "== 3.14178 (n=1e6), ET l'erreur divise par plus de 10",
         p100 == 3.12 and p1000 == 3.08 and p1m == 3.14178
         and abs(p1m - math.pi) < abs(p100 - math.pi) / 10.0, _msg_conv)

    sommes = np.asarray(freq_somme_des(fabrique_generator(42), 100000))
    freq7 = float((sommes == 7).sum()) / 100000.0
    sig7 = math.sqrt((1.0 / 6.0) * (5.0 / 6.0) / 100000.0)
    _chk("les dés sur UN flux : sommes dans [2, 12], freq(7) == 0.16884 "
         "EXACTEMENT, dans 3σ binomiale 0.0035355339059327377",
         int(sommes.min()) == 2 and int(sommes.max()) == 12
         and abs(freq7 - 0.16884) <= 1e-12
         and abs(freq7 - 1.0 / 6.0) <= 3.0 * sig7, _msg_des)

    p42a = estime_pi_rejet(fabrique_generator(42), 5000)
    p42b = estime_pi_rejet(fabrique_generator(42), 5000)
    p7 = estime_pi_rejet(fabrique_generator(7), 5000)
    _chk("REPRODUCTIBLE au bit : 3.1464 == 3.1464 à graine 42 (deux appels "
         "identiques) ET 3.1248 à graine 7 (≠)",
         p42a == 3.1464 and p42b == p42a and p7 == 3.1248 and p7 != p42a,
         _msg_repro)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
