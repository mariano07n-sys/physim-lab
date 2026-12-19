# SPEC_CH01.md — Spécification fonctionnelle et pédagogique : Chapitre 1 « Algèbre linéaire pour la physique »

> **Statut** : spécification du chapitre pilote (Étape 3). Implémentation à l'Étape 4.
> **Saillance stack** : cette spécification est **neutre vis-à-vis du choix A/B** (décision Étape 1 recommandée : Stack A, non encore verrouillée — l'apprenant n'a pas répondu aux questions de clarification ; les choix par défaut sont marqués `[DÉCISION OUVERTE]` lorsque l'arbitrage avec l'utilisateur reste possible).
> **Traçabilité** : chaque élément renvoie à `INTEGRATION.md` (id `r.*`) et donc à `RESSOURCES.md`.

---

## 1. Cadre et conventions globales

| Sujet | Décision |
|---|---|
| Langue de l'interface et du contenu | Français strict (identifiants de code en anglais/ad français : `norme`, `produit_scalaire`… — le vocabulaire physique reste français) |
| Toutes les données aléatoires des tests | Graine fixe : `np.random.default_rng(42)` — résultats reproductibles |
| Tolérances | Exercices d'algèbre : `rtol=1e-9, atol=1e-12` sauf mention contraire (le mini-défi admet `atol=1e-2` parce qu'il accepte plusieurs chemins numériques) |
| Type des vecteurs d'entrée | `np.float64` (les tests convertissent automatiquement un tableau `int` en flottant — pas de piège de type) |
| Échec → progression | Une étape est validée quand **tous ses tests passent**. Aucune étape suivante n'est déverrouillée sinon (règle du cahier des charges) |
| Aides graduelles | Après 2 échecs : indice 1 ; après 4 : indice 2 ; après 6 : indice 3 (solution partielle affichée, à recopier puis adapter — c'est alors explicitement annoncé comme « solution partielle » et notée dans la sauvegarde) |
| Rendu mathématique | KaTeX (ou équivalent) — les formules de cette spécification utilisent la syntaxe LaTeX |

---

## 2. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : lire une matrice comme une transformation, calculer norme/produit scalaire/hermitien à la main en NumPy, et diagonaliser une matrice 2×2 pour prédire un comportement physique. » |
| Durée estimée | 2 h 30 (2 h en visual + 30 min de mini-défi) |
| Prérequis | Aucun (chapitre d'ouverture) — une maîtrise de base de la syntaxe Python (variables, fonctions) est supposée acquise |
| Progression | 6 étapes (5 leçons + mini-défi) → barre `▰▰▰▱▱▱`
| Déblocage | Chapitre 2 « Calcul différentiel et séries de Taylor » achevé le mini-défi |
| Laboratoire | « Atelier de transformation » (§7) — accessible dès la leçon 2, libre (non-testé) |

---

## 3. Maquette textuelle de l'interface (wireframe)

```
┌────────────────────────────────────┬────────────────────────────────────────────┐
│ CH.1 — Algèbre linéaire            │  Objectif : lire une matrice comme une     │
│ (barre de progression  ▰▰▰▱▱▱ 3/6) │  transformation et diagonaliser en NumPy  │
├──────────────────────┬─────────────┴─────────────┬──────────────────────────────┤
│ A. PANNEAU LEÇON     │ B. ÉDITEUR                │ C. VUE LIVE + INSPECTEUR     │
│ (scrollable)         │                           │                              │
│ ┌──────────────────┐ │ ┌───────────────────────┐ │ ┌──────────────────────────┐ │
│ │ Titre de l'étape │ │ │ 1  import numpy as np │ │ │        Vue de labo       │ │
│ │ Théorie (20/80)  │ │ │ 2                     │ │ │  (flèches, grille,       │ │
│ │ avec KaTeX       │ │ │ 3  def norme(v):      │ │ │   nuage, spectre)        │ │
│ │ [formules]       │ │ │ 4      ...            │ │ └──────────────────────────┘ │
│ └──────────────────┘ │ │ ...                   │ │  Inspecteur (curseurs) :     │
│                      │ │                       │ │   θ  —————●——————  90°       │
│ ▸ Consigne :         │ │                       │ │   t  ●————————————  0.00     │
│ « Implémentez        │ │                       │ │   ☑ grille  ☑ vecteurs base  │
│   norme(v) … »       │ │                       │ │   ☐ nuage   ☐ spectre        │
│                      │ │                       │ ├──────────────────────────────┤
│ ▸ Sources            │ │                       │ │  Étape suivante : 4/6        │
│   (r.* cliquables)   │ │                       │ │  [Déverrouiller à la         │
│                      │ │                       │ │   validation]                │
│                      │ │ [Exécuter]  [Vérifier]│ │                              │
│                      │ │  ✓ 0 erreurs          │ │                              │
├──────────────────────┴───────────────────────────┴──────────────────────────────┤
│ D. CONSOLE ▸ det(A)=1.000 ✅ │ R=res(texture) ✓ │ ‖R@e1 − e2‖ = 2.2e-16 ✅      │
│    ▸ diagnostic : « Ton produit scalaire retourne un tableau, pas un nombre… » │
└─────────────────────────────────────────────────────────────────────────────────┘
```

**Comportements UI exigés**
- Police : ≥ 17 px de corps, contraste WCAG AA+ (thème sombre clair-toggle) `[DÉCISION OUVERTE : thème par défaut]`.
- Panneau A : la théorie est un texte court (~150 mots) + 1 à 3 formules KaTeX ; le moteur refuse de charger une étape dont une source `r.*` est non résolue (garde-fou de traçabilité).
- Panneau B : éditeur Code avec coloration Python, numéros de lignes, taille de police user-tunable (≥ 14 px). Boutons : **Exécuter** (sans validation), **Vérifier** (lance la suite de tests). État visuel du test (passé/échoué) sous l'éditeur.
- Panneau C : la vue live est toujours synchronisée avec la dernière exécution valide ; toute modification d'inspecteur relance le cycle `< 16 ms` (cible 60 fps).
- Panneau D : la console distingue 3 blocs — « sortie Python (stdout) », « métriques du labo », « diagnostics de tests » — cherchables (Ctrl-F) `[DÉCISION OUVERTE : mini-REPL du labo en prototype ?]`.

---

## 4. Contrat d'exécution (moteur de validation)

- Le code de l'apprenant est exécuté dans la **sandbox isolée** (Worker Pyodide dans la Stack A ; sous-processus Python dans la Stack B) avec **timeout 3 s** par exécution.
- Les tests importent le module apprenant, remplacent `print` par une capture, et appellent les fonctions attendues ; cf. mapping exact dans `INTEGRATION.md`.
- La sortie console liste 1) métriques de labo, 2) results de tests au format `[nom_test] ✔/✖ + message pédagogique`, 3) traceback Python reformulé en français (table §4.1).

