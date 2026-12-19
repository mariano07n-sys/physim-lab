import numpy as np

def taylor_exp(x, n):
    """Polynôme de Maclaurin de exp, ordre n : somme des x^k / k! pour k = 0..n."""
    # TODO : accumulation s += x**k / k!
    ...

def taylor_sin(x, n):
    """Ordre n : somme alternée des termes impairs x**(2j+1) / (2j+1)!."""
    ...

# Zone de tests locale
print("Maclaurin exp(1), n=10 :", taylor_exp(1.0, 10), " (attendu : ≈ 2.7182818)")
print("Maclaurin sin(1), n=9 :", taylor_sin(1.0, 9), " (attendu : ≈ 0.8414710)")
