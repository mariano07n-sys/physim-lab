# --- Suite de validation Ch.10/L5 « La barrière : transmission analytique et mesurée » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie `paquet_gaussien`, `norme`, `hamiltonien`, "
              "`evolution_spectrale` (leçons 1-3), puis définis `def "
              "transmission(E, V0, a)` et `def masse_droite(psi, dx, "
              "i_seuil)` : la suite ne peut pas s'exécuter.")
_msg_tunnel = ("La branche TUNNEL (E < V₀) : transmission(0.5, 2.5, 1.2) == "
               "0.020970088195902833 et transmission(0.2, 2.5, 1.2) == "
               "0.0068796407029376155 à 1e-12 près — 1/(1 + V₀²·sinh²(κa)/"
               "(4E(V₀−E))) avec κ = sqrt(2(V₀−E)) : l'onde décroît "
               "EXPONENTIELLEMENT dans la barrière mais T reste NON NUL "
               "(l'effet tunnel). Si ta branche tunnel décolle, vérifie κ "
               "et le facteur 4E(V₀−E) du dénominateur.")
_msg_dessus = ("La branche AU-DESSUS (E > V₀) : transmission(2.0, 2.5, 1.2) "
               "== 0.2192927164467453, transmission(2.0, 1.0, 1.0) == "
               "0.8912972171417729 et transmission(0.8, 1.0, 0.5) == "
               "0.8609347018445624 à 1e-12 près — la MÊME formule avec sin "
               "et κ = sqrt(2(E−V₀)) : réflexion PARTIELLE (T < 1), jamais "
               "traversée libre. Si tu as mis sinh POUR TOUT E > 0, tu as "
               "collé UNE SEULE BRANCHE sur les deux régimes : "
               "T(2.0, 1.0, 1.0) vaudrait 0.681170860140864 au lieu de "
               "0.8912972171417729 — il faut DEUX BRANCHEs distinctes, "
               "jamais une seule formule.")
_msg_zero = ("E ≤ 0 : transmission(0.0, 2.5, 1.2) et transmission(−0.5, 2.5, "
             "1.2) valent 0.0 EXACTEMENT — une énergie nulle ou négative ne "
             "traverse jamais, et la formule générale diviserait par "
             "4E(V₀−E) = 0 : la branche E ≤ 0 existe pour protéger.")
_msg_mesure = ("La transmission MESURÉE : sur le scénario du défi (N = 400, "
               "dx = 0.1, barrière [194, 206) de V₀ = 2.5, paquet x₀ = 8, "
               "σ₀ = 1.5, p₀ = 2, évolution spectrale t = 10), "
               "masse_droite(psi_fin, dx, 206) == 0.2864232581200776 à 1e-9 "
               "près — la masse passée au-delà du bord droit (seuil INCLUS : "
               "j ≥ i_seuil). Si ta mesure décolle, vérifie le seuil (206, "
               "pas 205), la propagation et la propagation des recopies.")
_msg_partage = ("Le partage de la masse : T_mesure + Σ_{j < 206}|ψ[j]|²·dx == "
                "1 à 1e-12 près (mesuré 0.9999999999999993) — TOUTE la masse "
                "est à gauche OU à droite du seuil : la mesure et le partage "
                "se contrôlent l'un l'autre.")
_msg_tbar = ("L'oracle spectral : T̄ = Σ w·T(0.5·p², V₀, a) sur le spectre du "
             "paquet initial (FFT : φ = fft(ψ₀), p = fftfreq(400, dx)·2π, "
             "w = |φ|² normalisé) == 0.2920297324995983 à 1e-9 près, "
             "|T_mesure − T̄| ≤ 0.02 (mesuré 0.0056) et T_mesure > "
             "T_analytique == 0.2192927164467453 — le T̄ du SPECTRE (0.292) "
             "encadre la mesure (0.286) : un paquet dispersé échantillonne "
             "tout son éventail d'énergies, pas seulement l'énergie centrale "
             "(c'est pour ça que T mesuré ≠ T(E_c)).")


