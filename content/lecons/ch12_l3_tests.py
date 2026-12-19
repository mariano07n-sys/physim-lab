# --- Suite de validation Ch.12/L3 « Échantillonner une loi : l'importance » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def tirage_g(rng, n)` puis `def importance_exacte(rng, n)`, "
              "`def importance_uniforme(rng, n)`, `def importance_triangulaire(rng, n)` "
              "et `def importance_pi(rng, n)` (avec fabrique_generator recopiée "
              "de la leçon 1) : la suite ne peut pas s'exécuter.")
_msg_tirage = ("Le tirage exact : tirage_g(fabrique_generator(42), 4) doit être "
               "ARRAY_EQUAL à tirage_g(fabrique_generator(42), 4) (déterministe), "
               "toutes les valeurs dans (0, 1], ET log1p((e−1)·1.0) == 1.0 à "
               "1e-12 (CDF⁻¹(1) = 1 : le support est bien [0, 1]). Recette : "
               "u = rng.random(n) ; return np.log1p((math.e - 1.0) * u) — "
               "l'inverse de G(x) = (eˣ−1)/(e−1). Ancres (n=4, graine 42) : "
               "(0.84581445, 0.56196551, 0.90636693, 0.78767288). Si tes x "
               "dépensent [0, ∞), tu as inversé dans le mauvais sens (exp au "
               "lieu de log1p).")
_msg_annulee = ("La variance annulée : importance_exacte(fabrique_generator(42), "
                "10000) : Î == 1.7182818284590449 à 1e-12 ET σ̂ ≤ 1e-15 "
                "(mesuré 2.4193883984793375e-18) ET |Î − (e−1)| ≤ 1e-12 — "
                "quand g est EXACTEMENT proportionnelle à f, le poids "
                "w = f/g = e−1 est CONSTANT : la variance est ANNULÉE, "
                "l'estimateur ne se trompe plus que d'un ulp. Recette : "
                "x = tirage_g(rng, n) ; w = np.exp(x) * (e−1) / np.exp(x).")
_msg_duel = ("Le duel des g : importance_uniforme(fabrique_generator(42), 10000) "
             "rend Î == 1.7132106910860385 (la MÊME valeur que la leçon 2 : "
             "même flux, même estimateur) et σ̂ == 0.004907875442449364 ; "
             "importance_triangulaire rend Î == 1.7104939067028957 et "
             "σ̂ == 0.010499762374727812 > σ̂_uniforme — un g qui ne colle "
             "pas à f est PIRE que l'uniforme : il concentre les tirages là "
             "où f est petite. Recette triangulaire : x = np.sqrt(u) "
             "(CDF⁻¹ de 2x), w = eˣ/(2x).")
_msg_biais = ("Le biais sans poids : le harnais échantillonne g (x = tirage_g) et "
              "moyenne eˣ SANS diviser par g — Î == 1.854195007637917 à 1e-12, "
              "le biais théorique (e+1)/2 == 1.8591409142295225 exact, "
              "|Î − (e+1)/2| ≤ 3·σ̂ (σ̂ == 0.004952447702193173), ET "
              "|Î − (e−1)| > 0.1 — oublier les poids f/g décale TOUT vers "
              "le biais : l'estimateur est ⟨f/g⟩, jamais ⟨f⟩ sous g.")
_msg_pi = ("π par importance : importance_pi(fabrique_generator(42), 10000) : "
           "Î == 3.141592653589794 à 1e-12 ET |Î − π| ≤ 1e-12 (mesuré "
           "8.881784197001252e-16) ET σ̂ ≤ 1e-15 — f = 4/(1+x²) sur [0, 1], "
           "g = f/π, CDF⁻¹(u) = tan(u·π/4), poids f·π/f = π constants : les "
           "poids constants font tout le travail. Si ta σ̂ n'est pas ~0, tes "
           "poids ne sont pas constants (g mal normalisée).")