### §4.1 Diagnostics d'exceptions (traduction console)

| Exception Python | Message console français |
|---|---|
| `SyntaxError` | « Le moteur ne pas pu lire ta fonction — souvent une parenthèse fermée manquante au niveau de ligne X. » |
| `NameError` | « Type inconnu : `nom` — as-tu bien défini `norme` avec `def norme(v):` ? » (nom dynamique) |
| RecursionError | « Une fonction s'appelle elle-même sans condition d'arrêt — évite la récurgence ici, une boucle `for` suffit. » |
| BroadcastingError/ValueError shape | « Tes tableaux n'ont pas la même forme — un vecteur NumPy est un `np.array([...])`, pas une liste Python mélangée. » |
| Timeout | « Ta fonction tourne trop longtemps (> 3 s) — revois ta boucle : évite les boucles infinies, borne ton `while` avec une condition sûre » |

---

## 5. Leçons-étapes (détail intégral)

### Leçon 1 — « Le vecteur : la brique de base »

**Objectif** : définir `norme(v)` et `produit_scalaire(u, v)` sans fonctions natives.

**Théorie (texte rédigé — 20/80, ~150 mots, affiché en trois paragraphes)**
> En physique, tout commence par un vecteur : une flèche qui porte un déplacement, une vitesse ou une force. En NumPy, il s'écrit simplement :
> ```python
> v = np.array([3.0, 4.0])
> ```
> Sa **norme** (sa longueur) se calcule par Pythagore : √(v₁² + v₂²). Pour (3, 4), c'est 5.
> Le **produit scalaire** mesure l'alignement de deux vecteurs : u · v = u₁v₁ + u₂v₂ = ‖u‖‖v‖ cos θ.
> - Il est **nul** quand ils sont perpendiculaires (cos 90° = 0), **négatif** quand ils s'opposent (rebond d'un choc) ;
> - Il est **maximal** quand ils sont parallèles — utile pour la projection d'une force.

