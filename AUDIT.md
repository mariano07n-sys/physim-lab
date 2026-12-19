# AUDIT.md — Audit pédagogique des chapitres 1 à 16

> **Étape A — audit seul, aucune modification de contenu.**
> Date : 19 décembre 2026.
> Périmètre : les 16 chapitres du parcours (5 leçons + mini-défi par chapitre), lus dans `content/lecons.json` et `content/lecons_ch02.json` … `lecons_ch16.json`, recoupés avec `SPEC_CH01.md` … `SPEC_CH16.md`, `RESSOURCES.md`, `INTEGRATION.md`, `content/lecons/*_depart.py` et `content/lecons/*_tests.py`.
> Public de référence : **débutant complet** (lycéen, étudiant, autodidacte, reconversion), sans aucun prérequis mathématique ou informatique autre que l'usage de base d'un ordinateur.

---

## 1. Méthode et échelle de notation

Chaque chapitre est noté sur les **11 critères du cahier des charges** (§4) plus **l'exigence CS supplémentaire** :

| Code | Critère |
|---|---|
| **POUR** | Pourquoi : motivation concrète, problème ou question avant la formule |
| **PRÉR** | Prérequis explicites : notions supposées connues listées et liens vers la leçon/source qui les introduit |
| **INTU** | Intuition : image, géométrie, expérience physique ou analogie avant/avec le formalisme |
| **DÉF** | Définition rigoureuse : notions définies sans ambiguïté, notations posées |
| **RAIS** | Raisonnement pas à pas : dérivation, démonstration ou construction des résultats |
| **EXEM** | Exemples résolus : au moins 2 exemples entièrement travaillés par chapitre |
| **ERRE** | Erreurs fréquentes : pièges identifiés et expliqués, pas seulement signalés dans les tests |
| **M→I** | Du maths à l'informatique / AlgoBox : pont explicite vers l'algorithme, pseudo-code ou schéma d'algorithme |
| **VÉRI** | Questions de vérification : auto-évaluation avec réponses ou corrigés |
| **EXOS** | Exercices progressifs : difficulté graduée, indices hiérarchisés, corrigés |
| **RÉCA** | Récapitulatif : synthèse de fin de chapitre et liens de réutilisation |
| **CS+** | Exigence CS supplémentaire : coût/complexité, stabilité numérique, contrat de validation, qualité de l'implémentation |

Échelle :

- **A (absent)** : critère non traité, ou seulement mentionné sans contenu exploitable.
- **P (partiel)** : présent, mais insuffisant pour un débutant (allusif, dense, non démontré, non corrigé ou noyé dans les résultats numériques).
- **S (suffisant)** : critère réellement satisfait pour le public de référence.

---

## 2. Vue d'ensemble

### 2.1 Tableau chapitre × critère

| Ch. | Titre court | POUR | PRÉR | INTU | DÉF | RAIS | EXEM | ERRE | M→I | VÉRI | EXOS | RÉCA | CS+ |
|---:|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | Algèbre linéaire | P | A | P | P | P | A | P | P | A | P | A | P |
| 2 | Calcul diff. et Taylor | P | A | P | P | A | A | P | P | A | P | A | P |
| 3 | Discrétisation et erreurs | P | A | P | P | P | A | P | P | A | P | A | P |
| 4 | Calcul numérique vectorisé | P | A | P | P | P | A | P | P | A | P | A | P |
| 5 | EDO et méthode d'Euler | P | A | P | P | P | A | P | P | A | P | A | P |
| 6 | Runge-Kutta d'ordre 4 | P | A | P | P | A | A | P | P | A | P | A | P |
| 7 | Mécanique classique simulée | P | A | P | P | A | A | P | P | A | P | A | P |
| 8 | Bases de la mécanique quantique | P | A | P | A | A | A | P | P | A | P | A | P |
| 9 | Équations aux dérivées partielles | P | A | P | P | A | A | A | P | A | P | A | P |
| 10 | Schrödinger dépendante du temps | P | A | P | P | A | A | P | P | A | P | A | P |
| 11 | Circuits quantiques | P | A | P | P | A | A | P | P | A | P | A | P |
| 12 | Monte-Carlo et plusieurs corps | P | A | P | P | A | A | P | P | A | P | A | P |
| 13 | Haute performance | P | A | P | P | P | A | P | P | A | P | A | P |
| 14 | Simulation quantique à grande échelle | P | A | P | P | P | A | P | P | A | P | A | P |
| 15 | Projet de spécialisation au choix | P | A | P | P | P | A | P | P | A | P | A | P |
| 16 | Capstone et bilan | P | A | P | P | P | A | P | P | A | P | P | P |

