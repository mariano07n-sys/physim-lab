# SPEC_CH05.md — Spécification fonctionnelle et pédagogique : Chapitre 5 « ÉDO et méthode d'Euler »

> **Statut** : spécification Étape 8 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5 et `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration). Ce fichier décrit le **delta** du Chapitre 5.
> **Traçabilité** : `r.wiki-euler`, `r.wiki-sympl`, `r.wiki-drag`, `r.mit-1803sc`, `r.scilectures`, `r.compphysics` — voir `INTEGRATION.md` §Chapitre 5.

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : transformer une équation différentielle du premier ordre en un moteur de simulation pas-à-pas (`euler_pas`, `euler_serie`), le mettre à l'épreuve sur l'oscillateur harmonique (dérive d'énergie (1 + Δt²)^n **exactement** par pas), la chute avec frottement linéaire (vitesse limite m·g/γ), mesurer la dérive au labo et chronométrer une vraie chute au défi — honnêteté oblige : Euler explicite n'est PAS conservatif. » |
| Durée estimée | ≈ 2 h 00 |
| Prérequis | Chapitre 4 validé ; réemploi direct de `np.linalg.matrix_power` (Ch. 1) et réflexes de lecture des oracles (Ch. 2-4) |
| Progression | 6 étapes (5 leçons + mini-défi) — barre ÷ 6 |
| Déblocage suivant | Le mini-défi débloque le Chapitre 6 (« Schéma de Runge-Kutta d'ordre 4 (RK4) », labo comparatif Euler vs RK4) |
| Temps d'exécution max | 12 s (les simulations du défi durent < 0,1 s) |
| Graines aléatoires | **Aucune** (comme le Ch. 2-4 : tout est déterministe — les ancres fermées du chapitre : produit géométrique, (1 + Δt²)^n, v_lim = g/γ) |
| Labo | « Dérive d'énergie en direct » (`labo_type: "euler"`), débloqué dès la leçon 4 |

## 2. Progression

### Leçon 1 — « Le pas d'Euler »

**Théorie (~160 mots)** : une équation différentielle ordinaire du premier ordre, « dy/dt = f(t, y) », ne se résout pas comme une formule : c'est une **règle** (le champ de pentes) + un point de départ (la condition initiale). Euler explicite avance d'un pas en figeant la pente courante pendant Δt :

$$y_{n+1} = y_n + h\,f(t_n,\ y_n).$$

Deux propriétés à poser d'emblée : (1) le pas est une seule ligne, et le même code marche pour un **nombre** (une EDO scalaire) comme pour un **système** (y tableau NumPy — l'addition s'applique élément par élément) ; (2) sur une f **constante**, le pas est exact (la pente ne varie pas : rien à mal capturer) — dès que f varie, l'écart avec la solution exacte mesure le bout de courbure raté pendant Δt. C'est la graine de toute la dérive du chapitre.

**Consigne** : implémentez `euler_pas(f, t, y, dt)` — renvoie `y + dt*f(t, y)` (même « nature » que y : nombre ou tableau). La suite vérifie des ancres fermées, pas une opinion.

**Départ** (`ch5_l1_depart.py`) : squelette + `f_decroissance` (y' = −y), `f_temps` (y' = 2t), exemple système, zone de tests locale.

**Grille de validation exacte**
| Test | Critère |
|---|---|
| f constante | `euler_pas(lambda t, y: 2.5, 0.7, 1.3, 0.2)` = 1.8 exactement (atol 1e-12 — Euler exact sur les constantes) |
| décroissance y' = −y | `euler_pas(f_decroissance, 0.3, 2.0, 0.05)` = 1.9 (l'exact vaut 2e^(−0.05) ≈ 1.90243 : l'écart est la graine de la dérive) |
| t passé au bon argument | `f_temps` à t = 1.5, Δt = 0.1 : le résultat est y + 0.3 pour DEUX y différents (3.0 → 3.3 et 7.0 → 7.3) |
| système (tableau) | y₀ = np.array([1., 0.]), f_osc donne np.array([y[1], −y[0]]), Δt = 0.25 → np.array([1.0, −0.25]), forme (2,) |
| Δt = 0 | le pas est l'identité, scalaire ET tableau (égalité exacte) |

**Indices** (après 2/4/6 échecs) :
1. « UNE seule ligne : return y + dt * f(t, y) — sans boucle, sans condition. »
2. « f reçoit le temps en PREMIER argument : f(t, y). Si y' = 2t semble ignoré, tu as inversé les arguments. »
3. « Le même code marche pour un tableau : y + dt * f(t, y) s'applique élément par élément — rien à écrire de plus pour les systèmes. »

### Leçon 2 — « N pas d'affilée »

**Théorie (~170 mots)** : une simulation, c'est le même pas répété. Euler stocke la série y₀, y₁, …, y_n (n + 1 valeurs) :

$$y_{k+1} = y_k + \Delta t\, f(t_k, y_k), \qquad t_k = t_0 + k\,\Delta t.$$

Sur f(t, y) = −y, le pas se factorise : y₊ = (1 − Δt)·y, donc **y_n = y₀·(1 − Δt)^n** — un produit géométrique EXACT, sans approximation au-delà du pas. L'exacte reste y₀·e^(−t), plus grande : (1 − Δt)^n < e^(−nΔt) — Euler décroît trop vite, il récompute la pente d'hier. C'est le miroir du chapitre : après chaque schéma, on regarde la série exacte à côté. Sur f(t, y) = t (f dépend du temps), la série exacte intégrée donne y_n = y₀ + Δt²·n(n−1)/2 — l'ordre 1 d'Euler se voit en gros : l'erreur s'accumule en Δt à temps fixé.

**Consigne** : implémentez `euler_serie(f, y0, dt, n, t0=0.0)` — n + 1 valeurs (la liste y₀ … y_n) ; f reçoit le temps t_k = t₀ + k·Δt. Recopiez votre `euler_pas` de la leçon 1.

**Grille de validation exacte** (oracle par produits/ sommes indépendants)
| Test | Critère |
|---|---|
| n = 0 | renvoie [y₀] — longueur 1, seul point initial |
| longueur/forme | n = 8 → 9 valeurs, tableau (ou liste) 1-D |
| série f = −y | == y₀·(1 − Δt)^k pour dt = 0.25, n = 8, y₀ = 1.0 (oracle produit géométrique, atol 1e-12) |
| indexation du temps | f(t, y) = t, t₀ = 0 : y_n == y₀ + Δt²·n(n−1)/2 → 2.25 pour y₀ = 0.5, Δt = 0.25, n = 8 (atol 1e-12) |
| t₀ honoré | même chose avec t₀ = 2.0, n = 4 → 2.875 (= 0.5 + Σ Δt·(2.0 + k·0.25)) |
| décroissance trop vite | fin de série 0.75^8 = 0.10011 < e^(−2) = 0.1353 (le miroir exact dépassé d'un coup) |

**Indices** :
1. « Commencez la série avec [y0] (ou np.array([y0])) puis bouclez n fois : nouvelle_valeur = euler_pas(f, t_k, y_k, dt). »
2. « Le temps donné à f est t0 + k·dt — mis à jour CHAQUE itération, y compris si f l'ignore. »
3. « Renvoie la LISTE COMPLÈTE (n + 1 valeurs), pas seulement y_n : le labo et la leçon 5 en tirent les courbes. »

### Leçon 3 — « L'oscillateur déraille »

**Théorie (~180 mots)** : l'oscillateur harmonique x'' = −ω²x est du **second** ordre — aucune EDO scalaire ne le porte. Le geste systématique : le réécrire comme système du premier ordre couplé, y = (x, v) avec

$$f(y) = (v,\ -\omega^2 x) \qquad (\omega = 1 \text{ ici : } f(y) = (v,\ -x)).$$

Euler avance alors le PAIRE d'un coup : y₊ = y + Δt·f(y) — matriciellement, y₊ = M·y avec

$$M = \begin{pmatrix} 1 & \Delta t \\ -\Delta t & 1\end{pmatrix}.$$

Réanalyse du Ch. 1 : M tourne légèrement **et** étire les normes uniformément — ses deux axes singuliers valent √(1 + Δt²). Conséquence fermée et chiffrable : l'énergie E = ½(x² + v²) est multipliée EXACTEMENT par (1 + Δt²) à chaque pas :

$$\frac{E_n}{E_0} = (1 + \Delta t^2)^{\,n}.$$

Une vraie conservation garderait E_n/E₀ = 1. La leçon documente le défaut au lieu de le nier : la dérive est visible, mesurable, et croît en Δt à temps fixé — c'est ce que le labo (§3) rend spectaculaire. Le remède (schémas conservant mieux l'énergie et arrivant au Ch. 6) n'existe que parce qu'on a d'abord CHIFFRÉ le problème.

**Consigne** : recopiez `euler_pas` (leçon 1) — le système est l'array y = np.array([x, v]) ; implémentez `pas_oscillateur(y, dt)` = le pas d'Euler appliqué au système entier (f_osc fourni dans le départ).

**Grille de validation exacte** (oracle matriciel indépendant)
| Test | Critère |
|---|---|
| pas de [1, 0], Δt = 0.1 | → np.array([1.0, −0.1]) (atol 1e-15) |
| pas de [0, 1], Δt = 0.1 | → np.array([0.1, 1.0]) (atol 1e-15) |
| 10 pas, Δt = 0.1 | la série appliquée à [1, 0] == M^10 @ [1, 0] via np.linalg.matrix_power(M, 10) (atol 1e-12) |
| énergie en hausse dès le pas 1 | E(y₁) > E(y₀) pour dt = 0.1 depuis [1, 0] (et depuis [0.5, 0.5]) |
| formule sur la série | E_k/E₀ == (1 + dt²)^k sur 25 pas de Δt = 0.3, y₀ = [1, 0] (rtol 1e-9) |
| facteur du pas unique | E₁/E₀ == 1 + dt² exactement à l'échelle près (rel 1e-12), Δt = 0.4 |

**Indices** :
1. « y est un np.array([x, v]) : euler_pas(f_osc, 0.0, y, dt) avance LES DEUX à la fois. »
2. « M = np.array([[1, dt], [−dt, 1]]) : le pas d'Euler est exactement M @ y — vérifie-le avec np.linalg.matrix_power. »
3. « L'énergie E = 0.5*(x*x + v*v) croît à chaque pas d'un facteur (1 + dt²) : ce n'est pas un bug de ta fonction, c'est Euler. »

### Leçon 4 — « La vitesse limite »

**Théorie (~170 mots)** : la chute réelle frotte. Pour une traînée **linéaire** (régime visqueux — le cas de référence décrit par la page Wikipédia « Drag ») : m·v' = m·g − γ·v, soit

$$v' = g - c\,v, \qquad c = \gamma/m, \qquad v_{\text{lim}} = g/c = m\,g/\gamma.$$

Forme close sur la série : **v_n = v_lim·(1 − (1 − h)^n)** avec h = Δt·c — la décroissance vers la limite est exacte, comme la leçon 2. Deux constats d'honnêteté : (1) le plafond v_lim est RESPECTÉ par Euler (la limite est un point fixe du pas : elle y reste) ; (2) Euler **surestime** la vitesse : (1 − h)^n < e^(−ct), donc v_euler(t_n) > v_exact(t_n) — la série exacte est SOUS la série d'Euler. La position, elle, prend un retard : la position avance avec l'ancienne vitesse (k·dt·v_k). Même un décalage d'un pas : la fenêtre temporelle du défi couvrira les deux.

**Consigne** : implémentez `pas_chute(v, dt)` (un pas sur v' = g − c·v, constantes G_CHUTE = 9.81, C_CHUTE = 0.6, m = 1 kg fournies) et `vitesses_chute(dt, n)` — n + 1 valeurs depuis v₀ = 0.

**Départ** : constantes + squelettes + zone de tests locale (v_lim, comparaison à la forme close).

**Grille de validation exacte** (g = 9.81, c = 0.6, v_lim = 16.35)
| Test | Critère |
|---|---|
| premier pas | `pas_chute(0.0, 0.1)` = 0.981 (atol 1e-12) |
| pas en régime établi | `pas_chute(10.0, 0.1)` = 10.381 (atol 1e-12) |
| série vs forme close | `vitesses_chute(0.05, 40)` == v_lim·(1 − (1 − h)^k) sur tout le tableau (atol 1e-12) |
| plafond respecté | 100 pas de Δt = 0.05 : max ≤ v_lim et max ≥ 0.9·v_lim (la série monte vers la limite) |
| convergence visible | erreur à t = 2 s : |fin(dt=0.02, n=100) − exact| < |fin(dt=0.2, n=10) − exact| (0.0356 < 0.3710) |
| dérive encore visible | fin(dt = 0.02, n = 100) = 11.4611 > exact v(2 s) = 11.4255 (strict) |

**Indices** :
1. « Un pas : v + dt * (G_CHUTE − C_CHUTE * v) — c'est euler_pas sur un f(t, y) = g − c·v qui ignore t et y. »
2. « Forme close du pas k : v_lim·(1 − (1 − h)^k) avec h = dt·C_CHUTE — sert d'oracle, pas d'astuce : ta boucle doit pouvoir le retrouver seule. »
3. « vitesses_chute part de v₀ = 0 et s'arrête N'IMPORTE QUAND : le n hérite de la consigne, le plafond vient de g/c. »

### Leçon 5 — « L'énergie qui dérive »

**Théorie (~160 mots)** : la leçon 3 chiffrait la dérive analytiquement ; ici on la MESURE sur la série, comme le ferait un contrôleur d'énergie du labo. L'outil :

$$e_k = \frac{E_k}{E_0} = \left(1 + \Delta t^2\right)^k, \qquad E_k = \frac{1}{2}(x_k^2 + v_k^2),$$

mesuré pas par pas sur la série de `pas_oscillateur` (leçon 3) — l'état initial impose x₀ = 1, v₀ = 0 (E₀ = 0.5). Deux lectures : (1) la série mesurée suit la **formule fermée** à ~10⁻¹⁴ près (l'entropie numérique vient des arrondis flottants, pas du schéma) ; (2) à temps physique fixé (t = 1.5 s par exemple), la dérive est plus forte à grand Δt — c'est le compromis « pas fin = coûteux mais fidèle » que le labo explore en glissant le curseur. Une fois la mesure faite, on peut constater honnêtement : aucun seuil « acceptable » n'est gravé ici, seulement le chiffre exact de la dérive.

**Consigne** : recopiez `pas_oscillateur` (leçon 3) ; implémentez `serie_energie(dt, n, y0=np.array([1.0, 0.0]))` — n + 1 valeurs E_k/E₀.

**Grille de validation exacte** (dt = 0.3, n = 30)
| Test | Critère |
|---|---|
| forme | longueur n + 1 ; e[0] = 1.0 exactement |
| facteur d'un pas | `serie_energie(0.4, 1)` = [1.0, 1.16] (rel 1e-12 sur les 2 valeurs) |
| formule sur la série | la série == (1 + dt²)^k entière (rtol 1e-9 : les arrondis flottants tiennent sous ce seuil) |
| croissance stricte | e(k+1) > e(k) pour toute la série (facteur 1 + dt² > 1) |
| dérive ∝ Δt à temps fixé | à t = 1.5 : fin(dt=0.3, n=5) = 1.538 > fin(dt=0.1, n=15) = 1.161 (strict) |

**Indices** :
1. « Commencez avec e = [E₀/E₀ = 1.0] puis appliquez pas_oscillateur n fois en mesurant E à chaque état. »
2. « Ne SPLITTEZ pas la mesure : E se prend SUR l'état (0.5*(x*x + v*v)), PAS sur la moyenne des deux bouts. »
3. « Compare tes états mesurés à la formule (1 + dt²)**np.arange(n+1) : les deux doivent coïncider à 1e-9 rel — sinon tu mesures une autre chose que l'état du pas. »

### Mini-défi — « La chute chronométrée »

**L'histoire** : tu as le pas et la forme close ; il reste à simuler une chute COMPLETE et chronométrée — et à lire honnêtement les défauts d'Euler.

**Consigne** : implémentez `chute_euler(H=H_DEFI, gamma=GAMMA_DEFI, dt=DT_DEFI)` (constantes IMPOSÉES : H_DEFI = 2.0 m, GAMMA_DEFI = 0.6 N·s/m, DT_DEFI = 0.02 s, G_DEFI = 9.81, m = 1 kg, v₀ = 0, x₀ = 0) :

```python
resultat = {
    "n_pas":    …,   # nombre de pas EXACT au franchissement du sol (ce compteur)
    "t_final":  …,   # n_pas·dt (sans lissage ni interpolation)
    "v_impact": …,   # la vitesse d'Euler à ce pas EXACT (sans interpolation)
}
```

Convention usuelle d'Euler sur le système (x, v) : v avance avec l'ancien v ; x avance avec l'ancien v (donc x ne bouge pas au premier pas, v₀ = 0). Arrêt : dès que x_n ≥ H.

**Théorie (~130 mots)** : le nombre de pas est un vérifiable d'oracle : la suite x_n (techniquement fermée par Σ) est monotone croissante ici, le franchissement est UNIQUE ; la suite reconstruite par un parcours indépendant donne n_pas attendu = 35 (x₃₄ = 1.944 < 2 ≤ x₃₅ = 2.054). Côté temps : T_exact ≈ 0.6821 s, t_euler = 0.70 s — la fenêtre de tolérance 1.5·Δt + 0.02 couvre les deux sens (Euler surestime la vitesse mais retarde la position d'un pas). Côté vitesse : v_impact = 5.6345 m/s, strictement sous la limite 16.35 et sous le plafond √(2 g H) = 6.26 m/s du cas SANS frottement (l'énergie s'est vidée en route). Les dictionnaires fabriqués sont rejettés par l'oracle du franchissement, « mensonge » par la fenêtre, et « incohérence » par le lien n_pas ↔ t_final ↔ dt.

**Grille de validation exacte** (oracle indépendant : parcours Euler re-écrit à la main + bissection analytique sur x(t) exact)
| Test | Critère |
|---|---|
| structure | `resultat` est un dict avec les 3 clés (n_pas, t_final, v_impact), toutes non None |
| types | n_pas entier > 0 ; t_final, v_impact flottants |
| cohérence interne | t_final == n_pas·0.02 (atol 1e-9 : le temps vient du compteur de pas, pas d'un nombre magique) |
| oracle du franchissement | n_pas == 35 (compteur du parcours indépendant ; contrôle x₃₄ < 2 ≤ x₃₅) |
| fenêtre temporelle | t_final ∈ [T − 1.5·dt − 0.02, T + 1.5·dt + 0.02] (T ≈ 0.6821 s par bissection analytique sur x(t)) |
| vitesse d'impact | |v_impact − v_oracle(35)| ≤ 1e-6 (la vitesse d'Euler au pas du franchissement) |
| bornes physiques | 3.0 ≤ v_impact ≤ 7.0 (sous la vitesse limite et loin du plafond √(2gH) = 6.264 → marge généreuse aux Δt voisins) |
| bilan d'énergie | v_impact² ≤ 2·g·H + 1e-9 (le frottement a compe l'énergie : pas de record absolu sans frottement) |

**Console de succès** : « Chapitre 5 validé 🎉 — n_pas = 35, t = 0.70 s, v_impact = 5.63 m/s (limite : 16.35) : la chute est simulée et son écart à l'analyste est chiffré. Reste à rendre cette dérive visible au labo — et au Ch. 6, Runge-Kutta ④ t'affichera l'écart ramené à presque rien. »
**Console d'échec** : « n_pas ≠ 35 : l'oracle reconstruit la série d'Euler pas à pas ; soit ta boucle n'arrête pas au bon franchissement (compte les pas EXACTS), soit tu as changé dt/H/γ (constantes IMPOSÉES). » ; « v_impact bizarre : la vitesse d'impact est la vitesse d'Euler au FIT du franchissement — pas la moyenne des deux bords, pas la vitesse exacte. »
**Console d'échec (temps)** : « t_final ≠ n_pas·0.02 (±1e-9) : le temps se cumule pas par pas (ou = compteur × dt), il n'est pas tapé à la main. »

**Indices** :
1. « La boucle : à chaque pas, v_new = v + dt*(g − c*v) puis x_new = x + dt*v (ancien v) ; s'arrête dès que x_new ≥ H — incrémente n_pas à chaque itération. »
2. « resultat = {"n_pas": n_pas, "t_final": n_pas*dt, "v_impact": v}: le v_impact est la vitesse d'Euler au pas DU franchissement (celui qui amène x ≥ H). »
3. « x ne bouge pas au PREMIER pas (v₀ = 0) : c'est Euler sur le système — pas une erreur de ton côté. »

## 3. Labo « Dérive d'énergie en direct » (`labo_type: "euler"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-3 : jamais le code de l'apprenant). Débloqué dès la **leçon 4** (`estDeverrouillee("l4")`). Le worker reste inchangé (aucune branche Python nouvelle).

