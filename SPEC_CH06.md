# SPEC_CH06.md — Spécification fonctionnelle et pédagogique : Chapitre 6 « Schéma de Runge-Kutta d'ordre 4 (RK4) »

> **Statut** : spécification Étape 9 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH05.md` (labo double-noyau + bande d'énergie, modèle direct de celui du Ch. 6). Ce fichier décrit le **delta** du Chapitre 6.
> **Traçabilité** : `r.wiki-rk4`, `r.scipy-ivp`, `r.mit-1803sc`, `r.scilectures`, `r.compphysics`, `r.wiki-sympl` — voir `INTEGRATION.md` §Chapitre 6.
> **Mission (ligne 58)** : « Ch. 6 : Schéma de Runge-Kutta d'ordre 4 (RK4). *Labo : duel en direct Euler Explicite vs Euler Symplectique vs RK4 sur la conservation de l'énergie mécanique.* » — le labo est un duel à **trois** intégrateurs.

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : remplacer la pente figée d'Euler par une moyenne pondérée de QUATRE pentes (`pas_rk4`, `rk4_serie`), lire le système linéaire comme une matrice M₄ au facteur d'énergie a² + b² = 1 − Δt⁶/72 + Δt⁸/576 (légèrement amortissant, contre ×(1 + Δt²) pour Euler), MESURER l'ordre sur un pas (≈ 2⁵ = 32 contre ≈ 2² = 4) et à temps fixé (≈ 4⁴ = 256 contre ≈ 4), puis aligner les trois intégrateurs au défi — Euler explicite déraille (E/E₀ = (1 + Δt²)^n = 20.72), le symplectique reste borné (1.0085), RK4 colle (0.99983). Honnêteté oblige : RK4 n'est pas symplectique — son écart d'énergie à 1 est d'ordre Δt⁶/72 (contre Δt² pour Euler : ~18 600 fois plus fin à Δt = 0.25), moyennant 4 évaluations de f par pas contre 1. » |
| Durée estimée | ≈ 2 h 00 |
| Prérequis | Chapitre 5 validé ; réemploi direct du système oscillateur (Ch. 5 L3), de `np.linalg.matrix_power` (Ch. 1) et des exactes e^(−t)/cos(t) |
| Progression | 6 étapes (5 leçons + mini-défi) — barre ÷ 6 |
| Déblocage suivant | Le mini-défi débloque le Chapitre 7 (« Mécanique classique simulée » : pendule double chaotique, N corps, trajectoires dans l'espace des phases) |
| Temps d'exécution max | 12 s (les séries du défi : 3 × 50 pas, < 0,05 s) |
| Graines aléatoires | **Aucune** (toutes les ancres sont fermées : polynôme de stabilité R(z), formes closes a, b, a² + b², rapports d'ordre mesurés, det(M_sym) = 1) |
| Labo | « Duel d'énergie en direct » (`labo_type: "rk4"`), débloqué dès la leçon 4 |

## 2. Progression

### Leçon 1 — « Les quatre pentes »

**Théorie (~170 mots)** : Euler tire toute sa précision d'UNE seule évaluation de pente, prise au DÉBUT du pas — et figée pendant Δt. Le schéma de Runge-Kutta classique d'ordre 4 (RK4) demande son avis à la pente QUATRE fois, puis fait la moyenne pondérée 1-2-2-1 :

$$k_1 = f(t_n,\, y_n), \quad k_2 = f\!\left(t_n + \tfrac{\Delta t}{2},\ y_n + \tfrac{\Delta t}{2} k_1\right), \quad k_3 = f\!\left(t_n + \tfrac{\Delta t}{2},\ y_n + \tfrac{\Delta t}{2} k_2\right), \quad k_4 = f(t_n + \Delta t,\ y_n + \Delta t\, k_3),$$

$$y_{n+1} = y_n + \frac{\Delta t}{6}\,\bigl(k_1 + 2k_2 + 2k_3 + k_4\bigr).$$

Les deux pentes du MILIEU comptent double : c'est la règle de Simpson déguisée. Deux ancres d'exactitude d'emblée : (1) sur f constante les quatre pentes coïncident — pas exact (rien à mal capturer) ; (2) sur f(t, y) = t la combinaison 1-2-2-1 avale INTÉGRALEMENT le polynôme : pas exact pour toute f polynomiale de degré ≤ 3 en t. Le prix du pas (4 évaluations de f) se paie très cher à l'erreur : sur y' = −y, Δt = 0.25 depuis y₀ = 2, RK4 donne 1.5576171875 contre l'exact 1.55760157 — écart 1.56·10⁻⁵, là où Euler (1.5) rate de 5.76·10⁻². Le même code marche pour un nombre et pour un système (tableau NumPy) — et sur tout système linéaire autonome y' = Ay, RK4 n'est rien d'autre que la multiplication par le **polynôme de stabilité** R(Δt·A) = I + Δt·A + (Δt·A)²/2 + (Δt·A)³/6 + (Δt·A)⁴/24 — la graine de la leçon 3.

**Consigne** : implémentez `pas_rk4(f, t, y, dt)` — renvoie `y + dt/6 * (k1 + 2*k2 + 2*k3 + k4)` avec les quatre pentes ; même nature que y (nombre OU tableau NumPy). La suite vérifie des ancres fermées, pas une opinion.

**Départ** (`ch6_l1_depart.py`) : squelette + `f_decroissance` (y' = −y), `f_temps` (y' = t), `f_osc` (système oscillateur), zone de tests locale.

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| f constante | `pas_rk4(lambda t, y: 2.5, 0.7, 1.3, 0.2)` = 1.8 exactement (atol 1e-12 — les quatre pentes coïncident) |
| décroissance y' = −y | `pas_rk4(f_decroissance, 0.0, 2.0, 0.25)` = 1.5576171875 (atol 1e-12 ; l'exact vaut 2·e^(−0.25) = 1.55760157 — écart RK4 = 1.56e-5, écart Euler = 5.76e-2, inscrits dans le message) |
| quadrature exacte y' = t | `pas_rk4(f_temps, 1.3, 0.9, 0.37)` == 0.9 + (1.67² − 1.3²)/2 (atol 1e-9 — Simpson implicite, degré ≤ 3 avalé) |
| système == R(Δt·A)·y | sur les états figés (0.7, −1.2), (1, 0), (0, 1), (−0.5, 0.5) à Δt = 0.25 : `pas_rk4(f_osc, …)` == [[a, b], [−b, a]] @ y avec a = 1 − Δt²/2 + Δt⁴/24, b = Δt − Δt³/6 (atol 1e-12 ; diff flottante mesurée ≤ 4.4e-16) |
| Δt = 0 | le pas est l'identité, scalaire ET tableau (égalité exacte) |
| RK4 ≪ Euler, un pas | depuis 2.0 à Δt = 0.25 sur f = −y : |pas_rk4 − exact| ≤ |euler − exact|/100 (1.56e-5 ≤ 5.76e-4 ; ratio réel 3687) |

**Indices** (après 2/4/6 échecs) :
1. « Les pentes s'enchaînent : k1 = f(t, y) ; k2 = f(t + dt/2, y + dt*k1/2) ; k3 = f(t + dt/2, y + dt*k2/2) ; k4 = f(t + dt, y + dt*k3) — chacune part de l'état construit avec la PRÉCÉDENTE. »
2. « La synthèse pondère le milieu en double : return y + dt/6*(k1 + 2*k2 + 2*k3 + k4) — 1-2-2-1, pas les quatre pentes à plat. »
3. « Le même code marche pour un tableau : chaque pente est un tableau NumPy de même forme que y (f_osc renvoie déjà np.array([v, -x])) — rien à écrire de plus pour les systèmes. »

### Leçon 2 — « La série pas à pas »

**Théorie (~170 mots)** : la simulation, c'est toujours le pas répété : y₀, y₁, …, y_n (n + 1 valeurs), chaque temps valant t_k = t₀ + k·Δt. Sur f(t, y) = −y, le pas se factorise encore — chaque pente vaut −(état courant) — donc :

$$y_n = y_0\,R(-\Delta t)^{n}, \qquad R(z) = 1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}.$$

Un produit géométrique EXACT (le R(z) est le polynôme de stabilité, déjà vu en leçon 1). Contre l'exact y₀·e^(−t) : R(−z) = e^(−z) − z⁵/120 + … — le pas RK4 retrouve l'exact au cinquième ordre seulement, là où (1 − Δt) rate dès le second. Côté exactitude INTÉGRALE : pour f polynomiale de degré ≤ 3 en t (t, t², t³), chaque pas recompose exactement l'anti-dérivée — la série RK4 de y' = t finit sur ((t₀ + n·Δt)² − t₀²)/2 à 0 près (erreur NULLE, pas « petite » : Simpson avalait déjà le degré 3). Le miroir d'Euler (leçon 2 du Ch. 5) trébuche sur le même cas : Δt²·n(n−1)/2 s'accumule — à temps fixé, l'ordre 1 d'Euler se voit en gros ; l'ordre 4 de RK4, lui, disparaît du paysage.

**Consigne** : recopiez `pas_rk4` (leçon 1) ; implémentez `rk4_serie(f, y0, dt, n, t0=0.0)` — la liste COMPLÈTE, n + 1 valeurs (y₀ compté) ; f reçoit le temps t_k = t₀ + k·Δt.

**Grille de validation exacte** (oracle par polynôme R indépendant)
| Test | Critère |
|---|---|
| n = 0 | renvoie [y₀] — longueur 1, seul point initial |
| longueur/forme | n = 8 → 9 valeurs, liste ou tableau 1-D |
| produit géométrique | f = −y, y₀ = 2.0, Δt = 0.3, n = 12 : la série == 2·R(−0.3)^k pour tout k (rtol 1e-9 ; écart flottant mesuré 3.3e-16) |
| série exacte sur y' = t | t₀ = 0, y₀ = 0.5, Δt = 0.25, n = 8 : y_n == 2.5 = y₀ + (2² − 0)/2 (atol 1e-9 — Euler donnerait 0.5 + Δt²·n(n−1)/2 = 2.25 : l'ordre 1 se voit en gros) |
| t₀ honoré | y' = t avec t₀ = 1.0, y₀ = 0.0, Δt = 0.25, n = 8 : y_n == (3² − 1²)/2 = 4.0 (atol 1e-9 — le temps passé à f est t₀ + k·Δt, pas k·Δt) |
| RK4 ≪ Euler sur la série | f = −y, Δt = 0.5, n = 20 : e_rk4 = |fin_rk4 − e^(−10)| ≤ e_euler/50 (3.61e-7 contre 4.44e-5, ratio réel 123) |

**Indices** :
1. « Chaque itération : y = pas_rk4(f, t_k, y, dt), puis t_k += dt — le temps avance en parallèle de l'état. »
2. « La liste COMPLÈTE : [y0] au départ, n applications — n + 1 valeurs, pas seulement y_n : la leçon 3 et le défi en tirent les courbes. »
3. « Sur y' = t la série tombe pile sur l'exacte : RK4 intègre les polynômes de degré ≤ 3 sans erreur — la récompense de la pondération 1-2-2-1. »

### Leçon 3 — « La matrice M₄ et l'énergie »

**Théorie (~180 mots)** : RK4 garde la propriété qui faisait bondir l'oscillateur au Ch. 5 : le système linéaire se lit d'un coup matriciellement. Pour y' = Ay (autonome, linéaire), chaque pente est linéaire en y, et tout se compose en une seule multiplication :

$$\text{pas\_rk4}(y) = R(\Delta t\, A)\,y, \qquad R(z) = I + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}.$$

Pour l'oscillateur (ω = 1), A = [[0, 1], [−1, 0]] et A² = −I, A³ = −A, A⁴ = I — il ne reste que des nombres :

$$M_4 = \begin{pmatrix} a & b \\ -b & a \end{pmatrix}, \qquad a = 1 - \frac{\Delta t^2}{2} + \frac{\Delta t^4}{24}, \qquad b = \Delta t - \frac{\Delta t^3}{6}.$$

M₄ tourne ET homothétie : ses colonnes ont la même norme √(a² + b²), donc l'étirement est le même pour tout y. Et puisque ⟨y, Ay⟩ = 0 et |Ay| = |y|, l'énergie se rescale EXACTEMENT :

$$\frac{E(y_+)}{E(y)} = a^2 + b^2 = \left|R(i\,\Delta t)\right|^2 = 1 - \frac{\Delta t^6}{72} + \frac{\Delta t^8}{576} - \cdots$$

Le facteur est SOUS 1 (RK4 est faiblement AMORTISSANT) et son écart à 1 n'arrive qu'au sixième rang : à Δt = 0.25 il vaut 1 − 3.36·10⁻⁶, contre 1 + Δt² = 1.0625 pour Euler — ~18 600 fois plus fin. Sur la série : **E_n/E₀ = (a² + b²)^n** — forme fermée, mesurée à ~10⁻¹⁴ près — qui donne au duel du labo sa courbe de référence.

**Consigne** : recopiez `pas_rk4` (leçon 1) — `f_osc` est fourni dans le départ ; implémentez `pas_rk4_oscillateur(y, dt)` : le pas de RK4 appliqué au système entier y = np.array([x, v]).

**Grille de validation exacte** (oracle matriciel indépendant)
| Test | Critère |
|---|---|
| pas matriciel | sur les états figés (0.7, −1.2), (1, 0), (0, 1), (−0.5, 0.5) à Δt = 0.25 : `pas_rk4_oscillateur(y, 0.25)` == M₄ @ y avec a = 1 − 0.03125 + 0.25⁴/24, b = 0.25 − 0.25³/6 (atol 1e-12 ; diff flottante mesurée ≤ 4.4e-16) |
| oracle matriciel | série de 25 pas (Δt = 0.2, depuis [1, 0]) == np.linalg.matrix_power(M₄(0.2), k) @ [1, 0] à chaque k (rtol 1e-9) |
| facteur du pas unique | E(y₊)/E(y) == a² + b² pour les quatre états figés à Δt = 0.25 (atol 1e-9) |
| formule sur la série | E_k/E₀ == (a² + b²)^k sur 300 pas de Δt = 0.5 depuis [1, 0] (rtol 1e-9 ; écart flottant mesuré 1.5e-14) |
| duel fenêtre | Δt = 0.5, n = 10 : E_rk4/E₀ ∈ [0.99, 1.01] (mesuré 0.99790 — l'Euler au comparatif : (1.25)^10 = 9.3132) ET E_rk4 ≤ (1 + dt²)^n/5 |
| Δt = 0 | pas identique (égalité exacte, scalaire et tableau) |

**Indices** :
1. « pas_rk4_oscillateur(y, dt) = pas_rk4(f_osc, 0.0, y, dt) — recopiez votre pas_rk4 de la leçon 1. »
2. « Forme fermée du pas : y₊ = [a·x + b·v, −b·x + a·v] avec a = 1 − dt²/2 + dt⁴/24 et b = dt − dt³/6 — le facteur (a² + b²) règle l'énergie à chaque pas. »
3. « L'énergie RK4 bouge TRES lentement (facteur 1 − dt⁶/72) — pas un bug de ta fonction, c'est le schéma : contrairement à Euler (1 + dt²), elle dérive AUSSI mais vers le bas, et bien plus doucement. »

### Leçon 4 — « L'ordre qui se mesure »

**Théorie (~170 mots)** : l'ordre d'un schéma n'est pas une étiquette, c'est un RAPPORT MESURABLE. Définition de base : e(Δt) = |y₁(à partir de l'exact y₀) − y_exact(Δt)| — l'erreur d'UN pas, sur y' = −y depuis y₀ = 1 :

$$e_{\text{Euler}}(\Delta t) = \left|(1 - \Delta t) - e^{-\Delta t}\right| \approx \frac{\Delta t^2}{2}, \qquad e_{\text{RK4}}(\Delta t) = \left|R(-\Delta t) - e^{-\Delta t}\right| \approx \frac{\Delta t^5}{120}.$$

Deux formes closes, toutes deux calculables au millimètre (le R(−Δt) vient du polynôme de stabilité). Halve le pas, mesure le rapport :

$$\frac{e(\Delta t)}{e(\Delta t/2)} \approx \begin{cases} 2^2 = 4 & \text{(Euler, ordre 1 : mesuré 3.872)} \\ 2^5 = 32 & \text{(RK4 : erreur locale } O(h^5)\text{, mesuré 31.480)} \end{cases}$$

Le rapport euler/rk4 à Δt = 0.2 vaut 0.01873075/2.58·10⁻⁶ ≈ 7259 — mille fois mieux pour quatre fois plus d'évaluations de f… c'est LE compromis qui justifie le chapitre, et la raison pour laquelle les intégrateurs de production (doc SciPy `solve_ivp`) sont des Runge-Kutta explicites à pas adaptatif.

**Consigne** : implémentez `erreurs_un_pas(dt)` — renvoie le dictionnaire `{"euler": …, "rk4": …}` : les DEUX erreurs d'un pas sur f = −y depuis y₀ = 1 (Euler = 1 − Δt utilisé au pas, RK4 = ton pas_rk4 de la leçon 1).

**Grille de validation exacte** (formes closes des DEUX erreurs, recalculées hors leçon)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les clés "euler" et "rk4", toutes deux non None |
| forme close Euler | à dt = 0.2 : `erreurs["euler"]` == |(0.8) − e^(−0.2)| = 0.0187307531 (atol 1e-12) |
| forme close RK4 | à dt = 0.2 : `erreurs["rk4"]` == |R(−0.2) − e^(−0.2)| = 2.58025535e-06 (atol 1e-12, R recalculé par l'oracle) |
| RK4 ≪ Euler | erreurs["rk4"] ≤ erreurs["euler"]/100 (ratio réel à dt = 0.2 : 7259) |
| ordre mesuré d'Euler | e(0.2)/e(0.1) ∈ [3.5, 4.3] — l'ordre 1 : rapport ≈ 2² = 4 (mesuré 3.8720) |
| ordre mesuré de RK4 | e(0.2)/e(0.1) ∈ [28, 35] — l'erreur locale O(h⁵) : rapport ≈ 2⁵ = 32 (mesuré 31.480) |

**Indices** :
1. « euler : |(1 − dt) − exp(−dt)| — un pas d'Euler depuis 1.0, recodé en une ligne. »
2. « rk4 : |R(−dt) − exp(−dt)| avec R(z) = 1 + z + z²/2 + z³/6 + z⁴/24 — ou, équivalent : un pas de ta fonction pas_rk4 depuis 1.0, moins l'exact. »
3. « Le dictionnaire renvoyé doit porter les clés "euler" et "rk4" — pas "e" ni "methode_1" : les tests lisent les clés nommées. »

### Leçon 5 — « L'erreur à temps fixé »

**Théorie (~170 mots)** : l'erreur locale ne suffit pas : une simulation enchaîne n pas, les erreurs s'accumulent. Les erreurs locales O(Δt²) (Euler) et O(Δt⁵) (RK4) se cumulent sur n = T/Δt pas : l'erreur GLOBALE vaut O(Δt) pour Euler (un ordre de perdu), O(Δt⁴) pour RK4. La mesure honnête se fait À TEMPS PHYSIQUE FIXÉ : t = n·Δt constant, seul le pas change :

$$e(\Delta t) = \left|y_n - e^{-t}\right|, \qquad y_n = y_0\,(1 - \Delta t)^n \ \text{(Euler)}, \qquad y_n = y_0\,R(-\Delta t)^n \ \text{(RK4)}.$$

À t = 2 s fixé : Euler e(0.2, n = 10) = 2.80·10⁻² et e(0.05, n = 40) = 6.82·10⁻³ — rapport **4.10** ≈ 4 (ordre 1 : refiler le pas par 4 fait perdre un facteur 4). RK4 : e(0.1, n = 20) = 2.45·10⁻⁷ et e(0.025, n = 80) = 9.0·10⁻¹⁰ — rapport **272.5**, proche de 4⁴ = 256… mais PAS pile : le développement de l'erreur globale contient des termes correcteurs (en Δt⁵ et au-delà) qui tirent le rapport mesuré légèrement au-dessus de l'asymptote — c'est précisément ce que le test observe (fenêtre [250, 290]). Ordre 1 → rapport ≈ 4 ; ordre 4 → rapport ≈ 4·4·4·4 = 256 : la précision de la simulation ENTIÈRE se règle ici, pas juste celle d'un pas.

**Consigne** : recopiez `pas_rk4` (leçon 1) et sa série (leçon 2, ou n applications de pas) ; implémentez `erreurs_ordre(dt, n)` — renvoie `{"euler": …, "rk4": …}` : l'erreur GLOBALE à t = n·dt FIXÉ, sur f = −y depuis y₀ = 1 (fin de série moins e^(−n·dt)).

**Grille de validation exacte** (formes closes globales des DEUX schémas)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les clés "euler" et "rk4", toutes deux non None |
| forme close Euler | à dt = 0.1, n = 20 (t = 2 s) : erreurs["euler"] == |(0.9)^20 − e^(−2)| = 1.3759e-02 (atol 1e-12) |
| forme close RK4 | à dt = 0.1, n = 20 : erreurs["rk4"] == |R(−0.1)^20 − e^(−2)| = 2.4519e-07 (atol 1e-12 — les séries flottantes coïncident à ~1e-15 près, mesuré) |
| RK4 ≪ Euler global | à dt = 0.2, n = 10 : erreurs["rk4"] ≤ erreurs["euler"]/100 (4.2652e-06 contre 2.7961e-02 ; ratio réel 6556) |
| ordre global de RK4 | e_rk4(0.1, 20)/e_rk4(0.025, 80) ∈ [250, 290] — même t = 2 s : rapport ≈ 4⁴ = 256, mesuré 272.5 (termes correcteurs) |
| ordre global d'Euler | e_euler(0.2, 10)/e_euler(0.05, 40) ∈ [3.7, 4.4] — rapport ≈ 4 (mesuré 4.0980) ; l'écart entre les deux rapports fait le classement : 272 contre 4 |

**Indices** :
1. « erreur Euler : fin de série − exp(−n·dt), la série d'Euler du Ch. 5 (n fois y ← (1 − dt)·y depuis 1.0). »
2. « erreur RK4 : n applications de ton pas_rk4 — ou la série de la leçon 2 — moins le MÊME e^(−n·dt) : même temps FIXÉ des deux côtés. »
3. « n change avec dt pour garder t = n·dt constant : (0.1, 20) et (0.025, 80) tombent tous deux sur t = 2 s — c'est la seule façon de mesurer un ordre. »

### Mini-défi — « Le grand duel d'énergie »

**L'histoire** : tu as le pas RK4 (L1), la matrice M₄ (L3), l'ordre mesuré (L4). Il reste à aligner les trois intégrateurs et à juger la conservation de l'énergie mécanique — le cœur de la mission du chapitre.

**Consigne** : implémentez `duel_energie(dt=DT_DEFI, n=N_DEFI)` (constantes IMPOSÉES : DT_DEFI = 0.25 s, N_DEFI = 50 pas → t_final = 12.5 s ; oscillateur ω = 1, (x₀, v₀) = (1, 0) IMPOSÉ ; pas de frottement). Trois pas à coder (formules VERROUILLÉES de l'énoncé) :

```python
# Euler explicite (Ch. 5) : la position avance avec l'ANCIENNE v
v_new = v - dt * x          # la pente sur v, prise à l'ancienne x
x_new = x + dt * v          # ← l'ancienne v (les deux pentes "congelées")

