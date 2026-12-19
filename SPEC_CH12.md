# SPEC_CH12.md — Spécification fonctionnelle et pédagogique : Chapitre 12 « Méthodes de Monte Carlo et systèmes à plusieurs corps »

> **Statut** : spécification Étape 15 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH07.md` (réemploi du harnais `_chk`/`_msg`, ancres à la leçon n = 1 + oracles), `SPEC_CH10.md` §3 (labo animé rAF), `SPEC_CH11.md` (labo événementiel, noyau JS hors du code de l'apprenant). Ce fichier décrit le **delta** du Chapitre 12 — PREMIER chapitre STOCHASTIQUE : le hasard entre dans la boîte à outils, mais uniquement REPRODUCTIBLE — la règle « aucune graine » des chapitres 3-11 devient « graines FIGÉES obligatoires ». Adossé au Ch. 3 (le trapèze qu'on savait faire en 1D, ici dépassé par la dimension), au Ch. 4 (la moyenne vectorisée) et au Ch. 9 (les grilles ; ici le réseau d'Ising est un état STATISTIQUE, pas une solution d'EDP).
> **Convention figée du chapitre** : tout tirage passe par un objet semé explicite — leçons : `np.random.default_rng(graine)` (PCG64, graines 42 et 7, JAMAIS le flux legacy global `np.random.*`) ; labo : PRNG maison **mulberry32** (bryc, arithmétique 32 bits `Math.imul`/`>>> 0`, graines 42 pour l'Ising et 43 pour l'intégration, re-seed au « Repartir ») ; les deux sources de hasard sont DISTINCTES et documentées. Un estimateur est ⟨f⟩ ± σ/√N ; toute comparaison physique tient dans une bande **±3σ** (σ_th analytique quand elle existe, σ binomiale pour les fréquences). ΔE d'Ising = 2·s·Σvoisins ∈ {−8, −4, 0, +4, +8}, RECALCULÉ FRAIS à chaque site visité (décision CORRIGÉE par la mesure : le ΔE précalculé une fois par balayage crée un attracteur antiferromagnétique — damier stable, |m| ≈ 0, E/spin POSITIF +1.75 à T = 2 < T_c — et est rejeté, voir `RESSOURCES.md` §Ch. 12). Curseur du labo : T = k/20 pour k ∈ [10, 100] (91 températures 0.5 → 5.0, division IEEE identique des deux côtés du pont).
> **Traçabilité** : `r.wiki-montecarlo`, `r.wiki-pseudo-alea`, `r.wiki-grands-nombres`, `r.wiki-ech-pref`, `r.wiki-markov`, `r.wiki-metropolis`, `r.wiki-ising`, `r.wiki-transition`, `r.krauth`, réutilisés `r.compphysics`, `r.scilectures` — voir `INTEGRATION.md` §Chapitre 12.
> **Mission (ligne 66)** : « Ch. 12 : Méthodes de Monte Carlo et systèmes à plusieurs corps (échantillonnage, Metropolis, Ising 2D avec transition de phase magnétique). *Labo : laboratoire d'intégration stochastique + Ising 2D avec transition de phase magnétique.* »
> **Ancres** : toutes mesurées AVANT rédaction dans deux vérificateurs autonomes (`/tmp/opencode/verify_ch12.py` ancres NumPy des leçons + contrôles négatifs, sortie archivée `ancres_ch12.txt` ; `verify_ch12b.py` miroir mulberry32 + noyau Ising du labo, sortie archivée `ancres_ch12b.txt`) + recensement des 182 facteurs de Boltzmann du curseur (glibc vs V8 : ~25 écarts de 1 ulp, facteurs à T = 2.0 et T = 3.0 bit-identiques — ancres Ising du pont bit-exactes, résidu ≤ 1 ulp documenté pour les autres T).

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Numéro / titre | Ch. 12 — Méthodes de Monte Carlo et systèmes à plusieurs corps |
| Fichier contenu | `content/lecons_ch12.json` |
| Leçons | 5 (l1..l5) + 1 mini-défi |
| Tests | **38** (6/leçon × 5 + 8/défi) |
| Contrôles négatifs | **2** probants (« REPRODUCTIBLE » leçon 1, « MAGNETISATION » leçon 5) |
| Labo | « Monte Carlo en direct » (`labo_type: "montecarlo"`, JS pur, DEUX modes : Ising animé rAF + Intégration événementiel) |
| Déblocage | débloqué par le mini-défi du Ch. 11 ; son propre défi débloque le Ch. 13 |
| `progression_total` | 6 ; `temps_execution_max_s` : 4 |
| Suivant | Ch. 13 « Haute Performance » (mission ligne 69) |

## 2. Leçons

### Leçon 1 — « Dés reproductibles : l'objet Generator »

**Théorie (~195 mots)** : un générateur pseudo-aléatoire est une FORMULE : une graine entre, une suite de nombres sort, TOUJOURS la même à graine égale — le hasard est un calcul, donc répétible. NumPy le dit avec l'objet `Generator` : `rng = np.random.default_rng(42)` fabrique un générateur PCG64 semé ; `rng.random(n)` rend n uniformes dans [0, 1) ; `rng.integers(1, 7, size=n)` rend n dés à six faces. Mesuré : deux générateurs frais à graine 42 produisent EXACTEMENT la même suite — `rng.random(4)` = (0.77395605, 0.43887844, 0.85859792, 0.69736803) deux fois (array_equal au bit). Le contrat de la semaine : TOUT tirage passe par le `rng` PASÉ en argument — jamais le flux legacy global (`np.random.uniform` sans objet), qui avance sans vous et rend le résultat IRRÉPRODUCTIBLE. L'estimateur de Monte Carlo type : estimer π en lançant n points uniformes dans le carré [−1, 1)² — dedans si x² + y² ≤ 1, π̂ = 4·dedans/n : 3.12 à n = 100, 3.08 à n = 1000, 3.1256 à n = 10 000, 3.14178 à n = 1 000 000 (graine 42 figée ; graine 7 donne 3.1248 à n = 5000 contre 3.1464 — même code, autre graine, autre valeur, MEME méthode). L'erreur typique est σ_th = √(π(4−π)/n) : à n = 1e4, 0.01642183367736324 — l'erreur mesurée 0.01599 tient dans 3σ. Et le piège de la graine dupliquée : tirer d1 et d2 de DEUX générateurs à la MÊME graine donne deux suites IDENTIQUES — la somme de deux dés identiques est toujours paire, la fréquence du 7 tombe à 0.0 : un seul flux, deux tirages successifs, freq(7) = 0.16884 (3σ binomiale 0.0035355339059327377).

**Consigne** : implémentez `fabrique_generator(graine)` — np.random.default_rng(graine) — `uniformes(rng, n)` — rng.random(n) — `estime_pi_rejet(rng, n)` — π̂ = 4·dedans/n avec x = 2u−1, y = 2u−1 DANS CET ORDRE — et `freq_somme_des(rng, n)` — d1 = rng.integers(1, 7, size=n), d2 = rng.integers(1, 7, size=n), rend la somme.

**Départ** (`ch12_l1_depart.py`) : squelettes des QUATRE fonctions (docstring : la graine, l'ordre x puis y, le contrat « un seul flux »), zone de tests locale (deux générateurs à même graine, uniformes bornés, π̂ à quatre n, la fréquence du 7, la divergence graine 42/7).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| même graine → même suite | `uniformes(fabrique_generator(42), 4)` == `uniformes(fabrique_generator(42), 4)` AU BIT (array_equal) ET toutes les valeurs dans [0, 1) — la reproductibilité, définition d'un PRNG |
| uniformes bornés | `uniformes(fabrique_generator(42), 100000)` : (min ≥ 0) == True et (max < 1) == True ET |moyenne − 0.5| ≤ 3/√(12·1e5) = 0.0027386127875258306 (mesuré 0.0006249366621588) — des uniformes honnêtes |
| π̂ par rejet | `estime_pi_rejet(fabrique_generator(42), 10000)` == 3.1256 EXACTEMENT (== au bit, déterministe à graine figée) ET |π̂ − π| ≤ 3·√(π(4−π)/1e4) = 0.04926550103208972 — l'estimation tient dans sa barre d'erreur |
| la convergence 1/√n | π̂ à graine 42 : == 3.12 à n = 100 (1e-12) ET == 3.08 à n = 1000 ET == 3.14178 à n = 1e6 ET |π̂(1e6) − π| < |π̂(100) − π|/10 — moins de tirages, plus d'erreur (le message cite « 1/√n ») |
| les dés sur UN flux | `freq_somme_des(fabrique_generator(42), 100000)` : min de la somme == 2, max == 12 ET freq(7) == 0.16884 EXACTEMENT (1e-12) ET |freq(7) − 1/6| ≤ 3·√((1/6)(5/6)/1e5) = 0.0035355339059327377 — deux tirages SUCCESSIFS du même flux |
| REPRODUCTIBLE au bit | `estime_pi_rejet(fabrique_generator(42), 5000)` == 3.1464 exactement ET un DEUXIÈME appel identique rend EXACTEMENT le même float (== au bit) ET graine 7 rend 3.1248 (≠ 3.1464) — même graine, même résultat ; autre graine, autre résultat — le message porte le mot **« REPRODUCTIBLE »** |

**Indices** (après 2/4/6 échecs) :
1. « fabrique_generator(g) : return np.random.default_rng(g) — PAS np.random.seed(g) + np.random.random : le flux legacy global avance tout seul, deux appels ne rendront jamais la même chose (c'est le contrôlé REPRODUCTIBLE). »
2. « estime_pi_rejet(rng, n) : x = rng.random(n) * 2.0 - 1.0 PUIS y = rng.random(n) * 2.0 - 1.0 — l'ORDRE des tirages fixe les ancres : x consomme les n premiers, y les n suivants ; dedans = (x*x + y*y) <= 1.0 ; return 4.0 * int(dedans.sum()) / n. »
3. « freq_somme_des(rng, n) : d1 = rng.integers(1, 7, size=n) PUIS d2 = rng.integers(1, 7, size=n) sur le MÊME rng — deux générateurs à la même graine rendraient d1 == d2 (somme toujours paire, freq(7) = 0.0 : le piège mesuré). »

### Leçon 2 — « Intégrer par la moyenne : ⟨f⟩ ± σ/√N »

**Théorie (~195 mots)** : intégrer f, c'est moyenner f sur des tirages uniformes : Î = ⟨f(u)⟩ et l'erreur typique est σ̂ = std(f(u), ddof=1)/√n — la loi des grands nombres en version calculable. Pour f = eˣ sur [0, 1] : I = e − 1 = 1.718281828459045 (au bit) et la variance théorique est ∫f² − (∫f)² = (e²−1)/2 − (e−1)², d'où σ_th = 0.4919711449391777 — l'erreur attendue tombe comme σ_th/√n : 0.01567111767987707 à n = 1000, 0.004907875442449364 à n = 1e4, 0.0015548598365198057 à n = 1e5 (ratio exact 10 entre 3σ/√1e3 et 3σ/√1e5). Mesuré à graine 42, n = 1e4 : Î = 1.7132106910860385, σ̂ = 0.004907875442449364, |Î − I| = 0.005071137373006573 ≤ 3σ̂ — le resultat tient dans SA barre. Pareil pour π : f(x) = 4/(1+x²) sur [0, 1] donne Î = 3.148254239582745 ± 0.006418473879844455 contre π = 3.141592653589793. Et le duel honnête en 1D : le trapèze composite à N = 100 vaut 1.7182961474504177 — erreur 1.431899137260828e-05, 350 fois MIEUX que le Monte Carlo à n = 1e4 — le trapèze gagne en dimension 1. MAIS le trapèze quadrille un réseau : en dimension d, N^(1/d) points par axe → en dimension 100, 10^100 cases — impossible. Le Monte Carlo, lui, moyenne : chaque « échantillon » peut être la moyenne de f sur d tirages — 10 000 échantillons de dimension 100 (1e6 tirages au total) donnent Î = 1.7183116599628316, σ̂_d = 0.0004899431095507914, erreur 2.9831503786548197e-05 ≤ 3σ̂_d : l'erreur du Monte Carlo NE DÉPEND PAS de la dimension — c'est LE argument de la méthode.

**Consigne** : implémentez `integrale_mc(f, rng, n)` — rend le couple (Î, σ̂) avec σ̂ = f(rng.random(n)).std(ddof=1)/√n — `trapezes(f, a, b, N)` — le trapèze composite du Ch. 3 — et `sigma_theorique_ex()` — √((e²−1)/2 − (e−1)²).

**Départ** (`ch12_l2_depart.py`) : squelettes des TROIS fonctions (docstring : la recette ⟨f⟩ ± σ/√n, le trapèze composite, la variance théorique de eˣ), zone de tests locale (eˣ et 4/(1+x²) aux trois n, la barre 3σ, le duel trapèze, la dimension 100).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| eˣ n=1e4 dans sa barre | `integrale_mc(np.exp, fabrique_generator(42), 10000)` : Î == 1.7132106910860385 EXACTEMENT (1e-12) ET σ̂ == 0.004907875442449364 (1e-12) ET |Î − (e−1)| ≤ 3·σ̂ == True — l'estimateur tient dans sa propre barre d'erreur |
| la variance théorique | `sigma_theorique_ex()` == 0.4919711449391777 à 1e-12 ET (e−1) == 1.718281828459045 au bit (== float) — ∫f² − (∫f)² donne la barre SANS tirer |
| π par la moyenne | `integrale_mc(lambda u: 4.0/(1.0+u*u), fabrique_generator(42), 10000)` : Î == 3.148254239582745 (1e-12) ET σ̂ == 0.006418473879844455 ET |Î − π| ≤ 3·σ̂ ET π < Î (Î au-DESSUS de π : Î − π = +0.006661585992951746, dans la bande) — l'intégrale de π approchée à 0.007 |
| le duel 1D | `trapezes(np.exp, 0.0, 1.0, 100)` == 1.7182961474504177 (1e-12) ET erreur_trapèzes == 1.431899137260828e-05 à 1e-9 ET erreur_trapèzes < erreur_MC(n=1e4) — en dimension 1, le trapèze gagne (le message le dit honnêtement) |
| la loi 1/√n | Î(1e3) == 1.714787207444268 ET Î(1e5) == 1.7192487216020627 (1e-12 chacun) ET 3·σ_th/√1e3 == 0.046672480832658646 ET 3·σ_th/√1e5 == 0.004667248083265864 ET le ratio == 10.0 EXACTEMENT — l'erreur tombe comme 1/√n, il faut ×100 de tirages pour gagner un chiffre |
| la dimension 100 | u = fabrique_generator(42).random((10000, 100)) ; fd = np.exp(u).mean(axis=1) : Î_d == 1.7183116599628316 (1e-12) ET σ̂_d == 0.0004899431095507914 (1e-12) ET |Î_d − (e−1)| ≤ 3·σ̂_d == True ET 10**100 > 10**4 == True — 10^100 cases impossibles, 1e6 tirages suffisants (le message cite « dimension ») |

**Indices** :
1. « integrale_mc(f, rng, n) : v = f(rng.random(n)) ; return (v.mean(), v.std(ddof=1) / math.sqrt(n)) — le ddof=1 est l'écart-type ÉCHANTILLONNEL (divise par n−1) ; sans lui la barre est un poil trop optimiste. »
2. « trapezes(f, a, b, N) : x = np.linspace(a, b, N+1) ; return float(np.sum(f(x)) * (b−a)/N − (f(a) + f(b)) * (b−a)/(2.0·N)) — les deux BOUTS pèsent moitié : le np.sum compte f(a) et f(b) entiers, on retire la moitié de chacun. »
3. « σ_th/√n : la barre 3σ à n = 1e3 est 10× plus large qu'à n = 1e5 — gagner UN chiffre d'erreur coûte ×100 de tirages : c'est la loi 1/√n, elle n'épargne personne. »

### Leçon 3 — « Échantillonner une loi : l'importance »

**Théorie (~195 mots)** : tirer uniforme et moyenner f, c'est intégrer — mais on peut faire BEAUCOUP mieux en tirant là où f PÈSE : ⟨f⟩_g = ⟨f/g⟩_g. Le contre-exemple parfait : f = eˣ sur [0, 1] et la densité EXACTEMENT proportionnelle g(x) = eˣ/(e−1). La recette d'échantillonnage : la fonction de répartition de g est G(x) = (eˣ−1)/(e−1), son inverse est CDF⁻¹(u) = log1p((e−1)·u) — tirer u uniforme et poser x = log1p((e−1)u) SUIV g. Alors le poids w = f/g = eˣ·(e−1)/eˣ est CONSTANT = e−1 : Î = ⟨w⟩ = 1.7182818284590449 et σ̂ = 2.4193883984793375e-18 — la variance est ANNULÉE, l'estimateur ne se trompe plus que d'un ulp. Les 4 premiers x à graine 42 : (0.84581445, 0.56196551, 0.90636693, 0.78767288) pour u = (0.77395605, 0.43887844, 0.85859792, 0.69736803). À l'autre bout : g uniforme (tirer x = u, poids eˣ) rend σ̂ = 0.004907875442449364 — honnête mais rien de plus ; g = 2x (triangulaire, CDF⁻¹ = √u, poids eˣ/(2x)) rend σ̂ = 0.010499762374727812 — PIRE que l'uniforme : un g mal choisi AGGRAVE (il concentre les tirages là où f est petite). Et la faute classique : échantillonner g en oubliant les poids f/g — la moyenne de eˣ sur les tirages g biaisée vers (e+1)/2 = 1.8591409142295225 (mesuré 1.854195007637917, à 3σ du biais, très loin de e−1 = 1.718281828459045). Même recette pour π : f = 4/(1+x²) sur [0, 1], g = f/π, CDF⁻¹(u) = tan(u·π/4) → poids π constants → Î = 3.141592653589794, |Î − π| = 8.881784197001252e-16, σ̂ = 9.015789899485902e-18.

**Consigne** : implémentez `tirage_g(rng, n)` — log1p((e−1)·u) — `importance_exacte(rng, n)` — (⟨w⟩, σ̂) avec w = eˣ·(e−1)/eˣ — `importance_uniforme(rng, n)` — x = u, w = eˣ — `importance_triangulaire(rng, n)` — x = √u, w = eˣ/(2x) — et `importance_pi(rng, n)` — x = tan(u·π/4), w = f(x)·π/f(x).

**Départ** (`ch12_l3_depart.py`) : squelettes des CINQ fonctions (docstring : CDF⁻¹, le poids f/g, le piège sans poids), zone de tests locale (les 4 premiers x, la variance annulée, le duel des trois g, le biais sans poids, π).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| le tirage exact | `tirage_g(fabrique_generator(42), 4)` == `tirage_g(fabrique_generator(42), 4)` AU BIT (array_equal, déterministe) ET toutes les valeurs dans (0, 1] ET log1p((e−1)·1.0) == 1.0 à 1e-12 (CDF⁻¹(1) = 1 : le support est bien [0, 1]) |
| la variance annulée | `importance_exacte(fabrique_generator(42), 10000)` : Î == 1.7182818284590449 à 1e-12 ET σ̂ ≤ 1e-15 (mesuré 2.4193883984793375e-18) ET |Î − (e−1)| ≤ 1e-12 — g ∝ f annule la variance (le message cite « annulée ») |
| le duel des g | `importance_uniforme` → Î == 1.7132106910860385 (1e-12, MÊME valeur que la leçon 2 : même flux, même estimateur) ET σ̂ == 0.004907875442449364 ; `importance_triangulaire` → Î == 1.7104939067028957 ET σ̂ == 0.010499762374727812 > σ̂_uniforme — un g qui ne colle pas à f est PIRE (le message cite « pire ») |
| le biais sans poids | le harnais recalcule SANS poids (x = log1p((e−1)u), moyenne de eˣ) : Î == 1.854195007637917 à 1e-12 ET le biais théorique (e+1)/2 == 1.8591409142295225 exact ET |Î − (e+1)/2| ≤ 3·σ̂_fautif (σ̂_fautif == 0.004952447702193173) ET |Î − (e−1)| > 0.1 — oublier f/g décale tout |
| π par importance | `importance_pi(fabrique_generator(42), 10000)` : Î == 3.141592653589794 à 1e-12 ET |Î − π| ≤ 1e-12 (mesuré 8.881784197001252e-16) ET σ̂ ≤ 1e-15 — les poids constants f/g = π font le travail |
| la cohérence du poids | le poids w = f/g d'importance_exacte est CONSTANT : w(4) == [e−1]×4 au bit près (Î(n=4) == 1.718281828459045 EXACTEMENT, σ̂(n=4) == 0.0 pile) ET f(0.5)·(e−1)/f(0.5) == (e−1) au bit — g = f/(e−1) par construction |

**Indices** :
1. « tirage_g(rng, n) : u = rng.random(n) ; return np.log1p((math.e - 1.0) * u) — log1p((e−1)·u) est l'inverse de G(x) = (eˣ−1)/(e−1) : tirer u uniforme et déformer donne des x qui suivent g. »
2. « importance_exacte : x = tirage_g(rng, n) ; w = np.exp(x) * (math.e - 1.0) / np.exp(x) — le poids est f/g, PAS f·g ; il vaut e−1 CONSTANT : la variance tombe à ~0. »
3. « Si ton importance_exacte rend 1.854195007637917, tu as OUBLIÉ les poids (moyenne de eˣ sur les tirages g) : la moyenne est biaisée vers (e+1)/2 = 1.8591409142295225 — l'estimateur est ⟨f/g⟩, jamais ⟨f⟩ sous g. »

### Leçon 4 — « Metropolis 1D : marcher vers la loi cible »

**Théorie (~195 mots)** : échantillonner une loi qu'on ne sait pas inverser ? On MARCHE : à chaque pas, proposer x' = x + δ·(2u₁ − 1) puis ACCEPTER avec la probabilité du ratio des densités — cible gaussienne N(0,1) : p(x')/p(x) = exp(−(x'² − x²)/2) — accepté si log_ratio ≥ 0, sinon tirer u₂ < exp(log_ratio). DEUX tirages par pas, TOUJOURS (même si l'acceptation est certaine) : l'ordre du flux est fixé. La chaîne de Markov converge vers la cible : moyenne ≈ 0, σ ≈ 1 (mesuré 1.0059152570110854 à δ = 2). Le pas δ règle tout : acceptation 0.9012 (δ = 0.5), 0.63275 (δ = 2), 0.3217 (δ = 5) — petit δ : presque tout accepté mais la marche rampe ; grand δ : tout refusé sauf les bonds chanceux. Et les échantillons sont CORRÉLÉS (ρ₁ = np.corrcoef des voisins) : 0.9641467485659413 (δ = 0.5 — la chaîne rampe, échantillons jumeaux), 0.6982447004376097 (δ = 2), 0.5784970985144663 (δ = 5) — n échantillons corrélés ne valent pas n tirages indépendants. Le BURN-IN : partir de x₀ = 10, c'est commencer LOIN de la bosse — la moyenne des 100 premiers pas vaut 1.1717533242319995 (biaisée) ; après 1000 pas d'échauffement, la moyenne tombe à 0.018738114215771134 : on JETTE le burn-in. La reproductibilité tient : vals[0] == vals[1] au bit (la 2e proposition à graine 42 est refusée), vals[0:4] = (1.09582419, 1.09582419, −0.52746641, 0.51709239) ; graine 7 : acc = 0.6281, moyenne = 0.0031774382933490043 — autre trajectoire, même cible.

**Consigne** : implémentez `pas_metropolis(x, delta, rng)` — rend (nouveau_x, accepte) — `marche_metropolis(rng, n, delta, x0=0.0)` — rend (valeurs, taux d'acceptation) — et `rho1(vals)` — np.corrcoef(vals[:-1], vals[1:])[0, 1].

**Départ** (`ch12_l4_depart.py`) : squelettes des TROIS fonctions (docstring : DEUX tirages par pas, le log-ratio, le burn-in), zone de tests locale (les trois δ, le burn-in x₀ = 10, ρ₁, la reproductibilité vals[0:4], la graine 7).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| DEUX tirages par pas | vals = marche_metropolis(fabrique_generator(42), 20000, 2.0)[0] : vals[0] == vals[1] EXACTEMENT (== au bit : la 2e proposition est REFUSÉE, la position ne bouge pas) ET vals == marche_metropolis(fabrique_generator(42), 20000, 2.0)[0] AU BIT (array_equal) — la reproductibilité au flux près |
| l'acceptation selon δ | acc(0.5) == 0.9012 ET acc(2.0) == 0.63275 ET acc(5.0) == 0.3217 (1e-12 chacun) ET acc(0.5) > acc(2.0) > acc(5.0) — δ grand : bond cost, refus massif |
| le burn-in | marche_metropolis(fabrique_generator(42), 20000, 2.0, x0=10.0) : moyenne des 100 premiers == 1.1717533242319995 (1e-12, biaisée) ET moyenne après 1000 pas == 0.018738114215771134 ET |moyenne_burn > moyenne_après| — on JETTE le début (le message cite « burn-in ») |
| la cible retrouvée | σ(vals après burn, δ = 2.0) == 1.0059152570110854 (1e-12) ET |σ − 1| ≤ 0.05 ET |moyenne après burn| ≤ 0.1 — la chaîne marche vers N(0,1) |
| les échantillons corrélés | rho1(δ = 0.5) == 0.9641467485659413 ET rho1(δ = 2.0) == 0.6982447004376097 ET rho1(δ = 5.0) == 0.5784970985144663 (1e-12 chacun) ET les trois décroissent avec δ — plus δ grand, plus les pas sont indépendants (le message cite « corrélés ») |
| autre graine, même cible | marche_metropolis(fabrique_generator(7), 20000, 2.0) : acc == 0.6281 (1e-12) ET moyenne après burn == 0.0031774382933490043 ET les valeurs != array_equal de la graine 42 ET |moyenne(7)| ≤ 0.1 — le CODE est identique, la TRAJECTOIRE change, la cible reste |

**Indices** :
1. « pas_metropolis(x, delta, rng) : prop = x + delta * (2.0 * rng.random() - 1.0) ; log_ratio = -0.5 * (prop*prop - x*x) ; u = rng.random() ; if log_ratio >= 0.0 or u < math.exp(log_ratio): return (prop, True) — sinon return (x, False) : DEUX tirages DANS CET ORDRE, même si le ratio est ≥ 1. »
2. « marche_metropolis : x = x0 ; vals = np.empty(n) ; acc = 0 ; pour i in range(n) : x, a = pas_metropolis(x, delta, rng) ; acc += a ; vals[i] = x — on enregistre APRÈS décision (valeur répétée si refus). »
3. « rho1(vals) : np.corrcoef(vals[:-1], vals[1:])[0, 1] — la corrélation des VOISINS ; si ρ₁ ≈ 0.96 (δ petit), tes échantillons sont des jumeaux : n d'entre eux ne valent pas n tirages indépendants. »

### Leçon 5 — « Ising 2D : la transition de phase »

**Théorie (~195 mots)** : le modèle d'Ising : des spins s = ±1 sur un réseau L×L, l'énergie E = −Σ s·s_voisin (les voisins CONTENTS s'alignent), l'aimantation |m| = |Σs|/N² — l'ordre collectif. Le balayage Metropolis : pour CHAQUE site (scan row-major, frontières périodiques via indices modulo), ΔE = 2·s·Σvoisins ∈ {−8, −4, 0, +4, +8} — recalculé FRAIS sur la grille COURANTE (un ΔE précalculé une fois par balayage crée un damier antiferromagnétique stable : piège mesuré, E/spin +1.75 à T = 2) ; ΔE ≤ 0 → flip systématique ; ΔE > 0 → flip si u < exp(−ΔE/T), un tirage SEULEMENT dans ce cas. Les facteurs de Boltzmann se PRÉCALCULENT par température : exp(−4/T) et exp(−8/T) (exp(−4/2) = 0.1353352832366127, exp(−8/2) = 0.01831563888873418, exp(−4/3) = 0.26359713811572677, exp(−8/3) = 0.06948345122280154). Le résultat : LA TRANSITION. À graine 42, L = 16, 200 balayages, départ froid (tout +1) : T = 1 → |m| = 1.0 exact, E/spin = −2.0 (gelé dans l'état fondamental) ; T = 2 → |m| = 0.96875, E/spin = −1.875 (ferromagnétique) ; T = 3 → |m| = 0.1171875, E/spin = −0.5625 (paramagnétique) ; T = 4 → |m| = 0.0078125 — l'ordre MEURT entre T = 2 et T = 3, autour de la température critique T_c = 2/ln(1+√2) = 2.269185314213022. La physique dépend de la graine (graine 7 à T = 2 : |m| = 0.9453125 — autre trajectoire, même verdict ferro) mais PAS du verdict (les deux graines donnent |m| > 0.5) ; à 20 balayages seulement : |m| = 0.890625 — l'ordre s'installe VITE sous T_c ; à L = 8 : 0.96875 — les petites tailles restent franches ici.

**Consigne** : implémentez `tc()` — 2/ln(1+√2) — `facteurs_boltzmann(T)` — {4: exp(−4/T), 8: exp(−8/T)} — `voisinage(st, i, j)` — la somme des 4 voisins, indices (i±1)%L, (j±1)%L — `pas_ising(st, T, rng)` — UN balayage row-major complet, ΔE frais, flip si ΔE ≤ 0 sinon u < facteur[ΔE] — `magnetisation(st)` — |Σs|/N² — et `simule_ising(l, T, rng, sweeps)` — départ froid, rend (grille, [mags]).

**Départ** (`ch12_l5_depart.py`) : squelettes des SIX fonctions (docstring : ΔE = 2s·Σ, le facteur précalculé, le départ froid), zone de tests locale (la table ΔE, le voisinage 4×4, les quatre températures, les miroirs graine 7 / 20 sweeps / L=8).

**Grille de validation exacte** (6 tests ; chaque simule_ising n'est exécuté qu'UNE fois, mis en cache dans le harnais)
| Test | Critère |
|---|---|
| T_c et facteurs | `tc()` == 2.269185314213022 à 1e-12 ET facteurs_boltzmann(2.0) == {4: 0.1353352832366127, 8: 0.01831563888873418} à 1e-15 ET facteurs_boltzmann(3.0) == {4: 0.26359713811572677, 8: 0.06948345122280154} ET l'ensemble {2·s·som pour s ∈ (1,−1), som ∈ (−4,−2,0,2,4)} == {−8, −4, 0, 4, 8} — la table ΔE complète |
| voisinage périodique | grille 4×4 de tout +1 avec −1 en (1,1) (harnais) : voisinage(1,1) == 4, voisinage(0,1) == 2, voisinage(0,0) == 4 EXACTEMENT (int) ET ΔE(1,1) = 2·(−1)·4 == −8 (flip accepté) ET ΔE(0,1) = 2·(+1)·2 == +4 (flip à exp(−4/T)) — les indices modulo couvrent les bords |
| T = 1 : gelé | simule_ising(16, 1.0, gen42, 200) : |m| final == 1.0 EXACTEMENT (== au bit) ET moyenne des 100 dernières == 0.9990625 ET E/spin == −2.0 exact — l'état fondamental (le message cite « fondamental ») |
| T = 2 : ferro | |m| final == 0.96875 EXACTEMENT (1e-12) ET moyenne 100 dernières == 0.9021875 ET E/spin == −1.875 ET (2.0 < tc()) == True → verdict « ferromagnétique » |
| T = 3, 4 : para | |m|(3.0) == 0.1171875 ET |m|(4.0) == 0.0078125 ET moyenne(3.0) == 0.17921875 ET E/spin(3.0) == −0.5625 ET (3.0 > tc() and 4.0 > tc()) == True → « paramagnétique » ×2 ET |m|(2.0) > 0.5 > |m|(3.0) — LA TRANSITION entre 2 et 3 (le message cite « transition ») |
| miroirs | simule_ising(16, 2.0, gen7, 200) : |m| == 0.9453125 ET > 0.5 (même verdict, autre graine) ; simule_ising(16, 2.0, gen42, 20) : |m| == 0.890625 ET > 0.5 (l'ordre s'installe vite) ; simule_ising(8, 2.0, gen42, 200) : |m| == 0.96875 — la physique se répète aux tailles et graines voisines |

**Indices** :
1. « tc() : 2.0 / math.log(1.0 + math.sqrt(2.0)) — la température critique d'Onsager ; facteurs_boltzmann(T) : {4: math.exp(-4.0/T), 8: math.exp(-8.0/T)} — PRÉCALCULÉS une fois : on ne rappelle pas exp à chaque site. »
2. « pas_ising(st, T, rng) : boucle i de 0 à L−1 puis j de 0 à L−1 ; s = st[i][j] ; som = st[(i−1)%L][j] + st[(i+1)%L][j] + st[i][(j−1)%L] + st[i][(j+1)%L] — RECALCULÉ à chaque site, sur la grille COURANTE (les flips précédents du balayage comptent) ; dE = 2*s*som ; if dE <= 0: st[i][j] = -s ; elif rng.random() < facteurs[dE]: st[i][j] = -s — UN tirage seulement si dE > 0. »
3. « magnetisation(st) : abs(sum(map(sum, st))) / (l*l) — la VALEUR ABSOLUE : un ferro à +1 et un ferro à −1 sont le même ordre ; simule_ising part de tout +1 (départ froid) et rend (st, mags) avec mags[b] = magnetisation après le balayage b+1. »

### Mini-défi — « Le diagnostic Monte Carlo complet »

**L'histoire** : tout le chapitre tient dans UN appel. `diagnostic(graine=42, n_pi=10000, n_int=10000, n_mcmc=20000, delta=2.0, l_ising=16, n_sweeps=200)` enchaîne les cinq outils sur UN SEUL flux rng (dans cet ordre : π par rejet → intégrale eˣ → importance exacte → Metropolis → Ising à T = 2.0 puis T = 3.0) et rapporte le TOUT en DIX clés — avec la particularité que les valeurs DIFFÈRENT des leçons isolées : le flux a avancé, c'est le même hasard partagé (documenté, voulu). Le harnais recalculera les dix clés avec ses PROPRES recopies des cinq briques (oracle indépendant).

**Consigne** : recopiez `fabrique_generator`, `estime_pi_rejet`, `integrale_mc`, `tirage_g`, `importance_exacte`, `pas_metropolis`, `marche_metropolis`, `tc`, `facteurs_boltzmann`, `simule_ising` (leçons 1-5) ; implémentez `diagnostic(...)` qui rend le dictionnaire de DIX clés :

```python
resultat = {
    "pi_rejet":        …,  # π̂ par rejet sur ce flux (n_pi tirages ×2)
    "erreur_pi":       …,  # |π̂ − π|
    "integrale":       …,  # Î de eˣ (n_int tirages)
    "sigma_integrale": …,  # σ̂ associé (std ddof=1 / √n)
    "importance":      …,  # Î d'importance_exacte (n_int tirages)
    "ecart_importance": …, # |importance − (e−1)|
    "acceptation":     …,  # taux d'acceptation Metropolis (n_mcmc pas, delta)
    "mag_froide":      …,  # |m| final d'Ising à T = 2.0 (l_ising, n_sweeps)
    "mag_chaude":      …,  # |m| final d'Ising à T = 3.0
    "tc":              …,  # tc() — INVARIANT, à toute graine
}
```

**Théorie (~185 mots)** : les dix cases racontent UNE chaîne de tirages partagés. Défaut (graine 42) : pi_rejet = 3.1256 (même consommation que la leçon 1 : le rejet passe EN PREMIER, le flux démarre frais), erreur_pi = 0.015992653589793182 ; integrale = 1.722325370775217 ± sigma_integrale = 0.0049146928956665505 (DIFFÉRENT de la leçon 2 : le flux a déjà mangé 2·n_pi tirages) — |integrale − (e−1)| ≤ 3σ ✓ ; importance = 1.7182818284590449, ecart_importance = 2.220446049250313e-16 — la variance reste ANNULÉE même en chaîne (le poids constant ne dépend pas du flux) ; acceptation = 0.6321 ; mag_froide = 0.859375 (ferro à T = 2), mag_chaude = 0.0546875 (para à T = 3) — le verdict binaire tient : mag_froide > 0.5 et mag_chaude < 0.2 ; tc = 2.269185314213022, INVARIANT à toute graine (c'est une formule, pas un tirage). Les miroirs : graine 7 → pi_rejet 3.1364, acceptation 0.63585, mag_froide 0.9609375, mag_chaude 0.09375, tc IDENTIQUE au bit — le diagnostic change de chiffres mais pas de VERDICTS ; n_pi = 1000 → erreur_pi = 0.061592653589793045 (PLUS GRANDE : moins de tirages) ; n_sweeps = 20 → mag_froide = 0.8671875 (l'ordre s'installe vite sous T_c — la sensibilité au balayage se voit près de T_c, pas à T = 2) ; l_ising = 8 → mag_froide 0.90625 mais mag_chaude 0.53125 — à petite taille les fluctuations finies BROUILLENT le verdict binaire (mag_chaude dépasse 0.2) : la physique de la transition est un phénomène de volume.

**Grille de validation exacte** (8 tests ; ORACLE indépendant : le harnais recalcule les dix valeurs via ses PROPRES recopies des leçons 1-5, mêmes graines)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 10 clés {"pi_rejet", "erreur_pi", "integrale", "sigma_integrale", "importance", "ecart_importance", "acceptation", "mag_froide", "mag_chaude", "tc"}, toutes non None |
| le flux partagé | d == oracle du harnais (10/10 valeurs égales à 1e-12, construites avec les recopies indépendantes des cinq briques) — le diagnostic CHAÎNE les outils dans l'ordre π → intégrale → importance → MCMC → Ising 2.0 puis 3.0 |
| les estimateurs | d["pi_rejet"] == 3.1256 (1e-12) ET d["erreur_pi"] == 0.015992653589793182 ET d["integrale"] == 1.722325370775217 ET d["sigma_integrale"] == 0.0049146928956665505 ET |d["integrale"] − (e−1)| ≤ 3·d["sigma_integrale"] == True |
| la variance annulée en chaîne | d["importance"] == 1.7182818284590449 (1e-12) ET d["ecart_importance"] ≤ 1e-12 (mesuré 2.220446049250313e-16) — le poids constant ne dépend PAS du flux |
| l'acceptation et T_c | d["acceptation"] == 0.6321 (1e-12) ET 0.5 < d["acceptation"] < 0.75 == True ET d["tc"] == 2.269185314213022 à 1e-12 |
| la transition | d["mag_froide"] == 0.859375 (1e-12) ET d["mag_froide"] > 0.5 == True ET d["mag_chaude"] == 0.0546875 ET d["mag_chaude"] < 0.2 == True ET d["mag_froide"] > d["mag_chaude"] — ferro puis para |
| miroir graine 7 | diagnostic(graine=7) : pi_rejet == 3.1364 ET acceptation == 0.63585 ET mag_froide == 0.9609375 ET mag_chaude == 0.09375 (1e-12 chacun) ET mag_froide > 0.5 ET tc == d["tc"] AU BIT (invariant) ET pi_rejet != d["pi_rejet"] |
| miroirs paramètres | diagnostic(n_pi=1000) : erreur_pi == 0.061592653589793045 ET > d["erreur_pi"] ; diagnostic(n_sweeps=20) : mag_froide == 0.8671875 ET > 0.5 (l'ordre s'installe vite) ; diagnostic(l_ising=8) : mag_froide == 0.90625 ET mag_chaude == 0.53125 ET mag_chaude > 0.2 (les fluctuations finies brouillent le verdict : documenté) |

**Console de succès** : « Chapitre 12 validé 🎉 — le diagnostic Monte Carlo est complet : π̂ = 3.1256 à ±0.016 théorique, Î(eˣ) = 1.722325370775217 dans sa barre 3σ, l'importance annule la variance (écart 2.22e-16), la chaîne Metropolis accepte 63.21 %, et le réseau d'Ising tranche : |m| = 0.859375 à T = 2 (ferro) contre 0.0546875 à T = 3 (para) — la transition vit entre les deux, T_c = 2.269185314213022, et ne dépend d'aucune graine. Prochaine étape : le Ch. 13 — Haute Performance. »

**Console d'échec (défi)** : « sans graine figée, le même appel rend un résultat différent à chaque exécution : l'estimateur doit tirer du rng PASÉ (np.random.default_rng(graine)), jamais du flux legacy global — le message porte le mot REPRODUCTIBLE. » ; « sans facteur de Boltzmann (flip à p = 0.5 pour tout site), l'aimantation s'effondre à ~0.04 aussi bien à T = 2 qu'à T = 3 : la transition DISPARAÎT — c'est exp(−ΔE/T) qui relie la physique à la température — le message porte le mot MAGNETISATION. »

**Indices** :
1. « diagnostic(...) : r = np.random.default_rng(graine) puis CET ORDRE : pi = estime_pi_rejet(r, n_pi) ; integrale, sigma = integrale_mc(np.exp, r, n_int) ; imp, _ = importance_exacte(r, n_int) ; _, acc = marche_metropolis(r, n_mcmc, delta) ; _, mf = simule_ising(l_ising, 2.0, r, n_sweeps) ; _, mc = simule_ising(l_ising, 3.0, r, n_sweeps) — le flux est CONSOMMÉ dans cet ordre : toute permutation change les ancres. »
2. « erreur_pi = abs(pi - math.pi) ; ecart_importance = abs(imp - (math.e - 1.0)) ; mag_froide = mf[-1], mag_chaude = mc[-1] — les DERNIÈRES valeurs de la trace. »
3. « tc est calculé, pas tiré : d["tc"] == tc() identique au bit à graine 42 comme à graine 7 — l'invariance du défi. »

## 3. Labo « Monte Carlo en direct » (`labo_type: "montecarlo"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-11 : jamais le code de l'apprenant). Worker inchangé (aucune branche Python nouvelle). **DEUX modes** togglables par boutons, PERSISTÉS : `etat.labo12 = { mode: "ising", T: 2.0, vitesse: 6 }`. Le hasard du labo : PRNG maison **mulberry32** (bryc canonique : `a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296;`) — graines FIGÉES 42 (Ising) et 43 (Intégration), re-seedées au « Repartir » ; arithmétique entière 32 bits (`Math.imul`, `>>> 0`) → miroir Python bit-exact PROUVÉ (le pont).

