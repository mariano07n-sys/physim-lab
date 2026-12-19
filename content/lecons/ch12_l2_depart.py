import math
import numpy as np


def fabrique_generator(graine):
    """À RECOPIER depuis la leçon 1 (inchangé) : np.random.default_rng(graine)."""
    ...


def integrale_mc(f, rng, n):
    """Intégrer f par la MOYENNE : tirer n uniformes u dans [0, 1),
    moyenner f(u) — Î = ⟨f(u)⟩ — et rapporter la barre d'erreur
    σ̂ = std(f(u), ddof=1)/√n (l'écart-type ÉCHANTILLONNEL : ddof=1
    divise par n−1 ; sans lui la barre est un poil optimiste).
    Ancres (graine 42, f = eˣ, n = 10000) : Î = 1.7132106910860385,
    σ̂ = 0.004907875442449364, |Î − (e−1)| ≤ 3σ̂.
    (Résultat attendu : le couple (Î, σ̂) — deux floats.)
    """
    # TODO : v = f(rng.random(n))
    #        return (v.mean(), v.std(ddof=1) / math.sqrt(n))
    ...


def trapezes(f, a, b, N):
    """Le trapèze composite (Ch. 3) : x = np.linspace(a, b, N+1), chaque
    intervalle pèse h = (b−a)/N, les DEUX BOUTS pèsent moitié :
    sum(f(x))·h − (f(a)+f(b))·h/2 — le np.sum compte f(a) et f(b)
    entiers, on retire la moitié de chacun.
    Ancre (eˣ, N = 100) : 1.7182961474504177, erreur 1.431899137260828e-05
    — 350 fois MIEUX que Monte Carlo à n = 10000 : le trapèze gagne en 1D.
    (Résultat attendu : un float.)
    """
    # TODO : x = np.linspace(a, b, N + 1)
    #        return float(np.sum(f(x)) * (b-a)/N - (f(a)+f(b)) * (b-a)/(2.0*N))
    ...


def sigma_theorique_ex():
    """La barre SANS tirer un seul échantillon : la variance de f = eˣ sur
    [0, 1] est ∫f² − (∫f)² = (e²−1)/2 − (e−1)², d'où
    σ_th = √((e²−1)/2 − (e−1)²) = 0.4919711449391777 — l'erreur attendue
    tombe comme σ_th/√n (3σ/√1000 = 0.046672480832658646,
    3σ/√100000 = 0.004667248083265864 : ratio pile 10).
    (Résultat attendu : un float.)
    """
    # TODO : return math.sqrt((math.e ** 2 - 1.0) / 2.0 - (math.e - 1.0) ** 2)
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
I, s = integrale_mc(np.exp, fabrique_generator(42), 10000)
print("eˣ n=10000 : Î =", I, "±", s,
      "   (attendu : 1.7132106910860385 ± 0.004907875442449364, "
      "|Î − (e−1)| ≤ 3σ̂)")
Ipi, spi = integrale_mc(lambda u: 4.0 / (1.0 + u * u),
                        fabrique_generator(42), 10000)
print("4/(1+x²) n=10000 : Î =", Ipi, "±", spi,
      "   (attendu : 3.148254239582745 ± 0.006418473879844455 — π à 0.007)")
print("σ_th(eˣ) :", sigma_theorique_ex(),
      "   (attendu : 0.4919711449391777 — la barre SANS tirer)")
T = trapezes(np.exp, 0.0, 1.0, 100)
print("trapèzes N=100 :", T, " erreur =", abs(T - (math.e - 1.0)),
      "   (attendu : 1.7182961474504177, erreur 1.431899137260828e-05 — "
      "le trapèze GAGNE en 1D)")
sth = sigma_theorique_ex()
print("3σ_th/√1000 =", 3.0 * sth / math.sqrt(1000.0),
      " 3σ_th/√100000 =", 3.0 * sth / math.sqrt(100000.0),
      "ratio =", (3.0 * sth / math.sqrt(1000.0))
      / (3.0 * sth / math.sqrt(100000.0)),
      "   (attendu : ratio 10.0 — gagner un chiffre coûte ×100 de tirages)")
u = fabrique_generator(42).random((10000, 100))
fd = np.exp(u).mean(axis=1)
print("dimension 100 : Î =", float(fd.mean()), "σ̂_d =",
      float(fd.std(ddof=1) / math.sqrt(10000)),
      "   (attendu : 1.7183116599628316 ± 0.0004899431095507914 — "
      "10^100 cases impossibles, l'erreur du MC ne dépend PAS de la "
      "dimension)")