# Euler symplectique / semi-implicite (le 3e concurrent) : v D'ABORD, puis x avec la NOUVELLE v
v_new = v - dt * x          # ① pareil qu'Euler…
x_new = x + dt * v_new      # ② …mais x avance avec la v FRAÎCHE : toute la différence.

# RK4 (Ch. 6) : les quatre pentes de la leçon 1, f(y) = f_osc(y) = (v, −x)
```

`duel_energie` renvoie le dictionnaire de SIX flottants :

```python
resultat = {
    "euler_x":  …,  # x final après n pas — Euler explicite
    "sympl_x":  …,  # x final — Euler symplectique
    "rk4_x":    …,  # x final — RK4
    "euler_E":  …,  # E/E₀ final — Euler explicite
    "sympl_E":  …,  # idem — symplectique
    "rk4_E":    …,  # idem — RK4
}   # E = ½(x² + v²), E₀ = ½(1² + 0²) : les E sont normalisés par l'état initial
```

**Théorie (~150 mots)** : à chaque pas, les trois schémas sont linéaires : M_E = [[1, Δt], [−Δt, 1]] (det = 1 + Δt² = 1.0625 — c'est le facteur d'énergie du Ch. 5), M_sym = [[1 − Δt², Δt], [−Δt, 1]] (det = 1 PILE — les valeurs propres ont un module PILE 1 : le schéma tourne sans jamais étirer ni écraser), M₄ (facteur a² + b² = 1 − 3.36·10⁻⁶). Cinquante pas plus tard (n = 50, t = 12.5 s), le duel est sans appel : E_euler = 20.7227 ((1 + Δt²)^50 exactement), E_sympl = 1.0085 (borné, oscillant), E_rk4 = 0.9998 (collé). Positions contre l'exact cos(12.5) = 0.9978 : x_euler = 4.3248 (raté de 3.33), x_sympl = 1.0037 (écart 0.0059 — la fréquence modifiée cos(θ̃) = 1 − Δt²/2 est presque la bonne), x_rk4 = 0.99769 (écart 0.00011). Chaque concurrent a son portrait honnête : Euler explicite déraille, le symplectique borne (mais décale la fréquence), RK4 colle presque — pour 4 évaluations de f par pas, moyennant un léger amortissement à manier du bout des doigts.

**Grille de validation exacte** (oracle indépendant : les TROIS séries pas à pas recodées à la main dans la suite + formes closes)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 6 clés (euler_x, sympl_x, rk4_x, euler_E, sympl_E, rk4_E), toutes non None |
| types | les 6 valeurs sont des flottants finis (un type farfelu ou un inf/nan est rejeté) |
| ancre n = 1 | duel(0.25, 1) == {"euler_x": 1.0, "sympl_x": 0.9375, "rk4_x": 0.9689127604166666, "euler_E": 1.0625, "sympl_E": 0.94140625, "rk4_E": 0.9999966356489393} (rtol 1e-9 ; les six fermées recalculées par l'oracle) |
| oracle pas à pas | duel(0.25, 50) == la série indépendante recomputée dans la suite (rtol 1e-9 sur les 6 valeurs : 4.3247860, 1.0036668, 0.9976879, 20.7227285, 1.0084927, 0.9998318) |
| décrochage d'Euler fermé | duel()["euler_E"] == (1 + 0.0625)^50 = 20.7227284531 (rtol 1e-9 — la forme fermée (1 + Δt²)^n du Ch. 5) |
| RK4 fermé qui colle | duel()["rk4_E"] == (a² + b²)^50 = 0.9998317963 (rtol 1e-9) ET |E_rk4 − 1| ≤ 0.01 |
| symplectique borné | duel()["sympl_E"] ∈ [0.85, 1.10] (les facteurs par pas sont compris dans [0.9394, 1.0645] — l'énergie oscille dans ce couloir, mesuré 1.00849) |
| verdict des positions | |x_rk4 − cos(12.5)| ≤ 0.05 (0.00011) ET |x_sympl − cos(12.5)| ≤ 0.05 (0.00587) ET |x_euler − cos(12.5)| ≥ 1.5 (3.327) |

**Console de succès** : « Chapitre 6 validé 🎉 — sur 50 pas : E Euler = 20.72 (déraille), E symplectique = 1.0085 (borné), E RK4 = 0.99983 (colle). Positions contre cos(12.5) : écart Euler = 3.33, symplectique = 5.9·10⁻³, RK4 = 1.1·10⁻⁴. La mission du chapitre est tenue : la conservation de l'énergie est CHIFFRÉE pour les trois. Prochaine étape : le Ch. 7 — pendule double chaotique et N corps, là où aucune forme fermée ne te sauvera. »

**Console d'échec (défi)** : « le verdict n'est pas au rendez-vous : E_euler devait donner ≈ 20.72 = (1 + Δt²)^50. Une valeur proche de 1 pour Euler, c'est le schéma SYMPLECTIQUE (ou un Euler où x avance avec la nouvelle v) — le classement est TRANCHE : gros pour Euler, borné pour symplectique, collé pour RK4. » ; « pas mélangés : le symplectique fait v (ancienne x) D'ABORD, puis x avec la NOUVELLE v. Si ton symplectique renvoie x = 1 après un pas (au lieu de 0.9375), tu as avancé x avec l'ancienne v. »

**Indices** :
1. « Trois états séparés partent du même (1.0, 0.0) : garde (xe, ve), (xs, vs), (xr, vr) sur copie et applique TON pas à chacun, n fois. »
2. « La seule différence entre Euler et symplectique : x_new = x + dt*v (ANCIENNE) contre x_new = x + dt*v_new (NOUVELLE). Pas une lettre de plus — et pourtant le duel d'énergie n'a plus rien à voir. »
3. « RK4 réutilise ta fonction pas_rk4 (leçon 1) sur y = np.array([x, v]) avec f_osc(y) = (v, −x) ; E/E₀ = (x² + v²)/(1² + 0²) — le E₀ s'annule des deux côtés, pas besoin de ½. »

## 3. Labo « Duel d'énergie en direct » (`labo_type: "rk4"` — TROIS intégrateurs)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-5 : jamais le code de l'apprenant). Débloqué dès la **leçon 4** (`estDeverrouillee("l4")`). Le worker reste inchangé (aucune branche Python nouvelle).

**Contrôles (inspecteur delta du Ch. 6)** :
| Contrôle | Bornes / valeurs | Effet |
|---|---|---|
| Δt (curseur) | [0.10, 0.40], pas 0.01, défaut 0.25 | le pas de temps du duel — la grandeur libre du chapitre |
| nombre de pas n (curseur) | [10, 60], pas 5, défaut 50 | la durée du duel, t = n·Δt (fenêtre ajustée par les deux curseurs, de ~1 s à ~24 s) |
| solution exacte / formules (case, défaut on) | superpose cos(t) exact sur la zone principale ET les deux formes fermées ((1 + Δt²)^k, (a² + b²)^k) sur la bande d'énergie | le miroir fermé du chapitre |

**Noyau unique (JS, référence — tout est original, mêmes conventions que le défi/leçons)** :
- **oscillateur harmonique** (ω = 1), y₀ = (1, 0) ; exact : (cos t, −sin t) ; n·dt pas, et à CHAQUE pas les trois états séparés avancent — même convention que le défi : Euler = ancienne v ; symplectique = v d'abord puis x avec la NOUVELLE v ; RK4 = quatre pentes (formules commentées en français dans le JS).
- **zone principale** (haut) : x(t) des TROIS intégrateurs superposés + cos(t) exacte en pointillé gris si la case est on. Palette : Euler bleu `#6fb7ff`, symplectique orange `#ffa552`, RK4 vert `#7ad97a`, exact gris `#7a8aa0`. Échelle Y symétrique ±plaf, plaf = max(1, max|x| des trois)·1.08, courbes bornées à la zone (aucun débordement).
- **bande d'énergie** (bas, ~78 px comme au Ch. 5) : E(t)/E₀ des TROIS intégrateurs (même palette) + repère E₀ = 1 (ocre `#c9a53a`) + zéro. Si la case est on : les fermes (1 + Δt²)^k (bleu pointillé) et (a² + b²)^k (vert pointillé) superposées — elles épousent les traces mesurées à ~1e-14 près : la bande rend le classement visuel SANS goût subjectif. Échelle bande : [0, 1.15·max(E mesurées, 1)] — plafond automatique, aucune programmation de borne à la main.
- **console pédagogique (bloc D)** : Δt, n, t_final ; E_final/E₀ des trois + les deux fermes + écart relatif mesure/ferme pour RK4 ; écarts de position finale des trois vs cos(t_fin) ; rappel honnête (« Euler explicite enfle en (1 + Δt²)^n ; le symplectique borne — det M_sym = 1, valeurs propres sur le cercle unité — mais décale la fréquence (cos θ̃ = 1 − Δt²/2) ; RK4 est amortissant 1 − Δt⁶/72, trois ordres de plus que la dérive d'Euler… pour 4 évaluations de f par pas ; en production on lance des Runge-Kutta adaptatifs (doc SciPy `solve_ivp` en pointeur) »).

⚠️ Cas extrême géré : à Δt = 0.40/n = 60, l'amplitude Euler dépasse 800 → le plafond grandit automatiquement (max des trois) et la bande d'énergie est bornée à 1.15·max(E) : l'exacte reste lisible par contraste, aucun NaN (Δt ≥ 0.10 garanti par le curseur).

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 6, titre: "Schéma de Runge-Kutta d'ordre 4 (RK4)", json: "../content/lecons_ch06.json", labo: "rk4" }`.
- SOURCES : ajout de `r.wiki-rk4`, `r.scipy-ivp`.
- État : `etat.labo6 = { dt, n, exacte }` (défauts : 0.25, 50, true).
- `majModesLabo()` à 6 voix : `#labo-mode` masqué dès que le chapitre ≠ 1 ; un seul `#inspecteur-N` visible ; message de déblocage « dès la leçon 4 ».
- `dessiner()` : dispatch `rk4` → `dessinerRk4()`.
- `initLabo6()` : cache les contrôles, greffe `input`/`change`, restauration depuis `etat.labo6`.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-6` après `#inspecteur-5` (curseurs `r-dt-rk4` (0.10–0.40) / `r-n-rk4` (10–60), case `cb-exacte-rk4`, note `.labo-note`) ; pied de page mis à jour (« Étape 9 : 6 chapitres »).
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-6` (marge/label/range/select, règle `#labo-affichages`).

