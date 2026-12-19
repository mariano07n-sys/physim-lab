# --- Suite de validation Ch.12/L4 « Metropolis 1D : marcher vers la loi cible » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_metropolis(x, delta, rng)` puis `def "
              "marche_metropolis(rng, n, delta, x0=0.0)` et `def rho1(vals)` "
              "(avec fabrique_generator recopiée de la leçon 1) : la suite ne "
              "peut pas s'exécuter.")
_msg_deux = ("DEUX tirages par pas : vals = marche_metropolis(fabrique_generator(42), "
             "20000, 2.0)[0] — vals[0] == vals[1] EXACTEMENT (== au bit : la 2e "
             "proposition est REFUSÉE, la position ne bouge pas) ET vals == "
             "marche_metropolis(fabrique_generator(42), 20000, 2.0)[0] AU BIT "
             "(array_equal : la reproductibilité au flux près). Recette du pas : "
             "prop = x + delta * (2.0 * rng.random() - 1.0) PUIS u = rng.random() "
             "— DEUX tirages DANS CET ORDRE, même si le log-ratio est ≥ 0. "
             "Ancres vals[0..3] : (1.09582419, 1.09582419, −0.52746641, 0.51709239).")
_msg_acc = ("L'acceptation selon δ : marche_metropolis(fabrique_generator(42), "
            "20000, δ)[1] — acc(0.5) == 0.9012, acc(2.0) == 0.63275, acc(5.0) == "
            "0.3217 (1e-12 chacun) ET acc(0.5) > acc(2.0) > acc(5.0) — δ grand : "
            "bond coûteux, refus massif (acc(2.0) ≈ 1 − 1/e = 0.6321205588285577). "
            "Si ton acceptation ne décroît pas, ta proposition ne grandit pas "
            "avec δ (ou tu acceptes avant d'avoir tiré u).")
_msg_burn = ("Le burn-in : marche_metropolis(fabrique_generator(42), 20000, 2.0, "
             "x0=10.0) — moyenne des 100 PREMIERS == 1.1717533242319995 à 1e-12 "
             "(biaisée : on part LOIN de la bosse) ET moyenne après 1000 pas == "
             "0.018738114215771134 ET la moyenne du burn-in est plus GRANDE en "
             "valeur absolue — on JETTE le début de la chaîne : c'est le "
             "burn-in, la chaîne n'a pas encore atteint sa loi stationnaire.")
_msg_cible = ("La cible retrouvée : σ(vals[1000:], δ = 2.0) == 1.0059152570110854 "
              "à 1e-12 ET |σ − 1| ≤ 0.05 ET |moyenne après burn| ≤ 0.1 (mesurée "
              "0.0228472191435666) — la chaîne de Markov CONVERGE vers la cible "
              "N(0, 1) : la variance vaut celle de la gaussienne. Si ta σ "
              "s'écarte, ton acceptation n'est pas min(1, ratio des densités) "
              "(ou ton log-ratio a un signe faux).")
_msg_correl = ("Les échantillons corrélés : rho1(vals[1000:]) — ρ₁(δ=0.5) == "
               "0.9641467485659413, ρ₁(δ=2.0) == 0.6982447004376097, "
               "ρ₁(δ=5.0) == 0.5784970985144663 (1e-12 chacun) ET les trois "
               "décroissent avec δ — plus δ grand, plus les pas sont "
               "indépendants ; ρ₁ ≈ 0.96 à δ = 0.5 : la chaîne rampe, n "
               "échantillons CORRÉLÉS ne valent pas n tirages indépendants. "
               "Recette : np.corrcoef(vals[:-1], vals[1:])[0, 1].")
