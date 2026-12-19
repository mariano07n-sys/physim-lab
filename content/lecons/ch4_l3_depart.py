import numpy as np

def ajoute(a, b, out=None):
    """a + b sans allocation inutile.
    - out=None : alloue le résultat avec np.empty_like(a) ;
    - out fourni : écrit le résultat DANS out (aucune allocation) et renvoie out lui-même."""
    # TODO : np.empty_like(a) si out est None, puis np.add(a, b, out=out) ; return out
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
a = np.array([1.0, 2.0, 3.0])
b = np.array([10.0, 20.0, 30.0])
print("out=None :", ajoute(a, b))

c = np.zeros(3)
retour = ajoute(a, b, out=c)
print("out fourni :", c, " — même objet que le retour ?", retour is c)
