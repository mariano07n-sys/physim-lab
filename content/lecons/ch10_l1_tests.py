# --- Suite de validation Ch.10/L1 « La fonction d'onde sur une grille » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def paquet_gaussien(x0, sigma0, p0, dx, N)` puis "
              "`def norme(psi, dx)` : la suite ne peut pas s'exécuter.")
_msg_bords = ("Les bords : paquet_gaussien(4.0, 0.8, 1.0, 0.2, 100) doit "
              "renvoyer 100 valeurs dont psi[0] et psi[-1] valent 0.0 "
              "EXACTEMENT — les bords sont CLIPPÉS (psi[0] = psi[-1] = 0.0), "
              "jamais recalculés : la queue gaussienne y vaut "
              "exp(−x₀²/2σ₀²) ≈ 3.7e-06 d'amplitude (2.78e-12 de masse "
              "mesurée — rien de physique n'est perdu). Si tes bords ne sont "
              "pas nuls pile, tu as oublié le clipping, et l'évolution "
              "croira que la particule PEUT être au mur.")
_msg_norme = ("La norme : norme(psi, dx) = sqrt(Σ|ψ|²·dx) doit valoir 1 à "
              "1e-12 près sur N = 100 (mesuré 0.9999999999999999), N = 300 "
              "(mesuré 1.0) et N = 77 (grille arbitraire, dx = 20/77 : "
              "mesuré 1.0) — la normalisation marche sur TOUTE grille. Si ta "
              "norme vaut sqrt(dx) ou 1/sqrt(dx), tu as normalisé en norme "
              "EUCLIDIENNE (np.linalg.norm) au lieu de la norme PHYSIQUE.")
_msg_pic = ("Le pic : max|ψ| == 0.8397838885309666 à 1e-12 près, placé à "
            "l'index 20 (x = 4.0 = x₀) pour N = 100, et 0.8397838885305549 "
            "à l'index 60 pour N = 300 — le pic ne bouge PAS avec la "
            "résolution. Si ton max est ailleurs, ta grille x = i·dx est "
            "décalée (ou ta gaussienne n'est pas centrée sur x₀).")
_msg_phase = ("La phase : arg(ψ à l'index 20) == −2.2831853071795867 à 1e-12 "
              "près (N = 100 ET N = 300), soit p₀·x₀ = 4.0 rad ramené dans "
              "(−π, π] (np.angle le fait tout seul). Si ton arg vaut +4.0, "
              "tu as oublié le module 2π ; s'il vaut 0, ta modulation "
              "exp(i·p₀·x) a disparu.")
_msg_forme = ("La forme : |ψ(x₀±1)|/|ψ(x₀)| == exp(−1/(2σ₀²)) = "
              "0.4578333617716143 à 1e-12 près, à GAUCHE (index 15) ET à "
              "DROITE (index 25) — la normalisation est une constante "
              "globale, elle ne déforme rien. Si tes deux rapports diffèrent "
              "ou s'écartent de exp(−1/(2σ₀²)), ta gaussienne n'est pas "
              "exp(−(x−x₀)²/(2σ₀²)) — vérifie le 2 du dénominateur.")
_msg_main = ("La norme à la main : un delta normalisé (psi[10] = 1/sqrt(dx), "
             "le reste 0) rend 1.0 à 1e-12 près (mesuré 1.0), et "
             "norme(np.ones(100), 0.2) == sqrt(20) == 4.47213595499958 à "
             "1e-12 près — la définition Σ|ψ|²·dx est bien CELLE-LÀ : "
             "carré, somme, fois dx, racine.")


try:
    psi = np.asarray(paquet_gaussien(4.0, 0.8, 1.0, 0.2, 100), dtype=complex)
    _chk("bords nuls au bit : paquet_gaussien(4.0, 0.8, 1.0, 0.2, 100) a "
         "longueur 100 et psi[0] == psi[-1] == 0 EXACTEMENT (clipping)",
         psi.shape == (100,) and bool(psi[0] == 0.0) and bool(psi[-1] == 0.0),
         _msg_bords)

    nrm_ok = True
    for nn, dxx in ((100, 0.2), (300, 20.0 / 300.0), (77, 20.0 / 77.0)):
        p = np.asarray(paquet_gaussien(4.0, 0.8, 1.0, dxx, nn), dtype=complex)
        nrm_ok = nrm_ok and abs(norme(p, dxx) - 1.0) <= 1e-12
    _chk("norme unitaire : |norme − 1| ≤ 1e-12 sur N = 100, 300 ET 77 "
         "(mesuré 0.9999999999999999 / 1.0 / 1.0)", nrm_ok, _msg_norme)

    p300 = np.asarray(paquet_gaussien(4.0, 0.8, 1.0, 20.0 / 300.0, 300),
                      dtype=complex)
    pic_ok = abs(float(np.abs(psi).max()) - 0.8397838885309666) <= 1e-12 \
        and int(np.argmax(np.abs(psi))) == 20 \
        and abs(float(np.abs(p300).max()) - 0.8397838885305549) <= 1e-12 \
        and int(np.argmax(np.abs(p300))) == 60
    _chk("le pic : max|ψ| == 0.8397838885309666 à l'index 20 (N = 100) et "
         "0.8397838885305549 à l'index 60 (N = 300)", pic_ok, _msg_pic)

    ph_ok = abs(float(np.angle(psi[20])) - (-2.2831853071795867)) <= 1e-12 \
        and abs(float(np.angle(p300[60])) - (-2.2831853071795867)) <= 1e-12
    _chk("la phase : arg(ψ au pic) == −2.2831853071795867 (= p₀·x₀ = 4.0 rad "
         "mod 2π) pour N = 100 ET N = 300", ph_ok, _msg_phase)

    forme_ok = abs(float(abs(psi[15]) / abs(psi[20])) - 0.4578333617716143) \
        <= 1e-12 \
        and abs(float(abs(psi[25]) / abs(psi[20])) - 0.4578333617716143) \
        <= 1e-12
    _chk("la forme gaussienne : |ψ(x₀±1)|/|ψ(x₀)| == exp(−1/(2σ₀²)) = "
         "0.4578333617716143 des DEUX côtés (indices 15 et 25)",
         forme_ok, _msg_forme)

    delta = np.zeros(100, dtype=complex)
    delta[10] = 1.0 / np.sqrt(0.2)
    main_ok = abs(norme(delta, 0.2) - 1.0) <= 1e-12 \
        and abs(norme(np.ones(100), 0.2) - 4.47213595499958) <= 1e-12
    _chk("norme à la main : delta normalisé → 1.0, ones(100) à dx = 0.2 → "
         "sqrt(20) = 4.47213595499958", main_ok, _msg_main)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
