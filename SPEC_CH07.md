# SPEC_CH07.md — Spécification fonctionnelle et pédagogique : Chapitre 7 « Mécanique classique simulée »

> **Statut** : spécification Étape 10 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH06.md` (réemploi du pas RK4, modèle direct des grilles). Ce fichier décrit le **delta** du Chapitre 7.
> **Traçabilité** : `r.wiki-dpend`, `r.myphysicslab`, `r.wiki-nbody`, `r.wiki-kepler`, `r.wiki-lyapunov`, réutilisés `r.mit-1803sc`, `r.scilectures`, `r.compphysics`, `r.scipy-ivp` — voir `INTEGRATION.md` §Chapitre 7.
> **Mission (ligne 59)** : « Ch. 7 : Mécanique classique simulée (pendule double chaotique, problème gravitationnel à N corps). *Labo : trajectoires dans l'espace des phases.* »

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : réutiliser TON `pas_rk4` du Chapitre 6, inchangé, sur quatre systèmes classiques à plusieurs degrés de liberté — pendule en grand angle (réduction d'ordre 2 → ordre 1, y = (θ, ω)), pendule double (quatre équations, une énergie E = ω₁² + ½ω₂² + ω₁ω₂·cos(θ₁−θ₂) − 2cos θ₁ − cos θ₂), orbite de Kepler (GM = 1, E = −0.5 et L = 1 PILE, orbite fermée) et N corps (la somme des paires, triangle rigide de Lagrange) — puis MESURER le chaos : deux jumelles déterministes à écart initial FIXE 1e-8 (aucune graine aléatoire) divergent en d ≈ d₀·e^(λt), λ = ln(d/d₀)/t — λ ≈ 0.79 à t = 10 s sur le double pendule, contre 1.000000 pile pour un oscillateur linéaire ; le défi chiffre les NEUF grandeurs de l'espace des phases et le labo les rend vivantes » |
| Durée estimée | ≈ 2 h 30 |
| Prérequis | Chapitre 6 validé ; réemploi direct de `pas_rk4` (Ch. 6 L1) et du diagnostic d'énergie (Ch. 5-6) |
| Progression | 6 étapes (5 leçons + mini-défi) — barre ÷ 6 |
| Déblocage suivant | Le mini-défi débloque le Chapitre 8 (« Bases de la mécanique quantique » : notation de Dirac, kets, amplitudes complexes, postulat de la mesure, qubit unique) avec son labo « sphère de Bloch 3D interactive » |
| Temps d'exécution max | 12 s (le défi : ~16 000 pas RK4 4-D en toute ≈ 0.5 s en Python pur) |
| Graines aléatoires | **Aucune** : les jumelles du chaos ont un écart initial DÉTERMINISTE et FIXE Δθ₁ = 1e-8 ; toute leçon est une ancre fermée ou re-calculée par un oracle indépendant |
| Labo | « Espace des phases en direct » (`labo_type: "phases"`), débloqué dès la leçon 4 |

## 2. Progression

### Leçon 1 — « L'ordre deux devient premier »

**Théorie (~170 mots)** : toute équation d'ordre deux se réduit en système D'ORDRE 1, le format unique de ton `pas_rk4`. Pour le pendule (m = L = g = 1, mesuré depuis la verticale) :

$$\theta'' = -\sin\theta \quad\Longrightarrow\quad y = \begin{pmatrix}\theta\\ \omega\end{pmatrix}, \qquad f(t, y) = \begin{pmatrix}\omega\\ -\sin\theta\end{pmatrix}.$$

La vitesse ω est passée en tête : la première composante de f EST la seconde inconnue — c'est toute la règle de réduction. Le champ est SINUS, pas linéaire : en petit angle, sin θ ≈ θ et le pendule ressemble à l'oscillateur du Ch. 5 (θ(2) ≈ θ₀·cos 2) ; en grand angle, la période s'allonge — θ₀ = 2.5 donne θ(4) = −2.0612 là où l'oscillation linéaire donne 2.5·cos 4 = −1.6341 (écart 0.427) : le sinθ complet n'est pas une subtilité, c'est tout le pendule. L'énergie mécanique E = ½ω² + 1 − cos θ se conserve EXACTEMENT dans la mécanique ; un intégrateur honnête la respecte : RK4 à Δt = 0.001 sur 1000 pas verrouille le dérive à 0.0 pile, là où Euler à Δt = 0.05 sur 20 pas la gonfle de +4.8·10⁻² — et le même `pas_rk4` du Ch. 6 s'applique sans une ligne de changement, juste la f à changer.

**Consigne** : recopiez `pas_rk4` (leçon 1 du Ch. 6) ; implémentez `pendule_pas(y, dt)` — renvoie UN pas de RK4 sur le système réduit y = np.array([θ, ω]) avec f = [ω, −sin θ] (tableau NumPy de 2 en sortie).

**Départ** (`ch7_l1_depart.py`) : `pas_rk4` à recopier (TODO), `f_pendule(t, y)` fourni, zone de tests locale avec repères (0.485086…, −0.118757…), énergie.

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| dt = 0 | `pendule_pas(np.array([0.7, −2.0]), 0.0)` == (0.7, −2.0), égalité exacte (identité) |
| pas figé | `pendule_pas(np.array([0.5, 0.0]), 0.25)` == (0.48508657048226594, −0.11875738207445709) (atol 1e-12 ; l'oracle de la suite re-calculé — RK4 indépendant — écart flottant ~1e-16) |
| réduction correcte | la première composante de `pendule_pas(y, dt)` vérifie θ₊ ≈ θ + ω·dt à l'échelle du pas (Δt = 0.001 sur les états figés (0.9, 0.4) et (−1.2, 0.8) : atol 2e-6) ET la seconde composante NE porte pas une accélération linéarisée en −θ en grand angle (test grand angle plus bas) |
| petit angle ≈ linéaire | série via `pendule_pas` (Δt = 0.01, n = 200) depuis θ₀ = 0.01 : |θ(2) − 0.01·cos 2| ≤ 1e-5 (mesuré 1.07e-7 — le régime linéaire existe) |
| grand angle ≠ linéaire | série (Δt = 0.001, n = 4000) depuis θ₀ = 2.5 : |θ(4) − 2.5·cos 4| ≥ 0.3 (mesuré 0.427 — sin θ et pas θ : la période s'allonge) |
| énergie fiable | même série : |E(fin)/E₀ − 1| ≤ 1e-9 (mesuré 1.3e-15, E₀ = 1.8011436155469336 propre à ce lancement) ; le message cite le miroir Euler mesuré par la suite : +4.829e-2 à Δt = 0.05, n = 20 de θ₀ = 0.5 |

**Indices** (après 2/4/6 échecs) :
1. « Réduire l'ordre : y = np.array([theta, omega]) et f(t, y) = np.array([y[1], -sin(y[0])]) — la vitesse passe en tête, l'accélération en queue. »
2. « pendule_pas(y, dt) = pas_rk4(f, 0.0, y, dt) — recopie ton pas_rk4 du Ch. 6, il travaille déjà sur des tableaux ; ne réinvente rien. »
3. « L'énergie de contrôle : E = 0.5*omega² + 1 − cos(theta) — si ta série la dérive en grand angle, vérifie que f porte bien sin(theta) et PAS theta. »

### Leçon 2 — « Le pendule double : quatre équations »

**Théorie (~180 mots)** : le pendule double, c'est la réduction d'ordre 2 appliquée DEUX fois : y = (θ₁, θ₂, ω₁, ω₂), quatre variables, quatre équations — les deux vitesses en tête, les deux accélérations derrière. À masses et longueurs égales (m = L = g = 1) et Δ = θ₁ − θ₂, les équations du mouvement se compactent avec den = 3 − cos(2Δ) :

$$\theta_1'' = \frac{-3\sin\theta_1 - \sin(\theta_1 - 2\theta_2) - 2\sin\Delta\,(\omega_2^2 + \omega_1^2\cos\Delta)}{\text{den}}, \qquad \theta_2'' = \frac{2\sin\Delta\,(2\omega_1^2 + 2\cos\theta_1 + \omega_2^2\cos\Delta)}{\text{den}}.$$

Vérifier un doublet d'équations, c'est facile de se croire bien : l'honnêteté passe par un ORACLE indépendant — les équations d'origine en forme de Lagrange, 2θ₁'' + cos Δ·θ₂'' = −2 sin θ₁ − sin Δ·ω₂² et cos Δ·θ₁'' + θ₂'' = − sin θ₂ + sin Δ·ω₁², résolues par Cramer (det = 2 − cos²Δ) : la forme compacte coïncide au 10⁻¹⁶ près (mesuré sur cinq états figés). L'énergie E = ω₁² + ½ω₂² + ω₁ω₂·cos Δ − 2cos θ₁ − cos θ₂ (ATTENTION au ω₁² ENTIER : le bras 1 emporte les deux poids en rotation avec lui) se conserve : RK4 Δt = 0.002 sur 2500 pas dérive de 2.3·10⁻¹⁴, contre 2.1·10⁻² pour Euler à Δt = 0.01 — et l'état (0, 0, 0, 0) est un équilibre exact : f y vaut zéro au bit près.

**Consigne** : recopiez `pas_rk4` (Ch. 6) ; implémentez `f_double(t, y)` — renvoie np.array([ω₁, ω₂, θ₁'', θ₂'']) (forme compacte VERROUILLÉE) ; `double_pas(y, dt)` — UN pas de RK4 sur `f_double` (tableau de 4) ; `energie_double(y)` — l'énergie ci-dessus.

**Départ** (`ch7_l2_depart.py`) : `pas_rk4` à recopier, squelettes des trois fonctions, zone de tests (repères : E(1.0, 0.5, 0, 0) = −1.9582, un pas figé).

**Grille de validation exacte** (6 tests ; ORACLE indépendant : Cramer recodé dans la suite)
| Test | Critère |
|---|---|
| f au repos | `f_double(0, [0, 0, 0, 0])` == (0, 0, 0, 0) au bit près (atol 1e-15 : l'équilibre pendule droit) |
| formule == Cramer | `f_double(0, y)` == l'oracle Cramer indépendant sur les CINQ états figés (0.3, −0.2, 0.5, 0.4), (1.0, 0.5, 0, 0), (2.0, 1.0, 0, 0), (−0.7, 1.3, 0.2, −0.1), (3.0, 2.0, 1.1, −0.8) — max écart ≤ 1e-12 (mesuré 1.11e-16) |
| un pas figé | `double_pas(np.array([1.0, 0.5, 0.0, 0.0]), 0.002)` == (0.9999979473792079, 0.5000008424940379, −0.0020526210851096135, 0.0008424951966417878) (rtol 1e-9, oracle RK4 re-calculé) |
| énergie | `energie_double((1.0, 0.5, 0, 0))` == −1.9581871736266523 ET `energie_double((2.0, 1.0, 0, 0))` == 0.29199136722614505 ET `energie_double((0, 0, 0, 0))` == −3.0 (atol 1e-12 — les ancres L2/L5/défi partent DE CETTE formule) |
| série fidèle + duel RK4 ≪ Euler | série de 2500 pas (Δt = 0.002) depuis (1.0, 0.5, 0, 0) : |E(fin)/E₀ − 1| ≤ 1e-9 (mesuré 2.3e-14) ET la dérive RK4 à Δt = 0.01, n = 500 reste ≤ 1e-8 (mesuré 1.8e-11) — le duel à MÊME Δt qu'Euler : 2.09e-2 (mesuré par la suite, ratio ~10⁹) |
| équilibre vivant | série de 100 pas (Δt = 0.01) depuis (0, 0, 0, 0) : max |y| == 0 exactement (un équilibre reste) |

**Indices** :
1. « f_double reçoit y = (θ1, θ2, w1, w2) et renvoie np.array([w1, w2, a1, a2]) — les vitesses passent d'abord, comme pour le pendule simple. »
2. « Forme verrouillée : d = θ1 − θ2 ; den = 3 − cos(2*d) ; a1 = (−3*sin(θ1) − sin(θ1 − 2*θ2) − 2*sin(d)*(w2² + w1²*cos(d)))/den ; a2 = 2*sin(d)*(2*w1² + 2*cos(θ1) + w2²*cos(d))/den. »
3. « L'énergie : E = w1² + 0.5*w2² + w1*w2*cos(d) − 2*cos(θ1) − cos(θ2) — le w1² est ENTIER : le bras 1 emporte les deux poids. Si ta série de 2500 pas dérive, c'est cette formule (ou les équations) qu'il faut revoir. »

### Leçon 3 — « Kepler : l'orbite fermée »

**Théorie (~170 mots)** : la gravitation, GM = 1 posé, s'écrit dans le même format d'ordre 1 : y = (x, y, vₓ, v_y) et

$$f(y) = \begin{pmatrix} v_x \\ v_y \\ -x/r^3 \\ -y/r^3 \end{pmatrix}, \qquad r = \sqrt{x^2 + y^2}.$$

Deux invariants se lisent PILE dans les ancres : E = ½v² − 1/r et le moment angulaire L = x·v_y − y·vₓ. Depuis (1, 0, 0, 1) : E = −0.5 EXACTEMENT et L = 1 EXACTEMENT — l'orbite circulaire (la vitesse² vaut exactement GM/r). Toute orbite bornée de ce champ est une ellipse fermée : depuis (1, 0, 0, 0.8), la convention vis-viva E = −GM/(2a) colle l'orbite à la géométrie — a = −1/(2E) = 0.7352941176470589 et e = 0.36 donnent r_min = a(1−e) = 0.47058823529411775 (mesuré 0.47058837, écart 1.4e-7 — le RK4 offre son écart discret) et r_max = a(1+e) = 1.0 pile. Et l'orbite revient : après T = 2π à Δt = T/1000, l'état revient à son point de départ à 2.3e-10 près. Les leçons d'intégration ne s'arrêtent PAS au chiffre, elles se LISENT aussi géométriquement — la fermeture est le test le plus honnête du chapitre jusqu'ici.

**Consigne** : recopiez `pas_rk4` ; implémentez `kepler_pas(y, dt)` — UN pas de RK4 sur f = [vₓ, v_y, −x/r³, −y/r³] — et `kepler_serie(y0, dt, n)` — renvoie la LISTE des n + 1 états (y₀ compté).

**Départ** (`ch7_l3_depart.py`) : `pas_rk4` à recopier, squelettes, zone de tests (repères : l'accélération pile (1, 0) : (−1, 0), un pas figé, l'énergie de départ).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| longueur/forme | `kepler_serie(y0, dt, 0)` renvoie [y₀] — longueur 1 ; `kepler_serie(y0, dt, 5)` → 6 états, le premier ==y₀ (égalité exacte) |
| un pas figé | `kepler_pas(np.array([1.0, 0.0, 0.0, 1.0]), 0.002)` == (0.9999980000006666, 0.001999998666666667, −0.0019999986666671666, 0.9999980000006666) (rtol 1e-9, oracle re-calculé) |
| orbite circulaire | série (Δt = 0.002, n = 2000) depuis (1, 0, 0, 1) : max |r_k − 1| ≤ 1e-9 sur TOUTE la série (mesuré 5.0e-13) |
| invariants PILE | même série : max |E + 0.5| ≤ 1e-12 ET max |L − 1| ≤ 1e-12 (mesuré ~2.4e-15) |
| retour à la période | série (Δt = 2π/1000, n = 1000) depuis (1, 0, 0, 1) : |y(1000) − y₀| ≤ 1e-8 (mesuré 2.3e-10 — l'orbite REVIENT) |
| ellipse vis-viva | série (Δt = 0.002, n = 3500) depuis (1, 0, 0, 0.8) : a = −1/(2E) = 0.7352941176470589, e = 0.36 ; |r_max − a(1+e)| ≤ 1e-6 (mesuré 0) ET |r_min − a(1−e)| ≤ 5e-6 (mesuré 1.4e-7) |

**Indices** :
1. « f(y) = np.array([y[2], y[3], -y[0]/r**3, -y[1]/r**3]) avec r = hypot(y[0], y[1]) — les vitesses d'abord, l'accélération en -1/r³. »
2. « kepler_serie : [y0] au départ, puis n fois y = kepler_pas(y, dt) en ajoutant chaque état — la liste COMPLÈTE, n + 1 valeurs. »
3. « L'invariants se lisent sur chaque état : E = 0.5*(vx² + vy²) − 1/r et L = x*vy − y*vx — sur une vraie orbite ils PIVOTE autour de −0.5 et 1 d'un poil seulement. »

### Leçon 4 — « N corps : la somme des paires »

**Théorie (~180 mots)** : le problème à N corps tient ENTIER dans une somme : l'accélération du corps i est la somme des tirées, paire par paire,

$$\vec a_i = \sum_{j \neq i} G\,m_j\,\frac{\vec r_j - \vec r_i}{\left|\vec r_j - \vec r_i\right|^3}, \qquad G = 1.$$

Chaque paire obéit à la 3e loi de Newton (aᵢ + aⱼ·mⱼ/mᵢ = 0), et le momentum total P = Σ mᵢ vᵢ se conserve — mesuré ici à 1.8e-15 sur 4000 pas RK4. La configuration de Lagrange à trois masses égales en triangle équilatéral de rayon R = 1 est une solution PARTICULIÈRE qui tourne harmonieusement : la force centripète de chaque corps vaut √3/3 (direction pile vers le centre), et il faut la vitesse tangentielle v = ω·R avec **v = √(√3/3) = 0.7598356856515925** — alors le triangle tourne RIGIDE : à t = 5 s (ω·5 d'angle), les positions intégrées collent au triangle tourné à 5.9e-13 près. Le demi-tour (t = T/2 = 4.134 s) se solde par un décalage fin de 4.3e-4 : à l'antipode, tout le monde s'est retrouvé. L'énergie totale E = Σ ½mᵢvᵢ² − Σᵢ<j G·mᵢmⱼ/rᵢⱼ se conserve à 6.7e-16 — le labo du Ch. 6 et le « duel » tenaient déjà ce genre de promesse ; ici c'est une constellation entière qui tient debout.

**Consigne** : recopiez `pas_rk4` ; implémentez `acc_n_corps(pos, masses)` — renvoie les accélérations (n, 2), aᵢ = Σⱼ≠ᵢ mⱼ(rⱼ−rᵢ)/|rⱼ−rᵢ|³ (G = 1) — ET `energie_n_corps(pos, vel, masses)` — l'énergie totale (cinétique + potentiel de somme des paires).

**Départ** (`ch7_l4_depart.py`) : squelettes des DEUX fonctions, la configuration de Lagrange fournie en repère, zone de tests (deux corps, trois corps).

**Grille de validation exacte** (6 tests ; les séries tournent sur TON `acc_n_corps` + le `pas_rk4` de référence)
| Test | Critère |
|---|---|
| deux corps | acc_n_corps([[1, 0], [−1, 0]], [1, 1]) == [(−0.25, 0), (0.25, 0)] (atol 1e-12) — la gravitation à r = 2 coûte 1/(2²) = 0.25 d'accélération par corps |
| 3e loi + conservation du momentum | m₀a₀ + m₁a₁ == 0 sur le doublet asymétrique (m = 2, 1) ET Σ mᵢaᵢ == 0 sur la config de Lagrange (atol 1e-12) ET momentum conservé sur la série Lagrange (Δt = 0.002, n = 2500) : max |P(fin) − P₀| ≤ 1e-12 (mesuré 2.4e-15) |
| Lagrange accélérations | la config équilatérale R = 1 (positions fournies) : normes d'accélérations == √3/3 = 0.5773502691896257 (atol 1e-9) ET direction pile centrale (⟨ra⟩ == −1, atol 1e-12) pour les trois |
| triangle rigide | série intégrée (Δt = 0.002, n = 2500, t = 5 s) sur TON acc_n_corps : écart max des positions au triangle rigide tourné de ω·5 (ω = √(√3/3)) ≤ 1e-9 (mesuré 5.9e-13) |
| énergie N corps | `energie_n_corps` == −√3/2 = −0.8660254037844386 sur la config de Lagrange (atol 1e-12) ET dérivée de l'énergie sur la série intégrée ≤ 1e-9 (mesuré 6.7e-16) |
| antipode | demi-période (n = 2067, ω = √(√3/3), t ≈ 4.134 s) : |pos(fin) + pos₀| ≤ 0.01 pour les trois corps (mesuré 4.3e-4 — chacun s'est retrouvé à l'opposé) |

**Indices** :
1. « La somme des paires : boucle sur i et j… Attention au i != j ; a[i] += m[j]*(rj − ri)/dist**3 — l'accélération pointe dans la direction i → j : vers le corps qui attire. »
2. « L'énergie : 0.5*m[i]*(vx² + vy²) pour la KINÉTIQUE, −m[i]*m[j]/dist en somme i < j pour la POTENTIELLE — elle est NÉGATIVE, c'est elle qui tient la constellation. »
3. « Le test rigide : ta série intégrée est comparée au triangle tourné de l'angle ω*t avec ω = sqrt(sqrt(3)/3) ≈ 0.7598 — si elle dérive, vérifie la boucle de la somme (positions de Lagrange à R = 1, vitesse tangentielle v = ω·R). »

### Leçon 5 — « Le chaos se mesure »

**Théorie (~170 mots)** : le chaos n'est pas une impression, c'est un NOMBRE. La méthode des jumelles : deux trajectoires IDENTIQUES sauf l'écart initial d = d₀ — ici Δθ₁ = 1e-8, DÉTERMINISTE et FIXE (aucune graine : le solveur et les pas sont identiques) — avancent côte à côte sous les MÊMES équations : d(t) = ‖y_A(t) − y_B(t)‖. Le double pendule à lancement (2.8, 2.2, 0, 0) : d₀ = 1.000000·10⁻⁸ → d(5 s) = 1.39·10⁻⁷ → d(10 s) = 2.65·10⁻⁵ — ratio d/d₀ = 2653 : la croissance est exponentielle,

$$d(t) \approx d_0\,e^{\lambda t} \quad\Longrightarrow\quad \lambda = \frac{\ln(d/d_0)}{t},$$

mesuré λ = 0.788. Bloqué à 1 en revanche : l'oscillateur linéaire, ratio = 1.000000 pile — ses jumelles gardent leur écart initial : le chaos est une propriété du SYSTÈME, pas de l'intégrateur. La définition STRICTE du λ (limite d₀ → 0) se vérifie en théorie : ici le λ MESURÉ dépend du pas temporel et du temps d'observation — c'est pourquoi le test le garde dans une fenêtre honnête [0.3, 1.5], avec le ratio borné en bas (≥ 100). La fidélité physique intacte : l'énergie des deux jumelles dérive de moins de 4.4e-10 — divergence des trajectoires OUI, déraille de l'intégrateur NON.

**Consigne** : recopiez `pas_rk4`, `f_double`, `double_pas` (leçon 2 de ce chapitre) ; implémentez `jumelles(dt=DT_L5, n=N_L5)` (DT_L5 = 0.005, N_L5 = 2000 — constantes IMPOSÉES) — lancement (2.8, 2.2, 0, 0) IMPOSÉ, jumelle partant de θ₁ + 1e-8 IMPOSÉ ; renvoie le dictionnaire de CINQ valeurs {"fin": état final de la principale, "finjumelle": état final de la jumelle, "distance": ‖fin − finjumelle‖, "ratio": distance/1e-8, "lyapunov": ln(ratio)/(n·dt)}.

**Départ** (`ch7_l5_depart.py`) : `pas_rk4`, `f_double`, `double_pas`, `energie_double` à recopier de la leçon 2, squelette `jumelles`, zone de tests.

**Grille de validation exacte** (6 tests ; ORACLE indépendant : les deux séries jumelles re-calculées à la main)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 5 clés (fin, finjumelle, distance, ratio, lyapunov), toutes non None |
| oracle des jumelles | jumelles(0.005, 2000) == l'oracle indépendant : fin = (−4.36741811337895, −7.4883908537985615, −0.958281168127632, 0.8829884202868438), finjumelle = (−4.3674068282359, −7.488380839385504, −0.9582663683263255, 0.8830044579996269), distance = 2.653083625830709e-05 (rtol 1e-9 sur les 4+4+1 valeurs) |
| ratio semblable | ratio ∈ [100, 2e4] (mesuré 2653.08) — ET le message cite le miroir régulier : oscillateur linéaire ratio = 1.000000 (re-calculé par la suite) |
| λ dans sa fenêtre | lyapunov ∈ [0.3, 1.5] (mesuré 0.7883) — l'écart initial est DÉTERMINISTE et FIXE : la fenêtre simplement honnête |
| cohérence interne | ratio == distance/1e-8 ET lyapunov == ln(ratio)/(n·dt) (rtol 1e-9 — le dictionnaire recoupe SOI-MÊME ses trois mesures) |
| physique saine | |E(fin)/E₀ − 1| ≤ 1e-7 pour la PRINCIPALE (mesuré 4.35e-10) — la divergence est le SYSTÈME ; l'énergie, elle, demeure |

**Indices** :
1. « Deux états : y_a = np.array([2.8, 2.2, 0., 0.]) et y_b = y_a.copy() puis y_b[0] += 1e-8 — la jumelle n'est PAS un nombre au hasard, c'est un écart DÉTERMINISTE. »
2. « n pas Dans CHAQUE série : y_a = double_pas(y_a, dt) et y_b = double_pas(y_b, dt) séparément — côte à côte, jamais l'un avec l'autre. »
3. « La mesure : distance = ‖fin_a − fin_b‖ (norme 2 des 4 composantes) ; ratio = distance/1e-8 ; lyapunov = log(ratio)/(n*dt) — les trois nombres racontent la MÊME histoire à trois échelles. »

### Mini-défi — « Le chaos chiffré »

**L'histoire** : tu as le pendule double (L2), la mesure des jumelles (L5), l'énergie qui se fait fidèle (L1-L2-L4). Il reste à assembler le TABLEAU DE BORD complet de l'espace des phases — les NEUF grandeurs qui décrivent en même temps la divergence ET la fidélité physique.

**Consigne** : recopiez `pas_rk4`, `f_double`, `double_pas`, `energie_double` (leçon 2) ; implémentez `espace_phases(dt=DT_DEFI, n=N_DEFI)` (constantes IMPOSÉES : DT_DEFI = 0.002 s, N_DEFI = 4000 pas → t_final = 8 s ; lancement (2.8, 2.2, 0, 0) IMPOSÉ ; jumelle DÉTERMINISTE : θ₁ + 1e-8 IMPOSÉ). Renvoie le dictionnaire de NEUF valeurs :

```python
resultat = {
    "fin":         …,  # état final de la PRINCIPALE — 4 composantes [θ1, θ2, ω1, ω2]
    "jumelle_fin": …,  # état final de la JUMELLE — 4 composantes
    "E0":          …,  # énergie INITIALE de la PRINCIPALE
    "Efin":        …,  # énergie finale de la PRINCIPALE
    "E0jumelle":   …,  # énergie INITIALE de la JUMELLE — sa PROPRE E₀ !
    "Efinjumelle": …,  # énergie finale de la JUMELLE
    "distance":    …,  # ‖fin − jumelle_fin‖ (norme 2, 4 composantes)
    "ratio":       …,  # distance / 1e-8
    "lyapunov":    …,  # ln(ratio) / (n·dt) = λ estimé
}
```

**Théorie (~160 mots)** : « fin » et « jumelle_fin » vivent ensemble, l'énergie aussi. La subtilité qui piège les solutions paresseuses : la jumelle a SA PROPRE énergie initiale — décalée de +6.70·10⁻⁹ de la principale (ΔE ≈ 2 sin θ₁ · 1e-8 : placer les deux bras à θ₁ + 1e-8 change le potentiel d'un poil). Tester la fidélité de la jumelle VIS-À-VIS de l'E₀ de la principale (écart 2.7e-9) est un RÉSIDU de l'écart initial, pas un dérangement du schéma ; le test honnête normalise l'énergie de la jumelle À SA PROPRE E₀ : dérive 2.7e-12 aussi fine que celle de la principale. Les ancres verrouillées : à t = 8 s, fin = (−3.421270416621245, −8.362379154308737, −0.07838487767432949, −0.3224999481633155), distance = 2.109340417107988e-06, ratio = 210.9, λ = 0.669 — dans la fenêtre [0.3, 1.5]. Le λ d'aujourd'hui (fenêtre L5 à λ = 0.788) diffère : l'exposant se mesure sur un temps d'observation différent (ici 8 s au lieu de 10) — c'est le comportement attendu d'un λ ESTIMÉ. Et le ratio à t = 2 s (4.61) ne présage RIEN du ratio à t = 8 (210.9) : le rythme d'une croissance exponentielle fluctue d'intervalles en intervalles — la moyenne se voit sur la durée LONGUE, pas sur le début.

**Grille de validation exacte** (8 tests ; ORACLE indépendant : les deux séries re-calculées par la suite, énergies comprises)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 9 clés (fin, jumelle_fin, E0, Efin, E0jumelle, Efinjumelle, distance, ratio, lyapunov), toutes non None |
| types | "fin" ET "jumelle_fin" sont des vecteurs de 4 nombres finis ; les 7 autres des flottants finis (un objet farfelu ou un inf/nan est rejeté) |
| ancre n = 1 | espace_phases(0.002, 1) == {"fin": (2.7999999959120134, 2.199998386380836, −4.088346712333044e-06, −0.0016136191838009642), "jumelle_fin": (2.800000005912035, 2.1999983863808183, −4.0883250287755536e-06, −0.0016136192017202615), "E0": 2.472945798592662, "E0jumelle": 2.472945805292425, "distance": 1.0000061263342364e-08, "ratio": ~1.000006} (rtol 1e-9 — UN PAS, et tout est déjà là : les DEUX E₀ distincts, l'écart en amont) |
| oracle pas à pas | espace_phases(0.002, 4000) : fin == oracle (rtol 1e-9) ET jumelle_fin == oracle (rtol 1e-9) ET distance == 2.109340417107988e-06 (rtol 1e-9) |
| fidélité principale | |Efin/E0 − 1| ≤ 1e-9 (mesuré 2.73e-12 — l'intégrateur conserve, comme aux leçons) |
| jumelle fidèle À SA PROPRE E₀ | |Efinjumelle/E0jumelle − 1| ≤ 1e-9 (mesuré 2.72e-12) — le message explique le piège : normalisée à l'E₀ de la PRINCIPALE, la dérive vaudrait 2.7e-9, un résidu du décalage initial, PAS une erreur du schéma |
| décalage initial honnête | 5e-9 ≤ (E0jumelle − E0) ≤ 9e-9 (mesuré +6.6998e-9) — la jumelle a vraiment été lancée décalée : une dict cousue main avec E0jumelle = E0 rate ce test |
| cohérence ratio/lyapunov + fenêtres | ratio == distance/1e-8 (rtol 1e-9) ET lyapunov == ln(ratio)/(n·dt) (rtol 1e-9) ET ratio ≥ 50 (mesuré 210.9) ET lyapunov ∈ [0.3, 1.5] (mesuré 0.669) |

**Console de succès** : « Chapitre 7 validé 🎉 — à t = 8 s : distance des jumelles = 2.11·10⁻⁶ pour un écart initial de 10⁻⁸ (ratio 210.9) → λ estimé = 0.669. Physique saine : dérives d'énergie 2.7e-12 des DEUX côtés — la jumelle normalisée à sa propre E₀ (décalée de +6.7e-9 de la principale). Le miroir régulier (oscillateur linéaire) donne ratio = 1.000000 : la divergence est le SYSTÈME, pas le schéma. Prochaine étape : le Ch. 8 — Bases de la mécanique quantique, où les états se comptent en kets et la mesure en amplitudes. »

**Console d'échec (défi)** : « les énergies des jumelles ne se recoupent pas : la jumelle a SA PROPRE énergie initiale (E0jumelle − E0 ≈ +6.7e-9 — déplacer les bras d'un poil change l'énergie). Si ton E0jumelle vaut EXACTEMENT ton E0, tu as cousu le dictionnaire à la main ou calculé l'énergie UNE fois : calcule energie_double sur les DEUX états initiaux. » ; « l'ORACLE des jumelles ne coïncide pas : les deux séries re-calculées par la suite (mêmes équations, Δt = 0.002, 4000 pas, écart initial DÉTERMINISTE 1e-8) finissent loin de tes valeurs — soit l'ordre des composantes n'est pas (θ1, θ2, ω1, ω2), soit la jumelle part d'un autre écart que 1e-8, soit tes équations du pendule double dérangent (relis la leçon 2 : l'ORACLE passe par Cramer). »

**Indices** :
1. « Deux séries SÉPARÉES : y_a depuis (2.8, 2.2, 0, 0), y_b depuis (2.8, 2.2, 0, 0) + 1e-8 sur θ1 — n = 4000 applications de double_pas (pas DT_DEFI) pour chacune. »
2. « Les DEUX énergies initiales s'évaluent AVANT de partir : E0 = energie_double(y_a_0) et E0jumelle = energie_double(y_b_0) — elles diffèrent de ~6.7e-9, c'est NORMAL et c'est le point du test. »
3. « Neuf clés pas une de moins : fin, jumelle_fin, E0, Efin, E0jumelle, Efinjumelle, distance, ratio, lyapunov — distance = ‖fin − jumelle_fin‖, ratio = distance/1e-8, lyapunov = log(ratio)/(DT_DEFI*N_DEFI). »

## 3. Labo « Espace des phases en direct » (`labo_type: "phases"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-6 : jamais le code de l'apprenant). Débloqué dès la **leçon 4** (`estDeverrouillee("l4")`). Le worker reste inchangé (aucune branche Python nouvelle).

