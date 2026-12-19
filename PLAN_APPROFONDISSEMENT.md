# PLAN_APPROFONDISSEMENT.md — Étape B

> **Plan de réécriture pédagogique des 16 chapitres**, issu de `AUDIT.md` (étape A).
> **Aucun contenu n'est modifié par ce document.** Les modifications de contenu commenceront à l'étape C, après validation conjointe de ce plan et du chapitre pilote.
> Date : 19 décembre 2026.

---

## 1. Objet, public et principes

### 1.1 Objet
Faire passer les 16 chapitres d'une **synthèse experte orientée résultats numériques** à un **cours complet pour débutant**, en conservant :
- les notions, conventions et ancres numériques existantes ;
- les laboratoires et le système de validation (sauf besoin démontré et signalé avant toute modification) ;
- la traçabilité vers `RESSOURCES.md` et `INTEGRATION.md` ;
- l'architecture de l'application.

### 1.2 Public
Débutant complet : lycéen, étudiant, autodidacte, personne en reconversion. **Aucun prérequis** n'est supposé au départ, hormis l'usage courant d'un ordinateur. Toute notion mathématique ou informatique nécessaire est soit rappelée dans une capsule, soit renvoyée à la leçon antérieure qui l'a introduite.

### 1.3 Principes pédagogiques directeurs
1. **Partir du problème avant de poser la formule** : chaque leçon ouvre par une question concrète ou une situation physique (« Pourquoi »).
2. **Poser les prérequis explicitement** : liste en tête de leçon + renvois cliquables/identifiés vers les leçons antérieures + rappel court si nécessaire.
3. **Donner une intuition avant le formalisme** : schéma mental, expérience de pensée, cas dégénéré simple.
4. **Définir rigoureusement** : notations, domaines de validité, hypothèses.
5. **Démontrer pas à pas** : aucune formule importante n'est seulement « donnée » ; les étapes de calcul sont numérotées.
6. **Fournir au moins deux exemples résolus par chapitre** (un exemple direct et un exemple piège), entièrement calculés.
7. **Nommer les erreurs fréquentes** : cause, manifestation, remède.
8. **Faire le pont maths → informatique** : pseudo-code lisible (style AlgoBox), algorithme, coût, stabilité numérique, puis implémentation Python/NumPy.
9. **Vérifier la compréhension** : 3 à 5 questions de vérification par leçon ou fin de chapitre, avec réponses justifiées.
10. **Proposer des exercices progressifs** : 3 niveaux (échauffement, application, approfondissement), indices gradués et corrigés.
11. **Terminer par un récapitulatif** : points clés, formules utiles, liens avec la suite.
12. **Exigence CS** : compter les opérations, définir la complexité, discuter stabilité/précision, énoncer les contrats de validation.

### 1.4 Contraintes de rédaction
- **Traçabilité** : chaque élément théorique ou méthode doit s'appuyer sur une ressource de `RESSOURCES.md` ; aucune ressource inventée, aucune URL ajoutée sans vérification et validation.
- **Licences** : reformulation originale en français ; aucun copier-coller de contenu protégé ; exercices et corrigés originaux.
- **Présentation** : mise en page académique (sections numérotées, encadrés, définitions, théorèmes, exemples), symboles mathématiques lisibles via LaTeX/KaTeX, typographie et polices agrandies pour une lecture confortable.
- **Signalement préalable** : toute modification d'architecture, de laboratoire, de schéma JSON ou de test de validation est signalée à l'utilisateur avant d'être effectuée.

---

## 2. Gabarit standard d'une leçon approfondie

Chaque leçon existante (`l1` à `l5` et `minidefi`) sera réécrite selon le gabarit suivant. Les champs existants `theorie_html`, `consigne`, `sources`, `hints` sont conservés dans un premier temps pour éviter toute modification de schéma ou de rendu.

### 2.1 Structure interne de `theorie_html`

1. **En-tête de leçon** — titre lisible, objectif formulé en compétence (« À la fin de cette leçon, tu sauras… »).
2. **Prérequis** — deux à quatre points, chacun renvoyant à une leçon précise ou à une capsule de rappel ; vocabulaire vérifié.
3. **Pourquoi ?** — motivation concrète et question directrice.
4. **Intuition** — image, schéma simple (HTML/SVG léger), cas particulier.
5. **Définition** — encadré rigoureux : symboles, unités, hypothèses.
6. **Raisonnement pas à pas** — dérivation numérotée, étapes justifiées.
7. **Exemple résolu n° 1** — application directe entièrement détaillée.
8. **Exemple résolu n° 2** — cas piège ou variante, avec vérification.
9. **Erreurs fréquentes** — tableau ou liste : erreur → pourquoi → comment l'éviter.
10. **Du maths à l'informatique (AlgoBox / pseudo-code)** — algorithme en pseudo-code, coût en opérations, stabilité numérique, puis correspondance Python/NumPy.
11. **Questions de vérification** — 3 à 5 questions courtes avec corrigé repliable (`<details>`).
12. **Exercices progressifs** — niveau 1 (échauffement), niveau 2 (application), niveau 3 (approfondissement), avec indices gradués et corrigé repliable.
13. **Récapitulatif** — 5 à 8 points clés et phrase de liaison vers la leçon suivante.

La consigne de code existante (`consigne`) devient l'**exercice d'application informatique** de la leçon, explicitement rattachée au niveau 2/3 ; les tests existants restent la validation.

### 2.2 Indices (`hints`)
Les trois indices existants sont réinterprétés en progression :
- **Indice 1** : piste conceptuelle (question à se poser, raisonnement) ;
- **Indice 2** : méthode ou schéma d'algorithme sans code complet ;
- **Indice 3** : fragment ciblé ou formule locale, jamais la fonction entière recopiée.

### 2.3 Mini-défi
- Énoncé autonome et lisible, conventions numériques explicites (ordre des mises à jour, tolérance, taille des données).
- Prérequis de fonctions explicitement listés.
- Indices gradués (même logique 1/2/3).
- Récapitulatif de ce qui est évalué et de pourquoi.

