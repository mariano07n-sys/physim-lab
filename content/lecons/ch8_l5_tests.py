# --- Suite de validation Ch.8/L5 « La sphère de Bloch : un qubit en deux angles » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def etat_bloch(theta, phi)` puis "
              "`def sigma_bloch(ket)` (et recopie pauli_x/pauli_y/pauli_z de "
              "la leçon 2, si ce n'est pas déjà fait) : la suite ne peut pas "
              "s'exécuter.")
_msg_base = ("La paramétrisation : |ψ(θ, φ)> = cos(θ/2)·|0> + "
             "e^(iφ)·sin(θ/2)·|1> — et au pôle nord (θ = 0) le ket est "
             "EXACTEMENT (1, 0) : cos(0) = 1, sin(0) = 0, la longitude "
             "dégénère (mesuré au bit). La normalisation ⟨ψ|ψ⟩ = 1 est "
             "automatique (cos² + sin² = 1) — un écart trahit un θ/2 "
             "remplacé par θ (ou une amplitude complexe mal placée).")
_msg_axes = ("Les axes canoniques : à θ = π/2, φ = 0 le ket EST |+> et "
             "σ = (1.0, 0.0, 2.22e-16) — l'axe X ; à θ = π/2, φ = π/2 le "
             "ket est |y+> et σ = (6.1e-17, 1.0, 2.22e-16) — l'axe Y. "
             "La LONGITUDE commande le plan (x, y) : si ton point arrive "
             "sur Z au lieu de Y, ta phase e^(iφ) est sur la mauvaise "
             "amplitude (ou conjuguée).")
_msg_zp = ("Le z et la probabilité se recoupent : z == cos θ à 1e-12 près ET "
           "P₀ = |α|² == (1 + z)/2 == cos²(θ/2) sur les trois états figés — "
           "à θ = π/3 : P₀ = 0.7500000000000001 et l'écart P₀ − (1+z)/2 "
           "vaut 0.0 EXACTEMENT. C'est la SUTURE probabiliste-géométrie : "
           "si elle saute, ton z n'est pas cos θ (ou ton etat_bloch porte "
           "θ au lieu de θ/2).")
_msg_norme = ("La norme de σ : |‖(x, y, z)‖ − 1| ≤ 1e-12 sur quatre états "
              "figés (mesuré 0.0 à 2.2e-16). Tout état PUR vit SUR la "
              "sphère de Bloch — c'est le postulat de normalisation relu "
              "géométriquement. Une norme < 1 trahit un état impur : ici "
              "c'est une coquille de calcul (vdot oublié, partie réelle "
              "prise trop tard).")
_msg_oracle = ("L'égalité des deux récits : sigma_bloch(ket) doit COINCIDER "
               "avec les formules directes ⟨σ⟩ = (sin θ cos φ, sin θ sin φ, "
               "cos θ) — écart max ≤ 1e-12 (mesuré 2.22e-16) sur (π/3, π/4) "
               "et (2.1, −0.5). Les valeurs moyennes des Pauli ET la "
               "paramétrisation racontent la même sphère : si elles "
               "divergent, ta sigma_bloch conjugue du mauvais côté ou ta "
               "partie imaginaire s'infiltre.")
_msg_equateur = ("Sur l'équateur (θ = π/2), (x, y) = (cos φ, sin φ) à 1e-12 "
                 "près ET |z| ≤ 1e-12 pour φ ∈ {π/6, π/2, 5π/4} (z mesuré "
                 "2.2e-16) : la phase RELATIVE défile sur l'équateur SANS "
                 "toucher à z (donc sans toucher à Born — le rappel de la "
                 "leçon 3 en géométrie). Si ton (x, y) ne suit pas le cercle, "
                 "ta longitude est décalée ou conjuguée.")


def _paulis():
    """Pauli de référence du harnais (indépendantes de la solution)."""
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    z = np.array([[1, 0], [0, -1]], dtype=complex)
    return x, y, z


PX, PY, PZ = _paulis()


def _ket_ref(theta, phi):
    """Ket de référence du harnais."""
    return np.array([math.cos(theta / 2.0) + 0j,
                     np.exp(1j * phi) * math.sin(theta / 2.0)])


