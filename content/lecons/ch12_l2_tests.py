# --- Suite de validation Ch.12/L2 « Intégrer par la moyenne : ⟨f⟩ ± σ/√N » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def integrale_mc(f, rng, n)` puis `def trapezes(f, a, b, N)` "
              "et `def sigma_theorique_ex()` (avec fabrique_generator recopiée "
              "de la leçon 1) : la suite ne peut pas s'exécuter.")
_msg_ex = ("eˣ dans sa barre : integrale_mc(np.exp, fabrique_generator(42), 10000) "
           "rend (Î, σ̂) == (1.7132106910860385, 0.004907875442449364) à 1e-12, "
           "ET |Î − (e−1)| ≤ 3·σ̂ == True — l'estimateur tient dans SA "
           "propre barre d'erreur. Recette : v = f(rng.random(n)) ; "
           "σ̂ = v.std(ddof=1) / √n — le ddof=1 est l'écart-type "
           "ÉCHANTILLONNEL (divise par n−1). Si ta σ̂ est trop petite, tu as "
           "oublié le ddof=1 ; si Î diffère, tu n'as pas tiré via rng.")
_msg_sth = ("La variance théorique : sigma_theorique_ex() == 0.4919711449391777 "
            "à 1e-12 ET (e−1) == 1.718281828459045 AU BIT — "
            "σ_th = √((e²−1)/2 − (e−1)²) donne la barre SANS tirer un seul "
            "échantillon : ∫f² = (e²−1)/2 et (∫f)² = (e−1)². Si ta valeur "
            "diffère, vérifie les DEUX morceaux (e**2 − 1.0)/2.0 et "
            "(e − 1.0)**2.")
_msg_pi = ("π par la moyenne : integrale_mc(lambda u: 4.0/(1.0+u*u), "
           "fabrique_generator(42), 10000) : Î == 3.148254239582745 à 1e-12, "
           "σ̂ == 0.006418473879844455, ET |Î − π| ≤ 3·σ̂ == True, ET "
           "π < Î (Î est au-DESSUS de π : Î − π = +0.006661585992951746, "
           "dans la bande) — l'intégrale de π approchée à 0.007. Même "
           "estimateur, autre f : si Î diffère, tu n'as pas tiré u uniforme "
           "via rng.random.")
_msg_duel = ("Le duel 1D : trapezes(np.exp, 0.0, 1.0, 100) == 1.7182961474504177 "
             "à 1e-12, son erreur == 1.431899137260828e-05 à 1e-9, ET "
             "erreur_trapèzes < erreur_MC(n=10000) = 0.005071137373006573 — "
             "en dimension 1 le trapèze GAGNE (350 fois mieux), dis-le "
             "honnêtement. Recette : x = np.linspace(a, b, N+1) ; les bouts "
             "pèsent moitié : sum(f(x))·(b−a)/N − (f(a)+f(b))·(b−a)/(2N). "
             "Si ton erreur n'est pas la bonne, tu as oublié la moitié des "
             "bouts (ou compté N+1 au lieu de N intervalles).")
_msg_loi = ("La loi 1/√n : Î(1e3) == 1.714787207444268 ET Î(1e5) == "
            "1.7192487216020627 (à 1e-12), ET 3·σ_th/√1000 == "
            "0.046672480832658646 ET 3·σ_th/√100000 == 0.004667248083265864, "
            "ET le ratio == 10.0 EXACTEMENT — l'erreur tombe comme 1/√n : "
            "gagner UN chiffre d'erreur coûte ×100 de tirages. Si ton ratio "
            "n'est pas 10, tu divises par n au lieu de √n (ou σ par √n−1).")
