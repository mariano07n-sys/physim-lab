# --- Suite de validation Ch.16/L4 « Ordre observé et somme compensée » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_ratio = ("Le rapport de convergence e(dt, n)/e(dt/2, 2n) à λ=5, dt=0.01, n=100 : "
              "explicite 1.9699300704133687, rk4 16.337131764800457, implicite "
              "2.028282301343999 — même temps final T = 1.")
_msg_ord = ("L'ordre observé log₂(ratio) à λ=5, dt=0.01, n=100 : explicite 0.9781444170631268, "
            "rk4 4.030082813259511, implicite 1.0202584641780166 — on retrouve 1, 4 et 1.")
_msg_ord2 = ("Ordres observés sur d'autres pas : (λ=5, dt=0.1, n=10) → 0.6918114872843903 / "
             "4.305593472307281 / 1.1460723969436792 ; (λ=2, dt=0.05, n=40) → "
             "0.9734017194569802 / 4.060221387138829 / 1.0217756847671047.")
_msg_nai = ("La somme naïve, gauche à droite : [1e16, 1.0, −1e16] → 0.0 (le 1 est avalé), "
            "[1e100, 1.0, 1.0, −1e100] → 0.0, [0.1]×10 → 0.9999999999999999, "
            "[1.0, 1e−16, 1.0, −1.0] → 1.0.")
_msg_neu = ("La somme compensée de Neumaier : [1e16, 1.0, −1e16] → 1.0, "
            "[1e100, 1.0, 1.0, −1e100] → 2.0, [0.1]×10 → 1.0, [1.0, 1e−16, 1.0, −1.0] → 1.0 — "
            "égale à math.fsum AU BIT sur les quatre témoins.")

try:
    _chk("ratio de convergence (5, 0.01, 100) : 1.9699 / 16.3371 / 2.0283",
         abs(ratio_convergence(5, 0.01, 100, "explicite") - 1.9699300704133687) < 1e-12
         and abs(ratio_convergence(5, 0.01, 100, "rk4") - 16.337131764800457) < 1e-10
         and abs(ratio_convergence(5, 0.01, 100, "implicite") - 2.028282301343999) < 1e-12, _msg_ratio)

    _chk("ordre observé (5, 0.01, 100) : 0.9781 / 4.0301 / 1.0203",
         abs(ordre_observe(5, 0.01, 100, "explicite") - 0.9781444170631268) < 1e-12
         and abs(ordre_observe(5, 0.01, 100, "rk4") - 4.030082813259511) < 1e-11
         and abs(ordre_observe(5, 0.01, 100, "implicite") - 1.0202584641780166) < 1e-12, _msg_ord)

    _chk("ordre observé : gros pas et autre λ",
         abs(ordre_observe(5, 0.1, 10, "explicite") - 0.6918114872843903) < 1e-12
         and abs(ordre_observe(5, 0.1, 10, "rk4") - 4.305593472307281) < 1e-11
         and abs(ordre_observe(5, 0.1, 10, "implicite") - 1.1460723969436792) < 1e-12
         and abs(ordre_observe(2, 0.05, 40, "explicite") - 0.9734017194569802) < 1e-12
         and abs(ordre_observe(2, 0.05, 40, "rk4") - 4.060221387138829) < 1e-11
         and abs(ordre_observe(2, 0.05, 40, "implicite") - 1.0217756847671047) < 1e-12, _msg_ord2)

    xs1 = [1e16, 1.0, -1e16]
    xs2 = [1e100, 1.0, 1.0, -1e100]
    xs3 = [0.1] * 10
    xs4 = [1.0, 1e-16, 1.0, -1.0]
    _chk("somme naïve : les 4 témoins 0.0 / 0.0 / 0.9999999999999999 / 1.0",
         somme_naive(xs1) == 0.0 and somme_naive(xs2) == 0.0
         and somme_naive(xs3) == 0.9999999999999999 and somme_naive(xs4) == 1.0, _msg_nai)

    _chk("Neumaier : 1.0 / 2.0 / 1.0 / 1.0 et == math.fsum",
         somme_neumaier(xs1) == 1.0 and somme_neumaier(xs2) == 2.0
         and somme_neumaier(xs3) == 1.0 and somme_neumaier(xs4) == 1.0
         and all(somme_neumaier(xs) == math.fsum(xs) for xs in (xs1, xs2, xs3, xs4)), _msg_neu)

    _msg_coh = ("Cohérence : 2^ordre_observe == ratio_convergence au flottant près, et les "
                "rapports sont > 1 (l'erreur décroît quand le pas est divisé par deux) — "
                "vrai pour les trois méthodes et les trois configurations.")
    coh_ok = True
    for (lam, dt, n) in ((5, 0.01, 100), (5, 0.1, 10), (2, 0.05, 40)):
        for m in ("explicite", "rk4", "implicite"):
            r_ = ratio_convergence(lam, dt, n, m)
            o_ = ordre_observe(lam, dt, n, m)
            if not (r_ > 1.0 and abs(2.0 ** o_ - r_) < 1e-10 * r_):
                coh_ok = False
    _chk("cohérence : 2^ordre == ratio et ratio > 1", coh_ok, _msg_coh)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