**Code de départ**
```python
import numpy as np

def norme(v):
    """Norme euclidienne de v, calculée à la main (Pythagore)."""
    # TODO: une ligne est possible avec np.sqrt et v.sum()
    ...

def produit_scalaire(u, v):
    """Produit scalaire u · v = somme des produits composante à composante."""
    # TODO
    ...

# Zone de tests locale — libre
v = np.array([3.0, 4.0])
print("norme(v) =",  norme(v))          # attendu : 5.0
print("u·v pour (1,-2,3)·(4,5,6) =", produit_scalaire(np.array([1., -2., 3.]),
                                                       np.array([4., 5., 6.])))  # attendu : 12.0
```

**Consigne** : « Implémentez `norme` et `produit_scalaire` à la main (sans `np.linalg.norm` ni `np.dot`) — vous utiliserez ces fonctions natives pour vérifier. »

**Tests (assertions exactes, dans l'ordre d'exécution)**
1. `norme(np.array([3.0, 4.0]))` ≈ 5.0 — `np.allclose(..., 5.0, rtol=1e-9, atol=1e-12)`
2. `norme(np.zeros(3))` ≈ 0.0
3. `norme(np.array([1.0, 2.0, 3.0]))` ≈ √14
4. `norme` sur vecteur aléatoire (graine 42, dim 5) ≡ `np.linalg.norm` — écart ≤ 1e-12
5. `produit_scalaire((3,4), (4,-3))` ≈ 0
6. `produit_scalaire((1,-2,3), (4,5,6))` ≈ 12
7. linéarité sur vecteurs aléatoires : `produit_scalaire(2u+v, w) == 2·produit_scalaire(u,w) + produit_scalaire(v,w)` (écart ≤ 1e-12)

**Messages pédagogiques en échec** (condition → console)
| Si échec du test | Message |
|---|---|
| test 1–3 | « La norme est √(v₁² + v₂² + …). En NumPy : `np.sqrt((v**2).sum())`. Astuce : compare avec `np.linalg.norm(v)` pour t'auto-corriger. » |
| test 1 avec résultat == `len(v)` | « `len(v)` donne le **nombre de composantes**, pas la longueur du vecteur. » |
| test 5–6 avec retour de tableau | « Le produit scalaire est **UN seul nombre** ; tu as probablement ren réservé le produit composante à composante : ajoute `.sum()`. » |
| test 7 | « Le produit scalaire est linéaire : tes fonctions ne traitent pas les nombres négatifs/scale ? Relis ta boucle. » |

**Sources (identifiants INTEGRATION)** : `r.3b1b-eola` (ép. 1–2, 9), `r.khan-fr`, `r.numpy-basics`, `r.numpy-linalg`

---

### Leçon 2 — « Une matrice est une transformation »

**Objectif** : écrire `matrice_rotation(theta)` et `applique(A, v)`.

**Théorie (résumé éditorial, ~160 mots)**
> Cette matrice n'est pas une table de chiffres : c'est une machine qui **transforme** la vue. Si A agit sur un vecteur, on écrit v′ = A v.
> **L'information centrale** : les colonnes de A sont les images des vecteurs de base. La 1ʳᵉ colonne dit « où va (1,0) », la 2ᵉ « où va (0,1) ». Tout le reste de la transformation suit par linéarité.
> Trois gestes de base : **rotation** d'angle θ
> $$R(θ) = \begin{pmatrix} \cos θ & -\sin θ \\ \sin θ & \cos θ \end{pmatrix}$$
> **mise à l'échelle** diag(k₁, k₂) (agrandit les dimensions), et **cisaillement**.
> Une transformation est **linéaire** si : A(v + w) = A v + A w et A(c v) = c (A v). Toute matrice est linéaire — c'est la définition.

**Code de départ**
```python
import numpy as np

def matrice_rotation(theta):
    """Matrice de rotation 2x2 d'angle theta (en radians)."""
    # TODO : construire avec np.cos / np.sin
    ...

def applique(A, v):
    """Applique la transformation A au vecteur v."""
    # TODO : une seule opération NumPy
    ...

theta = np.pi / 2
print(matrice_rotation(theta))
print(applique(matrice_rotation(theta), np.array([1.0, 0.0])))
```