try:
    def _kb(th, ph):
        return np.asarray(etat_bloch(th, ph), dtype=complex)

    kn = _kb(0.0, 0.4)
    normes_ok = abs(abs(complex(np.vdot(kn, kn))) - 1.0) <= 1e-12
    for th, ph in ((math.pi / 3, math.pi / 4), (2.1, -0.5)):
        ket = _kb(th, ph)
        normes_ok = normes_ok \
            and abs(abs(complex(np.vdot(ket, ket))) - 1.0) <= 1e-12
    _chk("base polaire : etat_bloch(0, 0.4) == (1, 0) au bit près ET "
         "norme ⟨ψ|ψ⟩ = 1 sur 3 états figés",
         kn.shape == (2,)
         and bool(np.allclose(kn, _ket_ref(0.0, 0.4), rtol=0.0, atol=1e-15))
         and normes_ok,
         _msg_base)

    sx = [float(v) for v in np.asarray(sigma_bloch(_kb(math.pi / 2.0, 0.0)), dtype=float)]
    sy = [float(v) for v in np.asarray(sigma_bloch(_kb(math.pi / 2.0, math.pi / 2.0)), dtype=float)]
    _chk("axes canoniques : σ(|+>) == (1, 0, 0) et σ(|y+>) == (0, 1, 0) "
         "à atol 1e-12 près (mesurés (1.0, 0.0, 2.2e-16) et "
         "(6.1e-17, 1.0, 2.2e-16))",
         abs(sx[0] - 1.0) <= 1e-12 and abs(sx[1]) <= 1e-12 and abs(sx[2]) <= 1e-12
         and abs(sy[0]) <= 1e-12 and abs(sy[1] - 1.0) <= 1e-12 and abs(sy[2]) <= 1e-12,
         _msg_axes)

    suture_ok = True
    for th, ph in ((math.pi / 3, math.pi / 4), (2.1, -0.5), (math.pi / 2, 0.0)):
        ket = _kb(th, ph)
        sxyz = np.asarray(sigma_bloch(ket), dtype=float)
        zval = float(sxyz[2])
        p0 = abs(complex(ket[0])) ** 2
        suture_ok = suture_ok \
            and abs(zval - math.cos(th)) <= 1e-12 \
            and abs(p0 - (1.0 + zval) / 2.0) <= 1e-12 \
            and abs(p0 - math.cos(th / 2.0) ** 2) <= 1e-12
    _chk("z et probabilité : z == cos θ, P₀ == (1+z)/2 == cos²(θ/2) "
         "(à θ = π/3 : P₀ = 0.7500000000000001, écart mesuré 0.0)",
         suture_ok, _msg_zp)

    norme_ok = True
    for th, ph in ((math.pi / 2, math.pi / 6), (math.pi / 3, math.pi / 4),
                   (2.1, -0.5), (0.7, 2.0)):
        sxyz = np.asarray(sigma_bloch(_kb(th, ph)), dtype=float)
        norme_ok = norme_ok \
            and abs(float(math.sqrt(float(sxyz[0]) ** 2 + float(sxyz[1]) ** 2
                                    + float(sxyz[2]) ** 2)) - 1.0) <= 1e-12
    _chk("norme de σ : |‖(x, y, z)‖ − 1| ≤ 1e-12 sur 4 états figés",
         norme_ok, _msg_norme)

    oracle_ok = True
    for th, ph in ((math.pi / 3, math.pi / 4), (2.1, -0.5)):
        sxyz = np.asarray(sigma_bloch(_kb(th, ph)), dtype=float)
        direct = (math.sin(th) * math.cos(ph),
                  math.sin(th) * math.sin(ph),
                  math.cos(th))
        oracle_ok = oracle_ok \
            and abs(float(sxyz[0]) - direct[0]) <= 1e-12 \
            and abs(float(sxyz[1]) - direct[1]) <= 1e-12 \
            and abs(float(sxyz[2]) - direct[2]) <= 1e-12
    _chk("équation de Bloch : sigma_bloch == (sin θ cos φ, sin θ sin φ, "
         "cos θ) (écart ≤ 1e-12, mesuré 2.22e-16)", oracle_ok, _msg_oracle)

    equa_ok = True
    for ph in (math.pi / 6, math.pi / 2, 5.0 * math.pi / 4.0):
        sxyz = np.asarray(sigma_bloch(_kb(math.pi / 2.0, ph)), dtype=float)
        equa_ok = equa_ok \
            and abs(float(sxyz[0]) - math.cos(ph)) <= 1e-12 \
            and abs(float(sxyz[1]) - math.sin(ph)) <= 1e-12 \
            and abs(float(sxyz[2])) <= 1e-12
    _chk("équateur : (x, y) == (cos φ, sin φ) et |z| ≤ 1e-12 pour "
         "φ ∈ {π/6, π/2, 5π/4}", equa_ok, _msg_equateur)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