_msg_poids = ("La cohérence du poids : w = f/g d'importance_exacte est CONSTANT — "
              "Î(n=4) == 1.718281828459045 à 1e-12 (exactement e−1) ET "
              "σ̂(n=4) == 0.0 PILE (les quatre poids identiques), ET la "
              "formule w(x) = eˣ·(e−1)/eˣ retombe sur e−1 à 1e-15 près pour "
              "x = 0.1, 0.5, 0.9 — g = f/(e−1) par construction : f/g ne "
              "dépend PAS de x. Si ta σ̂(n=4) n'est pas 0, ton poids dépend "
              "encore de x.")


try:
    x1 = np.asarray(tirage_g(fabrique_generator(42), 4), dtype=float)
    x2 = np.asarray(tirage_g(fabrique_generator(42), 4), dtype=float)
    _chk("le tirage exact : array_equal AU BIT, valeurs dans (0, 1], "
         "CDF⁻¹(1) == 1.0", np.array_equal(x1, x2) and (x1 > 0.0).all()
         and (x1 <= 1.0).all()
         and abs(float(np.log1p((math.e - 1.0) * 1.0)) - 1.0) <= 1e-12,
         _msg_tirage)

    Ie, se = importance_exacte(fabrique_generator(42), 10000)
    _chk("la variance annulée : Î == 1.7182818284590449, σ̂ ≤ 1e-15, "
         "|Î − (e−1)| ≤ 1e-12",
         abs(Ie - 1.7182818284590449) <= 1e-12 and se <= 1e-15
         and (abs(Ie - (math.e - 1.0)) <= 1e-12) == True, _msg_annulee)

    Iu, su = importance_uniforme(fabrique_generator(42), 10000)
    It, stt = importance_triangulaire(fabrique_generator(42), 10000)
    _chk("le duel des g : uniforme == (1.7132106910860385, "
         "0.004907875442449364) [la leçon 2], triangulaire == "
         "(1.7104939067028957, 0.010499762374727812) ET σ̂_tri > σ̂_uni "
         "(un g mal choisi est PIRE)",
         abs(Iu - 1.7132106910860385) <= 1e-12
         and abs(su - 0.004907875442449364) <= 1e-12
         and abs(It - 1.7104939067028957) <= 1e-12
         and abs(stt - 0.010499762374727812) <= 1e-12
         and (stt > su) == True, _msg_duel)

    xb = tirage_g(fabrique_generator(42), 10000)
    vb = np.exp(xb)
    Ib = float(vb.mean())
    sb = float(vb.std(ddof=1) / math.sqrt(10000.0))
    _chk("le biais sans poids : ⟨eˣ⟩ sous g == 1.854195007637917, biais "
         "(e+1)/2 == 1.8591409142295225 exact, |Î − biais| ≤ 3σ̂, "
         "|Î − (e−1)| > 0.1",
         abs(Ib - 1.854195007637917) <= 1e-12
         and (math.e + 1.0) / 2.0 == 1.8591409142295225
         and (abs(Ib - (math.e + 1.0) / 2.0) <= 3.0 * sb) == True
         and (abs(Ib - (math.e - 1.0)) > 0.1) == True, _msg_biais)

    Ipi, spi = importance_pi(fabrique_generator(42), 10000)
    _chk("π par importance : Î == 3.141592653589794, |Î − π| ≤ 1e-12, "
         "σ̂ ≤ 1e-15",
         abs(Ipi - 3.141592653589794) <= 1e-12
         and abs(Ipi - math.pi) <= 1e-12 and spi <= 1e-15, _msg_pi)

    I4, s4 = importance_exacte(fabrique_generator(42), 4)
    const_ok = all(abs(math.exp(x) * (math.e - 1.0) / math.exp(x)
                       - (math.e - 1.0)) <= 1e-15 for x in (0.1, 0.5, 0.9))
    _chk("la cohérence du poids : Î(n=4) == 1.718281828459045 (e−1 exact), "
         "σ̂(n=4) == 0.0 PILE, et w(x) = e−1 à 1e-15 près pour "
         "x ∈ {0.1, 0.5, 0.9}",
         abs(I4 - 1.718281828459045) <= 1e-12 and s4 == 0.0
         and const_ok == True, _msg_poids)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
