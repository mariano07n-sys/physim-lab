# SPEC_CH03.md — Spécification fonctionnelle et pédagogique : Chapitre 3 « Discrétisation et erreurs numériques »

> **Statut** : spécification Étape 6 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5. Ce fichier décrit le **delta** du Chapitre 3.
> **Traçabilité** : `r.fdmbook`, `r.mit-18336`, `r.numerical-tours`, `r.numpy-basics`, `r.scilectures`, `r.numpy-bcast`, `r.numpy-linalg`, `r.mit-1801`, `r.pdsh`... — voir `INTEGRATION.md` §Chapitre 3.

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : discrétiser un problème complet (quadrature, dérivée sur grille, premier schéma aux différences finies en temps+espace), mesurer l'ordre de convergence, l'accélérer par Richardson, et trouver numériquement la limite CFL du schéma de la chaleur explicite. » |
| Durée estimée | ≈ 2 h 20 |
| Prérequis | Chapitre 2 validé (Taylor, reste, troncature/arrondi) ; leçon 1 du Chapitre 1 réemployée (valeurs propres via `np.linalg`) |
| Progression | 6 étapes (5 leçons + mini-défi) — barre séparée par chapitre |
| Déblocage | Chapitre 4 « Calcul numérique vectorisé » après le mini-défi |
| Laboratoire | « Diffusion en direct » (§5) — libéré dès la leçon 4 |
| Aléatoire | **aucune** graine : toutes les entrées des suites sont déterministes (grilles fixes ou bosse de sin²) — le hasard n'apprend rien ici, tout est vérifiable à la main |

## 2. Wireframe

Identique à `SPEC_CH01.md` §3 (zones A/B/C/D). Delta inspecteur : le détail exact des contrôles est en §5 (r, pas m, profil initial, damier, courbe ‖u‖ vs m) — le tracé repart à chaque changement des contrôles ; aucun bouton de réinitialisation n'est nécessaire. Les inspecteurs Ch. 1 (θ, kx…) et Ch. 2 (fonction, R, n) sont remplacés quand le Chapitre 3 est sélectionné.

## 3. Leçons-étapes (détail intégral)

### Leçon 1 — « Discrétiser : les grilles et le pas »

**Objectif** : implémenter `integrale_trapezes(f, a, b, N)` — N tranches, N+1 points, formule pondérée ½-f₁+…+½-f_{N+1} — puis lire l'ordre de convergence dans les nombres.

**Théorie (~150 mots)** : Discrétiser = remplacer un continu (x, f(x), ∫) par un tableau de points espacés de Δx = (b−a)/N. La **quadrature trapézoïdale** est le premier exemple complet :
$$T(f,h) = \Delta x\Big(\tfrac{f_0}{2} + f_1 + \cdots + f_{N-1} + \tfrac{f_N}{2}\Big).$$
Son erreur suit, pour f assez lisse (Euler-Maclaurin) :
$$E = T - \int_a^b f = \frac{\Delta x^2}{12}\Big(f'(b)-f'(a)\Big) + O(\Delta x^4).$$
Diviser Δx par 10 divise l'erreur par ~100 : **ordre 2**. (Pour f = x, elle est *exactement nulle* : la somme pondérée des ordonnées d'une droite retombe sur la corde — premier test anti-« rectangles ».) Les rectangles (un seul poids) décalent E d'un terme en Δx : ordre 1 — l'ordre observé est la signature du schéma, pas l'absolu de l'erreur.

**Code de départ**
```python
import numpy as np

def integrale_trapezes(f, a, b, N):
    """∫[a,b] f(x)·dx approchée par N tranches trapézoïdales (N+1 points)."""
    # TODO : np.linspace, pondération des deux bords à 1/2
    ...

# Zone de tests locale
print(integrale_trapezes(np.sin, 0.0, np.pi, 10), " (attendu : ≈ 2)")
ex = lambda t: np.exp(t)
for n in (10, 100):
    print("N =", n, "→ erreur =", abs(integrale_trapezes(ex, 0.0, 1.0, n) - float(np.exp(1.0))))
```

