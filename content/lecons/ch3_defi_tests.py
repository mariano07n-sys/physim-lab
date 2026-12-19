# --- Suite de validation du défi Ch.3 « La frontière CFL » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_struct = ('Le dictionnaire requis est cfl = {"r_crit": float, "rayon_a_crit": float} '
               "— remplis-le avant de vérifier.")
_msg_types = "Types attendus : deux flottants (float ou flottant NumPy)."
_msg_rcrit = ("Ton r_crit doit venir d'une bisection sur TON est_stable (J = 41 par "
              "défaut). La frontière de l'opérateur discret est ≈ 0.5007 (le ½ du "
              "continu, décalé par le maillage fini). Si tu t'éloignes beaucoup : "
              "compare le MAX EN VALEUR ABSOLUE des valeurs propres à 1 — pas la "
              "partie réelle, pas la moyenne — et vérifie tes extrémités "
              "(lo = 0.2 stable, hi = 0.9 instable).")
_msg_rayon = ("Au croisement, le rayon spectral vaut exactement 1 : "
              "rayon_amplification(r_crit) ≈ 1. Sinon, reprends la bisection à "
              "tolérance 1e-4 (largeur finale ≤ 1e-4).")
_msg_coherence = ("Cohérence : ton est_stable doit répondre True à r = 0.25 et juste "
                  "en dessous de la frontière (r_oracle − 4e-4), False juste au-dessus "
                  "(r_oracle + 4e-4) et à r = 0.75. Sinon, reprends est_stable "
                  "(max en valeur absolue, seuil 1 + tol).")
_msg_pas = "Recopie ta fonction pas_diffusion (leçon 4) : les contrôles empiriques en ont besoin."
_msg_explo = ("À r = r_crit + 0.01 (au-delà de la frontière), 500 pas doivent faire "
              "dépasser le max 10 × max(initial) : ton schéma doit réellement exploser.")
_msg_borne = ("À r = r_crit − 0.01 (en deçà de la frontière), le pas est un mélange "
              "convexe (1 − 2r ≥ 0) : le max ne dépasse jamais max(initial).")

# --- Oracle INDÉPENDANT : frontière analytique (formule, sans np.linalg) ---
def _rayon_oracle(r, J=41):
    ks = np.arange(1, J + 1)
    return float(np.abs(1.0 - 4.0 * r * np.sin(ks * np.pi / (2.0 * (J + 1))) ** 2).max())

def _r_oracle(J=41, lo=0.2, hi=0.9, tol=1e-5):
    a, b = lo, hi
    while b - a > tol:
        m = 0.5 * (a + b)
        if _rayon_oracle(m, J) <= 1.0 + 1e-9:
            a = m
        else:
            b = m
    return 0.5 * (a + b)

R_ORACLE = _r_oracle()

struct = (isinstance(cfl, dict)
          and "r_crit" in cfl and "rayon_a_crit" in cfl
          and cfl["r_crit"] is not None and cfl["rayon_a_crit"] is not None)
_chk("structure du dictionnaire « cfl »", struct, _msg_struct)

if struct:
    try:
        rc = float(cfl["r_crit"])
        ra = float(cfl["rayon_a_crit"])
        conv_ok = True
    except (TypeError, ValueError):
        conv_ok = False
    _chk("types conformes (float, float)", bool(conv_ok), _msg_types)

    if conv_ok:
        _chk("r_crit = frontière oracle (oracle ≈ " + format(R_ORACLE, ".6f")
             + ") — |Δ| ≤ 6e-4", abs(rc - R_ORACLE) <= 6e-4, _msg_rcrit)

        _chk("rayon_a_crit ≈ 1 (atol 5e-3) — signature du croisement",
             abs(ra - 1.0) <= 5e-3, _msg_rayon)

        try:
            coh = (bool(est_stable(0.25))
                   and bool(est_stable(R_ORACLE - 4e-4))
                   and (not bool(est_stable(R_ORACLE + 4e-4)))
                   and (not bool(est_stable(0.75))))
        except NameError:
            coh = False
        _chk("cohérence : est_stable(0.25)=Vrai, est_stable(r_oracle ± 4e-4) franchit, "
             "est_stable(0.75)=Faux", bool(coh), _msg_coherence)

        # Contrôles empiriques sur TON pas_diffusion
        try:
            Jg = 61
            xs = np.linspace(0.0, 1.0, Jg)
            u0 = (np.sin(np.pi * xs) ** 2) + 0.5 * np.array([(-1) ** j for j in range(Jg)])
            max0 = float(np.abs(u0).max())

            u = u0.copy()
            for _ in range(500):
                u = pas_diffusion(u, rc + 0.01)
            explo = float(np.abs(np.asarray(u, dtype=float)).max())

            u2 = u0.copy()
            for _ in range(500):
                u2 = pas_diffusion(u2, rc - 0.01)
            borne = float(np.abs(np.asarray(u2, dtype=float)).max())

            _chk("au-delà : 500 pas à r_crit + 0.01 → max|u| > 10 × max(initial)",
                 explo > 10.0 * max0, _msg_explo)
            _chk("en deçà : 500 pas à r_crit − 0.01 → max|u| ≤ 1.5 × max(initial)",
                 borne <= 1.5 * max0, _msg_borne)
        except NameError:
            _chk("pas_diffusion disponible", False, _msg_pas)
