# SPEC_CH04.md — Spécification fonctionnelle et pédagogique : Chapitre 4 « Calcul numérique vectorisé »

> **Statut** : spécification Étape 7 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5 et `SPEC_CH03.md` §5. Ce fichier décrit le **delta** du Chapitre 4.
> **Traçabilité** : `r.numpy-basics`, `r.numpy-bcast`, `r.pdsh`, `r.scilectures`, `r.py-time`, `r.comp-phys`, `r.numpy-linalg`, `r.fdmbook` — voir `INTEGRATION.md` §Chapitre 4.

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : remplacer une boucle `for` par une opération vectorisée NumPy, appliquer les règles de broadcasting, économiser les allocations temporaires (`out=`, buffer pré-alloué), chronométrer honnêtement avec `time.perf_counter` et prouver le gain en chiffres — la même physique, des dizaines de fois plus vite. » |
| Durée estimée | ≈ 1 h 55 |
| Prérequis | Chapitre 3 validé (troncature/arrondi, schema vectorisé déjà touché en leçon 4) ; `np.linalg` du Ch. 1 réemployé en leçon 5 |
| Progression | 6 étapes (5 leçons + mini-défi) — barre ÷ 6 |
| Déblocage suivant | Le mini-défi débloque le Chapitre 5 |
| Temps d'exécution max | 12 s (les benchmarks du défi durent < 1 s) |
| Graines aléatoires | **Aucune** (comme le Ch. 3 : tout est déterministe — les timings varient selon la machine, jamais les valeurs) |
| Labo | « Le duel en direct » (`labo_type: "benchmark"`), débloqué dès la leçon 4 |

## 2. Progression

### Leçon 1 — « La boucle qui coûte »

**Théorie (~150 mots)** : une boucle `for` Python exécute chaque itération *dans l'interpréteur* : lire l'objet, vérifier son type, encapsuler le flottant dans un objet Python, additionner… des dizaines de nanosecondes *par élément*. NumPy lance **une seule** routine C sur le tableau contigu : le même calcul est souvent 50 à 200 × plus rapide. L'objectif du chapitre : écrire ce calcul vectorisé UNE fois, sans boucle :

$$s = \sum_{k} x_k^2 \quad \rightarrow \quad \texttt{s = np.sum(xs * xs)}.$$

Deux règles à poser d'emblée : (1) les opérations vectorisées **allouent** leur résultat (`xs * xs` crée un tableau temporaire) — sujet de la leçon 3 ; (2) la vectorisation supprime le coût d'interpréteur, **pas** la complexité algorithmique. Reste un piège d'honnêteté : un seuil de vitesse gravé dans un test de validation serait perverti par la moindre machine chargée — le ratio de vitesse s'**observe** au labo (§3), il ne se **grade** pas.

**Consigne** : implémentez `carres_boucle(xs)` (boucle `for x in xs : s += x*x`) et `carres_vect(xs) = np.sum(xs * xs)`. Comparez leurs temps sur une grille de 4001 points : l'ordre de grandeur est parlant, la preuve complète arrive au labo.

**Départ** (`ch4_l1_depart.py`) : squelettes + zone de tests (grille 1..100 → 338350 exactement, comparaison des temps affichée).