**Contrôles (inspecteur delta du Ch. 5)** :
| Contrôle | Bornes / valeurs | Effet |
|---|---|---|
| noyau (select) | `oscillateur harmonique` (défaut) / `chute avec frottement` | l'équation intégrée par le labo |
| Δt (curseur log₁₀) | [10⁻³, 10⁻⁰·⁵], pas 0.1 (sur l'exposant), défaut 10⁻¹·³ ≈ 0.05 | le pas de temps — c'est LE curseur du chapitre |
| γ (curseur) | [0.2, 2.0], pas 0.05, défaut 0.6 | frottement linéaire (N·s/m, m = 1 kg) — n'agit QUE sur la chute (v_lim = g/γ) |
| solution exacte / formule (case, défaut on) | superpose l'exact (ou la formule de dérive) aux courbes d'Euler | le miroir de la leçon 2 |

**Noyaux (JS, référence — tout est original, même convention Euler que les leçons)** :
- **oscillateur harmonique** (ω = 1) : y = (x, v), x₀ = 1, v₀ = 0 ; fenêtre fixe t_max = 4π (≈ 2 périodes) ; n = ceil(t_max/Δt) pas (≤ 12 600 : trivial en JS). Courbe principale : x(t) d'Euler (bleu) contre x_exact(t) = cos(t) (pointillé) — l'amplitude grandit ~ √((1 + Δt²)^n) ; bande d'énergie : E(t)/E₀ mesurée (jaune) **contre la formule (1 + Δt²)^n** (vert pointillé — les deux charge la même courbe : la dérive est fermée, pas un artefact d'arrondi) + repère E₀ = 1.
- **chute avec frottement** : γ du curseur, c = γ, v_lim = g/γ ; axe principal : v(t) d'Euler (bleu) contre v_exact(t) = v_lim(1 − e^(−ct)) (pointillé), ligne v_lim (jaune) ; fenêtre = le franchissement x ≥ H = 2 m (des deux côtés, Euler et exact, plafond 20 000 pas) ; bande d'énergie : E(t)/E₀ pour Euler (jaune) et pour l'exact (vert pointillé) — les deux SE VIDENT (frottement) : ici la dérive d'Euler se lit sur l'ÉCART bleu/pointillé de la courbe principale, la bande montre le frottement lui-même.

