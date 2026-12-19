# SPEC_CH16.md — Spécification fonctionnelle et pédagogique : Chapitre 16 « Capstone et bilan »

> **Statut** : spécification Étape 19 (cycle par chapitre, chapitre CAPSTONE — clôture du prototype). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH07.md` (réemploi du harnais `_chk`/`_msg`, ancres à la leçon n = 1 + oracles), `SPEC_CH11.md` (labo événementiel, noyau JS hors du code de l'apprenant), `SPEC_CH12.md` §3-4 (noyau JS extrait verbatim au pont), `SPEC_CH13.md` (l'honnêteté des mesures : temps JAMAIS ancrés). Ce fichier décrit le **delta** du Chapitre 16 — le dernier du prototype : **aucune nouvelle notion**, tout est revu, recopié, assemblé et vérifié. Règle des chapitres 3-11/13-16 : **AUCUNE graine** — tout est DÉTERMINISTE de bout en bout. Honnêteté des mesures (règle Ch. 13-15, inscrite dans le rapport du capstone) : les TEMPS et les `getsizeof` absolus ne sont JAMAIS ancrés — les seules ancres sont les COMPTEURS, les ENTIERS, les RÉSULTATS bit-exacts et les RELATIONS structurelles. Toutes les ancres ci-dessous ont été **calculées avant rédaction** par LE vérificateur autoritaire (`/tmp/opencode/verify_ch16_final.py`, exit 0 → `/tmp/opencode/ancres_ch16_final.txt`) et le miroir JS du labo est prouvé bit-exact par le pont.

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Numéro / titre | Ch. 16 — Capstone et bilan |
| Fichier contenu | `content/lecons_ch16.json` |
| Leçons | 5 (l1..l5) + 1 mini-défi |
| Tests | **38** (6/leçon × 5 + 8/défi) |
| Contrôles négatifs | **2** probants (« STABLE » leçon 3, « ENTROPIE » leçon 2) |
| Labo | « Banc d'essai des EDO raides » (`labo_type: "banc-essai"`, JS pur, **ÉVÉNEMENTIEL** — recalcul aux curseurs, aucune boucle rAF) |
| Déblocage | débloqué par le mini-défi du Ch. 15 ; le labo se débloque dès la **leçon 3** ; le défi ne débloque aucun chapitre (`suivant.chapitre: null`, fin du prototype) |
| `progression_total` | 6 ; `temps_execution_max_s` : 4 |
| Suivant | bannière finale « Fin du prototype — 16 chapitres » |
| Candidats du Ch. 15 prolongés | (B) TEBD par valeurs propres sans SVD (l2) ; (C) EDO raide explicite/RK4/implicite (l3-l5) ; (A) Barnes-Hut est rappelé dans la boussole (l5) |

## 2. Leçons

### Leçon 1 — « Bilan des 15 chapitres »

**Théorie (~195 mots)** : un parcours ne se résume pas par une liste de titres, il se **CARTographie**. Les quinze chapitres du prototype se répartissent en sept domaines — fondations (Ch. 1-4), edo_edp (Ch. 5, 6, 9), physique (Ch. 7), quantique (Ch. 8, 10, 11), stochastique (Ch. 12), performance (Ch. 13, 14), projet (Ch. 15) — avec les comptes 4, 3, 1, 3, 1, 2, 1 (total 15). La carte rend l'intégrité vérifiable par un contrat : numéros 1..15 uniques dans l'ordre, domaines valides, total exact. Un bilan honnête classe aussi les domaines par poids (comptes décroissants, puis nom) et expose les chapitres de chaque domaine.

**Consigne** : implémentez `parcours()` — les 15 triplets (numéro, titre, domaine) — `domaines()` — le tuple des 7 domaines — `comptes(parcours)` — le dict des comptes par domaine — `chapitres_du_domaine(parcours, domaine)` — numéros triés ([] si inconnu) — `classement(parcours)` — domaines par compte décroissant puis nom croissant — et `integrite(parcours)` — le contrat booléen.

**Départ** (`ch16_l1_depart.py`) : squelettes des SIX fonctions (docstring : les 15 entrées, les 7 domaines, les comptes, le filtre trié, le classement, le contrat), zone de tests locale.

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| le parcours | `parcours()` : list de 15 tuples de 3 éléments, numéros `[1..15]`, premier `(1, "Algèbre linéaire pour la physique", "fondations")`, dernier `(15, "Projet de spécialisation au choix", "projet")`, tous domaines valides (message « parcours ») |
| les domaines | `domaines()` == `("fondations", "edo_edp", "physique", "quantique", "stochastique", "performance", "projet")`, tuple de 7 (message « domaines ») |
| les comptes | `comptes(p)` == `{"fondations": 4, "edo_edp": 3, "physique": 1, "quantique": 3, "stochastique": 1, "performance": 2, "projet": 1}` et `sum == 15` (message « comptes ») |
| chapitres par domaine | quantique `[8, 10, 11]`, edo_edp `[5, 6, 9]`, performance `[13, 14]`, fondations `[1, 2, 3, 4]`, inconnu `[]` (message « chapitres ») |
| le classement | `["fondations", "edo_edp", "quantique", "performance", "physique", "projet", "stochastique"]`, len 7 (message « classement ») |
| l'intégrité | `integrite(p) is True` ; copies fautives (sans ch. 15, domaine inconnu, doublon, désordre) → `False` (message « intégrité ») |

**Indices** :
1. « `comptes(parcours)` : `c = {d: 0 for d in DOMAINES}` puis `c[d] += 1` — toujours renvoyer les 7 clés, même à zéro. »
2. « `chapitres_du_domaine` : `return sorted(num for num, _, d in parcours if d == domaine)` — un domaine inconnu donne naturellement `[]`. »
3. « `integrite` : numéros `== list(range(1, 16))`, tous les domaines dans `DOMAINES`, `sum(comptes(parcours).values()) == 15`. »

### Leçon 2 — « TEBD : intrication par valeurs propres »

**Théorie (~195 mots)** : le candidat (B) écarté au Ch. 15 — la chaîne **TEBD** — revient dépouillé de sa SVD : à deux qubits, tout se calcule à la main. L'état initial `|+⟩|+⟩ = (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2` (quatre amplitudes réelles 0.5). La porte diagonale `exp(−i·θ·Z⊗Z/2)` multiplie 00 et 11 par `e^(−iθ/2)` et 01, 10 par `e^(+iθ/2)` : avec `c = cos θ`, `s = sin θ`, indices 0 et 3 → `(re·c + im·s, im·c − re·s)`, indices 1 et 2 → `(re·c − im·s, im·c + re·s)`. La **matrice réduite** du qubit A par trace partielle sur B : `r00 = |ψ00|² + |ψ01|²`, `r11 = |ψ10|² + |ψ11|²`, `re01 = ψ00·conj(ψ10) + ψ01·conj(ψ11)` (et sa partie imaginaire). Pour une matrice hermitienne 2×2 : trace T, déterminant D, valeurs propres `λ± = (T ± √max(0, T² − 4D))/2`. L'**entropie d'intrication** `S = −Σ λᵢ ln λᵢ` : nulle à θ = 0, maximale à θ = π/4 (`λ = (0.5, 0.5)`, `S = ln 2 = 0.6931471805599453`) ; à θ = 0.4, `λ = (0.8483533546735826, 0.1516466453264173)` et `S = 0.4255547592869223`.

**Consigne** : implémentez `etat_plus()` — (re, im) de |+⟩|+⟩ — `appliquer_zz(re, im, theta)` — la porte diagonale — `rho_a(re, im)` — la matrice réduite 2×2 `{r00, r11, re01, im01}` — `eigenvalues_rho(rho)` — `(λ₁, λ₂)` — et `entropie_tebd(theta)` — `S = −Σ λᵢ ln λᵢ`.

**Départ** (`ch16_l2_depart.py`) : squelettes des CINQ fonctions, zone de tests locale.

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| l'état \|+⟩\|+⟩ | `re == [0.5, 0.5, 0.5, 0.5]`, `im == [0.0]*4`, norme² `== 1.0` exact (message « plus ») |
| la porte ZZ | θ = 0 : identité AU BIT ; θ = 0.4 : `re = 0.46053049700144255` ×4, `im = [−0.19470917115432526, +0.19470917115432526, +0.19470917115432526, −0.19470917115432526]` (1e-15) |
| rho_A | clés `{r00, r11, re01, im01}` ; θ = 0.4 : `r00 = r11 = 0.5`, `re01 = 0.3483533546735827`, `im01 = 0.0` ; θ = 0 : `re01 = 0.5`, `im01 = 0.0` |
| les valeurs propres | θ = 0.4 : `(0.8483533546735826, 0.1516466453264173)`, somme 1.0 ; θ = 0 : `(1.0, 0.0)` ; θ = π/8 : `(0.8535533905932737, 0.14644660940672627)` |
| l'entropie | `S(0) == 0.0`, `S(0.4) = 0.4255547592869223` (1e-12), `S(π/4) = 0.6931471805599453` (1e-12), `S(π/2) ≈ 0.0` (message « ENTROPIE ») |
| le curseur θ | `S(−0.4) == S(0.4)`, `S(0.1) = 0.05584851174604988`, `S(0.1) < S(0.4) < S(π/4)`, `S(π/2) == 0.0` |

**Indices** :
1. « `appliquer_zz` : indices 0 et 3 → `(re*c + im*s, im*c − re*s)` ; indices 1 et 2 → `(re*c − im*s, im*c + re*s)` ; à θ = 0, cos = 1 et sin = 0 → identité exacte. »
2. « `rho_a` : `re01 = re0·re2 + im0·im2 + re1·re3 + im1·im3` ; `im01 = im0·re2 − re0·im2 + im1·re3 − re1·im3`. »
3. « `eigenvalues_rho` : `T = r00 + r11` ; `D = r00·r11 − (re01² + im01²)` ; `λ± = 0.5·(T ± math.sqrt(max(0.0, T·T − 4·D)))`. Entropie : ignorer `λ ≤ 0`, retrancher `λ·math.log(λ)` — logarithme NÉPÉRIEN. »

### Leçon 3 — « EDO raide : explicite contre implicite »

**Théorie (~195 mots)** : le candidat (C) — l'intégrateur pour **EDO raide** — se juge sur l'équation test `y' = −λy`, `y(0) = 1`, solution `e^(−λt)`. Un pas `dt` multiplie l'amplitude par un **facteur d'amplification** `R(z)` où `z = λ·dt` : Euler explicite `R = 1 − z` ; RK4 `R = 1 − z + z²/2 − z³/6 + z⁴/24` ; implicite (Euler rétrograde) `R = 1/(1 + z)`. Après n pas, `y_n = R(λ·dt)^n`. La **stabilité** exige `|R(z)| ≤ 1` — bord inclus : à z = 2.0, l'explicite vaut −1.0, stable pile, à z = 2.0001 il explose. Sur l'axe réel, la frontière est 2.0 pour l'explicite, `Z_RK4 = 2.785293563405282` pour RK4 (`R ≈ 0.9999999999999996`), aucune pour l'implicite. À z = 5 (λ = 50, dt = 0.1, n = 10) : facteurs `−4.0`, `13.708333333333336`, `0.16666666666666666` ; suites `1048576.0`, `234340073814.263`, `1.6538171687920194e−08`. Le prix : `n`, `4n`, `2n` opérations élémentaires.

**Consigne** : implémentez `facteur(methode, z)` — `R(z)` pour `"explicite"`, `"rk4"` et `"implicite"` (sinon `ValueError`) — `stable(methode, z)` — `|R(z)| ≤ 1.0` bord inclus — `integrer(lam, dt, n, methode)` — `y_n = R(λ·dt)^n` par multiplications successives — `cout(methode, n)` — `n / 4n / 2n` — et `erreur(lam, dt, n, methode)` — `|y_n − exp(−λ·dt·n)|`.

**Départ** (`ch16_l3_depart.py`) : squelettes des CINQ fonctions, zone de tests locale.

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| R(z = 5) | `−4.0` / `13.708333333333336` (1e-12) / `0.16666666666666666` (1e-15) ; à z = 0 : les trois `== 1.0` (message « facteurs ») |
| R aux pas moyens | z = 2 : `−1.0` / `0.33333333333333337` / `0.3333333333333333` ; z = 2.5 RK4 `0.6484375000000002` ; z = 0.5 : `0.5` / `0.6067708333333333` / `0.6666666666666666` ; z = 0.1 : `0.9` / `0.9048375000000001` / `0.9090909090909091` |
| stable | z = 5 → `(False, False, True)` ; z = 2 → `(True, True, True)` ; z = 2.5 → `(False, True, True)` ; explicite 2.0001 `False` ; RK4 à `Z_RK4` : `R = 0.9999999999999996`, stable `True` ; RK4 à 2.8 : `1.0223999999999998`, `False` (message « STABLE ») |
| intégrer | λ = 50, dt = 0.1, n = 10 : `1048576.0` / `234340073814.263` (1e-2) / `1.6538171687920194e-08` (1e-23) |
| le coût | n = 10 → `[10, 40, 20]` ; n = 100 → `[100, 400, 200]` |
| l'erreur | λ = 5, dt = 0.1, n = 10 (z = 0.5) : `0.005761384499085467` / `2.6728472295035714e-05` / `0.010603582916747139` et `e_rk4 < e_exp < e_imp` |

**Indices** :
1. « `facteur` : `"explicite"` → `1.0 - z` ; `"rk4"` → `z2 = z*z` puis `1.0 - z + z2/2.0 - z2*z/6.0 + z2*z2/24.0` ; `"implicite"` → `1.0 / (1.0 + z)`. »
2. « `stable` : `abs(facteur(methode, z)) <= 1.0` — comparer avec `<=` et non `<`. »
3. « `integrer` : `f = facteur(methode, lam * dt)` ; boucle `n` fois `y *= f` — pas de `pow`. `cout` : `{"explicite": n, "rk4": 4*n, "implicite": 2*n}[methode]`. »

### Leçon 4 — « Ordre observé et somme compensée »

**Théorie (~195 mots)** : deux mesures, une même exigence : ne pas croire ce que l'on calcule. D'abord l'**ordre de convergence observé** : on divise le pas par deux en doublant le nombre de pas pour garder le même temps final T = dt·n, puis `ratio = e(dt, n) / e(dt/2, 2n)` et l'ordre est son `log₂`. À λ = 5, dt = 0.01, n = 100 : explicite `0.9781444170631268`, RK4 `4.030082813259511`, implicite `1.0202584641780166` (et à pas plus gros λ = 5, dt = 0.1, n = 10 : `0.6918114872843903`, `4.305593472307281`, `1.1460723969436792` — l'ordre est asymptotique). Ensuite l'**addition flottante** : la somme naïve de `[1e16, 1.0, −1e16]` rend `0.0` ; la **somme compensée de Neumaier** accumule l'erreur dans un second registre et rend `1.0`, comme `math.fsum`. Même constat avec `[1e100, 1.0, 1.0, −1e100]` (0.0 contre 2.0) et `[0.1]×10` (`0.9999999999999999` contre `1.0`).

**Consigne** : implémentez `ratio_convergence(lam, dt, n, methode)` — `e(dt, n)/e(dt/2, 2n)` — `ordre_observe(lam, dt, n, methode)` — `log₂` du rapport — `somme_naive(xs)` — accumulation séquentielle — et `somme_neumaier(xs)` — accumulateur s + compensation c, résultat `s + c`.

**Départ** (`ch16_l4_depart.py`) : squelettes des QUATRE fonctions + briques recopiées de la leçon 3 (`facteur`, `integrer`, `erreur`), zone de tests locale.

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| ratio de convergence | (5, 0.01, 100) : `1.9699300704133687` / `16.337131764800457` / `2.028282301343999` (1e-12 / 1e-10 / 1e-12) |
| ordre observé | (5, 0.01, 100) : `0.9781444170631268` / `4.030082813259511` / `1.0202584641780166` (1e-12 / 1e-11 / 1e-12) |
| ordre, gros pas/autre λ | (5, 0.1, 10) : `0.6918114872843903` / `4.305593472307281` / `1.1460723969436792` ; (2, 0.05, 40) : `0.9734017194569802` / `4.060221387138829` / `1.0217756847671047` |
| somme naïve | `[1e16, 1.0, −1e16] → 0.0` ; `[1e100, 1.0, 1.0, −1e100] → 0.0` ; `[0.1]×10 → 0.9999999999999999` ; `[1.0, 1e−16, 1.0, −1.0] → 1.0` |
| Neumaier | `1.0` / `2.0` / `1.0` / `1.0` et `== math.fsum` sur les quatre témoins |
| cohérence | pour les 3 méthodes × 3 configurations : `ratio > 1.0` et `|2^ordre − ratio| < 1e-10·ratio` |

**Indices** :
1. « `ratio_convergence` : `e1 = erreur(lam, dt, n, methode)` ; `e2 = erreur(lam, dt / 2.0, 2 * n, methode)` ; `return e1 / e2`. »
2. « `ordre_observe` : `return math.log2(ratio_convergence(...))`. »
3. « `somme_neumaier` : `t = s + x` ; si `abs(s) >= abs(x)` : `c += (s - t) + x` ; sinon `c += (x - t) + s` ; `s = t` ; `return s + c` — la compensation UNE fois à la fin. »

### Leçon 5 — « Choisir la méthode : le guide de décision »

**Théorie (~195 mots)** : un cours de calcul scientifique se termine par une **boussole**. Pour `y' = −λy` sur [0, T], chaque méthode explicite impose `ceil(λ·T / z_limite)` pas stables (`z_limite = 2.0` pour l'explicite, `Z_RK4 = 2.785293563405282` pour RK4) ; l'implicite n'en exige qu'un. Le coût stable multiplie par le coût par pas (1, 4 ou 2) : à λ = 50, T = 1 → 25 / 18 / 1 pas, soit 25 / 72 / 2 opérations ; à λ = 100, T = 2 → 100 / 288 / 2. La leçon rassemble les six réflexes du parcours dans un `GUIDE` : raide → implicite (Ch. 16), n_corps → barneshut (Ch. 15), etat_quantique_grand → mps (Ch. 14), edp → differences_finies (Ch. 9), stochastique → monte_carlo (Ch. 12), integrale_lisse → rk4 (Ch. 6). Chaque entrée porte la méthode ET le chapitre qui l'a construite : la boussole est aussi un index du cours.

**Consigne** : implémentez `z_limite(methode)` — `2.0` / `Z_RK4` / `None` (`ValueError` sinon) — `pas_min(methode, lam, T)` — `max(1, ceil(λ·T / z_limite))` ou `1` si inconditionnel — `cout_stable(methode, lam, T)` — `pas_min × coût par pas — `guide()` — le dict des 6 problèmes — et `choisir(probleme)` — copie du conseil, `KeyError` si inconnu.

**Départ** (`ch16_l5_depart.py`) : squelettes des CINQ fonctions, zone de tests locale.

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| z_limite | `2.0` / `2.785293563405282` / `None` |
| pas_min (50, 1) | `[25, 18, 1]` |
| pas_min autres | (100, 2) → `[100, 72, 1]` ; (5, 1) → `[3, 2, 1]` ; (1, 1) → `[1, 1, 1]` ; (2, 1) → `[1, 1, 1]` (bord z = 2 pile) |
| cout_stable | (50, 1) → `[25, 72, 2]` ; (100, 2) → `[100, 288, 2]` ; (5, 1) → `[3, 8, 2]` |
| le guide | 6 clés : raide → {implicite, 16}, n_corps → {barneshut, 15}, etat_quantique_grand → {mps, 14}, edp → {differences_finies, 9}, stochastique → {monte_carlo, 12}, integrale_lisse → {rk4, 6} |
| choisir | `choisir("raide") == {"methode": "implicite", "chapitre": 16}` ; la copie mutée ne corrompt pas `guide()` ; `choisir("inconnu")` lève `KeyError` |

**Indices** :
1. « `z_limite` : `"explicite"` → `2.0` ; `"rk4"` → `Z_RK4` ; `"implicite"` → `None` ; sinon `raise ValueError(methode)`. »
2. « `pas_min` : `zl = z_limite(methode)` ; si `zl is None` → `return 1` ; sinon `max(1, int(math.ceil(lam * T / zl)))`. »
3. « `choisir` : `g = guide()` ; si `probleme not in g` → `raise KeyError(probleme)` ; `return dict(g[probleme])` — une COPIE. »

### Mini-défi — « Le rapport final du capstone »

**L'histoire** : le capstone ne produit pas une nouvelle simulation : il produit un **RAPPORT**. `rapport(n=10, lam=50, theta=0.4)` rend un dictionnaire à CINQ familles, entièrement déterministe. `bilan` : 15 chapitres, 7 domaines, `complet: True`. `tebd` : entropie `0.4255547592869223`, `lambda_max 0.8483533546735826`, `lambda_min 0.1516466453264173`. `raide` : `z = 5.0`, facteurs `−4.0 / 13.708333333333336 / 0.16666666666666666`, stables `False / False / True`, suites `1048576.0 / 234340073814.263 / 1.6538171687920194e−08`. `audit` : `somme_naive 0.0`, `somme_neumaier 1.0` sur `[1e16, 1.0, −1e16]`, `temps_ancres: False`, `statut_ops: "exact"`, `statut_chrono: "vivant"` — l'honnêteté des Ch. 13-15 inscrite dans le rapport. `guide` : raide → implicite, n_corps → barneshut, etat_quantique_grand → mps. Les miroirs vérifient que le rapport suit ses curseurs : θ = π/4 → `S = ln 2` et `λ = (0.5, 0.5)` ; θ = 0 → `S = 0` ; n = 20 → `z = 2.5` (RK4 stable) ; λ = 100 → `z = 10.0`.

**Théorie** : le rapport assemble des briques déjà écrites (leçons 1-5) sans en recalculer aucune ; les valeurs ancrées sont des RÉSULTATS, aucun temps ni `getsizeof` n'y figure ; les booléens `temps_ancres False` / statuts `exact` / `vivant` sont la déclaration d'honnêteté du prototype.

**Consigne** : recopiez les briques des leçons 1-5 (`parcours`, `domaines`, `comptes`, `chapitres_du_domaine`, `classement`, `integrite`, `etat_plus`, `appliquer_zz`, `rho_a`, `eigenvalues_rho`, `entropie_tebd`, `facteur`, `stable`, `integrer`, `cout`, `erreur`, `somme_naive`, `somme_neumaier`, `z_limite`, `pas_min`, `cout_stable`, `guide`, `choisir`) et implémentez `rapport(n=10, lam=50, theta=0.4)` rendant le dict à 5 clés : `bilan`, `tebd`, `raide`, `audit`, `guide`.

**Départ** (`ch16_defi_depart.py`) : briques recopiées L1-L5 + squelette `rapport`, zone de tests locale.

**Grille de validation exacte** (8 tests)
| Test | Critère |
|---|---|
| structure | 5 clés exactes `{bilan, tebd, raide, audit, guide}` et sous-clés fixées : `bilan {chapitres, domaines, complet}` ; `tebd {entropie, lambda_max, lambda_min}` ; `raide {z, facteur_explicite, facteur_rk4, facteur_implicite, stable_explicite, stable_rk4, stable_implicite, y_explicite, y_rk4, y_implicite}` ; `audit {somme_naive, somme_neumaier, temps_ancres, statut_ops, statut_chrono}` ; `guide {raide, n_corps, etat_quantique_grand}` |
| bilan | `{"chapitres": 15, "domaines": 7, "complet": True}` |
| TEBD | `S = 0.4255547592869223` (1e-12), `λ_max = 0.8483533546735826`, `λ_min = 0.1516466453264173` (1e-15) |
| raide (z = 5) | `z == 5.0`, facteurs `−4.0 / 13.708333333333336 / 0.16666666666666666`, stables `False / False / True`, `y = 1048576.0 / 234340073814.263 / 1.6538171687920194e−08` |
| audit | `somme_naive == 0.0`, `somme_neumaier == 1.0`, `temps_ancres is False`, `statut_ops == "exact"`, `statut_chrono == "vivant"` |
| guide | `{raide: implicite, n_corps: barneshut, etat_quantique_grand: mps}` |
| miroir θ | θ = π/4 → `S = 0.6931471805599453`, `λ = (0.5, 0.5)` ; θ = 0 → `S == 0.0`, `λ = (1.0, 0.0)` |
| miroirs n = 20 et λ = 100 | n = 20 → `z == 2.5`, `f_exp == −1.5`, `f_rk4 = 0.6484375000000002`, `stable_rk4 is True`, `y = 3325.256730079651 / 0.00017272788472660205 / 1.3141323697825341e−11` ; λ = 100 → `z == 10.0`, `y_rk4 = 4.3544157269018615e+24` (1e+12) |

**Console de succès** : « Chapitre 16 validé 🎉 — le capstone est livré : bilan (15 chapitres, 7 domaines, complet), TEBD (S(0.4) = 0.4255547592869223, λ = 0.8483533546735826 / 0.1516466453264173), EDO raide (z = 5 : facteurs −4.0 / 13.708333333333336 / 0.16666666666666666, seule l'implicite stable), audit (somme naïve 0.0 contre Neumaier 1.0, aucun temps ancré) et boussole (raide → implicite, n_corps → barneshut, état quantique grand → mps). Le prototype compte désormais 16 chapitres et 598 tests. »

**Console d'échec (défi)** : « un rapport qui CODerait en dur ses verdicts ne prouverait rien : chaque famille doit être RECALCULÉE par vos briques (le parcours et l'intégrité, la porte ZZ et les valeurs propres, les facteurs et les suites, les deux sommes) — le harnais rejoue les miroirs θ, n, λ. »

**Indices** :
1. « `dt = 1.0 / n` puis `z = lam * dt` — même ordre de calcul que `integrer` ; réutilisez `facteur`, `stable`, `integrer`. »
2. « `tebd` : `appliquer_zz` à `etat_plus()` avec `theta`, `rho_a`, `l1, l2 = eigenvalues_rho(rho)`, `s = entropie_tebd(theta)`. »
3. « `audit` : `somme_naive([1e16, 1.0, -1e16])` et `somme_neumaier(...)` ; `temps_ancres = False`, `statut_ops = "exact"`, `statut_chrono = "vivant"` ; `guide` : `choisir("raide")["methode"]`, etc. »

## 3. Labo « Banc d'essai des EDO raides » (`labo_type: "banc-essai"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-15 : jamais le code de l'apprenant). Worker inchangé. **ÉVÉNEMENTIEL** (recalcul aux curseurs et préréglages, AUCUNE boucle rAF). État persisté : `etat.labo16 = { lam: 50, n: 20 }`. Déblocage : dès la **leçon 3** (`estDeverrouillee("l3")`).

**Noyau unique (JS, référence — original, conventions des leçons)** (entre marqueurs `/* === NOYAU LABO 16 — debut === */` et `/* === NOYAU LABO 16 — fin === */`, extrait verbatim par le pont) :
- `facteurLab16(methode, z)` : `"explicite"` → `1.0 - z` ; `"rk4"` → `z2 = z*z`, `1.0 - z + z2/2.0 - z2*z/6.0 + z2*z2/24.0` ; `"implicite"` → `1.0 / (1.0 + z)` ; sinon `NaN`.
- `stableLab16(methode, z)` : `Math.abs(facteurLab16(methode, z)) <= 1.0` (bord inclus).
- `serieLab16(lam, n, methode)` : `dt = 1.0 / n`, `z = lam * dt`, `f = facteurLab16(methode, z)`, `ys = [1.0]`, puis `n` multiplications successives `y *= f`.
- **PERMISES libm** : `Math.abs` ×1 UNIQUEMENT — AUCUNE fonction transcendante (`Math.exp`, `Math.log`, `Math.sqrt`, `Math.pow`, etc. INTERDITES dans le noyau). La valeur exacte `e^(−λ)` affichée par le rendu est calculée par `Math.exp` **HORS du noyau** (décorative, jamais comparée au bit). Zéro hasard, zéro graine.

**Ancres du noyau** (revérifiées au bit par le pont sur les 5 scénarios) : `(50, 20)` z = 2.5 → f = −1.5 / 0.6484375000000002 / 0.2857142857142857, y_fin = 3325.256730079651 / 0.00017272788472660205 / 1.3141323697825341e−11 ; `(50, 10)` z = 5.0 → −4.0 / 13.708333333333336 / 0.16666666666666666, y_fin = 1048576.0 / 234340073814.263 / 1.6538171687920194e−08 ; `(100, 20)` z = 5.0 → 1099511627776.0 / 5.491527019527422e+22 / 2.735111227791251e−16 ; `(5, 20)` z = 0.25 → 0.0031712119389339932 / 0.006739298640071324 / 0.011529215046068483 ; `(15, 12)` z = 1.25 → 5.960464477539063e−08 / 7.134589835748491e−07 / 5.94031920635491e−05. Bords : z = 2.0 explicite −1.0 stable pile, z = 2.0001 instable, RK4 stable à `Z_RK4` (0.9999999999999996) et instable à 2.8 (1.0223999999999998).

**Rendu (canvas 640×430)** : fond sombre ; graphe `|y_k|` en échelle **log₁₀** pour les trois méthodes (explicite #ff8a5b, RK4 #8fd0ff, implicite #46c07c), axes + grille exponentielle, seuil `|y| = 1` en pointillé `#8fa3bf`, point final par courbe, légende ; panneau droit : `y' = −λy`, λ, n, dt, z, `R(z)`, verdict `stable : OUI/NON` et `y_fin` (toExponential) par méthode, `e^(−λ)` exact affiché (hors noyau), mention « facteurs & compteurs EXACTS / aucun temps ancré » ; console pédagogique : ligne d'en-tête + une ligne par méthode (R, stable/INSTABLE, y_fin) + verdict explicité (explicite tient/explose, RK4 tient/explose, implicite tient toujours).

**Contrôles (inspecteur — `#inspecteur-16`)** : curseur `lab16-lam` ∈ [5, 100] pas 1 (défaut 50), curseur `lab16-n` ∈ [8, 40] pas 1 (défaut 20 ; le label affiche `z = λ/n` à 3 décimales), 4 préréglages `data-lab16-preset` : `50,20` / `50,10` / `100,20` / `5,20`, note `.labo-note` (« y' = −λy, y₀ = 1, dt = 1/n, z = λ·dt : facteurs R(z) … Échelle log₁₀ de |y_k| ; le seuil |y| = 1 est tracé en pointillé ; les facteurs et compteurs sont EXACTS, aucun temps n'est ancré »). Changement de curseur/préréglage : labels mis à jour, état sauvé, rendu immédiat (événementiel).

⚠️ Cas extrêmes couverts : `z ≤ 2` (les trois stables, y → 0) ; `2 < z < Z_RK4` (RK4 et implicite stables, explicite explose en alternance de signe) ; `z > Z_RK4` (seule l'implicite reste stable) ; `n = 8..40` (longueur des séries variable) ; `λ = 5..100` ; valeurs nulles de `y_k` ignorées dans le graphe log (pas de log de 0).

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 16, titre: "Capstone et bilan", json: "../content/lecons_ch16.json", labo: "banc-essai" }` après la rangée 15.
- SOURCES : ajout de 9 ids (`r.wiki-raide-fr`, `r.wiki-stabilite-num`, `r.wiki-analyse-num`, `r.wiki-svd`, `r.wiki-entropie-intric`, `r.wiki-kahan`, `r.wiki-virgule-flottante`, `r.wiki-arrondi`, `r.py-math`) — registre 95 → 104 ids ; les autres sources du chapitre réutilisent des ids existants (`r.wiki-stiff`, `r.wiki-rk4`, `r.scipy-ivp`, `r.wiki-intrication`, `r.arxiv-vidal`, `r.arxiv-schollwock`, `r.wiki-mps`, `r.orus`, `r.tenpy`, `r.py-float`, `r.scilectures`, `r.compphysics`, `r.plos-wilson`, `r.wiki-cn`, `r.wiki-barneshut`).
- État : `etat.labo16 = { lam: 50, n: 20 }` (défaut dans `chargerEtat`) ; aucun temps persisté.
- `majModesLabo()` à 16 voix : `lab16 = (type === "banc-essai")` ; un seul `#inspecteur-N` visible ; `#inspecteur-16` lié à `estDeverrouillee("l3")` ; message de déblocage « dès la leçon 3 ».
- `dessiner()` : dispatch `banc-essai` → `dessinerLab16()` (écran de déblocage si non déverrouillé, sinon rendu).
- `initLabo16()` : greffe curseurs `lab16-lam` / `lab16-n`, préréglages `data-lab16-preset`, restauration depuis `etat.labo16`, `sauver()` + `renduLab16()` à chaque changement ; appelé dans `init()`.
- **Noyau labo 16 dans app.js** : entre marqueurs `/* === NOYAU LABO 16 — debut === */` / `/* === NOYAU LABO 16 — fin === */` (facteurLab16, stableLab16, serieLab16) — à côté des marqueurs LABO 12/13/14/15, les noyaux précédents INTACTS.
- `index.html` : `#inspecteur-16` après `#inspecteur-15` ; **anomalies préexistantes corrigées au passage** : `init()` n'appelait pas `initLabo15()` (corrigé) ; `#inspecteur-15` était imbriqué dans `#inspecteur-14` (désimbriqué, les curseurs `lab14-n`/`lab14-chi` appartiennent désormais à `#inspecteur-14`) ; doublon potentiel de label `noyau` vérifié (singulier dans l'état livré) ; pied de page « Étape 19 : 16 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-16` (marge/label/curseurs/boutons `#labo-affichages`).

## 5. Critères d'acceptation Étape 19 (code)

1. Le chapitre 16 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 15 ; son labo se débloque dès la leçon 3.
2. Les 5 leçons jouables : départs, sandbox, ancres DÉTERMINISTES (leçon 1 : parcours 15 entrées, domaines 7, comptes 4/3/1/3/1/2/1, chapitres par domaine, classement, intégrité True/False sur 4 copies fautives ; leçon 2 : |+⟩|+⟩, porte ZZ identité à θ = 0 et ancres à θ = 0.4, rho_A 0.5/0.5/0.3483533546735827/0.0, valeurs propres (0.8483533546735826, 0.1516466453264173), S(0) = 0, S(0.4) = 0.4255547592869223, S(π/4) = ln 2, symétrie et monotonie ; leçon 3 : R(z = 5) = −4.0 / 13.708333333333336 / 0.16666666666666666, R aux pas moyens, stable bord inclus (z = 2.0 vrai, 2.0001 faux, RK4 jusqu'à Z_RK4, 2.8 faux), y = 1048576.0 / 234340073814.263 / 1.6538171687920194e−08, coûts n/4n/2n, erreurs 0.005761384499085467 / 2.6728472295035714e−05 / 0.010603582916747139 ; leçon 4 : ratios 1.9699300704133687 / 16.337131764800457 / 2.028282301343999, ordres 0.9781444170631268 / 4.030082813259511 / 1.0202584641780166, autres pas, somme naïve 0.0/0.0/0.9999999999999999/1.0, Neumaier 1.0/2.0/1.0/1.0 == fsum, cohérence 2^ordre == ratio ; leçon 5 : z_limite 2.0/Z_RK4/None, pas_min 25/18/1, 100/72/1, 3/2/1, 1/1/1, 1/1/1, cout_stable 25/72/2, 100/288/2, 3/8/2, guide 6 entrées, choisir copie sûre + KeyError), messages pédagogiques conditionnels (« STABLE », « ENTROPIE »).
3. Mini-défi « Le rapport final du capstone » : `rapport(n=10, lam=50, theta=0.4)` → 5 familles (structure exacte, bilan 15/7/True, TEBD S = 0.4255547592869223 et λ = 0.8483533546735826 / 0.1516466453264173, raide z = 5.0 facteurs/stables/suites, audit 0.0/1.0/False/exact/vivant, guide trois méthodes) ; miroirs θ = π/4 → ln 2 et (0.5, 0.5), θ = 0 → S = 0 et (1.0, 0.0), n = 20 → z = 2.5, λ = 100 → z = 10.0.
4. Laboratoire « Banc d'essai des EDO raides » : événementiel, curseurs λ ∈ [5, 100] et n ∈ [8, 40], 4 préréglages, graphe log₁₀ |y_k| + seuil |y| = 1, facteurs/stabilités/y_fin, débloqué dès la leçon 3 ; les labos Ch. 1-15 restent intacts et récupérables (et `initLabo15()` est désormais bien appelé ; inspecteurs 14/15 désimbriqués).
5. `python3 tools/selftest_ch16.py` : 38/38 tests verts avec les références + 2 contrôles négatifs probants (« STABLE » sur la leçon 3 — `stable` en `< 1.0` au lieu de `<= 1.0` : à z = 2.0 l'explicite vaut −1.0 et est déclaré instable, 1 échec ; « ENTROPIE » sur la leçon 2 — entropie en `log10` au lieu de `ln`, 2 échecs).
6. Pont Python↔JS du labo (`tools/pont_labo16.py`, exit 0) : noyau extrait verbatim de app.js par les marqueurs NOYAU LABO 16 ; PERMISES = `Math.abs` ×1 UNIQUEMENT (zéro transcendante — `Math.exp` HORS noyau) ; 5 scénarios `(50,20)`, `(50,10)`, `(100,20)`, `(5,20)`, `(15,12)` : z, f, stable et TOUTES les séries y_k bit-identiques Python↔JS ; 9 bords z = 0, 0.5, 2.0, 2.0001, 2.5, Z_RK4, 2.8, 5.0, 10.0 : f et stable bit-identiques ; ancres revérifiées au bit.
7. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 16 (9 nouveaux ids vérifiés HTTP 200 le 2026-12-19, titres conformes ; 404 notés : `Entropie_d%27intrication`, `M%C3%A9thode_d%27Euler_implicite`, `M%C3%A9thode_de_Kahan`, `Somme_compens%C3%A9e`, `Ordre_d%27une_m%C3%A9thode_num%C3%A9rique`).
8. Honnêteté des mesures : AUCUN temps ni `getsizeof` absolu ancré ; les ancres sont des résultats bit-exacts, des entier comptés, des booléens — le rapport du capstone porte lui-même `temps_ancres: False`, `statut_ops: "exact"`, `statut_chrono: "vivant"`.
9. Total du prototype après Étape 19 : **598 tests unitaires** (560 + 38 du Ch. 16) + **31 contrôles négatifs probants** (29 + 2) — FIN DU PROTOTYPE (16 chapitres).