**Grille de validation exacte**
| Test | Critère |
|---|---|
| grille 1..100 boucle | `carres_boucle(np.arange(1., 101.))` = 338350.0, atol 1e-9 (somme d'entiers < 2^53 : exacte) |
| grille 1..100 vectorisé | `carres_vect(...)` = 338350.0, atol 1e-9 |
| nombres (pas tableaux) | les deux résultats ont `np.asarray(...).shape == ()` |
| grille réelle | sur `np.linspace(-1, 1, 4001)` : \|boucle − vectorisé\| ≤ 1e-8 (arrondis d'accumulation différents, valeurs O(10³)) |
| tableau vide | les deux fonctions renvoient 0.0 sur `np.array([])` sans erreur |

**Indices** (après 2/4/6 échecs) :
1. « `s = 0.0` puis `for x in xs : s += x * x` — renvoie `s`. »
2. « La version vectorisée fait tout le travail en UNE expression : `np.sum(xs * xs)` (ou `np.dot(xs, xs)`). »
3. « `np.sum` d'un tableau vide vaut 0.0 — ne testez pas `if xs` (crash sur un tableau multi-dim). »

### Leçon 2 — « Broadcasting : la règle des tailles »

**Théorie (~160 mots)** : les opérations NumPy définissent une règle d'appariement des **shapes** (alignement par la droite) : chaque dimension est compatible si elle vaut le même nombre, ou si l'une vaut **1** — alors elle se « diffuse ». Deux usages quotidiens :

- centrer une grille : `g - g.mean(axis=0)` — la moyenne `(M,)` se diffuse sur les `N` rangées ;
- ajouter un profil à chaque rangée : `g + v[None, :]` — `v` devient `(1, M)` par `np.newaxis`.

Une forme incompatible **lève une erreur `ValueError`** — ce n'est pas un bug à contourner, c'est le contrat : la règle pousse à écrire les tailles juste. Conséquence physique : **aucune boucle** sur les rangées ou colonnes d'un tableau 2D — on recalcule par axes :

$$\text{centré}_{ij} = g_{ij} - \overline{g}_{:\,j}.$$

**Départ** : `g = np.arange(12, dtype=float).reshape(4, 3)`.

**Grille de validation exacte** (oracle par boucles explicites)
| Test | Critère |
|---|---|
| `centrer_colonnes` valeurs (4×3) | `g_c[i, j] = g[i, j] − moyenne(col j)` atol 1e-12 |
| `centrer_colonnes` moyenne résiduelle | chaque colonne du résultat a \|moyenne\| ≤ 1e-12 |
| `ajouter_profils` valeurs | `g_a[i, j] = g[i, j] + v[j]` atol 1e-12, shape (4, 3) |
| `ajouter_profils` avec `v.reshape(1, M)` | même résultat (le broadcast accepte (M,) et (1, M)) |
| forme incompatible | `ajouter_profils(g4×3, v4)` **lève** une exception (try/except : tout `Exception` convient) |

**Consigne** : implémentez `centrer_colonnes(g)` et `ajouter_profils(g, v)` — UNE expression chacun ; testez ensuite la forme incompatible et lisez l'erreur NumPy.

**Indices** :
1. « `numpy` fait la moyenne par axe : `g.mean(axis=0)` renvoie un tableau (M,) ; la soustraction diffuse automatiquement. »
2. « `v[None, :]` (ou `v[np.newaxis, :]`) transforme (M,) en (1, M) : il se diffuse sur les N rangées sans boucle. »
3. « (4, 3) + (4,) est incompatible (alignement par la droite : 3 contre 4). L'erreur `ValueError: operands could not be broadcast together` est normale. »

### Leçon 3 — « Allocation : les temporaires »

**Théorie (~150 mots)** : chaque expression NumPy alloue son résultat. La chaîne `u[1:-1] + r*(u[2:] - 2*u[1:-1] + u[:-2])` (leçon 4 du Ch. 3) alloue **4 tableaux temporaires par pas** — pour 10⁶ points et 400 pas : ~1,6·10⁹ écritures d'allocation. Trois gestes de l'habitué :

- `np.empty(n)` / `np.empty_like(a)` : pré-allouer ;
- `np.add(a, b, out=c)` : écrire dans un buffer existant (l'allocation superflue évitée) ;
- `a += b` : additionner in-place (attention à l'aliasing : `u[1:-1] += expr` évalue d'abord `expr` *entièrement* — le cœur du pas de diffusion reste correct, mais il alloue quand même le membre droit).

Leçon à retenir : **on ne peut pas éviter un temporaire pour `r*(u[2:]-2u+u[:-2])` avec `+=` seul** (il faut `out=` et une décomposition d'opérations) ; ce qu'on peut éviter, c'est *réallouer* le buffer de sortie à chaque appel. Le labo montre le gain (variantes avec / sans temporaire).

**Consigne** : implémentez `ajoute(a, b, out=None)` — si `out` est fourni, écrire dedans avec `np.add(a, b, out=out)` et renvoyer **out lui-même** ; sinon allouer avec `np.empty_like(a)`.

**Grille de validation exacte**
| Test | Critère |
|---|---|
| out=None : valeurs | `ajoute(a, b)` = `a + b` atol 1e-12, dtype flottant |
| out=None : NOUVEAU tableau | le retour n'est pas `a` (identité d'objet) |
| out fourni : identité | `np.add` renvoie `out` : `ajoute(a, b, out=c) is c` — vérifié avec `is` |
| out fourni : contenu | `c` contient bien `a + b` après l'appel |
| forme incompatible | `ajoute(a(4,), b(5,), out)` lève une exception |

**Indices** :
1. « `c = np.empty_like(a)` alloue un tableau de la même forme et du même dtype (non initialisé). »
2. « `np.add(a, b, out=c)` écrit le résultat directement dans `c` — et le renvoie. »
3. « `return out` — pas `return np.add(a, b, out=out)` recalculé : un seul appel suffit. »

### Leçon 4 — « Chronométrer honnêtement »

**Théorie (~160 mots)** : mesurer mal est pire que ne pas mesurer : un résultat faux **décide** mal. Les quatre règles du benchmark honnête, appliquées tout au long du parcours :

1. **préchauffer** : le premier appel charge les caches/imports — on l'exécute et on ne LE COMTE PAS ;
2. **répéter** : jamais une seule mesure — risque d'interruption système, collecte GC… ;
3. **garder une taille assez grande** : le bruit de résolution (\~1 µs) doit rester << le temps mesuré (viser ≥ 1 ms) ;
4. **comparer le même volume de travail** : mêmes tailles, mêmes données, hors allocation du tableau test.

L'horloge : `time.perf_counter()` — horloge **monotone** haute résolution (jamais `time.time`, qui peut reculer). En sortie : la **liste des temps** — on en tire au besoin min/médiane, jamais une moyenne naïve (les valeurs extrêmes polluent).

**Départ** : fixture `xs = np.arange(1., 51.)` + lambda qui somme avec `sum(...)`.

**Grille de validation exacte** (oracle déterministe par compteur d'appels — aucune assertion de vitesse)
| Test | Critère |
|---|---|
| préchauffage non compté | une closure compteur passe de 0 à `reps + 1` appels après `chrono(f, reps)` : le préchauffage compte pour 1 appel |
| longueur | `len(ts) == reps` |
| temps positifs | tous les temps `> 0` |
| types | liste (ou tuple) de flottants |
| reps = 1 | `chrono(f, 1)` → 1 mesure, 2 appels au total |

**Consigne** : implémentez `chrono(f, reps=3)` : préchauffage (1 appel, non compté) puis `reps` mesures en liste.

**Indice** :
1. « Deux appels distincts : un avant la boucle (préchauffage), puis le motif `t0 = time.perf_counter() ; f() ; t1 = time.perf_counter() ; temps.append(t1 - t0)` répété `reps` fois. »
2. « Renvoie la LISTE des temps, pas leur somme ni leur moyenne : le choix (min/médiane) appartient à l'appelant. »
3. « Cas aux bornes : `reps` doit rester exactement le nombre de mesures comptées — ni un de plus, ni un de moins. »

### Leçon 5 — « La matrice qui remplace la boucle »

**Théorie (~170 mots)** : le pas de diffusion a une forme matricielle exacte (leçon 5 du Ch. 3) : `u_int^{m+1} = (I + rA) u_int^m`. NumPy l'exécute en **une seule opération C** : `G @ u[1:-1]` — pas une boucle Python, pas de slicing multi-expression. Deux leçons d'honnêteté :

1. Les bords restent figés : la matrice agit sur les J−2 points intérieurs ; on recopie `u[0]`, `u[-1]`.
2. **La vectorisation ne remplace pas l'analyse algorithmique** : le produit matrice-vecteur coûte O(J²) par pas (J = points intérieurs) quand le schéma stride ne coûte que O(J) — à J = 1000, la « belle » matrice est ~1000× plus lente PAR PAS (le gain C/Python la sauve…) et O(J²) mémoire. C'est exactement le dilemme du Ch. 9 (matrices creuses). Ici : on écrit le pas matriciel une fois, on le VÉRIFIE contre le pas stride, et on garde au labo la comparaison des vitesses. Précision d'honnêteté : la forme G = I + rA suppose des bords figés **et nuls** (Dirichlet homogène — le cas de la bosse sin² du Ch. 3) ; avec des bords non nuls il faut ajouter r·u_bord aux première/dernière lignes.

**Consigne** : implémentez `pas_matrice(u, r)` : `G = I + r·matrice_laplacien(J)` (recopiez les leçons 4 et 5 du Ch. 3), `v[1:-1] = G @ u[1:-1]`, bords figés. Testez l'égalité contre `pas_diffusion`.

**Grille de validation exacte** (bosse `sin²(π·linspace(0, 1, 61))` comme au Ch. 3)
| Test | Critère |
|---|---|
| égalité du cœur, r = 0.35 | `pas_matrice(bosse, r)` vs `pas_diffusion(bosse, r)` : atol 1e-12 (associations flottantes différentes : ulps) |
| bords figés | `v[0] == u[0]` et `v[-1] == u[-1]` exacts |
| r = 0 : identité | `pas_matrice(bosse, 0.0)` == exactement la bosse (`np.array_equal`) |
| plateau intérieur, bords nuls | `pas_matrice` == `pas_diffusion` sur plateau [0, 4.2×4, 0], r = 1.0 (atol 1e-12) |
| cas 5 points | `[0,0,1,0,0]`, r = 0.5 → `[0, 0.5, 0, 0.5, 0]` atol 1e-15 |
| 10 pas consécutifs | 10 × `pas_matrice` == 10 × `pas_diffusion` (atol 1e-11) |

**Indices** :
1. « `G = np.eye(J) + r * matrice_laplacien(J)` où J = u.size − 2 : la matrice agit sur les points INTÉRIEURS. »
2. « `v = u.copy()` d'abord, puis `v[1:-1] = G @ u[1:-1]` — les bords restent ceux de u. »
3. « `np.eye(J) @ x` = x ; donc à r = 0 la fonction est une identité facile à tester d'abord. »

### Mini-défi — « Le duel des implémentations »

**L'histoire** : tu as maintenant les trois implémentations — boucle Python (l'interpréteur paye à chaque élément), opération vectorisée (la routine C, avec temporaire), produit scalaire `np.dot` (fusionné BLAS, sans temporaire). Il reste à en faire la PREUVE chiffrée, avec la méthode honnête de la leçon 4.

**Consigne** : recopiez `chrono` (leçon 4) et vos trois variantes du noyau somme des carrés sur la grille **imposée** `xs = np.arange(1.0, N_DUEL + 1.0)`, N_DUEL = 200 000. Chronométrez chacune (min sur 3 mesures), remplissez :

```python
duel = {
    "t_boucle": …,    # min des mesures (s)
    "t_vect":   …,
    "t_dot":    …,
    "ratio":    …,    # t_boucle / min(t_vect, t_dot)
}
```

**Théorie (~120 mots)** : le « ratio » est le chiffre qui compte : s'il tombe en dessous de ~2, le symptôme d'une erreur de méthode (mesurer l'allocation du tableau test, tailles différentes, pas de préchauffage) — pas un défaut de NumPy. La physique du gain : la boucle dépense l'interpréteur pour chaque élément ; les deux variantes NumPy délèguent à une routine C ; `np.dot` délègue même à une routine BLAS fusionnée. Attends-toi à 50-200× — mais la suite n'exige que ratio ≥ 1.5 : la mesure doit rester vraie sur toutes les machines.

**Grille de validation exacte** (oracle indépendant : `n(n+1)(2n+1)/6` et ré-exécution des trois variantes)
| Test | Critère |
|---|---|
| structure | `duel` contient les 4 clés, non None |
| types | les 4 valeurs sont des flottants |
| valeurs égales | \|boucle(xs_o) − S\| ≤ 1 (S = exact) et idem pour `duel_vect`, `duel_dot` sur xs_o = oracle (atol 1.0 : somme entière exacte) |
| plancher physique | `t_boucle ≥ 3e-3` s (200 000 itérations d'interpréteur ne peuvent pas aller plus vite — capture les dictionnaires fabriqués) |
| dominance | `t_vect ≤ t_boucle` et `t_dot ≤ t_boucle` |
| cohérence du ratio | \|ratio − t_boucle/min(t_vect, t_dot)\| ≤ 0.35·max(ratio, 1) (attrape un ratio inventé dans le mauvais sens) |
| ratio plausible | `ratio ≥ 1.5` (typiquement 50-200 ; le seuil bas laisse la machine respirer) |

**Console de succès** : « Chapitre 4 validé 🎉 — ratio = X × : la même somme, des dizaines de fois plus vite, mesurée honnêtement. La vectorisation est un réflexe, pas une magie : au Ch. 5, tu la réutilises dans Euler. »
**Console d'échec** : « t_boucle < 3 ms : ce n'est pas une boucle de 200 000 itérations — vérifie N_DUEL et que ta fonction boucle vraiment. » ; « ratio invraisemblable : chronomètre les TROIS variantes avec la MÊME grille et le même chrono (min sur 3), sans compter l'allocation de xs. »

**Indices** :
1. « `xs = np.arange(1.0, N_DUEL + 1.0)` partagé par les trois variantes — alloué UNE fois, hors chronométrage. »
2. « min(chrono(lambda: duel_boucle(xs), 3)) pour chaque variante : le min élimine les interruptions de fond. »
3. « ratio = t_boucle / min(t_vect, t_dot) — si tu obtiens ratio < 1, tu as inversé les rôles. »

## 3. Labo « Le duel en direct » (`labo_type: "benchmark"`)

**Type** : sandbox libre (non notée). Débloqué dès la **leçon 4** (`estDeverrouillee("l4")`). Le calcul est exécuté en **NumPy réel par le worker** (branche `type: "labo"` dédiée, code Python généré par l'app, `labo4_donnees` lu côté JS) — **découplé du code de l'apprenant**, immiscé dans une fonction Python séparée pour ne pas polluer le namespace.

**Contrôles (inspecteur delta du Ch. 4)** :
| Contrôle | Bornes / valeurs | Effet |
|---|---|---|
| noyau (select) | `somme des carrés` (défaut) / `pas de diffusion` | le calcul benchmarké |
| taille N (curseur log₁₀) | [3, 6], pas 0.25, défaut 4.0 | N = 10^curseur (1 000 → 1 000 000 points) |
| répétitions (curseur) | [1, 8], pas 1, défaut 3 | max de répétitions (le moteur en coupe à 1 si un passage > 150 ms) |
| bouton « Mesurer » | `btn-mesurer` | lance le benchmark dans le worker |

**Noyaux (Python, référence — tout est original)** :
- `somme des carrés` : ① boucle `for x in xs: s += x*x` ② `np.sum(xs*xs)` (temporaire) ③ `np.dot(xs, xs)` (fusionné, sans temporaire) ;
- `pas de diffusion` (J = N points, bosse sin²) : ① boucle `for j in 1..J-2` ② slicing vectorisé (tel quel leçon 4 du Ch. 3).

**Moteur de mesure** (dans le code généré) : préchauffage 1 passage non compté ; répétitions adaptatives (estimé < 50 ms → `reps`, < 150 ms → 3, sinon 1) ; MIN des durées. **Horloge** : `time.perf_counter`.

**Rendu (Canvas)** : barres horizontales par variante, largeur ∝ log₁₀(t), étiquette `nom + ms (fmtSci)` ; couleurs : boucle = rouge (`#ff5a63`), vectorisé = bleu (`#6fb7ff`), dot/sans temporaire = vert (`#7ad97a`) ; tout en haut le ratio boucle/meilleure variante en gros ; cohérence numérique affichée (les variantes donnent le même résultat). Le changement d'un contrôle invalide les données (le canvas affiche « Cliquez Mesurer »).

**Console pédagogique (bloc D)** : noyau, N, temps par variante, ratio, rappel honnête (« la boucle Python paye l'interpréteur ; NumPy une routine C — la mémoire temporaire est le sujet de la leçon 3 »). Pendant la mesure : bouton « Mesurer » + « Exécuter/Vérifier » désactivés (worker occupé) ; timeout 15 s → moteur réinitialisé, message sous la console.

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 4, titre: "Calcul numérique vectorisé", json: "../content/lecons_ch04.json", labo: "benchmark" }`.
- État : `etat.labo4 = { noyau, taille, reps }` (défauts : "somme", 4.0, 3).
- `majModesLabo()` à 4 voix : `#labo-mode` masqué dès que le chapitre ≠ 1 ; un seul `#inspecteur-N` visible par chapitre ; message de déblocage « dès la leçon 4 ».
- `dessiner()` : dispatch `benchmark` → `dessinerDuel()`.
- `initLabo4()` : cache les contrôles, greffes `input`/`click`, restauration depuis `etat.labo4`.
- **Worker** : branche `type: "labo"` — exécute le code généré (fonction `_duel_labo4()` isolée), lit `py.globals.get("labo4_donnees")`, postMessage `{type:"labo-donnees", donnees}` / `{type:"labo-erreur", texte}` ; main : garde `laboEnCours`, désactive les boutons, timeout indépendant 15 s.
- `index.html` : `#inspecteur-4` (select `r-noyau`, curseurs `r-taille`/`r-reps`, note `.labo-note`, bouton `btn-mesurer`).
- `styles.css` : sélecteurs étendus à `#inspecteur-4` ; styles du bouton de mesure.

## 5. Critères d'acceptation Étape 7 (code)

1. Le chapitre 4 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 3.
2. Les 5 leçons jouables : départs, sandbox, suites exactes déterministes, messages pédagogiques conditionnels.
3. Laboratoire « Le duel en direct » : 2 noyaux, barres log à l'échelle, ratio affiché, cohérence numérique indiquée ; les labos Ch. 1-3 restent intacts.
4. `python3 tools/selftest_ch04.py` : 100 % des tests avec les références + 2 contrôles négatifs probants (« préchauffage », « plancher »).
5. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 4.
6. Aucune graine aléatoire dans le contenu du chapitre (les timings varient, jamais les valeurs attestées).
