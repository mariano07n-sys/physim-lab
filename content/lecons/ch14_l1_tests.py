# --- Suite de validation Ch.14/L1 « Le mur exponentiel » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def amplitudes(n)`, `def octets_etat(n)`, "
              "`def depasse(n, gib)` et `def facteur_qubit(n)` : la suite "
              "ne peut pas s'exécuter.")
_msg_ampl = ("Le compte des amplitudes est 2**n — la croissance "
             "EXPONENTIELLE par construction : 1024 à n = 10, 1048576 à "
             "n = 20, 1073741824 à n = 30, 1099511627776 à n = 40 (des "
             "INTS, la puissance ** est entière — chaque qubit ajouté "
             "DOUBLE l'espace). Un compte linéaire (n ou 16·n) rate le "
             "mur d'un facteur 2**n.")
_msg_octets = ("Le poids de l'état est 16·2**n octets — UNE amplitude "
               "complex128 = DEUX float64 = 16 octets, et le nombre "
               "d'amplitudes DOUBLE à chaque qubit (la croissance "
               "EXPONENTIELLE) : 16384 à n = 10, 16777216 à n = 20, "
               "17179869184 à n = 30, 34359738368 à n = 31. Une empreinte "
               "linéaire (16·n) rate le mur d'un facteur 2**(n−1) environ.")
_msg_gio = ("Le seuil est gib·1073741824 — 1 Gio = 2**30 = 1073741824 "
            "octets, un ENTIER exact : depasse(30, 16) est False AU BIT "
            "(16·2**30 == 16·1073741824 == 17179869184) et depasse(31, 16) "
            "est True — le mur EXPONENTIEL ne pardonne pas le qubit de "
            "trop.")
_msg_seuil = ("Le test d'empreinte compare au seuil STRICTEMENT : "
              "depasse(30, 8) True (16 Gio > 8 Gio), depasse(20, 16) "
              "False (16 Mio), depasse(26, 1) False PILE au seuil "
              "(16·2**26 == 1073741824 == 1 Gio : à peine dedans) et "
              "depasse(27, 1) True — le seuil 1 Gio tombe exactement à "
              "N = 26, l'échelle du labo.")
_msg_double = ("Le facteur par qubit est 2.0 EXACT — chaque qubit DOUBLE "
               "la mémoire (le mécanisme du mur EXPONENTIEL) : "
               "facteur_qubit(10) == facteur_qubit(20) == "
               "facteur_qubit(30) == 2.0, et les ratios des empreintes "
               "octets_etat(n)/octets_etat(n−1) valent 2.0 pile à n = 11, "
               "21, 31 ; sur un doublement DÉCUPLE, le ratio vaut "
               "1024.0 (2**10). Un facteur différent ment sur la nature "
               "de la croissance.")
_msg_echelle = ("L'échelle RAM du labo : 16·2**26 == 1073741824 == 1 Gio à "
                "N = 26, 16·2**36 == 1099511627776 == 1 Tio à N = 36, "
                "16·2**46 == 1125899906842624 == 1 Pio à N = 46 — et les "
                "unités brutes 2**30, 2**40, 2**50 valent exactement ces "
                "nombres. C'est l'échelle EXPONENTIELLE que les barres du "
                "labo affichent.")

try:
    _chk("le compte amplitudes : 1024 / 1048576 / 1073741824 / 1099511627776",
         amplitudes(10) == 1024 and amplitudes(20) == 1048576
         and amplitudes(30) == 1073741824
         and amplitudes(40) == 1099511627776, _msg_ampl)

    _chk("le poids en octets : 16384 / 16777216 / 17179869184 / 34359738368",
         octets_etat(10) == 16384 and octets_etat(20) == 16777216
         and octets_etat(30) == 17179869184
         and octets_etat(31) == 34359738368, _msg_octets)

    _chk("le seuil 16 Gio : depasse(30, 16) False AU BIT, depasse(31, 16) True",
         depasse(30, 16) is False and depasse(31, 16) is True
         and octets_etat(30) == 16 * 1073741824 == 17179869184, _msg_gio)

    _chk("les autres seuils : (30, 8) True, (20, 16) False, (26, 1) False "
         "pile, (27, 1) True",
         depasse(30, 8) is True and depasse(20, 16) is False
         and depasse(26, 1) is False and depasse(27, 1) is True, _msg_seuil)

    _chk("le doublement : facteur_qubit == 2.0 EXACT, ratios d'empreintes "
         "2.0, décuple 1024.0",
         facteur_qubit(10) == 2.0 and facteur_qubit(20) == 2.0
         and facteur_qubit(30) == 2.0
         and octets_etat(11) / octets_etat(10) == 2.0
         and octets_etat(21) / octets_etat(20) == 2.0
         and octets_etat(31) / octets_etat(30) == 2.0
         and amplitudes(20) / amplitudes(10) == 1024.0, _msg_double)

    _chk("l'échelle RAM : 1 Gio à N = 26, 1 Tio à N = 36, 1 Pio à N = 46",
         octets_etat(26) == 1073741824 and octets_etat(36) == 1099511627776
         and octets_etat(46) == 1125899906842624
         and 2 ** 30 == 1073741824 and 2 ** 40 == 1099511627776
         and 2 ** 50 == 1125899906842624, _msg_echelle)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
