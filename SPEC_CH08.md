# SPEC_CH08.md — Spécification fonctionnelle et pédagogique : Chapitre 8 « Bases de la mécanique quantique »

> **Statut** : spécification Étape 11 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH07.md` (réemploi du harnais `_chk`/`_msg`, ancres à la leçon n = 1 + oracles). Ce fichier décrit le **delta** du Chapitre 8.
> **Traçabilité** : `r.wiki-braket`, `r.wiki-qubit`, `r.wiki-pauli`, `r.wiki-postulats`, `r.wiki-bloch`, `r.ibm-bqi`, réutilisés `r.mit-804`, `r.preskill`, `r.aaronson` — voir `INTEGRATION.md` §Chapitre 8.
> **Mission (ligne 60)** : « Ch. 8 : Bases de la mécanique quantique (notation de Dirac, kets, amplitudes complexes, postulat de la mesure, qubit unique). *Labo : sphère de Bloch 3D interactive.* »

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : parler LE LANGAGE quantique et le MESURER — les kets |0⟩/|1⟩ et les superpositions |±⟩, |y+⟩ (amplitudes complexes, normalisation |a|²+|b|² = 1), le produit scalaire hermitien ⟨a|b⟩ = Σ conj(aᵢ)·bᵢ (NumPy : `np.vdot` conjugue le PREMIER argument — le `np.dot` brut fait disparaître la norme : ⟨y+|y+⟩ = 0.9999999999999998 via vdot contre 0 via dot, mesuré), le trio de Pauli (X|0⟩ = |1⟩, Z|1⟩ = −|1⟩, Y|0⟩ = i|1⟩, carrés = I au bit près, {X, Z} = 0 EXACTEMENT), le postulat de la mesure rendu par le CALCUL des probabilités de Born (état 3/5·|0⟩ + 4/5·|1⟩ → P₀ = 0.36, P₁ = 0.6400000000000001, Σ = 1.0 pile ; l'effondrement construit |k⟩, k FOURNI — aucun tirage) ; Hadamard (H|0⟩ = |+⟩, H@H = I à 2.2e-16, HZH = X) ; puis la sphère de Bloch : |ψ(θ, φ)⟩ = cos(θ/2)|0⟩ + e^(iφ)·sin(θ/2)|1⟩, ⟨σ⟩ = (sin θ cos φ, sin θ sin φ, cos θ), |⟨σ⟩| = 1, P₀ = (1+z)/2 = cos²(θ/2) — à θ = π/3, φ = π/4 : (x, y, z) = (0.6123724356957945, 0.6123724356957945, 0.5000000000000002), P₀ = 0.7500000000000001, norme = 1.0 pile, P₀ − (1+z)/2 = 0.0 exactement ; le défi chiffre les NEUF grandeurs du qubit observé et le labo 3D les rend vivantes » |
| Durée estimée | ≈ 2 h 30 |
| Prérequis | Chapitre 7 validé ; AUCUN prérequis physique quantique — NumPy complex pur (aucun module externe, ni scipy ni sympy) |
| Progression | 6 étapes (5 leçons + mini-défi) — barre ÷ 6 |
| Déblocage suivant | Le mini-défi débloque le Chapitre 9 (« Équations aux dérivées partielles » : équation de la chaleur, équation d'onde, différences finies, condition CFL) avec son labo « diffusion thermique 2D interactive sur grille » |
| Temps d'exécution max | 2 s ( calculs 2×2 et projections — tout est ponctuel, aucune boucle longue) |
| Graines aléatoires | **Aucune** : le postulat de la mesure est rendu par le CALCUL des probabilités de Born (P(k) = |⟨k|ψ⟩|² affichées et testées) et par la CONSTRUCTION de l'état d'effondrement |k⟩ (le résultat k est fourni à la fonction) — jamais un tirage ; le panneau « mesure » du labo affiche P₀/P₁, pas un coup de dé |
| Labo | « Sphère de Bloch en direct » (`labo_type: "bloch"`), débloqué dès la leçon 4 |

## 2. Progression

### Leçon 1 — « La notation de Dirac : conjuguer avant de mesurer »

**Théorie (~175 mots)** : un qubit vit dans ℂ² : deux amplitudes complexes, un vecteur |ψ⟩ = α|0⟩ + β|1⟩ avec la normalisation |α|² + |β|² = 1. Les bases : |0⟩ = [1, 0]ᵀ, |1⟩ = [0, 1]ᵀ, et les superpositions |+⟩ = (|0⟩+|1⟩)/√2 = [0.7071067811865475, 0.7071067811865475]ᵀ, |−⟩ = (|0⟩−|1⟩)/√2, |y+⟩ = (|0⟩ + i|1⟩)/√2 = [0.7071067811865475, 0.7071067811865475i]ᵀ. Le produit scalaire se CONJUGUE : ⟨a|b⟩ = Σ conj(aᵢ)·bᵢ — NumPy le sait : `np.vdot(a, b)` conjugue le PREMIER argument. Le piège est immense : `np.dot` va TOUT sans conjuguer… et sur l'état |y+⟩ il casse TOUT : np.dot(|y+⟩, |y+⟩) = 0 (la norme disparaît !) là où np.vdot donne 0.9999999999999998 ≈ 1 — parce que i·conj(i) = 1 mais i·i = −1. Comparez : ⟨y+|+⟩ = 0.4999999999999999 − 0.4999999999999999i via vdot, contre 0.4999999999999999 + 0.4999999999999999i sans conjugué — le signe de la partie imaginaire s'inverse. Et une propriété RASSURANTE : ⟨a|b⟩ = conj(⟨b|a⟩) (mesurée 0.0 sur écart), et l'orthonormalité ⟨0|1⟩ = 0, ⟨0|0⟩ = 1 (les ancres de toute la suite).

**Consigne** : implémentez `ket(nom)` — renvoie le vecteur complexe de 2 pour nom ∈ {"0", "1", "+", "-", "y+"} — et `braket(a, b)` — renvoie ⟨a|b⟩ (le nombre complexe, CONJUGUÉ côté a : np.vdot, pas np.dot).

**Départ** (`ch8_l1_depart.py`) : squelettes des DEUX fonctions, commentaires (le piège np.dot rappelé en tête), zone de tests locale (repères : |0⟩, |+⟩, la norme de |y+⟩, ⟨y+|+⟩).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| kets de base | `ket("0")` == (1, 0) EXACTEMENT et `ket("1")` == (0, 1) EXACTEMENT (tableaux complexes, shape (2,), égalité au bit via array_equal allclose atol 1e-15) |
| superpositions | `ket("+")` == (ket("0") + ket("1"))/√2 à 1e-15 près (mesuré 0.7071067811865475), idem "-" ; `ket("y+")` == [0.7071067811865475, 0.7071067811865475i] à 1e-15 près (la partie imaginaire POSITIVE) |
| produit conjugué | `braket(ket("y+"), ket("+"))` == 0.4999999999999999 − 0.4999999999999999i (allclose atol 1e-12) ET `braket(ket("+"), ket("y+"))` == 0.4999999999999999 + 0.4999999999999999i — DEUX valeurs différentes, la conjugaison l'impose (le message cite le faux signe (0.4999…+0.4999…i) du produit sans conjugué) |
| piège de la norme | `abs(braket(ket("y+"), ket("y+")) − 1)` ≤ 1e-12 (mesuré 2.2e-16) — le message cite le np.dot brut qui rend 0 |
| orthonormalité | abs(braket(k0, k1)) ≤ 1e-12 ET abs(braket(kp, km)) ≤ 1e-12 ET |⟨ψ|ψ⟩ − 1| ≤ 1e-12 pour les CINQ kets (mesuré ≤ 2.2e-16) |
| symétrie conjuguée | abs(braket(a, b) − conj(braket(b, a))) ≤ 1e-12 sur les paires (0, 1), (+, y+), (y+, −) (mesuré 0.0 exactement) |

**Indices** (après 2/4/6 échecs) :
1. « ket(nom) : un dictionnaire de départ suffit — {"0": np.array([1+0j, 0j]), "1": np.array([0j, 1+0j]), ...} — "+" et "-" divisent la somme par np.sqrt(2), "y+" porte le i sur la seconde composante. »
2. « braket(a, b) = np.vdot(a, b) — vdot CONJUGUE le premier argument, c'est exactement ⟨a|b⟩ ; np.dot n'est PAS le produit scalaire des vecteurs complexes : sur |y+⟩ il rend 0, la norme disparaît. »
3. « Si ton ⟨y+|+⟩ vaut 0.5 + 0.5i au lieu de 0.5 − 0.5i, tu as fait aᵀ·b sans le conjugué — une transposition n'est pas une transposition conjuguée. »

### Leçon 2 — « Les matrices de Pauli : les flips du qubit »

**Théorie (~170 mots)** : les opérateurs d'un qubit sont des matrices 2×2 complexes, et le trio de Pauli en est la colonne vertébrale : X = [[0, 1], [1, 0]] échange les kets (X|0⟩ = |1⟩), Z = [[1, 0], [0, −1]] renverse le signe (Z|1⟩ = −|1⟩, Z|0⟩ = Z|0⟩ — il sépare + et −), et Y = [[0, −i], [i, 0]] mélange flip et signe IMAGINAIRE : Y|0⟩ = i|1⟩ est exactement [0, i]ᵀ — le i n'est pas une décoration, sans lui Y ne serait plus hermitienne. Trois identités purement calculables (mesurées au bit ici) : chaque Pauli carrée vaut I (XX = YY = ZZ = I, écart 0.0 exigé au 1e-15 près), chaque Pauli est hermitienne (A† = A, écart 0.0) et de trace nulle (tr = 0.0 exactement), et les matrices ANTICOMMUTENT deux à deux : {X, Z} = XZ + ZX = 0 EXACTEMENT (matrice nulle au bit), et idem {X, Y} = {Y, Z} — la relation {σᵢ, σⱼ} = 2δᵢⱼI. Ces trois propriétés ne sont pas une coïncidence de matrices : elles font des Pauli des GÉNÉRATRICES de rotations de la sphère de Bloch — le labo de la leçon 5 s'en servira pour les valeurs moyennes.

**Consigne** : implémentez `pauli_x()`, `pauli_y()`, `pauli_z()` — les matrices NumPy 2×2 complexes EXACTES — et `anticommute(A, B)` — renvoie AB + BA (la matrice 2×2).

**Départ** (`ch8_l2_depart.py`) : squelettes des QUATRE fonctions (le rappel « Y porte le i » en docstring), zone de tests locale (X|0⟩, Z|1⟩, Y|0⟩, {X, Z}).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| forme X/Z | `pauli_x()` == [[0, 1], [1, 0]] et `pauli_z()` == [[1, 0], [0, −1]] au bit près (allclose atol 1e-15, shape (2, 2)) |
| Y complexe | `pauli_y()` == [[0, −i], [i, 0]] au bit près (atol 1e-15) — les vrais signes : −i en haut-droit, +i en bas-gauche (l'inverse rate l'hermiticité) |
| actions | X@(1, 0) == (0, 1) EXACTEMENT (array_equal) ; Z@(1, 0) == (1, 0) étape exactement ; Z@(0, 1) == (0, −1) EXACTEMENT ; Y@(1, 0) == (0, i) EXACTEMENT (mesuré [0j, 1j] — le bit syringe) |
| carrés = I | max|P@P − I| ≤ 1e-15 pour X, Y, Z (mesuré 0.0 EXACT pour les trois) |
| hermitiennes + trace | max|P − P†| ≤ 1e-15 ET tr(P) == 0 (abs ≤ 1e-15) pour les trois (mesurés 0.0 exactement) |
| anticommutateur | max|anticommute(X, Z)| ≤ 1e-15 (mesuré 0.0 EXACTEMENT) ET idem {X, Y} et {Y, Z} — le message cite {σᵢ, σⱼ} = 2δᵢⱼI |

**Indices** :
1. « Y : np.array([[0, -1j], [1j, 0]]) — le −i en (0, 1) et +i en (1, 0) ; c'est la transconjuguée qui anime l'hermiticité : Y† == Y exactement si les signes sont bons. »
2. « anticommute(A, B) = A @ B + B @ A — une seule ligne, mais sur les Pauli le résultat est la matrice NULLE : elle vérifie {σᵢ, σⱼ} = 2δᵢⱼI (δ = 0 dès que i ≠ j). »
3. « Le carré P @ P doit valoir np.eye(2) à 1e-15 — si ton produit ne vaut pas I, ta matrice contient une coquille de signe ; compare-la aux matrices exactes du test. »

### Leçon 3 — « Le postulat de la mesure : les probabilités de Born »

**Théorie (~185 mots)** : mesurer un qubit, c'est LIRE UNE des bases : le postulat de la mesure fixe l'amplitude du résultat par la règle de Born P(k) = |⟨k|ψ⟩|² — le module de cette amplitude au carré. Tout est calculé : pour la superposition ψ = 3/5·|0⟩ + 4/5·|1⟩ (notre ancre imposée 3-4-5), P₀ = |0.6|² = 0.36 exactement et P₁ = |0.8|² = 0.6400000000000001, somme 1.0 PILE — la mesure CONSULTE ces nombres, elle ne les tire pas (aucun dé ici : dans ce prototype la « mesure » est une CONSULTATION honnête des probabilités, k étant donné). Et l'effondrement : après un résultat k, l'état EST |k⟩ — la fonction `apres_mesure(psi, k)` RENVOIT le vecteur de base, bit exactement [1, 0] ou [0, 1]. Deux subtilités numériques : la phase globale e^(iπ/3) appliquée aux DEUX amplitudes à la fois laisse Born immuable (écarts mesurés 1.1e-16), mais la phase RELATIVE (tourner SEULEMENT l'amplitude de |1⟩ de e^(iπ/3)) change le ket (écart mesuré 0.8) SANS toucher Born — elle changera la position sur l'équateur de Bloch à la leçon 5. La normalisation dernier mot : Σ P(k) = ⟨ψ|ψ⟩ = 1 pour tout état correctement normalisé (testé sur cinq états).

**Consigne** : implémentez `probabilites(psi)` — renvoie np.array([P₀, P₁]) via la règle de Born (np.vdot avec les kets de base) — et `apres_mesure(psi, k)` — renvoie l'état d'effondrement |k⟩ (k ∈ {0, 1} : les vecteurs de base, pas un tirage).

**Départ** (`ch8_l3_depart.py`) : constantes fournies `KET0 = np.array([1+0j, 0j])`, `KET1 = np.array([0j, 1+0j])`, `PSI_34 = np.array([0.6+0j, 0.8+0j])` (l'ancre 3-4-5), squelettes des DEUX fonctions, zone de tests locale.

**Grille de validation exacte** (6 tests ; les kets locaux du harnais suivent les conventions de la leçon 1)
| Test | Critère |
|---|---|
| 50-50 | `probabilites(kp)` == [0.5, 0.5] à atol 1e-12 près (mesuré 0.5000000000000001 — kp = (k0+k1)/√2 du harnais) |
| état 3-4-5 | `probabilites(PSI_34)` == [0.36, 0.6400000000000001] à atol 1e-12 près ET |Σ − 1| ≤ 1e-12 (mesuré 0.0 : la somme vaut 1.0 PILE) |
| phase globale | `probabilites(np.exp(1j·π/3) · PSI_34)` == `probabilites(PSI_34)` à atol 1e-12 près (mesuré 1.1e-16) — la phase globale est INVISIBLE à Born |
| effondrement exact | `apres_mesure(PSI_34, 0)` == [1, 0] au bit près (array_equal) ET `apres_mesure(PSI_34, 1)` == [0, 1] — l'effondrement CONSTRUIT le vecteur de base, il ne tire rien (le message cite « aucune graine ») |
| normalisation | |Σp − 1| ≤ 1e-12 sur CINQ états figés : PSI_34, sa tournée globale e^(iπ/3), ψrel = 0.6|0⟩ + 0.8·e^(iπ/3)|1⟩, kp, ky du harnais (mesuré ≤ 2.9e-16) |
| phase relative visible | `probabilites(PSI_34R)` == `probabilites(PSI_34)` à atol 1e-12 près (mesuré 1.1e-16) ET max|PSI_34R − PSI_34| ≥ 0.5 (mesuré 0.7999999999999999) — même Born, autre ket : la phase relative CHANGE le ket sans toucher aux probabilités (annonce de l'équateur de Bloch) |

**Indices** :
1. « probabilites(psi) : p_k = abs(np.vdot(basis[k], psi))**2 — vdot conjugue le ket de base (réel ici), le module au carré fait le reste ; renvoie np.array([p0, p1]), pas un tuple. »
2. « apres_mesure(psi, k) est une CONSTRUCTION : k = 0 → np.array([1+0j, 0j]) ; k = 1 → np.array([0j, 1+0j]) — le ket mesure ne se tire PAS au sort, il est argument de la fonction. »
3. « Si ta somme ne fait pas 1, ton état n'est pas normalisé OU ta Born oublie le conjugué — le np.dot brut sur un état complexe casse la somme (la norme disparaît, leçon 1). »

### Leçon 4 — « Hadamard : la porte qui mélange »

**Théorie (~170 mots)** : la porte de Hadamard est la forgeronne des superpositions : H = (1/√2)·[[1, 1], [1, −1]] = [[0.7071067811865475, 0.7071067811865475], [0.7071067811865475, −0.7071067811865475]]. Première action : H|0⟩ = |+⟩ EXACTEMENT (deux composantes égales à 0.7071067811865475 — mesuré au bit) et H|1⟩ = |−⟩ ; appliquée à 3-4-5, elle « mélange » les poids (0.6 + 0.8)/√2 en première composante, (0.6 − 0.8)/√2 en la seconde — le qubit passe de la base de calcul à la base diagonale. Deuxième série d'actions : H@H = I (mesuré 2.220446049250313e-16 — l'aller-retour est l'identité : une double Hadamard annule), HZH = X (mesuré 2.220446049250313e-16 — l'identité de l'interféromètre : H transforme Z en X ; c'est toute la mécanique du Mach-Zehnder résumée en trois produits matriciels), les colonnes sont orthonormales (vdot(c₀, c₀) = 0.9999999999999998, vdot(c₀, c₁) = 0 exactement — le np.vdot de la leçon 1 au service de l'unitarité), et le déterminant |det(H)| = 1 à 1.1e-16 près (det = −1, le signe dépendrait de la convention). Et CHIFFRE la promesse : double_h(psi34) renvoie psi34 à 2.2e-16 près.

**Consigne** : implémentez `hadamard()` — la matrice NumPy 2×2 complexes — et `double_h(psi)` — renvoie H@(H@psi) (l'aller-retour).

**Départ** (`ch8_l4_depart.py`) : squelettes des DEUX fonctions (rappel : facteur 1/√2 OBLIGATOIRE), zone de tests locale (H|0⟩ vs |+⟩, H@H, double_h).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| forme | `hadamard()` == (1/√2)·[[1, 1], [1, −1]] à atol 1e-15 près (les entrées ±0.7071067811865475 mesurées) — shape (2, 2) |
| H|0⟩ = |+⟩ | `H @ k0` == (ket0 + ket1)/√2 à 1e-15 près (mesuré au bit = kp) ET `H @ k1` == (ket0 − ket1)/√2 à 1e-15 près |
| double H = I | max|H@H − I| ≤ 1e-12 (mesuré 2.220446049250313e-16, diagonale mesurée 0.9999999999999998) |
| HZH = X | max|H@Z@H − X| ≤ 1e-12 (mesuré 2.220446049250313e-16) — le message cite l'interféromètre : H convertit Z en X |
| unitarité | max|H†@H − I| ≤ 1e-12 ET colonnes orthonormales via np.vdot (abs(vdot(c0, c1)) ≤ 1e-15 mesuré 0j ; |vdot(c0, c0) − 1| ≤ 1e-12 mesuré 2.2e-16) ET |abs(det(H)) − 1| ≤ 1e-12 (mesuré 1.1e-16) |
| aller-retour | `double_h(psi34)` == psi34 à atol 1e-12 près (mesuré 2.220446049250313e-16) ET `double_h(km)` == km à 1e-12 près — une double Hadamard ne laisse RIEN |

**Indices** :
1. « Facteur OBLIGATOIRE : hadamard() = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2) — sans le 1/√2 ton H@H vaut 2·I (mesuré au contrôle : diagonale 2.0) et la « porte » n'est plus unitaire. »
2. « double_h(psi) = hadamard() @ (hadamard() @ np.asarray(psi, dtype=complex)) — @ explicite, dans cet ordre (la matrice de gauche s'applique en dernier). »
3. « L'unitarité check : les COLONNES de H comme VECTEURS — np.vdot(H[:, 0], H[:, 1]) doit valoir 0 EXACTEMENT et np.vdot(H[:, 0], H[:, 0]) ≈ 1 — le produit scalaire conjugué de la leçon 1 à l'œuvre, encore. »

### Leçon 5 — « La sphère de Bloch : un qubit en deux angles »

**Théorie (~180 mots)** : tout état pur UN qubit se rédige en deux angles : |ψ(θ, φ)⟩ = cos(θ/2)·|0⟩ + e^(iφ)·sin(θ/2)·|1⟩ — θ ∈ [0, π] (la latitude polaire), φ ∈ [−π, π] (la longitude). La correspondance géométrique calculable est le trio des VALEURS MOYENNES : x = Re⟨ψ|X|ψ⟩, y = Re⟨ψ|Y|ψ⟩, z = Re⟨ψ|Z|ψ⟩ (formule implémentée : x = 2·Re(conj(α)·β) etc., équivalent à 2.2e-16), et le théorème : ⟨σ⟩ = (sin θ cos φ, sin θ sin φ, cos θ) — l'état EST un point de la sphère (norme 1.0 exactement, mesurée). Vérifier l'ancrage : θ = 0 → |0⟩, ⟨σ⟩ = (0, 0, 1) ; θ = π/2, φ = 0 → |+⟩ avec ⟨σ⟩ = (1.0, 0.0, 2.2e-16) ; θ = π/2, φ = π/2 → |y+⟩, ⟨σ⟩ = (6.1e-17, 1.0, 2.2e-16) : la phase RELATIVE (φ) commande LA LONGITUDE. Et la mesure s'y lit EN LIGNE DROITE : P₀ = cos²(θ/2) = (1 + z)/2 — à θ = π/3 (notre ancre) : P₀ = 0.7500000000000001, P₀ − (1+z)/2 = 0.0 exactement. Le φ défile sur l'ÉQUATEUR : à θ = π/2, (x, y) = (cos φ, sin φ) (mesuré à π/6 = (0.8660254037844386, 0.4999999999999999)) et z ≈ 2.2e-16 — la phase relative déplace le point SUR l'équateur SANS toucher à Born (c'est la renaissance géométrique du test de la leçon 3).

**Consigne** : implémentez `etat_bloch(theta, phi)` — le ket complexe [cos(θ/2), e^(iφ)·sin(θ/2)] — et `sigma_bloch(ket)` — renvoie (Re⟨ψ|X|ψ⟩, Re⟨ψ|Y|ψ⟩, Re⟨ψ|Z|ψ⟩) via np.vdot et TES Pauli de la leçon 2.

**Départ** (`ch8_l5_depart.py`) : `pauli_x`, `pauli_y`, `pauli_z` à recopier (leçon 2), squelettes des DEUX fonctions, zone de tests locale (les trois axes, P₀ à θ = π/3).

**Grille de validation exacte** (6 tests ; Pauli recopiées du depart, définies dans le harnais)
| Test | Critère |
|---|---|
| base polaire | `etat_bloch(0.0, 0.4)` == (1, 0) à atol 1e-15 près ET norme ⟨ψ|ψ⟩ = 1 (atol 1e-12) pour les trois états figés (0, 0.4), (π/3, π/4), (2.1, −0.5) (mesuré ≤ 2.2e-16) |
| axes canoniques | `sigma_bloch(etat_bloch(π/2, 0))` == (1, 0, 0) à atol 1e-12 près (mesuré (1.0, 0.0, 2.22e-16)) ET `sigma_bloch(etat_bloch(π/2, π/2))` == (0, 1, 0) à atol 1e-12 près (mesuré (6.1e-17, 1.0, 2.22e-16)) — la coordonnée y est l'empreinte de la phase relative |
| z et probabilité | z == cos θ (atol 1e-12) ET P₀ == (1 + z)/2 == cos²(θ/2) (atol 1e-12) sur les trois états figés (π/3, π/4), (2.1, −0.5), (π/2, 0) (à π/3 : P₀ = 0.7500000000000001, P₀ − (1+z)/2 = 0.0 exactement) |
| norme de σ | |‖sigma_bloch(ket)‖ − 1| ≤ 1e-12 sur quatre états figés (π/2, π/6), (π/3, π/4), (2.1, −0.5), (0.7, 2.0) (mesuré 0.0 ou 2.2e-16 — tout état pur vit SUR la sphère) |
| équation de Bloch (oracle) | sigma_bloch == formules directes (2·Re(conj α·β) style, c'est-à-dire (sin θ cos φ, sin θ sin φ, cos θ)) : écart max ≤ 1e-12 sur (π/3, π/4) et (2.1, −0.5) (mesuré 2.22e-16) — le message cite « ⟨σ⟩ = (sin θ cos φ, sin θ sin φ, cos θ) » |
| équateur | ket(π/2, φ) : (x, y) == (cos φ, sin φ) à atol 1e-12 près ET |z| ≤ 1e-12 pour φ ∈ {π/6, π/2, 5π/4} (mesuré 2.2e-16 en z à π/6) — la phase relative défile |

**Indices** :
1. « etat_bloch(theta, phi) : np.array([np.cos(theta/2) + 0j, np.exp(1j*phi) * np.sin(theta/2)]) — la phase relative e^(iφ) est sur L'AMPLITUDE DE |1⟩, pas ailleurs. »
2. « sigma_bloch(ket) : m = P @ ket puis s = np.vdot(ket, m).real — la partie réelle du produit conjugué ; x/y/z respectivement pour X/Y/Z. »
3. « Si (x, y) ne suit pas (cos φ, sin φ) à θ = π/2, ta phase e^(iφ) est peut-être sur la mauvaise amplitude (ou conjuguée) — le pôle nord (θ = 0) ne voit RIEN de la longitude, l'équateur TOUT. »

### Mini-défi — « Le qubit observé de bout en bout »

**L'histoire** : tu as le langage (L1), les opérateurs (L2), la mesure (L3), la porte (L4), la géométrie (L5). Il reste à assembler le TABLEAU DE BORD complet : le qubit θ = π/3, φ = π/4 observé de bout en bout — le ket, les probabilités de Born, le trio de Bloch, la norme, et les DEUX états d'effondrement.

**Consigne** : recopiez `pauli_x`, `pauli_y`, `pauli_z` (leçon 2), `hadamard` (optionnelle pour l'aller-retour, pas requise), `etat_bloch` et `sigma_bloch` (leçon 5) ; implémentez `qubit_observe(theta=THETA_DEFI, phi=PHI_DEFI)` (constantes IMPOSÉES : THETA_DEFI = math.pi/3 ≈ 1.0471975511965979, PHI_DEFI = math.pi/4 ≈ 0.7853981633974483). Renvoie le dictionnaire de NEUF valeurs :

```python
resultat = {
    "ket":      …,  # le vecteur complexe [α, β] (np.array de 2, exactement etat_bloch(θ, φ))
    "p0":       …,  # probabilité de Born P₀ = |α|²  (via np.vdot ou abs(α)²)
    "p1":       …,  # probabilité de Born P₁ = |β|²
    "x":        …,  # Re⟨ψ|X|ψ⟩ (ton sigma_bloch)
    "y":        …,  # Re⟨ψ|Y|ψ⟩
    "z":        …,  # Re⟨ψ|Z|ψ⟩
    "norme":    …,  # ‖(x, y, z)‖ (la racine de la somme des carrés)
    "mesure0":  …,  # l'état d'effondrement pour k = 0 : |0⟩ au bit
    "mesure1":  …,  # l'état d'effondrement pour k = 1 : |1⟩ au bit
}
```

**Théorie (~170 mots)** : les neuf cases TENTENT la même histoire. Le ket α = cos(π/6) = 0.8660254037844387, β = e^(iπ/4)·0.49999999999999994 = 0.35355339059327373 + 0.3535533905932737i ; les probabilités de Born : P₀ = 0.7500000000000001, P₁ = 0.24999999999999994, Σ = 1.0 PILE (mesuré somme − 1 = 0.0). Les coordonnées de Bloch : x = sin(π/3)·cos(π/4) = √6/4 = 0.6123724356957945, y = sin(π/3)·sin(π/4) = √6/4 = 0.6123724356957945 (x = y ! la longitude π/4 est la diagonale du secteur), z = cos(π/3) = 0.5000000000000002 — norme = 1.0 PILE, et la SUTURE Born-Bloch : P₀ − (1+z)/2 = 0.0 EXACTEMENT. Les états d'effondrement : mesure0 = [1, 0] et mesure1 = [0, 1] au bit près — la mesure CONSTRUIT, elle ne tire pas. Le miroir de cohérence : à φ + π, x/y RENVERSÉS (−0.6123724356957946, −0.6123724356957945 — écart au miroir 1.1e-16) contre z IMMUABLE et P₀ IMMUABLE : la phase relative déplace le point sur l'équateur SANS toucher aux probabilités de Born — dix mots qui résument tout le chapitre.

**Grille de validation exacte** (8 tests ; ORACLE indépendant : les NEUF valeurs re-calculées par la suite via formules trigonométriques directes puis via np.vdot)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 9 clés {"ket", "p0", "p1", "x", "y", "z", "norme", "mesure0", "mesure1"}, toutes non None |
| ket exact | `qubit_observe()["ket"]` == [0.8660254037844387 + 0j, 0.35355339059327373 + 0.3535533905932737j] à atol 1e-12 près sur les quatre réels (mesuré au bit : α = cos(π/6), β = e^(iπ/4)·sin(π/6)) |
| Born | « p0 » == 0.7500000000000001 à atol 1e-12 près ET « p1 » == 0.24999999999999994 à atol 1e-12 près ET |p0 + p1 − 1| ≤ 1e-12 (mesuré 0.0 : Σ = 1.0 PILE) |
| sigma | « x » == √6/4 = 0.6123724356957945 (atol 1e-12) ET « y » == 0.6123724356957945 (idem) ET « z » == 0.5 à atol 1e-12 près (mesuré 0.5000000000000002) |
| norme + suture Born-Bloch | |« norme » − 1| ≤ 1e-12 (mesuré 0.0) ET |P₀ − (1+z)/2| ≤ 1e-12 (mesuré 0.0 EXACTEMENT) — le ket DE LA DICT et son trio de Bloch racontent la même chose |
| effondrement | « mesure0 » == [1, 0] au bit près (array_equal sur les 2 complexes) ET « mesure1 » == [0, 1] ET leurs normes ⟨m|m⟩ = 1 à 1e-12 près — l'effondrement est CONSTRUIT, jamais tiré (le message cite « aucune graine ») |
| oracle croisé via vdot | recomposé : sig = (Re vdot(ket, X@ket), Re vdot(ket, Y@ket), Re vdot(ket, Z@ket)) depuis le ket DE LA DICT avec les Pauli recopiées : écart max ≤ 1e-12 sur les trois (mesuré 1.1e-16) |
| miroir φ+π | `qubit_observe(THETA_DEFI, PHI_DEFI + math.pi)` : |x_m + x| ≤ 1e-12 et |y_m + y| ≤ 1e-12 (mesuré 1.1e-16/0.0), |z_m − z| ≤ 1e-12 ET |P₀m − P₀| ≤ 1e-12 — la phase relative déplace SUR L'ÉQUATEUR, Born reste IMMUABLE |

**Console de succès** : « Chapitre 8 validé 🎉 — le qubit θ = π/3, φ = π/4 est OBSERVÉ de bout en bout : ket = 0.8660·|0⟩ + (0.3536 + 0.3536i)·|1⟩, Born P₀ = 0.7500000000000001, P₁ = 0.24999999999999994 (Σ = 1.0 pile), Bloch (x, y, z) = (√6/4, √6/4, 0.5000000000000002) — norme = 1.000000 et P₀ = (1+z)/2 à 0.0 d'écart : le LANGAGE (amplitudes, conjugaison, Born) et la GÉOMÉTRIE (sphère) sont cousus. L'effondrement est construit, pas tiré — aucune graine. Prochaine étape : le Ch. 9 — Équations aux dérivées partielles (chaleur, onde, condition CFL). »

**Console d'échec (défi)** : « la SUTURE Born-Bloch ne tient pas : P₀ = (1 + z)/2 doit être vérifié à 0.0 d'écart (P₀ = cos²(θ/2) ET z = cos θ). Si ton z vaut ~0.4 ou ta P₀ ~0.75 sans cohérence, ton dictionnaire a probablement été ÉCRASÉ à la main au lieu d'être calculé — passe par etat_bloch(THETA_DEFI, PHI_DEFI) puis sigma_bloch : les valeurs découlent l'une de l'autre, elles ne se recopient pas. » ; « les coordonnées ne se recoupent pas avec ⟨ψ|σ|ψ⟩ : re-calcule x/y/z depuis LE KET de ton dict (np.vdot(ket, P @ ket).real avec les Pauli recopiées). Si ton x ne vaut pas √6/4 = 0.6123724356957945, ta phase e^(iφ) est peut-être conjuguée ou sur la mauvaise amplitude — et le miroir φ+π DOIT renverser (x, y) sans toucher z ni P₀. »

**Indices** :
1. « Recopie tes outils : etat_bloch + sigma_bloch (leçon 5) et pauli_x/y/z (leçon 2) — qubit_observe ne réinvente RIEN : ket = etat_bloch(theta, phi) ; les autres valeurs découlent. »
2. « norme = np.sqrt(x**2 + y**2 + z**2) — elle doit être 1.0 pour un état pur ; si elle s'écarte, ton z n'est pas cos θ (vérifie theta/2 dans etat_bloch PAS theta). »
3. « mesure0/1 sont les VECTEURS DE BASE au bit : np.array([1+0j, 0j]) et np.array([0j, 1+0j]) — construits, pas tirés : la mesure CONSULTE les probabilités, elle ne lance pas de dé. »

## 3. Labo « Sphère de Bloch en direct » (`labo_type: "bloch"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-7 : jamais le code de l'apprenant). Débloqué dès la **leçon 4** (`estDeverrouillee("l4")`). Soulèvement du worker inchangé (aucune branche Python nouvelle — tout le contenu du chapitre reste NumPy complex pur).