def _transmission(E, V0, a):
    """Transmission de référence du harnais (les DEUX branches)."""
    if E <= 0.0:
        return 0.0
    if E < V0:
        kap = math.sqrt(2.0 * (V0 - E))
        return 1.0 / (1.0 + (V0 * V0) * math.sinh(kap * a) ** 2
                      / (4.0 * E * (V0 - E)))
    kap = math.sqrt(2.0 * (E - V0))
    return 1.0 / (1.0 + (V0 * V0) * math.sin(kap * a) ** 2
                  / (4.0 * E * (E - V0)))


try:
    _chk("branche tunnel : transmission(0.5, 2.5, 1.2) == 0.020970088195902833 "
         "et transmission(0.2, 2.5, 1.2) == 0.0068796407029376155",
         abs(transmission(0.5, 2.5, 1.2) - 0.020970088195902833) <= 1e-12
         and abs(transmission(0.2, 2.5, 1.2) - 0.0068796407029376155) <= 1e-12,
         _msg_tunnel)

    _chk("branche au-dessus : transmission(2.0, 2.5, 1.2) == 0.2192927164467453, "
         "transmission(2.0, 1.0, 1.0) == 0.8912972171417729, "
         "transmission(0.8, 1.0, 0.5) == 0.8609347018445624",
         abs(transmission(2.0, 2.5, 1.2) - 0.2192927164467453) <= 1e-12
         and abs(transmission(2.0, 1.0, 1.0) - 0.8912972171417729) <= 1e-12
         and abs(transmission(0.8, 1.0, 0.5) - 0.8609347018445624) <= 1e-12,
         _msg_dessus)

    _chk("E ≤ 0 → 0.0 exact : transmission(0.0, 2.5, 1.2) == 0.0 et "
         "transmission(−0.5, 2.5, 1.2) == 0.0",
         transmission(0.0, 2.5, 1.2) == 0.0
         and transmission(-0.5, 2.5, 1.2) == 0.0, _msg_zero)

    dx = 40.0 / 400
    Vb = np.zeros(400)
    Vb[194:206] = 2.5
    H = np.asarray(hamiltonien(Vb, dx), dtype=float)
    psi0 = np.asarray(paquet_gaussien(8.0, 1.5, 2.0, dx, 400), dtype=complex)
    psi_f = np.asarray(evolution_spectrale(H, psi0, 10.0), dtype=complex)
    T_mes = float(masse_droite(psi_f, dx, 206))
    _chk("transmission MESURÉE : masse_droite(psi_fin, dx, 206) == "
         "0.2864232581200776 à 1e-9 près (scénario N = 400, barrière "
         "[194, 206), t = 10)",
         T_mes > 0.0 and abs(T_mes - 0.2864232581200776) <= 1e-9, _msg_mesure)

    gauche = float(np.sum(np.abs(psi_f[:206]) ** 2) * dx)
    _chk("partage de la masse : T_mesure + masse_gauche == 1 à 1e-12 près "
         "(mesuré 0.9999999999999993)",
         abs(T_mes + gauche - 1.0) <= 1e-12, _msg_partage)

    phi = np.fft.fft(psi0)
    pp = np.fft.fftfreq(400, d=dx) * 2.0 * math.pi
    w = np.abs(phi) ** 2
    w = w / np.sum(w)
    tbar = float(np.sum(w * np.array([_transmission(0.5 * p * p, 2.5, 1.2)
                                      for p in pp])))
    _chk("oracle spectral : T̄ == 0.2920297324995983 à 1e-9 près, "
         "|T_mesure − T̄| ≤ 0.02 (mesuré 0.0056) et T_mesure > T_analytique "
         "== 0.2192927164467453",
         abs(tbar - 0.2920297324995983) <= 1e-9 and abs(T_mes - tbar) <= 0.02
         and T_mes > transmission(2.0, 2.5, 1.2), _msg_tbar)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