### 2.4 Niveau chapitre
- **Objectif** réécrit en objectifs d'apprentissage (2 à 4 puces), au lieu d'une liste de résultats numériques.
- **Carte des prérequis** en tête du chapitre (chapitres et leçons nécessaires).
- **Récapitulatif de chapitre** en fin de chapitre : synthèse, formulaire, erreurs à éviter, liens vers la suite.
- **Mini-évaluation de fin de chapitre** (questions de vérification transversales + un exercice de synthèse).

---

## 3. Format, mise en page et impacts techniques signalés

### 3.1 Ce qui peut être fait sans changer l'architecture
- Tout le contenu pédagogique supplémentaire peut être placé dans `theorie_html` (HTML structuré), `consigne`, `hints` et `sources`.
- Les encadrés, sections, tableaux et blocs repliables (`<details>`) sont du HTML standard rendu par la zone de leçon existante.
- Les formules utilisent les délimiteurs déjà pris en charge par KaTeX (`$...$`, `$$...$$`). Contrôle à faire au pilote : rendu correct des formules complexes et des `<details>`.

### 3.2 Modifications signalées avant l'étape C (à valider)
1. **CSS uniquement** (`app/styles.css`) : ajout de classes de mise en page académique (encadrés « Définition », « Exemple », « Erreur fréquente », « Récapitulatif », blocs questions/exercices), augmentation contrôlée de la taille de lecture et de l'interligne, styles de titres de sections. Aucune modification de logique.
2. **Aucun changement de schéma JSON prévu** pour le pilote. Si l'ajout de champs structurés (`prerequis`, `quiz`, `exercices`) s'avérait nécessaire pour l'ergonomie, il faudrait modifier `app/app.js` et les tests de contenu : ce serait signalé et validé séparément.
3. **Aucune modification des laboratoires de simulation** prévue.
4. **Tests de validation** : maintenus tels quels par défaut. Deux points nécessiteront une décision explicite lors de la réécriture du chapitre concerné :
   - **Ch. 5** : la convention de mise à jour de la position dans le mini-défi (ancienne vitesse) doit être enseignée et cohérente avec les leçons ; si les tests imposent une convention, elle sera nommée et démontrée, sans changer les tests.
   - **Ch. 8** : correction de la formule illisible de L5 et de l'objectif ; a priori sans impact sur les tests, à vérifier avant de modifier.

### 3.3 Conventions de rédaction
- Numérotation des sections par leçon : 1. Prérequis, 2. Pourquoi, 3. Intuition, 4. Définition, 5. Méthode, 6. Exemples, 7. Erreurs, 8. Algorithme, 9. Vérification, 10. Exercices, 11. Récapitulatif (adaptable si une section est vide, mais les 11 critères doivent être adressés).
- Pseudo-code : convention unique et lisible (`Fonction nom(args)`, `Pour i de 1 à n faire`, `Fin Pour`, `Retourner`), coût indiqué en fin d'algorithme.
- Unités et notations : constantes explicitées (ħ, G, ε, θ…), conventions de signe annoncées.
- Ton : direct, tutoiement cohérent avec le contenu existant (« tu »), sans jargon non défini.

---

## 4. Trous de ressources et décisions à prendre

Les lacunes relevées dans `AUDIT.md` §4.2 restent ouvertes. Proposition de traitement :

| Trou | Chapitres concernés | Traitement proposé | Statut |
|---|---|---|---|
| Python / NumPy débutant | 4, 13, 14, 15 | Capsule interne « Premiers pas Python/NumPy » + ajout d'une ressource débutant vérifiée dans `RESSOURCES.md` | Ressource à valider |
| Nombres complexes | 1, 8, 10, 11, 16 | Capsule de rappel (forme algébrique, conjugué, module, argument, exponentielle complexe) + ressource dédiée | Ressource à valider |
| Calcul différentiel / intégral de base | 2, 3, 5, 9 | Rappels ciblés (fonction, limite, continuité, dérivée, intégrale) en s'appuyant sur les ressources MIT déjà cataloguées + capsule interne | Existant à relier, capsule à rédiger |
| Probabilités et statistiques de base | 12 | Capsule « variable aléatoire, espérance, variance, échantillonnage, TCL » + ressource dédiée | Ressource à valider |
| Séries de Fourier / EDP | 9, 10 | Capsule « modes de Fourier et conditions aux bords » + ressource dédiée | Ressource à valider |
| Pseudo-code / AlgoBox | Tous | Convention interne de pseudo-code (aucune ressource externe indispensable) ; si AlgoBox est exigé, ajouter une ressource officielle vérifiée | Décision utilisateur |
| Exercices gradués et corrigés | Tous | Contenus originaux rédigés dans chaque chapitre (aucune ressource externe nécessaire) | À produire |
| Sources francophones de synthèse | 9 à 16 | Signaler les chapitres où les sources principales sont EN ; ajouter une ressource FR si l'utilisateur le souhaite | À valider |

**Règle** : aucune URL ne sera inventée ni ajoutée à `RESSOURCES.md` sans vérification HTTP et validation. Tant qu'un trou n'est pas comblé par une ressource validée, la capsule interne s'appuie uniquement sur les ressources existantes et le plan le signale.

---

## 5. Plan détaillé par chapitre

Pour chaque chapitre : objectif reformulé, prérequis à poser, notions à démontrer, exemples résolus, erreurs fréquentes, volet algorithmique/CS, vérification et exercices, récapitulatif, et points de vigilance. Les numéros de priorité sont ceux de l'audit.

### 5.1 Chapitre 2 — Calcul différentiel et séries de Taylor *(priorité 1, pilote étape C)*

