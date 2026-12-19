# SPEC_CH09.md — Spécification fonctionnelle et pédagogique : Chapitre 9 « Équations aux dérivées partielles »

> **Statut** : spécification Étape 12 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH07.md` (réemploi du harnais `_chk`/`_msg`, ancres à la leçon n = 1 + oracles). Ce fichier décrit le **delta** du Chapitre 9 — premier chapitre d'EDP, adossé au socle du Ch. 3 (le `pas_diffusion` y existe déjà : il est RECOPIÉ, jamais réinventé).
> **Traçabilité** : `r.wiki-chaleur`, `r.wiki-ondes`, `r.wiki-diff-finies`, `r.wiki-cfl`, `r.wiki-conduction`, réutilisés `r.fdmbook`, `r.mit-18336`, `r.numerical-tours`, `r.scilectures` — voir `INTEGRATION.md` §Chapitre 9.
> **Mission (ligne 63)** : « Ch. 9 : Équations aux dérivées partielles (EDP) (équation de la chaleur, équation d'onde, différences finies, condition CFL). *Labo : diffusion thermique 2D interactive sur grille.* »

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : passer des EDO aux EDP avec DEUX archétypes aux comportements opposés et UN même outillage (différences finies + analyse de von Neumann). La CHALEUR ∂u/∂t = κ∇²u est parabolique : le schéma explicite FTCS (recopié du Ch. 3) LISSE et FUIT par les bords fixes — bilan de masse EXACT ΔS = −r·(u₁ + u_J) par pas (vérifié à 1.9e-15), principe du maximum (max décroissant, min croissant). L'ONDE ∂²u/∂t² = c²∇²u est hyperbolique : le sauteur à deux niveaux TRANSLATE la solution à C = 1 (la bosse se retrouve au bit près, décalée de 10 cases : u¹⁰[34] = g[24] = 0.9862071167439163) et CONSERVE l'énergie sous la forme décalée E = (dx/2Δt²)[Σ(Δₜu)² + C²Σ(Δₓu^{n+1}·Δₓuⁿ)] — dérive mesurée 4.773959005888173e-15 sur 400 pas, là où la forme « moyenne » dérive 5.35e-2. La STABILITÉ devient ANALYTIQUE : le facteur d'amplification de von Neumann G(r, β) = 1 − 4r·sin²(β/2) rend la frontière de la chaleur r ≤ 1/2 exacte (G(0.25, π) = 0.0 pile, G(0.45, π/3) = 0.55, G(0.51, π) = −1.04, croissances == |G|ⁿ aux bits près) et explique la bisection r* ≈ 0.5007 du Ch. 3 (frontière discrète r* = 1/(2·sin²(41π/84)) = 0.5007000294168192) ; l'onde a ρ(C, β) = 1 si C ≤ 1, sinon |a|/2 + √(a²/4 − 1) avec a = 2 − 4C²sin²(β/2) — explosion mesurée ×9.7e9 en 100 pas à C = 1.05. En 2D : le laplacien en croix (stencil 5 points) et la condition rx + ry ≤ 1/2 (mesurée : 0.25+0.25 s'aplanit à 0.08219420427649718, 0.3+0.3 EXPLOSE à 12358179194.142311 — plus dure que la 1D). Le défi `diagnostic_cfl` rend le verdict des DEUX schémas en un seul appel (dict 10 clés) ; le labo anime une diffusion thermique 2D interactive sur grille en JS pur » |
| Durée estimée | ≈ 2 h 45 |
| Prérequis | Chapitre 8 validé ; le Ch. 3 (diffusion 1D) est le socle RECOPIÉ : `pas_diffusion` réapparaît bit-exact dans la leçon 2 — NumPy pur (aucun module externe, ni scipy) |
| Progression | 6 étapes (5 leçons + mini-défi) — barre ÷ 6 |
| Déblocage suivant | Le mini-défi débloque le Chapitre 10 (« Équation de Schrödinger dépendante du temps (1D) » : paquet d'onde gaussien, puits de potentiel, effet tunnel) avec son labo de propagation |
| Temps d'exécution max | 2 s (stencils vectorisés sur grilles ≤ 50 points, boucles ≤ 400 pas — tout est ponctuel) |
| Graines aléatoires | **Aucune** : chaque condition initiale est une gaussienne ou un mode sin figé (formules exactes), chaque verdict découle d'un seuil (r ≤ 1/2, C ≤ 1) calculé — jamais un tirage ; le labo peint à la SOURIS (geste humain, pas un dé) |
| Labo | « Diffusion thermique 2D en direct » (`labo_type: "diffusion2d"`), débloqué à la leçon 5 (`estDeverrouillee("l5")`) |

## 2. Progression

### Leçon 1 — « Les modes d'une grille : sinusoïdes qui s'annulent aux bords »

**Théorie (~180 mots)** : une EDP se discrétise sur une GRILLE, et la physique d'une grille se lit dans ses MODES : les sinusoïdes qui s'annulent exactement aux bords fixes (Dirichlet). La famille `mode_sin(k, N)` = sin(kπ·i/(N+1)) aux indices i = 0..N+1 — N points intérieurs, les DEUX bords (i = 0 et i = N+1) valent zéro par construction. Sur N = 8 : le mode 1 vaut (0, 0.3420201433256687, 0.6427876096865393, 0.8660254037844386, 0.984807753012208, 0.984807753012208, 0.8660254037844387, 0.6427876096865395, 0.3420201433256689, ~1.2e-16) et chaque mode a Σsin² = (N+1)/2 = 4.5 (mesuré 4.500000000000001/4.5/4.500000000000002 pour k = 1, 2, 3) — ils sont ORTHOGONAUX deux à deux (⟨p1,p2⟩ = 5.55e-17, ⟨p2,p3⟩ = −4.44e-16, ⟨p1,p3⟩ = 1.11e-16). L'opérateur de base est la différence seconde CENTRÉE `d2_centre(u, dx)` : (u[j−1] − 2u[j] + u[j+1])/dx² — à la main sur [1, 4, 9, 4, 1] avec dx = 0.1 : (1.0, 199.99999999999997, −999.9999999999998, 199.99999999999997, 1.0) — les BORDS sont recopiés (le stencil n'a pas de voisins au-dehors). Sur u(x) = x² échantillonnée en 11 points dx = 0.1, l'intérieur rend 2.0 à 1.24e-14 près : la troncature est NULLE au degré 2. Et le théorème qui structure tout le chapitre : les modes propres du d² discret sont LES mode_sin, de valeur propre λ_k = −(4/dx²)·sin²(kπ/(2(N+1))) — mesurée à dx = 0.05, N = 8 : λ₁ = −48.24590337127328, λ₂ = −187.1644455048175, λ₄ = −661.0814578664555 (écarts ≤ 3.25e-13).

**Consigne** : implémentez `mode_sin(k, N)` — le mode k sur N points intérieurs (tableau de N+2 valeurs, bords nuls) — et `d2_centre(u, dx)` — la différence seconde centrée, BORDS RECOPIÉS (copie puis slicing intérieur).

**Départ** (`ch9_l1_depart.py`) : squelettes des DEUX fonctions (le rappel « bords recopiés » en docstring), zone de tests locale (mode 1 sur N = 8, d2 à la main sur [1, 4, 9, 4, 1], le mode propre k = 4).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| forme du mode | `mode_sin(k, 8)` a la LONGUEUR 10 et `mode_sin(k, 8)[0]` == 0.0 (atol 1e-15) ET |mode_sin(k, 8)[9]| ≤ 1e-15 pour k = 1, 2, 3 (mesuré ≤ 3.7e-16) — les deux bords sont NULS par construction |
| valeurs du mode 1 | `mode_sin(1, 8)` == (0, sin(π/9), sin(2π/9), …, sin(8π/9), 0) à 1e-15 près — repères mesurés : [4] = [5] = 0.984807753012208, [1] = 0.3420201433256687, [2] = 0.6427876096865393 |
| norme (N+1)/2 | Σ mode_sin(k, 8)² == 4.5 à 1e-12 près pour k = 1, 2, 3 (mesuré 4.500000000000001 / 4.5 / 4.500000000000002) ET orthogonalité |⟨pk, pl⟩| ≤ 1e-12 pour les trois paires (mesuré ≤ 4.44e-16) |
| d2 à la main | `d2_centre([1, 4, 9, 4, 1], 0.1)` == (1.0, 199.99999999999997, −999.9999999999998, 199.99999999999997, 1.0) à 1e-9 près ET bords == entrée au bit (array_equal sur [0] et [4]) — le stencil recopie ce qu'il ne peut pas calculer |
| d2 exact sur x² | `d2_centre(x², 0.1)` sur 11 points : écart intérieur max ≤ 1e-12 (mesuré 1.24e-14) — la troncature du stencil centré est nulle au degré 2 (le message cite la dérivée seconde de x²) |
| modes propres | sur N = 8, dx = 0.05, modes k = 1, 2, 4 : max|d2_centre(mode) − λ·mode| ≤ 1e-12 avec λ = −(4/dx²)·sin²(kπ/18) (mesuré λ₁ = −48.24590337127328, λ₂ = −187.1644455048175, λ₄ = −661.0814578664555, écarts 3.2e-14/1.4e-13/3.2e-13) — le message cite « les mode_sin SONT les modes propres de la grille » |

**Indices** (après 2/4/6 échecs) :
1. « mode_sin(k, N) : i = np.arange(N + 2) puis np.sin(np.pi * k * i / (N + 1.0)) — la longueur est N+2 (DEUX bords inclus) et sin(0) = sin(kπ) = 0 les annule tout seuls. »
2. « d2_centre(u, dx) : copie u (d = np.array(u, dtype=float).copy()) puis d[1:-1] = (u[:-2] − 2.0*u[1:-1] + u[2:]) / dx**2 — NE TOUCHE JAMAIS aux bords : le stencil n'a pas de voisin au-dehors, il les RECOPIE. »
3. « Le test des modes propres compare d2_centre(p, dx) à lamb * p avec lamb = -(4.0/dx**2) * np.sin(np.pi*k/(2.0*(N+1)))**2 — si ton écart explose, ton d2 touche peut-être les bords (ou ton mode n'a pas N+2 points). »

### Leçon 2 — « Un pas de chaleur : le schéma qui lisse et qui fuit »

**Théorie (~185 mots)** : l'équation de la chaleur ∂u/∂t = κ·∂²u/∂x² discrétisée FTCS (avant dans le temps, centré dans l'espace) donne u[j] ← u[j] + r·(u[j−1] − 2u[j] + u[j+1]) avec r = κΔt/dx² — EXACTEMENT le `pas_diffusion` déjà écrit au Chapitre 3 : on le RECOPIE (bit-exact, aucune redondance), et la leçon en explore la PHYSIQUE. Vérification : pas_diffusion([0, 1, 2, 1, 0], 0.25) = [0.0, 1.0, 1.5, 1.0, 0.0] — le pic 2 s'aplanit vers 1.5, la chaleur coule du chaud vers le froid. Deux propriétés structurelles, mesurées : le schéma LISSE (principe du maximum — le max décroît, le min croît, monotone sur 60 pas) et il FUIT par les bords fixes : bilan de masse EXACT ΔS = −r·(u₁ + u_J) à chaque pas (mesuré max|ΔS − (−r·(u₁+u_J))| = 1.8839096949108125e-15 sur 60 pas). Sur une bosse DÉCENTRÉE (x₀ = 12, σ = 3, grille de 50 points) à r = 0.45 : S₀ = 7.519442532077428 → S₆₀ = 6.532160456335552 (S₆₀/S₀ = 0.8687027566830655 : 13 % de la chaleur fuient) — et le détail qui tue : u₁ MONTE de 0.001203859994828203 à 0.04594191582534107 (la chaleur ARRIVE au bord avant de sortir, u[48] = 6.750755190357521e-06). Sur la bosse CENTRÉE (24.5) : S₆₀/S₀ = 0.996163074406081 — seulement 0.4 % (la gaussienne centrée touche à peine les bords). `perte_bord(u, r)` = r·(u[1] + u[J]) chiffre la fuite du pas.

**Consigne** : recopiez `pas_diffusion` (Ch. 3, signature et docstring identiques) ; implémentez `evolue_diffusion(u0, r, n)` — n applications successives — et `perte_bord(u, r)` — r·(u[1] + u[-2]), la masse quittant la grille en UN pas.

**Départ** (`ch9_l2_depart.py`) : `pas_diffusion` à recopier (Ch. 3 — l'en-tête le rappelle : c'est le MÊME schéma), squelettes des DEUX fonctions, zone de tests locale (pas à la main, bilan de masse sur la bosse décentrée).

**Grille de validation exacte** (6 tests ; mode_sin/d2_centre/pas_diffusion recopiés, définis dans le harnais)
| Test | Critère |
|---|---|
| pas à la main | `pas_diffusion([0, 1, 2, 1, 0], 0.25)` == (0.0, 1.0, 1.5, 1.0, 0.0) au bit près (allclose atol 1e-15) — le pic s'aplanit, les bords restent figés |
| évolution == boucle | `evolue_diffusion(u0, r, n)` == boucle de n pas_diffusion à 0.0 près (allclose atol 1e-15, mesuré 0.0) sur la gaussienne r = 0.45, n = 40 — l'évolution EST la composition des pas |
| bilan de masse exact | sur la bosse décentrée x₀ = 12, σ = 3 (50 points, r = 0.45, 60 pas) : max|ΔS − (−perte_bord)| ≤ 1e-12 (mesuré 1.8839096949108125e-15) — la somme ne change QUE par les bords, à l'epsilon machine |
| fuite chiffrée | S₀ == 7.519442532077428 à 1e-12 près ET |S₆₀/S₀ − 0.8687027566830655| ≤ 1e-9 (mesuré S₆₀ = 6.532160456335552) — 13 % de la chaleur fuient par les bords en 60 pas |
| chaleur au bord | u[1] après 60 pas == 0.04594191582534107 à 1e-9 près (départ 0.001203859994828203 : ×38) ET u[48] == 6.750755190357521e-06 à 1e-12 près — le bord GAUCHE reçoit avant de rendre (le message cite la bosse qui « arrive » au bord) |
| principe du maximum | sur 60 pas : max(u) non-croissant ET min(u) non-décroissant à chaque pas (mesuré monotone True/True) ET la bosse centrée fuit MOINS : |S₆₀/S₀ − 0.996163074406081| ≤ 1e-9 — lissage sans création, fuite par les seuls bords |

**Indices** :
1. « Recopie pas_diffusion du Ch. 3 TELLE QUELLE : s = np.array(u, dtype=float).copy() puis s[1:-1] = u[1:-1] + r*(u[:-2] − 2.0*u[1:-1] + u[2:]) — les bords de s restent ceux de u (copiés). »
2. « evolue_diffusion(u0, r, n) : u = np.array(u0, dtype=float) puis for _ in range(int(n)): u = pas_diffusion(u, r) — rend le tableau final ; pas de raccourci analytique ici, c'est le schéma qui travaille. »
3. « Le bilan : ΔS = S(u_nouveau) − S(u_avant) doit valoir −r*(u_avant[1] + u_avant[-2]) — perte_bord PREND l'état AVANT le pas ; si ton écart décolle, vérifie que tu sum sur TOUT le tableau (bords compris). »

### Leçon 3 — « Le facteur d'amplification : von Neumann rend la frontière analytique »

**Théorie (~190 mots)** : au Ch. 3, la frontière de stabilité avait été TROUVÉE à la main (bisection : r* ≈ 0.5007 à J = 41). Ici elle se DÉMONTRE. L'idée de von Neumann : décompose la solution sur les modes de la grille (leçon 1) et regarde ce que UN pas fait à UN mode : si mode(p) = G·p, le mode k est MULTIPLIÉ par G à chaque pas — le facteur d'amplification. Le calcul : FTCS appliqué à sin(kπi/(N+1)) donne exactement u[j] + r·λ_k·u[j] avec λ_k = −4·sin²(β/2), β = kπ/(N+1) — d'où `facteur_amplification(r, β)` = 1 − 4r·sin²(β/2). Les repères au bit : G(0.25, π) = 0.0 PILE, G(0.5, π) = −1.0, G(0.5, 0) = 1.0, G(0.45, π/3) = 0.55, G(0.51, π) = −1.04 ; à r = 1/2 exactement, G = cos β (identité mesurée à 1.61e-16 sur cinq β). La frontière : |G| ≤ 1 pour tout β ⟺ r ≤ 1/2 — mesuré sur la grille N = 48 : max_k|G| = 0.9981508534753027 (r = 0.45), 0.9979453927503363 (r = 0.5, marginal), 1.037904300605343 (r = 0.51 : EXPLOSE). Et le chiffre se VÉRIFIE : `croissance_mode(k, r, n, N)` (amplitude du mode k après n pas, normalisée) == |G|ⁿ aux bits près — r = 0.45, k = 48, 60 pas : 1.3338252750273491e-06 vs |G|^60 = 1.3338252749897284e-06 (écart 3.8e-17) ; r = 0.51 : 6.424888183213657 vs 6.424888183213628 (écart 2.8e-14) ; marginal r = 0.5, 200 pas : 0.6627587905555776 vs 0.6627587905555766. Le pont Ch. 3 se referme : la bisection donnait r* ≈ 0.5007 parce que la frontière DISCRÈTE est r* = 1/(2·sin²(β_pire/2)) = 0.5007000294168192 à J = 41 — légèrement AU-DESSUS de 1/2 car sin²(β/2) < 1 pour le pire mode fini (à r = 0.5007 pile : G(β₄₁) = −0.9999998824972338, à peine dedans, contre cos(41π/42) = −0.9972037971811801 à r = 1/2).

**Consigne** : recopiez `mode_sin` et `pas_diffusion` (leçons 1-2) ; implémentez `facteur_amplification(r, beta)` — 1 − 4r·sin²(β/2) — et `croissance_mode(k, r, n, N)` — l'amplitude relative du mode k après n pas (via tes fonctions recopiées, PAS la formule |G|ⁿ : le test les compare).

**Départ** (`ch9_l3_depart.py`) : `mode_sin`, `pas_diffusion` à recopier, squelettes des DEUX fonctions, zone de tests locale (les cinq repères G, la croissance du mode 48 à r = 0.51).

**Grille de validation exacte** (6 tests ; mode_sin/pas_diffusion recopiés dans le harnais)
| Test | Critère |
|---|---|
| repères au bit | `facteur_amplification(0.25, π)` == 0.0 à 1e-15 près (mesuré 0.0 EXACT) ET G(0.5, π) == −1.0 (atol 1e-15) ET G(0.5, 0) == 1.0 ET G(0.45, π/3) == 0.55 (atol 1e-12) ET G(0.51, π) == −1.04 (atol 1e-12) — cinq ancres, une seule formule |
| identité cos β | à r = 0.5 : |G(0.5, β) − cos β| ≤ 1e-12 pour β ∈ {π/3, π/2, 2π/3, π·46/47, π·48/49} (mesuré max 1.6081226496766364e-16) — à la frontière, le schéma est une rotation de phase |
| frontière | max_k |facteur_amplification(r, π·k/49)| ≤ 1.0 pour r = 0.45 (mesuré 0.9981508534753027) ET r = 0.5 (mesuré 0.9979453927503363) ET > 1.0 pour r = 0.51 (mesuré 1.037904300605343, k = 48) — la frontière 1/2 SE LIT sur |G| |
| croissance == |G|ⁿ | `croissance_mode(48, 0.45, 60, 48)` == |G(0.45, β₄₈)|^60 à 1e-9 près (mesuré 1.3338252750273491e-06 vs 1.3338252749897284e-06, écart 3.8e-17) ET `croissance_mode(48, 0.51, 50, 48)` == |G|^50 à 1e-9 près (mesuré 6.424888183213657 vs 6.424888183213628) — la prédiction de von Neumann se vérifie AUX BITS |
| marginal r = 1/2 | `croissance_mode(48, 0.5, 200, 48)` ≤ 1.0 (mesuré 0.6627587905555776 == |−0.9979453927503363|^200 à 1e-15) — à la frontière exacte, rien n'explose jamais : le mode tourne et décroît d'un cheveu |
| pont Ch. 3 | r*_discret = 1/(2·sin²(41π/84)) == 0.5007000294168192 à 1e-12 près ET facteur_amplification(0.5007, 41π/42) > −1.0 (mesuré −0.9999998824972338) ET facteur_amplification(0.51, 41π/42) < −1.0 — la bisection du Ch. 3 (r* ≈ 0.5007 à J = 41) s'explique : le pire mode discret a sin²(β/2) < 1 (le message cite « la frontière discrète est légèrement au-dessus de 1/2 ») |

**Indices** :
1. « facteur_amplification(r, beta) = 1.0 − 4.0 * r * math.sin(beta / 2.0)**2 — le facteur 4 est STRUCTURANT : sin²(β/2) = (1 − cos β)/2, donc 4r·sin² = 2r·(1 − cos β) ; sans le 4, G(0.25, π) vaudrait 0.5 au lieu de 0. »
2. « croissance_mode(k, r, n, N) : p = mode_sin(k, N) ; u = p copié ; for _ in range(n): u = pas_diffusion(u, r) ; rend max|u| / max|p| — c'est la MESURE, pas la formule |G|ⁿ : le test compare les deux. »
3. « Le pont : la vraie frontière discrète est r* = 1/(2·sin²(β_pire/2)) — à J = 41, β_pire = 41π/42, r* = 0.5007000294168192 ≈ 0.5007 : la bisection du Ch. 3 avait TROUVÉ ce nombre sans le nommer. »
**Contrôle négatif A** : `facteur_amplification` SANS le facteur 4 (1 − 2r·sin²(β/2)) : faux G(0.25, π) = 0.5 contre vrai 0.0, faux G(0.45, π/3) = 0.775 contre vrai 0.55 — le message d'échec porte le mot **« AMPLIFICATION »**.

### Leçon 4 — « L'équation d'onde : le sauteur et son invariant d'énergie »

**Théorie (~190 mots)** : l'équation d'onde ∂²u/∂t² = c²·∂²u/∂x² a DEUX niveaux de temps : le sauteur (leapfrog) u^{n+1}[j] = 2u[j] − u^{n−1}[j] + C²·(u[j−1] − 2u[j] + u[j+1]), avec C = cΔt/dx (le nombre de Courant). `pas_onde(u_avant, u_actuel, C)` : premier essai — pulse [0, 0, 1, 0, 0] sur ses deux niveaux à C = 1 → [0, 1, −1, 1, 0] EXACTEMENT (le pic se scinde). La signature de l'onde : à C = 1, la solution SE TRANSLATE — la bosse gaussienne (grille 50 points, centre 24.5, σ = 3) lancée avec u¹ = u⁰ décalée d'une case revient EXACTEMENT décalée de 10 après 10 pas : u¹⁰[34] = g[24] = 0.9862071167439163 au bit près (écart global max 1.597257882834321e-06 = la queue g[40] absorbée par le bord fixe, u¹⁰[49] = 0.0 figé). Et elle CONSERVE l'énergie — mais PAS n'importe laquelle : la forme DÉCALÉE E = (dx/2Δt²)·[Σ(Δₜu)² + C²·Σ(Δₓu^{n+1}·Δₓuⁿ)] (cinétique au couple (n, n+1), potentielle en PRODUIT des différences spatiales des deux niveaux) est exacte : dérive mesurée 4.773959005888173e-15 sur 400 pas à C = 0.8, là où la forme « moyenne » (Σ(Δₓuⁿ)² + Σ(Δₓu^{n+1})²)/2 dérive 5.35e-2 — le test REJETTE la moyenne. La stabilité : ρ(C, β) = 1 si |2 − 4C²sin²(β/2)| ≤ 2 (c'est-à-dire C ≤ 1), sinon |a|/2 + √(a²/4 − 1) avec a = 2 − 4C²sin²(β/2) — mesuré ρ_pire = 1.0 à C = 0.8 ET C = 1.0 (tous k), 1.8709944668355825 à C = 1.05 (k = 48), et l'explosion se VOIT : max|u| = 9597116198.714191 après 100 pas à C = 1.05 (×9.7e9), 1.4622824790050466e+37 après 200. Symétrie : la bosse centrée reste un palindrome (miroir à 1.942890293094024e-15 sur 300 pas).

**Consigne** : implémentez `pas_onde(u_avant, u_actuel, C)` — le sauteur (bords de u_actuel recopiés) — et `rho_onde(C, beta)` — la racine de von Neumann du sauteur (branche |a| ≤ 2 → 1.0). `energie_onde(u_avant, u_actuel, dx, dt, C)` est FOURNIE COMPLÈTE dans le depart (la forme décalée — copiez-la, ne la réécrivez pas).

**Départ** (`ch9_l4_depart.py`) : `energie_onde` FOURNIE (forme décalée, docstring « l'invariant du sauteur est le PRODUIT des différences des deux niveaux »), `pas_diffusion` à recopier, squelettes des DEUX fonctions, zone de tests locale (le pulse scindé, la translation C = 1, la bosse qui explose à C = 1.05).

**Grille de validation exacte** (6 tests ; energie_onde recopiée du depart, définie dans le harnais)
| Test | Critère |
|---|---|
| pulse scindé | `pas_onde([0, 0, 1, 0, 0], [0, 0, 1, 0, 0], 1.0)` == (0.0, 1.0, −1.0, 1.0, 0.0) au bit près (allclose atol 1e-15, array_equal attendu) — le pic se scinde en +1/−1 |
| translation C = 1 | bosse g (50 points, centre 24.5, σ = 3), u¹ = u⁰ décalée d'une case, 10 pas à C = 1 : |u¹⁰[34] − g[24]| ≤ 1e-15 (mesuré 0.0 : 0.9862071167439163 au bit) ET max|u¹⁰ − shift₁₀| ≤ 2e-06 (mesuré 1.597257882834321e-06 : la queue g[40] absorbée par le bord) ET u¹⁰[49] == 0.0 — l'onde se TRANSLATE, la chaleur s'APLANIT |
| ρ von Neumann | `rho_onde(0.8, β)` == 1.0 pour β ∈ {π/3, π/2, 2π/3, π·48/49} ET idem à C = 1.0 ET rho_onde(1.05, π·48/49) == 1.8709944668355825 à 1e-12 près — la frontière C ≤ 1 rend ρ = 1 EXACTEMENT |
| invariant (forme décalée) | bosse centrée, C = 0.8 (dt = 0.8·dx, dx = 1/49, u¹ = u⁰), 400 pas : max|E/E₀ − 1| ≤ 1e-12 (mesuré 4.773959005888173e-15, E₀ = 7.137923104806681) — l'invariant du sauteur est le PRODUIT des différences des deux niveaux |
| forme « moyenne » rejetée | la MÊME trajectoire évaluée avec la forme moyenne (cinétique n, potentielle moyennée) : max|E_m/E₀m − 1| > 1e-3 (mesuré 0.053524130370448564) — le test DISTINGUE les deux formes (le message cite « le produit Δₓu^{n+1}·Δₓuⁿ ») |
| explosion + miroir | C = 1.05, 100 pas : max|u| > 1e9 (mesuré 9597116198.714191, ×9.7e9) ET la bosse centrée à C = 0.8 reste palindrome 300 pas : max|u_n − miroir(u_n)| ≤ 1e-12 (mesuré 1.942890293094024e-15) — à C ≤ 1 la symétrie est conservée, à C > 1 tout déborde |

**Indices** :
1. « pas_onde(u_avant, u_actuel, C) : s = copie de u_actuel puis s[1:-1] = 2.0*u_actuel[1:-1] − u_avant[1:-1] + C**2 * (u_actuel[:-2] − 2.0*u_actuel[1:-1] + u_actuel[2:]) — DEUX niveaux en entrée, bords de u_actuel recopiés. »
2. « rho_onde(C, beta) : a = 2.0 − 4.0*C*C*sin(beta/2)**2 ; si abs(a) <= 2.0 rends 1.0, sinon abs(a)/2.0 + sqrt(a*a/4.0 − 1.0) — la racine ≥ 1 du polynôme du sauteur. »
3. « La translation C = 1 exige le BON départ : u1 = np.zeros_like(u0) ; u1[1:-1] = u0[:-2] (décalé d'UNE case) — puis 10 pas ; si ta bosse repart en arrière, tes deux niveaux sont inversés dans pas_onde. »

### Leçon 5 — « La chaleur en 2D : le laplacien en croix »

**Théorie (~180 mots)** : en 2D, l'équation de la chaleur devient ∂u/∂t = κ∇²u avec le LAPLACIEN ∇²u = ∂²u/∂x² + ∂²u/∂y², discrétisé en CROIX (stencil à 5 points) : (u[i−1,j] + u[i+1,j])/dx² + (u[i,j−1] + u[i,j+1])/dy² − 2(1/dx² + 1/dy²)·u[i,j]. À la main sur la plaque u4 = [[0,0,0,0],[0,1,2,0],[0,3,4,0],[0,0,0,0]] avec dx = dy = 0.5 : l'intérieur vaut (4.0, −12.0, −28.0, −44.0) EXACTEMENT (ravel ligne-major). Les modes propres se factorisent : sin(2πi/47)·sin(3πj/47) sur la grille 46×46 (dx = dy = 1) a λ = −(4·sin²(2π/94) + 4·sin²(3π/94)) = −0.057921613617266166 (écart mesuré 1.97e-15) — et la croix est ISOTROPE par le calcul : lap(uᵀ) == lap(u)ᵀ à 0.0 près. `pas_chaleur_2d(u, rx, ry)` = u + rx·(lap X) + ry·(lap Y), vectorisé — identique à la boucle à 0.0 près. Le bilan de masse se généralise : ΔS = −(rx·Σ bords haut/bas + ry·Σ bords gauche/droite), mesuré à 1.6986412276764895e-14 sur 100 pas (rx = ry = 0.2, bosse 46×46 centrée 23.5 σ = 3 : S₀ = 56.54866776461474 → S₁₀₀/S₀ = 0.996831334667279). Et la CONDITION : chaque direction impose r_x ≤ 1/2 ET r_y ≤ 1/2, mais le schéma 2D est PLUS EXIGEANT : la vraie frontière pratique est rx + ry ≤ 1/2. Mesuré sur 200 pas : rx = ry = 0.25 (somme 1/2, marginal) → max|u| = 0.08219420427649718, la bosse s'APLANIT ; rx = ry = 0.3 (somme 0.6) → max|u| = 12358179194.142311, EXPLOSE.

**Consigne** : implémentez `laplacien_2d(u, dx, dy)` — le stencil en croix, bords recopiés (copie puis slicing 2D) — et `pas_chaleur_2d(u, rx, ry)` — un pas FTCS 2D vectorisé (AUCUNE boucle sur i/j).

**Départ** (`ch9_l5_depart.py`) : `pas_diffusion` à recopier (pour comparer 1D/2D), squelettes des DEUX fonctions, zone de tests locale (le laplacien à la main sur u4, la bosse 2D qui s'aplanit à rx = ry = 0.25).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| croix à la main | `laplacien_2d(u4, 0.5, 0.5)` intérieur ravel == (4.0, −12.0, −28.0, −44.0) à 1e-12 près ET bords == entrée au bit (array_equal sur les 12 cases de bord) — le stencil 2D recopie le cadre |
| mode propre 2D | mode (2, 3) sur 46×46 (dx = dy = 1, pad 1) : max|lap − λ·u| ≤ 1e-12 avec λ = −(4·sin²(2π/94) + 4·sin²(3π/94)) (mesuré λ = −0.057921613617266166, écart 1.97e-15) — les modes 2D SE FACTORISENT |
| isotropie de la croix | sur la bosse 2D : max|laplacien_2d(uᵀ, 1, 1) − laplacien_2d(u, 1, 1)ᵀ| ≤ 1e-12 (mesuré 0.0 EXACTEMENT) — échanger x et y n'échange RIEN : la croix traite les deux axes de la même façon |
| vectorisé == boucle | `pas_chaleur_2d(u, 0.2, 0.2)` == double boucle i/j à 0.0 près (allclose atol 1e-15, mesuré 0.0) sur la bosse 46×46 — même grouping d'expression, autre écriture |
| bilan 2D | bosse 46×46 (centre 23.5, σ = 3), rx = ry = 0.2, 100 pas : max|ΔS − (−rx·Σ(haut+bas) − ry·Σ(gauche+droite))| ≤ 1e-12 (mesuré 1.6986412276764895e-14) ET |S₁₀₀/S₀ − 0.996831334667279| ≤ 1e-9 (mesuré S₀ = 56.54866776461474) — la masse ne fuit que par l'ANNEAU de bord |
| frontière rx + ry ≤ 1/2 | rx = ry = 0.25, 200 pas : max|u| ≤ 0.5·max₀ (mesuré 0.08219420427649718 vs max₀ = 0.9726044771163483 : s'APLANIT) ET rx = ry = 0.3, 200 pas : max|u| > 1e6 (mesuré 12358179194.142311 : EXPLOSE) — la condition 2D est PLUS DURE que la 1D (le message cite « rx + ry ≤ 1/2 ») |

**Indices** :
1. « laplacien_2d(u, dx, dy) : w = copie de u puis w[1:-1, 1:-1] = ((u[:-2, 1:-1] + u[2:, 1:-1]) / dx**2 + (u[1:-1, :-2] + u[1:-1, 2:]) / dy**2 − 2.0 * (1.0/dx**2 + 1.0/dy**2) * u[1:-1, 1:-1]) — le cadre de w reste celui de u. »
2. « pas_chaleur_2d(u, rx, ry) : s = copie puis s[1:-1, 1:-1] = u[1:-1, 1:-1] + rx*(u[:-2, 1:-1] − 2.0*u[1:-1, 1:-1] + u[2:, 1:-1]) + ry*(u[1:-1, :-2] − 2.0*u[1:-1, 1:-1] + u[1:-1, 2:]) — PAS de boucle : le slicing 2D fait tout. »
3. « Le bilan 2D : prevu = -(rx * (avant[1, 1:-1].sum() + avant[-2, 1:-1].sum()) + ry * (avant[1:-1, 1].sum() + avant[1:-1, -2].sum())) — l'anneau : les DEUX lignes intérieures de bord et les DEUX colonnes (sans recouvrir les coins, qui ne bougent jamais). »

### Mini-défi — « Le diagnostic CFL complet : deux schémas, une seule loi »

**L'histoire** : la chaleur et l'onde ont défilé côte à côte — même grille (50 points, dx = 1/49), même bosse gaussienne (centre 24.5, σ = 3, bords nuls), deux DESTINS. Il reste à assembler le RAPPORT DE DIAGNOSTIC complet : en un seul appel, faire tourner les DEUX schémas n pas et rendre le tableau de bord de von Neumann de chacun — g_pire, amplitude finale, énergie de l'onde, verdict.

**Consigne** : recopiez `pas_diffusion` (Ch. 3), `pas_onde`, `rho_onde` et `energie_onde` (leçon 4) ; implémentez `diagnostic_cfl(r=R_DEFI, C=C_DEFI, n_pas=N_PAS_DEFI)` (constantes IMPOSÉES au niveau du module : R_DEFI = 0.45, C_DEFI = 0.9, N_PAS_DEFI = 200, NX_DEFI = 48, SIGMA_DEFI = 3.0 — grille de NX_DEFI + 2 = 50 points, dx = 1/(NX_DEFI + 1), bosse exp(−(i − 24.5)²/(2·3²)) bords nuls). Renvoie le dictionnaire de DIX clés :

```python
resultat = {
    "r":                 …,  # le r demandé
    "C":                 …,  # le C demandé
    "n_pas":             …,  # le nombre de pas demandé
    "g_pire_chaleur":    …,  # max_k |1 − 4r·sin²(kπ/49)| sur k = 1..48
    "g_pire_onde":       …,  # max_k rho_onde(C, kπ/49) sur k = 1..48
    "amplitude_chaleur": …,  # max|u_chaleur| / max|u₀| après n_pas
    "amplitude_onde":    …,  # max|u_onde| / max|u₀| après n_pas
    "energie_onde":      …,  # E_fin / E₀ (energie_onde, forme décalée)
    "verdict_chaleur":   …,  # "stable" si r ≤ 0.5 sinon "instable"
    "verdict_onde":      …,  # "stable" si C ≤ 1.0 sinon "instable"
}
```

**Théorie (~175 mots)** : les dix cases racontent la MÊME expérience vue par deux schémas. À R = 0.45, C = 0.9, 200 pas : u₀ a S₀ = 7.519884823892993 et max₀ = 0.9862071167439163. La CHALEUR s'aplanit et fuit : amplitude finale 0.2201342535454952 (max 0.21709796748567706 au centre, fin_chaleur[41] = 0.09298359912833389), g_pire = 0.9981508534753027 < 1 — verdict "stable". L'ONDE se translate : amplitude 0.5020217357794143, le pic est arrivé à l'index 41 (fin_onde[41] = 0.4950974085857923 — la bosse est partie vers la droite, fin_onde[24] = 3.5832102532630896e-05 : le centre d'origine est VIDE), g_pire = 1.0 EXACT (C ≤ 1), E_fin/E₀ = 1.0000000000000009 — verdict "stable". Le MIROIR C = 1.05 (les mêmes 200 pas) : g_pire_onde = 1.8709944668355825, amplitude 1.4827336511552984e+37, verdict "instable" — et g_pire_chaleur IMMUABLE (0.9981508534753027 : la chaleur n'a RIEN vu). Et l'inverse : à r = 0.51, c'est la chaleur qui passe g_pire = 1.037904300605343 > 1 (verdict "instable") pendant que l'onde reste "stable" à C = 0.9. Les deux conditions NE SE MÉLANGENT PAS : r ≤ 1/2 pour la parabole, C ≤ 1 pour l'hyperbole.

**Grille de validation exacte** (8 tests ; ORACLE indépendant : les dix valeurs recalculées par la suite via les fonctions recopiées puis via les formules directes de von Neumann)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 10 clés {"r", "C", "n_pas", "g_pire_chaleur", "g_pire_onde", "amplitude_chaleur", "amplitude_onde", "energie_onde", "verdict_chaleur", "verdict_onde"}, toutes non None ; verdicts de type str |
| écho des paramètres | res["r"] == 0.45, res["C"] == 0.9, res["n_pas"] == 200 (au bit pour les floats : == exact) — le diagnostic RENVOIE ce qu'on lui demande |
| g_pire chaleur | res["g_pire_chaleur"] == 0.9981508534753027 à 1e-12 près (max_k |1 − 4·0.45·sin²(kπ/49)|, k = 1..48) — strictement < 1 |
| g_pire onde | res["g_pire_onde"] == 1.0 à 1e-12 près (rho_onde(0.9, kπ/49) = 1.0 pour tout k : C ≤ 1) — la frontière donne EXACTEMENT 1 |
| amplitudes | res["amplitude_chaleur"] == 0.2201342535454952 à 1e-9 près ET res["amplitude_onde"] == 0.5020217357794143 à 1e-9 près — l'aplanissement (×0.22) contre la translation (×0.50 : la bosse a quitté son centre, fin_onde[24] ≈ 3.6e-05) |
| énergie + verdicts | res["energie_onde"] == 1.0000000000000009 à 1e-9 près ET res["verdict_chaleur"] == "stable" ET res["verdict_onde"] == "stable" (chaînes EXACTES, minuscules) |
| miroir C = 1.05 | diagnostic_cfl(0.45, 1.05, 200) : res["g_pire_onde"] == 1.8709944668355825 à 1e-9 près ET res["amplitude_onde"] > 1e30 (mesuré 1.4827336511552984e+37) ET res["verdict_onde"] == "instable" ET res["g_pire_chaleur"] == 0.9981508534753027 à 1e-9 près (IMMUABLE) ET res["verdict_chaleur"] == "stable" — l'instabilité de l'onde ne CONTAMINE pas la chaleur |
| croisement r = 0.51 | diagnostic_cfl(0.51, 0.9, 200) : res["g_pire_chaleur"] == 1.037904300605343 à 1e-9 près ET res["verdict_chaleur"] == "instable" ET res["verdict_onde"] == "stable" — la réciproque : chaque schéma a SA condition (le message cite « r ≤ 1/2 et C ≤ 1 ne se mélangent pas ») |

**Console de succès** : « Chapitre 9 validé 🎉 — le diagnostic CFL est complet : à r = 0.45, C = 0.9, 200 pas, la CHALEUR s'aplanit (amplitude 0.2201342535454952, g_pire = 0.9981508534753027 < 1) et FUIT par les bords, l'ONDE se translate (pic à l'index 41, amplitude 0.5020217357794143, g_pire = 1.0 exact, E/E₀ = 1.0000000000000009). Le miroir C = 1.05 fait bondir l'onde à 1.48e+37 sans toucher la chaleur, et à r = 0.51 c'est la chaleur qui casse (g_pire = 1.037904300605343) pendant que l'onde tient : deux schémas, deux conditions — r ≤ 1/2 et C ≤ 1 ne se mélangent pas. Prochaine étape : le Ch. 10 — Équation de Schrödinger dépendante du temps (1D). »

**Console d'échec (défi)** : « le verdict ne colle pas à la frontière : verdict_onde = "stable" si C ≤ 1.0 SINON "instable" — pas "si C ≤ 1.05", pas "si rho < 1.05". Si ton miroir C = 1.05 renvoie "stable", ton seuil est élargi ou ton g_pire_onde a été ÉCRASÉ à 1.0 : recalcule-le avec rho_onde sur la plage k = 1..48 (à C = 1.05 il vaut 1.8709944668355825, pas 1.0) — le message porte le mot CFL. » ; « les amplitudes ne se recoupent pas : amplitude_chaleur = max|u_fin|/max|u₀| sur la grille 50 points (dx = 1/49, bosse centre 24.5 σ = 3 bords nuls) après n_pas — si ton onde reste au centre (fin_onde[24] ≫ 1e-05), tes niveaux u_avant/u_actuel sont inversés dans pas_onde, ou tu as fait n_pas + 1 pas. »

**Indices** :
1. « Recopie tes outils : pas_diffusion (Ch. 3), mode_sin (leçon 1), pas_onde + energie_onde (leçon 4) — diagnostic_cfl ne réinvente RIEN : la bosse u₀ = np.exp(-0.5*((np.arange(NX_DEFI+2) − (NX_DEFI+1)/2.0)**2)/SIGMA_DEFI**2) puis u0[0] = u0[-1] = 0.0. »
2. « Les g_pire sont des MAX sur k = 1..NX_DEFI : g_pire_chaleur = max(abs(1.0 − 4.0*r*sin(math.pi*k/(NX_DEFI+1.0)/2.0)**2) for k in range(1, NX_DEFI+1)) ; g_pire_onde = max(rho_onde(C, …) for k in …) — la plage COMPLÈTE, pas k = 1 seul. »
3. « Les verdicts sont des CHAÎNES figées : "stable" si r <= 0.5 sinon "instable" (idem C <= 1.0) — pas d'autre formulation : le test compare les chaînes exactes. »

## 3. Labo « Diffusion thermique 2D en direct » (`labo_type: "diffusion2d"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-8 : jamais le code de l'apprenant). Débloqué à la **leçon 5** (`estDeverrouillee("l5")`). Worker inchangé (aucune branche Python nouvelle — tout le contenu du chapitre reste NumPy réel pur).