**Échelles** : amplitude principale bornée par max(1, max atteints)·1.08 (symétrique pour l'oscillateur) ; bande d'énergie [0, max(1.05, E max)·1.08] ; axe des temps gradué (mL/mR/mT/mB du ch3 + séparation bande ~ 22 %).

**Console pédagogique (bloc D)** : pour l'oscillateur : dt, n_pas, t, E_fin/E₀ **mesuré**, formule (1 + Δt²)^n, écart relatif, rappel honnête (« la dérive est fermée et croît en Δt à temps fixé ») ; pour la chute : γ, v_lim = g/γ, temps et vitesse d'impact Euler contre exact, rappel honnête (« la position d'Euler prend un retard d'un pas ; l'énergie se vide des deux côtés à cause du frottement, la dérive se lit sur l'écart bleu/pointillé »). Le code apprenant n'est JAMAIS lu par le labo.

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 5, titre: "ÉDO et méthode d'Euler", json: "../content/lecons_ch05.json", labo: "euler" }`.
- SOURCES : ajout de `r.wiki-euler`, `r.wiki-sympl`, `r.wiki-drag`.
- État : `etat.labo5 = { noyau, dt, gamma, exacte }` (défauts : "oscillateur", −1.3, 0.6, true).
- `majModesLabo()` à 5 voix : `#labo-mode` masqué dès que le chapitre ≠ 1 ; un seul `#inspecteur-N` visible ; message de déblocage « dès la leçon 4 ».
- `dessiner()` : dispatch `euler` → `dessinerEuler()`.
- `initLabo5()` : cache les contrôles, greffe `input`/`change`, restauration depuis `etat.labo5`.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-5` après `#inspecteur-4` (select `r-noyau-euler`, curseurs `r-dt-euler` / `r-gamma-euler`, case `cb-exacte-euler`, note `.labo-note`) ; pied de page mis à jour (« Étape 8 : 5 chapitres »).
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-5` (+ `.labo-note` déjà générique).

## 5. Critères d'acceptation Étape 8 (code)

1. Le chapitre 5 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 4.
2. Les 5 leçons jouables : départs, sandbox, suites exactes déterministes (produit géométrique, matrice M, forme close v_lim, fenêtre du défi), messages pédagogiques conditionnels (signe inversé, temps mal indexé, écaillage de la série, dt changé).
3. Laboratoire « Dérive d'énergie en direct » : 2 noyaux, curseur log de Δt, bande E(t)/E₀ avec formule (1 + Δt²)^n superposée (oscillateur) et double courbe d'énergie (chute) ; les labos Ch. 1-4 restent intacts.
4. `python3 tools/selftest_ch05.py` : 100 % des tests avec les références + 2 contrôles négatifs probants (« signe », « bisection »).
5. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 5.
6. Aucune graine aléatoire dans le contenu du chapitre (chaque ancre est une valeur fermée ou vérifiée par un re-calcul déterministe).
