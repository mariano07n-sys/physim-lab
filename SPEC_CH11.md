# SPEC_CH11.md — Spécification fonctionnelle et pédagogique : Chapitre 11 « Circuits quantiques »

> **Statut** : spécification Étape 14 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH07.md` (réemploi du harnais `_chk`/`_msg`, ancres à la leçon n = 1 + oracles), `SPEC_CH09.md` §5 et `SPEC_CH10.md` §3 (laboratoires JS en complexes manuels). Ce fichier décrit le **delta** du Chapitre 11 — premier chapitre du calcul quantique DISCRET : plus de temps continu ni de grille, un état est un vecteur de dimension 2ⁿ, une porte est une matrice unitaire, un circuit est une SÉQUENCE de portes posées sur des fils. Adossé au Ch. 8 (amplitudes complexes, règle de Born, kets) et au Ch. 10 (l'état quantique qu'on savait FAIRE ÉVOLUER ; ici on le COMMANDE).
> **Convention figée du chapitre** : 2 qubits, index i = 2a + b (a = qubit 0 = bit FORT, b = qubit 1 = bit faible) ; constante centrale **s = √0.5 = 0.7071067811865476** calculée par RACINE CARRÉE (`np.sqrt(0.5)` / `Math.sqrt(0.5)`) — PAS par 1/√2 : `1/np.sqrt(2) = 0.7071067811865475`, un ULP d'écart (1/√2 ≠ √(1/2) en float64 : piège mesuré, convention unique imposée aux références ET au noyau du labo). sqrt est exactement arrondi IEEE 754 → s est bit-identique Python↔JS, et le noyau du labo ne contient AUCUNE autre fonction transcendante (cmul et sqrt seulement) : le pont Python↔JS est BIT-EXACT sur tout le bout-en-bout.
> **Traçabilité** : `r.wiki-circuits`, `r.wiki-portes`, `r.wiki-superposition`, `r.wiki-intrication`, `r.wiki-bell`, réutilisés `r.wiki-qubit`, `r.wiki-pauli`, `r.wiki-postulats`, `r.mit-804`, `r.scilectures` — voir `INTEGRATION.md` §Chapitre 11.
> **Mission (ligne 65)** : « Ch. 11 : Circuits quantiques (portes de Pauli, Hadamard, CNOT, superposition, états de Bell / intrication). *Labo : éditeur de circuit et histogramme des probabilités de mesure.* »
> **Ancres** : toutes mesurées AVANT rédaction dans deux vérificateurs autonomes (`/tmp/opencode/verify_ch11.py` NumPy, `verify_ch11b.py` noyau MANUEL re/im miroir du JS, sortie archivée `ancres_ch11b.txt`) + `verify_defi_ch11.py` (ancres NumPy du défi, archivées `ancres_defi_ch11.txt`) + `verify_controles_ch11.py` (contrôles négatifs, archivés `ancres_controles_ch11.txt`).

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Numéro / titre | Ch. 11 — Circuits quantiques |
| Fichier contenu | `content/lecons_ch11.json` |
| Leçons | 5 (l1..l5) + 1 mini-défi |
| Tests | **38** (6/leçon × 5 + 8/défi) |
| Contrôles négatifs | **2** probants (« RACINE » leçon 2, « IMAGINAIRE » leçon 3) |
| Labo | « Circuit quantique en direct » (`labo_type: "circuit"`, JS pur, PAS de boucle rAF : redessin événementiel) |
| Déblocage | débloqué par le mini-défi du Ch. 10 ; son propre défi débloque le Ch. 12 |
| `progression_total` | 6 ; `temps_execution_max_s` : 2 |
| Suivant | Ch. 12 « Méthodes de Monte Carlo et systèmes à plusieurs corps » (mission ligne 66) |

## 2. Leçons

### Leçon 1 — « Le qubit : un vecteur de norme 1 »

**Théorie (~190 mots)** : un qubit est un vecteur COMPLEXE de norme 1 : α|0⟩ + β|1⟩ avec |0⟩ = (1, 0), |1⟩ = (0, 1), et ‖ψ‖ = √(|α|² + |β|²) = 1 — c'est le « il y a UNE information quelque part » du quantique. La normalisation se fait par DIVISION par la norme : (3, 4) a une norme 5.0 (Pythagore 3-4-5 au bit), divisé par 5.0 → (0.6, 0.8), norme 1.0 PILE — PRÉCISION MESURÉE : la division COMPLEXE de NumPy rend (0.6000000000000001, 0.8) (un ulp au-dessus de 0.6, algorithme de Smith), la division réelle rend (0.6, 0.8) exact ; dans les DEUX cas la norme finale vaut 1.0 pile (0.36 + 0.6400000000000001 = 1.0000000000000002 → sqrt = 1.0, et 0.3600000000000001 + 0.6400000000000001 = 1.0000000000000002 pareil) — le harnais compare donc les composantes à 1e-12 et la norme au bit. Une PORTE quantique est une matrice qui conserve la norme : U est unitaire quand ‖Uψ‖ = ‖ψ‖ pour TOUT ψ — deux vecteurs de base suffisent à la vérifier en dimension 2 (linéarité). Le jeu de Pauli : X = [[0, 1], [1, 0]] renverse le qubit (X|0⟩ = |1⟩ exactement, X@X = I au bit près : appliquer X deux fois revient à ne rien faire) ; Z = diag(1, −1) est une PHASE : Z|1⟩ = −|1⟩ (le signe change, la NORME non — Z|0⟩ = |0⟩ et ‖Zψ‖ = ‖ψ‖ toujours). Le CONTRE-EXEMPLE qui fait comprendre POURQUOI l'unitarité compte : M = [[1, 1], [1, 1]] (toutes entrées à 1) est une belle matrice carrée MAIS ‖M|0⟩‖ = 1.4142135623730951 = √2 : la norme a GROSSI — une matrice non unitaire crée ou détruit de la probabilité, elle ne peut pas être une porte physique. Mesuré : ‖M|0⟩‖ = ‖M|1⟩‖ = 1.4142135623730951, les DEUX bases gonflent de √2.

**Consigne** : implémentez `norme(psi)` — √(re² + im²) par composante (np.linalg.norm fait le travail) — `porte_X()` et `porte_Z()` — les matrices complexes 2×2 — et `unitaire(M)` — True si ‖M·e₀‖ et ‖M·e₁‖ valent tous deux 1.0 à 1e-12 près (test sur les DEUX vecteurs de base, PAS une seule).

**Départ** (`ch11_l1_depart.py`) : squelettes des QUATRE fonctions (docstring : la recette de la norme, les matrices en clair, la définition de l'unitarité « les DEUX bases »), zone de tests locale (normes de |0⟩/|1⟩, la normalisation 3-4-5, X et Z sur les bases, le contre-exemple M).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| normes de base | `norme([1, 0])` == 1.0 et `norme([0, 1])` == 1.0 EXACTEMENT (== au bit sur les deux) — les états de base sont déjà normalisés |
| la normalisation 3-4-5 | `norme(np.array([3.0, 4.0]))` == 5.0 exact à 1e-12 ET le vecteur (3, 4)/5.0 a pour composantes (0.6, 0.8) à 1e-12 près (PRÉCISION MESURÉE : la division COMPLEXE de NumPy rend 0.6000000000000001 — un ulp, algorithme de Smith — la division réelle rend 0.6 exact, d'où la tolérance) ET sa norme == 1.0 PILE dans les DEUX cas (0.36 + 0.6400000000000001 = 1.0000000000000002 → sqrt = 1.0) — diviser par la norme normalise |
| X renverse | `porte_X() @ [1, 0]` == [0, 1] AU BIT (array_equal) ET `porte_X() @ porte_X()` == I AU BIT (array_equal) ET X|1⟩ == |0⟩ au bit — le renversement et son aller-retour |
| Z est une phase | `porte_Z() @ [0, 1]` == [0, −1] AU BIT (la composante −1.0 exacte : le SIGNE) ET Z@Z == I au bit ET Z|0⟩ == |0⟩ au bit ET norme(Z|1⟩) == 1.0 — la phase ne touche que le signe |
| le contre-exemple | sur M = [[1, 1], [1, 1]] (harnais) : ‖M|0⟩‖ == 1.4142135623730951 à 1e-12 (√2) ET `unitaire(M)` == False — une belle matrice carrée n'est pas une porte (le message cite « la norme a grossi ») |
| unitaire(True) | `unitaire(np.eye(2))` == True, `unitaire(porte_X())` == True, `unitaire(porte_Z())` == True ET un 4ᵉ cas : U = [[0.6, 0.8], [0.8, −0.6]] (harnais) → True (les colonnes ont norme 1.0 exacte : 0.36 + 0.64 = 1.0) — les portes réelles passent le filtre |

**Indices** (après 2/4/6 échecs) :
1. « norme(psi) : np.sqrt(psi[0].real ** 2 + psi[0].imag ** 2 + psi[1].real ** 2 + psi[1].imag ** 2), ou np.linalg.norm(psi) qui fait la même chose — PAS np.abs(psi) seul (module d'un scalaire, pas d'un vecteur). »
2. « porte_X() : np.array([[0, 1], [1, 0]], dtype=complex) — X = [[0, 1], [1, 0]], PAS l'identité : si X|0⟩ te rend |0⟩, ta matrice est à l'envers. porte_Z() : np.array([[1, 0], [0, -1]], dtype=complex). »
3. « unitaire(M) : teste les DEUX bases : np.linalg.norm(M @ e0) ≈ 1 ET np.linalg.norm(M @ e1) ≈ 1 à 1e-12 — une seule colonne suffit à tricher (M = [[1, 0], [1, 0]] écrase e1 mais préserve e0). »

### Leçon 2 — « La Hadamard : fabriquer la superposition »

**Théorie (~195 mots)** : la porte la plus célèbre du quantique. H = (1/√2)·[[1, 1], [1, −1]] — en NUMÉROS : H = [[s, s], [s, −s]] avec s = √0.5 = 0.7071067811865476 (convention du chapitre : racine carrée de 0.5, PAS 1/√2 par division — 1 ulp d'écart mesuré, s est alors bit-identique des deux côtés du pont). H|0⟩ = (s, s) : les DEUX amplitudes à la même valeur — c'est l'état |+⟩, la superposition ÉQUILIBRÉE ; H|1⟩ = (s, −s) = |−⟩ : même magnitudes, signe opposé. La norme reste 1.0 PILE : √(s² + s²) = √(2·0.5000000000000001) = √1.0000000000000002 = 1.0 — la racine retombe pile sur l'unité (mesuré). H est unitaire mais PAS exactement involutive au bit : H@H = diag(1.0000000000000002) — max|H@H − I| = 2.220446049250313e-16, un ulp de flottant sur la diagonale (≤ 1e-12 : l'identité tient À CETTE PRÉCISION, pas au bit près ; X et Z, eux, sont involutifs au bit exact). La conjugaison H@X@H == Z à 2.220446049250313e-16 près : la Hadamard ÉCHANGE les bases Z et X — appliquer H, puis X, puis H équivaut à Z. Et le retour : H appliqué à |−⟩ = H|1⟩ redonne |1⟩ : H|−⟩ = (0, 1.0000000000000002) au bit (1 ulp d'arrondi sur la composante). Une superposition n'est PAS « les deux à la fois » au sens classique : c'est UNE amplitude complexe par issue, et la MAGNITUDE s² = 0.5000000000000001 fixe la probabilité de chaque issue (leçon 3).

**Consigne** : implémentez `porte_H()` — np.array([[s, s], [s, −s]], dtype=complex) avec s = np.sqrt(0.5), UNE seule constante.

**Départ** (`ch11_l2_depart.py`) : `norme`, `porte_X`, `porte_Z`, `unitaire` à recopier (leçon 1), squelette d'UNE fonction (docstring : la convention s = np.sqrt(0.5) et pourquoi PAS 1/np.sqrt(2)), zone de tests locale (H|0⟩/H|1⟩ au bit, la norme pile 1.0, H@H à l'ulp près, la conjugaison HXH, le retour à |1⟩).

**Grille de validation exacte** (6 tests ; norme/porte_X/porte_Z/unitaire recopiés dans le harnais)
| Test | Critère |
|---|---|
| les deux superpositions | `porte_H() @ [1, 0]` == (s, s) AU BIT et `porte_H() @ [0, 1]` == (s, −s) AU BIT (array_equal avec s = np.sqrt(0.5)) — les deux amplitudes équilibrées exactes |
| norme pile | norme(H|0⟩) == 1.0 EXACTEMENT (== au bit ; mesuré : √(2·s²) = √1.0000000000000002 = 1.0 — la racine retombe pile) ET norme(H|1⟩) == 1.0 — la superposition reste un état |
| H@H à l'ulp | max|H@H − I| == 2.220446049250313e-16 à 1e-15 près ET ≤ 1e-12 ET **> 0** — la Hadamard n'est PAS involutive au bit exact (un ulp de flottant sur la diagonale : mesuré 1.0000000000000002) ; le message cite « à 1e-12 près, pas au bit » |
| la conjugaison HXH | max|H@X@H − Z| == 2.220446049250313e-16 à 1e-15 près ET ≤ 1e-12 — Hadamard, X, Hadamard équivaut à Z (les trois matrices se tiennent à l'ulp près) |
| le retour | `porte_H() @ (porte_H() @ [0, 1])` == (0, 1.0000000000000002) AU BIT (array_equal : composante 1.0000000000000002 exacte) — appliquer H deux fois à |1⟩ redonne |1⟩ à un ulp |
| la convention bit | `porte_H()[0, 0]` == 0.7071067811865476 EXACTEMENT (comparaison == : PAS 0.7071067811865475 — 1/np.sqrt(2) donne l'autre ulp, piège mesuré) ET `porte_H()[1, 1]` == −0.7071067811865476 — la convention racine carrée règne |

**Indices** :
1. « porte_H() : s = np.sqrt(0.5) ; return np.array([[s, s], [s, -s]], dtype=complex) — s doit être défini par RACINE CARRÉE de 0.5 ; 1/np.sqrt(2) donne 0.7071067811865475 (1 ulp d'écart) et fait rater le test de convention. »
2. « Si ta norme(H|0⟩) vaut 1.4142135623730951 (√2), tu as oublié le facteur 1/√2 dans les ENTRÉES de la matrice : chaque entrée porte le s. »
3. « H@H ne vaut pas I au bit près — c'est NORMAL : les flottants arrondissent, max|H@H − I| = 2.22e-16 ≤ 1e-12. Ton test doit tolérer 1e-12, pas exiger 0.0. »

**Contrôle négatif A** : `porte_H` SANS le facteur de la racine (H = [[1, 1], [1, −1]]) : H|0⟩ = (1, 1) au lieu de (s, s), norme(H|0⟩) = 1.4142135623730951 = √2, H@H = 2·I (max|−I| = 1.0), H@X@H = 2·Z, H|−⟩ = (0, 1.4142135623730951), convention 1.0 — **6 échecs sur 6** (mesuré) — le message d'échec porte le mot **« RACINE »**.

### Leçon 3 — « Mesurer : la règle de Born »

**Théorie (~195 mots)** : mesurer = tirer UNE issue avec la probabilité de Born : P(k) = |amp_k|² = re_k² + im_k² — la partie IMAGINAIRE pèse AUTANT que la partie réelle. Pour |+⟩ = (s, s) : P(0) = P(1) = s² = 0.5000000000000001 (somme 1.0000000000000002 — l'ulpre au-dessus de 1, mesuré). Deux portes montrent ce que la mesure NE VOIT PAS : Z|+⟩ = (s, −s) a des probabilités IDENTIQUES au bit près (le signe est une phase, invisible à la mesure directe) ; S = diag(1, i) (la phase de QUART de tour) : S|+⟩ = (s, i·s) exact, ses probabilités sont celles de |+⟩ AU BIT (la phase i est totalement invisible). ALORS comment la phase se manifeste-t-elle ? Par INTERFÉRENCE : H·Z·H|0⟩ = (0, 1.0000000000000002) au bit → P(1) = 1.0000000000000004 (l'interférence DÉPASSE 1 d'un ulp : le 0 de la première composante est la DESTRUCTION exacte de deux amplitudes opposées — H de Z|+⟩ = H(s, −s) = (s² − s², s² + s²)... au bit : 0 pile et 1.0000000000000002). La règle de Born sur un état COMPLEXE : ψ = (0.6, 0.8i) → P = (0.36, 0.6400000000000001) (0.8² : 0.6400000000000001, pas 0.64 — un ulp) dont la somme tombe PILE sur 1.0 (0.36 + 0.6400000000000001 = 1.0 exactement, tie-even mesuré) et la norme vaut 1.0. Et Y = [[0, −i], [i, 0]] : Y|0⟩ = (0, i) — amplitude IMAGINAIRE pure : P(1) = |i|² = 1.0 PILE, Y@Y = I au bit (Y est unitaire). Sans la partie imaginaire dans |amp|², tout ce monde-là s'effondre : Y|0⟩ paraîtrait avoir P(1) = 0.

**Consigne** : recopiez `norme`, `porte_X`, `porte_Z`, `porte_H` ; implémentez `probs(psi)` — np.array([|amp₀|², |amp₁|²], re² + im² par composante) — `porte_S()` — diag(1, i) — et `porte_Y()` — [[0, −i], [i, 0]].

**Départ** (`ch11_l3_depart.py`) : recopies leçons 1-2, squelettes des TROIS fonctions, zone de tests locale (P(|+⟩) aux ulps près ; les probs de Z|+⟩ et S|+⟩ inchangées ; l'interférence HZH ; Y|0⟩ ; l'état complexe (0.6, 0.8i)).

**Grille de validation exacte** (6 tests ; norme/porte_X/porte_Z/porte_H recopiés dans le harnais)
| Test | Critère |
|---|---|
| P(|+⟩) aux ulps | `probs(H|0⟩)` == (0.5000000000000001, 0.5000000000000001) AU BIT (array_equal, s² chacun) ET la somme == 1.0000000000000002 à 1e-12 (mesurée exacte) — la règle de Born sur la superposition équilibrée |
| la phase invisible (Z) | probs(Z @ |+⟩) == probs(|+⟩) AU BIT (array_equal : (s, −s) mesure comme (s, s)) — le signe ne se voit PAS à la mesure directe |
| la phase invisible (S) | `porte_S() @ |+⟩` == (s, s·i) AU BIT (composante imaginaire s exacte) ET probs(S|+⟩) == probs(|+⟩) AU BIT — la phase de quart ne se voit pas PLUS ; le message cite « invisible » |
| l'interférence | `probs(H @ Z @ H @ [1, 0])` : la première composante == 0.0 AU BIT ET P(1) == 1.0000000000000004 à 1e-12 (mesurée exacte, DÉPASSE 1 d'un ulp) — deux amplitudes opposées s'annulent PILE, l'autre double (le message cite « interférence ») |
| Y et l'imaginaire | `porte_Y() @ [1, 0]` == (0, i) AU BIT ET probs(Y|0⟩)[1] == 1.0 EXACTEMENT ET Y@Y == I AU BIT — une amplitude imaginaire pure a une probabilité RÉELLE pleine |
| l'état complexe | `probs([0.6, 0.8i])` == (0.36, 0.6400000000000001) AU BIT ET la somme == 1.0 PILE ET np.linalg.norm == 1.0 — 0.8² = 0.6400000000000001 (un ulp), 0.36 + 0.6400000000000001 = 1.0 (tie-even) |

**Indices** :
1. « probs(psi) : np.array([psi[0].real ** 2 + psi[0].imag ** 2, psi[1].real ** 2 + psi[1].imag ** 2]) — ou np.abs(psi) ** 2 : np.abs COMPLEXE est √(re² + im²), son carré est la règle de Born COMPLÈTE (np.abs(psi).real ** 2 serait faux). »
2. « porte_S() : np.array([[1, 0], [0, 1j]], dtype=complex) — la phase de quart ; porte_Y() : np.array([[0, -1j], [1j, 0]], dtype=complex) — attention aux SIGNES et au i : Y|0⟩ = i|1⟩, pas −i|1⟩. »
3. « Si P(Y|0⟩)[1] vaut 0.0, tu as calculé re² SANS la partie imaginaire : |i|² = 0² + 1² = 1. La règle de Born est re² + im², JAMAIS re² seul. »

**Contrôle négatif B** : `probs` SANS la partie imaginaire (P = re² seul) : INVISIBLE sur les scénarios réels de la leçon (P(|+⟩), Z|+⟩, HZH passent : les amplitudes y sont réelles ou de partie imaginaire nulle — HZH|0⟩ = (0, 1.0000000000000002) est réel) mais démasqué par les MIROIRS COMPLEXES : S|+⟩ → probs (0.5000000000000001, 0.0) ≠ (0.5000000000000001, 0.5000000000000001) (la phase paraît FAUSSEMENT changer les probs), Y|0⟩ → P(1) = 0.0 au lieu de 1.0, (0.6, 0.8i) → P(1) = 0.36 au lieu de 0.6400000000000001 — **3 échecs sur 6** (mesuré) — le message d'échec porte le mot **« IMAGINAIRE »**.

### Leçon 4 — « Deux qubits : le produit de Kronecker »

**Théorie (~195 mots)** : deux qubits vivent dans un espace de dimension 4 : la base |00⟩, |01⟩, |10⟩, |11⟩ indexée i = 2a + b (q0 = bit FORT) — base(0, 1) = e₁, base(1, 0) = e₂ : la convention se TESTE, c'est LE piège d'index. Le produit de Kronecker assemble : |ab⟩ = |a⟩ ⊗ |b⟩ (np.kron) et une porte sur UN fil s'étend en A ⊗ I ou I ⊗ B — H⊗I porte sur q0, I⊗H sur q1, et elles sont DIFFÉRENTES : (H⊗I)|00⟩ = (s, 0, s, 0) exact (q0 en superposition, q1 à |0⟩) contre (I⊗H)|00⟩ = (s, s, 0, 0) exact (q0 à |0⟩, q1 en superposition) — mesuré au bit, les deux vecteurs ne se ressemblent pas. Les deux Hadamard ensemble : (H⊗H)|00⟩ = (H|0⟩)⊗(H|0⟩) AU BIT (array_equal — le produit se factorise, np.kron distribue) = 0.5000000000000001 ×4 : amplitudes s² = 0.5000000000000001 sur les quatre issues (superposition uniforme), norme 1.0000000000000002 (np.linalg.norm, scaling BLAS), probs 0.2500000000000001 ×4 (= s⁴), MARGINALES P(q0=0) = P00+P01 = 0.5000000000000002, P(q1=0) = P00+P10 = 0.5000000000000002 : chaque qubit isolé mesure 50/50 — et pourtant RIEN de mystérieux : les deux qubits sont INDÉPENDANTS. La norme du produit est le produit des normes : ‖(H|0⟩)⊗(H|1⟩)‖ = 1.0000000000000002 contre 1.0·1.0 = 1.0 — écart 2.220446049250313e-16 ≤ 1e-12 (np.linalg.norm des deux côtés, scaling BLAS dnrm2 : mesuré). MARGINALES : P(q0=0) = probs[0] + probs[1] (les issues où a = 0), P(q1=0) = probs[0] + probs[2] — les DEUX sommes sont différentes, l'index décide.

**Consigne** : recopiez vos briques (leçons 1-3) ; implémentez `base(a, b)` — le vecteur de base e_{2a+b} — `kron(A, B)` — np.kron — `porte_sur(psi, g, q)` — kron(g, I) @ psi si q == 0, kron(I, g) @ psi si q == 1 — et `marginales(psi)` — [P(q0=0), P(q1=0)] = [probs[0] + probs[1], probs[0] + probs[2]].

**Départ** (`ch11_l4_depart.py`) : recopies leçons 1-3, squelettes des QUATRE fonctions (docstring : la convention d'index i = 2a + b, la définition des marginales), zone de tests locale (les quatre bases, H⊗I contre I⊗H, l'uniforme, les marginales, la norme du produit).

**Grille de validation exacte** (6 tests ; briques leçons 1-3 recopiées dans le harnais)
| Test | Critère |
|---|---|
| la convention d'index | `base(0, 0)` == e₀, `base(0, 1)` == e₁, `base(1, 0)` == e₂, `base(1, 1)` == e₃ AU BIT (array_equal ×4) — i = 2a + b, q0 bit fort ; le message cite « q0 = bit fort » |
| H sur le bon fil | `porte_sur(|00⟩, H, 0)` == (s, 0, s, 0) AU BIT ET `porte_sur(|00⟩, H, 1)` == (s, s, 0, 0) AU BIT ET les deux vecteurs != array_equal — H⊗I et I⊗H font des états DIFFÉRENTS |
| l'uniforme | `porte_sur(porte_sur(|00⟩, H, 0), H, 1)` == 0.5000000000000001 ×4 AU BIT (array_equal) ET norme == 1.0000000000000002 à 1e-12 — les quatre amplitudes égales exactes |
| les probs de l'uniforme | probs == 0.2500000000000001 ×4 AU BIT ET `marginales` == (0.5000000000000002, 0.5000000000000002) AU BIT (array_equal) — chaque qubit isolé 50/50 (le message cite « indépendants ») |
| la norme du produit | ‖kron(H|0⟩, H|1⟩)‖ == 1.0000000000000002 à 1e-12 ET |norme(kron(u, v)) − norme(u)·norme(v)| ≤ 1e-12 (mesuré 2.220446049250313e-16 : 1.0000000000000002 contre 1.0·1.0) — le produit conserve le produit des normes |
| la factorisation | kron(H @ [1, 0], H @ [1, 0]) == (H⊗H)|00⟩ AU BIT (array_equal, les DEUX côtés 0.5000000000000001 ×4) — le produit tensoriel distribue la porte |

**Indices** :
1. « base(a, b) : v = np.zeros(4, dtype=complex) ; v[2 * a + b] = 1.0 ; return v — l'index est 2a + b, PAS a + 2b : base(1, 0) = e2 (index 2), base(0, 1) = e1. »
2. « porte_sur(psi, g, q) : I2 = np.eye(2, dtype=complex) ; full = np.kron(g, I2) si q == 0 sinon np.kron(I2, g) ; return full @ psi — kron(g, I) agit sur le bit FORT (q0). »
3. « marginales(psi) : p = probs(psi) ; return [p[0] + p[1], p[0] + p[2]] — P(q0=0) regroupe les issues 00 et 01 (première PAIRE), P(q1=0) les issues 00 et 10 (indices PAIRS) : les deux sommes ne mélangent pas les mêmes cases. »

### Leçon 5 — « CNOT et l'intrication »

**Théorie (~195 mots)** : la CNOT (controlled-NOT) : SI le qubit CONTRÔLE vaut 1, ALORS le qubit cible bascule — sinon rien. CNOT(0→1) échange e₂ ↔ e₃ (|10⟩ → |11⟩, |11⟩ → |10⟩, |00⟩ et |01⟩ inchangés) ; CNOT(1→0) échange e₁ ↔ e₃ ; CNOT@CNOT = I AU BIT (les permutations sont exactes). L'ÉTAT DE BELL : H sur q0 puis CNOT(0→1) partant de |00⟩ : Φ⁺ = (s, 0, 0, s) exact, norme 1.0 PILE. Φ⁺ est INTRIQUÉE, et on le PROUVE par la CONCURRENCE : C = 2·|c00·c11 − c01·c10| — C = 1.0000000000000002 pour Φ⁺ (intrication maximale), C = 0.0 PILE pour l'état produit (H⊗I)|00⟩ = (s, 0, s, 0). LE PIÈGE DU CHAPITRE : les marginales ne disent RIEN. Φ⁺ : marginales (0.5000000000000001, 0.5000000000000001) — chaque qubit isolé mesure 50/50. Mais le produit (H⊗I)|00⟩ : marginales (0.5000000000000001, 1.0000000000000002) — q1 est DÉTERMINISTE (toujours 0). Et la superposition uniforme (H⊗H)|00⟩ : marginales (0.5000000000000002, 0.5000000000000002) — LES MÊMES que Φ⁺ (à un ulp) sans AUCUNE intrication ! Ce qui distingue : les CORRÉLATIONS P(00) + P(11) : 1.0000000000000002 pour Φ⁺ (les deux bits sont TOUJOURS d'accord) contre 0.5000000000000002 pour l'uniforme (indépendants). Ψ⁺ = X sur q1, H sur q0, CNOT : (0, s, s, 0) exact, concurrence 1.0000000000000002 — le deuxième état de Bell. Et le piège contrôle/cible : CNOT(1→0) appliqué à (H⊗I)|00⟩ = (s, 0, s, 0) NE CHANGE RIEN au bit près (le contrôle q1 vaut 0 sur les deux amplitudes non nulles) — rôles inversés, circuit inopérant.

**Consigne** : recopiez vos briques (leçons 1-4) ; implémentez `cnot01()` et `cnot10()` — les matrices de permutation 4×4 — `intrication(psi)` — 2·|c00·c11 − c01·c10| (le module complexe natif abs) — et `bell()` — cnot01() appliqué à (H⊗I)|00⟩.

**Départ** (`ch11_l5_depart.py`) : recopies leçons 1-4, squelettes des QUATRE fonctions, zone de tests locale (la table de vérité de CNOT, Φ⁺, les concurrences opposées, les marginales égales, les corrélations).

**Grille de validation exacte** (6 tests ; briques leçons 1-4 recopiées dans le harnais)
| Test | Critère |
|---|---|
| la table de vérité | cnot01() sur les QUATRE bases : e₀ → e₀, e₁ → e₁, e₂ → e₃, e₃ → e₂ AU BIT (array_equal ×4) — si le contrôle vaut 1, la cible bascule ; le message cite « contrôle » et « cible » |
| l'involution et l'autre CNOT | cnot01() @ cnot01() == I₄ AU BIT ET cnot10() : e₁ → e₃, e₃ → e₁, e₀ → e₀, e₂ → e₂ AU BIT ET cnot10() sur (H⊗I)|00⟩ == (H⊗I)|00⟩ AU BIT (rôles inversés : RIEN ne bouge, contrôle q1 = 0) |
| l'état de Bell | `bell()` == (s, 0, 0, s) AU BIT (array_equal) ET norme(bell()) == 1.0 EXACTEMENT — la recette H puis CNOT depuis |00⟩ |
| la concurrence | `intrication(bell())` == 1.0000000000000002 à 1e-12 ET intrication((H⊗I)|00⟩) == 0.0 EXACTEMENT ET intrication(Ψ⁺) == 1.0000000000000002 à 1e-12 avec Ψ⁺ = cnot01 @ porte_sur(porte_sur(|00⟩, X, 1), H, 0) == (0, s, s, 0) AU BIT — Bell/Ψ⁺ maximales, produit nul |
| le piège des marginales | marginales(bell()) == (0.5000000000000001, 0.5000000000000001) AU BIT contre marginales((H⊗I)|00⟩) == (0.5000000000000001, 1.0000000000000002) AU BIT — q1 DÉTERMINISTE pour le produit, 50/50 pour Bell (le message cite « les marginales ne disent rien ») |
| les corrélations | P(00) + P(11) de bell() == 1.0000000000000002 à 1e-12 ET P(00) + P(11) de (H⊗H)|00⟩ == 0.5000000000000002 à 1e-12 — Bell toujours d'accord, uniforme indépendant : CE qui distingue l'intrication (le message cite « corrélations ») |

**Indices** :
1. « cnot01() : np.zeros((4, 4), dtype=complex) puis C[0,0] = C[1,1] = C[2,3] = C[3,2] = 1.0 — les paires (2, 3) s'échangent ; cnot10() : C[0,0] = C[2,2] = C[1,3] = C[3,1] = 1.0. »
2. « intrication(psi) : 2.0 * abs(psi[0] * psi[3] - psi[1] * psi[2]) — le module complexe natif abs fait re² + im² pour toi ; l'ordre des termes compte : c00·c11 MOINS c01·c10. »
3. « bell() : cnot01() @ porte_sur(base(0, 0), porte_H(), 0) — H sur q0 D'ABORD, CNOT ENSUITE : si tu inverses l'ordre tu obtiens (s, 0, s, 0)… non : CNOT d'abord ne fait rien à |00⟩, puis H donne (s, 0, s, 0) — le produit, PAS Bell. »

### Mini-défi — « Le diagnostic de circuit complet »

**L'histoire** : tout le chapitre tient dans UN appel. On écrit un circuit comme une liste de chaînes — "H:0" (Hadamard sur q0), "X:1", "Z:0", "Y:0", "S:1" (S sur q1), "C:0>1" et "C:1>0" (les deux CNOT) — et le diagnostic RAPORTE TOUT : l'état final (re et im), sa norme, les quatre probabilités, les marginales, la concurrence et le VERDICT d'intrication, la preuve que le circuit est un OPÉRATEUR LÉGITIME (unitarité), la preuve qu'il est RÉVERSIBLE (le circuit inversé, portes adjointes, ramène à |00⟩), l'écart à l'état de Bell, et le nombre de portes.

**Consigne** : recopiez `norme`, `porte_X`, `porte_Z`, `porte_H`, `probs`, `porte_S`, `porte_Y`, `base`, `kron`, `porte_sur`, `marginales`, `cnot01`, `cnot10`, `intrication`, `bell` (leçons 1-5) ; implémentez `diagnostic_circuit(ops)` qui applique la séquence depuis |00⟩ et renvoie le dictionnaire de DIX clés :

```python
resultat = {
    "etat":        …,  # le vecteur complexe (4,) après le circuit
    "norme":       …,  # np.linalg.norm(etat)
    "probs":       …,  # les quatre |amp|² (règle de Born)
    "marginales":  …,  # [P(q0=0), P(q1=0)]
    "concurrence": …,  # 2·|c00·c11 − c01·c10|
    "intriquee":   …,  # True si concurrence > 1e-12, False sinon (bool)
    "unitaire":    …,  # True si max|UU† − I| ≤ 1e-12 (bool), U construit PAR COLONNES
    "retour":      …,  # max|ψ_retour − |00⟩| : circuit inversé + portes adjointes (S† = diag(1, −i))
    "ecart_bell":  …,  # max|ψ − Φ⁺| (module complexe par composante)
    "nb_portes":   …,  # len(ops)
}
```

**Théorie (~185 mots)** : les dix cases racontent UNE séquence et ses miroirs. Scénario par défaut ["H:0", "C:0>1"] : etat = (s, 0, 0, s) au bit (Bell Φ⁺ exacte), norme = 1.0 PILE, probs = (0.5000000000000001, 0, 0, 0.5000000000000001) au bit, marginales = (0.5000000000000001, 0.5000000000000001) au bit, concurrence = 1.0000000000000002, intriquee = True, ecart_bell = 0.0 EXACTEMENT (c'est LUI, mesuré), nb_portes = 2. L'UNITARITÉ se prouve PAR COLONNES : U = [U e₀ | U e₁ | U e₂ | U e₃] (appliquer le circuit à chaque vecteur de base), puis max|UU† − I| = 2.220446049250313e-16 ≤ 1e-12 (mesuré — tout circuit de portes unitaires est unitaire, la construction le confirme) ; le RETOUR se prouve en inversant : parcours DÉCROISSANT de la séquence, S devient S† = diag(1, −i) (les autres — X, Z, H, Y, CNOT — sont auto-adjointes), appliqué DEPUIS l'état final : max|ψ_retour − e₀| = 2.220446049250313e-16 ≤ 1e-12 (mesuré). Les MIROIRS (tous mesurés au bit, NumPy == noyau manuel) : ["H:0"] → (s, 0, s, 0), concurrence 0.0 PILE, intriquee False, ecart_bell = 0.7071067811865476 (= s : la distance à Bell est exactement une amplitude) ; ["H:0", "C:1>0"] → MÊME état que ["H:0"] (le CNOT à rôles inversés est INOPÉRANT : contrôle q1 = 0) ; ["H:0", "X:1"] → (0, s, 0, s), marginales (0.5000000000000001, 0.0) : q1 DÉTERMINISTE ; ["H:0", "S:0", "H:0"] → etat (0.5000000000000001, 0) et (0.5000000000000001, −0.5000000000000001) en imaginaire, probs (0.5000000000000002, 0, 0.5000000000000002, 0), norme 1.0000000000000002, intriquee False (l'interférence sans intrication) ; [] → probs (1.0, 0, 0, 0) au bit, marginales (1.0, 1.0) au bit, unitaire True (max 0.0), retour 0.0, ecart_bell = s, nb_portes 0 ; ["X:0", "H:1", "S:1", "C:0>1"] → etat re (0, 0, 0, s), im (0, 0, s, 0) au bit (la paire q1 vit aux indices 2-3 puisque q0 = 1, puis le CNOT échange 2↔3 : i·s en e₂, s en e₃), probs (0, 0, 0.5000000000000001, 0.5000000000000001) au bit, marginales (0.0, 0.5000000000000001) au bit (q0 DÉTERMINISTE à 0 !), concurrence 0.0, ecart_bell = s ; ["X:1", "H:0", "C:0>1"] → Ψ⁺ = (0, s, s, 0) au bit, concurrence 1.0000000000000002, ecart_bell = s.

**Grille de validation exacte** (8 tests ; ORACLE indépendant : le harnais recalcule les dix valeurs via ses PROPRESES recopies des leçons 1-5)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 10 clés {"etat", "norme", "probs", "marginales", "concurrence", "intriquee", "unitaire", "retour", "ecart_bell", "nb_portes"}, toutes non None ; intriquee et unitaire de type bool ; nb_portes == len(ops) |
| défaut = Bell | d["etat"] == (s, 0, 0, s) AU BIT (array_equal re ET im), d["norme"] == 1.0 à 1e-12, d["probs"] == (0.5000000000000001, 0, 0, 0.5000000000000001) AU BIT, d["marginales"] == (0.5000000000000001, 0.5000000000000001) AU BIT, d["concurrence"] == 1.0000000000000002 à 1e-12, d["intriquee"] == True, d["ecart_bell"] == 0.0 EXACTEMENT, d["nb_portes"] == 2 |
| l'unitarité | d["unitaire"] == True pour ["H:0", "C:0>1"] ET pour ["X:0", "H:1", "S:1", "C:0>1"] ET l'oracle du harnais (U par colonnes, ses propres recopies) rend max|UU† − I| ≤ 1e-12 (mesuré 2.220446049250313e-16) sur les DEUX — tout circuit de portes unitaires est unitaire |
| le retour | d["retour"] ≤ 1e-12 pour ["H:0", "C:0>1"] ET pour ["X:0", "H:1", "S:1", "C:0>1"] (mesuré 2.220446049250313e-16 des deux côtés) ET le miroir [] rend d["retour"] == 0.0 — le circuit inversé ramène à |00⟩, S† compris |
| miroir H seul | diagnostic_circuit(["H:0"]) : etat == (s, 0, s, 0) AU BIT, concurrence == 0.0 EXACTEMENT, intriquee == False, ecart_bell == 0.7071067811865476 à 1e-12, nb_portes == 1 — la distance à Bell vaut exactement une amplitude |
| miroirs inopérant et produit | ["H:0", "C:1>0"] : etat == AU BIT le même vecteur que ["H:0"] (array_equal), concurrence 0.0, intriquee False, nb_portes 2 — le CNOT inversé ne fait RIEN ; ["H:0", "X:1"] : etat == (0, s, 0, s) AU BIT, marginales == (0.5000000000000001, 0.0) AU BIT (q1 DÉTERMINISTE), concurrence 0.0, intriquee False |
| miroirs interférence et vide | ["H:0", "S:0", "H:0"] : probs == (0.5000000000000002, 0, 0.5000000000000002, 0) à 1e-12 ET norme == 1.0000000000000002 à 1e-12 ET intriquee == False ; [] : probs == (1.0, 0, 0, 0) AU BIT, marginales == (1.0, 1.0) AU BIT, unitaire == True, ecart_bell == 0.7071067811865476 à 1e-12, nb_portes == 0 |
| miroirs long et Ψ⁺ | ["X:0", "H:1", "S:1", "C:0>1"] : etat re == (0, 0, 0, s) AU BIT ET im == (0, 0, s, 0) AU BIT, marginales == (0.0, 0.5000000000000001) AU BIT, concurrence == 0.0, intriquee == False ; ["X:1", "H:0", "C:0>1"] : etat == (0, s, s, 0) AU BIT, concurrence == 1.0000000000000002 à 1e-12, intriquee == True, ecart_bell == 0.7071067811865476 à 1e-12 |

**Console de succès** : « Chapitre 11 validé 🎉 — le diagnostic de circuit est complet : H puis CNOT sur |00⟩ produit Φ⁺ = (s, 0, 0, s), intriquée au maximum (concurrence 1.0000000000000002, écart à Bell 0.0), le circuit est unitaire (2.22e-16) et RÉVERSIBLE (retour à |00⟩ à 2.22e-16). Les miroirs ont tranché : les marginales 50/50 de Φ⁺ ne la distinguent PAS de la superposition uniforme — ce sont les corrélations P(00)+P(11) = 1.0000000000000002 contre 0.5000000000000002 — et le CNOT à rôles inversés (C:1>0) sur H|0⟩⊗|0⟩ n'a rien fait (contrôle q1 = 0). Prochaine étape : le Ch. 12 — Méthodes de Monte Carlo et systèmes à plusieurs corps. »

**Console d'échec (défi)** : « marginales 50/50 ne prouvent PAS l'intrication : la superposition uniforme (H⊗H)|00⟩ a les mêmes marginales que Φ⁺ (0.5000000000000002 contre 0.5000000000000001) avec une concurrence de 0.0 — le verdict se lit dans la CONCURRENCE (2|c00·c11 − c01·c10|) et dans les corrélations P(00)+P(11) — le message porte le mot MARGINALES. » ; « le CNOT à rôles inversés est inopérant sur (H⊗I)|00⟩ : le contrôle q1 vaut 0 sur les deux amplitudes non nulles — C:1>0 échange e1 ↔ e3, et (s, 0, s, 0) n'a rien sur e1 ni e3 : rôles contrôle/cible = premier chiffre avant le > = le CONTRÔLE — le message porte le mot CONTROLE. »

**Indices** :
1. « Recopie tes briques : norme + portes (l1-l3), base + porte_sur + marginales (l4), cnot01/cnot10 + intrication + bell (l5) — diagnostic_circuit ne réinvente RIEN : pars de base(0, 0), applique chaque op dans l'ORDRE de la liste. »
2. « L'unitarité par COLONNES : cols = [applique(ops, e) for e in les quatre vecteurs de base] ; U = np.array(cols).T ; udu = U @ U.conj().T ; max(np.abs(udu − np.eye(4))) ≤ 1e-12. »
3. « Le retour : parcours REVERSED(ops) ; S devient "Sd:" (S† = diag(1, −i)), les autres inchangés (X, Z, H, Y, CNOT auto-adjointes) ; applique ce circuit inversé DEPUIS l'état final, compare à base(0, 0). »

## 3. Labo « Circuit quantique en direct » (`labo_type: "circuit"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-10 : jamais le code de l'apprenant). Débloqué à la **leçon 5** (`estDeverrouillee("l5")`). Worker inchangé (aucune branche Python nouvelle — tout le contenu du chapitre reste NumPy complexe pur). **PAS de boucle rAF** : le labo redessine SUR ÉVÉNEMENT (clic de bouton, préréglage) — comme les labos Ch. 1-8 ; rien n'est animé, pas de graine, pas de tirage.

