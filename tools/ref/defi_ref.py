# Référence mini-défi — solution parfaite
import numpy as np

A = np.array([[1.02, 0.30],
              [0.10, 0.95]])

w, V = np.linalg.eig(A)
i_dom = int(np.argmax(np.abs(w)))
i_am = int(np.argmin(np.abs(w)))
lam_dominant = float(np.real(w[i_dom]))
lam_amorti = float(np.real(w[i_am]))
v_dom = np.real(V[:, i_dom])
ratio_direction = float(v_dom[1] / v_dom[0])

x = np.array([1.0, 0.0])
for _ in range(300):
    x = A @ x
ratio_sim = float(x[1] / x[0])

anatomie = {
    "lambda_dominant": lam_dominant,
    "lambda_amorti": lam_amorti,
    "ratio_direction": ratio_direction,
    "coherent_avec_simulation": abs(ratio_sim - ratio_direction) < 0.05,
}