- **Objectif réécrit** : comprendre ce qu'est une dérivée comme limite, construire un polynôme de Taylor, majorer l'erreur de troncature et choisir un pas `h` qui équilibre troncature et arrondi.
- **Prérequis à poser** : fonction d'une variable, variable réelle, limite intuitivement, continuité, dérivée comme taux de variation ; notation `f(x)`, `f'(x)`, factorielle. Capsule de rappel au début de L1.
- **Notions à démontrer / construire** :
  - définition de la dérivée par la limite, puis dérivation du schéma centré **à partir du développement de Taylor** (la dérivation est placée en L1 avec renvoi à L2, ou reportée après L2 : à harmoniser) ;
  - construction des coefficients de Taylor `f^{(k)}(0)/k!` à partir de l'idée d'égaler dérivées successives en 0 ;
  - reste de Lagrange : énoncé, hypothèses, interprétation, exemple de majoration sur `exp` et `sin` ;
  - erreur totale = troncature + arrondi : asymptotiques, minimum, choix de `h`.
- **Exemples résolus (≥ 2)** : (1) dérivée centrée de `cos` en `π/2` à la main et comparaison du ratio d'erreur quand `h` est divisé par 10 ; (2) développement de `exp` à l'ordre 4 et majoration du reste sur `[0,1]` ; (3) lecture d'un tableau d'erreurs vs `n` pour identifier le plancher machine.
- **Erreurs fréquentes** : oublier le `2h` ; confondre schéma avant/centré ; croire qu'un `h` plus petit améliore toujours l'erreur ; confondre `n` (ordre) et nombre de termes ; mauvais signe dans `sin`.
- **Algorithme / CS** : pseudo-code `derivee_num`, `taylor_exp`, `taylor_sin`, `borne_reste_exp` ; coût O(1) par évaluation pour la dérivée, O(n) pour le polynôme ; stabilité : erreur d'arrondi `ε/h`, erreur de troncature `h²` ; schéma de Horner mentionné pour l'évaluation.
- **Vérification** : QCM/formules courtes (définition de la dérivée, ordre du schéma centré, condition de validité de Taylor, signe de l'erreur d'arrondi).
- **Exercices progressifs** :
  - N1 : calculer une dérivée centrée à la main, reconnaître un développement de Taylor ;
  - N2 : implémenter `derivee_num` et `taylor_sin` (consigne existante) ;
  - N3 : retrouver l'ordre observé par le ratio expérimental, choisir `h` optimal, justifier le plancher.
- **Récapitulatif** : définition, formule de Taylor + reste, tableau des erreurs, algorithme, piège du compromis `h`.
- **Vigilance** : ne pas introduire Taylor avant d'avoir défini fonction/limite/dérivée ; conserver les ancres numériques et les tests existants.

### 5.2 Chapitre 1 — Algèbre linéaire pour la physique *(priorité 2)*

- **Objectif réécrit** : comprendre ce qu'est un vecteur, une matrice comme transformation, une valeur propre, un produit hermitien et une itération linéaire ; savoir les calculer à la main et en NumPy.
- **Prérequis à poser** : coordonnées, théorème de Pythagore, trigonométrie de base ; **nombres complexes** (conjugué, module, forme algébrique) avant L4 ; matrice 2×2 et produit matrice-vecteur.
- **Notions à construire** : définition de la linéarité et lien avec les colonnes ; définition explicite du **cisaillement** (matrice et effet) ; équation `Av = λv`, calcul des valeurs propres 2×2 via trace/déterminant/discriminant ; démonstration de `x_k = c1 λ1^k v1 + c2 λ2^k v2` sous hypothèse de diagonalisation ; définition soignée du produit hermitien et de la matrice hermitienne.
- **Exemples résolus** : (1) norme et produit scalaire de (3,4) et (1,0), interprétation de l'angle ; (2) rotation et cisaillement appliqués à un carré unité ; (3) diagonalisation complète de la matrice du mini-défi `[[1.02, 0.30], [0.10, 0.95]]` ; (4) produit hermitien de deux vecteurs complexes et vérification `‖v‖² ≥ 0`.
- **Erreurs fréquentes** : lignes vs colonnes dans `np.linalg.eig` ; `@` vs `*` ; vecteur propre non normalisé ; conjuguer le mauvais argument dans le produit hermitien ; croire que toute matrice est diagonalisable ; oublier que `λ` complexe peut exister.
- **Algorithme / CS** : pseudo-code norme, produit scalaire, produit hermitien, application matrice-vecteur, itération ; coûts O(n), O(n²), O(k·n²) ; test par résidu `‖Av−λv‖` et stabilité numérique ; mention de `eigh` pour matrices symétriques.
- **Vérification** : questions de calcul et de lecture géométrique (effet d'une matrice, signe de `λ`, résidu).
- **Exercices progressifs** : N1 calculs à la main (norme, produit scalaire, cisaillement) ; N2 implémentation des consignes existantes ; N3 preuve de la décomposition spectrale 2×2 et cas non diagonalisable / hermitien.
- **Récapitulatif** : tableau des opérations + interprétations + pièges NumPy.
- **Vigilance** : ne pas supposer les complexes connus ; intégrer la capsule « nombres complexes » et la relier à la ressource validée.

### 5.3 Chapitre 8 — Bases de la mécanique quantique *(priorité 3)*

- **Objectif réécrit** : comprendre l'état quantique à deux niveaux, la notation de Dirac, la règle de Born, la sphère de Bloch et l'effet des portes/observables de Pauli.
- **Prérequis à poser** : nombres complexes, vecteurs et matrices complexes, produit hermitien (Ch. 1 L4), probabilité élémentaire, normalisation.
- **Correction prioritaire** : réécrire intégralement la phrase/formule corrompue de L5 et l'objectif associé ; définir ou supprimer les termes « hermitienne », « anticommutent », « trace », « génératrices » avant emploi.
- **Notions à construire** : ket/bra, produit scalaire complexe, orthonormalité, postulat de mesure et règle de Born, invariance par phase globale ; paramétrisation `cos(θ/2)|0⟩ + e^{iφ} sin(θ/2)|1⟩` dérivée depuis la normalisation ; matrices de Pauli et leurs propriétés (carré = I, hermitiennes, trace nulle, anticommutateur) avec vérification directe.
- **Exemples résolus** : (1) normalisation et probabilités pour `3/5|0⟩ + 4/5|1⟩` ; (2) calcul de `⟨ψ|X|ψ⟩` et coordonnées de Bloch pour un état simple ; (3) mesure sur un ket de base et effondrement.
- **Erreurs fréquentes** : oublier la normalisation ; erreur de conjugaison dans le bra ; confondre amplitude et probabilité ; croire qu'une phase globale change la mesure ; ordre d'écriture des matrices.
- **Algorithme / CS** : pseudo-code calcul d'amplitude, de probabilité, d'état après porte ; coût pour 1 qubit O(1), pour n qubits O(2^n) ; piège des flottants sur `|α|² + |β|²`.
- **Vérification** : 4 questions courtes (Born, signe/conjugué, phase globale, lecture de Bloch) avec corrigés.
- **Exercices progressifs** : N1 calcul d'amplitudes/probabilités ; N2 implémentation des consignes ; N3 construire un état de Bloch, vérifier `⟨ψ|ψ⟩ = 1`, démontrer l'anticommutateur des Pauli.
- **Récapitulatif** : fiche « vocabulaire quantique de base » + formules de normalisation/mesure.
- **Vigilance** : vérifier que les tests existants ne reposent pas sur la formulation confuse ; a priori traduction directe.

### 5.4 Chapitre 7 — Mécanique classique simulée *(priorité 4)*

- **Objectif réécrit** : modéliser un système mécanique (pendule double, N corps) à partir de ses énergies, l'intégrer numériquement et mesurer sa sensibilité aux conditions initiales.
- **Prérequis à poser** : lois de Newton, énergie cinétique/potentielle, coordonnées, dérivées partielles, notion de système d'équations ; introduire ou rappeler le lagrangien (ou proposer une dérivation newtonienne alternative), le déterminant 2×2 / Cramer, la vis-viva comme relation à vérifier, le moment cinétique, la définition de l'exposant de Liapounov.
- **Notions à construire** : équations du pendule double par étapes ; force gravitationnelle par paires et troisième loi ; énergie mécanique et adoucissement ; espace des phases ; intégration symplectique.
- **Exemples résolus** : (1) force entre deux corps et son opposée ; (2) énergie d'une orbite circulaire et vérification de la vis-viva ; (3) un pas de pendule double avec fixation des conventions ; (4) calcul d'un exposant de Liapounov sur deux trajectoires jumelles.
- **Erreurs fréquentes** : signe des forces, double comptage des paires, oublier l'adoucissement, confondre `θ` et coordonnée cartésienne, interpréter une divergence numérique comme chaos physique.
- **Algorithme / CS** : pseudo-code force N corps O(N²), intégrateur à O(N) opérations par pas, conservation de l'énergie comme diagnostic, coût mémoire O(N), sensibilité numérique et pas de temps.
- **Vérification** : identification de forces, calcul d'énergie, lecture d'un espace des phases.
- **Exercices progressifs** : N1 calculs d'énergie/forces ; N2 implémentation des consignes ; N3 dérivation guidée d'une équation ou test de conservation.
- **Récapitulatif** : formulaire mécanique + pièges de discrétisation.
- **Vigilance** : remplacer l'assertion des équations par une dérivation annexe claire ; signaler si la dérivation complète dépasse le format.

### 5.5 Chapitre 12 — Méthodes de Monte-Carlo et systèmes à plusieurs corps *(priorité 5)*

- **Objectif réécrit** : estimer une intégrale ou une grandeur physique par échantillonnage aléatoire, quantifier l'erreur et simuler un système de spins par Metropolis.
- **Prérequis à poser** : univers/événement, variable aléatoire, loi de probabilité, espérance, variance, écart-type, échantillon, loi des grands nombres, théorème central limite (idée), algorithme de rejet simple, chaîne de Markov et équilibre détaillé (définitions avant usage).
- **Notions à construire** : estimateur Monte-Carlo et biais ; variance de l'estimateur et convergence en `1/√N` ; échantillonnage préférentiel et poids ; rejet ; Metropolis-Hastings, burn-in et corrélation ; Ising, énergie et aimantation.
- **Exemples résolus** : (1) estimation de π par rejet et calcul de l'erreur type ; (2) intégrale de `exp` par échantillonnage uniforme vs préférentiel ; (3) une étape Metropolis à la main (proposition, rapport de Boltzmann, acceptation) ; (4) variation d'énergie d'Ising sur un site.
- **Erreurs fréquentes** : confondre moyenne et espérance ; oublier le biais des estimateurs ; réutiliser des tirages corrélés sans burn-in ; graine non fixée ; croire que diviser la variance par 2 suffit à garantir la précision.
- **Algorithme / CS** : PRNG et reproductibilité, pseudo-code rejet/Metropolis/balayage Ising ; coût O(N) par échantillon, O(N_sweeps·L²) pour Ising ; estimation de l'erreur statistique.
- **Vérification** : calcul de variance, lecture d'un taux d'acceptation, sens de l'équilibre détaillé.
- **Exercices progressifs** : N1 calculs d'espérance/variance simples ; N2 implémentation des consignes ; N3 comparaison d'échantillonnages et interprétation de l'erreur.
- **Récapitulatif** : fiche « échantillonner, estimer, quantifier l'erreur » + pièges de reproductibilité.
- **Vigilance** : la capsule probabilités est un prérequis bloquant ; ne pas laisser le chapitre dépendre d'une ressource non validée.

### 5.6 Chapitre 10 — Schrödinger dépendante du temps 1D *(priorité 6)*

- **Objectif réécrit** : comprendre l'équation de Schrödinger, sa discrétisation et le calcul de l'évolution d'un paquet d'onde, en vérifiant la conservation de la norme et de l'énergie.
- **Prérequis à poser** : Ch. 8 (états, Dirac, mesure), Ch. 9 (différences finies), Ch. 6 (Crank-Nicolson), nombres complexes et exponentielle complexe, notion de valeur propre.
- **Notions à construire** : fonction d'onde et interprétation de `|ψ|²`, hamiltonien, équation d'évolution, discrétisation spatiale, Schéma d'Euler explicite (instabilité), Crank-Nicolson et Thomas, conservation de la norme/unité, relation de dispersion.
- **Exemples résolus** : (1) vérification de `|exp(−iEt)|=1` ; (2) un pas Crank-Nicolson sur 3 points ; (3) cas du puits infini et énergie E1 ; (4) calcul de transmission simple.
- **Erreurs fréquentes** : mauvais signe dans `i`, oublier `Δ` dans le Laplacien, confondre module et valeur, conditions aux bords non homogènes, pas de temps trop grand.
- **Algorithme / CS** : pseudo-code évolution temporelle, complexité O(N) par pas grâce à Thomas vs O(N³) matrice dense ; stabilité et unitarité.
- **Vérification** : norme, lecture d'un spectre, rôle de l'imaginaire.
- **Exercices progressifs** : N1 calculs d'états propres ; N2 implémentation ; N3 analyse de stabilité / conservation.
- **Récapitulatif** : tableau « explicite vs Crank-Nicolson » + formules clés.
- **Vigilance** : renvoi explicite au Ch. 8 et au Ch. 9 ; ne pas réintroduire de notions nouvelles sans capsule.

### 5.7 Chapitre 9 — Équations aux dérivées partielles *(priorité 7)*

- **Objectif réécrit** : discrétiser une EDP modèle (chaleur, onde), comprendre la stabilité du schéma explicite et mesurer l'erreur.
- **Prérequis à poser** : dérivée, Taylor, EDO/Euler (Ch. 5), différences finies (Ch. 3) ; **capsule Fourier** : modes `sin(kπx/L)`, conditions de Dirichlet/Neumann.
- **Notions à construire** : définition d'une EDP et d'un problème aux bords ; schéma explicite ; condition CFL via `r = αΔt/Δx²` ; modes de Fourier et facteur d'amplification ; principe du maximum ; erreur et convergence.
- **Exemples résolus** : (1) calcul d'un pas de chaleur sur 4 points à la main avec les bords ; (2) facteur d'amplification pour un mode et seuil `r ≤ 1/2` ; (3) expérience numérique d'explosion `r = 0.51` vs `r = 0.5`.
- **Erreurs fréquentes** : oublier le facteur `Δx²`, mauvais indice de bord, incohérence des unités, croire que la stabilité suffit à la précision, CFL confondue avec la condition initiale.
- **Algorithme / CS** : pseudo-code stencil explicite, vectorisation NumPy, coût O(N) par pas et O(N·T/Δt) au total, mémoire O(N), stabilité.
- **Vérification** : calcul de `r`, identification des bords, interprétation d'un mode.
- **Exercices progressifs** : N1 calculs de pas/facteurs ; N2 implémentation ; N3 analyse de la frontière CFL et du principe du maximum.
- **Récapitulatif** : fiche « trois ingrédients d'une EDP numérique ».
- **Vigilance** : c'est le chapitre où le trou « Fourier » est le plus bloquant ; le combler avant L3.

### 5.8 Chapitre 6 — Runge-Kutta d'ordre 4 *(priorité 8)*

- **Objectif réécrit** : comprendre pourquoi RK4 combine quatre pentes, l'implémenter, mesurer son ordre et comparer stabilité et coût avec Euler.
- **Prérequis à poser** : Euler (Ch. 5), dérivées/Taylor (Ch. 2), système d'EDO, produit scalaire et matrices 2×2 ; définir **symplectique**, **polynôme de stabilité**, notation `⟨y, Ay⟩` ou la supprimer au profit d'une notation plus simple.
- **Notions à construire** : idée de la moyenne pondérée des pentes (intuition Simpson), tableau de Butcher comme organisation des `k_i`, dérivation de l'ordre 4 sur `y' = y` au moins, domaine de stabilité, lien énergie/oscillateur.
- **Exemples résolus** : (1) un pas RK4 sur `y' = -y` à la main avec les quatre `k` ; (2) ordre observé par comparaison de pas ; (3) Euler vs RK4 sur l'oscillateur : énergie après n pas.
- **Erreurs fréquentes** : mauvais argument temporel dans `k2`, oublier le `1/2` dans `k2`/`k3`, confondre poids `1/6` et `1/3`, utiliser `dt` au mauvais endroit.
- **Algorithme / CS** : pseudo-code RK4, coût 4 évaluations de `f` par pas vs 1 pour Euler, stabilité, comparaison coût/précision.
- **Vérification** : identifier les coefficients, calculer `k2`, lire un domaine de stabilité.
- **Exercices progressifs** : N1 calculs de `k_i` ; N2 implémentation ; N3 tracer/expliquer l'ordre et comparer à Euler.
- **Récapitulatif** : tableau Euler/RK4 (ordre, stabilité, coût) + anomalies symplectiques.
- **Vigilance** : corriger l'introduction de « symplectique » actuellement réservée au mini-défi.

