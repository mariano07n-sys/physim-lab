# --- Suite de validation Ch.12/défi « Le diagnostic Monte Carlo complet » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

# ---- ORACLE indépendant : le harnais recalcule les dix valeurs avec ses
# PROPRES recopies des cinq briques (mêmes graines) — suffixe _o.
def _o_gen(graine):
    return np.random.default_rng(graine)

def _o_pi(rng, n):
    x = rng.random(n) * 2.0 - 1.0
    y = rng.random(n) * 2.0 - 1.0
    return 4.0 * int(((x * x + y * y) <= 1.0).sum()) / n

def _o_int(rng, n):
    v = np.exp(rng.random(n))
    return float(v.mean()), float(v.std(ddof=1) / math.sqrt(n))

def _o_imp(rng, n):
    x = np.log1p((math.e - 1.0) * rng.random(n))
    w = np.exp(x) * (math.e - 1.0) / np.exp(x)
    return float(w.mean())

def _o_marche(rng, n, delta):
    x, acc = 0.0, 0
    for _ in range(n):
        prop = x + delta * (2.0 * rng.random() - 1.0)
        log_ratio = -0.5 * (prop * prop - x * x)
        u = rng.random()
        if log_ratio >= 0.0 or u < math.exp(log_ratio):
            x, ok = prop, True
        else:
            ok = False
        acc += ok
    return acc / n

def _o_ising(l, T, rng, sweeps):
    L, C, N = l, l, l * l
    g = [[1] * C for _ in range(L)]
    facteurs = {4: math.exp(-4.0 / T), 8: math.exp(-8.0 / T)}
    mags = []
    for _ in range(sweeps):
        for i in range(L):
            im, ip = (i - 1) % L, (i + 1) % L
            for j in range(C):
                jm, jp = (j - 1) % C, (j + 1) % C
                s = g[i][j]
                dE = 2 * s * (g[im][j] + g[ip][j] + g[i][jm] + g[i][jp])
                if dE <= 0:
                    g[i][j] = -s
                elif rng.random() < facteurs[dE]:
                    g[i][j] = -s
        mags.append(abs(sum(sum(row) for row in g)) / float(N))
    return mags[-1]

def _o_diagnostic(graine=42, n_pi=10000, n_int=10000, n_mcmc=20000, delta=2.0,
                  l_ising=16, n_sweeps=200):
    r = _o_gen(graine)
    pi_hat = _o_pi(r, n_pi)
    integrale, sigma_int = _o_int(r, n_int)
    imp = _o_imp(r, n_int)
    acc = _o_marche(r, n_mcmc, delta)
    mf = _o_ising(l_ising, 2.0, r, n_sweeps)
    mc = _o_ising(l_ising, 3.0, r, n_sweeps)
    return {"pi_rejet": pi_hat, "erreur_pi": abs(pi_hat - math.pi),
            "integrale": integrale, "sigma_integrale": sigma_int,
            "importance": imp, "ecart_importance": abs(imp - (math.e - 1.0)),
            "acceptation": acc, "mag_froide": mf, "mag_chaude": mc,
            "tc": 2.0 / math.log(1.0 + math.sqrt(2.0))}

# ---- ancres mesurées (verify_ch12.py, graine 42) ----
_o_anc = {"pi_rejet": 3.1256, "erreur_pi": 0.015992653589793182,
          "integrale": 1.722325370775217, "sigma_integrale": 0.0049146928956665505,
          "importance": 1.7182818284590449, "ecart_importance": 2.220446049250313e-16,
          "acceptation": 0.6321, "mag_froide": 0.859375, "mag_chaude": 0.0546875,
          "tc": 2.269185314213022}

_msg_undef = ("Recopie tes briques (fabrique_generator, estime_pi_rejet, "
              "integrale_mc, tirage_g, importance_exacte, pas_metropolis, "
              "marche_metropolis, tc, facteurs_boltzmann, simule_ising — avec "
              "pas_ising et magnetisation) puis définis `def "
              "diagnostic(graine=42, n_pi=10000, n_int=10000, n_mcmc=20000, "
              "delta=2.0, l_ising=16, n_sweeps=200)` : la suite ne peut pas "
              "s'exécuter.")
_msg_struct = ("La structure : le dictionnaire doit avoir EXACTEMENT les dix clés "
               "{\"pi_rejet\", \"erreur_pi\", \"integrale\", \"sigma_integrale\", "
               "\"importance\", \"ecart_importance\", \"acceptation\", "
               "\"mag_froide\", \"mag_chaude\", \"tc\"}, toutes remplies (non "
               "None) — un diagnostic incomplet ne se lit pas d'un coup d'œil.")
