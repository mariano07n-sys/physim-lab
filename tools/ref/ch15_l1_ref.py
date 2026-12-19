# Référence Ch.15/L1 — solution parfaite

def familles():
    """Les quatre familles de critères du cahier des charges : physique,
    code, performance, honnetete."""
    return ("physique", "code", "performance", "honnetete")


def cahier_des_charges():
    """Les trois candidats notés sur les quatre familles (0..3).
    B échoue au code (la SVD dépasse le sandbox).
    C échoue à la performance (les sous-pas implicites).
    A (Barnes-Hut) satisfait toutes les familles (≥ 3 partout)."""
    return {
        "A": {
            "nom": "Barnes-Hut (N corps O(N log N))",
            "scores": {"physique": 3, "code": 3, "performance": 3, "honnetete": 3},
        },
        "B": {
            "nom": "Chaîne de spins TEBD",
            "scores": {"physique": 3, "code": 1, "performance": 3, "honnetete": 3},
        },
        "C": {
            "nom": "Intégrateur EDO raide",
            "scores": {"physique": 3, "code": 3, "performance": 1, "honnetete": 3},
        },
    }


def retenu(cahier):
    """Filtre les candidats dont TOUTES les familles sont ≥ 3."""
    fams = familles()
    return [c for c in sorted(cahier) if all(cahier[c]["scores"][f] >= 3 for f in fams)]


def ops_direct(n):
    """Le mur direct O(N²) : chaque corps contre tous les autres (n·(n−1))."""
    return n * (n - 1)


def gain_ops(n, ops_bh):
    """Le gain mesuré : ops_direct(n) / ops_bh."""
    return ops_direct(n) / ops_bh