### 5.9 Chapitre 5 — Équations différentielles ordinaires et méthode d'Euler *(priorité 9)*

- **Objectif réécrit** : comprendre ce qu'est une EDO et une condition initiale, simuler un pas d'Euler, mesurer son erreur et sa dérive d'énergie.
- **Prérequis à poser** : dérivée (Ch. 2), fonction à une variable, notion de solution exacte ; « champ de pentes », énergie cinétique/potentielle et oscillateur harmonique définis avant usage.
- **Notions à construire** : définition d'une EDO et d'un problème de Cauchy ; dérivation du pas d'Euler par tangente ; erreur locale/globale ; stabilité et dérive d'énergie `(1 + Δt²)^n` ; **convention explicite** de mise à jour (Euler explicite vs semi-implicite) et cohérence avec le mini-défi.
- **Exemples résolus** : (1) un pas d'Euler sur `y' = -y`, comparaison à `e^{-t}` ; (2) deux pas sur l'oscillateur et calcul de l'énergie ; (3) chute avec frottement et vitesse limite.
- **Erreurs fréquentes** : oublier `dt`, inverser `t` et `y`, croire qu'un petit pas garantit la stabilité, confondre vitesse et position dans la mise à jour.
- **Algorithme / CS** : pseudo-code boucle temporelle, coût O(n) pas, stabilité conditionnelle, test d'ordre et de dérive d'énergie.
- **Vérification** : calcul d'un pas, signe de l'erreur, lecture d'un champ de pentes.
- **Exercices progressifs** : N1 calculs de pas ; N2 implémentation ; N3 mesure d'ordre et de dérive.
- **Récapitulatif** : fiche « EDO pas à pas » + pièges de convention.
- **Vigilance** : harmoniser le mini-défi avec les leçons ; si une convention de test diffère, la nommer et l'enseigner (sans modifier les tests).

### 5.10 Chapitre 11 — Circuits quantiques *(priorité 10)*

- **Objectif réécrit** : comprendre les portes quantiques à un et deux qubits, construire un état intriqué et calculer des probabilités de mesure.
- **Prérequis à poser** : Ch. 8 (Dirac, mesure, Pauli), matrices complexes et hermitiennes (Ch. 1), **produit tensoriel** construit à partir de `np.kron`, définition de l'unitarité.
- **Notions à construire** : porte = matrice unitaire, `H`, `X`, `Y`, `Z`, `CNOT` ; action sur un ket ; produit tensoriel et ordre des facteurs ; intrication et états de Bell ; mesure partielle / marginales ; concurrence définie puis calculée ; portes inverses.
- **Exemples résolus** : (1) `H|0⟩` et probabilités ; (2) construction de `(H⊗I)|00⟩` puis `CNOT` → état de Bell ; (3) probabilités marginales et comparaison état produit/intriqué ; (4) vérification d'unitarité `UU† = I` à la tolérance près.
- **Erreurs fréquentes** : ordre des multiplications de matrices, ordre des facteurs dans `kron`, confondre produit tensoriel et produit matriciel, prendre des marginales égales pour de l'intrication.
- **Algorithme / CS** : pseudo-code application de porte à un vecteur d'état, coût O(2^n) par porte, O(2^{n+m}) pour un produit tensoriel ; stabilité des modules et des phases.
- **Vérification** : calcul de `H|0⟩`, lecture d'un circuit, distinction produit/intriqué.
- **Exercices progressifs** : N1 calculs à la main sur 1 qubit ; N2 implémentation ; N3 construction de Bell et vérification complète.
- **Récapitulatif** : tableau des portes + règles de composition + pièges d'indice.
- **Vigilance** : ne pas surcharger la leçon avec les ULP ; les garder dans les encadrés « précision numérique ».

### 5.11 Chapitre 3 — Discrétisation et erreurs numériques *(priorité 11)*

- **Objectif réécrit** : passer d'une fonction continue à une grille discrète, mesurer l'ordre de convergence, appliquer Richardson et stabiliser un schéma chaleur 1D.
- **Prérequis à poser** : intégrale (aire/somme), dérivée, Taylor (Ch. 2), notion d'erreur absolue/relative.
- **Notions à construire** : grille et pas ; règle des trapèzes et erreur ; différence finie sur grille ; convergence observée `e(h)/e(h/2)` ; Richardson : démonstration complète de l'élimination du terme d'ordre 2 ; schéma explicite de la chaleur et rayon spectral.
- **Exemples résolus** : (1) trapèzes sur `x²` (exact) et sur `sin` ; (2) tableau de convergence pour 3 pas ; (3) Richardson sur une quantité connue ; (4) calcul du rayon spectral d'une petite matrice.
- **Erreurs fréquentes** : mauvais signe dans la différence, bord non traité, confondre erreur de troncature et d'arrondi, appliquer Richardson sans connaître l'ordre.
- **Algorithme / CS** : pseudo-code trapèzes/différences/stencil, vectorisation, coût O(N) par pas, stabilité CFL.
- **Vérification** : calcul de pas, ordre observé, interprétation de rayon spectral.
- **Exercices progressifs** : N1 calculs de grille/trapèzes ; N2 implémentation ; N3 convergence et stabilité.
- **Récapitulatif** : fiche « mesurer une erreur et un ordre ».
- **Vigilance** : lier explicitement au Ch. 2 et prévoir un rappel d'intégration.

### 5.12 Chapitre 4 — Calcul numérique vectorisé *(priorité 12)*

- **Objectif réécrit** : comprendre pourquoi NumPy est plus rapide qu'une boucle Python, appliquer les règles de diffusion, gérer la mémoire et chronométrer honnêtement.
- **Prérequis à poser** : Python de base (variables, listes, boucles, fonctions, indices), création de tableaux NumPy, `shape`, `dtype`, slicing, `axis` ; capsule « premiers pas Python/NumPy ».
- **Notions à construire** : tableau contigu et boucle C ; règles de diffusion avec exemples et erreurs ; vues vs copies ; temporaires et `out=` ; protocole de mesure (préchauffage, répétitions, médiane) et pourquoi les secondes ne sont pas un critère scientifique.
- **Exemples résolus** : (1) centrer des colonnes par diffusion avec calcul des formes ; (2) boucle vs vectorisation sur un petit tableau, prédiction du coût avant mesure ; (3) piège d'une vue modifiée en place ; (4) chrono avec/sans préchauffage.
- **Erreurs fréquentes** : `A * v` au lieu de `A @ v`, formes incompatibles, modifier l'entrée par accident, mesurer un premier appel, comparer des temps sans médiane.
- **Algorithme / CS** : complexité O(N) de la boucle C vs coût de l'interpréteur, mémoire des temporaires, complexité O(J²) vs O(J) du schéma matriciel (lien Ch. 3).
- **Vérification** : prédire une forme après diffusion, identifier une vue, choisir le bon protocole de mesure.
- **Exercices progressifs** : N1 lecture de shapes et de boucles ; N2 implémentation des consignes ; N3 benchmark et réécriture sans temporaire.
- **Récapitulatif** : mémo des règles de diffusion + protocole de chrono.
- **Vigilance** : c'est le chapitre le plus dépendant du trou Python/NumPy ; la capsule est prioritaire.

### 5.13 Chapitre 14 — Simulation quantique à grande échelle *(priorité 13)*

- **Objectif réécrit** : comprendre pourquoi l'état quantique croît exponentiellement, contourner le mur par matrices creuses et MPS, et mesurer l'empreinte mémoire.
- **Prérequis à poser** : Ch. 8/11 (états, produit tensoriel), tableaux complexes, notions de coût/mémoire (Ch. 13 ou capsule), matrices et vecteurs.
- **Notions à construire** : dimension `2^N` et octets ; produit tensoriel et `kron` ; format CSR construit pas à pas (`donnees`, `indices`, `indptr`) ; matvec par tranche ; MPS : définition, bonds, comptage des paramètres ; `sys.getsizeof` et `nbytes`, constante d'entête ; `tracemalloc`.
- **Exemples résolus** : (1) dimension et octets pour N = 10, 20, 30 ; (2) `kron` de deux vecteurs 2D à la main ; (3) multiplication CSR sur une matrice 2×2 avec dessin des trois tableaux ; (4) MPS à n = 4 : bonds et paramètres à la main.
- **Erreurs fréquentes** : confondre nombre d'amplitudes et octets, oublier l'ordre des facteurs dans `kron`, indices CSR faux, comparer `getsizeof` entre environnements, allouer un tableau dense à grand N.
- **Algorithme / CS** : pseudo-code CSR matvec O(nnz), construction O(d), bonds MPS, comptage des paramètres ; comparer O(d²) et O(nnz) ; honnêteté des mesures mémoire.
- **Vérification** : calcul de mémoire, lecture d'un indptr, comptage des bonds.
- **Exercices progressifs** : N1 calculs de tailles ; N2 implémentation ; N3 construction CSR/MPS et comparaison dense/creux.
- **Récapitulatif** : fiche « compter la mémoire et le nombre d'opérations ».
- **Vigilance** : alléger les commentaires sur les ULP ; privilégier la compréhension des structures.

### 5.14 Chapitre 13 — Haute performance *(priorité 14)*

- **Objectif réécrit** : mesurer avant d'optimiser, compter les opérations, profiler, estimer un gain et respecter le contrat de partitionnement.
- **Prérequis à poser** : Python/fonctions, tableaux NumPy, chronométrage vu au Ch. 4, notion intuitive de complexité (O(n), O(n²)).
- **Notions à construire** : définitions d'opération élémentaire et de complexité en temps/espace ; lecture d'un profil ; `ncalls` vs temps ; loi d'Amdahl et plafond ; ce qu'est un JIT ; GIL et limites du sandbox ; contrat de partage/recollement.
- **Exemples résolus** : (1) compter les paires pour n = 100 et 200, vérifier le ratio 4 ; (2) calculer Amdahl pour p = 0,95 ; (3) partager 100 éléments en 8 morceaux à la main ; (4) lire un profil simple et désigner la fonction bottleneck.
- **Erreurs fréquentes** : optimiser sans mesurer, confondre temps et nombre d'opérations, oublier le surcoût parallèle, mauvaise répartition du reste `n % k`, arrondir Amdahl prématurément.
- **Algorithme / CS** : pseudo-code comptage, partition, profil ; complexité exacte et grand O ; coût mémoire ; contrat de validation au bit près.
- **Vérification** : calcul de ratio de croissance, calcul de gain, lecture de profil.
- **Exercices progressifs** : N1 comptages à la main ; N2 implémentation ; N3 diagnostic complet d'un cas.
- **Récapitulatif** : fiche « mesurer → compter → profiler → prédire → vérifier ».
- **Vigilance** : séparer clairement les notions de fond des témoins numériques ; objectif à réécrire.

### 5.15 Chapitre 15 — Projet de spécialisation au choix *(priorité 15)*

- **Objectif réécrit** : mener un projet scientifique en quatre étapes (cahier des charges, implémentation, validation, rapport) sur le cas Barnes-Hut.
- **Prérequis à poser** : N corps et énergie (Ch. 7), complexité et mesure (Ch. 13), récursivité et structures de données (capsule Python), notions de grille spatiale.
- **Notions à construire** : rédaction d'un cahier des charges et critères d'évaluation ; quadtree : subdivision, centre de masse, insertion, doublons ; critère `s/d < θ` strict ; force adoucie ; énergie et dérive ; compteurs d'opérations vs chrono ; protocole de validation en 4 familles.
- **Exemples résolus** : (1) insertion successive de 4 points dans un quadtree avec dessin ; (2) calcul à la main de la force d'un nœud interne à θ = 0,5 et θ = 0 ; (3) calcul de l'énergie sur 2 corps ; (4) lecture d'un rapport de validation.
- **Erreurs fréquentes** : oublier la fusion des doublons, critère non strict, mauvais quadrant, oublier l'adoucissement, compter les ops sans définir ce qu'est une opération, prétendre un gain sans mesure.
- **Algorithme / CS** : pseudo-code insertion/force/parcours, complexité attendue O(N log N) vs O(N²), mémoire, validation par compteurs exacts et mesures non ancrées.
- **Vérification** : construire un petit arbre, calculer un critère, interpréter un résultat de validation.
- **Exercices progressifs** : N1 suivre un arbre à la main ; N2 jalons de code ; N3 rapport critique et comparaison de θ.
- **Récapitulatif** : grille générique de projet réutilisable + retour sur les 4 familles.
- **Vigilance** : ne pas transformer le projet en simple recette de fonctions ; ajouter des jalons vérifiables.

### 5.16 Chapitre 16 — Capstone et bilan *(priorité 16)*

- **Objectif réécrit** : relier les méthodes du parcours, comparer leurs domaines de validité et choisir une méthode adaptée à un problème donné.
- **Prérequis à poser** : tous les chapitres ; fournir une carte de prérequis et des liens vers les leçons sources pour chaque brique réutilisée.
- **Notions à construire** : TEBD à deux qubits (état `|+⟩|+⟩`, porte `ZZ`, trace partielle, matrice réduite, valeurs propres, entropie d'intrication) ; EDO raide et facteurs d'amplification `R(z)` ; ordre observé ; somme compensée de Neumaier ; boussole de décision.
- **Exemples résolus** : (1) calcul complet de la trace partielle et des valeurs propres pour θ = π/4 ; (2) calcul de `R(z)` pour les trois méthodes à z = 2 et z = 5 ; (3) somme `[1e16, 1, −1e16]` naïve vs Neumaier pas à pas ; (4) choix de méthode pour deux problèmes types.
- **Erreurs fréquentes** : logarithme base 2 vs népérien, valeurs propres négatives par arrondi, bord de stabilité `|R| ≤ 1` strict vs inclus, confondre `λ` et `z = λdt`, oublier de garder le même temps final en divisant le pas.
- **Algorithme / CS** : pseudo-code réduction/entropie, calcul de stabilité, somme compensée ; coût et stabilité ; reproductibilité.
- **Vérification** : calculs de trace, de facteur d'amplification, lecture de la boussole.
- **Exercices progressifs** : N1 calculs de valeurs ; N2 implémentation des consignes ; N3 choisir et justifier une méthode sur des cas nouveaux.
- **Récapitulatif** : c'est le lieu naturel d'un **récapitulatif global** (carte des 16 chapitres, formulaire, erreurs transversales, arbre de décision).
- **Vigilance** : ne pas ajouter de nouvelles notions non introduites ; réutiliser les leçons sources.

---

## 6. Pilotage des étapes C, D, E

### 6.1 Étape C — chapitre pilote
- **Chapitre pilote proposé : Ch. 2** (rang 1 de l'audit), car il est le premier verrou mathématique et permet de tester tout le gabarit (prérequis, dérivations, exemples, quiz, exercices gradués, pseudo-code, récapitulatif).
- **Livrable** : réécriture complète des 5 leçons + mini-défi du Ch. 2 dans `content/lecons_ch02.json` (et, si nécessaire, CSS de présentation signalé), avec un court rapport de conformité aux 12 critères.
- **Validation** : relecture par l'utilisateur, test de rendu, exécution des tests existants. Arrêt obligatoire et attente de validation avant D.

### 6.2 Étape D — déploiement des 15 autres chapitres
- Ordre de déploiement : celui de la priorisation de l'audit (Ch. 1, 8, 7, 12, 10, 9, 6, 5, 11, 3, 4, 14, 13, 15, 16), ou par vagues si l'utilisateur préfère :
  - Vague 1 : Ch. 1, Ch. 4 (socle) ;
  - Vague 2 : Ch. 3, Ch. 5, Ch. 6 (calcul scientifique) ;
  - Vague 3 : Ch. 7, Ch. 8, Ch. 9, Ch. 10, Ch. 11 (physique/quantique) ;
  - Vague 4 : Ch. 12, Ch. 13, Ch. 14 (stochastique/performance) ;
  - Vague 5 : Ch. 15, Ch. 16 (projet/synthèse).
- Pour chaque chapitre : réécriture du JSON concerné, vérification JSON, exécution des tests existants, contrôle de rendu, puis **rapport court** (critères couverts, sources utilisées, éventuels trous restants, tests inchangés ou à modifier signalés). **Arrêt et attente de validation après chaque chapitre** (ou chaque vague si l'utilisateur l'autorise explicitement).

### 6.3 Étape E — mise à jour de `INTEGRATION.md`
- Mettre à jour la table de correspondance de chaque chapitre réécrit (notions → ressources → usage précis).
- Ajouter les nouvelles ressources validées et leurs identifiants.
- Consigner les trous comblés ou restants et les décisions de convention prises (notamment Ch. 5 et Ch. 8).

---

## 7. Critères d'acceptation d'un chapitre réécrit

Un chapitre est considéré comme terminé lorsque :
1. Les 12 critères (11 + CS) sont au moins `P` et aucun n'est `A` ; les `P` résiduels sont justifiés (par exemple absence de ressource validée).
2. L'objectif est formulé en apprentissages, sans liste de résultats numériques.
3. Chaque leçon possède : prérequis, pourquoi, intuition, définition, raisonnement, exemples résolus, erreurs fréquentes, pseudo-code/CS, questions de vérification, exercices progressifs, récapitulatif.
4. Aucune formule n'est seulement assertée sans dérivation ou justification.
5. Toutes les ressources citées existent dans `RESSOURCES.md` ; aucun contenu protégé n'est copié.
6. Le rendu KaTeX/HTML est correct, lisible, avec une mise en page académique et une typographie agrandie.
7. Les tests existants passent ; toute modification de test, de code de départ, de laboratoire ou d'architecture a été signalée et validée avant.
8. Un rapport court liste les critères couverts, les sources, les éventuels résidus et les impacts techniques.

---

## 8. Risques et arbitrages

1. **Volume** : réécrire les 16 chapitres représente un volume important. Contrôle par le gabarit, les encadrés repliables (`<details>`) et un rythme de lecture réaliste ; éviter les murs de texte.
2. **Cohérence avec les tests** : les ancres numériques et conventions existantes doivent être préservées. En cas de conflit pédagogique (Ch. 5, Ch. 8), ne pas modifier les tests sans validation.
3. **Ressources manquantes** : les capsules internes suppléent temporairement, mais chaque trou est signalé ; aucune ressource fabriquée.
4. **Langue des sources** : de nombreuses sources avancées sont anglophones ; la réécriture proposera une synthèse française originale, avec des ressources FR ajoutées après validation.
5. **Surcharge technique** : les chapitres 13-16 contiennent beaucoup de témoins numériques ; les isoler dans des encadrés ou des rappels de validation pour ne pas masquer l'apprentissage.

---

**Fin de l'étape B — en attente de validation avant l'étape C (réécriture du chapitre pilote Ch. 2).**
