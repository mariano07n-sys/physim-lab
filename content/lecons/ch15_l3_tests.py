# --- Suite de validation Ch.15/L3 « La force et le critère theta » ---
import struct

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_bit = ("La force sur le corps 0 à theta = 0.5 doit être bit-exacte : "
            "fx = 2.5877629655465157 (mots 11d693fd/4004b3bd), fy = 1.4586214093273082 (mots 6724e645/3ff75683).")
_msg_zero = ("Les interactions nulles (corps avec lui-même dx==dy==0, feuille vide) "
            "doivent renvoyer (0.0, 0.0) et ne compter 0 op supplémentaire. "
            "Le corps 0 à theta = 0.5 doit faire exactement 12 opérations.")
_msg_strict = ("Le critère d'ouverture de Barnes-Hut est STRICT : s/d < theta (avec garde d > 0). "
              "Sur un arbre où s/d vaut exactement 1.0, theta = 1.0 REFUSE le nœud et explore les 4 enfants (4 ops) ; "
              "seul theta = 1 + 1e-12 l'accepte (1 op). "
              "Un critère non-strict (<=) ou un seuil THETA mal orienté accepte à tort et fausse le compromis précision/vitesse.")
_msg_ops16 = ("À n = 16, les ops totales aux theta {0, 0.5, 1.0} doivent être exactement 240, 234, 164. "
              "À theta = 0, l'arbre dégénère en somme directe : 240 == 16 * 15.")
_msg_ops100 = ("À n = 100, les ops totales aux theta {0, 0.5, 1.0} doivent être exactement 9900, 5392, 2716. "
               "9900 == 100 * 99.")
_msg_som = ("À theta = 0, la force Barnes-Hut et la force directe doivent coïncider au bit près : "
            "fx bit-identique (2.585611897446105) et fy à 1 ULP près (ordre de sommation différent).")

try:
    p16 = lattice(16)
    r16 = construire(p16)
    ops0 = [0]
    fx0, fy0 = force(r16, p16[0][0], p16[0][1], 0.5, ops0)
    w_fx0 = struct.unpack("<II", struct.pack("<d", fx0))
    w_fy0 = struct.unpack("<II", struct.pack("<d", fy0))
    _chk("la force bit-exacte : f0 theta=0.5",
         fx0 == 2.5877629655465157 and fy0 == 1.4586214093273082
         and w_fx0 == (0x11d693fd, 0x4004b3bd) and w_fy0 == (0x6724e645, 0x3ff75683), _msg_bit)

    f_self = force(r16, p16[0][0], p16[0][1], 0.5, [0])
    f_empty = force({"m": 0.0, "pt": None, "enf": None}, 1.0, 1.0, 0.5, [0])
    _chk("les zéros gratuits : corps 0 = 12 ops",
         ops0[0] == 12 and f_empty == (0.0, 0.0), _msg_zero)

    arb = arbre_tie()
    o1 = [0]
    force(arb, 1.0, 0.0, 1.0, o1)
    o2 = [0]
    force(arb, 1.0, 0.0, 1.0 + 1e-12, o2)
    _chk("le tie STRICT : theta=1 -> 4 ops vs theta=1+eps -> 1 op",
         o1[0] == 4 and o2[0] == 1, _msg_strict)

    _, o16_0 = forces_toutes(r16, p16, 0.0)
    _, o16_05 = forces_toutes(r16, p16, 0.5)
    _, o16_1 = forces_toutes(r16, p16, 1.0)
    _chk("les ops n=16 : 240 / 234 / 164",
         o16_0 == 240 and o16_05 == 234 and o16_1 == 164 and o16_0 == 16 * 15, _msg_ops16)

    p100 = lattice(100)
    r100 = construire(p100)
    _, o100_0 = forces_toutes(r100, p100, 0.0)
    _, o100_05 = forces_toutes(r100, p100, 0.5)
    _, o100_1 = forces_toutes(r100, p100, 1.0)
    _chk("les ops n=100 : 9900 / 5392 / 2716",
         o100_0 == 9900 and o100_05 == 5392 and o100_1 == 2716 and o100_0 == 100 * 99, _msg_ops100)

    fxd, fyd = force(r16, p16[0][0], p16[0][1], 0.0, [0])
    dfx, dfy = forces_directes(p16)[0]
    _chk("BH(theta=0) == direct : fx bit-identique, fy à 1 ULP",
         struct.pack("<d", fxd) == struct.pack("<d", dfx)
         and fxd == 2.585611897446105 and abs(fyd - dfy) <= 4.5e-16
         and fyd == 1.4595829470207464 and dfy == 1.4595829470207462, _msg_som)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
