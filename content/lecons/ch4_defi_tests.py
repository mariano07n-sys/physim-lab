# --- Suite de validation du défi Ch.4 « Le duel des implémentations » ---
import numpy as np
import time

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_struct = ('Le dictionnaire requis est duel = {"t_boucle": float, "t_vect": float, '
               '"t_dot": float, "ratio": float} — quatre nombres.')
_msg_valeurs = ("Tes trois implémentations doivent calculer le MÊME nombre : la suite "
                "compare chacune à n(n+1)(2n+1)/6 sur sa propre grille oracle. Un "
                "écart trop grand = une implémentation tronque, appelle la mauvaise "
                "grille ou renvoie autre chose qu'un nombre.")
_msg_plancher = ("Il existe un PLANCHER physique : t_boucle doit être ≥ 3e-3 s — "
                 "200 000 itérations de boucle Python ne peuvent pas être plus "
                 "rapides. Si tu es en dessous, tu n'as pas chronométré la vraie "
                 "boucle (bonne grille ? la bonne fonction ?).")
_msg_dominance = ("La boucle Python doit être la PLUS LENTE des trois (t_vect et "
                  "t_dot ≤ t_boucle). Si une variante NumPy « est plus lente », tu as "
                  "inversé les mesures ou chronométré deux fois la même fonction.")
_msg_ratio = ("ratio = t_boucle / min(t_vect, t_dot). Un ratio < 1 ⇒ numérateur et "
              "dénominateur inversés ; un ratio incohérent avec tes temps ⇒ il n'a "
              "pas été calculé à partir d'eux.")
_msg_bas = ("ratio ≥ 1.5 attendu (typiquement 50-200). En dessous : méthode fausse — "
            "même grille pour les trois, allocation HORS chrono, min sur 3 mesures.")
_msg_undef = ("Recopie `chrono` (leçon 4), définis duel_boucle / duel_vect / duel_dot "
              "et le dictionnaire `duel` : la suite ne peut pas s'exécuter.")

# --- Oracle INDÉPENDANT ---
N_O = 200_000
XS_O = np.arange(1.0, N_O + 1.0)
S_EXACT = float(N_O * (N_O + 1) * (2 * N_O + 1) // 6)   # somme entière exacte (< 2^53)

struct = (isinstance(duel, dict)
          and all(k in duel for k in ("t_boucle", "t_vect", "t_dot", "ratio"))
          and duel["t_boucle"] is not None and duel["t_vect"] is not None
          and duel["t_dot"] is not None and duel["ratio"] is not None)
_chk("structure du dictionnaire « duel » : 4 clés non None", struct, _msg_struct)

if struct:
    try:
        tb = float(duel["t_boucle"])
        tv = float(duel["t_vect"])
        td = float(duel["t_dot"])
        ra = float(duel["ratio"])
        conv = True
    except (TypeError, ValueError):
        conv = False
    _chk("types conformes (4 flottants)", conv, _msg_struct)

    if conv:
        positifs = tb > 0.0 and tv > 0.0 and td > 0.0
        _chk("temps strictement positifs", positifs,
             "Un temps de mesure doit être positif : chrono (leçon 4) renvoie des deltas perf_counter.")

        try:
            rb = float(duel_boucle(XS_O))
            rv = float(duel_vect(XS_O))
            rd = float(duel_dot(XS_O))
            eg = (abs(rb - S_EXACT) <= 1.0 and abs(rv - S_EXACT) <= 1.0
                  and abs(rd - S_EXACT) <= 1.0)
        except Exception:
            eg = False
        _chk("valeurs égales : les TROIS variantes donnent la somme exacte (N = 200 000)",
             bool(eg), _msg_valeurs)

        _chk("plancher physique : t_boucle ≥ 3e-3 s (200 000 itérations d'interpréteur)",
             tb >= 3e-3, _msg_plancher)

        _chk("dominance : t_vect ≤ t_boucle et t_dot ≤ t_boucle",
             (tv <= tb) and (td <= tb), _msg_dominance)

        denom = min(tv, td)
        coherent = abs(ra - tb / denom) <= 0.35 * max(ra, 1.0)
        _chk("cohérence du ratio : ratio ≈ t_boucle / min(t_vect, t_dot)", coherent,
             _msg_ratio)

        _chk("ratio plausible : ≥ 1.5 (typiquement 50-200)", ra >= 1.5, _msg_bas)
