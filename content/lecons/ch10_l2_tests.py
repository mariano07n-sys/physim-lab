# --- Suite de validation Ch.10/L2 « L'Hamiltonien en matrice tridiagonale » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie `paquet_gaussien` et `norme` (leçon 1), puis définis "
              "`def hamiltonien(V, dx)` : la suite ne peut pas s'exécuter.")
_msg_struct = ("La structure : H = hamiltonien(V, dx) est (N, N) avec "
               "diag(H) == 2a + V et les DEUX hors-diagonales == −a, avec "
               "a = 1/(2·dx²) = 12.499999999999998 à dx = 0.2 (diag[0] == "
               "24.999999999999996, off == −12.499999999999998). Le « +2a » "
               "est déjà DANS la diagonale — si tu l'ajoutes encore, ta "
               "matrice double le potentiel cinétique.")
_msg_tri = ("Tridiagonale EXACTE : tout hors des trois diagonales vaut 0.0 "
            "au bit (mesuré 0 exactement). Une troisième bande fantôme "
            "signifierait un d² qui regarde au-delà des voisins — la grille "
            "n'a que DEUX voisins par point.")
_msg_herm = ("Hermitienne : np.array_equal(H, H.T) pour V = 0 ET pour une "
             "barrière (V[60:65] = 1.0) — H est RÉEL symétrique quel que "
             "soit V (le message cite « réel symétrique »). Si ton "
             "array_equal échoue, une de tes bandes a un signe différent "
             "de l'autre.")
_msg_boite = ("La boîte infinie : eigvalsh (harnais) sur ton H (V = 0, "
              "N = 100, L = 20) rend E₁ == 0.012092942700308043 (théorie "
              "n²π²/2L² : 0.012337005501361697), E₂ == 0.04836007166014924 "
              "(théorie 0.04934802200544679) et E₅ == 0.3017390064810784 "
              "(théorie 0.30842513753404244) — la boîte à deux murs. Si tes "
              "valeurs propres décollent, ta diagonale ou tes bandes sont "
              "fausses.")
_msg_err = ("L'erreur O(dx²) : max sur n = 1..10 de |E_n − n²π²/2L²|/E_n^th "
            "≤ 0.03 (mesuré 0.02758225117971894) — la grille APPROCHE les "
            "modes de la boîte, elle ne les clone pas : c'est la même "
            "erreur de troncature que le d² discret du Ch. 9. Une erreur "
            "qui décolle → matrice fausse ; une erreur NULLE → impossible "
            "(tu auras copié la théorie, pas la grille).")
_msg_ener = ("L'énergie du paquet : ⟨ψ₀|Ĥ|ψ₀⟩·dx == 0.8781986523059131 à "
             "1e-9 près (paquet de la leçon 1, np.vdot hermitien — Ch. 8). "
             "C'est le GARDE-FOU de tout le chapitre : les leçons 3 et 4 "
             "devront le conserver. Si ton énergie est négative, tu as "
             "retourné le signe du Laplacien (np.vdot conjugue le PREMIER "
             "argument).")


def _paquet_gaussien(x0, sigma0, p0, dx, N):
    """Paquet de référence du harnais (indépendant de la solution)."""
    i = np.arange(N)
    x = i * dx
    g = np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x)
    psi = g.copy()
    psi[0] = 0.0
    psi[-1] = 0.0
    psi = psi / np.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    return psi


try:
    V0 = np.zeros(100)
    H = np.asarray(hamiltonien(V0, 0.2), dtype=float)
    a_ref = 1.0 / (2.0 * 0.2 * 0.2)
    struct_ok = H.shape == (100, 100) \
        and abs(float(H[0, 0]) - 24.999999999999996) <= 1e-12 \
        and bool(np.allclose(np.diag(H), 2.0 * a_ref + V0, rtol=0.0,
                             atol=1e-12)) \
        and bool(np.allclose(np.diag(H, 1), -a_ref, rtol=0.0, atol=1e-12)) \
        and bool(np.allclose(np.diag(H, -1), -a_ref, rtol=0.0, atol=1e-12))
    _chk("structure au bit : diag == 2a + V (24.999999999999996 au bord), "
         "hors-diagonales == −a = −12.499999999999998 des DEUX côtés",
         struct_ok, _msg_struct)

    tri = np.zeros((100, 100), dtype=float)
    idx = np.arange(100)
    tri[idx, idx] = np.diag(H)
    tri[idx[:-1], idx[:-1] + 1] = np.diag(H, 1)
    tri[idx[:-1] + 1, idx[:-1]] = np.diag(H, -1)
    hors = float(np.abs(H - tri).max())
    _chk("tridiagonale EXACTE : tout hors des trois diagonales == 0.0 au bit",
         H.shape == (100, 100) and hors == 0.0, _msg_tri)

    Vb = np.zeros(100)
    Vb[60:65] = 1.0
    Hb = np.asarray(hamiltonien(Vb, 0.2), dtype=float)
    herm_ok = bool(np.array_equal(H, H.T)) and bool(np.array_equal(Hb, Hb.T))
    _chk("hermitienne : H == H.T au bit pour V = 0 ET avec la barrière "
         "(V[60:65] = 1.0) — réel symétrique quel que soit V", herm_ok,
         _msg_herm)

    vals = np.linalg.eigvalsh(H)
    boite_ok = abs(float(vals[0]) - 0.012092942700308043) <= 1e-12 \
        and abs(float(vals[1]) - 0.04836007166014924) <= 1e-12 \
        and abs(float(vals[4]) - 0.3017390064810784) <= 1e-9
    _chk("boîte infinie : eigvalsh(H) rend E₁ == 0.012092942700308043, "
         "E₂ == 0.04836007166014924, E₅ == 0.3017390064810784", boite_ok,
         _msg_boite)

    th = [(math.pi ** 2) * n * n / (2.0 * 20.0 ** 2) for n in range(1, 11)]
    pire = max(abs(float(vals[k]) - th[k]) / th[k] for k in range(10))
    _chk("erreur O(dx²) : max |E_n − n²π²/2L²|/E_n^th sur n = 1..10 ≤ 0.03 "
         "(mesuré 0.02758225117971894)", pire <= 0.03, _msg_err)

    psi0 = _paquet_gaussien(4.0, 0.8, 1.0, 0.2, 100)
    E0 = float(np.real(np.vdot(psi0, H @ psi0)) * 0.2)
    _chk("énergie du paquet : ⟨ψ₀|Ĥ|ψ₀⟩·dx == 0.8781986523059131 à 1e-9 près",
         abs(E0 - 0.8781986523059131) <= 1e-9, _msg_ener)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