_msg_graine = ("Autre graine, même cible : marche_metropolis(fabrique_generator(7), "
               "20000, 2.0) — acc == 0.6281 à 1e-12 ET moyenne après burn == "
               "0.0031774382933490043 ET |moyenne| ≤ 0.1 ET les valeurs sont "
               "DIFFÉRENTES de la graine 42 (pas array_equal) — le CODE est "
               "identique, la TRAJECTOIRE change, la cible reste : c'est ça, "
               "un estimateur stochastique reproductible.")


try:
    vals42, acc42 = marche_metropolis(fabrique_generator(42), 20000, 2.0)
    vals42b, _ = marche_metropolis(fabrique_generator(42), 20000, 2.0)
    _chk("DEUX tirages par pas : vals[0] == vals[1] au bit ET deux marches "
         "identiques AU BIT (array_equal)",
         (vals42[0] == vals42[1]) == True
         and (np.array_equal(vals42, vals42b)) == True, _msg_deux)

    acc05 = marche_metropolis(fabrique_generator(42), 20000, 0.5)[1]
    acc5 = marche_metropolis(fabrique_generator(42), 20000, 5.0)[1]
    _chk("l'acceptation selon δ : acc(0.5) == 0.9012, acc(2.0) == 0.63275, "
         "acc(5.0) == 0.3217, ET décroît avec δ",
         abs(acc05 - 0.9012) <= 1e-12 and abs(acc42 - 0.63275) <= 1e-12
         and abs(acc5 - 0.3217) <= 1e-12
         and (acc05 > acc42 > acc5) == True, _msg_acc)

    vals10, _ = marche_metropolis(fabrique_generator(42), 20000, 2.0, x0=10.0)
    moy_burn = float(vals10[:100].mean())
    moy_apres = float(vals10[1000:].mean())
    _chk("le burn-in : moyenne des 100 premiers == 1.1717533242319995 "
         "(biaisée), après 1000 pas == 0.018738114215771134, ET "
         "|moyenne_burn| > |moyenne_après| — on JETTE le début",
         abs(moy_burn - 1.1717533242319995) <= 1e-12
         and abs(moy_apres - 0.018738114215771134) <= 1e-12
         and (abs(moy_burn) > abs(moy_apres)) == True, _msg_burn)

    sigma_ch = float(vals42[1000:].std(ddof=1))
    _chk("la cible retrouvée : σ(après burn, δ=2) == 1.0059152570110854, "
         "|σ − 1| ≤ 0.05, |moyenne| ≤ 0.1",
         abs(sigma_ch - 1.0059152570110854) <= 1e-12
         and (abs(sigma_ch - 1.0) <= 0.05) == True
         and (abs(float(vals42[1000:].mean())) <= 0.1) == True, _msg_cible)

    vals05 = marche_metropolis(fabrique_generator(42), 20000, 0.5)[0]
    vals5 = marche_metropolis(fabrique_generator(42), 20000, 5.0)[0]
    r05, r2, r5 = rho1(vals05[1000:]), rho1(vals42[1000:]), rho1(vals5[1000:])
    _chk("les échantillons corrélés : ρ₁ == 0.9641467485659413 (δ=0.5) / "
         "0.6982447004376097 (δ=2) / 0.5784970985144663 (δ=5), décroît",
         abs(r05 - 0.9641467485659413) <= 1e-12
         and abs(r2 - 0.6982447004376097) <= 1e-12
         and abs(r5 - 0.5784970985144663) <= 1e-12
         and (r05 > r2 > r5) == True, _msg_correl)

    vals7, acc7 = marche_metropolis(fabrique_generator(7), 20000, 2.0)
    _chk("autre graine, même cible : acc == 0.6281, moyenne == "
         "0.0031774382933490043, trajectoire ≠ graine 42",
         abs(acc7 - 0.6281) <= 1e-12
         and abs(float(vals7[1000:].mean()) - 0.0031774382933490043) <= 1e-12
         and (not np.array_equal(vals7, vals42)) == True
         and (abs(float(vals7[1000:].mean())) <= 0.1) == True, _msg_graine)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
