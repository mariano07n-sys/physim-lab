# --- Suite de validation Ch.7/L1 « L'ordre deux devient premier » ---
import math
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def pas_rk4(f, t, y, dt)` (recopié du Chapitre 6) puis "
              "`def pendule_pas(y, dt)` : la suite ne peut pas s'exécuter.")
_msg_nul = ("À dt = 0, le pas est l'identité : pendule_pas renvoie y INCHANGÉ "
            "(même forme — un tableau de 2 ici).")
_msg_pas = ("Le pas figé ne coïncide pas avec l'oracle : à dt = 0.25 depuis "
            "(θ₀, ω₀) = (0.5, 0.0), RK4 sur la réduction f = [ω, −sin θ] vaut "
            "(0.48508657048226594, −0.11875738207445709) au 10⁻¹² près. Deux "
            "soupçons : ton pas_rk4 recopié du Ch. 6 déraille (les quatre PENTES "
            "doivent s'enchaîner : chacune part de l'état construit avec la "
            "précédente), ou ta réduction porte la mauvaise f — la vitesse s'écrit "
            "EN TÊTE du tableau de dérivées : f(y) = [y[1], −sin(y[0])].")
_msg_redu = ("La réduction d'ordre : la PREMIÈRE composante de l'état est la "
             "position θ et sa dérivée EST la vitesse ω : après un pas de "
             "grandeur dt, θ⁺ ≈ θ + ω·dt (correction d'ordre dt² ~ 5e-7 à "
             "dt = 0.001). Si ton θ⁻ saute d'un ordre de grandeur, tu as "
             "probablement mélangé les composantes : l'état est (θ, ω) et f "
             "renvoie (ω, −sin θ) — jamais (−sin θ, ω).")
_msg_petit = ("Petits angles : depuis θ₀ = 0.01 à ω₀ = 0, la série RK4 "
              "(Δt = 0.01, n = 200, t = 2 s) doit retomber sur la solution "
              "LINÉAIRE 0.01·cos 2 = −0.0041614 à 1e-5 près (mesuré 1.07e-7) — "
              "sin θ ≈ θ dans ce régime. Un grand écart trahit une f qui "
              "n'écrit pas −sin(θ) : relis la réduction.")
_msg_grand = ("Grand angle : depuis θ₀ = 2.5, la série RK4 (Δt = 0.001, "
              "n = 4000, t = 4 s) doit S'ÉCARTER de l'oscillateur linéaire — "
              "|θ(4) − 2.5·cos 4| ≥ 0.3 (mesuré 0.427, θ(4) = −2.0612 contre "
              "−1.6341) : la période s'allonge, c'est le SIN. Si ton écart "
              "vaut ~0, ta f a été linéarisée en −θ : remets y[1] et "
              "−sin(y[0]) dans le tableau de dérivées.")
_msg_energie = ("L'énergie E = ½ω² + 1 − cos θ doit rester identique sur la "
                "série du grand angle : |E(fin)/E₀ − 1| ≤ 1e-9 (mesuré 1.3e-15, "
                "E₀ = 1.8011436155469336). Le miroir d'Euler mesuré hors leçon : "
                "+4.829e-02 à Δt = 0.05, n = 20 depuis (0.5, 0) des quatre "
                "ordres de grandeur au-dessus. Une dérive d'énergie : RK4 "
                "recopié truffé de coquilles (pentes non chaînées, pondération "
                "fausse) — reprends-le du Chapitre 6, ligne par ligne.")


def _energie(y):
    return 0.5 * float(y[1]) ** 2 + 1.0 - math.cos(float(y[0]))


def _pas_oracle(y, dt):
    """Oracle indépendant : UN pas RK4 sur f = [ω, −sin θ], en flottants purs."""
    th, w = float(y[0]), float(y[1])
    k1 = np.array([w, -math.sin(th)])
    p = np.array([th, w]) + dt / 2.0 * k1
    k2 = np.array([p[1], -math.sin(p[0])])
    p = np.array([th, w]) + dt / 2.0 * k2
    k3 = np.array([p[1], -math.sin(p[0])])
    p = np.array([th, w]) + dt * k3
    k4 = np.array([p[1], -math.sin(p[0])])
    return np.array([th, w]) + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0


try:
    ident = pendule_pas(np.array([0.7, -2.0]), 0.0)
    _chk("dt = 0 : identité exacte (tableau)",
         np.array_equal(np.asarray(ident, dtype=float), np.array([0.7, -2.0])),
         _msg_nul)

    got = np.asarray(pendule_pas(np.array([0.5, 0.0]), 0.25), dtype=float)
    oracle = _pas_oracle(np.array([0.5, 0.0]), 0.25)
    _chk("pas figé : (0.5, 0) dt = 0.25 == oracle RK4 = (0.48508657048226594, "
         "−0.11875738207445709) (atol 1e-12)",
         got.shape == (2,) and bool(np.allclose(got, oracle, rtol=0.0, atol=1e-12)) \
         and math.isclose(float(got[0]), 0.48508657048226594, rel_tol=1e-9, abs_tol=1e-12),
         _msg_pas)

    redu_ok = True
    for th0, w0 in ((0.9, 0.4), (-1.2, 0.8)):
        yun = np.asarray(pendule_pas(np.array([th0, w0]), 0.001), dtype=float)
        redu_ok = redu_ok and yun.shape == (2,) \
            and abs(float(yun[0]) - (th0 + 0.001 * w0)) <= 2e-6
    _chk("réduction correcte : θ⁺ ≈ θ + ω·dt à dt = 0.001 (atol 2e-6, 2 états figés)",
         redu_ok, _msg_redu)

    ser = np.array([0.01, 0.0])
    for _ in range(200):
        ser = np.asarray(pendule_pas(ser, 0.01), dtype=float)
    ecart_petit = abs(float(ser[0]) - 0.01 * math.cos(2.0))
    _chk("petit angle ≈ linéaire : |θ(2) − 0.01·cos 2| ≤ 1e-5 (mesuré 1.07e-7)",
         ecart_petit <= 1e-5, _msg_petit)

    yg = np.array([2.5, 0.0])
    for _ in range(4000):
        yg = np.asarray(pendule_pas(yg, 0.001), dtype=float)
    ecart_grand = abs(float(yg[0]) - 2.5 * math.cos(4.0))
    _chk("grand angle ≠ linéaire : |θ(4) − 2.5·cos 4| ≥ 0.3 (mesuré 0.427)",
         ecart_grand >= 0.3, _msg_grand)

    E0 = _energie(np.array([2.5, 0.0]))
    derive = abs(_energie(yg) / E0 - 1.0)
    _chk("énergie fiable : |E(fin)/E₀ − 1| ≤ 1e-9 sur la série (mesuré 1.3e-15)",
         derive <= 1e-9, _msg_energie)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