## 5. Critères d'acceptation Étape 9 (code)

1. Le chapitre 6 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 5.
2. Les 5 leçons jouables : départs, sandbox, suites exactes déterministes (polynôme R, formes closes a/b, rapports d'ordre, fenêtres [250, 290] et [3.7, 4.4]), messages pédagogiques conditionnels (pentes non chaînées, pondération fausse, clés farfelues, n = 0 oublié, temps non fixé, ordres mélangés).
3. Laboratoire « Duel d'énergie en direct » : TROIS intégrateurs superposés (Euler #6fb7ff, symplectique #ffa552, RK4 #7ad97a) + exacte cos pointillée optionnelle ; bande E(t)/E₀ à trois traces + fermes optionnelles (1 + Δt²)^k / (a² + b²)^k ; curseurs Δt ∈ [0.10, 0.40] (pas 0.01, défaut 0.25) et n ∈ [10, 60] (pas 5, défaut 50) ; les labos Ch. 1-5 restent intacts et récupérables.
4. `python3 tools/selftest_ch06.py` : 100 % des tests avec les références + 2 contrôles négatifs probants (« PENTES » sur la leçon 1 — un RK4 truqué qui se réduit en réalité à un Euler : une seule pente ; « ORACLE » sur le défi — dictionnaire de positions cousues main).
5. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 6 (les 6 ids HTTP 200 au 2026-11-10).
6. Aucune graine aléatoire dans le contenu du chapitre (chaque ancre est une valeur fermée ou vérifiée par un re-calcul déterministe indépendant).
7. Total du prototype après Étape 9 : **218 tests unitaires** (180 + 38 du Ch. 6) + **11 contrôles négatifs probants** (9 + 2).
