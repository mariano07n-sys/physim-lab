# SPEC_CH02.md — Spécification fonctionnelle et pédagogique : Chapitre 2 « Calcul différentiel et séries de Taylor »

> **Statut** : spécification Étape 5 (cycle par chapitre). Les conventions globales, le wireframe et le contrat d'exécution sont ceux de `SPEC_CH01.md` §1-4 (identiques) ; ce fichier décrit le **delta** du Chapitre 2 + la spécification intégrale de son laboratoire.
> **Traçabilité** : ressources `r.mit-1801sc`, `r.3b1b-taylor`, `r.3b1b-calc`, `r.mit-1801`, `r.khan-fr`, `r.sympy`, `r.scilectures`, `r.py-float` — voir `INTEGRATION.md` §Chapitre 2.

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : construire à la main le polynôme de Taylor/Maclaurin d'une fonction usuelle, borner le reste de Lagrange, et comprendre le dilemme troncature/arrondi des différences finies — le socle de toute méthode numérique. » |
| Durée estimée | ≈ 2 h 15 |
| Prérequis | Chapitre 1 validé (itérations x ← A x, valeurs propres ; gestion des tableaux NumPy) |
| Progression | 6 étapes (5 leçons + mini-défi) — même moteur, barre séparée par chapitre |
| Déblocage | Chapitre 3 « Discrétisation et erreurs numériques » après le mini-défi |
| Laboratoire | « L'erreur selon l'ordre » (§6) — libéré dès la leçon 2, enrichi à la 5 |

## 2. Wireframe

Identique à `SPEC_CH01.md` §3 (zones A/B/C/D). Delta inspecteur : les modules Ch. 1 (θ, kx, ky, c, t) sont remplacés par les contrôles du §6 quand le Chapitre 2 est sélectionné (sélecteur de chapitre dans la barre supérieure).

## 3. Leçons-étapes (détail intégral)

### Leçon 1 — « La dérivée : une machine à prédire par petits pas »

**Objectif** : implémenter la différence finie **centrée** `derivee_num(f, x, h)`.

**Théorie (~150 mots)** : La dérivée est une limite : f′(x) = lim_{h→0} (f(x+h) − f(x−h)) / (2h). Le schéma **centré** est au cœur des méthodes numériques : son erreur de troncature est **O(h²)** — diviser h par 10 fait chuter l'erreur d'un facteur ~100. En pratique, h est un petit nombre fini (1e-3, 1e-6…) : le code simule une dérivée, il ne la calcule pas. Exemple : f(x) = cos x en x = π/2 → f′ = −sin(π/2) = −1.

**Code de départ**
```python
import numpy as np

def derivee_num(f, x, h):
    """Dérivée numérique centrée : (f(x+h) − f(x−h)) / (2h)."""
    # TODO : deux évaluations, une soustraction, une division
    ...

# Zone de tests locale : tu peux modifier et exécuter librement
print(derivee_num(np.cos, np.pi / 2, 1e-3), " (attendu : ≈ −1)")
print(derivee_num(np.exp, 1.0, 1e-3), " (attendu : ≈ e ≈ 2.71828)")
```

