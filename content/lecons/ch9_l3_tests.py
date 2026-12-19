# --- Suite de validation Ch.9/L3 « Le facteur d'amplification : von Neumann rend la frontière analytique » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie `mode_sin` (leçon 1) et `pas_diffusion` (leçon 2), puis "
              "définis `def facteur_amplification(r, beta)` et "
              "`def croissance_mode(k, r, n, N)` : la suite ne peut pas "
              "s'exécuter.")
_msg_rep = ("Les repères au bit : G(0.25, π) = 0.0 PILE, G(0.5, π) = −1.0, "
            "G(0.5, 0) = 1.0, G(0.45, π/3) = 0.55, G(0.51, π) = −1.04 — une "
            "seule formule, G = 1 − 4r·sin²(β/2). Si ton G(0.25, π) vaut 0.5 "
            "au lieu de 0, tu as oublié le facteur 4 dans ton FACTEUR "
            "D'AMPLIFICATION : sin²(β/2) = (1 − cos β)/2, donc "
            "4r·sin²(β/2) = 2r·(1 − cos β) — le « 4 » fait TOUTE la "
            "frontière.")
_msg_cos = ("À r = 1/2 exactement, G(0.5, β) = cos β (identité mesurée à "
            "1.61e-16 sur cinq β) : le schéma ne grossit plus RIEN, il tourne "
            "les phases — le mode oscille d'un pas à l'autre sans jamais "
            "grandir. Si ton écart décolle, ta formule a un facteur faux (le "
            "4) ou ton β/2 est devenu β.")
_msg_front = ("La frontière SE LIT sur |G| : max_k |G(r, π·k/49)| vaut "
              "0.9981508534753027 à r = 0.45 (< 1), 0.9979453927503363 à r = "
              "0.5 (< 1, marginal) et 1.037904300605343 à r = 0.51 (> 1 : "
              "EXPLOSE, pire mode k = 48). |G| ≤ 1 pour tout β ⟺ r ≤ 1/2 — la "
              "bisection du Ch. 3 devenait un théorème.")
_msg_crois = ("La prédiction se vérifie AUX BITS : croissance_mode(48, 0.45, "
              "60, 48) = 1.3338252750273491e-06 contre |G|^60 = "
              "1.3338252749897284e-06 (écart mesuré 3.8e-17) et "
              "croissance_mode(48, 0.51, 50, 48) = 6.424888183213657 contre "
              "|G|^50 = 6.424888183213628 (écart 2.8e-14). La mesure EST la "
              "théorie — si elles divergent, ta croissance ne fait pas n pas "
              "de pas_diffusion sur mode_sin, ou ton max n'est pas normalisé.")
_msg_marg = ("Marginal r = 1/2 : croissance_mode(48, 0.5, 200, 48) = "
             "0.6627587905555776 == |−0.9979453927503363|^200 à 1e-15 près — "
             "à la frontière exacte, RIEN n'explose jamais : le pire mode "
             "tourne et décroît d'un cheveu (sin²(β/2) < 1 pour un mode fini). "
             "La frontière r = 1/2 est une vraie frontière d'égalité.")
_msg_pont = ("Le pont Ch. 3 se referme : la frontière DISCRÈTE exacte est "
             "r* = 1/(2·sin²(β_pire/2)) — à J = 41, β_pire = 41π/42, "
             "r* = 0.5007000294168192 ≈ 0.5007, exactement ce que la "
             "bisection avait trouvé sans le nommer. Vérifie-le : "
             "G(0.5007, 41π/42) = −0.9999998824972338 (à peine dedans) contre "
             "cos(41π/42) = −0.9972037971811801 à r = 1/2 pile — le pire mode "
             "discret a sin²(β/2) < 1, donc la vraie frontière est légèrement "
             "AU-DESSUS de 1/2.")


def _mode_sin(k, N):
    i = np.arange(N + 2)
    return np.sin(np.pi * k * i / (N + 1.0))