### 2.2 Constats globaux

1. **Aucun critère n'atteint le niveau `S` au niveau d'un chapitre.** Le contenu existant est une **synthèse experte et « orientée ancres »**, pas un cours pour débutant. Les chapitres sont très riches en résultats numériques exacts (witnesses bit-à-bit, formules, tables de valeurs) mais ces résultats remplacent souvent l'explication.
2. **Les 11 critères sont structurellement absents du format** : chaque leçon ne possède que `theorie_html` (un ou quelques paragraphes, 468 à 1 124 caractères), `consigne`, `sources`, et 3 `hints`. Il n'existe nulle part de champ dédié aux prérequis, exemples résolus, questions de vérification, erreurs fréquentes, récapitulatif ou exercices gradués.
3. **Les prérequis ne sont jamais posés.** Le mot « prérequis » n'apparaît pas dans le contenu des leçons ; les renvois entre chapitres sont rares et implicites. Un débutant rencontre dès le chapitre 1 les nombres complexes et l'hermitien, dès le chapitre 2 les limites et la dérivation, au chapitre 7 le lagrangien, au chapitre 8 le formalisme de Dirac, au chapitre 9 les séries de Fourier, au chapitre 12 les chaînes de Markov.
4. **Les objectifs (`objectif`) sont des inventaires de résultats**, pas des objectifs d'apprentissage : ils alignent des valeurs numériques, des constantes et des traces bit-exactes (par exemple « 1 Gio à N = 26, 1 Tio à N = 36… », « 19.999999999999982 et NON 20.0 »). C'est utile au concepteur et au validateur, mais illisible comme promesse pédagogique pour l'apprenant.
5. **Les indices (`hints`) sont souvent des solutions de code** : ils donnent la ligne Python ou la formule exacte. Ils ne sont pas gradués et ne distinguent pas « indice conceptuel » et « correction ».
6. **Le seul exercice par leçon est une consigne d'implémentation unique**, suivie d'un mini-défi qui recopie l'ensemble des fonctions. Il n'y a ni exercices d'échauffement, ni exercices d'approfondissement, ni corrigés rédigés.
7. **Aucun exemple résolu** n'est présenté dans les leçons, aucun **questionnaire de vérification** n'existe, et aucun **récapitulatif de chapitre** n'est proposé (le chapitre 16 fait un bilan du parcours, pas un récapitulatif de ses propres notions).
8. **L'exigence CS** est paradoxalement le point le plus consistant (code exécutable, tests, mesures, pièges de flottants), mais elle reste insuffisante pour un débutant : pas de pseudo-code ni de convention AlgoBox, complexité rarement définie formellement, instructions souvent données dans les indices, et résultats numériques avancés avant la maîtrise du concept.

---

## 3. Notes par chapitre (preuves concrètes)