**Contrôles (inspecteur** — `#inspecteur-7`)** :
| Contrôle | Bornes / valeurs | Effet |
|---|---|---|
| θ₁₀ (curseur `r-th1-phases`) | [0.5, 3.0], pas 0.05, défaut 2.8 | lancement de la principale — la zone énergétique du lancement |
| θ₂₀ (curseur `r-th2-phases`) | [0.0, 2.5], pas 0.05, défaut 2.2 | lancement de la deuxième jambe |
| durée (curseur `r-duree-phases`) | [2, 20], pas 1, défaut 10 | t_final en secondes — la courbe d'espace des phases en tire ses bornes |
| jumelle (case `cb-jumelle-phases`, défaut ON) | superpose la trajectoire jumelle ORANGE | la divergence visible — l'écart exagéré est DOCUMENTÉ |

**Noyau unique (JS, référence — tout est original, mêmes conventions que le défi/leçons)** :
- **pendule double 4-D** (m = L = g = 1 ; f à quatre composantes de la leçon 2, identique au bit près aux ancres Python — lancement (2.8, 2.2, 0, 0), dt = 0.002, n = 4000 → t = 8 s : fin (−3.42127…, −8.36238…, −0.0783849…, −0.3225) attendue à ~1e-9 : le pont Python↔JS a été confirmé bit à bit au Ch. 6 ; le même protocole s'applique ici) : RK4 à dt FIXE = 0.002 s (n = duree/0.002 pas — de 1000 à 10000 environ : ok en JS).
- **zone principale** : le PLAN DE PHASE (θ₁, ω₁) (axe X = θ₁ ∈ borné par la trajectoire, axe Y = ω₁), trajectoire principale BLEUE `#6fb7ff` ; jumelle ORANGE `#ffa552` avec un écart initial EXAGÉRÉ Δθ₁ = 1e-3 (cent mille fois le 1e-8 honnête des leçons — documenté dans la note d'inspecteur : à 1e-8 du vrai, les deux courbes se superposent entièrement ; l'écart 1e-3 les rend VISIBLES dès les premières secondes : distance ≈ 2.25 à t = 10 s) ; le point de départ marqué (cercle plein).
- **bande d'énergie** (bas, ~78 px comme au Ch. 5-6) : E(t)/E₀ des deux trajectoires (principale BLEUE, jumelle ORANGE, normalisée à SA PROPRE E₀ (le piège du défi, cité en sortie)) + repère E₀ = 1 (ocre `#c9a53a`) + zéro. Échelle bande : [0, 1.15·max(1, |E|)] — plafond automatique.
- **console pédagogique (bloc D)** : t_final, Δt fixe, n ; distance finale des deux trajectoires (l'écart VISUEL 1e-3) ; dérives d'énergie des deux (≈ 2.7e-12) ; la note honnête : « l'écart de la jumelle VISUELLE est exagéré (1e-3) pour être vu ; le λ CHIFFRÉ honnête se mesure à la leçon 5 et au défi (écart 1e-8) »

⚠️ Cas extrêmes couverts : à θ₁₀ = 3.0/θ₂₀ = 2.5 et durée = 20 (n ≈ 10000), θ1 plonge à −18.76 — le plan de phase adopte une échelle automatique (max |θ1|, ±max |ω1|) ; aucun NaN (dt fixe exact) ; la bande d'énergie reste lisible. Les labos Ch. 1-6 restent intacts et récupérables.

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 7, titre: "Mécanique classique simulée", json: "../content/lecons_ch07.json", labo: "phases" }`.
- SOURCES : ajout de `r.wiki-dpend`, `r.myphysicslab`, `r.wiki-nbody`, `r.wiki-kepler`, `r.wiki-lyapunov`.
- État : `etat.labo7 = { th1: 2.8, th2: 2.2, duree: 10, jumelle: true }` (défauts).
- `majModesLabo()` à 7 voix : `#labo-mode` masqué dès que le chapitre ≠ 1 ; un seul `#inspecteur-N` visible ; message de déblocage « dès la leçon 4 ».
- `dessiner()` : dispatch `phases` → `dessinerPhases()`.
- `initLabo7()` : cache les contrôles, greffe `input`/`change`, restauration depuis `etat.labo7`.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-7` après `#inspecteur-6` (curseurs `r-th1-phases` (0.5–3.0), `r-th2-phases` (0.0–2.5), `r-duree-phases` (2–20), case `cb-jumelle-phases`, note `.labo-note`) ; pied de page « Étape 10 : 7 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-7` (marge/label/range/select, règle `#labo-affichages`).

## 5. Critères d'acceptation Étape 10 (code)

1. Le chapitre 7 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 6.
2. Les 5 leçons jouables : départs, sandbox, ancres déterministes (écart de jumelles FIXE 1e-8, formes fermées, oracles indépendants re-calculés par les suites — Cramer pour le pendule double, RK4 re-calculé pour Kepler, rotation rigide pour N corps), messages pédagogiques conditionnels (forme compacte fausse face à l'oracle Cramer, E₀ de la jumelle partagé par erreur, jumelle aléatoire ou mal décalée, fenêtres du λ non honnêtes).
3. Laboratoire « Espace des phases en direct » : plan de phase principal BLEU #6fb7ff + jumelle ORANGE #ffa552 avec écart EXAGÉRÉ 1e-3 documenté (visible : distance ≈ 2.25 à t = 10) ; bande E(t)/E₀ à deux traces + repère E₀ ; curseurs θ₁₀ ∈ [0.5, 3.0] (pas 0.05, défaut 2.8), θ₂₀ ∈ [0.0, 2.5] (0.05, 2.2), durée ∈ [2, 20] (1, 10) ; case jumelle ON ; les labos Ch. 1-6 restent intacts et récupérables.
4. `python3 tools/selftest_ch07.py` : 100 % des tests avec les références + 2 contrôles négatifs probants (« PENTES » sur la leçon 2 — un pendule double à pente FIGÉE : un seul appel de f par pas ; « ORACLE » sur le défi — un dictionnaire cousu main aux énergies partagées).
5. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 7 (les 5 nouveaux ids HTTP 200 au 2026-11-10, titres conformes).
6. Aucune graine aléatoire dans le contenu du chapitre (chaque ancre est fermée, ou re-calculée de façon déterministe par un oracle indépendant ; les jumelles partent d'un écart FIXE).
7. Total du prototype après Étape 10 : **256 tests unitaires** (218 + 38 du Ch. 7) + **13 contrôles négatifs probants** (11 + 2).
