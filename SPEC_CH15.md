# SPEC_CH15.md — Spécification fonctionnelle et pédagogique : Chapitre 15 « Projet de spécialisation au choix »

> **Statut** : spécification Étape 18 (cycle par chapitre, chapitre PROJET — §4 de la mission). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH07.md` (réemploi du harnais `_chk`/`_msg`, ancres à la leçon n = 1 + oracles), `SPEC_CH11.md` (labo événementiel, noyau JS hors du code de l'apprenant), `SPEC_CH12.md` §3-4 (noyau JS extrait verbatim au pont), `SPEC_CH13.md` (l'honnêteté des mesures : temps JAMAIS ancrés). Ce fichier décrit le **delta** du Chapitre 15 — règle des chapitres 3-11/13-14 : **AUCUNE graine** — tout est DÉTERMINISTE : la lattice cisailée remplace le hasard (x = i mod k + 0,5·⌊i/k⌋, y = ⌊i/k⌋, m = 1.0, k = isqrt(n−1)+1), l'arbre est reconstruit à chaque pas, l'intégration est l'Euler symplectique (v += a·dt POUR TOUS les corps, puis x += v·dt POUR TOUS les corps — l'ordre des DEUX boucles est contractualisé), constantes figurées G = 1.0, EPS = 0.1, DT = 0.01, OMEGA = 0.5. Honnêteté des mesures : les TEMPS (`perf_counter`, `performance.now()`) et les `getsizeof` absolus ne sont JAMAIS ancrés — les ancres ancrables sont les COMPTEURS d'ops, les comptes de nœuds (entiers), les RÉSULTATS de calculs (forces bit-exactes, drifts, erreurs) et les RELATIONS structurelles (feuille==interne, {}<feuille). Toutes les ancres ci-dessous ont été **calculées avant rédaction** par LE vérificateur autoritaire (`/tmp/opencode/verify_ch15.py`, exit 0 → `ancres_ch15.txt`, 47 lignes) et la sonde du bac-à-sable (`/tmp/opencode/probe_ch15.js`, Pyodide 0.26.4, CPython 3.12.1 — miroir JS↔Python BIT-EXACT validé : mêmes mots 0x11d693fd/0x4004b3bd).

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Numéro / titre | Ch. 15 — Projet de spécialisation au choix |
| Fichier contenu | `content/lecons_ch15.json` |
| Leçons | 5 (l1..l5) + 1 mini-défi |
| Tests | **38** (6/leçon × 5 + 8/défi) |
| Contrôles négatifs | **2** probants (« INVERSE » leçon 1, « THETA » leçon 3) |
| Labo | « Barnes-Hut en direct » (`labo_type: "barneshut"`, JS pur, **rAF ANIMÉ** — l'évolution tourne en continu, à l'opposé du Ch. 14 événementiel) |
| Déblocage | débloqué par le mini-défi du Ch. 14 ; le labo se débloque dès la **leçon 2** ; son propre défi débloque le Ch. 16 |
| `progression_total` | 6 ; `temps_execution_max_s` : 4 |
| Suivant | Ch. 16 « Capstone et bilan » (mission ligne 72) |
| Candidats du cahier des charges | (A) N corps Barnes-Hut — **RETENU** ; (B) chaîne de spins TEBD (Vidal + Schollwöck) — échoue à la famille « code » (la SVD dépasse le sandbox) ; (C) EDO raide RK45 (wiki-stiff + scipy-ivp) — échoue à la famille « performance » (les sous-pas implicites) ; B et C documentés pour le capstone Ch. 16 |

## 2. Leçons

### Leçon 1 — « Le cahier des charges »

**Théorie (~195 mots)** : un projet commence par un CAHIER DES CHARGES, pas par du code. Le chapitre pose quatre familles de critères — physique (la modélisation est-elle honnête ?), code (implémentable dans le sandbox avec les seules fonctions permises ?), performance (le gain est-il mesurable, pas seulement promis ?), honnêteté (les mesures sont-elles jamais truquées ?) — la grille de Best Practices reformulée : corriger d'abord, profiler ensuite. Trois candidats : (A) N corps **Barnes-Hut** — l'arc Ch. 7 (la somme directe O(N²)) → Ch. 13 (le mur mesuré) → Ch. 15 (le mur franchi) fait tout tenir dans une histoire, et l'algorithme tient dans le sandbox : un dict par nœud, un √ par interaction acceptée ; (B) chaîne de spins **TEBD** — la physique est belle (Vidal, Schollwöck cités) mais l'algorithme exige la décomposition SVD en boucle : hors sandbox ; (C) intégrateur pour **EDO raide** — le problème est réel (wiki-stiff) mais chaque pas exige un solveur implicite itératif : la performance ne se mesurerait pas honnêtement en pur Python. Le contrat du projet : le gain sera MESURÉ en comptant les ops — `ops_direct(n)` = n·(n−1) est le MUR (9900 à n = 100, 3998000 à n = 2000) et `gain_ops(n, ops_bh)` = ops_direct/ops_bh le RÉSULTAT (1.0 EXACT quand θ = 0 : l'arbre dégénère en somme directe — 9900/5392 = 1.836053412462908 à θ = 0.5, 999000/106625 = 9.3692848769050 à n = 1000). Retenu : A, seul candidat à satisfaire les quatre familles.

**Consigne** : implémentez `familles()` — le tuple des quatre noms — `cahier_des_charges()` — le dict des trois candidats notés (0..3) sur les quatre familles — `retenu(cahier)` — les candidats à TOUTES les familles ≥ 3 — `ops_direct(n)` — n·(n−1) — et `gain_ops(n, ops_bh)` — ops_direct(n)/ops_bh.

**Départ** (`ch15_l1_depart.py`) : squelettes des CINQ fonctions (docstring : les quatre familles, les trois candidats, le filtre ≥ 3 partout, le mur, le gain), zone de tests locale (les familles, le cahier, retenu, les trois murs, les trois gains).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| les familles | familles() == ("physique", "code", "performance", "honnetete") ET len(familles()) == 4 (le message cite « familles ») |
| le cahier | set(cahier_des_charges()) == {"A", "B", "C"} ET chaque valeur a "nom" et "scores" ET set(scores) == set(familles()) ET cahier["B"]["scores"]["code"] < 3 ET cahier["C"]["scores"]["performance"] < 3 ET min(cahier["A"]["scores"].values()) >= 3 — B échoue au code, C à la performance, A partout (le message cite « cahier ») |
| le choix | retenu(cahier_des_charges()) == ["A"] ET retenu({"A": cahier_des_charges()["A"]}) == ["A"] — le filtre ≥ 3 sur les QUATRE familles (le message cite « retenu ») |
| le mur direct | ops_direct(1) == 0 ET ops_direct(100) == 9900 ET ops_direct(2000) == 3998000 ET ops_direct(2000) == 2000 * 1999 — la somme directe O(N²) (le message cite « direct ») |
| le gain mesuré | gain_ops(100, 5392) == 9900 / 5392 ET abs(gain_ops(100, 5392) - 1.836053412462908) < 1e-12 ET abs(gain_ops(1000, 106625) - 9.3692848769050) < 1e-9 ET gain_ops(1000, 106625) == 999000 / 106625 (le message cite « mesuré ») |
| le contrat | gain_ops(100, 9900) == 1.0 (θ = 0 : dégénère EXACT) ET gain_ops(100, 9900) < gain_ops(100, 5392) ET abs(gain_ops(2000, 259419) - 15.4113615425239) < 1e-9 ET gain_ops(2000, 259419) == 3998000 / 259419 (le message cite « contrat ») |

**Indices** :
1. « retenu(cahier) : return [c for c in sorted(cahier) if all(cahier[c]["scores"][f] >= 3 for f in familles())] — TOUTES les familles, pas UNE : all() et non any(). »
2. « ops_direct(n) : return n * (n - 1) — chaque corps contre tous les AUTRES : 9900 à n = 100, 3998000 à n = 2000. »
3. « gain_ops(n, ops_bh) : return ops_direct(n) / ops_bh — le MUR divisé par le MESURÉ ; à θ = 0 l'arbre compte exactement n·(n−1) ops : gain 1.0 EXACT. »

### Leçon 2 — « Le quadtree à la main »

**Théorie (~195 mots)** : Barnes-Hut partitionne le plan : chaque nœud couvre un carré (x0, y0, s) et porte la MASSE totale et le CENTRE de masse de ce qu'il contient — un dict {x0, y0, s, m, cx, cy, enf, pt}. La racine : un carré puissance de deux qui englobe tous les corps — s0 = 2^bit_length(int(span)) où span = max(étendue x, étendue y), centré sur la boîte englobante (lattice n = 16 : span 4.5 → s0 = 8.0, x0 = −1.75, y0 = −2.5). Un nœud interne a EXACTEMENT quatre enfants [SO, SE, NO, NE] : quadrant q = (px ≥ xm) + 2·(py ≥ ym). L'insertion : feuille vide → on dépose le corps ; feuille occupée → elle SE SCINDE en quatre et son corps descend ; corps à la MÊME position exacte → fusion de masse (pas de récursion infinie). Le centre de masse se met à jour enincrémental : cx = (cx·m + x·m')/(m+m'). Le tracé à la main (lattice n = 16, 16 corps de masse 1) : après 1/2/4/8/16 insertions → 1/9/13/21/37 nœuds ; structure finale 37 nœuds, 16 feuilles occupées, 12 vides, profondeur 3, internes 9 ; les enfants de la racine portent des masses 5/3/3/5 et des coms (1.0 ; 0.4) / (3.0 ; 0.6666666666666666) / (1.5 ; 2.3333333333333335) / (3.5 ; 2.6) — tout est vérifiable à la main. À n = 1024 : 1437 nœuds, 1024 feuilles occupées, 54 vides, profondeur 6 — l'arbre reste LINÉAIRE dans n, c'est le secret du O(N log N).

**Consigne** : implémentez `lattice(n)` — la lattice cisailée — `racine(pts)` — s0 = 2^bit_length(int(span)), centrée — `quadrant(nd, px, py)`, `sous(nd, i)`, `inserer(nd, x, y, m)` — l'insertion avec fusion des doublons — `construire(pts)` — et `compte(nd, prof, acc)` — le compte des nœuds.

**Départ** (`ch15_l2_depart.py`) : squelettes des SEPT fonctions (docstring : la cisaille, la puissance de deux centrée, les quatre quadrants, la mise à jour incrémentale, la scission, les gardes), zone de tests locale (les pts de la lattice, s0/x0/y0, le tracé 1/2/4/8/16, les enfants de la racine, le dupliqué).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| la lattice | lattice(16)[0] == (0.0, 0.0, 1.0) ET lattice(16)[1] == (1.0, 0.0, 1.0) ET lattice(16)[4] == (0.5, 1.0, 1.0) ET lattice(16)[15] == (4.5, 3.0, 1.0) ET lattice(100)[99] == (13.5, 9.0, 1.0) ET lattice(16) == lattice(16) — DÉTERMINISTE, aucune graine (le message cite « déterministe ») |
| la racine | r = racine(lattice(16)) : r["s"] == 8.0 ET r["x0"] == -1.75 ET r["y0"] == -2.5 ET racine(lattice(100))["s"] == 32.0 ET racine([(1.0, 1.0, 1.0)])["s"] == 2.0 — s0 = 2^bit_length(int(span)) : span 4.5 → 8, span 9.0 → 32, span 0 → 2 (le message cite « puissance ») |
| le tracé d'insertions | compte après 1/2/4/8/16 insertions sur lattice(16) : (1, 1, 0, 0) / (9, 2, 5, 2) / (13, 4, 6, 3) / (21, 8, 8, 3) / (37, 16, 12, 3) — (noeuds, feuilles_occ, feuilles_vides, prof_max) (le message cite « tracé ») |
| les enfants | construire(lattice(16)) : m == 16.0 ET (cx, cy) == (2.25, 1.5) ET [e["x0"] for e in enf] == [-1.75, 2.25, -1.75, 2.25] ET [e["y0"] for e in enf] == [-2.5, -2.5, 1.5, 1.5] ET [e["s"] for e in enf] == [4.0]*4 ET masses == [5.0, 3.0, 3.0, 5.0] ET coms == [(1.0, 0.4), (3.0, 0.6666666666666666), (1.5, 2.3333333333333335), (3.5, 2.6)] — le SO cumule les deux premières rangées (le message cite « enfants ») |
| la garde dupliqué | rd = racine([(0.5, 0.5, 1.0)]) ; inserer(rd, 0.5, 0.5, 1.0) ; inserer(rd, 0.5, 0.5, 1.0) : rd["pt"] == (0.5, 0.5, 2.0) ET rd["enf"] is None — fusion de masse, PAS de récursion infinie (le message cite « fusion ») |
| l'échelle 1024 | acc = compte(construire(lattice(1024))) : noeuds == 1437 ET feuilles_occ == 1024 ET feuilles_vides == 54 ET prof_max == 6 ET internes == 359 — l'arbre reste linéaire (le message cite « linéaire ») |

**Indices** :
1. « racine(pts) : span = max(max(xs) - min(xs), max(ys) - min(ys)) ; s0 = float(1 << max(1, int(span).bit_length())) ; x0 = (min(xs) + max(xs)) / 2 - s0 / 2 — CENTRÉE sur la boîte englobante. »
2. « inserer : M = nd["m"] + m ; nd["cx"] = (nd["cx"] * nd["m"] + x * m) / M — la mise à jour INCRÉMENTALE du com ; si enf is None et pt is None → déposer ; si pt occupé → même position ? fusion : sinon scinder en 4 et redescendre l'ancien corps. »
3. « compte(nd, prof, acc) : acc["noeuds"] += 1 ; si enf is None : feuille occ. ou vide ; sinon récursion sur les 4 — prof_max = max(acc["prof_max"], prof). »

### Leçon 3 — « La force et le critère θ »

**Théorie (~195 mots)** : la force d'un nœud : si la feuille porte un corps distinct → la force adoucie f = G·m/(r²·√r²) dirigée par (dx, dy) ; si le nœud est interne → le critère de Barnes-Hut : le nœud est « suffisamment loin » quand **s/d < θ** STRICT (garde d > 0 : un com confondu avec le corps n'est jamais accepté — le nœud s'ouvre). Si le critère passe, TOUT le nœud devient UNE interaction (1 op comptée) ; sinon on récursive dans les quatre enfants. θ = 0 refuse tout : l'arbre dégénère en somme directe (n = 16 : 240 ops == n·(n−1)) ; θ = 1 accepte plus tôt (164 ops) ; θ = 0.5 entre les deux (234). Le TIE est le test de bord : un arbre FABRIQUÉ (s = 1.0, com (0 ; 0), quatre feuilles de masse 0.25 aux coins ±0.25) vu par un corps à (1.0, 0) — s/d = 1.0 exactement : θ = 1 REFUSE (4 ops), θ = 1+ε ACCEPTE (1 op) — un critère ≤ (ou ≥ inversé) serait attrapé ici. Les ancres bit : corps 0 de la lattice n = 16 à θ = 0.5 → fx = 2.5877629655465157, fy = 1.4586214093273082 (mots 0x11d693fd/0x4004b3bd et 0x6724e645/0x3ff75683 — le miroir JS du labo donne les MÊMES mots, Math.sqrt == math.sqrt au bit sur ce chemin) ; ops du corps 0 : 12. Et BH(θ = 0) contre la boucle directe : fx bit-identiques, fy à 1 ULP près — l'ordre de sommation (arbre contre indices) tranche, écho du Neumaier ch14.

**Consigne** : implémentez `force(nd, x, y, theta, ops)` — la traversée avec critère STRICT et comptage — `forces_toutes(rac, pts, theta)` — et `forces_directes(pts)` — la somme directe O(N²) de référence — et `arbre_tie()` — l'arbre fabriqué du test de bord.

**Départ** (`ch15_l3_depart.py`) : squelettes des QUATRE fonctions (docstring : la feuille, le critère strict, la récursion, la somme directe), zone de tests locale (f0 mots, les ops aux trois θ, le tie, la comparaison directe).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| la force bit-exacte | (fx, fy) = force(construire(lattice(16)), lattice(16)[0][0], lattice(16)[0][1], 0.5, [0]) : fx == 2.5877629655465157 ET fy == 1.4586214093273082 — les mots 0x11d693fd/0x4004b3bd et 0x6724e645/0x3ff75683, miroir JS bit-exact (le message cite « bit ») |
| les zéros gratuits | ops corps 0 == 12 ET force sur un corps à la position d'une feuille lui-même → (0.0, 0.0) avec 0 op de plus ET feuille vide → (0.0, 0.0), 0 op (le message cite « gratuit ») |
| le tie STRICT | arb = arbre_tie() ; force(arb, 1.0, 0.0, 1.0, o1) → o1[0] == 4 ET force(arb, 1.0, 0.0, 1.0 + 1e-12, o2) → o2[0] == 1 — s/d = 1.0 : θ = 1 REFUSE, θ = 1+ε accepte (le message cite « strict ») |
| les ops n = 16 | ops_toutes(lattice(16)) aux θ 0 / 0.5 / 1 → 240 / 234 / 164 ET 240 == 16 * 15 — θ = 0 dégénère EXACTEMENT en somme directe (le message cite « dégénère ») |
| les ops n = 100 | 9900 / 5392 / 2716 aux θ 0 / 0.5 / 1 ET 9900 == 100 * 99 (le message cite « mur ») |
| BH(θ=0) == direct | fx BH == fx directe == 2.585611897446105 (bit-identiques) ET abs(fy BH - fy directe) <= 4.5e-16 ET fy BH == 1.4595829470207464 ET fy directe == 1.4595829470207462 — un ULP d'ordre de sommation, documenté (le message cite « sommation ») |

**Indices** :
1. « force (feuille) : dx = px - x ; dy = py - y ; si dx == 0 et dy == 0 → (0, 0) sans compter ; ops[0] += 1 ; r2 = dx*dx + dy*dy + EPS*EPS ; t = sqrt(r2) ; f = G * pm / (r2 * t) → (f*dx, f*dy). »
2. « force (interne) : d2 = dx*dx + dy*dy ; d = sqrt(d2) ; si d > 0 et nd["s"] / d < theta → 1 op, sinon récursion dans les 4 enfants — le critère est STRICT : s/d == θ refuse et OUvre. »
3. « forces_directes : boucle j != i, r2 = dx*dx + dy*dy + EPS*EPS, f = G * pm / (r2 * sqrt(r2)) — la MÊME force adoucie, sans arbre : c'est le θ = 0 du Ch. 7. »

### Leçon 4 — « Conservation et précision »

**Théorie (~195 mots)** : un intégrateur se juge à ce qu'il CONSERVE. L'énergie totale E = Σ ½·m·v² − Σ G·m·m'/√(r²+ε²) — l'Euler symplectique (v += a·dt, puis x += v·dt) ne la conserve pas exactement mais l'ENCADRE : la dérive E/E0 − 1 reste petite et bornée, ce qu'un Euler naïf ne ferait pas. L'équipement : lattice n = 100 mise en rotation solide — v = (−ω(y−cy), ω(x−cx)) autour du centre (6.75 ; 4.5), ω = 0.5 — v0 corps 0 = (2.25 ; −3.375), E0 = −1045.882835194802. Les drifts après 10/50/100 pas (dt = 0.01) : θ = 0 → 0.0003505782207586794 / 0.00226296912563706 / 0.009117140317608463 ; θ = 0.5 → 0.0003009401001750067 / 0.002486232873668337 / 0.011565797473732431. HONNÊTETÉ : à 10 pas, θ = 0.5 dérive MOINS que θ = 0, à 100 pas c'est l'inverse — l'approximation d'arbre n'est PAS un contrôle d'erreur, la non-monotonie se dit telle quelle. La précision de la force : contre la somme directe, l'erreur relative max à θ = 0.5 (n = 100) vaut 0.01783688136844343 (moyenne 0.004887425921369286) ; à θ = 0 elle tombe à 2.928900939993006e-15 — le bit près (ordre de sommation). Et la cohérence force/potentiel adoucis : −dU/dx numérique contre a_x, écart rel ~1e-7 (erreur de différence finie h = 1e-6, documentée).

**Consigne** : implémentez `energie(pts, vit)` — cinétique + potentielle adoucie — `vitesses_rotation(pts)` — le centre et ω = 0.5 — `pas(pts, vit, theta)` — Euler symplectique, arbre reconstruit — `evolue(pts, vit, theta, npas)` — et `erreur_forces(pts, theta)` — l'erreur relative contre la directe.

**Départ** (`ch15_l4_depart.py`) : squelettes des CINQ fonctions (docstring : les deux sommes, la rotation solide, les DEUX boucles, la dérive, l'erreur relative), zone de tests locale (E0, le centre, les drifts aux deux θ, les erreurs, la cohérence).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| l'énergie initiale | pts = lattice(100) ; vit = vitesses_rotation(pts) ; energie(pts, vit) == -1045.882835194802 ET la valeur est IDENTIQUE aux θ 0 et 0.5 — E0 ne dépend pas de θ (le message cite « initiale ») |
| la rotation solide | (vit, (cx, cy)) = vitesses_rotation(lattice(100)) : (cx, cy) == (6.75, 4.5) ET vit[0] == (2.25, -3.375) ET vit[1] == (1.75, -3.375) — v = (−ω(y−cy), ω(x−cx)) (le message cite « rotation ») |
| un pas symplectique | pas() rend (npts, nvit, ops) avec ops int ; nvit[0][0] == vit[0][0] + fx0 * 0.01 AU BIT (recalculé par le harnais) ET npts[0][0] == pts[0][0] + nvit[0][0] * 0.01 — v D'ABORD pour tous, x ENSUITE pour tous (le message cite « d'abord ») |
| les drifts θ = 0 | evolue(lattice(100), rotation, 0.0, 50) → drift == 0.00226296912563706 ET à 10 pas == 0.0003505782207586794 ET à 100 pas == 0.009117140317608463 (le message cite « dérive ») |
| les drifts θ = 0.5 | 0.0003009401001750067 / 0.002486232873668337 / 0.011565797473732431 aux 10/50/100 pas ET le drift à 10 pas θ = 0.5 < θ = 0 — non-monotonie DITE (le message cite « honnête ») |
| la précision | erreur_forces(lattice(100), 0.5) == (0.01783688136844343, 0.004887425921369286) ET erreur_forces(lattice(100), 0.0)[0] == 2.928900939993006e-15 ET cohérence F/U (constantes dx = 0.7, dy = 1.1, m = 2.0, h = 1e-6) == 1.004008509732587e-07 (le message cite « précision ») |

**Indices** :
1. « energie : cin = Σ 0.5 * m * (vx² + vy²) ; pot = Σ −G * m * m' / sqrt(dx² + dy² + EPS²) sur i < j — l'ADOUSSISSEMENT EPS protège les rencontres proches. »
2. « pas(pts, vit, theta) : rac = construire(pts) ; F = forces_toutes(...) ; nv[i] = (vit[i][0] + F[i][0] * DT, ...) POUR TOUS i ; puis npts[i] = (p[0] + nv[i][0] * DT, ...) POUR TOUS i — l'ordre des deux boucles est le contrat symplectique. »
3. « erreur_forces : err_i = ‖F_BH − F_dir‖ / ‖F_dir‖ ; max et moyenne — à θ = 0 l'erreur tombe au bit près (2.9e−15, ordre de sommation). »

### Leçon 5 — « Ops, poids et chrono »

**Théorie (~195 mots)** : le projet se valide en MESURANT, et chaque mesure a son statut. Les OPS (le compteur de la leçon 3) sont EXACTES et ancrables : la cascade des gains à θ = 0.5 — n = 200 : 13900 ops contre 39800 directs (×2.8633093525180), n = 500 : 46801 contre 249500 (×5.3310826691737), n = 1000 : 106625 contre 999000 (×9.3692848769050), n = 2000 : 259419 contre 3998000 (×15.4113615425239) — le gain CROÎT avec n, signature du O(N log N). Le POIDS : l'arbre en dicts — comptes de nœuds EXACTS (37 à n = 16, 1437 à n = 1024) ; le getsizeof des dicts, lui, n'est ancrable qu'en RELATIONS : feuille et interne (même jeu de huit clés) pèsent IDENTIQUEMENT, et un dict vide pèse MOINS — les VALEURS (156 octets en Pyodide wasm32, 272 en CPython local) dépendent de l'environnement, jamais ancrées. Les CHRONOS : perf_counter mesure ms vivants, JAMAIS ancrés — et l'écart « algorithme ≠ chrono » du Ch. 13 revit : au MÊME compte d'ops (39800, N = 200, θ = 0), la traversée d'arbre coûte ~3× la boucle directe (~58 ms contre ~19,7 ms dans le bac-à-sable, mesures citées-documentées) — le bon algorithme ne se juge pas en ms seuls, c'est POUR ÇA qu'on compte les ops. tracemalloc fonctionne dans le sandbox (pic 204 000 octets à N = 500) : structure seule, jamais ancrée.

**Consigne** : implémentez `gain_mesure(n, theta=0.5)` — (ops_bh, ops_direct, gain) mesurés par le compteur — `poids_modele(pts)` — le compte structurel de l'arbre — `relations_getsizeof()` — feuille==interne, {}<feuille, deux passes — `chrono_direct(pts)` et `chrono_bh(pts, theta)` — perf_counter (jamais ancrés).

**Départ** (`ch15_l5_depart.py`) : squelettes des CINQ fonctions (docstring : le compteur, le compte de nœuds, les relations, les chronos), zone de tests locale (la cascade, le poids, les relations, les chronos positifs, le pic tracemalloc).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| la cascade des gains | gain_mesure(200) == (13900, 39800, 2.8633093525180) (1e-12) ET gain_mesure(500)[2] == 5.3310826691737 (1e-9) ET gain_mesure(1000)[2] == 9.3692848769050 (1e-9) ET gain_mesure(2000)[2] == 15.4113615425239 (1e-9) — croissants (le message cite « cascade ») |
| le poids en nœuds | poids_modele(lattice(16)) == {"noeuds": 37, "feuilles_occ": 16, "feuilles_vides": 12, "prof_max": 3} ET poids_modele(lattice(1024))["noeuds"] == 1437 — comptes EXACTS (le message cite « nœuds ») |
| les relations getsizeof | g0, gf, gi = relations_getsizeof() : gf == gi ET g0 < gf ET deux appels rendent la MÊME paire (stable) — RELATIONS seules, valeurs jamais ancrées (le message cite « relations ») |
| les chronos honnêtes | type(chrono_direct(lattice(200))) is float ET > 0 ET type(chrono_bh(lattice(200), 0.5)) is float ET > 0 — ms vivants JAMAIS ancrés ; les OPS, elles, restent ancrées : 39800 / 13900 (le message cite « jamais ») |
| le pic suivi | tracemalloc autour de construire(lattice(500)) : pic >= base ET le pic > 0 — structure seule (le message cite « pic ») |
| l'honnêteté du tri | sorted([gain_mesure(n)[2] for n in (200, 500, 1000, 2000)]) == [g200, g500, g1000, g2000] dans l'ordre croissant ET tous > 1.0 — le gain croît avec n, signature du O(N log N) (le message cite « signature ») |

**Indices** :
1. « gain_mesure(n, theta=0.5) : pts = lattice(n) ; ops_bh = forces_toutes(construire(pts), pts, theta)[1] ; gain = n * (n - 1) / ops_bh — le COMPTEUR, pas le chrono. »
2. « poids_modele(pts) : compte(construire(pts)) — {"noeuds", "feuilles_occ", "feuilles_vides", "prof_max"} ; 37 à n = 16, 1437 à n = 1024. »
3. « chrono_* : t0 = time.perf_counter() ; ... ; return time.perf_counter() - t0 — JAMAIS d'assert sur la valeur : type et positivité seulement. »

### Mini-défi — « La suite de validation »

**L'histoire** : un projet se livre avec sa SUITE DE VALIDATION, pas avec une capture d'écran. `validation(n=100, theta=0.5, pas_v=50)` rend un dict à QUATRE familles — la grille du cahier des charges appliquée au produit fini. "physique" : l'erreur de force max contre la directe (0.01783688136844343 à θ = 0.5), la dérive d'énergie après pas_v pas (0.002486232873668337 à 50 pas), la cohérence force/potentiel (1.004008509732587e-07) ; "code" : la structure de l'arbre à t = 0 (181 nœuds, 100 feuilles occupées, 36 vides, prof 4, internes 45) et les DEUX gardes (dupliqué fusionné, critère strict) ; "performance" : ops_direct 9900, ops_bh 5392, gain 1.836053412462908 ; "honnetete" : l'erreur à θ = 0 (2.928900939993006e-15 — le bit près) et `temps_ancres: False` (la suite elle-même refuse d'ancrer un temps). Le harnais recalcule les quatre familles avec ses PROPRES recopies des briques (oracle indépendant) et rejoue les miroirs : θ = 0 → gain 1.0 EXACT, drift 0.00226296912563706 ; pas_v = 10 → 0.0003009401001750067 ; n = 200 θ = 0.5 → gain 2.8633093525180. Le rapport final du projet : CINQ lignes appuyées sur ce dict.

**Consigne** : recopiez des leçons 1-5 : `familles`, `cahier_des_charges`, `retenu`, `ops_direct`, `gain_ops`, `lattice`, `racine`, `quadrant`, `sous`, `inserer`, `construire`, `compte`, `force`, `forces_toutes`, `forces_directes`, `arbre_tie`, `energie`, `vitesses_rotation`, `pas`, `erreur_forces` (+ `evolue` si besoin) ; implémentez `validation(n=100, theta=0.5, pas_v=50)` qui rend le dict de QUATRE clés :

```python
resultat = {
    "physique":    {"erreur_force_max": …, "drift": …, "coherence": …},
    "code":        {"noeuds": …, "feuilles_occ": …, "feuilles_vides": …, "prof_max": …,
                    "internes": …, "duplique_fusionne": …, "critere_strict": …},
    "performance": {"ops_direct": …, "ops_bh": …, "gain": …},
    "honnetete":   {"erreur_theta0_max": …, "temps_ancres": False},
}
```

**Théorie (~185 mots)** : chaque famille est un VERDICT chiffré. Défaut (n = 100, θ = 0.5, pas_v = 50) : physique — erreur_force_max = 0.01783688136844343 (l'approximation d'arbre à θ = 0.5, mesurée contre la directe), drift = 0.002486232873668337 (50 pas symplectiques), coherence = 1.004008509732587e-07 (différence finie h = 1e-6) ; code — 181 nœuds / 100 occ. / 36 vides / prof 4 / 45 internes, duplique_fusionne True (deux corps au même point → masse fusionnée, pas de récursion infinie), critere_strict True (le tie s/d = 1.0 : θ = 1 refuse → 4 ops, θ = 1+ε accepte → 1 op) ; performance — ops_direct 9900, ops_bh 5392, gain 1.836053412462908 ; honnetete — erreur_theta0_max = 2.928900939993006e-15 (à θ = 0 l'arbre REDONNE la somme directe au bit près) et temps_ancres False (déclaré : la suite ne fige aucun temps). Les miroirs montrent la suite RESPONDRE : θ = 0 → ops_bh 9900, gain 1.0 EXACT, erreur_theta0_max inchangée, drift 0.00226296912563706 ; pas_v = 10 → drift 0.0003009401001750067 ; n = 200 θ = 0.5 → gain 2.8633093525180. Quatre familles, un dict, un projet livré.

**Grille de validation exacte** (8 tests ; ORACLE indépendant : le harnais recalcule les quatre familles avec ses PROPRES recopies des briques)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 4 clés {"physique", "code", "performance", "honnetete"} ; "physique" a {"erreur_force_max", "drift", "coherence"} ; "code" a {"noeuds", "feuilles_occ", "feuilles_vides", "prof_max", "internes", "duplique_fusionne", "critere_strict"} ; "performance" a {"ops_direct", "ops_bh", "gain"} ; "honnetete" a {"erreur_theta0_max", "temps_ancres"} — toutes valeurs non None |
| la physique chiffrée | d["physique"]["erreur_force_max"] == 0.01783688136844343 (1e-12) ET d["physique"]["drift"] == 0.002486232873668337 (1e-12) ET d["physique"]["coherence"] == 1.004008509732587e-07 (1e-15) ET toutes > 0 (le message cite « chiffrée ») |
| le code chiffré | d["code"] : noeuds == 181 ET feuilles_occ == 100 ET feuilles_vides == 36 ET prof_max == 4 ET internes == 45 ET noeuds == 100 + 36 + 45 ET duplique_fusionne is True ET critere_strict is True (le message cite « structure ») |
| la performance chiffrée | d["performance"] : ops_direct == 9900 ET ops_bh == 5392 ET gain == 9900 / 5392 ET abs(gain - 1.836053412462908) < 1e-12 (le message cite « performance ») |
| l'honnêteté chiffrée | d["honnetete"]["erreur_theta0_max"] == 2.928900939993006e-15 ET < 1e-13 ET d["honnetete"]["temps_ancres"] is False ET aucun float du dict n'est une valeur temporelle (le message cite « jamais ») |
| le miroir θ = 0 | validation(theta=0.0) : ops_bh == 9900 ET gain == 1.0 EXACT ET erreur_force_max == 2.928900939993006e-15 ET drift == 0.00226296912563706 (1e-12) — l'arbre DÉGÉNÈRE en somme directe (le message cite « dégénère ») |
| le miroir pas_v = 10 | validation(pas_v=10)["physique"]["drift"] == 0.0003009401001750067 (1e-12) ET < validation()["physique"]["drift"] — la suite répond au curseur (le message cite « curseur ») |
| le miroir n = 200 | validation(n=200)["performance"] : ops_direct == 39800 ET gain == 2.8633093525180 (1e-9) ET d["code"]["feuilles_occ"] == 200 — la suite monte en charge (le message cite « charge ») |

**Console de succès** : « Chapitre 15 validé 🎉 — le projet Barnes-Hut est livré avec sa suite : physique (erreur de force 0.01783688136844343 à θ = 0.5, dérive 0.002486232873668337 à 50 pas, cohérence F/U ~1e-7), code (181 nœuds — 100 feuilles occupées, 45 internes — et les deux gardes probantes), performance (9900 ops directes → 5392 via l'arbre, gain ×1.836053412462908, et ×15.41 à n = 2000), honnêteté (à θ = 0 l'arbre redonne la somme directe au bit près : 2.9e−15 ; aucun temps ancré). Prochaine étape : le Ch. 16 — Capstone et bilan. »

**Console d'échec (défi)** : « une suite de validation qui CODerait en dur ses verdicts (des constantes copiées) ne prouverait rien : chaque famille doit être RECALCULÉE par vos briques (le compteur d'ops, le compte de nœuds, la différence finie, la dérive après pas_v pas) — le harnais rejoue tout avec ses propres recopies ; et une suite qui ancrerait un temps mentirait sur son propre contrat : temps_ancres est False et DOIT le rester. »

**Indices** :
1. « validation : construisez l'arbre UNE fois pour les forces (erreur + ops), reconstruisez-le à CHAQUE pas pour la dérive — pas() le fait déjà. »
2. « code : compte(construire(lattice(n))) — internes = noeuds - feuilles_occ - feuilles_vides ; duplique_fusionne et critere_strict : les DEUX gardes exécutées, pas déclarées. »
3. « honnetete : erreur_theta0_max = erreur_forces(pts, 0.0)[0] (2.9e−15 — le bit près) ; temps_ancres = False — la suite le DÉCLARE et le respecte. »

## 3. Labo « Barnes-Hut en direct » (`labo_type: "barneshut"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-14 : jamais le code de l'apprenant). Worker inchangé (aucune branche Python nouvelle). **rAF ANIMÉ** (comme les labos ch3/ch10 : l'évolution tourne en continu tant que « Lecture » est actif ; pause possible ; l'arbre est reconstruit à CHAQUE pas). État persisté : `etat.labo15 = { theta: 0.5, n: 100 }` (l'état lecture/pause repart en pause au rechargement). Déblocage : dès la **leçon 2** (modèle du labo ch2 — `estDeverrouillee("l2")`).