**Consigne** : « Implémentez la rotation et l'application. La vue live (onglet Laboratoire, leçon 2 débloquée) montre votre transformation en direct : faites glisser θ. »
*(Cascade pédagogique : la leçon 2 débloque le premier mode du labo.)*

**Tests**
1. `matrice_rotation(0.0)` ≡ identité — allclose
2. `applique(matrice_rotation(np.pi/2), [1,0])` ≈ [0,1] (atol 1e-12)
3. `applique(matrice_rotation(np.pi/2), [0,1])` ≈ [-1,0]
4. `applique(matrice_rotation(np.pi/6), [3,4])` ≈ [3·cos30 − 4·sin30, 3·sin30 + 4·cos30] (comparaison au calcul analytique, rtol 1e-9)
5. orthonormalité : `R @ R.T` ≈ I₂ et `det(R)` ≈ 1
6. linéarité : `applique(A, v+w)` ≡ `applique(A,v) + applique(A,w)` sur A aléatoire 3×3 graine 42

**Messages pédagogiques**
| Condition | Message |
|---|---|
| `det(R)` ≠ 1 | « Une rotation pure **préserve les longueurs** : son déterminant vaut 1, toujours. Cosinus et sinus sont peut-être échangés dans la matrice. » |
| R(π/2)@[1,0] ≈ [cosθ, −sinθ] | « La 1ʳᵉ **colonne** de ta matrice est l'image de (1,0). Une rotation anti-horaire de 90° envoie (1,0) vers (0,1). » |
| échec du test 6 (linéarité) | « La transformation s'écrit `A @ v` (produit **matriciel**). `A * v` multiplie terme à terme et donne une autre chose. » |
| shape (2,n) attendu (2,) | « `matrice_rotation` doit retourner une matrice 2×2 — la résultat (tableau 1-D) ne peut pas agir comme machine. » |

**Sources** : `r.3b1b-eola` (ép. 3–4), `r.mit-1806`, `r.numpy-linalg`, laboratoire §7

---

### Leçon 3 — « Valeurs et vecteurs propres : les directions naturelles »

**Objectif** : utiliser `np.linalg.eig` correctement (vecteurs en **colonnes**) et extraire la valeur dominante.

**Théorie (~170 mots)**
> Pour la plupart des vecteurs, la matrice A les **tourne** : leur direction change. Mais parfois, la transformation se contente d'**étirer** :
> $$A v = λ v.$$
> Ces directions v sont les **vecteurs propres** (les « modes naturels » du système) et λ leurs **valeurs propres** :
> - λ > 1 : le mode **grossit** à chaque application (instabilité, résonance) ;
> - 0 ≤ λ < 1 : il **s'amortit** (friction) ;
> - λ négatif : il oscille en s'inversant.
> Outil NumPy : `valeurs, vecteurs = np.linalg.eig(A)`. **Piège du métier** : les vecteurs sont les **colonnes** de `vecteurs` : `vecteurs[:, i]` est le vecteur propre associé à `valeurs[i]`.
> Vérification indispensable, à tout opérateur : ‖A v − λ v‖ ≈ 0.
> Pour une matrice **symétrique** (A = Aᵀ), préférez `np.linalg.eigh` : tri automatique, spectre garanti réel, vecteurs orthonormés.

**Code de départ**
```python
import numpy as np

def modes(A):
    """Retourne (valeurs_propres, vecteurs_propres) via np.linalg.eig."""
    # TODO : une ligne
    ...

def valeur_dominante(A):
    """Valeur propre de plus grand module (direction dominante de l'itération)."""
    # TODO : np.linalg.eig puis np.argmax(np.abs(...))
    ...

A = np.array([[1.0, 2.0],
              [2.0, 1.0]])
vals, vecs = modes(A)
# Vérification manuelle demandée à l'apprenant :
# print(A @ vecs[:, 0], vals[0] * vecs[:, 0])
```

**Consigne** : « Les valeurs propres couvent les "directions naturelles" de toute transformation — la dé spécification du labo C. Vérifiez Av = λv avec le résidu. »