**Contrôles (inspecteur** — `#inspecteur-8`)** :
| Contrôle | Bornes / valeurs | Effet |
|---|---|---|
| θ (curseur `r-theta-bloch`) | [0, 3.14159], pas 0.01, défaut 1.0472 (π/3) | l'angle polaire — la latitude de l'état |
| φ (curseur `r-phi-bloch`) | [−3.14159, 3.14159], pas 0.01, défaut 0.7854 (π/4) | la phase relative — la longitude (l'équateur) |
| projections (case `cb-proj-bloch`, défaut ON) | superpose les projections en tirets (vers l'axe Z et vers l'équateur) | rendre P₀ = (1+z)/2 visible |

**Noyau unique (JS, référence — tout est original, mêmes conventions que le défi/leçons)** :
- **ket de référence** : α = cos(θ/2), β = e^(iφ)·sin(θ/2) (JS : [Math.cos(theta/2), complexe — stocké en 4 réels {re, im} ; les valeurs au défaut (π/3, π/4) collent aux ancres Python : α ≈ 0.8660254037844387, β ≈ 0.35355339059327373 + 0.3535533905932737i) ; P₀ = α² = 0.7500000000000001 attendu (le pont Python↔JS confirmé bit à bit au Ch. 6-7, même protocole).
- **⟨σ⟩ identique** : x = 2·Re(conj(α)·β) = sin θ cos φ, y = 2·Im(conj(α)·β)* ... (formule identique à la leçon 5 : (sin θ cos φ, sin θ sin φ, cos θ)) ; console : norme affichée 1.000000 (à ~1e-15 près) et P₀ == (1+z)/2 vérifié en direct (affichage de l'écart, attendu 0.0).
- **zone principale** : la SPHÈRE wireframe (projection orthographique ; depth cueing par alpha deux tons — faces arrière ~0.28, avant ~0.72) : 2 cercles de latitude (z = ±0.5, périmètres gris) + 6 méridiennes (repère tous les 30°) apparaissant en deux teintes, les axes X/Y/Z étiquetés (petites étiquettes portées au bout des axes), la FLÈCHE D'ÉTAT BLEUE `#6fb7ff` de l'origine au point (x, y, z), bout du vecteur marqué (disque plein), le point de départ |0⟩ (pôle nord) repéré.
- **projections (case)** : du bout du vecteur, un tiret jusqu'à (x, y, 0) (le plan équatorial) puis un tiret de ce pied à l'origine ; un tiret horizontal du bout vers l'axe Z à la hauteur z — la lecture visuelle de P₀ = (1+z)/2. TEINTES en tireté gris ; marqueur z sur l'axe.
- **glisser (exigence mission « 3D interactive »)** : mousedown/move sur la zone → rotation de la caméra : 1er mouvement = YAW autour de l'axe Bloch Z (la longitude de vue), 2e = TANGAGE (inclinaison de la vue ; borné ±1.4 rad) ; **les curseurs θ/φ figurent l'état**, PAS la vue : la vue est un ÉTAT DE CAMÉRA séparé, conservé dans `etat.labo8.vyaw` / `etat.labo8.vpitch`, convention : `etat.labo8 = { theta: Math.PI/3, phi: Math.PI/4, proj: true, vyaw: 0.0, vpitch: 0.55 }` — vue par défaut légèrement au-dessus de l'équateur pour voir la 3D ; projection réimposée à chaque frame.
- **console pédagogique (bloc D)** : α/β (complexes, 4 décimales), |α|²+|β|² = 1.000000 ; P₀/P₁ (Born — CALCULÉES affichées, aucune graine), (x, y, z) de Bloch, norme, l'écart P₀ − (1+z)/2 (attendu 0.0) ; la note : « la mesure EST le calcul des probabilités de Born — le panneau affiche P₀/P₁, jamais un tirage ».

⚠️ Cas extrêmes couverts : θ = 0 (pôle nord : longitude dégénérée — le point ne bouge pas, la console affiche ⟨σ⟩ = (0, 0, 1) et φ l'ignora), θ = π (pôle sud, ⟨σ⟩ = (0, 0, −1)), φ = ±π, tangage borné : la rotation au glisser NE peut PAS retourner le pôle ; aucune NaN (les formules trigonométriques bouchent tout). Les labos Ch. 1-7 restent intacts et récupérables.

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 8, titre: "Bases de la mécanique quantique", json: "../content/lecons_ch08.json", labo: "bloch" }`.
- SOURCES : ajout de `r.wiki-bloch`, `r.wiki-pauli`, `r.wiki-qubit`, `r.wiki-braket`, `r.wiki-postulats`, `r.ibm-bqi` (les trois `r.mit-804`, `r.preskill`, `r.aaronson` déjà définis).
- État : `etat.labo8 = { theta: Math.PI/3, phi: Math.PI/4, proj: true, vyaw: 0.0, vpitch: 0.55 }` (défauts ; le défaut d'état coïncide avec l'ancre du défi).
- `majModesLabo()` à 8 voix : un seul `#inspecteur-N` visible ; message de déblocage « dès la leçon 4 ».
- `dessiner()` : dispatch `bloch` → `dessinerBloch()`.
- `initLabo8()` : cache les contrôles, greffe `input`/`change` + glisser (mousedown/mousemove/mouseup + touch), restauration depuis `etat.labo8`.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-8` après `#inspecteur-7` (curseurs `r-theta-bloch` (0–3.14159, pas 0.01, défaut 1.0472), `r-phi-bloch` (−3.14159–3.14159, 0.01, 0.7854), case `cb-proj-bloch`, note `.labo-note` « l'écart P₀ − (1+z)/2 et la norme 1.000000 s'affichent en direct ; la mesure EST Born, jamais un tirage ») ; pied de page « Étape 11 : 8 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-8` (marge/label/range, règle `#labo-affichages`).

## 5. Critères d'acceptation Étape 11 (code)

1. Le chapitre 8 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 7.
2. Les 5 leçons jouables : départs, sandbox, ancres déterministes DEVANT NUMPY COMPLEX (kets au bit, Pauli au bit, Born 3-4-5 = (0.36, 0.6400000000000001, Σ = 1.0 pile), Hadamard à 2.22e-16, Bloch (√6/4, √6/4, 0.5000000000000002) à θ = π/3, φ = π/4), messages pédagogiques conditionnels (le np.dot SANS conjugué cassé par le test de norme, le Y symétrie inversée cassée par l'hermiticité, l'état d'effondrement tiré au sort raté par le test « construction », l'Hadamard sans 1/√2 raté par H@H = I, le dictionnaire ÉCRASÉ cassé par la suture P₀ = (1+z)/2 et le miroir φ+π).
3. Laboratoire « Sphère de Bloch en direct » : wireframe 3D (2 latitudes + 6 méridiennes, alpha deux tons), flèche d'état BLEUE #6fb7ff + point du bout, axes X/Y/Z étiquetés, projections en tirets (case ON) ; glisser 3D interactif (yaw libre + tangage borné ±1.4) ; curseurs θ ∈ [0, 3.14159] (pas 0.01, défaut 1.0472), φ ∈ [−3.14159, 3.14159] (0.01, 0.7854) ; console α/β/|ψ|², P₀/P₁ Born CALCULÉES (aucune graine), ⟨σ⟩, norme 1.000000, écart P₀ − (1+z)/2 ; les labos Ch. 1-7 restent intacts et récupérables.
4. `python3 tools/selftest_ch08.py` : 100 % des tests avec les références + 2 contrôles négatifs probants (« UNITAIRE » sur la leçon 4 — un Hadamard SANS le facteur 1/√2 (le message de l'échec porte le mot « UNITAIRE ») ; « ÉCRASÉ » sur le défi — un dict cousu main incohérent avec P₀ = (1+z)/2).
5. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 8 (les 6 nouveaux ids HTTP 200 au 2026-11-10, titres conformes).
6. Aucune graine aléatoire dans le contenu du chapitre (le postulat de la mesure est rendu par le CALCUL de Born et la CONSTRUCTION de l'état d'effondrement ; les « mesures » de la grille sont des consultations, pas des tirages).
7. Total du prototype après Étape 11 : **294 tests unitaires** (256 + 38 du Ch. 8) + **15 contrôles négatifs probants** (13 + 2).