**Mode Ising (animé, rAF)** : grille 64×48 = 3 072 spins (typée Int8Array 1/-1), départ FROID (tout +1), frontières périodiques, scan row-major, ΔE = 2·s·Σvoisins recalculé FRAIS à chaque site, UN tirage mulberry32 par site par balayage SYSTÉMATIQUE (même si ΔE ≤ 0 — contrat distinct du noyau leçon, qui ne tire que si ΔE > 0 ; documenté aux deux endroits) : `if (dE <= 0 || u < facteur[dE]) flip`. Facteurs de Boltzmann PRÉCALCULÉS par T (2 appels Math.exp par changement de T : exp(−4/T), exp(−8/T)) — PAS de Math.exp par site. À chaque frame : `vitesse` balayages (1..30), mise à jour de la trace |m| (tampon circulaire 480 balayages), verdict T < T_c → « ferromagnétique » sinon « paramagnétique ». Curseur T ∈ [0.5, 5.0] pas 0.05 (91 valeurs, T = k/20, échelle 0.01-precision), curseur vitesse ∈ [1, 30], bouton « Repartir (froid) ». Grille NON persistée (au rechargement : froid + seed 42).

**Rendu Ising (canvas 640×430)** : grille 64×48 à cellule 6 px = 384×288 px à (128, 12) — spin +1 : carré clair (accent), spin −1 : carré sombre (fond) ; à droite (x = 528..632) : T affiché, |m| courant, E/spin, verdict ferro/para ; bande du bas (y = 316..414) : trace |m| en polyligne (tampon 480, échelle [0, 1], grille 0.25/0.5/0.75/1.0), repère T_c vertical sur le curseur.