**Tests** (méthode robuste : via **résidu**, car `np.linalg.eig` ne garantit ni l'ordre ni le signe/normalisation des vecteurs)
1. `modes(np.diag([2.0, 3.0]))` : pour chaque i, `np.linalg.norm(A @ V[:, i] − vals[i] * V[:, i])` ≤ 1e-10
2. A = [[1,2],[2,1]] : `modes` → résidus ≤ 1e-10 **et** ensemble {vals} ≈ {3, −1} (correspondance modulo permutation, tri par module)
3. matrice symétrique aléatoire (graine 42) 3×3 : résidus ≤ 1e-9 et spectre réel vérifié (`np.abs(np.imag(vals)).max() ≤ 1e-10`)
4. `valeur_dominante([[1,2],[2,1]])` = 3.0 (rtol 1e-9)
5. `valeur_dominante(diag(-5, 2))` = −5.0 (le **module** domine, pas la valeur)
6. `valeur_dominante` matrice rotatoire complexe : module correct avec `np.abs`

**Messages pédagogiques**
| Condition | Message |
|---|---|
| échec test 1 avec vecteur `V[i]` (ligne au lieu de colonne) | « `np.linalg.eig` renvoie les vecteurs en **colonnes** : `V[:, i]`, pas `V[i]`. Ligne i et colonne i sont deux objets différents. » |
| test 2 échoue sur l'ordre | « `eig()` ne garantit pas un ordre particulier des valeurs propres : compare par **ensemble trié**, pas position à position. » |
| test 1 en complexe avec A symétrique | « Pour une matrice symétrique, `np.linalg.eigh` évite les complexes indésirables et garantit un spectre réel. » |
| test 5 retourne 2.0 | « C'est la **valeur de plus grand module** qui domine : |−5| > 2. utilise `np.abs(w)` avant `np.argmax`. » |

**Sources** : `r.3b1b-eola` (ép. 14), `r.mit-1806` (rubrique Eigenvalues), `r.numpy-linalg`

---

### Leçon 4 — « Le produit hermitien : le pont vers le quantique »

**Objectif** : maîtriser le produit scalaire complexe ⟨u|v⟩ et reconnaître une matrice hermitienne.

**Théorie (~150 mots)**
> En mécanique quantique (chap. 8), les états sont des vecteurs **complexes**. La bonne longueur d'alignement devient le produit **hermitien** :
> $$⟨u|v⟩ = \sum_i \bar{u}_i \, v_i \quad (\bar{u} = \text{conjugué de } u).$$
> En NumPy : `np.vdot(u, v)` — le conjugué s'applique au **premier** argument. Attention : `np.dot` ne conjugue pas.
> Deux conséquences qui structurent toute la physique quantique :
> 1. ‖v‖² = ⟨v|v⟩ est **toujours réel et ≥ 0** — c'est lui qui deviendra une probabilité ;
> 2. Une matrice hermitienne (A = A†, c'est-à-dire A = sa transposée conjuguée, `np.conj(A.T)`) a un **spectre garanti réel** — c'est pourquoi les observables mesurables le sont.

**Code de départ**
```python
import numpy as np

def produit_hermitien(u, v):
    """Produit hermitien <u|v> = somme de conj(u_i) * v_i."""
    # TODO : une ligne avec np.vdot
    ...

def est_hermitienne(A, tol=1e-10):
    """True si A est égale à sa transposée conjuguée."""
    ...

u = np.array([1.0, 1j])
print(produit_hermitien(u, u))   # attendu : 2.0+0j (||u||²)
```

**Consigne** : « Implémentez sans `np.vdot` d'abord (boucle explicite avec `np.conj`), puis comparez avec `np.vdot`. Vérifiez les deux propriétés sur des vecteurs aléatoires complexes. »
*(Détail : la consigne demande une première implémentation manuelle — c'est elle qui est testée — puis la comparaison avec la version native enrichit la console.)*

**Tests**
1. `produit_hermitien([1, 1j], [1, 1j])` ≈ 2.0+0j (abs ≤ 1e-12)
2. antisymétrie conjuguée, vecteurs complexes aléatoires (graine 42) : ⟨u|v⟩ ≈ conjugate(⟨v|u⟩)
3. linéarité au 2ᵉ argument : ⟨u | a·v + b·w⟩ = a⟨u|v⟩ + b⟨u|w⟩
4. `est_hermitienne([[1, 2+1j], [2-1j, 3]])` → True ; `est_hermitienne([[0, 1], [-1, 0]])` → False ; hermitienne aléatoire 4×4 → True
5. conséquence spectrale : pour toute matrice hermitienne froide, `np.linalg.eigvalsh` → partie imaginaire ≈ 0 (`np.abs(np.imag(vals)).max() ≤ 1e-10`)

**Messages pédagogiques**
| Condition | Message |
|---|---|
| test 1 ≈ 0 (rend dot) | « `np.dot` ne conjugué pas : pour un vecteur complexe, np.dot(u, u) ≠ ⟨u|u⟩. Utilise `np.vdot(u, v)` — ou conjuge à la main. » |
| test 1 = 0 mais arguments inversés à l'esprit | « Convention : le conjugué tombe sur le **premier** argument. `np.vdot(v, u)` calcule l'autre convention. » |
| test 4 False à tort | « Transpose **et** conjugue : `A == np.conj(A.T)`. L'ordre des opérations (T puis conj, ou l'inverse) ne change rien. » |

**Sources** : `r.mit-1806`, `r.numpy-linalg` (`vdot`), `r.mit-1803sc` (intuition "complexes en physique"), pont annoncé vers `r.mit-804`/`r.preskill` (Ch. 8)

---

### Leçon 5 — « Itérer : les modes propres dominent »

**Objectif** : simuler une évolution linéaire discrète x ← A x et observer la domination progressive du mode dominant.

**Théorie (~140 mots)**
> Une simulation, c'est une boucle : état présent → état suivant. Pour un système linéaire en temps discret :
> $$x_{k+1} = A \, x_k \quad \Rightarrow \quad x_k = A^k x_0.$$
> Décomposons l'état initial x₀ sur les vecteurs propres : x₀ = c₁v₁ + c₂v₂. Alors :
> $$x_k = c_1 λ_1^k v_1 + c_2 λ_2^k v_2.$$
> Le mode dont **|λ| est le plus grand** grossit (ou décroît) le moins vite : il **domine** l'évolution, sauf pour un coup de chance. C'est pourquoi les valeurs propres sont la « génétique » d'un système linéaire : elles disent quel comportement survivra.

**Code de départ**
```python
import numpy as np

def evolue(x0, A, n):
    """Retourne la trajectoire : tableau (n+1, d).
    trajectoire[0] = x0, trajectoire[k] = A^k @ x0."""
    # TODO : accumulation dans une liste, puis conversion en tableau NumPy
    ...

x0 = np.array([1.0, 1.0])
A = np.array([[1.1, 0.0],
              [0.0, 0.5]])
traj = evolue(x0, A, 50)
```

**Consigne** : « Renvoyez la trajectoire complète (état initial inclus). Comparez la direction de traj[100] à votre vecteur propre dominant de la leçon 3 : la vue live (mode "Trajectoire" du labo) dessine les deux. »

**Tests**
1. `evolue(x0, A, n).shape` == (n + 1, d) pour (2-D et 3-D)
2. `evolue(x0, A, n)[0]` ≈ x0
3. `evolue(x0, A, n)[1]` ≈ `A @ x0`
4. Sur les index k ∈ {5, 17} : `traj[k]` ≡ `np.linalg.matrix_power(A, k) @ x0` (allclose, graine 42)
5. A = diag(1.1, 0.5), x0 = [1,1], n = 100 : `|traj[100][1] / traj[100][0]| ≤ 1e-6` (le mode 0.5 meurt — signature du thème)
6. Consistance avec la leçon 3 : sur A = [[1.02, 0.30], [0.10, 0.95]] (celle du mini-défi), la direction de `traj[200]` suit le ratio du vecteur propre dominant attendu ≈ 0.4723 à 2·10⁻²

**Messages pédagogiques**
| Condition | Message |
|---|---|
| shape (n, d) | « Tu renvoyes n états : il faut n+1 lignes — l'état **initial** compte dans la trajectoire. » |
| test 4 divergent | « Chaque itération consomme le résultat précédent : recalcule-tu A^k à chaque fois (coût) ou réutilises-tu ? Le test `matrix_power` sert d'oracle : si tu diverges, relis ta boucle. » |
| test 5 (le ratio ne tend pas vers 0) | « Le mode de plus grand \|λ\| ne meurt jamais tout seul : relis ta boucle d'itération — chaque état doit être multiplié par A. » |

**Sources** : `r.3b1b-eola` (ép. 14), `r.mit-1806`, `r.compphysics`, `r.numpy-linalg` (`matrix_power` pour l'oracle du test)

---

## 6. Mini-défi final : « Anatomie d'un système à deux modes »

**Principe** : aucune fonction pré-écrite. L'apprenant écrit un script autonome qui bondit le chapitre entier.

**Énoncé (affiché dans le panneau Leçon, avec le labo en mode libre)**
> On considère le système linéaire discret défini par :
> $$A = \begin{pmatrix} 1.02 & 0.30 \\ 0.10 & 0.95 \end{pmatrix}$$
> Ce système couvre deux comportements physiques : un mode **instable** (croissance) et un mode **amorti** (décroissance), selon les couplages de la matrice. Ta mission :
> 1. Trouve les deux valeurs propres (à la main ou avec `np.linalg.eig`) ;
> 2. Trouve la **direction** du vecteur propre dominant, exprimée par le ratio r = v₂ / v₁ (invariante : ni le signe ni la normalisation ne comptent) ;
> 3. Vérifie ta prédiere théorique par une **simulation** (itération de la leçon 5, au moins 200 pas) et compare les deux ;
> 4. Rends un dictionnaire :
> ```python
> anatomie = {
>     "lambda_dominant": ...,   # float
>     "lambda_amorti": ...,     # float
>     "ratio_direction": ...,   # float : v2 / v1 du vecteur propre dominant
>     "coherent_avec_simulation": ...  # bool : |ratio_simulation - ratio_direction| < 0.05
> }
> ```

**Grille de validation exacte** (tolérances élargies, chemins multiples acceptés)
| Test | Critère |
|---|---|
| `lambda_dominant` | ≈ 1.1617 ± 1e-3 (cf. note de calcul analytique : tr = 1.97, det = 0.939, λ = (1.97 ± 0.3534)/2) |
| `lambda_amorti` | ≈ 0.8083 ± 1e-3, et `lambda_dominant > lambda_amorti` |
| `ratio_direction` | ≈ 0.4723 ± 2e-2 (indépendance du signe/échelle garantie par la définition du ratio) |
| `coherent_avec_simulation` | True, **et le test re-exécute votre simulation** : ratio de `traj[200]` ≈ ratio_direction ± 0.05 |
| structure | les 4 clés présentes, types `float`/`bool` |

**Console de succès** : « Chapitre 1 validé 🎉 — débloquage du Ch. 2. Synthèse : λ_dom = 1.162 (croissance), λ_am = 0.808 (amortissement), direction dominante v ≈ (1, 0.47). »
**Console d'échec (exemples)** : « Tes lambdas sont inversés : le premier est celui de plus grand **module** — et ici λ_dom > λ_am. » ;
 « ratio_direction ≠ ratio simulé : ton évolution utilise-t-elle bien la même matrice A ? »

**Sources** : `r.mit-1806` (type de tâche : diagonalisation 2×2 — énoncé original), `r.3b1b-eola` (ép. 14), `r.numpy-linalg`

---

## 7. Laboratoire « Atelier de transformation » (spec exacte)

**Statut** : sandbox libre (non notée), accessible dès la leçon 2 ; modes progressifs** débloqués par leçon** : Transforme (L2), Spectre (L3), Trajectoire (L5).

### 7.1 Variables exposées (inspecteur)

| Variable | Type | Bornes / pas | Effet |
|---|---|---|---|
| `theta` | curseur | [−180°, +180°], pas 1° | rotation de la matrice cible |
| `kx`, `ky` | curseurs | [−2.0, +2.0], pas 0.05 | axes d'échelle (ky indicé séparément pour casser la symétrie) |
| `c` | curseur | [−1.0, +1.0], pas 0.05 | cisaillement (terme A₁₂ = c) |
| `t` | curseur | [0, 1], pas 0.01 | morph interpolation : **A(t) = (1−t)·I + t·A_cible** — l'animation « naissance » de la transformation |
| préfabriqués | boutons | Identité, Rotation 90°, Cisaille, Échelle −1 (miroir), Singularité (det=0) | positionnent les curseurs |
| `grille` | boîte | on/off | dessine la grille de coordonnées transformée |
| `vecteurs_base` | boîte | on/off | e₁ (bleu) et e₂ (rouge) + leurs images |
| `nuage` | boîte | on/off | 200 points aléatoires (graine 42) transformés |
| `spectre` | boîte | on/off | superpose les vecteurs propres **réels** normalisés + labels λ₁, λ₂ |

### 7.2 Équations affichées (KaTeX, valeurs live)

- La matrice courante sous forme numérique 2×2, mise à jour à chaque curseur.
- Sous la matrice : `det(A)`, `trace(A)`, `λ₁, λ₂` = (tr ± √(tr² − 4 det)) / 2 ; affiché a+bi quand l'argument du radical est négatif.
- Bandeau d'interprétation physique :
  - det < 0 : « le plan est retourné (orientation inversée) »
  - |det| < 0.05 : « la transformation écrase presque le plan (presque singulière) »
  - λ complexes : « pas de direction propre : la transformation tourne »

### 7.3 Rendu (contrat technique)

- Canvas 2D (Stack A) : flèches (têtes de flèche vectorielles), grille 13×13, nuage 200 points, antialiasing activé ; tracé du spectre en pointillés.
- Interpolation `t` animée : le curseur pilote ; la vue doit se recalculer en **< 16 ms** par changement (cible 60 fps, hypothèse de machine de référence : portable 2018+) `[DÉCISION OUVERTE : calibrage sur matériel cible réel]`.
- Drag : un clic sur un vecteur affiché permet de le repositionner (les coordonnées apparaissent dans la console live).

### 7.4 Console du laboratoire

- Flux continu de métriques : `A = …`, `det = …`, `λ = …`, `‖e₁′‖/‖e₁‖ = …`, `angle(e₁,e₁′) = …`.
- Événements : changement de préfabriqués, drag vectoriel, passage det ≈ 0 (alerte).
- `- [DÉCISION OUVERTE]` le prototype ne permet pas d'exécuter du code utilisateur dans le panneau labo (l'exécution reste côté éditeur) — la décision est reportée à la question 9 des clarifications.

---

## 8. Progression et sauvegarde

- État persistant local (JSON / SQLite selon stack), clés : `ch1.l<N>.{code, tests_passés, tentatives, indices_vus}` et `ch1.defi.anatomie`.
- Barre de progression = étapes validées / 6 ; badge du tableau de bord ; déblocage Ch. 2 codé par le statut du mini-défi.
- Export/import manuel de la progression `[DÉCISION OUVERTE : question 4 — aucun cloud dans le prototype]`.

---

## 9. Panneau « Sources & Pour aller plus loin » (par leçon + chapitre)

Format d'affichage exigé (tableau, chaque ligne : Titre | Auteur/Institution | Lien (domaine vérifié) | « rôle ») — contenu généré depuis les identifiants `r.*` de `INTEGRATION.md` :
- Leçon 1 → 3B1B EoLA (ép. 1–2, 9), Khan FR, NumPy basics/linalg
- Leçon → 3B1B EoLA (ép. 3–4), Strang 18.06
- Leçon 3 → 3B1B EoLA (ép. 14), Strang 18.06, docs NumPy
- Leçon 4 → Strang 18.06, docs NumPy `vdot`, annonce Ch. 8 (18.04?) — *(précis : `r.mit-804`, `r.preskill`)*
- Leçon 5 → 18.06, notes d'Oslo, docs NumPy
- Chapitre entier → Python Data Science Handbook (chap. NumPy), Scientific Python Lectures

**« Pour aller plus loin »** (mêmes sources, coupure de niveau) :
- Cours complet Strang 18.06 (vidéos + devoirs)
- 18.01 (unité Taylor) en préparation du Ch. 2
- *Essence of Linear Algebra* en une session

---

## 10. Critères d'acceptation de l'Étape 4 (prototype Ch. 1)

1. Le wireframe §3 est implémenté (4 zones A/B/C/D, responsive, contraste AA).
2. Les 5 leçons sont jouables : théorie KaTeX affichée, éditeur fonctionnel, suite de tests exécutée en sandbox, messages pédagogiques affichés à l'échec.
3. Le laboratoire tourne : curseurs → recalcul < 16 ms, modes transformé/spectre/trajectoire, console de métriques.
4. Le mini-défi valide/débloque le Ch. 2 (condition reliée à l'état sauvegardé).
5. La sauvegarde survit au redémarrage (state JSON recharge le chapitre exact où on l'a laissé).
6. Aucun contenu protégé copié : panneau sources présent sur chaque leçon, chaîne de traçabilité valide vers `INTEGRATION.md`.
