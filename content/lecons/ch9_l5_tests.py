# --- Suite de validation Ch.9/L5 « La chaleur en 2D : le laplacien en croix » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie `pas_diffusion` (Ch. 3), puis définis "
              "`def laplacien_2d(u, dx, dy)` et `def pas_chaleur_2d(u, rx, ry)` "
              ": la suite ne peut pas s'exécuter.")
_msg_main = ("La croix à la main : sur u4 = [[0,0,0,0],[0,1,2,0],[0,3,4,0],"
             "[0,0,0,0]] avec dx = dy = 0.5, l'intérieur du laplacien vaut "
             "(4.0, −12.0, −28.0, −44.0) EXACTEMENT (ravel ligne-major) et le "
             "CADRE est recopié à l'identique. Exemple : w[1,1] = ((0+3)+(0+2))"
             "/0.25 − 2·(8)·1 = 20 − 16 = 4. Si ton cadre bouge ou tes coins "
             "sont recalculés, ton slicing 2D déborde : ne mets à jour que "
             "w[1:-1, 1:-1].")
_msg_propre = ("Les modes 2D se FACTORISENT : sin(2πi/47)·sin(3πj/47) sur la "
               "grille 46×46 (dx = dy = 1, pad 1) est vecteur propre de la "
               "croix avec λ = −(4·sin²(2π/94) + 4·sin²(3π/94)) = "
               "−0.057921613617266166 (écart mesuré 1.97e-15). Si ton écart "
               "décolle, ta croix mélange les axes ou ton cadre a été touché.")
_msg_iso = ("L'isotropie se CALCULE : laplacien_2d(uᵀ, 1, 1) == "
            "laplacien_2d(u, 1, 1)ᵀ à 0.0 près (mesuré 0.0 EXACTEMENT) sur la "
            "bosse 2D — échanger x et y n'échange RIEN dans la croix : les "
            "deux directions sont traitées par la même recette symétrique. "
            "Une asymétrie trahit un +/− inversé sur un axe.")
_msg_vec = ("Vectorisé == boucle : pas_chaleur_2d(u, 0.2, 0.2) doit coïncider "
            "avec la double boucle i/j à 0.0 près (mesuré 0.0) — même "
            "groupement d'expression, autre écriture. Une divergence signale "
            "un grouping différent (parenthèses) ou un rx/ry échangés.")
_msg_bilan = ("Le bilan 2D : sur la bosse 46×46 (centre 23.5, σ = 3) à "
              "rx = ry = 0.2, ΔS = −(rx·Σ(bords haut+bas) + ry·Σ(bords "
              "gauche+droite)) à chaque pas — mesuré 1.6986412276764895e-14 "
              "sur 100 pas, et S₁₀₀/S₀ = 0.996831334667279. La masse ne fuit "
              "que par l'ANNEAU de bord (les coins, eux, ne bougent jamais). "
              "Si ton écart décolle, ton anneau recouvre les coins (somme "
              "double) ou oublie un des quatre côtés.")
_msg_front = ("La frontière 2D est rx + ry ≤ 1/2 — PLUS DURE que la 1D : à "
              "rx = ry = 0.25 (somme 1/2, marginal), 200 pas laissent la bosse "
              "s'APLANIR (max|u| = 0.08219420427649718 contre max₀ = "
              "0.9726044771163483) ; à rx = ry = 0.3 (somme 0.6), elle EXPLOSE "
              "à 12358179194.142311. Chaque direction passerait seul le test "
              "r ≤ 1/2 (0.3 < 1/2 !), mais les deux STENCILS se combinent : "
              "c'est la somme qui compte.")


def _laplacien_2d(u, dx, dy):
    w = np.array(u, dtype=float).copy()
    w[1:-1, 1:-1] = ((u[:-2, 1:-1] + u[2:, 1:-1]) / dx ** 2
                     + (u[1:-1, :-2] + u[1:-1, 2:]) / dy ** 2
                     - 2.0 * (1.0 / dx ** 2 + 1.0 / dy ** 2) * u[1:-1, 1:-1])
    return w


def _bosse2():
    g = np.exp(-0.5 * (((np.arange(48)[:, None] - 23.5) ** 2
                        + (np.arange(48)[None, :] - 23.5) ** 2) / 9.0))
    g[0, :] = 0.0
    g[-1, :] = 0.0
    g[:, 0] = 0.0
    g[:, -1] = 0.0
    return g


