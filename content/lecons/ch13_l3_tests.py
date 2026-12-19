# --- Suite de validation Ch.13/L3 « Le profilage » ---
import cProfile
import pstats

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def profil(f)` et `def ncalls_de(stats, nom)` : "
              "la suite ne peut pas s'exécuter.")
_msg_temoins = ("Les témoins : profil(boucle) doit rapporter ncalls inter == 12 "
                "ET ncalls boucle == 1 — le COMPTE est exact, quel que soit le "
                "fichier du code (<exec> dans le sandbox, <string> ailleurs). "
                "Recette : cProfile.Profile() + enable() + f() + disable() + "
                "pstats.Stats(pr), puis somme des nc des entrées dont le NOM "
                "(3e élément de la clé) == nom cherché.")
_msg_arbre = ("L'arbre d'appels : externe → milieu (×3) → inter (×2) doit "
              "rapporter inter == 6, milieu == 3, externe == 1 — l'arbre se "
              "lit du plus profond au plus haut : chaque appel NEST PAS une "
              "abstraction floue, c'est un compteur. Si inter ne vaut pas 6, "
              "tu comptes les appels directs seulement (ou tu prends cc au "
              "lieu de nc).")
_msg_nom = ("La recherche par nom : ncalls_de(profil(lambda: None), "
            "\"absente\") == 0 ET le type rendu par profil est bien "
            "pstats.Stats — ncalls_de cherche PAR NOM DE FONCTION, pas par "
            "fichier : une entrée manquante rend 0, une entrée présente est "
            "trouvée quel que soit le filename.")
_msg_somme = ("La somme des doublons : a → inter ×3, b → inter ×4, enveloppe "
              "→ a puis b : ncalls_de(st, \"inter\") == 7 == 3+4 — une "
              "fonction appelée depuis DEUX endroits additionne ses compteurs. "
              "Si tu rends 3 ou 4 (la dernière entrée seulement), tu as "
              "écrasé au lieu de sommer.")
_msg_reel = ("Le profileur est réel : cProfile et pstats s'importent, "
             "profil(lambda: None) rend bien un pstats.Stats, et "
             "total_calls >= 1 — le bac-à-sable profile VRAIMENT (sonde "
             "documentée : un témoin à 12 appels internes rapporte ncalls 12 "
             "exactement). Si pstats.Stats échoue, tu as rendu le Profileur "
             "brut au lieu de l'habiller.")
_msg_compteur = ("Le compteur prime : pour CHAQUE entrée (fichier, ligne, "
                 "nom), (cc, nc, tt, ct, cb) du profil, tt >= 0.0, ct >= 0.0, "
                 "nc >= 1, ET ncalls inter re-vérifié == 12 — les SECONDES "
                 "(tottime, cumtime) sont l'opinion de la machine : elles "
                 "changent à chaque exécution et ne se recopient JAMAIS ; le "
                 "COMPTEUR, lui, se recopie.")


# ---- témoins (FOURNIS aussi dans le départ, redéfinis pour l'autonomie) ----
def inter():
    return 1


def boucle():
    for j in range(12):
        inter()


def milieu():
    for q in range(2):
        inter()


def externe():
    for j in range(3):
        milieu()


def a_trois():
    for j in range(3):
        inter()


def b_quatre():
    for j in range(4):
        inter()


def enveloppe():
    a_trois()
    b_quatre()


try:
    st = profil(boucle)
    _chk("le témoin simple : ncalls inter == 12, boucle == 1",
         ncalls_de(st, "inter") == 12 and ncalls_de(st, "boucle") == 1,
         _msg_temoins)

    st2 = profil(externe)
    _chk("l'arbre d'appels : inter == 6, milieu == 3, externe == 1",
         ncalls_de(st2, "inter") == 6 and ncalls_de(st2, "milieu") == 3
         and ncalls_de(st2, "externe") == 1, _msg_arbre)

    st3 = profil(lambda: None)
    _chk("la recherche par nom : absent → 0, type pstats.Stats",
         ncalls_de(st3, "absente") == 0
         and isinstance(st3, pstats.Stats), _msg_nom)

    st4 = profil(enveloppe)
    _chk("la somme des doublons : a(×3) + b(×4) → inter == 7",
         ncalls_de(st4, "inter") == 7, _msg_somme)

    _chk("le profileur est réel : cProfile/pstats importés, total_calls >= 1",
         getattr(st3, "total_calls", 0) >= 1, _msg_reel)

    tout_positif = all(tt >= 0.0 and ct >= 0.0 and nc >= 1
                       for (fichier, ligne, nom), (cc, nc, tt, ct, cb)
                       in st.stats.items())
    _chk("le compteur prime : tuples (cc, nc, tt, ct, cb) bien formés "
         "(tt ≥ 0, ct ≥ 0, nc ≥ 1) et inter == 12 re-vérifié",
         tout_positif and ncalls_de(st, "inter") == 12, _msg_compteur)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
