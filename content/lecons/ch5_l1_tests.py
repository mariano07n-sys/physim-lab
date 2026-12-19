# --- Suite de validation Ch.5/L1 « Le pas d'Euler » ---
import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = "Définis `def euler_pas(f, t, y, dt)` : la suite ne peut pas s'exécuter."
_msg_const = ("Sur une f CONSTANTE, Euler est exact : le pas = y + dt·f(t, y). "
              "Si ton résultat est plus PETIT que y, ton signe est inversé — Euler "
              "AJOUTE la pente multipliée par le pas (1.3 + 0.2·2.5 = 1.8).")
_msg_diffusion = ("Pour f(t, y) = −y le pas donne 2.0 + 0.05·(−2.0) = 1.9. Si tu obtiens "
                  "2.1, ton signe est inversé ; si tu obtiens 1.90243 ≈ l'exacte "
                  "2·e^-0.05, tu as implémenté un autre schéma (sera la leçon 2).")
_msg_temps = ("f(t, y) = 2t doit donner y + dt·(2t) : à t = 1.5 avec dt = 0.1, "
              "l'ajout vaut 0.3 QUEL QUE SOIT y (3.0 → 3.3 et 7.0 → 7.3). Si tu obtiens "
              "y + 3.0 tu as confondu t et dt ; si tes deux résultats sont égaux, f "
              "n'a pas reçu le temps en PREMIER argument.")
_msg_systeme = ("Le MÊME pas doit marcher sur un système : y = np.array([x, v]), "
                "f_osc renvoie np.array([v, -x]), et y + dt·f s'applique élément par "
                "élément → [1.0, -0.25], forme (2,). Si la forme change, tu "
                "converts ou déplies le tableau.")
_msg_nul = ("À dt = 0, le pas est l'identité : euler_pas renvoie y INCHANGÉ "
            "(même nature exacte — nombre ou tableau).")

try:
    c = euler_pas(lambda t, y: 2.5, 0.7, 1.3, 0.2)
    _chk("constante : euler_pas = y + dt·f = 1.8 exactement (atol 1e-12)",
         abs(float(np.asarray(c, dtype=float)) - 1.8) <= 1e-12, _msg_const)

    d = euler_pas(f_decroissance, 0.3, 2.0, 0.05)
    _chk("décroissance : 2.0 + 0.05·(−2.0) = 1.9 (l'exacte 2·e^-0.05 ≈ 1.90243 reste au-dessus)",
         abs(float(np.asarray(d, dtype=float)) - 1.9) <= 1e-12, _msg_diffusion)

    e1 = euler_pas(f_temps, 1.5, 3.0, 0.1)
    e2 = euler_pas(f_temps, 1.5, 7.0, 0.1)
    _chk("temps dans f : f(t, y) = 2t à t = 1.5 → y + 0.3 pour deux y distincts",
         abs(e1 - 3.3) <= 1e-12 and abs(e2 - 7.3) <= 1e-12, _msg_temps)

    sys1 = euler_pas(lambda t, y: np.array([y[1], -y[0]]), 0.0, np.array([1.0, 0.0]), 0.25)
    sys1 = np.asarray(sys1, dtype=float)
    _chk("système (ω = 1) : [1, 0] + 0.25·(v, −x) = [1.0, −0.25], forme (2,)",
         sys1.shape == (2,) and bool(np.allclose(sys1, [1.0, -0.25], rtol=0.0, atol=1e-15)),
         _msg_systeme)

    ident = euler_pas(f_decroissance, 1.0, 2.5, 0.0)
    idta = euler_pas(lambda t, y: np.array([y[1], -y[0]]), 0.0, np.array([0.7, -2.0]), 0.0)
    _chk("dt = 0 : identité exacte (scalaire ET tableau)",
         float(ident) == 2.5
         and np.asarray(idta, dtype=float).shape == (2,)
         and bool(np.array_equal(np.asarray(idta, dtype=float), [0.7, -2.0])),
         _msg_nul)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
