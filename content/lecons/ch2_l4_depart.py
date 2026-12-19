import numpy as np

def derivee_num(f, x, h):
    """Dérivée numérique centrée (leçon 1) : (f(x+h) − f(x−h)) / (2h)."""
    # Recopie ta solution validée de la leçon 1 ici.
    ...

def erreur_totale(f, f_exact, x, h):
    """|dérivée numérique centrée − dérivée exacte| pour le pas h."""
    # f_exact : fonction qui renvoie la dérivée exacte
    #   (ex. pour exp : f_exact = np.exp ; pour cos : f_exact = lambda t: -np.sin(t))
    ...

# Zone de tests locale — observe le U !
f_exacte_exp = np.exp
for h in (1e-1, 1e-4, 1e-8, 1e-14):
    print(f"h = {h:g}  →  erreur = {erreur_totale(np.exp, f_exacte_exp, 1.0, h):.3e}")
