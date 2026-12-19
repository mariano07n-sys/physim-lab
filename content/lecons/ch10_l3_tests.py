# --- Suite de validation Ch.10/L3 « Évolution SANS pas : décomposition spectrale » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie `paquet_gaussien`, `norme`, `hamiltonien` (leçons "
              "1-2), puis définis `def evolution_spectrale(H, psi0, t)` : "
              "la suite ne peut pas s'exécuter.")
_msg_t0 = ("À t = 0, rien n'a tourné : evolution_spectrale(H, psi0, 0.0) "
           "rend ψ₀ à 1e-12 près (mesuré 9.8e-16 — la reconstruction "
           "spectrale de vecteurs orthonormés). Si ton ψ(0) ≠ ψ₀, ta "
           "décomposition c/vecs est décalée (ordre des arguments, conj "
           "oublié sur vecs.conj().T).")
_msg_norme = ("La norme est conservée : |norme(ψ(t), dx) − 1| ≤ 1e-12 pour "
              "t = 1, 4, 10 (mesuré ≤ 4e-16 — eigh rend des vecteurs "
              "orthonormés au bit près) — l'UNITARITÉ de l'évolution "
              "spectrale. Si ta norme glisse, tes phases e^(−iE·t) ne sont "
              "pas de module 1 (un np.exp sur des tableaux NON imaginaires "
              "pur, ou un facteur en trop).")
_msg_ener = ("L'énergie est conservée : E₀ == 0.8781986523059131 à 1e-9 près "
             "et |E(t) − E₀| ≤ 1e-12 pour t = 1, 4, 10 (mesuré "
             "7.216449660063518e-15 à t = 10) — e^(−iE_n·t) conserve les "
             "MODULES, donc ⟨Ĥ⟩ ne bouge pas : c'est la signature quantique "
             "(la chaleur du Ch. 9, elle, fuyait par les bords).")
_msg_mode = ("La rotation de phase exacte : sur le mode propre 3 (E == "
             "0.1932531909180835 à 1e-12 près), t = 2.5 : |⟨n|ψ(t)⟩ − "
             "e^(−iE_n·t)| ≤ 1e-12 (mesuré 3.7238012298709097e-16) — un mode "
             "isolé TOURNE, il ne fuit ni ne grossit : c'est TOUT ce que "
             "fait l'évolution de Schrödinger à un état propre.")
_msg_avance = ("Le paquet avance : ⟨x⟩ à t = 2 (N = 300, boîte libre) == "
               "5.995753106044295 à 0.01 près, cohérent avec la vitesse de "
               "groupe DISCRÈTE v_g = sin(p₀·dx)/dx = 0.999259423850895 "
               "(écart mesuré 0.0028 avec x₀ + v_g·t = 5.99851884770179) — "
               "PAS x₀ + p₀·t = 6.0 : sur un réseau, la relation de "
               "dispersion décide (E(k) courbe, v_g courbe).")
_msg_recette = ("La recette EST celle-là : max|ψ_apprenant(3.0) − ψ_ref(3.0)| "
                "≤ 1e-10 (référence du harnais : eigh, vecs†·ψ₀, exp(−iE·t), "
                "vecs @). Une variante aux phases retournées (e^(+iE·t)) ou "
                "aux amplitudes conjuguées diverge dès la première "
                "composante — la rotation va dans l'AUTRE sens.")


def _evolution_spectrale(H, psi0, t):
    """Évolution de référence du harnais (les TROIS lignes)."""
    vals, vecs = np.linalg.eigh(H)
    c = vecs.conj().T @ psi0
    return vecs @ (np.exp(-1j * vals * t) * c)


try:
    H = np.asarray(hamiltonien(np.zeros(100), 0.2), dtype=float)
    psi0 = np.asarray(paquet_gaussien(4.0, 0.8, 1.0, 0.2, 100), dtype=complex)

    psi_t0 = np.asarray(evolution_spectrale(H, psi0, 0.0), dtype=complex)
    _chk("t = 0 rend ψ₀ : max|ψ(0) − ψ₀| ≤ 1e-12 (mesuré 9.8e-16)",
         psi_t0.shape == (100,)
         and float(np.abs(psi_t0 - psi0).max()) <= 1e-12, _msg_t0)

    nrm_ok = True
    for t in (1.0, 4.0, 10.0):
        nrm_ok = nrm_ok and abs(norme(evolution_spectrale(H, psi0, t), 0.2)
                                - 1.0) <= 1e-12
    _chk("norme conservée : |norme − 1| ≤ 1e-12 à t = 1, 4, 10 (mesuré "
         "≤ 4e-16) — l'unitarité de l'évolution spectrale", nrm_ok,
         _msg_norme)

    E0 = float(np.real(np.vdot(psi0, H @ psi0)) * 0.2)
    ener_ok = abs(E0 - 0.8781986523059131) <= 1e-9
    pire = 0.0
    for t in (1.0, 4.0, 10.0):
        psi_t = np.asarray(evolution_spectrale(H, psi0, t), dtype=complex)
        Et = float(np.real(np.vdot(psi_t, H @ psi_t)) * 0.2)
        pire = max(pire, abs(Et - E0))
    ener_ok = ener_ok and pire <= 1e-12
    _chk("énergie conservée : E₀ == 0.8781986523059131 (1e-9) et "
         "|E(t) − E₀| ≤ 1e-12 à t = 1, 4, 10 (mesuré 7.216449660063518e-15)",
         ener_ok, _msg_ener)

    vals, vecs = np.linalg.eigh(H)
    E3 = float(vals[3])
    mode = vecs[:, 3].astype(complex)
    psi_m = np.asarray(evolution_spectrale(H, mode, 2.5), dtype=complex)
    proj = np.vdot(vecs[:, 3], psi_m)
    mode_ok = abs(E3 - 0.1932531909180835) <= 1e-12 \
        and float(np.abs(proj - np.exp(-1j * E3 * 2.5))) <= 1e-12
    _chk("rotation de phase exacte : mode 3 (E = 0.1932531909180835), t = 2.5, "
         "|⟨n|ψ(t)⟩ − e^(−iE·t)| ≤ 1e-12 (mesuré 3.7238012298709097e-16)",
         mode_ok, _msg_mode)

    dx3 = 20.0 / 300.0
    H3 = np.asarray(hamiltonien(np.zeros(300), dx3), dtype=float)
    psi03 = np.asarray(paquet_gaussien(4.0, 0.8, 1.0, dx3, 300), dtype=complex)
    x3 = np.arange(300) * dx3
    psi2 = np.asarray(evolution_spectrale(H3, psi03, 2.0), dtype=complex)
    mx = float(np.real(np.sum(x3 * np.abs(psi2) ** 2)) * dx3)
    vg = math.sin(1.0 * dx3) / dx3
    _chk("le paquet avance : ⟨x⟩(2) == 5.995753106044295 à 0.01 près et "
         "cohérent avec v_g = sin(p₀·dx)/dx = 0.999259423850895 (écart "
         "mesuré 0.0028)", abs(mx - 5.995753106044295) <= 0.01
         and abs(mx - (4.0 + vg * 2.0)) <= 0.01, _msg_avance)

    psi_s = np.asarray(evolution_spectrale(H, psi0, 3.0), dtype=complex)
    psi_r = np.asarray(_evolution_spectrale(H, psi0, 3.0), dtype=complex)
    _chk("recette == référence : max|ψ_apprenant(3.0) − ψ_ref(3.0)| ≤ 1e-10",
         float(np.abs(psi_s - psi_r).max()) <= 1e-10, _msg_recette)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
