# --- Suite de validation Ch.16/L2 « TEBD : intrication par valeurs propres » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_plus = ("|+⟩|+⟩ = (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2 : re = [0.5, 0.5, 0.5, 0.5], "
             "im = [0.0, 0.0, 0.0, 0.0], norme² = 1.0 exact.")
_msg_zz = ("La porte diagonale exp(−i·θ·Z⊗Z/2) : à θ = 0 c'est l'identité AU BIT ; "
           "à θ = 0.4, re = [0.46053049700144255]×4 et im = [−0.19470917115432526, "
           "+0.19470917115432526, +0.19470917115432526, −0.19470917115432526].")
_msg_rho = ("La matrice réduite 2×2 du qubit A par trace partielle sur B : à θ = 0.4, "
            "r00 = 0.5, r11 = 0.5, re01 = 0.3483533546735827, im01 = 0.0 (partie réelle seule, "
            "car les phases de la porte ZZ sont diagonales).")
_msg_eig = ("Les valeurs propres de la matrice 2×2 hermitienne : à θ = 0.4, "
            "(0.8483533546735826, 0.1516466453264173) ; à θ = 0, (1.0, 0.0) ; "
            "à θ = π/8, (0.8535533905932737, 0.14644660940672627) ; somme = 1.0.")
_msg_ent = ("ENTROPIE d'intrication S = −Σ λᵢ ln λᵢ (logarithme NÉPÉRIEN, pas décimal) : "
            "S(0) = 0.0 EXACT, S(0.4) = 0.4255547592869223, S(π/4) = ln 2 = 0.6931471805599453, "
            "S(π/2) = 0.0.")
_msg_cur = ("L'entropie suit θ de façon symétrique et croissante jusqu'à π/4 : "
            "S(−0.4) == S(0.4) == 0.4255547592869223 et S(0.1) < S(0.4) < S(π/4).")

try:
    re, im = etat_plus()
    _chk("l'état |+⟩|+⟩ : 4 amplitudes 0.5 réelles",
         list(re) == [0.5, 0.5, 0.5, 0.5] and list(im) == [0.0, 0.0, 0.0, 0.0]
         and sum(a * a + b * b for a, b in zip(re, im)) == 1.0, _msg_plus)

    r0, i0 = appliquer_zz(re, im, 0.0)
    r4, i4 = appliquer_zz(re, im, 0.4)
    _chk("la porte ZZ : identité exacte à θ=0, ancres à θ=0.4",
         list(r0) == list(re) and list(i0) == list(im)
         and all(abs(v - 0.46053049700144255) < 1e-15 for v in r4)
         and all(abs(a - b) < 1e-15 for a, b in zip(
             i4, [-0.19470917115432526, 0.19470917115432526,
                  0.19470917115432526, -0.19470917115432526])), _msg_zz)

    rho = rho_a(r4, i4)
    rho0 = rho_a(re, im)
    _chk("rho_A(0.4) : 0.5 / 0.5 / 0.3483533546735827 / 0.0",
         set(rho.keys()) == {"r00", "r11", "re01", "im01"}
         and rho["r00"] == 0.5 and rho["r11"] == 0.5
         and abs(rho["re01"] - 0.3483533546735827) < 1e-15
         and abs(rho["im01"]) < 1e-15
         and rho0["re01"] == 0.5 and rho0["im01"] == 0.0, _msg_rho)

    l1, l2 = eigenvalues_rho(rho)
    l10, l20 = eigenvalues_rho(rho0)
    r8, i8 = appliquer_zz(re, im, 3.141592653589793 / 8.0)
    l18, l28 = eigenvalues_rho(rho_a(r8, i8))
    _chk("les valeurs propres : 0.8483533546735826 / 0.1516466453264173",
         abs(l1 - 0.8483533546735826) < 1e-15
         and abs(l2 - 0.1516466453264173) < 1e-15
         and abs((l1 + l2) - 1.0) < 1e-15
         and abs(l10 - 1.0) < 1e-15 and abs(l20) < 1e-15
         and abs(l18 - 0.8535533905932737) < 1e-15
         and abs(l28 - 0.14644660940672627) < 1e-15, _msg_eig)

    s0 = entropie_tebd(0.0)
    s4 = entropie_tebd(0.4)
    s45 = entropie_tebd(3.141592653589793 / 4.0)
    s90 = entropie_tebd(3.141592653589793 / 2.0)
    _chk("l'entropie : S(0)=0, S(0.4)=0.4255547592869223, S(π/4)=ln 2",
         s0 == 0.0 and abs(s4 - 0.4255547592869223) < 1e-12
         and abs(s45 - 0.6931471805599453) < 1e-12 and abs(s90) < 1e-12, _msg_ent)

    s1 = entropie_tebd(0.1)
    sm4 = entropie_tebd(-0.4)
    _chk("le curseur θ : S(−θ) = S(θ) et S croît jusqu'à π/4",
         sm4 == s4 and abs(s1 - 0.05584851174604988) < 1e-12
         and s1 < s4 < s45 and s90 == 0.0, _msg_cur)

except Exception as err:
    _chk("exécution de la suite", False, f"Erreur : {err}")