_msg_flux = ("Le flux partagé : ton diagnostic(graine=42) doit retomber sur "
             "l'ORACLE du harnais (dix valeurs égales à 1e-12, recopies "
             "indépendantes des cinq briques) — l'ordre du chaînage est "
             "CONTRACTUEL : π par rejet → intégrale eˣ → importance exacte → "
             "Metropolis (n_mcmc pas, delta) → Ising à T = 2.0 PUIS T = 3.0, "
             "TOUT sur le même r. Toute permutation des outils avance le flux "
             "dans le mauvais ordre et décale les ancres.")
_msg_estim = ("Les estimateurs : d[\"pi_rejet\"] == 3.1256, d[\"erreur_pi\"] == "
              "0.015992653589793182, d[\"integrale\"] == 1.722325370775217, "
              "d[\"sigma_integrale\"] == 0.0049146928956665505 (1e-12 chacun) ET "
              "|integrale − (e−1)| ≤ 3·sigma_integrale == True — le π rejeté "
              "passe EN PREMIER (flux frais), l'intégrale arrive APRÈS 2·n_pi "
              "tirages : ses valeurs diffèrent de la leçon 2 isolée, mais la "
              "barre 3σ tient toujours.")
_msg_import = ("La variance annulée en chaîne : d[\"importance\"] == "
               "1.7182818284590449 à 1e-12 ET d[\"ecart_importance\"] ≤ 1e-12 "
               "(mesuré 2.220446049250313e-16) — le poids constant e−1 ne "
               "dépend PAS du flux : même après 3·10⁴ tirages, l'importance "
               "exacte reste à un ulp de e−1. Si ton écart dépasse 1e-12, tu "
               "as perdu les poids en route (⟨f⟩ sous g au lieu de ⟨f/g⟩).")
_msg_acc_tc = ("L'acceptation et T_c : d[\"acceptation\"] == 0.6321 à 1e-12 ET "
               "0.5 < acceptation < 0.75 == True ET d[\"tc\"] == "
               "2.269185314213022 à 1e-12 — la chaîne Metropolis (n_mcmc = "
               "20000 pas, δ = 2) accepte 63.21 %, et tc est CALCULÉE, pas "
               "tirée : elle ne dépend d'aucune graine.")
_msg_trans = ("La transition : d[\"mag_froide\"] == 0.859375 à 1e-12 ET "
              "mag_froide > 0.5 == True ET d[\"mag_chaude\"] == 0.0546875 ET "
              "mag_chaude < 0.2 == True ET mag_froide > mag_chaude — ferro à "
              "T = 2, para à T = 3 : le réseau tranche. Un couple (≈0, ≈0) "
              "trahit un pas_ising sans facteur de Boltzmann (voir "
              "MAGNETISATION) ; un couple (1, 1) trahit un ΔE jamais positif.")
_msg_g7 = ("Le miroir graine 7 : diagnostic(graine=7) — pi_rejet == 3.1364, "
           "acceptation == 0.63585, mag_froide == 0.9609375, mag_chaude == "
           "0.09375 (1e-12 chacun) ET mag_froide > 0.5 ET tc == tc(graine 42) "
           "AU BIT (INVARIANTE) ET pi_rejet != 3.1256 — le diagnostic change "
           "de chiffres mais pas de VERDICTS : c'est la signature d'un "
           "estimateur stochastique sain (reproductible à graine égale, "
           "honnête à graine différente).")
_msg_miroirs = ("Les miroirs paramètres : diagnostic(n_pi=1000) : erreur_pi == "
                "0.061592653589793045 ET PLUS GRANDE que le défaut (moins de "
                "tirages) ; diagnostic(n_sweeps=20) : mag_froide == 0.8671875 "
                "ET > 0.5 (l'ordre s'installe VITE sous T_c) ; "
                "diagnostic(l_ising=8) : mag_froide == 0.90625 ET mag_chaude == "
                "0.53125 ET mag_chaude > 0.2 — à petite taille les fluctuations "
                "finies BROUILLENT le verdict binaire : la transition est un "
                "phénomène de volume.")


