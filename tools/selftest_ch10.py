#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 10.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. un Crank-Nicolson SANS le facteur ½ (A = I + iΔtH au lieu de
     I + iΔtH/2) : les coefficients sont faux (|off_c[0]| = Δt·a au lieu de
     Δt·a/2) et l'état dérive de la référence (max|ψ − ψ_ref| =
     0.33262129727375034 après 200 pas) — le message d'échec porte le
     mot « DEMI » ;
  B. une transmission à BRANCHES MÉLANGÉES (sinh POUR TOUT E > 0) :
     T(2.0, 1.0, 1.0) = 0.681170860140864 au lieu de 0.8912972171417729 —
     le message d'échec porte le mot « BRANCHE ».

Usage : python3 tools/selftest_ch10.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

CN_SANS_DEMI = """
import numpy as np

def paquet_gaussien(x0, sigma0, p0, dx, N):
    i = np.arange(N)
    x = i * dx
    g = np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x)
    psi = g.copy()
    psi[0] = 0.0
    psi[-1] = 0.0
    psi = psi / np.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    return psi

def norme(psi, dx):
    return float(np.sqrt(np.sum(np.abs(psi) ** 2) * dx))

def hamiltonien(V, dx):
    N = V.shape[0]
    a = 1.0 / (2.0 * dx * dx)
    H = np.zeros((N, N), dtype=float)
    H += np.diag(2.0 * a + V)
    H += np.diag(np.full(N - 1, -a), 1)
    H += np.diag(np.full(N - 1, -a), -1)
    return H

def euler_pas(psi, H, dt):
    return psi - 1j * dt * (H @ psi)

def cn_coeffs(V, dx, dt):
    # ← le facteur DEMI a SAUTÉ : diag = 1 + iΔt·(2a + V) et
    #   off = −iΔt·a (au lieu de /2) — on résout A = I + iΔtH, une AUTRE
    #   équation : l'état dérive de la référence (0.33262129727375034
    #   après 200 pas).
    N = V.shape[0]
    a = 1.0 / (2.0 * dx * dx)
    diag_c = 1.0 + 1j * dt * (2.0 * a + V)
    off_c = (-1j * dt * a) * np.ones(N - 1, dtype=complex)
    return diag_c, off_c

def pas_cn(psi, diag_c, off_c):
    N = diag_c.shape[0]
    sub = off_c
    rhs = np.zeros(N, dtype=complex)
    rhs += diag_c.conj() * psi
    rhs[:-1] += (-off_c) * psi[1:]
    rhs[1:] += (-off_c) * psi[:-1]
    cp = np.zeros(N - 1, dtype=complex)
    dp = np.zeros(N, dtype=complex)
    denom = diag_c[0]
    cp[0] = off_c[0] / denom
    dp[0] = rhs[0] / denom
    for k in range(1, N):
        denom = diag_c[k] - sub[k - 1] * cp[k - 1]
        if k < N - 1:
            cp[k] = off_c[k] / denom
        dp[k] = (rhs[k] - sub[k - 1] * dp[k - 1]) / denom
    sol = np.zeros(N, dtype=complex)
    sol[-1] = dp[-1]
    for k in range(N - 2, -1, -1):
        sol[k] = dp[k] - cp[k] * sol[k + 1]
    return sol
"""