### Ch. 1 — Algèbre linéaire pour la physique
- **Force** : progression claire des 5 gestes (vecteur, matrice, modes propres, hermitien, itération) et interprétation « matrice = transformation ».
- **PRÉR A** : le produit hermitien (L4) utilise les nombres complexes, le conjugué et la notion de matrice hermitienne sans les avoir définis. Le mot « cisaillement » (L2) n'est jamais défini ni illustré. Les notions de base (vecteur, base, combinaison linéaire) sont supposées acquises.
- **RAIS P** : la relation `x_k = c_1 λ_1^k v_1 + c_2 λ_2^k v_2` (L5) est donnée sans démonstration ni condition sur la diagonalisabilité ; la définition de la linéarité (L2) est affirmée (« toute matrice est linéaire, c'est la définition ») sans lien avec les colonnes.
- **ERRE P** : un seul piège de cours (colonnes de `np.linalg.eig`), les autres pièges (`@` vs `*`, `np.dot` vs `np.vdot`) apparaissent surtout dans les tests.
- **EXOS P** : une consigne par leçon et un mini-défi 2×2 ; pas de palier intermédiaire, indices = code prêt à recopier.
- **CS+ P** : tests par résidu et `eigh` bien pensés, mais pas de discussion du coût ni de la stabilité.

### Ch. 2 — Calcul différentiel et séries de Taylor
- **PRÉR A** : le chapitre démarre sur la limite du taux d'accroissement et les dérivées sans définir fonction, limite, continuité, dérivabilité ni taux de variation. La notion de polynôme de Taylor arrive sans construction préalable.
- **DÉF P / RAIS A** : la différence centrée est présentée comme résultat sans dérivation ; le reste de Lagrange est donné sans démonstration ; l'ordre 2 est affirmé. Aucun exemple résolu de calcul de dérivée ou de développement.
- **ERRE P** : le compromis troncature/arrondi (L4) est expliqué de façon assez intuitive, mais sans exemple guidé chiffré pas à pas ; les messages d'erreur des tests portent une partie de l'explication.
- **CS+ P** : les fonctions à coder sont claires, mais le lien entre l'ordre mathématique et la mesure numérique (`e(2h)/e(h)`, h optimal) n'est pas construit pas à pas.
- **Remarque** : c'est le premier verrou mathématique du parcours ; un débutant bloqué ici ne peut pas aborder les chapitres 3 à 16.

### Ch. 3 — Discrétisation et erreurs numériques
- **PRÉR A** : suppose maîtrisées les intégrales, la dérivation et les séries de Taylor du chapitre 2 sans renvoi explicite. La discrétisation, le pas et l'erreur de troncature ne sont pas définis à partir d'un exemple simple.
- **RAIS P** : la formule de Richardson est introduite sans dérivation complète de l'élimination du terme d'ordre 2 ; le lien avec la convergence observée est allusif.
- **ERRE P** : erreurs de discrétisation/arrondi évoquées, mais aucune liste structurée d'erreurs fréquentes avec contre-exemple.
- **M→I P** : `pas_diffusion`, `est_stable` et le défi CFL sont de bons exercices d'implémentation ; il manque pseudo-code, schéma d'algorithme et bilan de complexité.
- **CS+ P** : la stabilité par rayon spectral est un bon point, mais elle est vue après coup et sans rappel sur ce qu'est un rayon spectral.

### Ch. 4 — Calcul numérique vectorisé
- **PRÉR A** : aucune introduction à Python (variables, listes, boucles, fonctions, indexation) ni à la syntaxe de base de NumPy (tableau, `axis`, slicing, diffusion). Le chapitre suppose que l'apprenant sait déjà écrire et déboguer une fonction Python.
- **DÉF P / RAIS P** : les règles de diffusion et la notion de tableau contigu sont évoquées sans définition complète ; la comparaison boucle/vectorisé est démontrée par le chrono mais le « pourquoi » (interpréteur vs code compilé) reste à expliciter.
- **ERRE P** : pièges sur les copies/vues et les temporaires mentionnés, mais noyés dans les consignes.
- **Point positif** : c'est le chapitre où l'exigence de mesure honnête (préchauffage, répétitions, médiane) est la mieux traitée ; la théorie du benchmark est plus explicite que dans les autres chapitres.
- **CS+ P** : manque toujours le pseudo-code et la discussion de complexité formelle (O(J) vs O(J²) évoqué en L5).

### Ch. 5 — Équations différentielles ordinaires et méthode d'Euler
- **PRÉR A** : suppose connues les dérivées et la notion de solution d'une équation différentielle. « Champ de pentes », « énergie mécanique » et « oscillateur harmonique » ne sont pas redéfinis.
- **DÉF P** : la formule d'Euler est donnée, mais la convention d'état (ordre des mises à jour) est traitée tardivement et de façon ambiguë : le mini-défi utilise une mise à jour de la position avec l'ancienne vitesse qui n'est pas enseignée dans les leçons.
- **INTU P** : l'idée de tangente est mentionnée mais aucune figure ni construction géométrique pas à pas.
- **EXOS P** : les mini-défis demandent des conventions non explicitées ; pas de progression sur les schémas.
- **CS+ P** : la dérive d'énergie est chiffrée, ce qui est une bonne amorce, mais la stabilité et le coût ne sont pas formalisés.

### Ch. 6 — Schéma de Runge-Kutta d'ordre 4
- **PRÉR A** : « règle de Simpson », « méthode symplectique » (introduite seulement dans le mini-défi), polynôme de stabilité, notation du produit scalaire ⟨y, Ay⟩, valeurs et vecteurs propres d'une matrice : tout cela est supposé connu sans renvoi.
- **RAIS A** : les coefficients de Butcher `1/6, 1/3, 1/3, 1/6` et les quatre pentes `k1…k4` sont posés sans construction ni intuition ; aucune dérivation de l'ordre 4.
- **DÉF P** : le mot « symplectique » n'est pas défini dans les leçons ; le critère de stabilité n'est pas relié à une définition claire.
- **ERRE P** : les pièges numériques sont signalés dans les tests mais rarement expliqués dans `theorie_html`.
- **EXOS P** : les consignes sautent directement à l'implémentation RK4 ; pas d'exercice sur l'ordre, la stabilité ou la conservation.

### Ch. 7 — Mécanique classique simulée
- **PRÉR A** : mécanique lagrangienne, déterminant de Cramer, formule vis-viva, moment cinétique, exposant de Liapounov : supposés connus. Aucun rappel de la dynamique de Newton ni des coordonnées généralisées.
- **RAIS A** : les équations du pendule double sont **assertées** sous leur forme compacte, sans dérivation pas à pas. La sensibilité aux conditions initiales et l'exposant de Liapounov sont donnés comme résultats.
- **DÉF P** : « espace des phases », « énergie », « chaos » et « Liapounov » sont nommés sans définition opérationnelle préalable.
- **ERRE P** : très peu de pièges de cours ; l'essentiel des avertissements est dans les tests.
- **EXOS P** : les exercices demandent directement les intégrateurs et mesures ; aucun exercice de mise en équation guidée.

### Ch. 8 — Bases de la mécanique quantique
- **DÉF A** : c'est le chapitre le plus dégradé. Le contenu comporte une formule agrammaticale/illisible dans la leçon 5 et dans l'objectif (`X = 2·Re(conj(α)·β) ≈ e^(iφ)·sin θ·cos φ etc.`), qui mélange coordonnées de Bloch, produit scalaire et notations sans définition. Les termes « hermitienne », « anticommutent », « trace », « génératrices » ne sont pas introduits avant emploi.
- **PRÉR A** : nombres complexes (module, argument, conjugué, exponentielle complexe), matrices 2×2, vecteurs complexes et probabilités : tout est requis mais jamais rappelé. Le chapitre 1 n'est pas cité comme prérequis alors que le produit hermitien y est défini.
- **RAIS A** : règle de Born, postulats, sphère de Bloch et matrices de Pauli sont donnés comme des résultats à mémoriser ; aucune dérivation des états propres ni du lien avec la mesure.
- **EXEM A** : pas d'exemple résolu pas à pas (normalisation, calcul d'amplitude, mesure sur un état donné).
- **ERRE P** : les pièges de phase globale et de normalisation sont mentionnés dans les tests, pas dans une section dédiée.