**Noyau unique (JS, référence — original, conventions des leçons)** (entre marqueurs `/* === NOYAU LABO 15 — debut === */` et `/* === NOYAU LABO 15 — fin === */`, extrait verbatim par le pont) :
- Constantes figurées : `G15 = 1.0`, `EPS15 = 0.1`, `DT15 = 0.01`, `OMEGA15 = 0.5`.
- `latticeLab15(n)` : x = (i % k) + 0.5 * Math.floor(i / k), y = Math.floor(i / k), m = 1.0, k = Math.floor(Math.sqrt(n − 1)) + 1 (isqrt via Math.sqrt+floor — exact pour n ≤ 2^52) ; n = 1 → k = 1.
- `racineLab15(xs, ys)` : span = max(max−min x, max−min y) ; bl = 32 − Math.clz32(Math.floor(span)) (bit_length de ⌊span⌋) ; bl = Math.max(1, bl) ; s0 = 2^bl par DOUBLAGE (s0 = 2.0 ; boucle bl−1 fois s0 += s0 — AUCUN Math.pow) ; x0 = (min+max)/2 − s0/2.
- `insererLab15(nd, x, y, m)` / `sousLab15(nd, i)` / `quadrantLab15(nd, px, py)` : MISE À JOUR INCRÉMENTALE du com (cx = (cx·m + x·m')/M), feuille vide → dépôt, feuille occupée → scission en 4 [SO, SE, NO, NE] et redescend, MÊME position → fusion de masse (pas de récursion infinie).
- `forceLab15(nd, x, y, theta, ops, ouverts)` : feuille → corps distinct = 1 op, force adoucie f = G·m/(r²·√r²) via Math.sqrt ; corps soi-même (dx==0 && dy==0) → 0 op ; feuille vide → 0 op ; interne → d = Math.sqrt(d2), critère STRICT `d > 0 && nd.s / d < theta` (sinon ouverture, la boîte {x0, y0, s} poussée dans `ouverts` si le tableau est fourni — overlay), récursion [SO, SE, NO, NE].
- `forcesToutesLab15(nd, pts, theta)` : N traversées, ops cumulés EXACTS ; rend {forces, ops}.
- `energieLab15(pts, vit)` : cinétique (Σ ½·m·v²) puis potentielle (Σ i<j −G·m·m'/√(r²+ε²)) — MÊME ordre que Python (le drift affiché suit le miroir).
- `vitessesLab15(pts)` : centre = moyennes, v = (−OMEGA·(y−cy), OMEGA·(x−cx)).
- `pasLab15(pts, vit, theta)` : reconstruit l'arbre, forces, puis v += a·dt POUR TOUS, puis x += v·dt POUR TOUS (l'ordre des deux boucles est le contrat symplectique) ; rend {pts, vit, ops}.
- **PERMISES libm** : Math.sqrt, Math.clz32, Math.floor, Math.min, Math.max, Math.abs UNIQUEMENT — PAS de pow/cos/sin/exp (la rotation initiale est algébrique, la puissance de deux vient du doublage, l'isqrt vient de sqrt+floor) — le pont attend zéro résidu libm hors sqrt.

**Ancres du noyau (miroir `verify_ch15.py`, scénario figé n = 16)** : s0 = 8.0, x0 = −1.75, y0 = −2.5 ; com racine (2.25 ; 1.5) ; force corps 0 θ = 0.5 → fx = 2.5877629655465157 (mots 0x11d693fd/0x4004b3bd), fy = 1.4586214093273082 (mots 0x6724e645/0x3ff75683) — **bit-exact avec le miroir Python** (validé par la sonde AVANT rédaction) ; ops corps 0 = 12 ; ops totales 240/234/164 aux θ 0/0.5/1.

**Boucle rAF (hors noyau)** : si lecture : pasLab15 → ops du pas affichés, ms = performance.now() delta (JAMAIS ancré), drift = energieLab15/E0 − 1 affiché ; dessin des corps (disques, rayon fixe 2 px, masses égales), de l'OVERLAY du quadtree (boîtes des nœuds OUVERTS pendant le pas de calcul de la force du corps 0 — collectées via `ouverts`), des barres ops BH (compteur EXACT) contre N² (ops_direct = n·(n−1)), du ms vivant et du drift. Reinit : lattice + rotation, E0 recalculé. Curseurs θ / N : reprise à t = 0.

**Rendu (canvas 640×430)** : fond sombre ; les n corps en points clairs ; l'overlay du quadtree en traits fins semi-transparents (boîtes ouvertes du corps sentinelle — l'algorithme SE VIT) ; panneau droit (x = 500..632) : N, θ, ops BH (exact), ops N² (n·(n−1)), gain ×(N²/ops — flottant), ms vivant, drift E(t)/E0 ; deux barres horizontales ops (BH contre direct, échelle linéaire bornée par ops_direct).

**Contrôles (inspecteur — `#inspecteur-15`)** : curseur `lab15-theta` ∈ [0, 1] pas 0.05 (21 valeurs ; défaut 0.5), slider `lab15-n` ∈ [16, 500] pas 1 (défaut 100), bouton `btn-lab15-lecture` (« Lecture »/« Pause »), bouton `btn-lab15-reinit` (« Réinitialiser »), note `.labo-note` « Le curseur θ est le levier de l'approximation : θ = 0 refuse tout (l'arbre dégénère en somme directe, ops == N²), θ = 1 accepte tôt (moins d'ops, plus d'erreur) — l'overlay montre les nœuds que le corps sentinelle a OUVERTS ; les ops sont comptés EXACTEMENT, les ms sont mesurés en direct, jamais ancrés ».

⚠️ Cas extrêmes couverts : θ = 0 (ops == n·(n−1) EXACT au compteur — la barre BH touche la barre N²) ; θ = 1 (ops mínimales, erreur visible dans le drift) ; N = 16 (lattice 4×4, arbre 37 nœuds) ; N = 500 (lattice ~23×22, ~60 fps visés) ; n impair (k = isqrt(n−1)+1, la dernière rangée incomplète) ; pause (pas de rAF qui tourne, état conservé) ; reinit (t = 0, E0 recalculé) ; bascule hors labo (rAF suspendu à la sortie — propre).

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 15, titre: "Projet de spécialisation au choix", json: "../content/lecons_ch15.json", labo: "barneshut" }` après la rangée 14.
- SOURCES : ajout de `r.wiki-barneshut`, `r.nature-barnes`, `r.wiki-quadtree`, `r.plos-wilson`, `r.arxiv-vidal`, `r.arxiv-schollwock`, `r.wiki-stiff` (88 → 95 ; `r.wiki-nbody`, `r.wiki-complexite`, `r.wiki-landau`, `r.scipy-ivp`, `r.wiki-rk4`, `r.py-time`, `r.scilectures`, `r.compphysics`, `r.wiki-mps` déjà définis).
- État : `etat.labo15 = { theta: 0.5, n: 100 }` (défaut dans `chargerEtat`) ; aucun temps persisté.
- `majModesLabo()` à 15 voix : un seul `#inspecteur-N` visible ; `#inspecteur-15` lié à `estDeverrouillee("l2")` (modèle du labo ch2) ; message de déblocage « dès la leçon 2 ».
- `dessiner()` : dispatch `barneshut` → `dessinerLab15()` ; la boucle rAF du labo (démarrée/arrêtée par `btn-lab15-lecture`) est suspendue proprement à la sortie du labo.
- `initLabo15()` : greffe du curseur θ (`lab15-theta`), du slider N (`lab15-n`), des boutons (`btn-lab15-lecture`, `btn-lab15-reinit`) ; restauration depuis `etat.labo15` ; reprise à t = 0 sur tout curseur.
- **Noyau labo 15 dans app.js** : entre marqueurs `/* === NOYAU LABO 15 — debut === */` / `/* === NOYAU LABO 15 — fin === */` (G15, EPS15, DT15, OMEGA15, latticeLab15, racineLab15, sousLab15, quadrantLab15, insererLab15, forceLab15, forcesToutesLab15, energieLab15, vitessesLab15, pasLab15 ; PERMISES : Math.sqrt, Math.clz32, Math.floor, Math.min, Math.max, Math.abs UNIQUEMENT) — à côté des marqueurs LABO 12/13/14, le noyau Ch. 1 (mulberry32 ×2) INTACT.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-15` après `#inspecteur-14` (curseur `lab15-theta` (0..1, pas 0.05), slider `lab15-n` (16..500, pas 1), boutons `btn-lab15-lecture` / `btn-lab15-reinit`, note `.labo-note`) ; pied de page « Étape 18 : 15 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-15` (marge/label/boutons/curseurs ; styles `.lab15-*` si besoin).