TRANSMISSION_MELANGEE = """
import math
import numpy as np

def paquet_gaussien(x0, sigma0, p0, dx, N):
    i = np.arange(N)
    x = i * dx
    g = np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x)
    psi = g.copy()
    psi[0] = 0.0
    psi[-1] = 0.0
    psi = psi / np.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    return psi

def norme(psi, dx):
    return float(np.sqrt(np.sum(np.abs(psi) ** 2) * dx))

def hamiltonien(V, dx):
    N = V.shape[0]
    a = 1.0 / (2.0 * dx * dx)
    H = np.zeros((N, N), dtype=float)
    H += np.diag(2.0 * a + V)
    H += np.diag(np.full(N - 1, -a), 1)
    H += np.diag(np.full(N - 1, -a), -1)
    return H

def evolution_spectrale(H, psi0, t):
    vals, vecs = np.linalg.eigh(H)
    c = vecs.conj().T @ psi0
    return vecs @ (np.exp(-1j * vals * t) * c)

def transmission(E, V0, a):
    # ← les DEUX branches sont MÉLANGÉES : sinh POUR TOUT E > 0
    #   (au lieu de sinh pour E < V₀ et sin pour E > V₀) :
    #   T(2.0, 1.0, 1.0) = 0.681170860140864 au lieu de
    #   0.8912972171417729.
    if E <= 0.0:
        return 0.0
    kap = math.sqrt(2.0 * abs(E - V0))
    return 1.0 / (1.0 + (V0 * V0) * math.sinh(kap * a) ** 2
                  / (4.0 * E * abs(E - V0)))

def masse_droite(psi, dx, i_seuil):
    return float(np.sum(np.abs(psi[i_seuil:]) ** 2) * dx)
"""


def charger(p):
    return pathlib.Path(p).read_text(encoding="utf-8")


def executer(code, ns, nom_fichier):
    exec(compile(code, nom_fichier, "exec"), ns)


def rejouer(ref_code, ref_nom, harness_code, harness_nom):
    ns = {"__name__": "__main__"}
    executer(ref_code, ns, ref_nom)
    executer(harness_code, ns, harness_nom)
    return ns["resultats"]


def rapport(resultats, titre):
    echecs = [t for t in resultats if not t["ok"]]
    print(f"[{titre}] {len(resultats) - len(echecs)}/{len(resultats)} tests OK")
    for t in resultats:
        symbole = "✔" if t["ok"] else "✖"
        ligne = f"   {symbole} {t['nom']}"
        if not t["ok"] and t["message"]:
            ligne += "  → " + t["message"][:90]
        print(ligne)
    return not echecs


def chemin_produit(u):
    """Les chemins du JSON sont relatifs à app/ (browser). Pour les outils : depuis RACINE."""
    return RACINE / u.replace("../", "")


def controler_negatif(code_fautif, harnais_path, attendu, libelle):
    ns = {"__name__": "__main__"}
    try:
        executer(code_fautif, ns, libelle)
        executer(charger(harnais_path), ns, harnais_path.name)
    except Exception:
        traceback.print_exc()
        print(f"[{libelle}] ERREUR INTERNE — le contrôle négatif s'est arrêté anormalement")
        return False
    falaises = [t for t in ns["resultats"] if not t["ok"]]
    if not falaises:
        print(f"[{libelle}] ÉCHEC DU CONTROLE : la solution fautive n'a pas été détectée")
        return False
    msg = " ".join(t["message"] for t in falaises)
    if attendu not in msg:
        print(f"[{libelle}] message pédagogique manquant : " + repr(msg[:200]))
        return False
    print(f"[{libelle}] OK : {len(falaises)} échec(s) détecté(s), message « {attendu} » affiché.")
    return True


def main():
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch10.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch10_{lec['id']}_ref.py"
        harness_code = charger(chemin_produit(lec["harness"]))
        try:
            resultats = rejouer(
                charger(RACINE / nom_ref),
                nom_ref,
                harness_code,
                lec["harness"].split("/")[-1],
            )
        except Exception:
            traceback.print_exc()
            print(f"[ch10/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch10/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : Crank-Nicolson SANS le facteur ½ (A = I + iΔtH).
    if not controler_negatif(
        CN_SANS_DEMI,
        RACINE / "content" / "lecons" / "ch10_l4_tests.py",
        "DEMI",
        "controle-negatif A (Crank-Nicolson sans le facteur demi)",
    ):
        tout_ok = False

    # Contrôle négatif B : transmission à branches mélangées (sinh pour
    # tout E > 0) — invisible sous la barrière, démasqué au-dessus.
    if not controler_negatif(
        TRANSMISSION_MELANGEE,
        RACINE / "content" / "lecons" / "ch10_l5_tests.py",
        "BRANCHE",
        "controle-negatif B (branches de transmission mélangées)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 10 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