**Mode Intégration (événementiel, PAS de rAF)** : π par rejet sur [−1, 1)², flux mulberry32 graine 43 ; boutons « +1 000 » / « +10 000 » / « Repartir » ; CAP 200 000 points (chunk PARTIEL au cap : min(chunk, cap − n), no-op à n == cap) ; à chaque clic : tirage du chunk (x = 2u−1, y = 2u−1, dedans si x²+y² ≤ 1), cumul n et dedans, π̂ = 4·dedans/n, σ_th = √(π(4−π)/n), bande ±3σ affichée. Rendu : le quart/cercle complet du carré [−1, 1)² centré (r = 150 px à (200, 200)), les 4 000 DERNIERS points en pastilles 2 px (dedans : accent, dehors : neutre), à droite : n, dedans, π̂ (6 décimales), |π̂ − π|, σ_th, l'intervalle [π̂ − 3σ, π̂ + 3σ] et la mention « π = 3.141592653589793 dans la bande » si applicable.

**Contrôles (inspecteur — `#inspecteur-12`)** : boutons « Ising » / « Intégration » (bascule `etat.labo12.mode` + redessin), curseurs T et vitesse (mode Ising), boutons +1000/+10000/Repartir (mode Intégration), note `.labo-note` « Le hasard est SEMÉ : mulberry32 graine 42 (Ising) et 43 (Intégration) — Repartir re-seed et relance exactement la même physique ».

