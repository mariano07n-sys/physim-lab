# --- Suite de validation Ch.9/L1 « Les modes d'une grille : sinusoïdes qui s'annulent aux bords » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def mode_sin(k, N)` puis `def d2_centre(u, dx)` : la suite "
              "ne peut pas s'exécuter.")
_msg_forme = ("La forme du mode : mode_sin(k, N) doit renvoyer N+2 valeurs (N "
              "intérieures PLUS les deux bords), avec les DEUX bords nuls "
              "(mesuré ≤ 3.7e-16) : sin(0) = 0 et sin(k·π) = 0 les annulent "
              "tout seuls. Si ta longueur est N ou N+1, tu as oublié un bord — "
              "et le d² de la grille n'aura plus les bons modes propres.")
_msg_valeurs = ("Les valeurs du mode 1 sur N = 8 : sin(k·π·i/(N+1)) pour "
                "i = 0..9 — repères mesurés [1] = 0.3420201433256687, "
                "[2] = 0.6427876096865393, [4] = [5] = 0.984807753012208 "
                "(la bosse est SYMÉTRIQUE : la grille est symétrique). "
                "Compare composante par composante à la recette exacte.")
_msg_norme = ("La norme des modes : Σ mode_sin(k, N)² doit valoir (N+1)/2 = 4.5 "
              "sur N = 8 (mesuré 4.500000000000001 / 4.5 / 4.500000000000002 "
              "pour k = 1, 2, 3) et les modes sont ORTHOGONAUX deux à deux "
              "(mesuré ≤ 4.4e-16 d'écart). C'est toute la force de von Neumann "
              "(leçon 3) : chaque mode vit sa vie de son côté — s'ils se "
              "mélangent, ta recette sin(k·π·i/(N+1)) est décalée.")
_msg_main = ("Le d² à la main : sur u = [1, 4, 9, 4, 1] avec dx = 0.1, "
             "(u[j−1] − 2u[j] + u[j+1])/dx² donne "
             "(1.0, 199.99999999999997, −999.9999999999998, "
             "199.99999999999997, 1.0) — et les BORDS sont RECOPIÉS (1.0 et "
             "1.0 à l'identique). Si tes bords sont nuls ou recalculés, tu as "
             "touché au cadre : le stencil n'a pas de voisin au-dehors, il "
             "recopie ce qu'il ne peut pas calculer.")
_msg_exact = ("La troncature nulle au degré 2 : sur u(x) = x² échantillonnée en "
              "11 points dx = 0.1, l'intérieur du d² centré doit valoir 2.0 "
              "(la dérivée seconde exacte de x²) à 1e-12 près (mesuré "
              "1.24e-14). Si ton écart décolle, ton stencil n'est pas centré "
              "— un schéma décalé (u[j+1] − u[j]) laisserait une erreur d'ordre dx.")
_msg_propres = ("Les modes propres : sur N = 8, dx = 0.05, les modes k = 1, 2, 4 "
                "vérifient d2_centre(p, dx) = λ·p avec "
                "λ = −(4/dx²)·sin²(kπ/18) — mesurés λ₁ = −48.24590337127328, "
                "λ₂ = −187.1644455048175, λ₄ = −661.0814578664555, écarts "
                "≤ 3.3e-13. Les mode_sin SONT les modes propres de la grille : "
                "c'est LE théorème qui rend la stabilité analytique (leçon 3). "
                "Si ton écart explose, ton d² touche les bords ou ton mode "
                "n'a pas N+2 points.")


def _mode_sin(k, N):
    """Mode de référence du harnais (indépendant de la solution)."""
    i = np.arange(N + 2)
    return np.sin(np.pi * k * i / (N + 1.0))


try:
    forme_ok = True
    for k in (1, 2, 3):
        p = np.asarray(mode_sin(k, 8), dtype=float)
        forme_ok = forme_ok and p.shape == (10,) \
            and abs(float(p[0])) <= 1e-15 and abs(float(p[9])) <= 1e-15
    _chk("forme du mode : mode_sin(k, 8) a la longueur 10 et les deux bords "
         "nuls pour k = 1, 2, 3", forme_ok, _msg_forme)

    p1 = np.asarray(mode_sin(1, 8), dtype=float)
    rep = p1.shape == (10,) \
        and bool(np.allclose(p1, _mode_sin(1, 8), rtol=0.0, atol=1e-15)) \
        and abs(float(p1[4]) - 0.984807753012208) <= 1e-12 \
        and abs(float(p1[5]) - 0.984807753012208) <= 1e-12 \
        and abs(float(p1[1]) - 0.3420201433256687) <= 1e-12 \
        and abs(float(p1[2]) - 0.6427876096865393) <= 1e-12
    _chk("valeurs du mode 1 : sin(k·π·i/(N+1)) — [4] = [5] = "
         "0.984807753012208, [1] = 0.3420201433256687, [2] = 0.6427876096865393",
         rep, _msg_valeurs)

    norme_ok = True
    for k in (1, 2, 3):
        pk = np.asarray(mode_sin(k, 8), dtype=float)
        norme_ok = norme_ok and abs(float(np.sum(pk ** 2)) - 4.5) <= 1e-12
    for ka, kb in ((1, 2), (2, 3), (1, 3)):
        pa = np.asarray(mode_sin(ka, 8), dtype=float)
        pb = np.asarray(mode_sin(kb, 8), dtype=float)
        norme_ok = norme_ok and abs(float(np.sum(pa * pb))) <= 1e-12
    _chk("norme (N+1)/2 = 4.5 ET orthogonalité des modes 1, 2, 3",
         norme_ok, _msg_norme)

    d = np.asarray(d2_centre(np.array([1.0, 4.0, 9.0, 4.0, 1.0]), 0.1), dtype=float)
    attendu = np.array([1.0, 199.99999999999997, -999.9999999999998,
                        199.99999999999997, 1.0])
    bord_ok = d.shape == (5,) and float(d[0]) == 1.0 and float(d[4]) == 1.0
    _chk("d2 à la main : [1, 4, 9, 4, 1], dx = 0.1 → (1.0, 199.99999999999997, "
         "−999.9999999999998, 199.99999999999997, 1.0), bords RECOPIÉS au bit",
         bord_ok and bool(np.allclose(d, attendu, rtol=0.0, atol=1e-9)),
         _msg_main)

    x = np.arange(11) * 0.1
    dx2 = np.asarray(d2_centre(x ** 2, 0.1), dtype=float)
    ecart_int = float(np.abs(dx2[1:-1] - 2.0).max())
    _chk("d2 exact sur x² : écart intérieur ≤ 1e-12 (mesuré 1.24e-14) — "
         "troncature nulle au degré 2",
         dx2.shape == (11,) and ecart_int <= 1e-12, _msg_exact)

    propres_ok = True
    dxm = 0.05
    for k in (1, 2, 4):
        pm = np.asarray(mode_sin(k, 8), dtype=float)
        lamb = -(4.0 / dxm ** 2) * math.sin(math.pi * k / (2.0 * 9.0)) ** 2
        ecart = float(np.abs(np.asarray(d2_centre(pm, dxm), dtype=float)
                             - lamb * pm).max())
        propres_ok = propres_ok and ecart <= 1e-12
    _chk("modes propres : d2(mode_sin(k, 8), 0.05) == λ·mode avec "
         "λ = −(4/dx²)·sin²(kπ/18) pour k = 1, 2, 4 (λ₄ = −661.0814578664555)",
         propres_ok, _msg_propres)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