try:
    d = diagnostic()
    cles = ["pi_rejet", "erreur_pi", "integrale", "sigma_integrale",
            "importance", "ecart_importance", "acceptation", "mag_froide",
            "mag_chaude", "tc"]
    struct_ok = (isinstance(d, dict) and sorted(d.keys()) == sorted(cles)
                 and all(d.get(c) is not None for c in cles))
    _chk("structure : EXACTEMENT les dix clés, toutes remplies", struct_ok,
         _msg_struct)

    o = _o_diagnostic()
    flux_ok = all(abs(float(d[c]) - float(o[c])) <= 1e-12 for c in cles)
    _chk("le flux partagé : d == ORACLE du harnais sur les dix valeurs "
         "(1e-12) — l'ordre de chaînage π → intégrale → importance → "
         "MCMC → Ising 2.0 puis 3.0 est respecté", flux_ok, _msg_flux)

    estim_ok = (abs(d["pi_rejet"] - _o_anc["pi_rejet"]) <= 1e-12
                and abs(d["erreur_pi"] - _o_anc["erreur_pi"]) <= 1e-12
                and abs(d["integrale"] - _o_anc["integrale"]) <= 1e-12
                and abs(d["sigma_integrale"] - _o_anc["sigma_integrale"]) <= 1e-12
                and (abs(d["integrale"] - (math.e - 1.0)) <= 3.0 * d["sigma_integrale"]) == True)
    _chk("les estimateurs : pi_rejet 3.1256, erreur_pi 0.015992653589793182, "
         "integrale 1.722325370775217 ± 0.0049146928956665505 dans 3σ",
         estim_ok, _msg_estim)

    _chk("la variance annulée en chaîne : importance == 1.7182818284590449, "
         "ecart_importance ≤ 1e-12",
         abs(d["importance"] - 1.7182818284590449) <= 1e-12
         and (d["ecart_importance"] <= 1e-12) == True, _msg_import)

    _chk("l'acceptation et T_c : acceptation == 0.6321, dans (0.5, 0.75), "
         "tc == 2.269185314213022",
         abs(d["acceptation"] - 0.6321) <= 1e-12
         and (0.5 < d["acceptation"] < 0.75) == True
         and abs(d["tc"] - 2.269185314213022) <= 1e-12, _msg_acc_tc)

    _chk("la transition : mag_froide == 0.859375 > 0.5, mag_chaude == "
         "0.0546875 < 0.2, mag_froide > mag_chaude",
         abs(d["mag_froide"] - 0.859375) <= 1e-12
         and (d["mag_froide"] > 0.5) == True
         and abs(d["mag_chaude"] - 0.0546875) <= 1e-12
         and (d["mag_chaude"] < 0.2) == True
         and (d["mag_froide"] > d["mag_chaude"]) == True, _msg_trans)

    d7 = diagnostic(graine=7)
    _chk("miroir graine 7 : pi_rejet 3.1364, acceptation 0.63585, "
         "mag_froide 0.9609375, mag_chaude 0.09375, tc INVARIANTE au bit",
         abs(d7["pi_rejet"] - 3.1364) <= 1e-12
         and abs(d7["acceptation"] - 0.63585) <= 1e-12
         and abs(d7["mag_froide"] - 0.9609375) <= 1e-12
         and abs(d7["mag_chaude"] - 0.09375) <= 1e-12
         and (d7["mag_froide"] > 0.5) == True
         and (d7["tc"] == d["tc"]) == True
         and (d7["pi_rejet"] != d["pi_rejet"]) == True, _msg_g7)

    d2 = diagnostic(n_pi=1000)
    d3 = diagnostic(n_sweeps=20)
    d4 = diagnostic(l_ising=8)
    _chk("miroirs paramètres : n_pi=1000 → erreur_pi 0.061592653589793045 "
         "(plus grande), n_sweeps=20 → mag_froide 0.8671875 (> 0.5), "
         "l_ising=8 → mag_froide 0.90625, mag_chaude 0.53125 (> 0.2 : "
         "verdict brouillé, documenté)",
         abs(d2["erreur_pi"] - 0.061592653589793045) <= 1e-12
         and (d2["erreur_pi"] > d["erreur_pi"]) == True
         and abs(d3["mag_froide"] - 0.8671875) <= 1e-12
         and (d3["mag_froide"] > 0.5) == True
         and abs(d4["mag_froide"] - 0.90625) <= 1e-12
         and abs(d4["mag_chaude"] - 0.53125) <= 1e-12
         and (d4["mag_chaude"] > 0.2) == True, _msg_miroirs)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