**Noyau unique (JS, référence — original, conventions des leçons)** : `mulberry32(graine)` (ci-dessus) ; `fabriqueFacteursLab12(T)` = { 4: Math.exp(−4/T), 8: Math.exp(−8/T) } ; `pasIsingLab12(grille, facteurs, rng)` = un balayage row-major complet (64 colonnes × 48 lignes, ΔE frais, u = rng() systématique) ; `magnetisationLab12(grille)` = |Σs|/3072 ; `energieSpinLab12(grille)` = −Σs·Σvoisins/(2·3072) ; `chunkIntegraleLab12(rng, m)` = tirage de m points, rend le compte dedans ; `tcLab12()` = 2/Math.log(1 + Math.sqrt(2)) = 2.269185314213022. AUCUNE autre transcendante dans le noyau (Math.exp UNIQUEMENT dans fabriqueFacteursLab12 ; Math.log et Math.sqrt de tcLab12 — Math.log est exactement arrondi glibc↔V8, vérifié au pont).

⚠️ Cas extrêmes couverts : T = 0.5 (gel : |m| → 1, trace plate), T = 5.0 (melt : |m| → ~0), vitesse 30 (30 balayages/frame — l'ordre à T = 2 s'installe en ~2 s), cap atteint (les boutons deviennent no-op, message « cap 200 000 atteint »), Repartir pendant l'animation (grille froid + re-seed immédiat), bascule de mode (l'animation Ising se SUSPEND, l'état de chaque mode est conservé en mémoire de session — pas persisté hors labo12).

