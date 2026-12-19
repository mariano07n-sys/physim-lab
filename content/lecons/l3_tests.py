# --- Suite de validation : Leçon 3 « Valeurs et vecteurs propres » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

def _residus(A, w, V):
    """Worst-case ‖A v − λ v‖ sur tous les modes (les vecteurs sont en colonnes)."""
    A = np.asarray(A)
    r = []
    for i in range(A.shape[0]):
        r.append(float(np.linalg.norm(A @ V[:, i] - w[i] * V[:, i])))
    return max(r)

_msg_col = ("np.linalg.eig renvoie les vecteurs en COLONNES : V[:, i], pas V[i]. "
            "Ligne i et colonne i sont deux objets différents.")
_msg_ordre = ("eig() ne garantit pas un ordre particulier des valeurs propres : "
              "compare par ensemble trié (par module), pas position à position.")

# Test 1 : matrice diagonale simple — modes via résidus
Ad = np.diag([2.0, 3.0])
wd, Vd = modes(Ad)
wd = np.asarray(wd)
Vd = np.asarray(Vd)
_chk("modes(diag(2,3)) : résidus ‖Av − λv‖ ≤ 1e-10",
     np.allclose(_residus(Ad, wd, Vd), 0.0, rtol=0.0, atol=1e-10), _msg_col)

# Test 2 : A = [[1,2],[2,1]] → spectre {3, −1}, comparaison par ensemble trié
As = np.array([[1.0, 2.0], [2.0, 1.0]])
ws, Vs = modes(As)
ws = np.asarray(ws)
Vs = np.asarray(Vs)
spectre_app = np.sort(np.abs(ws))
spectre_ref = np.sort(np.abs([3.0, -1.0]))
ok_res = np.allclose(_residus(As, ws, Vs), 0.0, rtol=0.0, atol=1e-10)
ok_spec = np.allclose(spectre_app, spectre_ref, rtol=1e-9, atol=1e-12)
_chk("modes([[1,2],[2,1]]) : résidus ≤ 1e-10", ok_res, _msg_col)
_chk("modes([[1,2],[2,1]]) : spectre ≈ {3, −1} (ordre libre)", ok_spec, _msg_ordre)

# Test 3 : symétrique aléatoire 3×3 — résidus ET spectre réel
rng = np.random.default_rng(42)
M = rng.uniform(-1.0, 1.0, size=(3, 3))
Asym = (M + M.T) / 2.0
w3, V3 = modes(Asym)
w3 = np.asarray(w3)
V3 = np.asarray(V3)
_chk("matrice symétrique aléatoire : résidus ≤ 1e-9",
     np.allclose(_residus(Asym, w3, V3), 0.0, rtol=0.0, atol=1e-9), _msg_col)
_chk("matrice symétrique aléatoire : spectre réel (|Im λ| ≤ 1e-10)",
     np.allclose(np.abs(w3.imag).max(), 0.0, rtol=0.0, atol=1e-10),
     "Pour une matrice symétrique, np.linalg.eigh évite les complexes indésirables "
     "et garantit un spectre réel.")

# Test 4 : valeur dominante de [[1,2],[2,1]] = 3.0
vd1 = valeur_dominante(As)
_chk("valeur_dominante([[1,2],[2,1]]) = 3.0", np.allclose(vd1, 3.0, rtol=1e-9, atol=1e-12),
     "La valeur dominante est celle de plus grand module. "
     "Utilise np.argmax(np.abs(w)) sur le tableau retourné par eig.")

# Test 5 : le module domine, pas la valeur signée
vd2 = valeur_dominante(np.diag([-5.0, 2.0]))
_chk("valeur_dominante(diag(-5,2)) = −5.0", np.allclose(vd2, -5.0, rtol=1e-9, atol=1e-12),
     "C'est la valeur de plus grand MODULE qui domine : |−5| > 2. "
     "Utilise np.abs(w) avant np.argmax.")

# Test 6 : matrice de rotation — λ = ± i, modules égaux à 1
R = np.array([[0.0, -1.0], [1.0, 0.0]])
vd3 = valeur_dominante(R)
_chk("valeur_dominante(rotation 90°) : module = 1 (λ = ± i)",
     bool(np.allclose(abs(complex(vd3)), 1.0)),
     "Sur la matrice de rotation, eig peut renvoyer des complexes : λ = ± i. "
     "Celui retourné doit avoir un MODULE de 1 — n'utilise pas directement "
     "les valeurs réelles sans np.abs/complex.")
