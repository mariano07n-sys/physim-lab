# SPEC_CH14.md — Spécification fonctionnelle et pédagogique : Chapitre 14 « Simulation quantique à grande échelle »

> **Statut** : spécification Étape 17 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH07.md` (réemploi du harnais `_chk`/`_msg`, ancres à la leçon n = 1 + oracles), `SPEC_CH11.md` (labo événementiel SANS rAF, noyau JS hors du code de l'apprenant), `SPEC_CH12.md` §3-4 (noyau JS extrait verbatim au pont), `SPEC_CH13.md` (l'honnêteté des mesures : temps JAMAIS ancrés). Ce fichier décrit le **delta** du Chapitre 14 — règle des chapitres 3-11 : **AUCUNE graine** — tout est DÉTERMINISTE, et l'honnêteté des mesures est EXPLICITE et TRIPLE : ① `sys.getsizeof` est une mesure STRUCTURELLE (stable en deux passes — sonde exécutée avant rédaction) dont l'entête est CONSTANTE à toutes les tailles mais DÉPEND de l'environnement (56 octets dans le bac-à-sable Pyodide NumPy 1.26.4, 112 en CPython local) — la leçon 5 ancre la **CONSTANCE**, JAMAIS la valeur ; ② `tracemalloc` FONCTIONNE dans le sandbox (sonde) mais on n'exploite que la STRUCTURE (pic ≥ taille des données, décroissance après déréférencement) — valeurs JAMAIS ancrées ; ③ les TEMPS (`perf_counter` sur la construction CSR, `performance.now()` au labo) ne sont JAMAIS ancrés. Les ancres ancrables sont les COMPTEURS d'opérations, les entiers 2^N, les comptes de non-nuls, les ratios ARITHMÉTIQUES et les RÉSULTATS de calculs. Toutes les ancres ci-dessous ont été **calculées avant rédaction** par LE vérificateur autoritaire (`/tmp/opencode/verify_ch14.py`, exit 0 → `ancres_ch14.txt`) et les sondes du bac-à-sable (`/tmp/opencode/probe_ch14.js`, Pyodide 0.26.4, CPython 3.12.1, NumPy 1.26.4 chargé du wheel officiel — sans lui, ImportError).

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Numéro / titre | Ch. 14 — Simulation quantique à grande échelle |
| Fichier contenu | `content/lecons_ch14.json` |
| Leçons | 5 (l1..l5) + 1 mini-défi |
| Tests | **38** (6/leçon × 5 + 8/défi) |
| Contrôles négatifs | **2** probants (« EXPONENTIELLE » leçon 1, « CREUSE » leçon 3) |
| Labo | « Moniteur d'empreinte » (`labo_type: "moniteur"`, JS pur, ÉVÉNEMENTIEL sans rAF — on mesure SUR DEMANDE, à l'opposé du Ch. 13 animé) |
| Déblocage | débloqué par le mini-défi du Ch. 13 ; son propre défi débloque le Ch. 15 |
| `progression_total` | 6 ; `temps_execution_max_s` : 4 |
| Suivant | Ch. 15 « Projet de spécialisation au choix » (mission ligne 71) |

## 2. Leçons

### Leçon 1 — « Le mur exponentiel »

**Théorie (~195 mots)** : l'espace de Hilbert de N qubits a **2^N amplitudes** complexes — et une amplitude complex128 (deux float64) pèse 16 octets : l'état coûte **16·2^N octets**. Le compte est exact et brutal : N = 10 → 16384 (16 Kio), N = 20 → 16777216 (16 Mio), N = 30 → 17179869184 (16 Gio), N = 31 → 34359738368 (32 Gio). Le test d'empreinte `depasse(n, gib)` compare au seuil `gib·1073741824` (1 Gio = 2^30 = 1073741824 octets, ENTIER exact) : une machine à 16 Gio stocke N = 30 PILE — `depasse(30, 16)` est False **au bit** (16·2^30 == 16·1073741824) mais refuse N = 31 (True) ; à 8 Gio, N = 30 est déjà refusé (True) ; N = 20 (16 Mio) passe partout (False) et l'échelle complète : 1 Gio à N = 26 (`depasse(26, 1)` False pile au seuil, `depasse(27, 1)` True), 1 Tio à N = 36, 1 Pio à N = 46 (2^50 = 1125899906842624). Et le mécanisme du mur : `facteur_qubit(n) = 2^n/2^(n−1) = 2.0` EXACT — chaque qubit DOUBLa tout. C'est la croissance exponentielle appliquée à la mémoire : aucune astuce de codage ne l'aplaniit, on la CONTOURNE (matrices creuses leçon 3, réseaux de tenseurs leçon 4) — mais on la MESURE d'abord.

**Consigne** : implémentez `amplitudes(n)` — 2**n — `octets_etat(n)` — 16·2**n — `depasse(n, gib)` — octets_etat(n) > gib·1073741824 — et `facteur_qubit(n)` — amplitudes(n)/amplitudes(n−1).

**Départ** (`ch14_l1_depart.py`) : squelettes des QUATRE fonctions (docstring : la puissance 2, les 16 octets par amplitude, la comparaison au Gio, le doublement), zone de tests locale (les quatre amplitudes, les quatre octets, les quatre depasse, les facteurs et le ratio 1024.0).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| le compte amplitudes | amplitudes(10) == 1024 ET amplitudes(20) == 1048576 ET amplitudes(30) == 1073741824 ET amplitudes(40) == 1099511627776 (int, ** entière) — l'espace DOUBLE à chaque qubit (le message cite « double ») |
| le poids en octets | octets_etat(10) == 16384 ET octets_etat(20) == 16777216 ET octets_etat(30) == 17179869184 ET octets_etat(31) == 34359738368 (int, 16 octets par amplitude complex128) |
| le seuil 16 Gio | depasse(30, 16) is False ET depasse(31, 16) is True ET octets_etat(30) == 16 * 1073741824 == 17179869184 AU BIT — 16 Gio exactement (le message cite « Gio ») |
| les autres seuils | depasse(30, 8) is True ET depasse(20, 16) is False ET depasse(26, 1) is False ET depasse(27, 1) is True — 16·2^26 == 1073741824 == 1 Gio pile : N = 26 entre à peine dans le Gio (le message cite « seuil ») |
| le doublement | facteur_qubit(10) == 2.0 ET facteur_qubit(20) == 2.0 ET facteur_qubit(30) == 2.0 ET octets_etat(11)/octets_etat(10) == 2.0 ET octets_etat(21)/octets_etat(20) == 2.0 ET octets_etat(31)/octets_etat(30) == 2.0 ET amplitudes(20)/amplitudes(10) == 1024.0 — chaque qubit DOUBLE la mémoire (le message cite « double ») |
| l'échelle RAM | octets_etat(26) == 1073741824 ET octets_etat(36) == 1099511627776 ET octets_etat(46) == 1125899906842624 ET 2 ** 30 == 1073741824 ET 2 ** 40 == 1099511627776 ET 2 ** 50 == 1125899906842624 — 1 Gio à N = 26, 1 Tio à N = 36, 1 Pio à N = 46 : l'échelle que le labo affiche (le message cite « échelle ») |

**Indices** :
1. « amplitudes(n) : return 2 ** n — la puissance EST entière : 2**40 dépasse 32 bits, Python gère les grands entiers nativement. »
2. « octets_etat(n) : return 16 * 2 ** n — une amplitude complex128 = DEUX float64 = 16 octets ; 16·2**30 = 17179869184. »
3. « depasse(n, gib) : return octets_etat(n) > gib * 1073741824 — 1 Gio = 2**30 octets ; depasse(30, 16) est False AU BIT (16·2**30 == 16·1073741824), depasse(31, 16) True, depasse(26, 1) False PILE au seuil (16·2**26 == 1073741824). »

### Leçon 2 — « Le produit tensoriel : assembler l'espace »

**Théorie (~195 mots)** : la dimension d'un produit tensoriel est le PRODUIT des dimensions : dim(E ⊗ F) = dim(E)·dim(F) — l'espace de N qubits est C² ⊗ … ⊗ C² (N fois) = 2^N (leçon 1). En pratique : `np.kron`. [1, 2] ⊗ [3, −1] = [3, −1, 6, −2] — CHAQUE élément du premier facteur × TOUS ceux du second, taille 2·2 = 4. Et l'⊗ n'est PAS symétrique : kron(H2, I2) place H sur le PREMIER facteur — appliquée à |00⟩ (etat_base(2)), elle donne [s', 0, s', 0] où s' = 1/√2. PIÈGE flottant (frère du 1−0.95 d'Amdahl) : 1.0/math.sqrt(2.0) = 0.7071067811865475 CONTRE math.sqrt(0.5) = 0.7071067811865476 — un ULP d'écart entre deux chemins vers la « même » constante. La chaîne de kron assemble l'espace : `etat_base(n)` = kron répété de [1, 0] — longueur 2^n mais **nnz = 1** : l'état de base est SPARSE par nature (etat_base(12) : len 4096, un seul non-nul). Le produit de DEUX vecteurs non triviaux, lui, est dense dans son support : nnz(kron([1, 2], [3, −1])) = 4. Ce que l'⊗ ne donne pas : l'INTRICATION — (|00⟩ + |11⟩)/√2 ne se factorise en AUCUN a ⊗ b (les paires intriquées projetées derrière les MPS de la leçon 4). L'assemblage par kron est le CONSTRUCTEUR de l'espace 2^N que le reste du chapitre va compter, creuser et factoriser.

**Consigne** : implémentez `dim_totale(d1, d2)` — d1·d2 — `kron(a, b)` — np.kron des tableaux float64 — `etat_base(n)` — chaîne de kron de [1, 0] — et `nnz(psi, eps)` — le compte des |v| STRICTEMENT supérieurs à eps.

**Départ** (`ch14_l2_depart.py`) : squelettes des QUATRE fonctions (docstring : la dimension produit, chaque élément × tous, la chaîne, le compte au seuil), zone de tests locale (dim_totale 2·2 / 3·4 / 1024·1024, kron_vec, les chaînes n = 4 et n = 12, le nnz du produit, la porte kron(H2, I2) sur |00⟩).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| les dimensions | dim_totale(2, 2) == 4 ET dim_totale(3, 4) == 12 ET dim_totale(1024, 1024) == 1048576 — dim(E ⊗ F) = dim(E)·dim(F) (le message cite « produit ») |
| le kron exact | list(kron([1.0, 2.0], [3.0, -1.0])) == [3.0, -1.0, 6.0, -2.0] ET len(kron(list(range(3)), list(range(4)))) == 12 — chaque élément du PREMIER facteur × TOUS ceux du second (le message cite « chaque ») |
| l'état de base | etat_base(4) == [1.0] + [0.0] * 15 ET len(etat_base(12)) == 4096 ET nnz(etat_base(12), 1e-12) == 1 ET etat_base(12)[0] == 1.0 ET etat_base(12)[-1] == 0.0 — la chaîne de kron de [1, 0] : SPARSE par nature (le message cite « sparse ») |
| le compte au seuil | nnz(kron([1.0, 2.0], [3.0, -1.0]), 1e-12) == 4 ET nnz(np.zeros(8), 1e-12) == 0 ET nnz(etat_base(3), 1e-12) == 1 — le compte des STRICTEMENT supérieurs (le message cite « seuil ») |
| la porte par kron | porte = kron(H2, I2) avec H2 = np.array([[1.0, 1.0], [1.0, -1.0]]) / math.sqrt(2.0) et I2 = np.eye(2) : list(porte @ etat_base(2)) == [0.7071067811865475, 0.0, 0.7071067811865475, 0.0] (1e-12) ET nnz(porte @ etat_base(2), 1e-12) == 2 ET abs(np.sum((porte @ etat_base(2)) ** 2) - 1.0) < 1e-12 — l'⊗ n'est PAS symétrique : H agit sur le PREMIER facteur (le message cite « premier ») |
| le PIÈGE du 1/√2 | math.sqrt(0.5) == 0.7071067811865476 ET 1.0 / math.sqrt(2.0) == 0.7071067811865475 ET math.sqrt(0.5) != 1.0 / math.sqrt(2.0) — DEUX chemins vers 1/√2, DEUX doubles (un ULP, frère du 1−0.95 d'Amdahl) (le message cite « ULP ») |

**Indices** :
1. « kron(a, b) : return np.kron(np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)) — le PREMIER facteur est la boucle extérieure : kron([1, 2], [3, −1]) = [3, −1, 6, −2]. »
2. « etat_base(n) : psi = np.array([1.0, 0.0]) ; for _ in range(n − 1) : psi = np.kron(psi, np.array([1.0, 0.0])) — len = 2^n, un SEUL non-nul. »
3. « PIÈGE : 1.0/math.sqrt(2.0) = 0.7071067811865475 mais math.sqrt(0.5) = 0.7071067811865476 — les deux sont « 1/√2 », ils diffèrent d'un ULP ; le noyau du labo utilise Math.sqrt(0.5) DES DEUX CÔTÉS (Python ↔ JS) pour rester au bit. »

### Leçon 3 — « Les matrices creuses »

**Théorie (~195 mots)** : un hamiltonien réaliste ne remplit PAS la matrice : la chaîne 1D à liaison (diagonale 2.0, hors-diagonale 1.0) n'a que **3d−2 non-nuls** contre d² au dense — 49150 contre 268435456 à d = 16384. Le CSR (compressed sparse row) stocke TROIS tableaux : `donnees` (les valeurs), `indices` (la colonne de chacune), `indptr` (où commence chaque ligne) — nnz = indptr[-1]. `matvec` = Σ donnees[p]·v[indices[p]] sur la tranche [indptr[i], indptr[i+1]) — O(nnz) au lieu de O(d²) — avec des témoins EXACTS : 3×3 → [2, 9, 13] (nnz 5) et 4×4 → [4, 8, 12, 11] (nnz 10). La construction elle-même est LINÉAIRE : hamiltonien_liaison(16384) se construit en ~0.04 s (mesurée au perf_counter, JAMAIS ancrée). L'économie se chiffre : `ratio_dense_creuse(d)` = d²/(3d−2) = 33.557046979865774 à d = 100, 3333.555570371358 à d = 10000 — elle GRANDIT avec d (ratio(10000) > ratio(100)). C'est le FORMAT de scipy.sparse (cité : même partition données/indices/indptr, boîte à outils réelle de l'écosystème — le sandbox code le CONCEPT, la doc montre l'OUTIL). PIÈGE honnête : un matvec qui IGNORE indices (v[p] au lieu de v[indices[p]]) lit le dense et casse TOUS les témoins — le format n'est qu'un contrat si on le respecte.

**Consigne** : implémentez `matvec(donnees, indices, indptr, v)` — Σ sur la tranche — `nnz_csr(indptr)` — int(indptr[-1]) — `hamiltonien_liaison(d)` — diagonale 2.0, hors-diagonale 1.0 — et `ratio_dense_creuse(d)` — d²/(3d−2).

**Départ** (`ch14_l3_depart.py`) : squelettes des QUATRE fonctions (docstring : la tranche de ligne, le pointeur final, les cas i = 0 / i = d−1 / milieu, la formule du ratio), zone de tests locale (les deux témoins, la construction aux quatre d, matvec(ham(8), ones), les ratios).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| le témoin 3×3 | matvec([2.0, 3.0, 1.0, 1.0, 4.0], [0, 1, 2, 0, 2], [0, 1, 3, 5], [1.0, 2.0, 3.0]) == [2.0, 9.0, 13.0] ET nnz_csr([0, 1, 3, 5]) == 5 — la tranche [indptr[i], indptr[i+1]) (le message cite « tranche ») |
| le témoin 4×4 | matvec([2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0], [0, 1, 0, 1, 2, 1, 2, 3, 2, 3], [0, 2, 5, 8, 10], [1.0, 2.0, 3.0, 4.0]) == [4.0, 8.0, 12.0, 11.0] ET nnz_csr([0, 2, 5, 8, 10]) == 10 — le témoin tridiagonal 4×4 (le message cite « témoin ») |
| la tridiagonale | (don, ind, ptr) = hamiltonien_liaison(8) : nnz_csr(ptr) == 22 == 3·8−2 ET len(ptr) == 9 ET list(don[0:2]) == [2.0, 1.0] ET matvec(don, ind, ptr, np.ones(8)) == [3.0, 4.0, 4.0, 4.0, 4.0, 4.0, 4.0, 3.0] — diagonale 2.0, liaisons 1.0 (le message cite « liaison ») |
| l'échelle linéaire | nnz_csr(hamiltonien_liaison(4096)[2]) == 12286 == 3·4096−2 ET nnz_csr(hamiltonien_liaison(16384)[2]) == 49150 == 3·16384−2 ET len(hamiltonien_liaison(16384)[0]) == 49150 — le CSR se construit JUSQU'À d = 16384 (le message cite « construit ») |
| le ratio | ratio_dense_creuse(100) == 33.557046979865774 (1e-12) ET ratio_dense_creuse(10000) == 3333.555570371358 (1e-9) ET ratio_dense_creuse(10000) > ratio_dense_creuse(100) — l'économie du creux GRANDIT avec d (le message cite « économie ») |
| le format = témoin | hamiltonien_liaison(4) : list(don) == [2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0, 1.0, 1.0, 2.0] ET list(ind) == [0, 1, 0, 1, 2, 1, 2, 3, 2, 3] ET list(ptr) == [0, 2, 5, 8, 10] — la construction reproduit EXACTEMENT le témoin 4×4 (le message cite « format ») |

**Indices** :
1. « matvec : for p in range(indptr[i], indptr[i + 1]) : som += donnees[p] * v[indices[p]] — la TRANCHE de ligne, et la COLONNE vient d'indices : ignorer indices = lire le dense. »
2. « hamiltonien_liaison(d) : i == 0 → donnees [2.0, 1.0] à indices [0, 1] ; i == d−1 → [1.0, 2.0] à [d−2, d−1] ; sinon [1.0, 2.0, 1.0] à [i−1, i, i+1] ; indptr.append(len(donnees)) après CHAQUE ligne — nnz = 3d−2. »
3. « ratio_dense_creuse(d) : return d * d / (3 * d - 2) — le dense coûte d², le creux 3d−2 : 33.557046979865774 à d = 100, 3333.555570371358 à d = 10000 — l'économie grandit avec d. »

### Leçon 4 — « Les réseaux de tenseurs »

**Théorie (~195 mots)** : le dense 2^N est intouchable au-delà de ~30 qubits (16 Gio d'état). L'MPS (matrix product state) FACTORISE : ψ = A₁A₂…Aₙ, chaque Aᵢ un tenseur à trois indices (gauche, physique 2, droite) reliés par des **BONDS** de dimension χ. Pour une chaîne OUVERTE, le bond au site i vaut **min(2^i, 2^(n−i), χ)** : il monte 2, 4, 8… jusqu'au plafond min(2^(n//2), χ), puis redescend symétriquement — bonds(4, 8) = [2, 4, 2], bonds(10, 8) = [2, 4, 8, 8, 8, 8, 8, 4, 2]. Le compte de paramètres : **Σ pré·2·b** (pré = bond d'ENTRÉE, 1 pour le premier site, puis le bond précédent) : params(4, 8) = 1·2·2 + 2·2·4 + 4·2·2 = 36 ; params(10, 8) = 676 contre n·2·χ² = 1280 « naïfs » (le compte d'un tenseur dense par site) ; params(30, 8) = 3236 contre 1073741824 amplitudes denses : **gain 331811.4412855377**. HONNÊTETÉ ancrée : à n = 4, gain = 16/36 = 0.4444444444444444 < 1 — l'MPS PAIE l'entête de structure, il ne devient rentable que quand 2^n dépasse le polygone n·χ² (gain(10, 8) = 1.514792899408284, gain(20, 8) = 536.0817995910021). Et χ n'est pas gratuit : χ mesure le degré d'intrication stocké — les états volumineusement intriqués exigent un grand χ (Orús, tensornetwork.org, TeNPy cités ; les PEPS du réseau 2D sont le prolongement naturel des paires intriquées de la leçon 2).

**Consigne** : implémentez `bonds_exact(n, chi)` — [min(2^i, 2^(n−i), χ) pour i ∈ 1..n−1] — `parametres_mps(n, chi)` — Σ pré·2·b — `parametres_naifs(n, chi)` — n·2·χ² — et `gain(n, chi)` — 2^n/params.

**Départ** (`ch14_l4_depart.py`) : squelettes des QUATRE fonctions (docstring : le pic symétrique, le bond d'entrée, le compte dense par site, le gain flottant), zone de tests locale (bonds aux quatre n, params 36/676/1956/3236, naïfs 1280/3840, gains 0.444…/1.514…/536…/331811…).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| le planning symétrique | bonds_exact(4, 8) == [2, 4, 2] ET bonds_exact(10, 8) == [2, 4, 8, 8, 8, 8, 8, 4, 2] ET bonds_exact(20, 8) == [2, 4] + [8] * 15 + [4, 2] ET len(bonds_exact(30, 8)) == 29 — monte, plafonne, redescend (le message cite « symétrique ») |
| le plafond | max(bonds_exact(4, 8)) == 4 == min(2 ** 2, 8) ET max(bonds_exact(10, 8)) == 8 == min(2 ** 5, 8) ET max(bonds_exact(30, 8)) == 8 ET max(bonds_exact(14, 16)) == 16 — le plafond est min(2^(n//2), χ) (le message cite « plafond ») |
| le compte 36 | parametres_mps(4, 8) == 36 ET == 1 * 2 * 2 + 2 * 2 * 4 + 4 * 2 * 2 — le bond d'ENTRÉE du premier site est 1 (le message cite « entrée ») |
| le compte à grande échelle | parametres_mps(10, 8) == 676 ET parametres_naifs(10, 8) == 1280 ET parametres_mps(20, 8) == 1956 ET parametres_mps(30, 8) == 3236 ET parametres_naifs(30, 8) == 3840 — l'MPS bat le compte dense par site dès que les bonds plafonnent (le message cite « naïf ») |
| le gain honnête | gain(4, 8) == 0.4444444444444444 (1e-12) ET gain(4, 8) < 1.0 ET gain(10, 8) == 1.514792899408284 (1e-12) ET gain(20, 8) == 536.0817995910021 (1e-9) ET gain(30, 8) == 331811.4412855377 (1e-9) — PETIT n : l'MPS coûte PLUS que le dense (entête de structure), GRAND n : l'exponentiel s'effondre (le message cite « honnête ») |
| la cohérence défi | parametres_mps(14, 8) == 1188 ET bonds_exact(14, 8) == [2, 4] + [8] * 9 + [4, 2] ET max(bonds_exact(14, 8)) == 8 ET abs(gain(14, 8) - 16384 / 1188) < 1e-12 — le CAS DÉFAUT du défi (n = 14) déjà cohérent ici (le message cite « défi ») |

**Indices** :
1. « bonds_exact(n, chi) : return [min(2 ** i, 2 ** (n - i), chi) for i in range(1, n)] — n−1 bonds, le pic vaut min(2**(n//2), χ). »
2. « parametres_mps(n, chi) : total = 0 ; pre = 1 ; for b in bonds_exact(n, chi) : total += pre * 2 * b ; pre = b — le PRÉ-bond du premier site est 1 : à n = 4, 1·2·2 + 2·2·4 + 4·2·2 = 36. »
3. « gain(n, chi) : return 2 ** n / parametres_mps(n, chi) — FLOTTANT : 16/36 = 0.4444444444444444 < 1 (l'MPS PAIE la structure) ; 2**30/3236 = 331811.4412855377 (l'exponentiel s'effondre). »

### Leçon 5 — « Le moniteur : mesurer l'empreinte »

**Théorie (~195 mots)** : le MODÈLE dit 16·2^N octets ; la MESURE dit `sys.getsizeof(np.zeros(k, np.complex128))` — sondée DEUX passes identiquement (structure) : 16·k PLUS une **ENTÊTE constante** (k = 1 → 72, 1024 → 16440 = 16384 + 56, 65536 → 1048632 = 1048576 + 56 dans le bac-à-sable Pyodide NumPy 1.26.4). L'entête est CONSTANTE à toutes les tailles sondées — mais sa VALEUR dépend de l'environnement (112 en CPython local) : on ancre la **CONSTANCE**, JAMAIS la valeur. `nbytes`, lui, est le modèle EXACT : np.zeros(1024, complex128).nbytes == 16384. La conséquence visible : le ratio mesuré d'un doublement tombe SOUS 2.0 — l'entête mange le doublement aux petites tailles : ratio_mesure(10) ∈ ]1.99, 2.0[ et croît vers 2 (ratio_mesure(20) > ratio_mesure(10), toujours < 2.0) ; le MODÈLE, lui, double PILE : octets_etat(11)/octets_etat(10) == 2.0. Et `tracemalloc` (sonde exécutée avant rédaction : FONCTIONNE dans le sandbox) suit le PIC : peak ≥ taille des données allouées, et retombe après `del` — la structure est le contrat, les valeurs (base, pic, courant) dépendent de l'allocateur et ne sont JAMAIS ancrées. Le moniteur du labo affichera ces deux courbes : le modèle qui double et la mesure qui le suit d'un cheveu constant.

**Consigne** : implémentez `poids_modele(k)` — 16·k — `octets_tableau(k)` — int(sys.getsizeof(np.zeros(k, np.complex128))) — `entete_octets(k)` — octets_tableau(k) − poids_modele(k) — et `ratio_mesure(nq)` — octets_tableau(2^(nq+1))/octets_tableau(2^nq).

**Départ** (`ch14_l5_depart.py`) : squelettes des QUATRE fonctions (docstring : le modèle, la vraie mesure, la constante, le ratio de doublement), zone de tests locale (poids/nbytes 16384/1048576, l'entête constante aux six k, les ratios r10/r20, le témoin tracemalloc).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| le modèle exact | poids_modele(1024) == 16384 ET == int(np.zeros(1024, dtype=np.complex128).nbytes) ET poids_modele(65536) == 1048576 ET np.dtype(np.complex128).itemsize == 16 — nbytes est le modèle AU BIT (le message cite « modèle ») |
| la vraie mesure | octets_tableau(1024) >= poids_modele(1024) ET octets_tableau(1) >= 16 ET type(octets_tableau(10)) is int ET octets_tableau(65536) >= poids_modele(65536) — getsizeof mesure l'OBJET réel (≥ le poids, entête comprise) (le message cite « réel ») |
| l'entête constante | e = entete_octets(1024) ET e >= 0 ET entete_octets(1) == e ET entete_octets(2) == e ET entete_octets(10) == e ET entete_octets(4096) == e ET entete_octets(65536) == e — CONSTANTE à toutes les tailles (56 dans le bac-à-sable — sonde, 112 ailleurs : la valeur n'est PAS ancrée) (le message cite « constante ») |
| le ratio sous 2.0 | r10 = ratio_mesure(10) : 1.99 < r10 < 2.0 ET r20 = ratio_mesure(20) : r10 < r20 < 2.0 — la MESURE converge sous 2.0 (l'entête mange le doublement), JAMAIS ancrée en valeur (le message cite « mesure ») |
| le modèle double pile | octets_etat(11)/octets_etat(10) == 2.0 ET octets_etat(21)/octets_etat(20) == 2.0 ET poids_modele(2048)/poids_modele(1024) == 2.0 — le MODÈLE double EXACTEMENT, la mesure pas tout à fait (le message cite « exactement ») |
| le pic suivi | tracemalloc.start() ; base = get_traced_memory() ; a = np.zeros(4096, dtype=np.complex128) ; apres = get_traced_memory() ; del a ; relache = get_traced_memory() ; tracemalloc.stop() : apres[1] − base[1] >= 16·4096 ET relache[0] < apres[0] — le PIC dépasse la donnée et retombe après del (structure seule, le message cite « pic ») |

**Indices** :
1. « poids_modele(k) : return 16 * k — complex128 = 2 × float64 = 16 octets ; np.zeros(1024, dtype=np.complex128).nbytes == 16384 confirme le modèle. »
2. « octets_tableau(k) : return int(sys.getsizeof(np.zeros(k, dtype=np.complex128))) — la mesure RÉELLE ; entete_octets(k) = octets − poids : CONSTANTE entre les tailles (56 dans ce bac-à-sable — mais ne TESTEZ pas la valeur : elle dépend de l'environnement). »
3. « ratio_mesure(nq) : return octets_tableau(2 ** (nq + 1)) / octets_tableau(2 ** nq) — la mesure d'un doublement ; elle tombe SOUS 2.0 parce que l'entête (56 octets ici) pèse plus lourd aux petites tailles. »

### Mini-défi — « Le rapport d'empreinte complet »

**L'histoire** : tout le chapitre tient dans UN appel. `rapport(n=14, chi=8, gib=8)` chiffre le MUR (amplitudes, octets, depasse), le CREUX (nnz_base par CONSTRUCTION — l'état de base a UN non-nul, jamais de build à n grand ; nnz_hamil par FORMULE 3·2^n−2, cohérence prouvée par construction à d ≤ 16384), le RÉSEAU (bonds_max, parametres_mps, gain), la MESURE (entete — constante locale sur un PETIT tableau, ≥ 0) et le DOUBLEMENT (facteur_qubit) — et rapporte le TOUT en DIX clés. Le harnais recalcule les dix clés avec ses PROPRES recopies des briques (oracle indépendant) et vérifie les DEUX cohérences par construction : nnz(etat_base(12), 1e-12) == 1 et nnz_csr(hamiltonien_liaison(16384)[2]) == 49150 (à n = 14). À n = 30, rien n'est construit (2^30 amplitudes : refus) — formules seules : l'honnêteté du rapport.

**Consigne** : recopiez des leçons 1-5 : `amplitudes`, `octets_etat`, `depasse`, `facteur_qubit`, `etat_base`, `nnz`, `nnz_csr`, `hamiltonien_liaison`, `bonds_exact`, `parametres_mps`, `poids_modele`, `octets_tableau`, `entete_octets` (+ `ratio_mesure` si besoin) ; implémentez `rapport(n=14, chi=8, gib=8)` qui rend le dictionnaire de DIX clés :

```python
resultat = {
    "amplitudes":     …,  # amplitudes(n) — le mur 2^N
    "octets":         …,  # octets_etat(n) — 16·2^N
    "depasse":        …,  # depasse(n, gib) — bool
    "nnz_base":       …,  # 1 — l'état de base : UN non-nul, PAR CONSTRUCTION (jamais de build à n grand)
    "nnz_hamil":      …,  # 3·2^n − 2 — FORMULE (cohérence prouvée par construction à d ≤ 16384)
    "bonds_max":      …,  # min(2^(n//2), chi)
    "parametres_mps": …,  # parametres_mps(n, chi)
    "gain":           …,  # 2^n / parametres_mps(n, chi) — flottant
    "entete":         …,  # entete_octets(1024) — mesure STRUCTURELLE sur un PETIT tableau (constante locale, ≥ 0)
    "facteur_qubit":  …,  # facteur_qubit(n) — le doublement, niveau modèle
}
```

**Théorie (~185 mots)** : les dix cases racontent UNE empreinte. Défaut (n = 14, χ = 8, gib = 8) : amplitudes = 16384, octets = 262144 (256 Kio), depasse = False (256 Kio << 8 Gio), nnz_base = 1 (l'état de base est UNIVOCAMENTE creux — par construction), nnz_hamil = 49150 (la tridiagonale de liaison : 3·16384−2, la formule JOINT la construction à d = 16384), bonds_max = 8 (min(2^7, 8)), parametres_mps = 1188, gain = 13.79124579124579 (16384/1188), entete = constante locale (≥ 0), facteur_qubit = 2.0. Les miroirs : n = 10 → amplitudes 1024, octets 16384, depasse False, nnz_hamil 3070, params 676, gain 1.514792899408284 ; n = 30 → amplitudes 1073741824, octets 17179869184, depasse True (16 Gigaoctets d'état), nnz_hamil 3221225470 (formule SEULE — rien n'est construit), params 3236, gain 331811.4412855377 ; χ = 16 → bonds_max 16, params 3748, gain 4.371398078975454 (plus d'intrication stockée = plus de paramètres) ; gib = 16 & n = 30 → depasse False (le seuil monte avec la machine). Le rapport RESPOND à quatre curseurs (n, χ, gib, et la mesure constante) sans jamais construire ce qu'il chiffre.

**Grille de validation exacte** (8 tests ; ORACLE indépendant : le harnais recalcule les dix valeurs avec ses PROPRES recopies des briques)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 10 clés {"amplitudes", "octets", "depasse", "nnz_base", "nnz_hamil", "bonds_max", "parametres_mps", "gain", "entete", "facteur_qubit"}, toutes non None ; types : amplitudes/octets/nnz_base/nnz_hamil/bonds_max/parametres_mps/entete int, depasse bool, gain float, facteur_qubit float |
| le mur chiffré | d["amplitudes"] == 16384 ET d["octets"] == 262144 ET d["depasse"] is False ET d["facteur_qubit"] == 2.0 ET d["octets"] == 16 * d["amplitudes"] — le défaut n = 14 : 16384 amplitudes, 256 Kio (le message cite « mur ») |
| le creux chiffré | d["nnz_base"] == 1 ET d["nnz_hamil"] == 49150 == 3 * 2 ** 14 − 2 ET le harnais VÉRIFIE par construction : nnz(etat_base(12), 1e-12) == 1 ET nnz_csr(hamiltonien_liaison(16384)[2]) == d["nnz_hamil"] — la FORMULE JOINT la construction (le message cite « construction ») |
| le réseau chiffré | d["bonds_max"] == 8 == min(2 ** 7, 8) ET d["parametres_mps"] == 1188 ET d["gain"] == 13.79124579124579 (1e-12) ET abs(d["gain"] - 16384 / 1188) < 1e-12 — l'MPS à χ = 8 (le message cite « réseau ») |
| la mesure honnête | d["entete"] == entete_octets(1024) du harnais (même constante locale) ET d["entete"] >= 0 ET entete_octets(1) == d["entete"] ET entete_octets(65536) == d["entete"] — la CONSTANCE, jamais la valeur absolue (le message cite « constante ») |
| le miroir n = 10 | rapport(n=10) : amplitudes == 1024 ET octets == 16384 ET depasse is False ET nnz_hamil == 3070 ET parametres_mps == 676 ET gain == 1.514792899408284 (1e-12) ET bonds_max == 8 ET nnz_base == 1 |
| le miroir n = 30 | rapport(n=30) : amplitudes == 1073741824 ET octets == 17179869184 ET depasse is True ET nnz_hamil == 3221225470 ET parametres_mps == 3236 ET gain == 331811.4412855377 (1e-9) — le mur à 16 Gio, l'MPS à 3236 paramètres (le message cite « mur ») |
| les curseurs χ et gib | rapport(chi=16) : bonds_max == 16 ET parametres_mps == 3748 ET gain == 4.371398078975454 (1e-12) ET parametres_mps(14, 16) > parametres_mps(14, 8) ; rapport(gib=16, n=30) : depasse is False ET rapport(n=30)["depasse"] is True — χ et gib répondent (le message cite « seuil ») |

**Console de succès** : « Chapitre 14 validé 🎉 — le rapport d'empreinte est complet : 16384 amplitudes pour 14 qubits (256 Kio, sous le seuil de 8 Gio), l'état de base creux à UN non-nul et le hamiltonien de liaison à 49150 non-nuls (formule 3·2^N−2 JOINT la construction), l'MPS à bonds plafonnés tient en 1188 paramètres (gain ×13.79124579124579) contre le mur exponentiel, et l'entête mesurée reste CONSTANTE — le mur 2^N se contourne par le creux et les réseaux de tenseurs. Prochaine étape : le Ch. 15 — Projet de spécialisation au choix. »

**Console d'échec (défi)** : « un rapport qui prétend CONSTRUIRE l'état à n = 30 allouerait 16·2^30 octets (refus du sandbox) et un rapport qui code en dur le doublement ment : le nnz_base vaut 1 PAR CONSTRUCTION à petite échelle (etat_base(12)), le nnz_hamil par FORMULE vérifiée à d ≤ 16384 (hamiltonien_liaison), et rien n'est construit au-delà — le message porte le mot CONSTRUCTION. »

**Indices** :
1. « rapport(...) : les CLÉS d'abord (dict de dix), puis les valeurs : nnz_base = 1 PAR CONSTRUCTION (l'oracle vérifie avec etat_base(12)) ; nnz_hamil = 3 * 2 ** n − 2 PAR FORMULE (l'oracle vérifie avec hamiltonien_liaison(16384) à n = 14). »
2. « bonds_max : min(2 ** (n // 2), chi) — le pic du planning ; gain : 2 ** n / parametres_mps(n, chi) — flottant ; depasse : octets_etat(n) > gib * 1073741824. »
3. « entete : entete_octets(1024) — une MESURE sur un PETIT tableau (constante locale, ≥ 0) ; facteur_qubit : amplitudes(n)/amplitudes(n−1) = 2.0 — le doublement niveau modèle. »

## 3. Labo « Moniteur d'empreinte » (`labo_type: "moniteur"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-13 : jamais le code de l'apprenant). Worker inchangé (aucune branche Python nouvelle). **ÉVÉNEMENTIEL, aucun rAF** (comme le labo du Ch. 11 — à l'opposé du Ch. 13 animé) : rien ne bouge tout seul ; l'UTILISATEUR règle N et χ, puis appelle la mesure par le bouton « Mesurer ». État persisté : `etat.labo14 = { n: 10, chi: 8 }`.