_msg_dim = ("La dimension 100 : u = fabrique_generator(42).random((10000, 100)) ; "
            "fd = np.exp(u).mean(axis=1) ; Î_d == 1.7183116599628316 à 1e-12, "
            "σ̂_d = fd.std(ddof=1)/√10000 == 0.0004899431095507914, ET "
            "|Î_d − (e−1)| ≤ 3·σ̂_d == True, ET 10**100 > 10**4 == True — "
            "quadriller 10^100 cases est impossible, 10⁶ tirages suffisent : "
            "l'erreur du Monte Carlo NE DÉPEND PAS de la dimension (chaque "
            "« échantillon » moyenne f sur d tirages : σ/√d par échantillon).")


try:
    I, s = integrale_mc(np.exp, fabrique_generator(42), 10000)
    _chk("eˣ n=1e4 dans sa barre : Î == 1.7132106910860385, σ̂ == "
         "0.004907875442449364, |Î − (e−1)| ≤ 3σ̂",
         abs(I - 1.7132106910860385) <= 1e-12
         and abs(s - 0.004907875442449364) <= 1e-12
         and (abs(I - (math.e - 1.0)) <= 3.0 * s) == True, _msg_ex)

    sth = sigma_theorique_ex()
    _chk("la variance théorique : sigma_theorique_ex() == 0.4919711449391777 "
         "et (e−1) == 1.718281828459045 au bit",
         abs(sth - 0.4919711449391777) <= 1e-12
         and (math.e - 1.0) == 1.718281828459045, _msg_sth)

    Ipi, spi = integrale_mc(lambda u: 4.0 / (1.0 + u * u),
                            fabrique_generator(42), 10000)
    _chk("π par la moyenne : Î == 3.148254239582745, σ̂ == "
         "0.006418473879844455, |Î − π| ≤ 3σ̂, π < Î",
         abs(Ipi - 3.148254239582745) <= 1e-12
         and abs(spi - 0.006418473879844455) <= 1e-12
         and (abs(Ipi - math.pi) <= 3.0 * spi) == True
         and (math.pi < Ipi) == True, _msg_pi)

    T = trapezes(np.exp, 0.0, 1.0, 100)
    err_T = abs(T - (math.e - 1.0))
    err_MC = abs(1.7132106910860385 - (math.e - 1.0))
    _chk("le duel 1D : trapèzes == 1.7182961474504177, erreur == "
         "1.431899137260828e-05, ET erreur_trapèzes < erreur_MC (le "
         "trapèze gagne en dimension 1)",
         abs(T - 1.7182961474504177) <= 1e-12
         and abs(err_T - 1.431899137260828e-05) <= 1e-9
         and (err_T < err_MC) == True, _msg_duel)

    I3, _ = integrale_mc(np.exp, fabrique_generator(42), 1000)
    I5, _ = integrale_mc(np.exp, fabrique_generator(42), 100000)
    b3 = 3.0 * sth / math.sqrt(1000.0)
    b5 = 3.0 * sth / math.sqrt(100000.0)
    _chk("la loi 1/√n : Î(1e3) == 1.714787207444268, Î(1e5) == "
         "1.7192487216020627, 3σ/√1e3 == 0.046672480832658646, "
         "3σ/√1e5 == 0.004667248083265864, ratio == 10.0",
         abs(I3 - 1.714787207444268) <= 1e-12
         and abs(I5 - 1.7192487216020627) <= 1e-12
         and abs(b3 - 0.046672480832658646) <= 1e-12
         and abs(b5 - 0.004667248083265864) <= 1e-12
         and b3 / b5 == 10.0, _msg_loi)

    u = fabrique_generator(42).random((10000, 100))
    fd = np.exp(u).mean(axis=1)
    Id = float(fd.mean())
    sd = float(fd.std(ddof=1) / math.sqrt(10000.0))
    _chk("la dimension 100 : Î_d == 1.7183116599628316, σ̂_d == "
         "0.0004899431095507914, |Î_d − (e−1)| ≤ 3σ̂_d, 10**100 > 10**4",
         abs(Id - 1.7183116599628316) <= 1e-12
         and abs(sd - 0.0004899431095507914) <= 1e-12
         and (abs(Id - (math.e - 1.0)) <= 3.0 * sd) == True
         and (10 ** 100 > 10 ** 4) == True, _msg_dim)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