def _pas_diffusion(u, r):
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s


try:
    vals = [(0.25, math.pi, 0.0), (0.5, math.pi, -1.0),
            (0.5, 0.0, 1.0), (0.45, math.pi / 3.0, 0.55),
            (0.51, math.pi, -1.04)]
    rep_ok = True
    for rv, bv, va in vals:
        gv = float(facteur_amplification(rv, bv))
        tol = 1e-15 if va in (0.0, -1.0, 1.0) else 1e-12
        rep_ok = rep_ok and abs(gv - va) <= tol
    _chk("repères au bit : G(0.25, π) = 0.0, G(0.5, π) = −1.0, G(0.5, 0) = 1.0, "
         "G(0.45, π/3) = 0.55, G(0.51, π) = −1.04", rep_ok, _msg_rep)

    cos_ok = True
    for bv in (math.pi / 3.0, math.pi / 2.0, 2.0 * math.pi / 3.0,
               math.pi * 46.0 / 47.0, math.pi * 48.0 / 49.0):
        gv = float(facteur_amplification(0.5, bv))
        cos_ok = cos_ok and abs(gv - math.cos(bv)) <= 1e-12
    _chk("identité cos β : |G(0.5, β) − cos β| ≤ 1e-12 sur 5 β (mesuré "
         "1.6081226496766364e-16)", cos_ok, _msg_cos)

    front_ok = True
    for rv, attendu, cote in ((0.45, 0.9981508534753027, "dedans"),
                              (0.5, 0.9979453927503363, "dedans"),
                              (0.51, 1.037904300605343, "dehors")):
        gmax = max(abs(float(facteur_amplification(rv, math.pi * k / 49.0)))
                   for k in range(1, 49))
        if cote == "dedans":
            front_ok = front_ok and gmax <= 1.0 \
                and abs(gmax - attendu) <= 1e-9
        else:
            front_ok = front_ok and gmax > 1.0 \
                and abs(gmax - attendu) <= 1e-9
    _chk("frontière : max_k|G| = 0.9981508534753027 (r=0.45), "
         "0.9979453927503363 (r=0.5), 1.037904300605343 (r=0.51, EXPLOSE)",
         front_ok, _msg_front)

    b48 = math.pi * 48.0 / 49.0
    m45 = float(croissance_mode(48, 0.45, 60, 48))
    m51 = float(croissance_mode(48, 0.51, 50, 48))
    g45 = abs(float(facteur_amplification(0.45, b48))) ** 60
    g51 = abs(float(facteur_amplification(0.51, b48))) ** 50
    _chk("croissance == |G|ⁿ : 1.3338252750273491e-06 vs 1.3338252749897284e-06 "
         "(r=0.45, 60 pas) et 6.424888183213657 vs 6.424888183213628 "
         "(r=0.51, 50 pas)",
         abs(m45 - g45) <= 1e-9 and abs(m51 - g51) <= 1e-9, _msg_crois)

    m50 = float(croissance_mode(48, 0.5, 200, 48))
    _chk("marginal r = 1/2 : croissance_mode(48, 0.5, 200, 48) == "
         "0.6627587905555776 à 1e-9 près (== |−0.9979453927503363|^200)",
         abs(m50 - 0.6627587905555776) <= 1e-9, _msg_marg)

    rstar = 1.0 / (2.0 * math.sin(math.pi * 41.0 / 84.0) ** 2)
    pont_ok = abs(rstar - 0.5007000294168192) <= 1e-12 \
        and float(facteur_amplification(0.5007, math.pi * 41.0 / 42.0)) > -1.0 \
        and float(facteur_amplification(0.51, math.pi * 41.0 / 42.0)) < -1.0
    _chk("pont Ch. 3 : r*_discret(J=41) == 0.5007000294168192, "
         "G(0.5007, 41π/42) = −0.9999998824972338 (> −1) contre "
         "G(0.51, 41π/42) < −1", pont_ok, _msg_pont)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
