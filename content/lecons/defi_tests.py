# --- Suite de validation : Mini-défi « Anatomie d'un système à deux modes » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

A = np.array([[1.02, 0.30],
              [0.10, 0.95]])

# Oracle indépendant
tr = float(np.trace(A))
det = float(np.linalg.det(A))
rac = float(np.sqrt(tr * tr - 4.0 * det))
lam_dom_ref = (tr + rac) / 2.0
lam_am_ref = (tr - rac) / 2.0
w, V = np.linalg.eig(A)
i_dom = int(np.argmax(np.abs(w)))
v_dom = np.real(V[:, i_dom])
ratio_ref = float(v_dom[1] / v_dom[0])

# Oracle de simulation (inépendant de l'apprenant)
x_or = np.array([1.0, 0.0])
for _ in range(200):
    x_or = A @ x_or
ratio_sim_ref = float(x_or[1] / x_or[0])

# Lecture du rendu de l'apprenant
d_v = anatomie() if callable(anatomie) else anatomie

_msg_cles = "Le dictionnaire doit contenir les 4 clés : lambda_dominant, lambda_amorti, ratio_direction, coherent_avec_simulation."
ok_cles = isinstance(d_v, dict) and all(k in d_v for k in
    ("lambda_dominant", "lambda_amorti", "ratio_direction", "coherent_avec_simulation"))
_chk("structure du rendu (4 clés)", ok_cles, _msg_cles)

if ok_cles:
    ld = float(d_v["lambda_dominant"])
    la = float(d_v["lambda_amorti"])
    rd = float(d_v["ratio_direction"])
    coh = d_v["coherent_avec_simulation"]

    _chk("types (float, float, float, bool)",
         isinstance(ld, float) and isinstance(la, float) and isinstance(rd, float)
         and isinstance(coh, (bool, np.bool_)),
         "Les trois premières clés doivent être des floats, la dernière un booléen. "
         "Attention : 3 (int) n'est pas 3.0 (float).")

    _chk("lambda_dominant ≈ 1.1617 (± 1e-3)",
         np.isclose(ld, lam_dom_ref, rtol=0.0, atol=1e-3),
         "Les lambdas sont soit échangés, soit hors cible. Astuce : np.linalg.eig(A) puis "
         "tri par np.abs — ou la formule Δ = (tr ± √(tr² − 4·det)) / 2.")

    _chk("lambda_amorti ≈ 0.8083 (± 1e-3) et lambda_dominant > lambda_amorti",
         np.isclose(la, lam_am_ref, rtol=0.0, atol=1e-3) and ld > la,
         "Le mode amorti a le PLUS PETIT module (|0.808| < |1.162|). "
         "Tes lambdas sont peut-être inversés.")

    _chk("ratio_direction ≈ 0.4723 (± 2e-2)",
         np.isclose(rd, ratio_ref, rtol=0.0, atol=2e-2),
         "Le ratio v2/v1 ne dépend ni du signe ni de la normalisation du vecteur : "
         "V[1, i_dom] / V[0, i_dom] avec i_dom = np.argmax(np.abs(w)).")

    _chk("coherent_avec_simulation : True",
         bool(coh) is True,
         "Wording : la clé doit valoir True (booléen), calculée lors de ta simulation.")

    if bool(coh):
        _chk("ta simulation (rejouée indépendamment) ≈ ratio_direction (± 0.05)",
             np.isclose(ratio_sim_ref, rd, rtol=0.0, atol=5e-2),
             "Simule x ← A @ x sur 200 pas (x0 quelconque non dégénéré, ex. (1, 0)) puis "
             "compare le ratio final à rd. S'ils diffèrent, ta valeur théorique ou ta "
             "mutation (boucle) est fautive.")

# Synthèse console (métadonnées du défi pour l'apprenant)
print("Valeurs de référence : λ_dom ≈ 1.1617 | λ_am ≈ 0.8083 | ratio ≈ 0.4723")