**Noyau unique (JS, référence — original, conventions des leçons)** (entre marqueurs `/* === NOYAU LABO 14 — debut === */` et `/* === NOYAU LABO 14 — fin === */`, extrait verbatim par le pont) :
- `LIMITE14 = 67108864` (64 Mio = 2^26 — la taille maximale d'ALLOCATION de l'état simulé : 16·2^22 <= 67108864 → N ≤ 22 simulable, 16·2^23 > → refus).
- `octetsDenseLab14(n)` : 16·2^n (int exact — 16·2^26 == 1073741824 == 1 Gio, 16·2^36 == 1099511627776 == 1 Tio, 16·2^46 == 1125899906842624 == 1 Pio).
- `paramsMpsLab14(n, chi)` : la boucle de la leçon 4 (pre = 1 ; pour chaque bond b de min(2^i, 2^(n−i), χ) : total += pre·2·b ; pre = b) — params(4, 8) = 36, params(10, 8) = 676, params(14, 8) = 1188, params(30, 8) = 3236.
- `bondsMaxLab14(n, chi)` : min(2^(n//2), chi) — 8 à (14, 8), 16 à (14, 16).
- `allocableLab14(n)` : 16·2^n <= LIMITE14 — allocable(22) true, allocable(23) false (bandeau « MUR : allocation refusée » au-delà de N = 22 : l'honnêteté du refus).
- `mesureLab14(n)` : alloue re/im Float64Array(2^n) (APRÈS le test allocable — si refus, rend null), pose l'état |0…0⟩ (re[0] = 1), chronomètre performance.now(), applique la porte H à TOUTES les qubits (COMPTAGE EXACT des paires : ops = n·2^(n−1) — 32 à n = 4, 5120 à n = 10), ms = performance.now() (JAMAIS ancré), octets = 16·2^n — rend {ops, ms, octets}.
- `porteHToutesLab14(re, im, n)` (helper du noyau) : pour q ∈ 0..n−1 : pas = 2^q, bloc = 2·pas ; pour chaque paire (j, j+pas) dans les blocs : ar, ai, br, bi lus AVANT écriture ; re[j] = (ar+br)·s ; im[j] = (ai+bi)·s ; re[j+pas] = (ar−br)·s ; im[j+pas] = (ai−bi)·s — s = Math.sqrt(0.5) constante du noyau.
- **AUCUNE autre fonction transcendante** : Math.sqrt UNIQUEMENT (la constante s — 1 appel, au chargement du noyau) — PAS de cos/sin/exp : le pont attend zéro résidu libm (sqrt exactement arrondi glibc ↔ V8).

**La propriété clé (mesurée au miroir, prouvée au pont)** : partant de |0…0⟩, la porte H sur toutes les qubits rend TOUTES les amplitudes égales à sn = produit itératif de s n fois — sn(4) = 0.25000000000000006, sn(10) = 0.03125000000000001 — avec im tout à 0.0 : le miroir Python du pont et le noyau JS sont BIT-IDENTIQUES (Math.sqrt des deux côtés, même ordre d'accumulation). La norme² a DEUX valeurs licites selon la méthode d'accumulation : **1.0000000000000002** à n = 4 par accumulation naïve séquentielle (i croissant — l'ordre du NOYAU JS et de son miroir, celui que le pont compare au bit) et **1.0000000000000004** par `sum()` de CPython 3.12 (l'ancre de `ancres_ch14.txt`, qui emploie la compensation de Neumaier) — les DEUX passent |norme² − 1| < 1e-12 (le contrat des tests pédagogiques) ; la différence est la MÉTHODE d'accumulation, documentée au pont.

**Ancres du noyau mesurées (miroir `verify_ch14.py`, scénarios figés)** : n = 4 : sn = 0.25000000000000006, toutes les amplitudes == sn (nnz 16), ops = 32, octets = 256, allocable true ; n = 10 : sn = 0.03125000000000001, ops = 5120, octets = 16384, allocable true ; allocable(22) true, allocable(23) false ; LIMITE = 67108864.

**Mesure (au clic « Mesurer »)** : si allocableLab14(n) est false → bandeau « MUR : allocation refusée » (PAS de simulation tentée, PAS de barre de résultat — le refus EST la leçon) ; sinon mesureLab14(n) → {ops, ms, octets} affichés (ms en direct, jamais ancrés ; ops et octets sont des comptes EXACTS ancrés) et barres redessinées.

**Rendu (canvas 640×430)** : fond sombre ; deux BARRES horizontales sur échelle log2 (log2 de 2^20 = 1 Mio à 2^52 = 4 Pio) : le dense (16·2^N octets, accent) et l'MPS (16·paramsMpsLab14 octets, deuxième couleur) ; marques verticales « 1 Gio » (2^30), « 1 Tio » (2^40), « 1 Pio » (2^50) avec les repères N = 26 / 36 / 46 (16·2^26 == 1 Gio pile) ; panneau droit (x = 500..632) : N, χ, amplitudes 2^N, params MPS, gain ×mesuré (2^N/params, modèle — ancrable), ops, ms, octets, verdict d'allocation (« simulable » / « REFUSÉ — mur ») ; ligne dense rougit au-delà de la LIMITE (allocable false).

**Contrôles (inspecteur — `#inspecteur-14`)** : curseur `lab14-n` ∈ [1, 30] pas 1 (30 valeurs ; réaffiche les barres immédiatement — les barres sont du MODÈLE, elles se redessinent sans mesurer), curseur `lab14-chi` ∈ [1, 32] pas 1 (32 valeurs), bouton `btn-lab14-mesurer` (« Mesurer » — la MESURE seule, ops/ms/octets), note `.labo-note` « Le curseur N est le levier 2^N : le dense double à chaque qubit (1 Gio à N = 26, 1 Tio à N = 36, 1 Pio à N = 46), l'MPS plafonne à χ — les ms sont mesurés en direct, jamais ancrés ; au-delà de N = 22, l'allocation est REFUSÉE (16·2^N > 64 Mio) — le mur vécu ».

⚠️ Cas extrêmes couverts : N = 30 (mur : bandeau refus, PAS de mesure) ; N = 22 (16·2^22 == 67108864 == LIMITE → true, mesuré) ; N = 23 (refus) ; N = 1 (2 amplitudes, ops 1, sn(1) = 0.7071067811865476) ; χ = 32 (bonds plafonnés hauts) ; χ = 1 (params = 2(n−1) minimaux : 18 à n = 10) ; changement de curseur (barres du modèle redessinées, mesure OBSOLÈTE marquée) ; bascule hors labo (aucun rAF à suspendre — état conservé).

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 14, titre: "Simulation quantique à grande échelle", json: "../content/lecons_ch14.json", labo: "moniteur" }`.
- SOURCES : ajout de `r.wiki-croissance`, `r.wiki-produit-t`, `r.wiki-hilbert`, `r.wiki-creuse`, `r.scipy-sparse`, `r.wiki-mps`, `r.wiki-tenseurs`, `r.orus`, `r.tensornetwork`, `r.tenpy`, `r.py-sys`, `r.py-tracemalloc` (76 → 88 ; `r.wiki-qubit`, `r.preskill`, `r.wiki-intrication`, `r.wiki-complexite` déjà définis).
- État : `etat.labo14 = { n: 10, chi: 8 }` (défaut dans `chargerEtat`) ; aucune mesure persistée.
- `majModesLabo()` à 14 voix : un seul `#inspecteur-N` visible ; message de déblocage « dès le mini-défi ».
- `dessiner()` : dispatch `moniteur` → `dessinerLab14()` — PAS de boucle rAF (labo événementiel) ; les barres du modèle se redessinent aux curseurs, la mesure au clic « Mesurer ».
- `initLabo14()` : greffe du curseur N (`lab14-n`), du curseur χ (`lab14-chi`) et du bouton Mesurer (`btn-lab14-mesurer`) ; restauration depuis `etat.labo14` ; mesure marquée obsolète au changement de curseur.
- **Noyau labo 14 dans app.js** : entre marqueurs `/* === NOYAU LABO 14 — debut === */` / `/* === NOYAU LABO 14 — fin === */` (LIMITE14, octetsDenseLab14, paramsMpsLab14, bondsMaxLab14, allocableLab14, porteHToutesLab14, mesureLab14 ; Math.sqrt UNIQUEMENT) — à côté des marqueurs LABO 12 et LABO 13, le noyau Ch. 1 (mulberry32, l. 565) INTACT.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-14` après `#inspecteur-13` (curseur `lab14-n` (1..30, pas 1), curseur `lab14-chi` (1..32, pas 1), bouton `btn-lab14-mesurer`, note `.labo-note`) ; pied de page « Étape 17 : 14 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-14` (marge/label/boutons/curseurs ; styles `.lab14-*` si besoin).

## 5. Critères d'acceptation Étape 17 (code)

1. Le chapitre 14 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 13.
2. Les 5 leçons jouables : départs, sandbox, ancres DÉTERMINISTES devant NumPy réel (leçon 1 : amplitudes 1024/1048576/1073741824/1099511627776, octets 16384/16777216/17179869184/34359738368, depasse(30,16) False / (31,16) True / (30,8) True / (20,16) False / (26,1) False / (27,1) True, facteur_qubit 2.0, échelle 1 Gio à N = 26 / 1 Tio à N = 36 / 1 Pio à N = 46 ; leçon 2 : dim_totale 4/12/1048576, kron [3, −1, 6, −2], etat_base n = 4 → [1] + 15 zéros et n = 12 → len 4096, nnz 1, nnz du produit 4, porte kron(H2, I2) @ |00⟩ = [0.7071067811865475, 0.0, 0.7071067811865475, 0.0] (nnz 2, norme² à 1e-12), PIÈGE du 1/√2 : 0.7071067811865476 ≠ 0.7071067811865475 ; leçon 3 : témoins [2, 9, 13] (nnz 5) et [4, 8, 12, 11] (nnz 10), ham(8) → nnz 22 == 3·8−2 et matvec ones [3, 4, 4, 4, 4, 4, 4, 3], ham(4096) → 12286, ham(16384) → 49150 (construit en ~0.04 s — jamais ancré), ratios 33.557046979865774 / 3333.555570371358 croissants, format de ham(4) == témoin 4×4 ; leçon 4 : bonds [2, 4, 2] / [2, 4, 8×5, 4, 2] / [2, 4] + [8]·15 + [4, 2], plafond min(2^(n//2), χ) (4/8/8/16 à (4,8)/(10,8)/(30,8)/(14,16)), params 36 == 1·2·2 + 2·2·4 + 4·2·2 / 676 / 1956 / 3236, naïfs 1280/3840, gains 0.4444444444444444 < 1 / 1.514792899408284 / 536.0817995910021 / 331811.4412855377, cohérence défi 1188 ; leçon 5 : poids 16384 == nbytes / 1048576, itemsize 16, getsizeof ≥ poids (type int), entête CONSTANTE aux six k (56 dans le sandbox — sonde, 112 ailleurs : la valeur n'est PAS ancrée), ratios 1.99 < r10 < 2.0, r10 < r20 < 2.0, modèle double pile 2.0, tracemalloc : pic ≥ 16·4096, décroissance après del), messages pédagogiques conditionnels (EXPONENTIELLE raté par l'octets_etat linéaire, CREUSE raté par le matvec qui ignore la tranche d'indptr).
3. Mini-défi « Le rapport d'empreinte complet » : `rapport(n=14, chi=8, gib=8)` → DIX clés — oracle : amplitudes 16384, octets 262144, depasse False, nnz_base 1 (par CONSTRUCTION : etat_base(12) → nnz 1), nnz_hamil 49150 == 3·2^14−2 (formule JOINT la construction : hamiltonien_liaison(16384) → nnz 49150), bonds_max 8, parametres_mps 1188, gain 13.79124579124579, entete constante locale (≥ 0, == entete_octets(1024) du harnais), facteur_qubit 2.0 ; miroirs n = 10 → (1024, 16384, False, 3070, 676, 1.514792899408284), n = 30 → (1073741824, 17179869184, True, 3221225470, 3236, 331811.4412855377 — RIEN de construit), χ = 16 → (16, 3748, 4.371398078975454), gib = 16 & n = 30 → False.
4. Laboratoire « Moniteur d'empreinte » : ÉVÉNEMENTIEL sans rAF ; curseur N ∈ [1, 30] pas 1 (barres du modèle en direct), curseur χ ∈ [1, 32] pas 1, bouton « Mesurer » ; barres log dense (16·2^N) vs MPS (16·params), marques 1 Gio / 1 Tio / 1 Pio (N = 26 / 36 / 46 — EXACT) ; mesure : ops = n·2^(n−1) EXACT (32 à n = 4, 5120 à n = 10), ms = performance.now() JAMAIS ancré, octets = 16·2^n ; ALLOCABLE : 16·2^N ≤ 67108864 → N ≤ 22 simulable, au-delà bandeau « MUR : allocation refusée » (l'honnêteté du refus) ; les labos Ch. 1-13 restent intacts et récupérables.
5. `python3 tools/selftest_ch14.py` : 38/38 tests verts avec les références + 2 contrôles négatifs probants (« EXPONENTIELLE » sur la LEÇON 1 — un octets_etat fautif = 16·n LINÉAIRE : les tests d'octets et de seuils sautent — le message porte le mot « EXPONENTIELLE » ; « CREUSE » sur la LEÇON 3 — un matvec qui ignore la TRANCHE d'indptr (chaque ligne additionne TOUS les non-nuls) : les témoins [2, 9, 13] et [4, 8, 12, 11] sautent — le message porte le mot « CREUSE »).
6. Pont Python↔JS du labo (`tools/pont_labo14.py`, exit 0) : noyau extrait verbatim de app.js par les marqueurs NOYAU LABO 14 ; sn bit-exact (sn(1) = 0.7071067811865476, sn(4) = 0.25000000000000006, sn(10) = 0.03125000000000001), norme² = 1.0000000000000002 à n = 4 (accumulation naïve du noyau ; l'ancre sum() de ancres_ch14.txt vaut 1.0000000000000004 par compensation de Neumaier — les deux < 1e-12 de 1, note au pont), ops 32/5120, octets 256/16384, allocable 22 true / 23 false, LIMITE 67108864, params 36/676/1188/3236, bondsMax 8/16, échelle 2^30/2^40/2^50 EXACTE ; Math.sqrt UNIQUEMENT (zéro résidu libm).
7. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 14 (les 12 ids contrôlés HTTP 200 au 2026-11-11, titres conformes — écarts notés : `Réseau_de_tenseurs` FR 404 → article EN « Tensor network », titre Orús « Projected Entangled Pair States » (la pré-liste abrégeait en « Pairwise »), TeNPy « Contents — TeNPy 1.1.1.dev9+8794791 documentation », `quimb` non retenu).
8. Honnêteté des mesures : AUCUN temps ancré — les tests des leçons ne contiennent AUCUNE valeur temporelle (structure seule : compteur d'ops, longueurs, types, positivité) ; `getsizeof` ancré par la CONSTANCE de l'entête (jamais la valeur : 56 sandbox / 112 CPython local), `tracemalloc` par la STRUCTURE (pic ≥ données, décroissance), les ancres sont des COMPTEURS d'opérations (n·2^(n−1)), des entiers 2^N, des comptes de non-nuls (3d−2), des ratios arithmétiques (d²/(3d−2), 2^n/params, 2.0) et des RÉSULTATS de calculs (kron, porte, sn) ; le labo affiche des mesures vivantes sans jamais les figer.
9. Total du prototype après Étape 17 : **522 tests unitaires** (484 + 38 du Ch. 14) + **27 contrôles négatifs probants** (25 + 2).