**Contrôles (inspecteur — `#inspecteur-9`)** :
| Contrôle | Bornes / valeurs | Effet |
|---|---|---|
| r (curseur `r-diff2d-r`) | [0.05, 0.49], pas 0.01, défaut 0.20 | rx = ry = r — le pas de diffusion 2D ; au-delà de 0.25+0.25 le verdict se retourne |
| vitesse (curseur `r-diff2d-vitesse`) | [1, 30], pas 1, défaut 6 | pas de schéma PAR image (la boucle rAF en enchaîne « vitesse ») |
| pinceau σ (curseur `r-diff2d-pinceau`) | [1.0, 8.0], pas 0.1, défaut 3.2 | largeur du pinceau de peinture (gaussienne de peinture) |
| isolignes (case `cb-diff2d-iso`, défaut ON) | superpose les isolignes {0.05, 0.15, 0.35, 0.65, 0.9} du max courant | rendre visible le « front » de diffusion |
| bouton `btn-diff2d-reset` (« Repartir de la source », class "bouton micro") | réinitialise la grille à la source gaussienne σ = 3.2 au centre | retour à l'état initial propre |

**Noyau unique (JS, référence — tout est original, mêmes conventions que les leçons)** :
- **grille 64×48** (64 colonnes × 48 lignes, stockée ligne-major `lab9.grille[j][i]`, NON persistée — module vivant, réinitialisée à chaque entrée dans le labo) ; **source** : gaussienne `Math.exp(-(((i-32)**2 + (j-24)**2) / (2*3.2*3.2)))` au centre (colonne 32, ligne 24) par AFFECTATION de cellule, **bords froids** (lignes 0/47, colonnes 0/63 maintenus à 0 — Dirichlet) ; repères au pont Python↔JS : f0[24, 32] = 1.0, f0[24, 33] = f0[24, 31] = 0.9523447998951764, f0[25, 24] = 0.0418431102595916, f0[0, 32] = 0.0.
- **noyau `pasChaleur2D`** : miroir bit-exact du stencil NumPy avec le MÊME groupement d'expression : `s[i][j] = u[i][j] + rx*(u[i-1][j] - 2*u[i][j] + u[i+1][j]) + ry*(u[i][j-1] - 2*u[i][j] + u[i][j+1])` (bords recopiés) — ancres f₁₂₀ à r = 0.20, 120 pas : S/S₀ = 0.9956538486548213 (sommes en boucle ligne-major), max = 0.17545106456532542 (max/max₀ = 0.17545106456532542, max₀ = 1.0), argmax (ligne 24, colonne 32), min = 0.0 ; bilan anneau : max|ΔS − (−r·anneau)| = 6.163584528344926e-13 (référence Python en BOUCLES + math.exp). **Pont mesuré (`tools/pont_labo9.py`, 2026-11-11)** : le NOYAU JS est bit-exact — nourri de f₀ identique, la référence Python en boucles reproduit f₁₂₀ à 3072/3072 cellules bit-identiques, et les sommes S₀ = 64.33981754545957, S₁₂₀ = 64.06018696088582 (S/S₀ = 0.9956538486548213) ainsi que le bilan anneau (6.163584528347253e-13 des DEUX côtés) sont bit-identiques bout-en-bout ; le SEUL résidu est la libm exp elle-même : Math.exp (V8) ≠ math.exp (glibc) sur 38/422 arguments distincts (≤ 1 ulp rel., pire 1.9465956286004812e-16, dès l'argument 0.9765624999999998 → cellule visible 0.37660345071088047), ce qui borne l'écart bout-en-bout à ≤ 2 ulp par cellule (f₁₂₀ : pire rel. 4.730214394957163e-16) et met le max JS à 1 ulp au-dessus de l'ancre Python (0.17545106456532544) — l'ancre de référence reste celle mesurée côté Python ; la console du labo affiche S/max à 6 décimales, identiques des deux côtés.
- **boucle rAF** : NOUVELLE (aucune boucle rAF n'existait — les labos Ch. 1-8 redessinent sur événement) ; auto-terminée si `laboType() !== "diffusion2d"` ; relancée par le dispatch de `dessiner()` ; chaque image enchaîne `etat.labo9.vitesse` pas du schéma puis rend.
- **peinture au glisser** : pointer events (pointerdown/pointermove/pointerup) filtrés par `laboType()` ; chaque cellule survolée prend `valeur = max(courant, exp(-((di² + dj²)/(2·σ²))))` (le pinceau ne fait qu'AJOUTER de la chaleur, gaussien, σ = `etat.labo9.pinceau`) ; bords toujours maintenus à 0 après peinture.
- **rendu (canvas 640×430, zone principale)** : la grille 64×48 rendue en cellules ~10 px ; **colormap** noir `#0b0d12` → bleu profond → `#6fb7ff` → ocre `#c9a53a` → orange `#ffa552` → blanc chaud `#ffe8c8`, seuils RELATIFS au max courant (pas à 1 : la plaque refroidie reste lisible) ; **isolignes** (case ON) par traits d'arêtes entre cellules de part et d'autre du seuil {0.05, 0.15, 0.35, 0.65, 0.9}·max, en tireté gris.
- **console pédagogique (bloc D)** : S (somme, boucle ligne-major), max, pas cumulés, r courant, **verdict 2D en direct** (rx + ry ≤ 1/2 — affiché « stable (rx + ry = 0.40 ≤ 0.50) » ou « instable (rx + ry = 0.60 > 0.50) »), et le **bilan de perte** : perte mesurée ΔS vs r×anneau (l'écart, attendu ~1e-13) — la même comptabilité que la leçon 5, en direct.
- **état** : `etat.labo9 = { r: 0.20, vitesse: 6, pinceau: 3.2, iso: true }` (défauts) ; la GRILLE n'est PAS persistée.

⚠️ Cas extrêmes couverts : r = 0.49 (instable : la plaque explose visiblement, le verdict le dit), vitesse = 30 (30 pas/image — la plaque s'uniformise en quelques secondes), peinture sur les bords (ré-imposés à 0), max = 0 (grille toute froide : colormap et isolignes dégénèrent proprement, aucune NaN — division gardée sous max ≥ 1e-12) ; les labos Ch. 1-8 restent intacts et récupérables.

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 9, titre: "Équations aux dérivées partielles", json: "../content/lecons_ch09.json", labo: "diffusion2d" }`.
- SOURCES : ajout de `r.wiki-chaleur`, `r.wiki-ondes`, `r.wiki-diff-finies`, `r.wiki-cfl`, `r.wiki-conduction` (les quatre `r.fdmbook`, `r.mit-18336`, `r.numerical-tours`, `r.scilectures` déjà définis au Ch. 3).
- État : `etat.labo9 = { r: 0.20, vitesse: 6, pinceau: 3.2, iso: true }` (défauts dans `chargerEtat`).
- `majModesLabo()` à 9 voix : un seul `#inspecteur-N` visible ; message de déblocage « dès la leçon 5 ».
- `dessiner()` : dispatch `diffusion2d` → `dessinerDiffusion2D()` (qui (re)lance la boucle rAF bornée).
- `initLabo9()` : cache les contrôles, greffe `input`/`change` + peinture (pointerdown/pointermove/pointerup, filtrés par laboType) + bouton reset, restauration depuis `etat.labo9`.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-9` après `#inspecteur-8` (curseurs `r-diff2d-r` (0.05–0.49, pas 0.01, défaut 0.20), `r-diff2d-vitesse` (1–30, pas 1, défaut 6), `r-diff2d-pinceau` (1.0–8.0, pas 0.1, défaut 3.2), case `cb-diff2d-iso`, bouton `btn-diff2d-reset`, note `.labo-note` « le verdict 2D (rx + ry ≤ 1/2) et le bilan de perte s'affichent en direct ; la peinture ajoute de la chaleur, les bords restent froids ») ; pied de page « Étape 12 : 9 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-9` (marge/label/range ; règle `#inspecteur-9 label { grid-template-columns: 9em 1fr; }` pour les libellés longs).

## 5. Critères d'acceptation Étape 12 (code)

1. Le chapitre 9 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 8.
2. Les 5 leçons jouables : départs, sandbox, ancres déterministes DEVANT NUMPY RÉEL (modes au bit, d2 à la main, bilan de masse 1.9e-15, G(0.25, π) = 0.0 pile, croissances == |G|ⁿ aux bits près, translation u¹⁰[34] = g[24] au bit, invariant 4.77e-15 sur 400 pas, explosion 9.6e9 à 100 pas, frontière 2D 0.25 s'aplanit / 0.3 explose), messages pédagogiques conditionnels (le facteur SANS le 4 raté par les repères G, la forme « moyenne » de l'énergie ratée par sa dérive 5.35e-2, le sauteur aux niveaux inversés raté par la translation, le verdict à seuil élargi raté par le miroir C = 1.05).
3. Laboratoire « Diffusion thermique 2D en direct » : grille 64×48 animée en JS pur (noyau miroir bit-exact, boucle rAF bornée au type diffusion2d), source gaussienne σ = 3.2 au centre par affectation, bords froids ; peinture au glisser (pinceau gaussien σ réglable 1.0–8.0, défaut 3.2) ; curseurs r ∈ [0.05, 0.49] (0.01, défaut 0.20), vitesse ∈ [1, 30] (défaut 6) ; case isolignes (ON) ; bouton « Repartir de la source » ; colormap noir→bleu→#6fb7ff→ocre→orange→blanc chaud relative au max ; console S/max/pas/r, verdict 2D (rx + ry ≤ 1/2), bilan perte mesurée vs r×anneau ; les labos Ch. 1-8 restent intacts et récupérables.
4. `python3 tools/selftest_ch09.py` : 100 % des tests avec les références + 2 contrôles négatifs probants (« AMPLIFICATION » sur la leçon 3 — un facteur d'amplification SANS le facteur 4 (le message de l'échec porte le mot « AMPLIFICATION ») ; « CFL » sur le défi — un diagnostic à seuil élargi C ≤ 1.05 / g_pire_onde écrasé à 1.0).
5. Pont Python↔JS du labo (`tools/pont_labo9.py`, exit 0) : noyau bit-exact PROUVÉ (f₀ identique nourrie à la référence Python en boucles → f₁₂₀ 3072/3072 cellules bit-identiques), sommes ligne-major S₀/S₁₂₀ + bilan anneau bit-exacts bout-en-bout, ancres f₀ visibles bit-exactes ; résidu mesuré = libm exp (38/422 arguments, ≤ 1 ulp, borné ≤ 2 ulp par cellule) documenté — l'ancre max (0.17545106456532542) reste celle mesurée côté Python.
6. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 9 (les 5 nouveaux ids HTTP 200 au 2026-11-11, titres conformes).
7. Aucune graine aléatoire dans le contenu du chapitre (conditions initiales = formules exactes, verdicts = seuils calculés ; la « peinture » du labo est un geste souris, pas un tirage).
8. Total du prototype après Étape 12 : **332 tests unitaires** (294 + 38 du Ch. 9) + **17 contrôles négatifs probants** (15 + 2).