**Ancres du noyau mesurées (miroir Python, scénarios figés)** : mulberry32(42) : 8 premières = (0.6011037519201636, 0.44829055899754167, 0.8524657934904099, 0.6697340414393693, 0.17481389874592423, 0.5265925421845168, 0.2732279943302274, 0.6247446539346129), djb2 des 10 000 entiers k = int(u·2³²) = 212815113 (identiques bit-à-bit sous node — PROUVÉ) ; mulberry32(43) : (0.9998110907617956, 0.2764023437630385, 0.5294158514589071, 0.05911232368089259, …) ; Intégration (scénario [1×1000, 20×10000, no-ops]) : dedans 770 → π̂ 3.08 (n=1000), 8657 → 3.148 (n=11000), 149989 → 3.1411308900523562 (n=191000), 157086 → 3.14172 (n=200000, cap) ; Ising 64×48, 100 balayages, graine 42 : T = 2.0 → |m| = 0.8977864583333334, plus = 2915, E/spin = −1.73828125, djb2 de grille = 766066408, trace [0] = 0.958984375 [9] = 0.9075520833333334 [99] = 0.8977864583333334 ; T = 3.0 → |m| = 0.0013020833333333333, plus = 1534, E/spin = −0.8580729166666666, djb2 = 1249657059, trace [0] = 0.6953125 [1] = 0.4264322916666667 [9] = 0.11263020833333333 [50] = 0.022786458333333332 ; 1 balayage T = 2 : |m| = 0.958984375, djb2 = 1407773862.

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 12, titre: "Méthodes de Monte Carlo et systèmes à plusieurs corps", json: "../content/lecons_ch12.json", labo: "montecarlo" }`.
- SOURCES : ajout de `r.wiki-montecarlo`, `r.wiki-pseudo-alea`, `r.wiki-grands-nombres`, `r.wiki-ech-pref`, `r.wiki-markov`, `r.wiki-metropolis`, `r.wiki-ising`, `r.wiki-transition`, `r.krauth` (`r.compphysics`, `r.scilectures` déjà définis).
- État : `etat.labo12 = { mode: "ising", T: 2.0, vitesse: 6 }` (défaut dans `chargerEtat`) ; grille NON persistée.
- `majModesLabo()` à 12 voix : un seul `#inspecteur-N` visible ; message de déblocage « dès la leçon 5 ».
- `dessiner()` : dispatch `montecarlo` → `dessinerLab12()` ; boucle rAF CONDITIONNELLE au mode Ising (lancée à l'entrée dans le labo/mode, suspendue en mode Intégration et hors labo) — le mode Intégration reste ÉVÉNEMENTIEL.
- `initLabo12()` : greffe des boutons mode/T/vitesse/+1k/+10k/Repartir, création des deux flux mulberry32, restauration depuis `etat.labo12`.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-12` après `#inspecteur-11` (2 boutons de mode `data-mode="ising|integ"`, curseurs `lab12-t` (0.5..5.0, pas 0.05) et `lab12-vitesse` (1..30), boutons `btn-lab12-plus1k`, `btn-lab12-plus10k`, `btn-lab12-repartir`, note `.labo-note`) ; pied de page « Étape 15 : 12 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-12` (marge/label/boutons/curseurs ; styles `.lab12-boutons`).

## 5. Critères d'acceptation Étape 15 (code)

1. Le chapitre 12 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 11.
2. Les 5 leçons jouables : départs, sandbox, ancres DÉTERMINISTES à graine figée devant NumPy réel (leçon 1 : même graine → même suite au bit, uniformes dans [0, 1) et moyenne dans 3σ, π̂ 3.1256 exact à n = 1e4, convergence 3.12/3.08/3.14178, dés freq(7) = 0.16884 dans 3σ binomiale, reproductibilité 3.1464 == 3.1464 vs graine 7 → 3.1248 ; leçon 2 : Î eˣ 1.7132106910860385 ± 0.004907875442449364 dans 3σ, σ_th 0.4919711449391777, π 3.148254239582745, trapèzes 1.7182961474504177 gagnant en 1D, loi 1/√n ratio 10.0, dimension 100 σ̂_d 0.0004899431095507914 ; leçon 3 : tirage_g déterministe, variance ANNULÉE σ̂ ≤ 1e-15, duel des g avec triangulaire PIRE, biais sans poids 1.854195007637917 vs (e+1)/2 = 1.8591409142295225, π importance 3.141592653589794 ; leçon 4 : DEUX tirages par pas vals[0] == vals[1], acceptations 0.9012/0.63275/0.3217, burn-in 1.1717533242319995 → 0.018738114215771134, σ 1.0059152570110854, ρ₁ 0.9641467485659413/0.6982447004376097/0.5784970985144663, graine 7 ; leçon 5 : T_c 2.269185314213022, facteurs précalculés, table ΔE, voisinage périodique, |m| = 1.0/0.96875/0.1171875/0.0078125 à T = 1/2/3/4 avec E/spin −2.0/−1.875/−0.5625/−0.515625, miroirs graine 7 (0.9453125) / 20 sweeps (0.890625) / L=8 (0.96875)), messages pédagogiques conditionnels (REPRODUCTIBLE raté par la divergence du flux legacy, POIDS raté par le biais (e+1)/2, BURN-IN raté par la moyenne des 100 premiers, CORRÉLÉS raté par ρ₁, FONDAMENTAL/TRANSITION ratés par les verdicts |m|, MAGNETISATION raté par l'effondrement sans Boltzmann).
3. Laboratoire « Monte Carlo en direct » : deux modes togglables persistés (ising animé rAF : grille 64×48 Int8Array, scan row-major, ΔE frais, facteurs précalculés par T, UN tirage mulberry32 par site par balayage, trace |m| 480, verdict T vs T_c, curseurs T = k/20 et vitesse, Repartir (froid) + re-seed ; intégration événementiel : +1k/+10k, cap 200 000, chunk partiel, π̂/σ_th/bande ±3σ, points dedans/dehors) ; les labos Ch. 1-11 restent intacts et récupérables.
4. `python3 tools/selftest_ch12.py` : 38/38 tests verts avec les références + 2 contrôles négatifs probants (« REPRODUCTIBLE » sur la LEÇON 1 — un estimateur branché sur le flux legacy global `np.random.uniform` : deux appels divergent, la comparaison au bit saute — le message d'échec porte le mot « REPRODUCTIBLE » ; « MAGNETISATION » sur la LEÇON 5 — un pas_ising qui accepte TOUT flip à p = 0.5 sans facteur de Boltzmann : |m| = 0.0390625 identique à T = 2 et T = 3, le verdict ferro saute — le message porte le mot « MAGNETISATION »).
5. Pont Python↔JS du labo (`tools/pont_labo12.py`, exit 0) : mulberry32 extrait verbatim de app.js et PROUVÉ bit-exact (10 000 valeurs, djb2 212815113) ; mode Intégration bit-exact (aucune transcendante : π̂ 3.08 / 3.148 / 3.1411308900523562 / 3.14172 aux n du scénario) ; Ising bit-exact aux températures d'ancrage T = 2.0 et T = 3.0 (facteurs coïncidant glibc↔V8 : |m|, plus, E/spin, djb2 de grille identiques au bit) ; recensement des 182 facteurs du curseur avec résidu ≤ 1 ulp documenté (~25 écarts).
6. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 12 (les 9 nouveaux ids HTTP 200 au 2026-11-11, titres identiques).
7. Tout le hasard du chapitre est REPRODUCTIBLE : leçons PCG64 graines 42/7, labo mulberry32 graines 42/43 — AUCUN tirage non semé (grep `np.random.*` legacy = 0 occurrence hors les codes fautifs des contrôles, où il est le FAUTIF affiché).
8. Total du prototype après Étape 15 : **446 tests unitaires** (408 + 38 du Ch. 12) + **23 contrôles négatifs probants** (21 + 2).