**Tests (graine 42)**
1. `derivee_num(np.cos, π/2, 1e-3)` ≈ −1 (atol 1e-5, car troncature ≈ h²/6)
2. `derivee_num(np.exp, 1.0, 1e-3)` ≈ e (atol 5e-3)
3. `derivee_num(np.exp, 1.0, 1e-7)` ≈ e (atol 1e-9 — l'arrondi machine ≈ ε·e/h domine)
4. linéarité utilisateur : `derivee_num(lambda t: 3*t**2, 2.0, 1e-4)` ≈ 12 (atol 1e-6)
5. l'ordre O(h²) se lit dans les nombres : soit e₁ = |erreur(h=0.1)| et e₂ = |erreur(h=0.01)| ; si e₁ ≠ 0 alors e₁/e₂ ≥ 40 (facteur attendu ≈ 100)

**Messages pédagogiques**
| Condition | Message |
|---|---|
| test 1-4 hors tolérance (facteur 2) | « Tu as probablement utilisé le schéma AVANT (f(x+h) − f(x)) / h. Le schéma demandé est centré : f(x+h) − f(x−h) divisé par 2h. » |
| test 5 ratio ≈ 10 | « Un ratio de 10 est la signature d'un schéma d'ordre 1 (avant/arrière). Le schéma centré donne ÷ ~100 quand h est ÷ 10 : ordre 2. » |
| test 5 ratio 0/∞ | « Vérifie que tu divises bien par 2h (pas par h) et que h entre deux fois dans la formule. » |

**Sources** : `r.mit-1801sc`, `r.3b1b-calc`, `r.scilectures`

### Leçon 2 — « Développement de Taylor : la recette locale »

**Objectif** : construire les polynômes de Maclaurin de exp et sin à coefficients exacts.

**Théorie (~160 mots)** : Si f est « gentille » (infinitivement dérivable), tout se prédit autour de a=0 :
$$f(x) \approx f(0) + f'(0)\,x + \frac{f''(0)}{2!}\,x^2 + \cdots + \frac{f^{(n)}(0)}{n!}\,x^n.$$
Pour exp : tous les coefficients valent 1/k! (Maclaurin : $\exp = \sum_k x^k/k!$). Pour sin : les termes impairs seulement, signes alternés : $\sin = x - x^3/3! + x^5/5! - \cdots$. Ce polynôme est une **approximation locale** : au centre il est parfait, loin il dérive — la leçon 3 quantifie cette dérive. La vidéo de référence montre comment la dérivée d'ordre k impose le coefficient.

**Code de départ**
```python
import numpy as np

def taylor_exp(x, n):
    """Polynôme de Maclaurin de exp, ordre n : somme des x^k / k! pour k = 0..n."""
    ...

def taylor_sin(x, n):
    """Ordre n : somme alternée des termes impairs x^(1,3,5,...)/k!."""
    ...

# Zone de tests locale
print(taylor_exp(1.0, 10), " (attendu : ≈ 2.7182818)")
print(taylor_sin(1.0, 9), " (attendu : ≈ 0.8414710)")
```

**Tests**
1. `taylor_exp(1.0, 17)` ≈ e (atol 1e-12)
2. `taylor_sin(np.pi/2, 15)` ≈ 1 (atol 1e-10 — le terme suivant x¹⁷/17! ≈ 6e-12)
3. `taylor_exp(0.0, 0)` = 1.0 exact
4. décroissance de l'erreur avec n, sur graine 42 (x ∈ [−2, 2]) : erreur(n=15) < erreur(n=8)/50
5. vecteur : `taylor_exp(np.array([0.5, 1.0]), 14)` ≈ [e^0.5, e] (atol 1e-11) — acceptation de tableaux

**Messages**
| Condition | Message |
|---|---|
| résultats × k ! (trop petits) | « Les coefficients sont f^(k)(0)/k! — pour exp, f^(k)(0) = 1 : chaque terme est x^k / k!, pas x^k · k!. » |
| sin : signes erronés | « Le j-ième terme impair est (−1)^j x^{2j+1}/(2j+1)! — attention aux parenthèses sur l'exposant. » |
| test 5 échoue (type) | « Ta somme doit accepter un tableau NumPy : commence tes termes à np.ones_like(x) plutôt qu'à un scalaire 1. » |

**Sources** : `r.3b1b-taylor`, `r.mit-1801`, `r.mit-1801sc`

### Leçon 3 — « Le reste de Lagrange : la promesse du pire cas »

**Objectif** : implémenter `borne_reste_exp(x, n)` et vérifier l'inégalité erreur réelle ≤ borne.

**Théorie (~140 mots)** : Le reste exact vaut $R_n(x) = f^{(n+1)}(ξ) / (n+1)! · x^{n+1}$ pour un ξ pris quelque part entre 0 et x (théorème de Taylor avec reste de Lagrange). On ne connaît pas ξ, mais on peut **majorer** : pour exp, $|f^{(n+1)}| \le \max(e^0, e^x)$, d'où la borne
$$B_n(x) = \max(1, e^x)\,\frac{|x|^{n+1}}{(n+1)!}.$$
Le facteur $(n+1)!$ au dénominateur est le moteur de la convergence : chaque ordre ajouté fait chuter d'un facteur $(n+1)$ au moins. C'est ce régime « factorial » qui rend les series puissantes.

**Code de départ**
```python
import numpy as np

def borne_reste_exp(x, n):
    """Borne de Lagrange du reste de taylor_exp : max(1, e^x) · |x|^(n+1) / (n+1)!."""
    ...

# Zone de tests locale
for n in range(0, 8):
    print(f"n={n} → borne={borne_reste_exp(1.0, n):.6f}")
```

**Tests**
1. `borne_reste_exp(1.0, 5)` ≈ e/720 ≈ 0.0037737 (atol 1e-9)
2. `borne_reste_exp(-1.0, 10)` = 11! en dénominateur → ≈ 1/39916800 (atol 1e-13) — cas x négatif (max = 1)
3. borne → 0 : `borne_reste_exp(1.0, 30)` < 1e-30
4. inégalité satisfaite partout (graine 42, x ∈ [−2, 2], n ∈ {4, 8}) : |e^x − taylor_exp(x, n)| ≤ borne (comparaison stricte, marge machine)
5. la borne est bien un MAJORANT constructif : borne(n) / erreur(n) ≥ 1.5 sur la zone x ≥ 0.8 (les tirages trop proches de 0 ont un ratio limite ≈ 1 et sont exclus — l'inégalité brute reste vérifiée au test 4)

**Messages**
| Condition | Message |
|---|---|
| test 1-2 hors cible | « Utilise np.exp(|x|)? Non : pour exp, la (n+1)-ième dérivée est e^ξ → majore par max(1, e^x) selon le signe de x. Et le dénominateur est (n+1)! — attention à l'indice. » |
| test 4 faux (borne < erreur) | « Ta borne est un minorant : vérifie |x|^(n+1) (pas x^(n+1)) et le choix du max(1, e^x). » |

**Sources** : `r.mit-1801`, `r.mit-1801sc`, `r.sympy`

### Leçon 4 — « Troncature contre arrondi : le piège du h trop petit »

**Objectif** : mesurer l'erreur totale `erreur_totale(f, f_exact, x, schéma, h)` et voir le comportement en U.

**Théorie (~150 mots)** : L'erreur d'une différence finie est la somme de deux acteurs cachés :
- **Troncature** (mathématique) : décroît avec h — O(h²) pour le centré.
- **Arrondi** (machine) : f(x+h) − f(x−h) est une soustraction de nombres presque égaux ; l'erreur relative ε_machine (≈ 2.2e-16) divisée par h — **croît** quand h chute.
→ L'erreur totale est un **U** : h ≈ 1e-4..1e-8 est la vallée ; h = 1e-15 est une catastrophe (soustraction catastrophique). Prendre h « aussi petit que possible » est l'erreur de débutant classique — et la leçon est la même pour toutes les méthodes de simulation (retour voué au Ch. 3).

**Code de départ**
```python
import numpy as np

def erreur_totale(f, f_exact, x, h):
    """|dérivée numérique centrée − dérivée exacte| pour le pas h."""
    # f_exact : fonction qui renvoie la dérivée exacte (ex. np.exp→np.exp, np.cos→lambda t: -np.sin(t))
    ...

# Zone de tests locale
ex = lambda t: np.exp(t)
for h in (1e-1, 1e-4, 1e-8, 1e-14):
    print(h, "->", erreur_totale(np.exp, ex, 1.0, h))
```

**Tests**
1. vallée : erreur(h=1e-6) < erreur(h=1e-1) ET erreur(h=1e-6) < erreur(h=1e-14)
2. catastrophe confirmée : erreur(h=1e-14) ≥ 100 × erreur(h=1e-4) (soustraction catastrophique)
3. loi d'ordre : erreur(h=1e-2)/erreur(h=1e-4) ≥ 80 pour le centré (ordre 2)
4. borne machine : pour h=1e-8, erreur ≤ 1e-8 (plancher explosant loin de la vallée)

**Messages**
| Condition | Message |
|---|---|
| test 1 faux (U inversé) | « Sans le schéma centré, pas de vallée : ton `erreur_totale` s'appuie peut-être sur le schéma avant (O(h), pas de U autour de h = 1e-4..1e-8). » |
| test 2 faux | « À h = 1e-14, f(x+h) et f(x−h) différent de ~2.2e-16.e — leur différence est dominée par l'arrondi. Ton erreur ne traduit pas cet effet ? Utilise l'écart AUSSI sur des f pas exactes (sinon ton h fait semblant). » |
| test 3-4 | « L'ordre 2 exige h au carré : si le ratio ≈ 45 (et pas ≥ 80), revoie ta division par 2h. » |

**Sources** : `r.py-float`, `r.scilectures`, `r.mit-1801sc`

### Leçon 5 — « Vectoriser l'erreur par ordre »

**Objectif** : `erreurs_par_ordre_exp(xs, n_max)` — tableau (n_max+1, N) des erreurs |approx(n) − e^x|, vectorisé (aucune boucle Python sur les points).

**Théorie (~130 mots)** : Pour nourrir la vue live (courbe erreur-max vs ordre), on veut une **matrice** d'erreurs, pas une boucle. Idée NumPy : accumuler les puissances successives x^k/k! en colonnes via la **diffusion** (broadcasting) et le cumul `np.cumsum` sur un axe. Une boucle `for` sur n est tolérée (elle est O(n_max), pas sur les N points) — mais pas sur les N centres. C'est la charnière directe avec le Ch. 4 (vectorisation).

**Code de départ**
```python
import numpy as np

def erreurs_par_ordre_exp(xs, n_max):
    """Retourne un tableau (n_max+1, len(xs)) : erreurs |approx(n) − e^x| pour chaque ordre n.
    Vectorisé : np.cumsum sur les termes, np.newaxis pour la diffusion."""
    ...

# Zone de tests locale
xs = np.linspace(-2.0, 2.0, 41)
matrice = erreurs_par_ordre_exp(xs, 20)
print(matrice.shape, " (attendu : (21, 41))")
print("erreur max à n=20 :", matrice[-1].max())
```

**Tests**
1. forme exacte (n_max+1, len(xs)) avec n_max=20 et graine de grille (linspace)
2. ligne 0 ≡ |1 − e^x| (élément par élément, atol 1e-12)
3. décroissance par ordre : matrice[k+1] ≤ matrice[k] pour k = 2..15 (tolérance 1e-15 — les partiels 0-1 précèdent le régime à queue alternée)
4. dernier rang ≈ 0 : matrice[-1].max() ≤ 1e-9 pour xs ∈ [−2, 2], n_max = 20
5. oracle : comparer à un calcul naïf (boucle sur k, np.asarray) — égalité allclose atol 1e-12
6. aucune boucle Python sur les points : le code ne peut pas être testé littéralement, mais le temps d'exécution doit rester < 30 ms pour N = 10⁴ points, n_max = 20 (garde-fou mesuré)

**Messages**
| Condition | Message |
|---|---|
| forme (N, n_max+1) | « Tes axes sont inversés : les ORDRES se rangent le long de l'axe 0 (lignes), les points le long des colonnes. np.newaxis côté ordre : termes[:, None]. » |
| test 5 divergent | « Compte les termes d'ordre 0 : k=0 est 1 (1/0!). Un décalage d'indice se voit sur la première ligne. » |
| test 6 très lent | « Quelque part tu as une boucle `for` sur les N points. Utilise la diffusion NumPy (np.newaxis) — c'est l'objet de la leçon. » |

**Sources** : `r.numpy-bcast` (cf. `INTEGRATION.md` Ch. 1), `r.scilectures`, `r.pdsh`

## 4. Mini-défi final : « Le meilleur compromis »

**Énoncé** : Sur la grille `xs = np.linspace(-3.0, 3.0, 61)` et pour f = cos (Maclaurin), on définit, pour chaque ordre n ∈ 0..40, l'erreur max : `E(n) = max_x |cos(x) − poly(n)(x)|`.
Ta mission :
1. Construire la matrice des erreurs (leçon 5, adaptée à cos : termes pairs seulement, signes alternés) ;
2. Trouver `n_min` = premier ordre tel que E(n) < 1e-4 ;
3. Trouver `n_etoile` = ordre où E(n) est minimal (plancher machine) ;
4. Rendre le dictionnaire :
```python
meilleur = {
    "n_min": ...,       # int
    "n_etoile": ...,    # int
    "erreur_min": ...,  # float : E(n_etoile)
}
```

**Grille de validation exacte** (oracle indépendant recalculé dans le test)
| Test | Critère |
|---|---|
| types | int, int, float |
| `n_min` | = valeur oracle (11/12 attendu : degré 10 → 1.07e-3 ; degré 12 → 5.1e-5) — marge ≥ 10× de chaque côté, la comparaison est donc stable aux arrondis |
| plateau | E_oracle(n_etoile) ≤ 10 × min(E_oracle) (apprendre le plancher, pas la loterie des ticks) |
| `erreur_min` | ≈ min(E_oracle) à 1e-9 près |
| cohérence | n_etoile ≥ n_min |

**Console de succès** : « Chapitre 2 validé 🎉 — n_min = 12 sur la grille, plancher ≈ ε_machine (≈ 1e-16). Débloquage du Ch. 3. »
**Console d'échec** : « E(n_min) ≥ 1e-4 : ton `poly(n)` pour cos — utilises-tu le signe (−1)^k sur les termes pairs seulement ? » ; « erreur_min ≪ plancher : vérifie ta troncature des termes constants (k=0 → 1). »

**Sources** : `r.mit-1801sc` (type de tâche — énoncé original), `r.3b1b-taylor`

## 5. Spécification exacte du laboratoire « L'erreur selon l'ordre »

**Type** : sandbox libre (non notée). Contrôles (inspecteur delta) :
| Contrôle | Bornes / valeurs | Effet |
|---|---|---|
| fonction | exp / sin / cos | série de Maclaurin tracée |
| rayon R (curseur) | [0.5, 5.0], pas 0.5 | les erreurs sont prises sur la grille [−R, R] (601 points) |
| ordre n (curseur) | [0, 40] | ordre marqué sur la courbe |
| échelle log | booléen (défaut on) | ordonnée en log₁₀(E(n)) ; sinon linéaire |
| seuil E(courbe) | 1e-4 (trait) | marque `n_min` sur la courbe |
| plancher ε | 2.22e-16 (affiché) | trait horizontal du plancher machine, discussion :

**Courbe** : E(n) calculée en JS côté labo (série partielle cumulée, 601 points, ordre 0..40, opérations doubles). Bandeau d'interprétation :
- décroissance ≈ linéaire en log-log du n → « régime factorial » (−log(n!) ≈ n log n) ;
- palier ≈ 1e-15.34 (log₁₀ ε) → « tu touches le plancher machine : plus d'ordre n'apporte rien » ;
- n_min > 0 marqué par un repère visuel.

**Console métriques** (bloc D) : `E(n) = …` au curseur courant ; `n_min (seuil 1e-4) = …` ; `plancher atteint = …` ; `ε = 2.22e-16`.

**Console pédagogique** : le labo ne consomme pas le code de l'apprenant (découplage identique au Ch. 1) — la leçon 5 enseigne exactement le calcul reproduit par la courbe.

## 6. Critères d'acceptation Étape 5 (code)

1. Le sélecteur de chapitre fonctionne : barre supérieure + état séparé par chapitre (progression, codes).
2. Les 5 leçons du Ch. 2 sont jouables : départ, sandbox, suites exactes, messages pédagogiques conditionnels.
3. Le laboratoire Ch. 2 s'affiche (courbe + seuil + plancher), la vue Ch. 1 reste intacte et récupérable.
4. `python3 tools/selftest_ch02.py` : 100 % des tests passent avec les références + au moins un contrôle négatif probant.
5. Traçabilité : panneau sources de chacune des 5 leçons relié aux ids de `INTEGRATION.md` §Chapitre 2.
