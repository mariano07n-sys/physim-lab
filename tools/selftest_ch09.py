#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 9.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. un facteur d'amplification SANS le facteur 4 (G = 1 − 2r·sin²(β/2) :
     G(0.25, π) = 0.5 au lieu de 0.0, G(0.45, π/3) = 0.775 au lieu de
     0.55 — le message d'échec porte le mot « AMPLIFICATION ») ;
  B. un diagnostic CFL au seuil ÉLARGI (verdict_onde "stable" si C ≤ 1.05)
     ET au g_pire_onde ÉCRASÉ à 1.0 : invisible aux valeurs par défaut
     (C = 0.9 → g_pire = 1.0 de toute façon), il est démasqué par le
     miroir C = 1.05 — le message d'échec porte le mot « CFL ».

Usage : python3 tools/selftest_ch09.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

FACTEUR_SANS_QUATRE = """
import math
import numpy as np

def mode_sin(k, N):
    i = np.arange(N + 2)
    return np.sin(np.pi * k * i / (N + 1.0))

def pas_diffusion(u, r):
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s

def facteur_amplification(r, beta):
    # ← le facteur 4 a SAUTÉ : G = 1 − 2r·sin²(β/2) — le FACTEUR
    #   D'AMPLIFICATION est faux : G(0.25, π) = 0.5 au lieu de 0.0,
    #   G(0.45, π/3) = 0.775 au lieu de 0.55, et la frontière glisse.
    return 1.0 - 2.0 * r * math.sin(beta / 2.0) ** 2

def croissance_mode(k, r, n, N):
    u0 = mode_sin(k, N)
    u = np.array(u0, dtype=float)
    for _ in range(int(n)):
        u = pas_diffusion(u, r)
    return float(np.abs(u).max()) / float(np.abs(u0).max())
"""

DIAGNOSTIC_ELARGI = """
import math
import numpy as np

R_DEFI = 0.45
C_DEFI = 0.9
N_PAS_DEFI = 200
NX_DEFI = 48
SIGMA_DEFI = 3.0

def pas_diffusion(u, r):
    s = np.array(u, dtype=float).copy()
    s[1:-1] = u[1:-1] + r * (u[:-2] - 2.0 * u[1:-1] + u[2:])
    return s

def pas_onde(u_avant, u_actuel, C):
    s = np.array(u_actuel, dtype=float).copy()
    s[1:-1] = (2.0 * u_actuel[1:-1] - u_avant[1:-1]
               + C ** 2 * (u_actuel[:-2] - 2.0 * u_actuel[1:-1] + u_actuel[2:]))
    return s

def rho_onde(C, beta):
    a = 2.0 - 4.0 * C * C * math.sin(beta / 2.0) ** 2
    if abs(a) <= 2.0:
        return 1.0
    return abs(a) / 2.0 + math.sqrt(a * a / 4.0 - 1.0)

def energie_onde(u_avant, u_actuel, dx, dt, C):
    v = (np.asarray(u_actuel, dtype=float) - np.asarray(u_avant, dtype=float)) / dt
    cin = 0.5 * dx * float(np.sum(v * v))
    pot = (C * C * dx / (2.0 * dt * dt)) * float(
        np.sum(np.diff(u_actuel) * np.diff(u_avant)))
    return cin + pot

def diagnostic_cfl(r=R_DEFI, C=C_DEFI, n_pas=N_PAS_DEFI):
    # ← le seuil du verdict a été ÉLARGI (C ≤ 1.05) et le g_pire_onde
    #   ÉCRASÉ à 1.0 : aux valeurs par défaut (C = 0.9 → 1.0) ça passe,
    #   mais le miroir C = 1.05 — la vraie frontière CFL est C ≤ 1.0 —
    #   passe pour stable.
    u0 = np.exp(-0.5 * ((np.arange(NX_DEFI + 2) - (NX_DEFI + 1) / 2.0) ** 2)
                / SIGMA_DEFI ** 2)
    u0[0] = 0.0
    u0[-1] = 0.0
    max0 = float(np.abs(u0).max())
    fin = u0.copy()
    for _ in range(int(n_pas)):
        fin = pas_diffusion(fin, r)
    u_av, u_ac = u0.copy(), u0.copy()
    for _ in range(int(n_pas)):
        u_av, u_ac = u_ac, pas_onde(u_av, u_ac, C)
    g_pire_ch = max(abs(1.0 - 4.0 * r
                        * math.sin(math.pi * k / (NX_DEFI + 1.0) / 2.0) ** 2)
                    for k in range(1, NX_DEFI + 1))
    dx = 1.0 / (NX_DEFI + 1.0)
    return {
        "r": r,
        "C": C,
        "n_pas": n_pas,
        "g_pire_chaleur": float(g_pire_ch),
        "g_pire_onde": 1.0,
        "amplitude_chaleur": float(np.abs(fin).max()) / max0,
        "amplitude_onde": float(np.abs(u_ac).max()) / max0,
        "energie_onde": (float(energie_onde(u_av, u_ac, dx, C * dx, C))
                         / float(energie_onde(u0, u0, dx, C * dx, C))),
        "verdict_chaleur": "stable" if r <= 0.5 else "instable",
        "verdict_onde": "stable" if C <= 1.05 else "instable",
    }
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
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch09.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch9_{lec['id']}_ref.py"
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
            print(f"[ch9/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch9/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : facteur d'amplification SANS le facteur 4.
    if not controler_negatif(
        FACTEUR_SANS_QUATRE,
        RACINE / "content" / "lecons" / "ch9_l3_tests.py",
        "AMPLIFICATION",
        "controle-negatif A (facteur d'amplification sans le facteur 4)",
    ):
        tout_ok = False

    # Contrôle négatif B : diagnostic CFL au seuil élargi (C ≤ 1.05) et
    # g_pire_onde écrasé à 1.0 — démasqué par le miroir C = 1.05.
    if not controler_negatif(
        DIAGNOSTIC_ELARGI,
        RACINE / "content" / "lecons" / "ch9_defi_tests.py",
        "CFL",
        "controle-negatif B (seuil CFL élargi + g_pire écrasé)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 9 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