## 5. Critères d'acceptation Étape 18 (code)

1. Le chapitre 15 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 14 ; son labo se débloque dès la leçon 2.
2. Les 5 leçons jouables : départs, sandbox, ancres DÉTERMINISTES (leçon 1 : familles 4, cahier {A, B, C} avec B/C fautive chacun sur UNE famille, retenu ["A"], ops_direct 9900/3998000, gains 1.0 EXACT / 1.836053412462908 / 9.3692848769050 / 15.4113615425239 ; leçon 2 : lattice pts[0]/[4]/[15]/[99] EXACTS, racine s0 = 8.0/x0 = −1.75/y0 = −2.5 (et 32.0 à n = 100, 2.0 à n = 1), tracé 1/9/13/21/37, enfants x0/y0/s + masses 5/3/3/5 + coms EXACTS, dupliqué fusionné, n = 1024 → 1437/1024/54/6/359 ; leçon 3 : f0 fx/fy bit-exacts (== aux littéraux 2.5877629655465157 / 1.4586214093273082), ops corps 0 = 12, zéros gratuits (soi-même, feuille vide), tie STRICT 4 ops / 1 op, ops 240/234/164 et 9900/5392/2716, BH(θ=0) fx bit-identique à la directe et fy à 1 ULP, leçon 4 : E0 = −1045.882835194802, rotation (6.75 ; 4.5) v0 (2.25 ; −3.375), un pas bit-exact (v d'abord, x ensuite), drifts 10/50/100 aux deux θ EXACTS (non-monotonie dite), erreurs 0.01783688136844343/0.004887425921369286 et 2.928900939993006e-15, cohérence 1.004008509732587e-07 ; leçon 5 : cascade (13900/39800, 46801/249500, 106625/999000, 259419/3998000) gains croissants, poids 37/1437 nœuds, relations getsizeof (feuille==interne, {}<feuille, stable), chronos float > 0 JAMAIS ancrés, tracemalloc pic > base), messages pédagogiques conditionnels (INVERSE raté par le gain inversé, THETA raté par le critère non strict).
3. Mini-défi « La suite de validation » : `validation(n=100, theta=0.5, pas_v=50)` → QUATRE familles — oracle : physique (0.01783688136844343, 0.002486232873668337, 1.004008509732587e-07), code (181/100/36/4/45, duplique_fusionne True, critere_strict True), performance (9900, 5392, 1.836053412462908), honnetete (2.928900939993006e-15, temps_ancres False) ; miroirs θ = 0 → (9900, 1.0, 2.928900939993006e-15, 0.00226296912563706), pas_v = 10 → 0.0003009401001750067, n = 200 → (39800, 2.8633093525180, feuilles_occ 200).
4. Laboratoire « Barnes-Hut en direct » : rAF ANIMÉ ; curseur θ ∈ [0, 1] pas 0.05, slider N ∈ [16, 500], boutons Lecture/Pause et Réinitialiser ; overlay du quadtree (boîtes ouvertes du corps sentinelle), barres ops BH contre N² (compteur EXACT : θ = 0 → ops == n·(n−1)), ms vivant JAMAIS ancré, drift E(t)/E0 ; débloqué dès la leçon 2 ; les labos Ch. 1-14 restent intacts et récupérables.
5. `python3 tools/selftest_ch15.py` : 38/38 tests verts avec les références + 2 contrôles négatifs probants (« INVERSE » sur la LEÇON 1 — un gain_ops fautif = ops_bh/ops_direct inversé : les tests de gain sautent — le message porte le mot « INVERSE » ; « THETA » sur la LEÇON 3 — un force fautif au critère `s/d <= theta` (non strict) : le tie-test saute (θ = 1 accepterait le nœud) — le message porte le mot « THETA »).
6. Pont Python↔JS du labo (`tools/pont_labo15.py`, exit 0) : noyau extrait verbatim de app.js par les marqueurs NOYAU LABO 15 ; PERMISES = Math.sqrt, Math.clz32, Math.floor, Math.min, Math.max, Math.abs (zéro résidu libm hors sqrt — PAS de pow/cos/sin/exp) ; ancres bit-exactes : s0 = 8.0, x0 = −1.75, y0 = −2.5, com (2.25 ; 1.5), fx mots 11d693fd/4004b3bd, fy mots 6724e645/3ff75683, ops corps 0 = 12, ops totales 240/234/164 ; M2 : le miroir JS 32 − clz32(⌊span⌋) == bit_length(int(span)) sur la GRILLE n ∈ [2, 2000] (la boucle while : 89 écarts, rejetée).
7. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 15 (les 7 nouveaux ids contrôlés HTTP 200 au 2026-11-11, titres conformes — écarts notés : `Arbre_quadtree` FR 404 → article EN « Quadtree », arXiv TEBD `quant-ph/0310089` retrouvé via l'API export.arxiv.org après sondage erroné (0310086 = Pearle, hors sujet), artcompsci.org HTTP 000 ×3 non retenu).
8. Honnêteté des mesures : AUCUN temps ancré — les tests des leçons ne contiennent AUCUNE valeur temporelle (structure seule : compteur d'ops, comptes de nœuds, types, positivité) ; `getsizeof` ancré par les RELATIONS (feuille==interne, {}<feuille — jamais les valeurs : 156 Pyodide / 272 CPython local), `tracemalloc` par la STRUCTURE (pic > base), les ancres sont des COMPTEURS d'opérations (240/234/164, 9900/5392/2716, cascade des gains), des comptes de nœuds (37/181/1437), des RÉSULTATS de calculs (forces bit-exactes, drifts, erreurs, cohérence) et des booléens de gardes (duplique_fusionne, critere_strict, temps_ancres False) ; le labo affiche des mesures vivantes sans jamais les figer.
9. Total du prototype après Étape 18 : **560 tests unitaires** (522 + 38 du Ch. 15) + **29 contrôles négatifs probants** (27 + 2).

