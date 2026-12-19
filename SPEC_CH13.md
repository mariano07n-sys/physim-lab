# SPEC_CH13.md — Spécification fonctionnelle et pédagogique : Chapitre 13 « Haute Performance »

> **Statut** : spécification Étape 16 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH07.md` (réemploi du harnais `_chk`/`_msg`, ancres à la leçon n = 1 + oracles), `SPEC_CH10.md` §3 (labo animé rAF), `SPEC_CH11.md` (labo événementiel, noyau JS hors du code de l'apprenant), `SPEC_CH12.md` §3-4 (labo animé + noyau JS extrait verbatim au pont). Ce fichier décrit le **delta** du Chapitre 13 — retour à la règle des chapitres 3-11 : **AUCUNE graine** — tout est DÉTERMINISTE, et l'honnêteté des mesures est EXPLICITE : les temps mesurés (`perf_counter`, `performance.now()`) sont JAMAIS ancrés (structure seule : compteur d'appels, longueurs, types, positivité), seuls les COMPTEURS d'opérations, les ncalls du profil, les conversions arithmétiques (FPS = 1000/ms) et les RÉSULTATS des calculs le sont. Toutes les ancres ci-dessous ont été **calculées avant rédaction** par DEUX vérificateurs autonomes (`/tmp/opencode/verify_ch13.py` leçons + défi + noyau Python, `verify_ch13b.py` miroir des trois moteurs du labo) et archivées dans `ancres_ch13.txt` / `ancres_ch13b.txt`.

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Numéro / titre | Ch. 13 — Haute Performance |
| Fichier contenu | `content/lecons_ch13.json` |
| Leçons | 5 (l1..l5) + 1 mini-défi |
| Tests | **38** (6/leçon × 5 + 8/défi) |
| Contrôles négatifs | **2** probants (« PRÉCHAUFFAGE » leçon 1, « CONTRAT » leçon 5) |
| Labo | « Performance en direct » (`labo_type: "performance"`, JS pur, UN mode animé rAF, TROIS moteurs togglables) |
| Déblocage | débloqué par le mini-défi du Ch. 12 ; son propre défi débloque le Ch. 14 |
| `progression_total` | 6 ; `temps_execution_max_s` : 4 |
| Suivant | Ch. 14 « Simulation quantique à grande échelle » (mission ligne 70) |

## 2. Leçons

### Leçon 1 — « Mesurer avant d'optimiser »

**Théorie (~195 mots)** : on n'optimise pas ce qu'on n'a pas MESURÉ — et on ne mesure pas n'importe comment. `time.perf_counter()` est l'horloge de référence : monotone (elle ne recule jamais) et à haute résolution ; on encadre l'appel par deux lectures et la différence est la durée en SECONDES. Le rituel honnête a trois règles. UN : le PRÉCHAUFFAGE — un premier appel jetable avant les mesures (imports, caches, interprétation : la première exécution coûte plus cher que les suivantes, on ne la compte pas). DEUX : plusieurs mesures et la MÉDIANE — le minimum peut être un coup de chance, la moyenne avale les pic d'interférence ; la médiane est l'élément du milieu du TRI ASCENDANT (supérieure si longueur paire : `sorted(xs)[len(xs)//2]`). TROIS : la conversion honnête — FPS = 1000/ms, une division ARITHMÉTIQUE exacte... qui ne tombe pas rond : 1000/60 = 16.666666666666668 ms de budget, et l'inverse rend 59.99999999999999, PAS 60.0 — le « 60 FPS » est un budget flottant, le traiter comme un entier crée des verdicts faux. Témoin du chapitre : `travail_fixe()` (une somme de 4000 termes) rend 3999000.0 — le RÉSULTAT est ancré, le TEMPS ne l'est jamais : la structure (nombre d'appels, longueur, positivité) est le contrat, la seconde est l'opinion de la machine.

**Consigne** : implémentez `fps_de(ms)` — 1000.0/ms — `mediane(xs)` — sorted(xs)[len(xs)//2] — et `chrono_complet(f, reps=3)` — UN appel de préchauffage NON compté, puis `reps` mesures à perf_counter, rend le dict {"mesures", "min", "mediane", "fps"} (min = min des mesures, mediane = médiane supérieure, fps = fps_de de la médiane).

**Départ** (`ch13_l1_depart.py`) : squelettes des TROIS fonctions (docstring : l'appel jetable, la médiane du tri, la division 1000/ms), le témoin `travail_fixe()` FOURNI, zone de tests locale (compteur d'appels sur une fonction compteuse, positivité, conversions fps_de, les quatre médianes, le dict sur travail_fixe).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| le préchauffage compté | `f` = fonction à COMPTEUR d'appels : `chrono_complet(f, 4)` → compteur == 5 == reps+1 ET len(d["mesures"]) == 4 — UN appel jetable AVANT les mesures, non compté (le message cite « préchauffage ») |
| mesures positives | type(d["mesures"]) is list ET toutes les mesures sont des flottants STRICTEMENT positifs (v > 0.0) — même une fonction rapide coûte quelques microsecondes |
| clés et cohérence | set(d) == {"mesures", "min", "mediane", "fps"} ET d["min"] == min(d["mesures"]) ET d["mediane"] == mediane(d["mesures"]) ET d["fps"] == fps_de(d["mediane"]) (== EXACT à chaque fois) — le dict est auto-cohérent |
| les conversions FPS | fps_de(20.0) == 50.0 EXACT ET fps_de(50.0) == 20.0 ET fps_de(200.0) == 5.0 ET fps_de(1000.0/60.0) == 59.99999999999999 (1e-12) ET fps_de(1000.0/60.0) != 60.0 ET fps_de(16.666666666666668) == 59.99999999999999 — le budget « 60 FPS » vaut 59.999… (PIÈGE, le message cite « budget ») |
| la médiane supérieure | mediane([3.0, 1.0, 2.0]) == 2.0 ET mediane([4.0, 1.0, 3.0, 2.0]) == 3.0 ET mediane([5.0, 5.0, 1.0, 1.0, 9.0]) == 5.0 ET mediane([2.5]) == 2.5 — l'élément du milieu du TRI (supérieure si longueur paire) |
| structure sur le témoin | travail_fixe() == 3999000.0 EXACT ET d = chrono_complet(travail_fixe, 5) : len(d["mesures"]) == 5, toutes > 0.0 ET d["min"] <= d["mediane"] <= max(d["mesures"]) — les TEMPS restent libres (jamais ancrés), la STRUCTURE est le contrat (le message cite « jamais ancrés ») |

**Indices** :
1. « chrono_complet(f, reps) : f() une première fois SANS rien mesurer (préchauffage) ; puis mesures = [] ; for _ in range(reps) : t0 = time.perf_counter() ; f() ; mesures.append(time.perf_counter() - t0) — le compteur d'appels doit afficher reps+1. »
2. « mediane(xs) : t = sorted(xs) ; return t[len(t)//2] — pour une longueur PAIRE c'est l'élément SUPÉRIEUR (4.0, 1.0, 3.0, 2.0 → 3.0) : fixez la convention, elle est ancrée. »
3. « fps_de(ms) : return 1000.0 / ms — ne RONDISSEZ pas : 1000.0/60.0 = 16.666666666666668 et l'inverse rend 59.99999999999999 ; le « 60 FPS » est un budget flottant, le verdict du labo en tient compte. »

### Leçon 2 — « Complexité : compter les opérations »

**Théorie (~195 mots)** : le coût d'un algorithme se compte en OPÉRATIONS, pas en secondes — les secondes dépendent de la machine, les comptes non. Le noyau N-corps du chapitre (lattice de n corps, chaque corps attiré par les autres) coûte une évaluation de force PAR PAIRE : n·(n−1)/2 paires uniques — 100 → 4950, 200 → 19900, 1000 → 499500. Le moteur naïf du labo évalue CHAQUE paire DEUX fois ((i, j) puis (j, i)) : n·(n−1) évaluations, 9900 à n = 100, ratio 2.0 EXACT. La signature expérimentale du grand O : le FACTEUR DE CROISSANCE f(2n)/f(n) — ×2 sur un doublement = linéaire O(N), ×4 = quadratique O(N²) : paires(2000)/paires(1000) = 4.002002002002002 (le terme −n devient négligeable mais laisse une trace mesurable). L'autre axe est l'ESPACE : cinq tableaux de n flottants (x, y, vx, vy, m) à 8 octets chacun — poids_octets(n) = n·8, 8000 octets à n = 1000, EXACTEMENT np.zeros(1000).nbytes : l'espace est LINÉAIRE (ratio 100.0 entre 1e5 et 1e3 points). Et le lattice de départ tient dans un carré de k·k cases avec k = ceil(√n) : 10, 15, 40 cases de côté à n = 100, 200, 1600 — à N = 1600 le labo affiche paires(1600) = 1 279 200 : LE MUR que le curseur fait vivre.

**Consigne** : implémentez `paires(n)` — n·(n−1)//2 — `paires_directes(n)` — n·(n−1) — `facteur_croissance(compte, n)` — compte(2·n)/compte(n) en flottant — et `poids_octets(n)` — n·8.

**Départ** (`ch13_l2_depart.py`) : squelettes des QUATRE fonctions (docstring : la division entière //, le double comptage du naïf, le facteur f(2n)/f(n), les cinq tableaux × 8 octets), zone de tests locale (les quatre paires, le ratio 2.0, les trois facteurs, le poids et nbytes, le lattice des trois n).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| les paires exactes | paires(10) == 45 ET paires(100) == 4950 ET paires(200) == 19900 ET paires(1000) == 499500 (int, division ENTIERE //) — le mur O(N²) en chiffres |
| le double comptage | paires_directes(100) == 9900 ET paires_directes(10)/paires(10) == 2.0 EXACT ET paires_directes(1000)/paires(1000) == 2.0 EXACT — le moteur naïf évalue CHAQUE paire deux fois (i, j) puis (j, i) (le message cite « naïf ») |
| le facteur linéaire | facteur_croissance(lambda n: n, 1000) == 2.0 EXACT — taille ×2 → coût ×2 : O(N) (le message cite « linéaire ») |
| le facteur quadratique | facteur_croissance(lambda n: n*n, 1000) == 4.0 EXACT ET facteur_croissance(paires, 1000) == 4.002002002002002 (1e-12) — ×4 sur un doublement = O(N²) : la signature (le message cite « quadratique ») |
| l'espace linéaire | poids_octets(1000) == 8000 EXACT (int) ET poids_octets(1000) == int(np.zeros(1000).nbytes) ET np.dtype(np.float64).itemsize == 8 ET np.zeros(100000).nbytes / np.zeros(1000).nbytes == 100.0 — l'espace croît LINÉAIREMENT (le message cite « espace ») |
| le lattice du labo | int(math.ceil(math.sqrt(100))) == 10 ET == 15 à n = 200 ET == 40 à n = 1600 ET k·k >= n pour les trois ET paires(1600) == 1279200 — l'état tient dans k·k cases ; à N = 1600, 1 279 200 paires : LE MUR que le curseur du labo fait vivre (le message cite « mur ») |

**Indices** :
1. « paires(n) : return n * (n - 1) // 2 — la division EST entière (//) : 4950 est un int, pas un float ; le labo affiche ce nombre à côté du curseur N. »
2. « facteur_croissance(compte, n) : return compte(2 * n) / compte(n) — division FLOTTANTE (/) cette fois : le facteur est un ratio ; paires(2000)/paires(1000) = 4.002002002002002, pas 4.0 pile — le −n laisse une trace. »
3. « poids_octets(n) : return n * 8 — cinq tableaux float64 (x, y, vx, vy, m) de n cases à 8 octets : np.zeros(1000).nbytes confirme 8000 — l'espace est linéaire, le temps ne l'est pas. »

### Leçon 3 — « Le profilage »

**Théorie (~195 mots)** : où le temps passe-t-il VRAIMENT ? On ne devine pas — on PROFILE. Le bac-à-sable contient un vrai profileur : `cProfile.Profile()` + `enable()`/`disable()` + `pstats.Stats` (sonde exécutée AVANT rédaction : un témoin à 12 appels internes rapporte ncalls = 12 exactement). Le profil compte, PAR FONCTION, les appels (cc, nc) et le temps (tottime, cumtime) — et la partie DÉTERMINISTE est le COMPTEUR : `ncalls_de(stats, nom)` somme les nc de TOUTES les entrées portant CE NOM de fonction (agnostique du fichier : `<exec>` dans le sandbox, `<string>` ailleurs). Témoins du chapitre : une boucle qui appelle inter() 12 fois → inter = 12, boucle = 1 ; un arbre externe → milieu (×3) → inter (×2) → inter = 6, milieu = 3, externe = 1 — l'arbre d'appels se lit du plus profond au plus haut, et une fonction appelée depuis DEUX endroits additionne ses compteurs (3 + 4 = 7). Les temps, eux, sont BRUITÉS : ils changent d'une machine à l'autre, d'une exécution à l'autre — on ne les ancre JAMAIS (la structure du tuple (cc, nc, tt, ct, cb) est le contrat : tt >= 0, ct >= 0). La règle du chapitre : le profil DÉSIGNE le coupable (la fonction la plus appelée), l'optimisation vise LUI, et on re-vérifie le résultat.

**Consigne** : implémentez `profil(f)` — cProfile.Profile(), enable(), f(), disable(), rend pstats.Stats — et `ncalls_de(stats, nom)` — la SOMME des nc des entrées dont le nom de fonction == nom.

**Départ** (`ch13_l3_depart.py`) : squelettes des DEUX fonctions (docstring : l'agression par le nom, la somme des nc), les témoins `inter`, `boucle`, `milieu`, `externe` FOURNIS (la zone de tests les profile), note honnête : les temps tottime/cumtime sont bruités — on ne teste QUE les compteurs.

**Grille de validation exacte** (6 tests ; les témoins du harnais sont ses PROPRES définitions, identiques au départ)
| Test | Critère |
|---|---|
| le témoin simple | st = profil(boucle) (boucle → inter ×12) : ncalls_de(st, "inter") == 12 ET ncalls_de(st, "boucle") == 1 — le COMPTE est exact, quel que soit le filename du code |
| l'arbre d'appels | st = profil(externe) (externe → milieu ×3, milieu → inter ×2) : inter == 6 ET milieu == 3 ET externe == 1 — l'arbre se lit du plus profond au plus haut (le message cite « arbre ») |
| la recherche par nom | ncalls_de(profil(lambda: None), "absente") == 0 ET isinstance(profil(lambda: None), pstats.Stats) == True — ncalls_de cherche PAR NOM de fonction, agnostique du filename (le message cite « nom ») |
| la somme des doublons | a → inter ×3, b → inter ×4, enveloppe → a puis b : ncalls_de(st, "inter") == 7 == 3+4 — une fonction appelée de DEUX endroits additionne (le message cite « somme ») |
| le profileur est réel | import cProfile et import pstats == True ET profil(lambda: None) est bien un pstats.Stats ET getattr(st, "total_calls", 0) >= 1 — le bac-à-sable profile VRAIMENT (sonde documentée : témoin 12 appels → ncalls 12) |
| le compteur prime | st = profil(boucle) : pour CHAQUE entrée (fichier, ligne, nom), (cc, nc, tt, ct, cb) : tt >= 0.0 ET ct >= 0.0 ET nc >= 1 ET ncalls_de(st, "inter") == 12 re-vérifié — les secondes sont l'opinion de la machine, le COMPTEUR se recopie (le message cite « compteur ») |

**Indices** :
1. « profil(f) : pr = cProfile.Profile() ; pr.enable() ; f() ; pr.disable() ; return pstats.Stats(pr) — le pstats.Stats habille le profileur : c'est LUI qu'on interroge. »
2. « ncalls_de(stats, nom) : total = 0 ; for (fichier, ligne, fn), (cc, nc, tt, ct, cb) in stats.stats.items() : if fn == nom : total += nc ; return total — le NOM de la fonction (3e élément de la clé), PAS le fichier : <exec> ici, <string> ailleurs. »
3. « NE TESTEZ JAMAIS une valeur de tottime ou cumtime : elles changent à chaque machine — la partie honnête du profil est le COMPTEUR nc ; les temps servent à TRIER les suspects, pas à ancrer. »

### Leçon 4 — « La loi d'Amdahl et la spécialisation »

**Théorie (~195 mots)** : avant de promettre un gain, CALCULEZ-LE. La loi d'Amdahl : si la fraction p du temps est parallélisable avec un facteur s, le speedup total est S = 1/((1−p) + p/s) — ×100 sur 95 % du code ne donne que 16.806722689075617, et le PLAFOND 1/(1−p) vaut... 19.999999999999982, PAS 20.0 : le 1−0.95 flottant vaut 0.050000000000000044 et laisse sa trace (le plafond est un mur flottant, le traiter comme un entier menteur = verdicts faux). amdahl(0.0, 4) = 1.0 EXACT : rien à paralléliser, aucun gain. La deuxième moitié de la leçon touche la MÉCANIQUE du JIT (compilation à la volée, type Numba — NON exécutable dans le bac-à-sable WebAssembly, documenté) : un compilateur JIT SPÉCIALISE les fonctions chaudes sur les types réellement observés, ce qui SUPPRIME le dispatch. En version à la main : `integrale_generic(f, n)` appelle f à CHAQUE itération (n appels de dispatch), `integrale_specialisee(n)` code x·x EN LIGNE (ZÉRO appel) — les deux rendent 0.33333333250000036, IDENTIQUE AU BIT (array_equal), et le profil tranche : ncalls de f_carre = 10000 sous le générique contre 0 sous la spécialisée. Même résultat, n appels de dispatch contre zéro : c'est ÇA, la spécialisation.

**Consigne** : implémentez `amdahl(p, s)` — 1.0/((1.0−p) + p/s) — `plafond_amdahl(p)` — 1.0/(1.0−p) — et `integrale_specialisee(n)` — x² CODÉ EN LIGNE (aucun appel de fonction) sur [0, 1] au point milieu. `integrale_generic(f, n)`, `f_carre`, `profil` et `ncalls_de` sont FOURNIS (recopiés des leçons 1-3).

**Départ** (`ch13_l4_depart.py`) : recopies fournies de `profil`/`ncalls_de` (leçon 3), `integrale_generic(f, n)` et `f_carre(x)` ; squelettes des TROIS fonctions (docstring : la formule d'Amdahl, le plafond PIÈGE du 1−p flottant, le x² en ligne), zone de tests locale (les six amdahl, les quatre plafonds, la comparaison générique/spécialisée, les deux profils de dispatch).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| le gain canonique | amdahl(0.95, 100) == 16.806722689075617 (1e-12) ET amdahl(0.95, 10) == 6.896551724137929 — ×100 sur 95 % du code ne donne que ~16.8 |
| les bornes | amdahl(0.0, 4) == 1.0 EXACT (== au bit) ET amdahl(0.8, 2) == 1.6666666666666667 ET amdahl(0.5, 10) == 1.8181818181818181 ET amdahl(0.99, 1000) == 90.9918107370336 — rien à partager = aucun gain (le message cite « gain ») |
| le plafond PIÈGE | plafond_amdahl(0.95) == 19.999999999999982 (1e-9) ET plafond_amdahl(0.95) != 20.0 ET (1.0 - 0.95) == 0.050000000000000044 ET plafond_amdahl(0.5) == 2.0 EXACT ET plafond_amdahl(0.99) == 99.99999999999991 ET plafond_amdahl(0.0) == 1.0 — le plafond est un MUR flottant (le message cite « plafond ») |
| sous le plafond | amdahl(0.95, s) < plafond_amdahl(0.95) pour s ∈ {2, 10, 100, 1000} ET amdahl(0.95, 1000) > amdahl(0.95, 100) > amdahl(0.95, 10) — le gain grimpe mais ne touche JAMAIS le plafond |
| la spécialisation identique | integrale_generic(f_carre, 10000) == integrale_specialisee(10000) (== au bit) ET == 0.33333333250000036 (1e-12) ET np.array_equal([ig], [isv]) == True — même résultat AU BIT, aucune dégradation (le message cite « bit ») |
| le profil du dispatch | stg = profil(lambda: integrale_generic(f_carre, 10000)) → ncalls_de(stg, "f_carre") == 10000 ; sts = profil(lambda: integrale_specialisee(10000)) → ncalls_de(sts, "f_carre") == 0 — n appels de dispatch contre ZÉRO : la mécanique du JIT (le message cite « dispatch ») |

**Indices** :
1. « amdahl(p, s) : return 1.0 / ((1.0 - p) + p / s) — respectez l'ORDRE : (1.0 − p) d'abord, p/s ensuite, SOMME au dénominateur ; amdahl(0.0, 4) = 1.0 pile (rien à paralléliser). »
2. « plafond_amdahl(p) : return 1.0 / (1.0 - p) — NE RONDISSEZ pas : 1.0 − 0.95 = 0.050000000000000044 en flottant, le plafond rend 19.999999999999982 — le « 20.0 » de la règle à calcul est un mensonge que le test refuse. »
3. « integrale_specialisee(n) : COPIEZ le corps d'integrale_generic et remplacez f(x) par x * x EN LIGNE — zéro appel de fonction ; le profil doit afficher ncalls f_carre == 0 sous la spécialisée (10000 sous la générique). »

### Leçon 5 — « Paralléliser : le contrat de partitionnement »

**Théorie (~195 mots)** : le parallélisme par données, c'est COUPER le travail en morceaux indépendants, traiter les morceaux en même temps, RECOLLER. Mais avant la mécanique (threads, processus — le GIL de CPython interdit le parallélisme CPU par threads, et le bac-à-sable WebAssembly le CONFIRME brutalement : sondes exécutées avant rédaction, `threading.Thread().start()` → RuntimeError « can't start new thread », `multiprocessing.Process().start()` → OSError Errno 52), il y a le CONTRAT : recollé(partagé(xs, k)) == xs AU BIT. Le partage : n = 100 en k = 8 → tailles [13, 13, 13, 13, 12, 12, 12, 12] — base = n//k pour tous, +1 pour les n % k PREMIERS ; 100/7 → [15, 15, 14, 14, 14, 14, 14] ; 3 éléments en 5 morceaux → [1, 1, 1, 0, 0] (des morceaux VIDES, jamais une erreur). Le contrat se vérifie au COMPTE : les comptes entiers sont ASSOCIATIFS — compter les v > 0 de la liste fixe (((i·7)%13)−6) donne 46 séquentiel, 46 par 8 morceaux, 46 par 13. Et le modèle de coût : temps_parallele = t_seq/k + surcout — 10.0/5 morceaux sans surcoût → 2.0, 9.0/3 avec 0.5 → 3.5, et un surcoût de 6.0 MANGE le gain (8.0 au lieu de 2.0) : le surcoût (démarrage, communication, recollage) peut tout avaler. La leçon enseigne le CONTRAT et le MODÈLE, pas la mécanique OS — inexistante ici, documentée.

**Consigne** : implémentez `partage(xs, k)` — base = n//k, +1 pour les n % k premiers morceaux, découpage séquentiel — `recolle(morceaux)` — extension dans l'ordre — `compte_seuil_par_morceaux(xs, seuil, k)` — compte de v > seuil morceau par morceau — et `temps_parallele(t_seq, k, surcout)` — t_seq/k + surcout.

**Départ** (`ch13_l5_depart.py`) : squelettes des QUATRE fonctions (docstring : base+1 pour les premiers, l'ordre de recollage, l'associativité des comptes, le surcoût), la liste fixe xs_fixe FOURNIE ([((i·7)%13)−6 pour i in range(100)]), zone de tests locale (les tailles 100/8, 100/7, 100/3, 3/5, le recollage au bit, les comptes à k ∈ {1, 8, 13}, les quatre temps_parallele).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| les tailles 100/8 | partage(list(range(100)), 8) : [len(m) for m in ...] == [13, 13, 13, 13, 12, 12, 12, 12] ET len(...) == 8 ET sum == 100 — base+1 pour les n % k premiers (le message cite « taille ») |
| les autres partages | 100/7 → [15, 15, 14, 14, 14, 14, 14] ET 100/3 → [34, 33, 33] ET recolle(partage(xs, k)) == list(range(100)) pour k ∈ {7, 3} — le reste est DISTRIBUÉ (un au début), jamais perdu |
| k > n | partage([10, 20, 30], 5) : tailles == [1, 1, 1, 0, 0] ET recolle == [10, 20, 30] ET len == 5 — des morceaux VIDES sont permis, jamais une erreur (le message cite « vide ») |
| le compte associatif | xs_fixe (fournie) : séquentiel = sum(1 for v in xs_fixe if v > 0) == 46 ET compte_seuil_par_morceaux(xs_fixe, 0, k) == 46 pour k ∈ {1, 8, 13} — compter est ASSOCIATIF : k morceaux, même compte (le message cite « associatif ») |
| le modèle de coût | temps_parallele(10.0, 5, 0.0) == 2.0 EXACT ET temps_parallele(9.0, 3, 0.5) == 3.5 ET temps_parallele(16.0, 8, 0.0) == 2.0 ET temps_parallele(10.0, 5, 6.0) == 8.0 — le SURCOÛT peut manger le gain (8.0 > 2.0 : mieux, mais pas 5×) (le message cite « surcoût ») |
| le contrat échelle | xs200 = list(range(200)) : recolle(partage(xs200, 8)) == xs200 AU BIT (==) ET [len(m) for m in partage(xs200, 8)] == [25]×8 ET compte_seuil_par_morceaux(xs_fixe200, 0, 8) == le compte séquentiel de xs_fixe200 (égalité, valeur libre) — le CONTRAT tient à toute échelle (le message cite « contrat ») |

**Indices** :
1. « partage(xs, k) : n = len(xs) ; base = n // k ; rest = n % k ; p = 0 ; for c in range(k) : taille = base + (1 if c < rest else 0) ; morceaux.append(xs[p : p + taille]) ; p += taille — le +1 va aux PREMIERS morceaux, l'ordre est préservé. »
2. « recolle(morceaux) : out = [] ; for m in morceaux : out.extend(m) ; return out — la CONCATÉNATION dans l'ordre : recollé(partagé(xs, k)) == xs est LE contrat, au bit. »
3. « temps_parallele(t_seq, k, surcout) : return t_seq / k + surcout — le surcoût s'AJOUTE au temps partagé ; 10.0/5 + 6.0 = 8.0 : le gain tombe de ×5 à ×1.25 — mesurer le surcoût AVANT de promettre. »

### Mini-défi — « Le diagnostic de performance complet »

**L'histoire** : tout le chapitre tient dans UN appel. `diagnostic(n=100, p=0.95, s=100, k=8, dt=0.05, pas=10)` construit la simulation canonique du chapitre (lattice N-corps, dt = 0.05, G = 0.5, eps² = 2.0), la PROFILE, compte sa complexité, calcule les gains promis, tient le contrat de partitionnement et la spécialisation — et rapporte le TOUT en DIX clés. Le profil tourne sur un état JETABLE (il ne touche pas la trajectoire ancrée). Le harnais recalcule les dix clés avec ses PROPRES recopies du noyau et des cinq briques (oracle indépendant).

**Consigne** : recopiez des leçons 1-5 : `fps_de`, `mediane`, `paires`, `paires_directes`, `profil`, `ncalls_de`, `amdahl`, `plafond_amdahl`, `partage`, `recolle`, `compte_seuil_par_morceaux`, `temps_parallele` (+ `integrale_generic`/`f_carre`/`integrale_specialisee` si besoin) ; implémentez le noyau canonique N-corps — `etat_initial(n)` (lattice carrée k = ceil(√n), espacement 1.0, positions (col − (k−1)·0.5), vx = 0.02·(((i·7)%5)−2), vy = 0.02·(((i·11)%5)−2), m = 1.0 + 0.25·(i%4)), `accel_pair(x, y, m, i, j)` (dx, dy, r² = dx²+dy²+eps², inv3 = 1/(r²·√r²), f = G·m[j]·inv3, rend (f·dx, f·dy)), `pas_naif(...)` (accels dans scratch REMIS À ZÉRO, Euler symplectique SYNCHRONE : v += a·dt puis x += v·dt), `pas_specialise(...)` (arithmétique INLIGNÉE, même association — doit rester IDENTIQUE au bit), `energie(...)` (Σ½mv² − Σ_{i<j} G·m[i]·m[j]/√(r²+eps²)) — et `diagnostic(...)` qui rend le dictionnaire de DIX clés :

```python
resultat = {
    "paires":           …,  # paires(n) — le mur O(N²)
    "appels_force":     …,  # ncalls du profil d'UN pas : ncalls_de(st, "accel_pair") == n·(n−1)
    "amdahl":           …,  # amdahl(p, s) — le gain promis
    "plafond":          …,  # plafond_amdahl(p) — le plafond (PIÈGE flottant)
    "fps":              …,  # fps_de(1000.0/60.0) — la conversion du budget 60 FPS
    "morceaux":         …,  # k — le nombre de morceaux demandé
    "somme_tailles":    …,  # somme des len(partage(list(range(n)), k)) == n
    "compte_identique": …,  # compte_seuil_par_morceaux(xs_fixe, 0, k) == compte séquentiel (bool)
    "pas_identique":    …,  # energie après `pas` pas : moteur spécialisé == moteur naïf AU BIT (bool)
    "energie":          …,  # E après `pas` pas (moteur naïf) sur la trajectoire ancrée
}
```

**Théorie (~185 mots)** : les dix cases racontent UN diagnostic. Défaut (n = 100, p = 0.95, s = 100, k = 8, pas = 10) : paires = 4950, appels_force = 9900 — le profil d'UN pas compte EXACTEMENT n·(n−1) = 100·99 appels d'accel_pair : le compteur CONFIRME la théorie O(N²) du double comptage (paires·2 = appels_force) ; amdahl = 16.806722689075617 sous le plafond 19.999999999999982 (le PIÈGE du 1−0.95 flottant) ; fps = 59.99999999999999 — la conversion honnête du budget « 60 FPS » ; morceaux = 8, somme_tailles = 100, compte_identique = True (les comptes entiers sont associatifs) ; pas_identique = True — le moteur spécialisé (inliné) suit le moteur naïf AU BIT, énergie pour énergie ; energie = −1062.417531498597 après 10 pas (Euler symplectique synchrone). Les miroirs : n = 50 → paires 1225, appels_force 2450, energie −330.5206540112097 (le mur O(N²) à l'échelle −4) ; s = 10 → amdahl 6.896551724137929 (le facteur de parallélisme règle le gain) ; pas = 1 → energie −1058.4207624525181 (la trajectoire dépend du pas, le DIAGNOSTIC reste) ; k = 3 → morceaux 3 avec somme_tailles 100 et compte_identique inchangés (le contrat est invariant au k).

**Grille de validation exacte** (8 tests ; ORACLE indépendant : le harnais recalcule les dix valeurs avec ses PROPRES recopies du noyau et des briques)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 10 clés {"paires", "appels_force", "amdahl", "plafond", "fps", "morceaux", "somme_tailles", "compte_identique", "pas_identique", "energie"}, toutes non None ; types : paires/appels_force/morceaux/somme_tailles int, amdahl/plafond/fps/energie float, compte_identique/pas_identique bool |
| le comptage confirmé | d["paires"] == 4950 ET d["appels_force"] == 9900 == 100·99 ET d["paires"] * 2 == d["appels_force"] == True — le profil CONFIRME le comptage théorique (le message cite « profil ») |
| le gain promis | d["amdahl"] == 16.806722689075617 (1e-12) ET d["plafond"] == 19.999999999999982 (1e-9) ET d["amdahl"] < d["plafond"] ET d["amdahl"] > 1.0 — le gain réel reste SOUS le plafond |
| le budget honnête | d["fps"] == 59.99999999999999 (1e-12) ET d["fps"] != 60.0 ET d["fps"] == fps_de(1000.0/60.0) == True — le budget « 60 » vaut 59.999… (le message cite « budget ») |
| le contrat | d["morceaux"] == k == 8 ET d["somme_tailles"] == n == 100 ET d["compte_identique"] is True — partitionner puis recoller ne change RIEN (le message cite « contrat ») |
| la spécialisation | d["pas_identique"] is True ET le harnais VÉRIFIE lui-même : énergie du naïf == énergie du spécialisé AU BIT (==) après `pas` pas sur ses propres recopies — le moteur inliné suit le helper au bit (le message cite « bit ») |
| l'énergie | d["energie"] == -1062.417531498597 (1e-12) ET le miroir indépendant du harnais (ses propres etat_initial/pas_naif/energie, n = 100, dt = 0.05, 10 pas) == AU BIT — l'ancre physique du chapitre |
| miroirs | diagnostic(n=50) : paires == 1225 ET appels_force == 2450 ET energie == -330.5206540112097 ; diagnostic(s=10) : amdahl == 6.896551724137929 ET < plafond ; diagnostic(pas=1) : energie == -1058.4207624525181 ET != d["energie"] ; diagnostic(k=3) : morceaux == 3 ET somme_tailles == 100 ET compte_identique is True — le diagnostic répond aux quatre curseurs |

**Console de succès** : « Chapitre 13 validé 🎉 — le diagnostic de performance est complet : 4950 paires et 9900 appels de force confirmés AU PROFIL (le compteur prouve le O(N²)), le gain d'Amdahl promet 16.806722689075617 sous un plafond de 19.999999999999982 (piège du 1−0.95 flottant), le budget « 60 FPS » vaut honnêtement 59.99999999999999, le partitionnement tient son contrat (8 morceaux, somme 100, compte associatif 46), et le moteur spécialisé suit le naïf AU BIT (pas_identique) — énergie −1062.417531498597 après 10 pas. Prochaine étape : le Ch. 14 — Simulation quantique à grande échelle. »

**Console d'échec (défi)** : « un chrono qui n'a PAS de préchauffage mesure la première exécution (imports, caches, interprétation) avec les autres : la médiane gonfle et le compteur d'appels tombe à reps au lieu de reps+1 — chronométrer honnêtement commence par UN appel jetable — le message porte le mot PRÉCHAUFFAGE. » ; « un partitionnement qui casse le contrat (des éléments perdus ou dupliqués : recollé(partagé(xs, k)) != xs) invalide TOUT le calcul parallèle — le compte par morceaux ne vaut jamais le compte séquentiel : le contrat AVANT la mécanique — le message porte le mot CONTRAT. »

**Indices** :
1. « diagnostic(...) : d'abord la trajectoire ANCRÉE : x, y, vx, vy, m = etat_initial(n) ; for _ in range(pas) : pas_naif(x, y, vx, vy, m, n, dt) ; e = energie(...) — ensuite le PROFIL sur un état JETABLE : xa, ya, ... = etat_initial(n) ; pr.enable() ; pas_naif(jetable...) ; pr.disable() ; appels_force = ncalls_de(pstats.Stats(pr), "accel_pair") — le profil ne touche pas la trajectoire. »
2. « pas_identique : deux états FRAIS (deux etat_initial(n)), l'un passe `pas` pas avec pas_naif, l'autre avec pas_specialise, puis energie(...) des deux == AU BIT — l'ordre lexicographique des paires conserve l'accumulation : l'inlinage est une optimisation pure. »
3. « fps = fps_de(1000.0/60.0) = 59.99999999999999 — c'est une CONVERSION du budget, pas une mesure : le temps du diagnostic n'est jamais ancré, seuls le compteur du profil et la division le sont. »

## 3. Labo « Performance en direct » (`labo_type: "performance"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-12 : jamais le code de l'apprenant). Worker inchangé (aucune branche Python nouvelle). **UN mode** animé rAF : la simulation avance d'UN pas par frame ; l'UTILISATEUR règle le moteur et N. État persisté : `etat.labo13 = { moteur: "naif", n: 200 }` (positions NON persistées — à l'entrée, lattice fraîche). Constantes canoniques : `DT13 = 0.05`, `G13 = 0.5`, `EPS2_13 = 2.0`, espacement 1.0.

**Noyau unique (JS, référence — original, conventions des leçons)** (entre marqueurs `/* === NOYAU LABO 13 — debut === */` et `/* === NOYAU LABO 13 — fin === */`, extrait verbatim par le pont) :
- `etatLab13(n)` : lattice carrée k = Math.ceil(Math.sqrt(n)) ; x[i] = (i % k − (k−1)·0.5)·1.0 ; y[i] = (Math.floor(i/k) − (k−1)·0.5)·1.0 ; vx[i] = 0.02·(((i·7)%5)−2) ; vy[i] = 0.02·(((i·11)%5)−2) ; m[i] = 1.0 + 0.25·(i%4) — rend {x, y, vx, vy, m, k, e0}.
- `paireLab13(x, y, m, i, j)` (helper du NAÏF) : dx = x[j]−x[i] ; dy = y[j]−y[i] ; r2 = dx·dx + dy·dy + EPS2_13 ; inv3 = 1/(r2·Math.sqrt(r2)) ; f = G13·m[j]·inv3 ; rend [f·dx, f·dy].
- `pasNaifLab13(st, n)` : scratch ax/ay ALLOUÉS par image (new Float64Array(n) — le coût du naïf inclut l'allocation), double boucle j ∈ [0, n), j ≠ i, accumulation s += fx, t += fy dans l'ordre j croissant, PUIS intégration.
- `pasPlatLab13(st, n)` : scratch ax/ay PRÉALLOUÉS (tampons module croissants `assureScratch13(n)`), arithmétique INLIGNÉE avec l'intermédiaire f = G13·m[j]·inv3, MÊME association ((G·m[j])·inv3)·dx — BIT-IDENTIQUE au naïf.
- `pasSymLab13(st, n)` : scratch préalloué ; UNE évaluation par paire unique j > i : fi = G13·m[j]·inv3 (facteur du corps i : masse m[j]) → ax[i] += fi·dx, ay[i] += fi·dy ; fj = G13·m[i]·inv3 (facteur du corps j : masse m[i]) → ax[j] −= fj·dx, ay[j] −= fj·dy — le bug du facteur unique (G·m[j] appliqué aux deux corps) est le PIÈGE documenté, corrigé par la mesure (|ΔE| = 0.044 dès 1 pas trahissait une erreur physique).
- `integreLab13(st, n, ax, ay)` : v += a·dt PUIS x += v·dt (Euler symplectique SYNCHRONE — toutes les accélérations depuis les positions courantes).
- `energieLab13(st, n)` : Σ ½·m·(vx²+vy²) − Σ_{i<j} G13·m[i]·m[j]/Math.sqrt(dx²+dy²+EPS2_13).
- `vmaxLab13(st, n)` : Math.sqrt(max(vx²+vy²)).
- **AUCUNE autre fonction transcendante** : Math.sqrt UNIQUEMENT (etatLab13 : ceil(sqrt(n)) au rebuild ; moteurs : 1 par évaluation de paire ; energieLab13 : 1 par paire i<j ; vmaxLab13 : 1 par frame) — PAS de cos/sin (lattice) : le pont attend zéro résidu libm (sqrt exactement arrondi glibc↔V8).

**La propriété clé (mesurée au miroir, prouvée au pont)** : les TROIS moteurs sont **BIT-IDENTIQUES** — l'ordre lexicographique des paires (i, j) conserve l'ordre d'accumulation par particule (0..i−1 puis i+1..n−1) : |ΔE| = 0.0 après 100 pas entre naïf, plat et symétrie. La symétrie est une optimisation PURE (×2 sur les évaluations de paires : n·(n−1)/2 au lieu de n·(n−1)), la physique ne saute JAMAIS au changement de moteur à chaud. Les différences de PERFORMANCE sont mesurées EN DIRECT (jamais ancrées).

**Boucle rAF (un pas par frame)** : t0 = performance.now() ; moteur(st, n) ; e = energieLab13(st, n) ; t1 ; ms = t1 − t0 — le chrono mesure LE PAS SEUL (calcul + énergie), le RENDU est exclu (documenté : « FPS estimé du calcul, rendu non compté ») ; roulement circulaire 30 de ms ; msMédiane = médiane supérieure du roulement ; FPS = 1000/msMédiane (JAMAIS ancré) ; sparkline 60 dernières ms.

**Rendu (canvas 640×430)** : fond sombre ; particules : px = 320 + 4·x, py = 215 − 4·y (échelle fixe 4 px/unité — lattice ±7 à n = 200 visible, dérive suivie), rayon par masse [2, 2.5, 3, 3.5] px (m = 1.0/1.25/1.5/1.75), couleur accent identique pour tous. Panneau droit (x = 500..632) : N, paires(N) = N(N−1)/2, moteur actif (« Naïf » / « Plat » / « Symétrie »), ms/image (dernière + médiane 30), FPS, ×accél vs naïf (mesuré, si baseline valide ET moteur ≠ naïf, sinon « ×? — passe par Naïf »), E, dérive relative |E−E₀|/|E₀|, RAM = N·40 octets (5 tableaux × 8), verdict. Bande du bas (y = 316..414) : sparkline des 60 dernières ms/image (échelle [0, 40] ms), LIGNE BUDGET horizontale à 16.67 ms (repère du 60 FPS).

**Verdict FPS** : « fluide » si FPS ≥ 50 ; « saccadé » si FPS < 24 ; « limite » entre les deux.

**Baseline ×accél (honnête)** : `baselineNaif13` = msMédiane du moteur naïf au N courant, CAPTURÉE au moment où l'on QUITTE le naïf ; invalidée à tout changement de N (et au Repartir) ; ×accél = baselineNaif13/msMédiane courant, affiché seulement si baseline valide ET moteur ≠ naïf — mesure croisée, jamais ancrée.

**Contrôles (inspecteur — `#inspecteur-13`)** : trois boutons moteur « Naïf » / « Plat » / « Symétrie » (`data-moteur="naif|plat|sym"`, bascule `etat.labo13.moteur` — l'état CONTINUE sans reset : la physique est bit-identique, le changement est libre), curseur `lab13-n` ∈ [100, 1600] pas 100 (16 valeurs ; rebuild lattice, reset timers/sparkline/E₀), bouton `btn-lab13-repartir` (« Repartir » — lattice fraîche + timers reset), note `.labo-note` « Trois moteurs, UNE physique : naïf ≡ plat ≡ symétrie au bit (le pont le prouve) — le curseur N est le levier O(N²), les ms sont mesurés en direct, jamais ancrés ».

⚠️ Cas extrêmes couverts : N = 1600 sur Naïf (1 279 200 évaluations/frame : ms >> budget, sparkline saturée à 40 ms, verdict « saccadé » — le mur vécu) ; N = 100 sur Symétrie (800 paires : sub-ms, « fluide ») ; changement de moteur à chaud (l'état continue SANS saut — bit-identique) ; changement de N (rebuild, E₀ recalculé, baseline invalidée) ; Repartir (rebuild + timers reset) ; bascule hors labo (rAF suspendue, état conservé).

**Ancres du noyau mesurées (miroir Python `verify_ch13b.py`, scénarios figés — n = 200, pas 1/10/100, IDENTIQUES pour les trois moteurs)** : état initial n = 200 : k = 15, x[0:4] = (−7.0, −6.0, −5.0, −4.0), y[0:4] = (−7.0, ×4), vx[0:3] = (−0.04, 0.0, 0.04), vy[0:3] = (−0.04, −0.02, 0.0), m[0:4] = (1.0, 1.25, 1.5, 1.75), x[199] = −3.0, y[199] = 6.0, m[199] = 1.75 ; pas 1 → E = −3228.348572396471, vmax = 0.17052665637373288, x0 = −6.997987263872154, y0 = −6.997948965451849, x1 = −5.996689118726868, y1 = −6.996223944523663, xl = −2.998694529473581, yl = 5.996106038715003 ; pas 10 → E = −3238.7483556643765, vmax = 1.2740295767471808, x0 = −6.797520976346518, y0 = −6.795302373290814, x1 = −5.816041835235435, y1 = −6.74459626995803, xl = −2.973302022695721, yl = 5.692363059607968 ; pas 100 → E = −3221.0898765206985, vmax = 6.495713060687454, x0 = 16.77590871701268, y0 = 9.938051663291555, x1 = 14.458569923218283, y1 = 6.796853306772962, xl = 12.4466230702378, yl = −4.6310890278053565 ; E(0) = −3227.3024901974995, E(600) = −3219.5604473959825, vmax(600) = 7.928189996541693 (max À LA DERNIÈRE étape — convention du noyau `vmaxLab13` affichée en direct dans l'app ; le max glissant de la trajectoire, mesuré par la première calibration `verify_ch13.py`, vaut 12.262928979408052 — autre convention, notée) ; n = 100 : E(10) = −1062.417531498597 (cohérence défi). RÉSIDU sym vs naïf après 100 pas : |ΔE| = 0.0, max |Δ| positions = 0.0 — PHYSIQUE IDENTIQUE AU BIT.

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 13, titre: "Haute Performance", json: "../content/lecons_ch13.json", labo: "performance" }`.
- SOURCES : ajout de `r.wiki-complexite`, `r.wiki-landau`, `r.wiki-profilage`, `r.wiki-optimisation`, `r.wiki-jit`, `r.wiki-numba`, `r.wiki-amdahl`, `r.wiki-gil`, `r.wiki-parallelisme`, `r.py-time`, `r.py-multiprocessing`, `r.py-profile`, `r.numba` (`r.scilectures`, `r.compphysics` déjà définis).
- État : `etat.labo13 = { moteur: "naif", n: 200 }` (défaut dans `chargerEtat`) ; positions NON persistées.
- `majModesLabo()` à 13 voix : un seul `#inspecteur-N` visible ; message de déblocage « dès le mini-défi ».
- `dessiner()` : dispatch `performance` → `dessinerLab13()` ; boucle rAF du labo13 (UN pas de simulation par frame, chrono autour du PAS SEUL), lancée à l'entrée dans le labo, suspendue hors labo.
- `initLabo13()` : greffe des trois boutons moteur (`data-moteur`), du curseur N et du bouton Repartir ; restauration depuis `etat.labo13` ; baseline naïf initialisée à « invalide ».
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-13` après `#inspecteur-12` (3 boutons de moteur `data-moteur="naif|plat|sym"`, curseur `lab13-n` (100..1600, pas 100), bouton `btn-lab13-repartir`, note `.labo-note`) ; pied de page « Étape 16 : 13 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-13` (marge/label/boutons/curseurs ; styles `.lab13-boutons`).

## 5. Critères d'acceptation Étape 16 (code)

1. Le chapitre 13 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 12.
2. Les 5 leçons jouables : départs, sandbox, ancres DÉTERMINISTES devant NumPy réel (leçon 1 : préchauffage compté reps+1, mesures flottantes > 0, dict auto-cohérent, fps_de(20.0) = 50.0 exact et fps_de(1000/60) = 59.99999999999999 ≠ 60.0, médianes 2.0/3.0/5.0/2.5, témoin travail_fixe() = 3999000.0 ; leçon 2 : paires 45/4950/19900/499500, ratio naïf 2.0 exact, facteurs 2.0/4.0/4.002002002002002, poids 8000 == np.zeros(1000).nbytes, itemsize 8, ratio espace 100.0, lattice 10/15/40, paires(1600) = 1279200 ; leçon 3 : témoins 12/1 et 6/3/1, somme 7 = 3+4, agnostique du filename, profileur réel (sonde ncalls 12 documentée), structure du tuple profilée ; leçon 4 : amdahl 16.806722689075617 / 6.896551724137929 / 1.0 exact / 1.6666666666666667 / 1.8181818181818181 / 90.9918107370336, plafond 19.999999999999982 ≠ 20.0 avec (1.0−0.95) == 0.050000000000000044, 2.0/99.99999999999991/1.0, intégrales bit-identiques 0.33333333250000036, ncalls f_carre 10000 vs 0 ; leçon 5 : tailles [13,13,13,13,12,12,12,12] / [15,15,14,14,14,14,14] / [34,33,33] / [1,1,1,0,0], recollage au bit, compte 46 associatif à k ∈ {1, 8, 13}, temps_parallele 2.0/3.5/2.0/8.0, contrat à l'échelle 200), messages pédagogiques conditionnels (PRÉCHAUFFAGE raté par le compteur d'appels, CONTRAT raté par le recollage, PLAFOND raté par le « 20.0 », DISPATCH raté par les ncalls, SURCOÛT raté par le modèle, BUDGET raté par la conversion).
3. Laboratoire « Performance en direct » : UN mode animé rAF (un pas/frame), TROIS moteurs togglables à chaud (naïf helper + allocations par image / plat préalloué inliné / symétrie paire-unique) sur la MÊME lattice canonique (dt = 0.05, G = 0.5, eps² = 2.0), physique BIT-IDENTIQUE entre moteurs (ordre lexicographique des paires, |ΔE| = 0.0 mesuré) ; curseur N ∈ [100, 1600] pas 100 avec paires(N) affiché ; ms/image (dernière + médiane 30) et FPS en direct via performance.now() JAMAIS ancrés (pas seul, rendu exclu — documenté) ; ×accél vs naïf mesuré avec baseline honnête (invalidée au changement de N) ; sparkline 60 ms + ligne budget 16.67 ms ; verdict fluide (≥ 50) / limite / saccadé (< 24) ; console (N, paires, moteur, E + dérive relative, RAM N·40 octets) ; les labos Ch. 1-12 restent intacts et récupérables.
4. `python3 tools/selftest_ch13.py` : 38/38 tests verts avec les références + 2 contrôles négatifs probants (« PRÉCHAUFFAGE » sur la LEÇON 1 — un chrono_complet SANS l'appel jetable : compteur d'appels == reps au lieu de reps+1, le test de préchauffage saute — le message porte le mot « PRÉCHAUFFAGE » ; « CONTRAT » sur la LEÇON 5 — un partage qui CASSE le contrat (tailles = n//k pour tous, le reste n % k PERDU) : recollé(partagé(xs, k)) != xs, les tests de recollage sautent — le message porte le mot « CONTRAT »).
5. Pont Python↔JS du labo (`tools/pont_labo13.py`, exit 0) : noyau extrait verbatim de app.js par les marqueurs NOYAU LABO 13 ; état initial bit-exact (n = 100 et 200 : k, x/y/vx/vy/m échantillons, x[199]/y[199]/m[199]) ; TROIS moteurs bit-exact aux pas 1/10/100 à n = 200 (E, vmax, x0/y0/x1/y1/xl/yl vs miroir `verify_ch13b.py`) ; identité naïf ≡ plat ≡ symétrie au bit (|ΔE| = 0.0) ; zéro résidu libm attendu (Math.sqrt UNIQUEMENT — sqrt exactement arrondi glibc↔V8, AUCUN cos/sin dans le noyau).
6. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 13 (les 13 ids contrôlés HTTP 200 au 2026-11-11, titres conformes — écarts URL/titre notés : `Notation_de_Landau` → « Comparaison asymptotique », `Profilage_de_code` → « Profilage (programmation) », `Optimisation_du_code` → « Optimisation de code »).
7. Honnêteté des mesures : AUCUN temps ancré — les tests des leçons ne contiennent AUCUNE valeur temporelle (structure seule : compteur d'appels, longueurs, types, positivité) ; les ancres sont des COMPTEURS d'opérations, des ncalls de profil, des conversions arithmétiques (FPS = 1000/ms, Amdahl, poids) et des RÉSULTATS de calculs (énergies) ; le labo affiche des mesures vivantes sans jamais les figer.
8. Total du prototype après Étape 16 : **484 tests unitaires** (446 + 38 du Ch. 13) + **25 contrôles négatifs probants** (23 + 2).
