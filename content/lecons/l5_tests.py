# --- Suite de validation : Leçon 5 « Itérer : les modes propres dominent » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_shape = "Tu renvoies n états : il faut n+1 lignes — l'état INITIAL compte dans la trajectoire."
_msg_oracle = ("Chaque itération consomme le résultat précédent. "
               "Le test np.linalg.matrix_power sert d'oracle : si tu diverges, "
               "relis ta boucle (chaque état doit être multiplié par A).")

def _verif(x0, A, n):
    t = np.asarray(evolue(x0, A, n), dtype=float)
    ok_shape = t.ndim == 2 and t.shape == (n + 1, len(x0))
    ok_debut = ok_shape and np.allclose(t[0], x0, rtol=0.0, atol=1e-12)
    ok_pas1 = ok_shape and np.allclose(t[1], np.asarray(A) @ np.asarray(x0, dtype=float),
                                      rtol=1e-9, atol=1e-12)
    ok_oracle = True
    for k in (5, 17):
        ref = np.linalg.matrix_power(np.asarray(A), k) @ np.asarray(x0, dtype=float)
        if not np.allclose(t[k], ref, rtol=1e-9, atol=1e-9):
            ok_oracle = False
    return t, ok_shape, ok_debut, ok_pas1, ok_oracle

rng = np.random.default_rng(42)
x0a = rng.uniform(-2.0, 2.0, size=3)
Aa = rng.uniform(-1.0, 1.0, size=(3, 3))
_, ok_s, ok_d, ok_1, ok_o = _verif(x0a, Aa, 20)
_chk("forme (n+1, d) — cas 3×3", ok_s, _msg_shape)
_chk("trajectoire[0] = x0", ok_d, _msg_shape)
_chk("trajectoire[1] = A @ x0", ok_1, _msg_oracle)
_chk("trajectoire[5] et [17] ≡ matrix_power (oracle)", ok_o, _msg_oracle)

x0b = np.array([1.0, 1.0])
Ab = np.array([[1.1, 0.0], [0.0, 0.5]])
tb, _, _, _, _ = _verif(x0b, Ab, 100)
if ok_s:
    ratio = abs(tb[100][1] / tb[100][0])
    _chk("mode dominant : direction finale ≈ e₁ (ratio ≤ 1e-6)",
         np.allclose(ratio, 0.0, rtol=0.0, atol=1e-6),
         "Le mode de plus grand |λ| ne meurt jamais : si le ratio ne tombe pas, "
         "relis ta boucle d'itération — chaque état doit être multiplié par A.")

# Consistance avec le mini-défi : direction finale ≈ ratio du vecteur propre dominant
Ad = np.array([[1.02, 0.30], [0.10, 0.95]])
w, V = np.linalg.eig(Ad)
i_dom = int(np.argmax(np.abs(w)))
ratio_ref = float(np.real(V[1, i_dom]) / np.real(V[0, i_dom]))
td, _, _, _, _ = _verif(np.array([1.0, 0.0]), Ad, 200)
if ok_s:
    ratio_sim = float(td[200][1] / td[200][0])
    _chk("théorie du mode dominant : direction finale ≈ vecteur propre dominant (± 2e-2)",
         np.allclose(ratio_sim, ratio_ref, rtol=0.0, atol=2e-2),
         "Après assez d'itérations, la trajectoire s'aligne sur le vecteur propre dominant "
         "(théorème des modes) — compare à la leçon 3.")