**Tests (tous déterministes)**
1. exacte sur f = x : `integrale_trapezes(lambda x: x, 0.0, 1.0, 20)` = 0.5 à atol 1e-12 (les trapèzes intègrent une droite exactement)
2. exp sur [0,1], N = 10 : |I − (e − 1)| ≤ 0.02 (théorie : h²/12·(e−1) ≈ 1.43e-3 ; un schéma « rectangles » donnerait ≈ 0.086)
3. exp, N = 100 : |I − (e − 1)| ≤ 2e-4 (théorie ≈ 1.43e-5)
4. convergence : e(N=10)/e(N=100) ≥ 40 (ratio d'ordre 2 : théorie 100 ; signature ordre 1 ≈ 10)

**Messages pédagogiques**
| Condition | Message |
|---|---|
| test 1 échoue | « Les trapèzes intègrent une droite exactement (les poids ½…½). Si tu obtiens 0.5 ± h/2, tu as sûrement des RECTANGLES (poids simples) : nouvelle règle — chaque point intérieur compte UNE fois, les bords UNE DEMI-fois. » |
| test 2-3 échouent | « Erreur trop grande : vérifie les poids des deux bords (½) et que Δx = (b−a)/N, pas /(N−1). » |
| test 4 ratio ≈ 10 | « Un ratio de ~10 = ordre 1 (rectangles) ; les trapèzes donnent ~100 : ordre 2. » |

**Sources** : `r.fdmbook`, `r.numpy-basics`, `r.scilectures`

### Leçon 2 — « La dérivée sur une grille (et l'ordre qu'on observe) »

**Objectif** : `derivee_grille(f, xs)` — différences centrées vectorisées à l'intérieur, unilatérales aux bords ; puis mesure du ratio e(Δx)/e(Δx/2).

**Théorie (~140 mots)** : Sur une grille uniforme (Δx fixe), la dérivée devient un opérateur **matriciel** : au cœur, (f_{i+1} − f_{i−1})/(2Δx) — schéma centré de la leçon 1 du Ch. 2 ; aux bords, seul un voisin existe : (f₁ − f₀)/Δx et (f_{J−1} − f_{J−2})/Δx. On mesure l'erreur **max sur les points intérieurs** : |e| ≈ Δx²/6·max|f'''| — diviser la grille (Δx → Δx/2) divise l'erreur par ~4 : ordre 2, mesurable. Exploiter l'ordre observé est la première habitude du simulateur numéricien : théorie → prédiction → confrontation.

**Code de départ**
```python
import numpy as np

def derivee_grille(f, xs):
    """Tableau de la même taille que xs : dérivée numérique de f sur la grille.
    Intérieur : centré (f[i+1] − f[i−1])/(2Δx) ; bords : unilatéral (f[i+1] − f[i])/Δx."""
    # TODO : f = np.asarray(f(xs), dtype=float) ; Δx = xs[1] − xs[0]
    ...

# Zone de tests locale
xs = np.linspace(0.0, np.pi, 201)
d = derivee_grille(np.sin, xs)
err_int = np.abs(d[2:-2] - np.cos(xs[2:-2])).max()
print("erreur max (intérieur) =", err_int, " (théorie ≈ Δx²/6 ≈ 4.1e-5)")
```

**Tests**
1. exacte sur f = 2x + 3, grille [0, 4] en 41 points : |d − 2| ≤ 1e-12 **partout** (bords compris : les schémas sont exacts sur les droites)
2. sin sur [0, π], 201 points : erreur max intérieure ≤ 1.2e-4 (théorie Δx²/6 ≈ 4.1e-5)
3. bords unilatéraux sur exp [0, 1] en 101 points : |d[0] − 1| ≤ 2.5e-2 (théorie ≈ h/2 = 5.0e-3) et |d[−1] − e| ≤ 6e-2 (théorie ≈ e·h/2 ≈ 1.36e-2)
4. exp sur [0, 1], 101 points : erreur max intérieure ≤ 1.2e-4 (théorie 4.5e-5)
5. ordre observé : e(201)/e(401) ≥ 3.2 (théorie 4 ; un centré brisé en « avant » donne ≈ 2)

**Messages**
| Condition | Message |
|---|---|
| test 1 échoue | « Pour f = 2x + 3, TOUT schéma par différences est exact — si |d−2| > 1e-12, tu ne divises pas par le bon Δx (ou ta grille n'est pas uniforme). » |
| test 2/4 hors tolérance | « Erreur intérieure trop grande : compte bien 2Δx entre x[i+1] et x[i−1] (deux colonnes d'écart). » |
| test 5 ratio ≈ 2 | « Ratio ≈ 2 = schéma d'ordre 1 : le centré doit utiliser x[i+1] ET x[i−1] (deux pas de grille). » |

**Sources** : `r.fdmbook`, `r.scilectures`

### Leçon 3 — « Richardson : extrapoler l'erreur connue »

**Objectif** : implémenter `richardson(brut, fin, p)` — où `brut` = valeur au pas h, `fin` = valeur au pas h/2, `p` l'ordre du schéma — et observer l'erreur qui tombe de O(hᵖ) à O(h^{p+2}).

**Théorie (~130 mots)** : Si S(h) = S_exact + C·h^p + O(h^{p+2}), la combinaison
$$S^\* = \frac{2^p\,S(h/2)\; -\; S(h)}{\;2^p - 1\;}$$
élimine le terme de tête : l'erreur restante est celle du terme suivant (en h^{p+2}) — l'essentiel du gain sans réexécuter le calcul. Exemple exact : si S(h) = S_exact − h⁴, alors S\* = (16·(S_exact − h⁴/16) − (S_exact − h⁴))/15 = S_exact **à l'annulation arithmétique près**.

**Code de départ**
```python
import numpy as np

def integrale_trapezes(f, a, b, N):
    """Recopie ta leçon 1 ici."""
    ...

def richardson(brut, fin, p):
    """(2^p · fin − brut) / (2^p − 1) ; brut = valeur au pas h, fin = au pas h/2."""
    ...

# Zone de tests locale
I10 = integrale_trapezes(np.sin, 0.0, np.pi, 10)
I20 = integrale_trapezes(np.sin, 0.0, np.pi, 20)
print("richardson(sin) =", richardson(I10, I20, 2), " (cible : 2 ; erreur ≈ 7e-6)")
print("cas artificiel  =", richardson(2.0 - 1e-4, 2.0 - 6.25e-6, 4), " (cible : 2.0)")
```

**Tests**
1. cas exact ordre 4 : `richardson(2 − 1e-4, 2 − 6.25e-6, 4)` = 2.0 à atol 1e-12 (annihilation arithmétique — si les arguments sont inversés, le résultat dérive de ≈ 1.06e-4 : le test détecte l'inversion)
2. trapèzes sin, p = 2 : `richardson(I(N=10), I(N=20), 2)` : |S* − 2| ≤ 2e-4 (théorie ≈ 6.8e-6 — l'erreur vaut ~86 × moins que celle de I(20) ≈ 6e-4 ; les arguments inversés donnent ≈ 1.6e-2 et échouent au test)
3. types : retour numérique (float-capable)

**Messages**
| Condition | Message |
|---|---|
| test 1 échoue ≈ 2 − 1.06e-4 | « Tu as inversé les arguments : `brut` est au pas h et `fin` au pas h/2 (celui qui est le PLUS PRÈS de la cible). » |
| test 2 hors tolérance | « Vérifie la formule : (2^p·fin − brut)/(2^p − 1) — le « 2^p » devient 4 pour p = 2. » |

**Sources** : `r.fdmbook`, `r.numerical-tours`, `r.mit-1801`

### Leçon 4 — « Un pas de physique : la chaleur explicite »

**Objectif** : implémenter `pas_diffusion(u, r)` — UNE itération du schéma explicite de la diffusion 1D, bords figés, entièrement vectorisée.

**Théorie (~150 mots)** : Modèle du chaud : ∂u/∂t = ∂²u/∂x² (température). Discrétisons le temps (indice m) et l'espace (indice j) :
$$u_j^{m+1} = u_j^m + r\,\big(u_{j+1}^m - 2u_j^m + u_{j-1}^m\big),\qquad r = \frac{\Delta t}{\Delta x^2}.$$
Le « −2·u_j » au centre est le laplacien discret du Ch. 2 (dérivée seconde centrée ×Δx²). Deux règles physiques à respecter dans le code : les **bords restent figés** (condition aux limites u = 0, absorptives) et le schéma ne touche AUCUN point du bord. Question du jour : pour quels r ce calcul reste-t-il « physiquement sensé » (s'approche du continu) ? Réponse au labo (§5) et au défi : **r ≤ ½** — la fameuse limite CFL.

**Code de départ**
```python
import numpy as np

def pas_diffusion(u, r):
    """Une itération : u_new[j] = u[j] + r·(u[j+1] − 2u[j] + u[j−1]) pour j intérieurs.
    Les bords (u_new[0], u_new[-1]) sont inchangés. Vectorisé : PAS de boucle sur j."""
    ...

# Zone de tests locale
u0 = np.zeros(7); u0[3] = 1.0
print(pas_diffusion(u0, 0.5))        # attendu : [0 0 0.5 0 0.5 0 0] — la bosse se partage
bosse = np.sin(np.pi * np.linspace(0.0, 1.0, 61)) ** 2
u = bosse
for _ in range(400):
    u = pas_diffusion(u, 0.35)       # essaie 0.35 puis 0.55 puis 0.8 !
print("max |u_M| =", np.abs(u).max())
```

**Tests**
1. identité à r = 0 : `pas_diffusion(u, 0.0)` ≡ u — **égalité exacte** (atol 0.0, toute u)
2. invariant constant : u = 4.2·ones(9), r = 1.0 → reste ≡ 4.2 (laplacien nul par symétrie), atol 1e-14 (arrondi 4.2 − 8.4 + 4.2 ≈ 2 ε_machine)
3. cas 5 points connu : u = [0, 0, 1, 0, 0], r = 0.5 → [0, 0.5, 0, 0.5, 0] à atol 1e-15 (main-checkable)
4. bords intacts : np.array_equal(new[[0, −1]], u[[0, −1]]) pour toute u (bosse sin², r = 0.7)
5. principe du maximum : pour r = 0.25 (et la bosse sin²), max|new| ≤ max|u| + 1e-12 — chaque itération « écrase » (physique de la diffusion)

**Messages**
| Condition | Message |
|---|---|
| test 4 échoue | « Les bords doivent rester figés (conditions aux limites u = 0) : écrase-les APRÈS la mise à jour du cœur. » |
| test 1/2 échouent | « À r = 0 le pas est une identité ; une grille constante est invariante (laplacien nul par symétrie). Le mélange est : centre + r·(voisinD − 2·centre + voisinG). » |
| boucle sur j (bords modifiés ou lenteur) | « Vectorise : u_new = u.copy(); u_new[1:-1] = u[1:-1] + r·(u[2:] − 2·u[1:-1] + u[:-2]) — sans boucle (vectorisation du Ch. 2). » |

**Sources** : `r.fdmbook`, `r.mit-18336`, `r.numpy-bcast`

### Leçon 5 — « La limite CFL, mesurée par le rayon spectral »

**Objectif** : implémenter `matrice_laplacien(J)` et `rayon_amplification(r, J=41)` → `est_stable(r, J=41)` — via le rayon spectral du pas — et voir le seuil net à r\* ≈ 1/2.

**Théorie (~160 mots)** : Réécrivons le pas de la leçon 4 comme un opérateur : u^{m+1} = G·u^m avec **G = I + r·A**, A = tridiag(1, −2, 1) de taille J×J — le laplacien discret intérieur (les bords figés n'ajoutent que deux modes figés, de valeur propre nulle). A est symétrique : ses valeurs propres sont **connues** (Ch. 1 : `np.linalg.eigvals` / `eigvalsh`) et se calculent à la main :
$$\lambda_k(A) = -4\,\sin^2\!\Big(\frac{k\pi}{2(J+1)}\Big),\quad k = 1..J.$$
Le facteur d'amplification du mode k vaut donc **g_k = 1 + r·λ_k = 1 − 4r·sin²(kπ/(2(J+1)))** : après m pas, chaque mode est multiplié par g_k^m. Le critère de stabilité est **max_k |g_k| ≤ 1** — mais on ne le DIT PAS : le code le **mesure**. Le mode le plus rapide (k ≈ J) a sin²(kπ/(2(J+1))) = cos²(π/(2(J+1))) ≈ 1 → **g ≈ 1 − 4r** : c'est lui qui franchit |g| = 1 dès que r dépasse ½ (oscillations en damier). Au-delà du seuil, ‖u‖ croît exponentiellement — d'où l'explosion observée au labo. À noter : sur maillage fini la frontière mesurée est « presque » ½ (à J = 41, r\* ≈ 0.5007) — la dérivation du maillage disparaît quand J → ∞.

**Code de départ**
```python
import numpy as np

def matrice_laplacien(J):
    """A = tridiagonal (J×J) : −2 sur la diagonale, +1 sur les deux sur-diagonales."""
    ...

def rayon_amplification(r, J=41):
    """Rayon spectral du pas : max |eigvals(I + r·A)|."""
    ...

def est_stable(r, J=41, tol=1e-9):
    """True si rayon_amplification(r, J) ≤ 1 + tol."""
    ...

# Zone de tests locale
for r in (0.25, 0.5, 0.6, 0.9):
    print(f"r = {r} → rayon = {rayon_amplification(r):.6f}  (stable : {est_stable(r)})")
```

**Tests**
1. spectre : les valeurs propres de `matrice_laplacien(41)` (via `np.linalg.eigvalsh`, symétrique) coïncident avec −4·sin²(kπ/84), k = 1..41 — atol 1e-9
2. rayon : `rayon_amplification(0.25)` ≈ 1 − 4·0.25·sin²(π/84) ≈ 0.998601 ; `rayon_amplification(0.6)` ≈ 4·0.6·sin²(41π/84) − 1 ≈ 1.396643 (atol 1e-9)
3. monotone : rayon(0.7) > rayon(0.6) (≈ 1.796 contre ≈ 1.397)
4. seuil : `est_stable(0.25)` et `est_stable(0.5)` → True ; `est_stable(0.55)`, `est_stable(0.6)` et `est_stable(0.9)` → False
5. empirique instable : 250 pas de `pas_diffusion` (leçon 4) avec la bosse sin² (61 points) à r = 0.6 → max|u| franchit 1e5 (explosion des modes rapides)
6. empirique stable : même bosse, 250 pas à r = 0.45 → max|u| ≤ max u₀ + 1e-9 (principe du maximum : r ≤ ½ ⇒ mélange convexe)

**Messages**
| Condition | Message |
|---|---|
| test 1 hors tolérance | « Construis A avec np.diag/np.eye : −2 sur la diagonale, +1 sur les deux surs-diagonales. Compare à np.linalg.eigvalsh (symétrique). » |
| test 2/4 divergent | « Le test est : max|eigvals(I + r·A)| ≤ 1 + tol — PAS une moyenne, PAS la trace, un MAX ABSOLU. » |
| test 5 échoue | « Ton pas_diffusion vectorise-t-il bien (leçon 4) ? L'explosion r = 0.6 vient du mode damier : c'est le test que le schéma ne garde pas le contrôle. » |

**Sources** : `r.mit-18336`, `r.numpy-linalg`, `r.fdmbook`

## 4. Mini-défi final : « La frontière CFL »

**Énoncé** : Utilise `est_stable` (leçon 5) pour **trouver numériquement** le r critique du schéma explicite de la chaleur, par bisection entre 0.2 et 0.9 (toi qui connais maintenant la valeur analytique r\* = 1/2, mais le code doit la TROUVER à la machine).
Rends le dictionnaire :
```python
cfl = {
    "r_crit": ...,        # float : la frontière mesurée
    "rayon_a_crit": ...,  # float : rayon_amplification(r_crit) — doit ≈ 1
}
```

**Grille de validation exacte** (oracle indépendant : bisection sur la formule analytique max_k |1 − 4r·sin²(kπ/84)|, sans `np.linalg`)
| Test | Critère |
|---|---|
| types | float (ou NumPy flottant) pour les deux champs |
| `r_crit` | frontière oracle : r\*_oracle ≈ 0.500701 (frontière de l'opérateur discret J = 41 — le ½ du continu à 7e-4 près) → \|r_crit − r\*_oracle\| ≤ 6e-4 (marge ≥ 6 × la tolérance de bisection 1e-4) |
| `rayon_a_crit` | \|rayon(r_crit) − 1\| ≤ 5e-3 (au point de croisement, le rayon vaut 1 : c'est la signature de la frontière) |
| cohérence | `est_stable(0.25)` → True, `est_stable(r\*_oracle − 4e-4)` → True, `est_stable(r\*_oracle + 4e-4)` → False et `est_stable(0.75)` → False (ancré à l'oracle : le point de croisement exact peut tomber d'un côté flottant à ±5e-5 en bisection médiane) |
| empirique | avec `pas_diffusion` : à r = r_crit + 0.01, 500 pas du damier+sin² (61 pts) dépassent 10 × max(initial) ; à r = r_crit − 0.01, ils restent ≤ 1.5 × max(initial) |

**Console de succès** : « Chapitre 3 validé 🎉 — r_crit ≈ 0.5007 : la frontière du schéma discret coïncide avec la limite CFL r\* = ½ du continu. Voie libre du Ch. 4. »
**Console d'échec** : « r_crit loin de ≈ 0.5007 : ta `est_stable` compare-t-elle bien le MAX EN VALEUR ABSOLUE des valeurs propres (et non la partie réelle ou la moyenne) ? Vérifie aussi tes extrémités (0.2 stable, 0.9 instable). » ; « rayon_a_crit ≉ 1 : reprends la bisection à tol 1e-4 — rayon_amplification(r_crit) doit valoir exactement la frontière atteinte. »
**Sources** : `r.mit-18336` (théorie de la stabilité), `r.fdmbook` (type de tâche — énoncé original)

## 5. Spécification exacte du laboratoire « Diffusion en direct »

**Type** : sandbox libre (non notée). Contrôles (inspecteur delta du Ch. 3) :
| Contrôle | Bornes / valeurs | Effet |
|---|---|---|
| r (curseur) | [0.10, 1.20], pas 0.02, défaut 0.35 | coefficient du pas (au-dessus de 0.5 → explosion au labo) |
| pas m (curseur) | [0, 400], pas 5, défaut 50 | nombre d'itérations appliquées d'un trait (depuis la bosse initiale) |
| profil initial (case, défaut on) | surligne u₀ (bosse sin²) | comparaison visuelle |
| damier (case, défaut off) | ajoute 0.5·(−1)^j à u₀ (mode rapide) | accélère l'observation de l'explosion |
| bumerang (case, défaut off) | affiche la courbe ‖u‖ vs m derrière | voit la croissance exponentielle |

**Mesh** : [0, 1] en J = 161 points ; u₀ = bosse sin²(πx) ; bords figés ; calcul JS (double), ≤ 400·159 ≈ 6.4e4 opérations par tracé.

**Rendu** : profil u(x) au pas m ; **couleur = état** (bleu : max|u| décroît ; rouge : max > max u₀ → croissance + mention « EXPLOSION » si max > 1e4). Console métriques (bloc D) :
`r = 0.35 · pas = 50 · max|uₘ| = … · énergie ‖u‖₂·Δx = … · état : diffusion (stable) / croissance (instable)`.

**Console pédagogique** : le labo ne consomme pas le code de l'apprenant (découplage identique aux Ch. 1-2) ; il **montre** ce que la leçon 5 chiffre : en dessous de ½ la bosse s'étale, au-dessus elle oscille et explose en damier.

## 6. Critères d'acceptation Étape 6 (code)

1. Le chapitre 3 apparaît dans le sélecteur ; son état (progression, codes, échecs) est indépendant ; il est débloqué par le mini-défi du Ch. 2.
2. Les 5 leçons jouables : départs, sandbox, suites exactes déterministes, messages pédagogiques conditionnels.
3. Le laboratoire « Diffusion en direct » s'affiche (profils + couleurs état + console métriques), les labos Ch. 1/2 restent intacts et récupérables.
4. `python3 tools/selftest_ch03.py` : 100 % des tests passent avec les références + contrôle négatif probant (« rectangles » vs trapèzes).
5. Traçabilité : panneau sources des 5 leçons et du défi reliés aux ids de `INTEGRATION.md` §Chapitre 3.