### Ch. 9 — Équations aux dérivées partielles
- **PRÉR A** : EDP, conditions aux bords de Dirichlet/Neumann, séparation des variables, modes de Fourier, analyse de von Neumann, principe du maximum : aucune de ces notions n'est supposée acquise ni expliquée à partir de zéro. Le chapitre 3 (différences finies) et le chapitre 2 (Taylor) ne sont pas convoqués explicitement.
- **DÉF P / RAIS A** : les schémas sont donnés avec leurs facteurs d'amplification et leur seuil CFL, mais sans dérivation pas à pas ni construction des modes de Fourier.
- **ERRE A** : aucun marqueur d'erreur fréquente dans les six blocs de théorie (seul chapitre dans ce cas).
- **DÉF P** : « masse », « chaleur », « onde », « stabilité » ne sont pas définis avant les formules.
- **EXOS P** : le défi CFL est bien ciblé mais arrive après des leçons qui ne fournissent pas les outils d'analyse.

### Ch. 10 — Équation de Schrödinger dépendante du temps 1D
- **PRÉR A** : formalisme quantique du chapitre 8 (non relié), théorème spectral, analyse complexe, relation de dispersion, discrétisation en temps et en espace : tout est supposé. La norme, l'unitarité et l'énergie sont manipulées sans rappel.
- **RAIS A** : l'équation et ses discrétisations sont posées, mais aucune dérivation pas à pas des schémas (Crank-Nicolson, split-operator) ni du facteur d'amplification.
- **DÉF P** : les objets (paquet d'onde, opérateur hamiltonien, densité de probabilité) ne sont pas redéfinis ; l'objectif est un bloc de résultats numériques.
- **EXOS P** : les consignes demandent directement les solveurs ; pas de questions intermédiaires sur la conservation de la norme ou l'ordre.

### Ch. 11 — Circuits quantiques
- **PRÉR A** : espaces vectoriels complexes, produit tensoriel, notation de Dirac, matrices de Pauli, portes quantiques, intrication et concurrence : le chapitre 8 est nécessaire mais non cité, et le produit tensoriel n'a pas été construit au préalable.
- **RAIS A** : les portes sont données sous forme de matrices ou de formules, sans construction ni vérification d'unitarité pas à pas. La concurrence est utilisée avant d'être définie.
- **DÉF P** : « superposition », « intrication », « concurrence », « porte » sont nommés sans définition complète ; le texte insiste beaucoup sur les ULP et les bits exacts, ce qui peut détourner l'attention du concept.
- **EXOS P** : les consignes sont très techniques (miroirs bit-exacts) et peu guidées pour un débutant.

### Ch. 12 — Méthodes de Monte-Carlo et systèmes à plusieurs corps
- **PRÉR A** : probabilité, variable aléatoire, espérance, variance, loi des grands nombres, théorème central limite, chaîne de Markov, échantillonnage préférentiel, équilibre détaillé, transition de phase : tout le socle probabiliste est supposé connu. Aucune leçon ne le rappelle.
- **RAIS A** : les estimateurs, leur variance, le burn-in, le critère d'acceptation de Metropolis et le Hamiltonien d'Ising sont donnés comme des recettes ; aucune démonstration de la convergence ni de l'équilibre détaillé.
- **DÉF P** : « estimateur sans biais », « variance », « poids », « équilibre détaillé », « aimantation » ne sont pas définis avant usage.
- **CS+ P** : la reproductibilité par graine est très bien traitée, mais le coût (variance, nombre d'échantillons) et la stabilité statistique ne sont pas formalisés.

### Ch. 13 — Haute performance
- **PRÉR A** : suppose maîtrisées les bases de Python, les tableaux NumPy, les fonctions, les boucles et les notions de complexité algorithmique. Le chapitre 4 n'est pas cité comme prérequis.
- **DÉF P** : la médiane supérieure, le profil et la loi d'Amdahl sont définis opérationnellement (formules et exemples), mais la notion de complexité en O(·), d'opération élémentaire et de surcoût n'est pas construite à partir de zéro. Le JIT et le GIL sont cités sans introduction préalable.
- **RAIS P** : les formules `n(n−1)/2`, `S = 1/((1−p)+p/s)` et le contrat de partitionnement sont expliqués avec des exemples chiffrés ; c'est un des chapitres les plus « démontrés », mais la théorie reste une liste de résultats et de témoins.
- **EXEM A** : les valeurs numériques abondent mais il n'y a pas d'exemple résolu pas à pas (par exemple, comment on choisit `k`, comment on interprète un profil).
- **EXOS P** : les exercices sont directement des recopies de fonctions et des mesures ; pas de progression « à la main d'abord, code ensuite ».
- **CS+ P** : très bonne culture de la mesure et des compteurs, mais complexité et stabilité ne sont pas synthétisées dans une fiche méthode.

### Ch. 14 — Simulation quantique à grande échelle
- **PRÉR A** : espace de Hilbert, produit tensoriel, matrices creuses CSR, MPS/réseaux de tenseurs, `sys.getsizeof`, `tracemalloc` : tout est introduit très vite, sans prérequis détaillés. Le lien avec les chapitres 8 et 11 n'est pas explicite pour l'apprenant.
- **DÉF P** : les objets sont définis par leur formule (`dim(E⊗F) = dim(E)·dim(F)`, `amplitudes(n) = 2^n`) mais pas par une construction intuitive ; MPS et bonds sont présentés comme des formules de comptage.
- **RAIS P** : les calculs de complexité `d²/(3d−2)` et `Σ pré·2·b` sont donnés comme résultats à reproduire ; la raison pour laquelle un MPS réduit les paramètres n'est pas démontrée.
- **EXEM A** : aucun exemple guidé de construction CSR ou de produit tensoriel à la main.
- **CS+ P** : le comptage d'opérations et d'empreinte est bon, mais l'accent sur les ULP et les concours de témoins rend le chapitre difficile à lire.

### Ch. 15 — Projet de spécialisation au choix
- **PRÉR A** : le projet Barnes-Hut suppose la mécanique N corps (Ch. 7), la complexité et la mesure (Ch. 13), et le quadtree ; ces liens sont nommés mais les prérequis ne sont pas vérifiés avant le projet.
- **DÉF P / RAIS P** : le cahier des charges et le quadtree sont expliqués (bonne structure en l1-l2), mais la force quadrupolaire/le critère θ et la conservation d'énergie restent au niveau de la formule à recopier. La grille de Wilson et les quatre familles sont posées comme des données, sans exemple de notation d'un candidat.
- **EXEM A** : aucun exemple résolu de construction d'un quadtree à la main pour un petit nuage de points, ni de calcul de force approchée à θ fixé.
- **EXOS P** : une seule trajectoire de projet guidée par des consignes de fonction ; pas d'étapes alternatives ni de jalons avec corrigés.
- **CS+ P** : l'exigence d'honnêteté des mesures et la séparation ops/chrono sont très bonnes, mais le sérieux bétonné des chiffres (ancres bit-exactes) n'aide pas un débutant à comprendre *comment* on construit un projet.

### Ch. 16 — Capstone et bilan
- **PRÉR A** : le capstone réutilise tout le parcours ; c'est le but, mais aucune carte de prérequis par leçon n'est fournie à l'entrée.
- **RAIS P / DÉF P** : TEBD, réduction partielle, valeurs propres d'une matrice 2×2, EDO raide, Neumaier et ordre observé sont traités en formules condensées ; la justification de `S = −Σ λ ln λ`, de `R(z)` ou de `calc` est absente ou trop brève.
- **RÉCA P** : le chapitre 16 est le seul à proposer une récapitulation (l1 sur les 15 chapitres, l5 « boussole »), mais c'est un bilan du parcours, pas un récapitulatif des notions du chapitre (TEBD, raideur, Neumaier) ni un aide-mémoire des méthodes avec conditions d'application.
- **EXEM A** : pas d'exemple résolu pas à pas de calcul de trace partielle ou de stabilité.
- **EXOS P** : mini-défi intégratif utile, mais pas de gradation ; l'objectif est un agrégat de résultats numériques.

---

## 4. Trous de ressources et traçabilité

### 4.1 Ce qui est déjà tracé
- Chaque leçon possède un champ `sources` relié à des identifiants présents dans `RESSOURCES.md` et `INTEGRATION.md`. La règle « aucune ressource inventée » est globalement respectée : les sources existantes (Wikipédia FR/EN, MIT OCW, 3Blue1Brown, docs NumPy/SciPy/Python, articles arXiv, etc.) sont nommées et datées.
- **Limite** : la quasi-totalité des sources sont de niveau « intermédiaire » ou « avancé », souvent anglophones, et servent à **valider des résultats** plutôt qu'à enseigner à un débutant. La ressource trace le résultat, pas la construction pédagogique.

### 4.2 Trous identifiés dans `RESSOURCES.md` (à combler ou à valider par l'utilisateur)

1. **Python et NumPy pour débutant complet** : aucune ressource cataloguée sur la syntaxe Python elle-même (variables, listes, boucles, fonctions, erreurs) ni sur l'indexation/slicing/`axis`. Les docs NumPy « absolute beginners » et « broadcasting » existent (Ch. 1 et 4) mais supposent déjà Python. Or le chapitre 4 est le premier à demander du code sérieux.
2. **Nombres complexes et exponentielle complexe** : aucune entrée dédiée dans `RESSOURCES.md` (module, argument, conjugué, forme polaire, formule d'Euler). Pourtant utilisés dès Ch. 1 L4 et massivement en Ch. 8, 10, 11, 16.
3. **Probabilités et statistiques de base** : les pages « Loi des grands nombres », « Chaîne de Markov », « Échantillonnage préférentiel », « Metropolis-Hastings » existent (Ch. 12), mais aucune ressource ne couvre variable aléatoire, espérance, variance, écart-type, théorème central limite, loi de probabilité, échantillonnage. Le chapitre 12 les utilise comme acquis.
4. **Séries de Fourier et analyse de Fourier élémentaire** : aucune entrée dédiée (on trouve seulement « Équation de la chaleur » et le cours MIT 18.336, niveau avancé). Pourtant les modes de Fourier et von Neumann sont centraux au Ch. 9 et réapparaissent au Ch. 10.
5. **Bases de calcul différentiel et intégral pour adultes débutants** : les cours MIT 18.01/18.03 existent, mais il manque une ressource francophone ou une fiche de rappel sur fonction, limite, continuité, dérivée comme limite, intégrale comme aire/somme. Le Ch. 2 démarre directement sur le taux d'accroissement.
6. **AlgoBox / pseudo-code / méthode algorithmique** : aucune ressource ni convention de pseudo-code cataloguée ; l'analyse de complexité (Wikipédia `r.wiki-complexite`, `r.wiki-landau`) existe mais n'est pas une initiation à l'algorithmique ni à la rédaction d'un algorithme en pseudo-code.
7. **Exercices corrigés et banques de questions** : `RESSOURCES.md` liste des cours et des docs, pas de banque d'exercices gradués avec corrigés adaptée au niveau débutant. Les exercices actuels sont des tâches de code évaluées par tests, pas des exercices mathématiques corrigés.
8. **Ressources en français pour les chapitres avancés** : Ch. 9, 10, 11, 12, 13, 14, 15, 16 reposent majoritairement sur des sources EN (MIT OCW, arXiv, docs). Ce n'est pas bloquant en soi, mais pour le public « lycéen/autodidacte/reconversion » une ressource francophone de synthèse par chapitre manque.

> Aucune de ces lacunes n'est une raison de modifier le contenu sans validation : elles sont listées comme **trous** à traiter en étape B (plan) et éventuellement à signaler à l'utilisateur pour ajout de ressources vérifiées.

---

## 5. Priorisation des chapitres à réécrire d'abord

Classement fondé sur **gravité des manques pour un débutant × position dans le parcours** (un chapitre précoce bloquant a plus d'impact qu'un chapitre final déjà dépendant de tout le reste).

| Rang | Chapitre | Gravité | Pourquoi en premier |
|---:|---|---|---|
| 1 | **Ch. 2 — Calcul différentiel et Taylor** | Critique | Premier verrou mathématique : ni fonctions/limites ni dérivation ne sont posées ; aucune dérivation du schéma centré ni du reste de Lagrange ; aucun exemple résolu. Toute la suite (Ch. 3, 5, 6, 9, 10) en dépend. |
| 2 | **Ch. 1 — Algèbre linéaire** | Critique | Porte d'entrée du parcours : nombres complexes et hermitien non définis, « cisaillement » absent, pas de démonstration de la décomposition sur les modes propres, pas d'exemples résolus. À réécrire en même temps que le Ch. 2 pour former un socle. |
| 3 | **Ch. 8 — Bases de la mécanique quantique** | Critique | Le plus dégradé : formule illisible/agrammaticale en L5 et dans l'objectif, termes « hermitienne », « anticommutent », « trace », « génératrices » non introduits, prérequis complexes/matrices/probabilités totalement absents. |
| 4 | **Ch. 7 — Mécanique classique simulée** | Critique | Équations du pendule double assertées sans dérivation ; lagrangien, Cramer, vis-viva, moment cinétique, Liapounov supposés connus ; très peu de pièges expliqués. |
| 5 | **Ch. 12 — Monte-Carlo et plusieurs corps** | Critique | Tout le socle probabiliste (variable aléatoire, espérance, variance, TCL, Markov, équilibre détaillé) est supposé ; le chapitre est incompréhensible sans prérequis. |
| 6 | **Ch. 10 — Schrödinger dépendante du temps** | Critique | Dépend du Ch. 8 sans lien explicite ; théorème spectral, dispersion, analyse complexe et unitarité non introduits ; bloc de résultats numériques à la place d'objectifs. |
| 7 | **Ch. 9 — Équations aux dérivées partielles** | Élevée | EDP, Fourier, von Neumann, Dirichlet et principe du maximum absents ; aucun marqueur d'erreur fréquente ; prérequis Ch. 2/3 non convoqués. |
| 8 | **Ch. 6 — Runge-Kutta d'ordre 4** | Élevée | Simpson, symplectique, polynôme de stabilité et notation ⟨y, Ay⟩ non enseignés ; coefficients de Butcher posés sans construction ; mini-défi introduit une notion absente des leçons. |
| 9 | **Ch. 5 — EDO et Euler** | Élevée | Convention de mise à jour non enseignée mais exigée dans le mini-défi ; champ de pentes/énergie non définis ; dérive d'énergie chiffrée mais non expliquée. |
| 10 | **Ch. 11 — Circuits quantiques** | Élevée | Produit tensoriel, unitarité, intrication, concurrence supposés ; dépend du Ch. 8 non cité ; surcharge de détails ULP au détriment des concepts. |
| 11 | **Ch. 3 — Discrétisation et erreurs** | Moyenne-élevée | Prérequis intégrale/Taylor non liés ; dérivation de Richardson incomplète ; erreurs fréquentes peu structurées. |
| 12 | **Ch. 4 — Calcul numérique vectorisé** | Moyenne | Prérequis Python/NumPy basiques absents ; bonne matière sur le benchmark et la vectorisation, à consolider par des exemples guidés et du pseudo-code. |
| 13 | **Ch. 14 — Simulation quantique à grande échelle** | Moyenne | Concepts avancés (Hilbert, tensoriel, CSR, MPS) posés comme des formules ; nécessite une réécriture progressive et des prérequis explicites. |
| 14 | **Ch. 13 — Haute performance** | Moyenne | Contenu CS solide mais théorie en liste de résultats ; complexité et profilage à construire pas à pas ; objectif illisible. |
| 15 | **Ch. 15 — Projet de spécialisation** | Moyenne | Projet dépendant de Ch. 7 et 13 ; manque d'exemples résolus de construction d'arbre et de calcul de force ; consignes très directes. |
| 16 | **Ch. 16 — Capstone et bilan** | Moyenne | Synthèse utile en fin de parcours, mais formules condensées et absence de récapitulatif par notion ; à traiter après les chapitres qu'il révise. |

### 5.1 Regroupement en vagues suggéré (pour l'étape B)

- **Vague 1 — Socle débutant** : Ch. 1, Ch. 2, Ch. 4 (poser fonctions/limites/dérivées, complexes, Python/NumPy, premières questions de vérification et exercices progressifs).
- **Vague 2 — Calcul scientifique** : Ch. 3, Ch. 5, Ch. 6 (discrétisation, EDO, stabilité, erreurs fréquentes).
- **Vague 3 — Physique et quantique** : Ch. 7, Ch. 8, Ch. 9, Ch. 10, Ch. 11 (prérequis explicites, dérivations pas à pas, exemples résolus).
- **Vague 4 — Stochastique et performance** : Ch. 12, Ch. 13, Ch. 14 (probabilités de base, complexité, profilage).
- **Vague 5 — Projet et synthèse** : Ch. 15, Ch. 16 (capstone, récapitulatifs, boussole de décision).

---

## 6. Ce que l'audit ne couvre pas / limites

- Pas de test d'utilisateurs réels ni de mesure de compréhension : l'audit est documentaire, fondé sur le contenu, les consignes, les indices, les sources et les tests.
- Pas de vérification de l'exactitude numérique des ancres (elles ont été calibrées dans les étapes précédentes ; ce n'est pas l'objet de l'étape A).
- Aucune modification n'a été apportée aux fichiers de contenu, à l'architecture, aux laboratoires ou au système de validation. Seul ce fichier `AUDIT.md` a été créé.

**Fin de l'étape A — en attente de validation avant l'étape B (`PLAN_APPROFONDISSEMENT.md`).**