**Contrôles (inspecteur — `#inspecteur-11`)** :
| Contrôle | Valeurs | Effet |
|---|---|---|
| boutons X / Z / H / S / Y (×2 fils) | 10 boutons `data-op` ("X:0".."Y:1") | ajoutent la porte en bout de circuit (limite 12 portes) et redessinent |
| boutons `CNOT 0→1` / `CNOT 1→0` | `data-op` "C:0>1" / "C:1>0" | ajoutent la CNOT en bout de circuit |
| bouton « Retirer la dernière porte » | `btn-lab11-pop` | retire le DERNIER op (pop) et redessine |
| bouton « Vider le circuit » | `btn-lab11-clear` | remet le circuit à [] (état |00⟩) |
| préréglages (4 boutons) | `bell` → ["H:0", "C:0>1"] ; `psi` → ["X:1", "H:0", "C:0>1"] ; `unif` → ["H:0", "H:1"] ; `prod` → ["H:0", "X:1"] | remplacent le circuit ENTIER et redessinent |

**Noyau unique (JS, référence — tout est original, mêmes conventions que les leçons)** :
- **constante s = Math.sqrt(0.5)** (= 0.7071067811865476, bit-identique au Python : sqrt exactement arrondi des deux côtés — JAMAIS 1/Math.sqrt(2) = 0.7071067811865475).
- **portes 2×2 aplaties** `[g00re, g00im, g01re, g01im, g10re, g10im, g11re, g11im]` : X = [0,0, 1,0, 1,0, 0,0] ; Z = [1,0, 0,0, 0,0, −1,0] ; H = [s,0, s,0, s,0, −s,0] ; Y = [0,0, 0,−1, 0,1, 0,0] ; S = [1,0, 0,0, 0,0, 0,1] ; Sd = [1,0, 0,0, 0,0, 0,−1] — PAS d'objets complexes natifs : tout en tableaux re/im.
- **cmul(ar, ai, br, bi)** = (ar·br − ai·bi, ar·bi + ai·br) — la multiplication complexe MANUELLE, identique des deux côtés du pont.
- **`porteLab11(re, im, g, q)`** : application par PAIRES (i, i|masque) avec masque = 1 << (1 − q) (q = 0 → bit fort) : pour chaque paire (a = amp[i], b = amp[j]) : re[i] = g00·a + g01·b, re[j] = g10·a + g11·b (et im pareil) — ordre figé t0+t1 / t2+t3, identique au miroir Python.
- **`cnotLab11(re, im, c, t)`** : (c, t) = (0, 1) → échange des composantes 2 ↔ 3 ; (c, t) = (1, 0) → échange 1 ↔ 3 (permutations exactes, zéro arithmétique flottante).
- **métriques** : probs[i] = re[i]² + im[i]² ; norme = Math.sqrt(p0+p1+p2+p3) (ordre figé) ; marginales = (p0+p1, p0+p2) ; concurrence = 2·Math.sqrt(dr² + di²) avec (dr, di) = cmul(c0, c3) − cmul(c1, c2) ; ecart_bell = max_k √((re[k]−φ[k])² + im[k]²) avec φ = (s, 0, 0, s).
- **état de l'app** : `etat.labo11 = { circuit: ["H:0", "C:0>1"] }` (défaut = Bell Φ⁺) — PERSISTÉ ; la limite 12 portes est appliquée à l'ajout (au-delà : message console « circuit plein », rien n'ajouté).

**Rendu (canvas 640×430, zone principale)** : deux FILS horizontaux (q0 en haut à y = 84, q1 en bas à y = 148, labels |0⟩/|1⟩ à gauche, traits pleins) ; les portes sont des BOÎTES 34×30 px posées sur les fils (x = 96 + k·44, k = index de porte, centrées sur le fil : l'axe horizontal = le temps, comme le schéma de l'article) — X/Z/H/S/Y en boîte rotulée, S en « S », Sd jamais posé (interne) ; CNOT : point ● plein (r = 6) sur le fil CONTRÔLE, cercle ⊕ (r = 9 avec croix) sur le fil CIBLE, ligne verticale reliant les deux ; numéro discret de pas sous la boîte. **Histogramme des probabilités** (zone y = 210..396) : 4 barres (|00⟩, |01⟩, |10⟩, |11⟩) de largeur 96 px, échelle fixée **[0, 1.05]** (hauteur = p/1.05 × 150 px, repères de grille 0.25/0.5/0.75/1.0) — DÉTERMINISTE : ce sont les PROBABILITÉS de Born, PAS un tirage ; aucune boucle d'échantillonnage, aucune graine ; la valeur p[i] est écrite au-dessus de chaque barre (toFixed(4)), le label sous la barre.

**Console pédagogique (bloc D)** : état en re/im par composante (affichage toFixed(6)), norme, marginales P(q0=0)/P(q1=0), concurrence, nb portes, et le VERDICT : concurrence > 1e-12 → « INTRIQUÉ(e) » sinon « séparable », avec la valeur ecart_bell quand ≤ s + 1e-9 (« écart à Φ⁺ : … »).

⚠️ Cas extrêmes couverts : circuit vide [] (probs (1, 0, 0, 0), marginales (1.0, 1.0), verdict « séparable »), 12 portes (circuit plein : message, les ajouts sont ignorés), C:1>0 sur circuit produit (inopérant : le rendu NE bouge pas — pédagogiquement voulu), préréglages écrasent tout (pop/clear inoffensifs), S sur q0/q1 (phase invisible : l'histogramme NE bouge PAS — c'est le message), labos Ch. 1-10 restent intacts et récupérables.

**Ancres de console mesurées (noyau manuel, scénarios figés)** : défaut ["H:0", "C:0>1"] : norme 1.0, probs (0.5000000000000001, 0, 0, 0.5000000000000001), marginales (0.5000000000000001, 0.5000000000000001), concurrence 1.0000000000000002 ; ["H:0"] : probs (0.5000000000000001, 0, 0.5000000000000001, 0), concurrence 0.0, marginales (0.5000000000000001, 1.0000000000000002) ; ["H:0", "S:0", "H:0"] : probs (0.5000000000000002, 0, 0.5000000000000002, 0), norme 1.0000000000000002 ; [] : probs (1.0, 0, 0, 0), marginales (1.0, 1.0) ; ["X:0", "H:1", "S:1", "C:0>1"] : etat re (0, 0, 0, s) im (0, 0, s, 0), marginales (0.0, 0.5000000000000001) ; ["X:1", "H:0", "C:0>1"] : Ψ⁺ (0, s, s, 0), concurrence 1.0000000000000002 ; ["H:0", "H:1"] : probs 0.2500000000000001 ×4, marginales 0.5000000000000002 ; ["H:0", "X:1"] : (0, s, 0, s), marginales (0.5000000000000001, 0.0) ; ["Z:0", "Z:1", "H:0"] : (s, 0, s, 0). Liste figée pour le pont : les DIX scénarios ci-dessus (défaut, H seul, rôles inversés, HSH, vide, long, Ψ⁺, uniforme, produit, ZZ H).

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 11, titre: "Circuits quantiques", json: "../content/lecons_ch11.json", labo: "circuit" }`.
- SOURCES : ajout de `r.wiki-circuits`, `r.wiki-portes`, `r.wiki-superposition`, `r.wiki-intrication`, `r.wiki-bell` (les cinq `r.wiki-qubit`, `r.wiki-pauli`, `r.wiki-postulats`, `r.mit-804`, `r.scilectures` déjà définis).
- État : `etat.labo11 = { circuit: ["H:0", "C:0>1"] }` (défaut dans `chargerEtat`).
- `majModesLabo()` à 11 voix : un seul `#inspecteur-N` visible ; message de déblocage « dès la leçon 5 ».
- `dessiner()` : dispatch `circuit` → `dessinerLab11()` (redessin ÉVÉNEMENTIEL : appelé à l'entrée dans le labo et à chaque clic ; PAS de rAF, PAS de relance de boucle).
- `initLabo11()` : greffe des boutons `data-op` (ajout + pop/clear + préréglages → redessin immédiat), restauration depuis `etat.labo11`.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-11` après `#inspecteur-10` (10 boutons de portes `data-op="X:0"…`, 2 boutons CNOT, `btn-lab11-pop`, `btn-lab11-clear`, 4 préréglages `data-preset="bell|psi|unif|prod"`, note `.labo-note` « Posez des portes sur les fils : l'histogramme affiche les PROBABILITÉS de mesure (règle de Born), jamais un tirage ; la concurrence > 0 trahit l'intrication ») ; pied de page « Étape 14 : 11 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-11` (marge/label/boutons ; grille de boutons `.lab11-grille`).

## 5. Critères d'acceptation Étape 14 (code)

1. Le chapitre 11 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 10.
2. Les 5 leçons jouables : départs, sandbox, ancres déterministes DEVANT NUMPY RÉEL (leçon 1 : normes 1.0 au bit, normalisation 3-4-5 → (0.6, 0.8) à 1e-12 (division complexe : 0.6000000000000001, un ulp — documenté) norme 1.0 PILE, X/Z au bit, contre-exemple ‖M|0⟩‖ = 1.4142135623730951, unitaire sur [[0.6, 0.8], [0.8, −0.6]] ; leçon 2 : H|0⟩ = (s, s) au bit, norme 1.0 PILE, max|H@H − I| = 2.220446049250313e-16 (> 0), HXH == Z à l'ulp, H|−⟩ = (0, 1.0000000000000002), convention 0.7071067811865476 ; leçon 3 : P(|+⟩) = 0.5000000000000001 aux ulps, probs Z/S inchangées au bit, HZH → P(1) = 1.0000000000000004, Y|0⟩ P(1) = 1.0 PILE, (0.6, 0.8i) → (0.36, 0.6400000000000001) somme 1.0 PILE ; leçon 4 : bases e_{2a+b} au bit, (H⊗I) ≠ (I⊗H) au bit, uniforme 0.5000000000000001 ×4 / 0.2500000000000001 ×4 / marginales 0.5000000000000002, norme produit à 2.22e-16, factorisation au bit ; leçon 5 : tables de vérité CNOT au bit, Bell (s, 0, 0, s) norme 1.0 PILE, concurrences 1.0000000000000002 / 0.0 PILE, marginales piège (0.5000000000000001, 1.0000000000000002), corrélations 1.0000000000000002 / 0.5000000000000002), messages pédagogiques conditionnels (la RACINE ratée par la norme √2, l'IMAGINAIRE raté par Y|0⟩, le PIÈGE des marginales raté par les corrélations, le CONTROLE inversé raté par le CNOT inopérant).
3. Laboratoire « Circuit quantique en direct » : éditeur à 2 fils en JS pur (noyau en complexes MANUELS re/im, cmul, s = Math.sqrt(0.5), portes par paires, CNOT par permutations), 12 portes max, boutons X/Z/H/S/Y ×2 fils + CNOT 0→1 / 1→0 + « Retirer la dernière porte » + « Vider le circuit » + 4 préréglages (Bell Φ⁺, Ψ⁺, Superposition uniforme, Produit séparable) ; canvas : boîtes posées sur les fils + CNOT ●/⊕/ligne verticale, PUIS histogramme des 4 probabilités à échelle FIXÉE [0, 1.05] — DÉTERMINISTE (probabilités de Born, PAS de tirage, PAS de graine, PAS de rAF) ; console état/norme/marginales/concurrence + verdict intriqué/séparable + nb portes ; circuit PERSISTÉ (`etat.labo11`, défaut ["H:0", "C:0>1"]) ; les labos Ch. 1-10 restent intacts et récupérables.
4. `python3 tools/selftest_ch11.py` : 38/38 tests verts avec les références + 2 contrôles négatifs probants (« RACINE » sur la LEÇON 2 — un porte_H sans le facteur 1/√2 (H = [[1,1],[1,−1]]) : 6 échecs sur 6, H@H = 2·I, ‖H|0⟩‖ = 1.4142135623730951, H|0⟩ = (1, 1) — le message d'échec porte le mot « RACINE » ; « IMAGINAIRE » sur la LEÇON 3 — une probs = re² seul : INVISIBLE sur les scénarios réels (tests 1, 2, 4 passent), démasquée par les miroirs complexes — S|+⟩ paraît changer les probs (0.5000000000000001, 0.0) contre (0.5000000000000001, 0.5000000000000001), Y|0⟩ → P(1) = 0.0, (0.6, 0.8i) → P(1) = 0.36 — 3 échecs sur 6, le message porte le mot « IMAGINAIRE »).
5. Pont Python↔JS du labo (`tools/pont_labo11.py`, exit 0, les DIX scénarios figés) : noyau en complexes MANUELS PROUVÉ bit-exact (les 10 scénarios × {etat re, etat im, probs, marginales, concurrence, norme, ecart_bell} identiques au BIT des deux côtés — aucune fonction transcendante dans le noyau : sqrt seulement, exactement arrondi) ; ancres : Bell (s, 0, 0, s) concurrence 1.0000000000000002 ; HSH probs (0.5000000000000002, 0, 0.5000000000000002, 0) norme 1.0000000000000002 ; long re (0, 0, 0, s) im (0, 0, s, 0) marginales (0.0, 0.5000000000000001) ; uniforme probs 0.2500000000000001 ×4 norme 1.0000000000000002 ; ZZ H (s, 0, s, 0).
6. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 11 (les 5 nouveaux ids HTTP 200 au 2026-11-11, titres identiques).
7. Aucune graine aléatoire dans le contenu du chapitre (probabilités = carrés des amplitudes, verdicts = seuils figés ; le labo affiche les PROBABILITÉS, pas des échantillons).
8. Total du prototype après Étape 14 : **408 tests unitaires** (370 + 38 du Ch. 11) + **21 contrôles négatifs probants** (19 + 2).