try:
    u4 = np.array([[0.0, 0.0, 0.0, 0.0],
                   [0.0, 1.0, 2.0, 0.0],
                   [0.0, 3.0, 4.0, 0.0],
                   [0.0, 0.0, 0.0, 0.0]])
    L = np.asarray(laplacien_2d(u4, 0.5, 0.5), dtype=float)
    attendu = np.array([4.0, -12.0, -28.0, -44.0])
    cadre_ok = L.shape == (4, 4) \
        and bool(np.array_equal(L[0, :], u4[0, :])) \
        and bool(np.array_equal(L[-1, :], u4[-1, :])) \
        and bool(np.array_equal(L[:, 0], u4[:, 0])) \
        and bool(np.array_equal(L[:, -1], u4[:, -1]))
    _chk("croix à la main : laplacien_2d(u4, 0.5, 0.5) intérieur == "
         "(4.0, −12.0, −28.0, −44.0), cadre RECOPIÉ au bit",
         cadre_ok and bool(np.allclose(L[1:-1, 1:-1].ravel(), attendu,
                                       rtol=0.0, atol=1e-12)),
         _msg_main)

    Nx = 46
    ig = np.arange(1, Nx + 1)
    u2m = np.sin(math.pi * 2.0 * ig[:, None] / 47.0) \
        * np.sin(math.pi * 3.0 * ig[None, :] / 47.0)
    u2m = np.pad(u2m, 1)
    lam2 = -(4.0 * math.sin(math.pi * 2.0 / 94.0) ** 2
             + 4.0 * math.sin(math.pi * 3.0 / 94.0) ** 2)
    Lm = np.asarray(laplacien_2d(u2m, 1.0, 1.0), dtype=float)
    ecart = float(np.abs(Lm - lam2 * u2m).max())
    _chk("mode propre 2D : mode (2, 3) sur 46×46, λ == −0.057921613617266166 "
         "à 1e-12 près (mesuré écart 1.97e-15)",
         abs(lam2 - (-0.057921613617266166)) <= 1e-12 and ecart <= 1e-12,
         _msg_propre)

    g = _bosse2()
    Lg = np.asarray(laplacien_2d(g, 1.0, 1.0), dtype=float)
    Lt = np.asarray(laplacien_2d(g.T, 1.0, 1.0), dtype=float)
    _chk("isotropie de la croix : max|lap(uᵀ) − lap(u)ᵀ| ≤ 1e-12 "
         "(mesuré 0.0 exactement)",
         float(np.abs(Lt - Lg.T).max()) <= 1e-12, _msg_iso)

    def _pas_boucle(u, rx, ry):
        s = np.array(u, dtype=float).copy()
        for i in range(1, u.shape[0] - 1):
            for j in range(1, u.shape[1] - 1):
                s[i, j] = (u[i, j]
                           + rx * (u[i - 1, j] - 2.0 * u[i, j] + u[i + 1, j])
                           + ry * (u[i, j - 1] - 2.0 * u[i, j] + u[i, j + 1]))
        return s

    vec = np.asarray(pas_chaleur_2d(g, 0.2, 0.2), dtype=float)
    bcl = _pas_boucle(g, 0.2, 0.2)
    _chk("vectorisé == boucle : pas_chaleur_2d(u, 0.2, 0.2) == double boucle "
         "à 0.0 près (mesuré 0.0)",
         vec.shape == g.shape
         and bool(np.allclose(vec, bcl, rtol=0.0, atol=1e-15)),
         _msg_vec)

    u = g.copy()
    pire_b = 0.0
    Nx, Ny = 46, 46
    for _ in range(100):
        avant = u.copy()
        u = np.asarray(pas_chaleur_2d(u, 0.2, 0.2), dtype=float)
        ds = float(np.sum(u)) - float(np.sum(avant))
        prevu = -(0.2 * float(np.sum(avant[1, 1:-1]) + np.sum(avant[-2, 1:-1]))
                  + 0.2 * float(np.sum(avant[1:-1, 1])
                                + np.sum(avant[1:-1, -2])))
        pire_b = max(pire_b, abs(ds - prevu))
    rapport = float(np.sum(u)) / float(np.sum(g))
    _chk("bilan 2D : max|ΔS − perte anneau| ≤ 1e-12 (mesuré "
         "1.6986412276764895e-14) et S₁₀₀/S₀ == 0.996831334667279 à 1e-9 près",
         pire_b <= 1e-12 and abs(rapport - 0.996831334667279) <= 1e-9,
         _msg_bilan)

    u = g.copy()
    for _ in range(200):
        u = np.asarray(pas_chaleur_2d(u, 0.25, 0.25), dtype=float)
    marginal = float(np.abs(u).max())
    u = g.copy()
    for _ in range(200):
        u = np.asarray(pas_chaleur_2d(u, 0.3, 0.3), dtype=float)
    instable = float(np.abs(u).max())
    _chk("frontière rx + ry ≤ 1/2 : marginal 0.25+0.25 → max|u| == "
         "0.08219420427649718 à 1e-9 près (s'APLANIT) et 0.3+0.3 → "
         "max|u| > 1e6 (mesuré 12358179194.142311)",
         abs(marginal - 0.08219420427649718) <= 1e-9 and instable > 1e6,
         _msg_front)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
