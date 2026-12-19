# SPEC_CH10.md — Spécification fonctionnelle et pédagogique : Chapitre 10 « Équation de Schrödinger dépendante du temps (1D) »

> **Statut** : spécification Étape 13 (cycle par chapitre). Conventions globales, wireframe A/B/C/D et contrat d'exécution : `SPEC_CH01.md` §1-4 ; pattern de leçon/JS-état/labo : `SPEC_CH02.md` §3-5, `SPEC_CH03.md` §5 (labo JS découplé), `SPEC_CH04.md` §3 (deltas d'intégration), `SPEC_CH07.md` (réemploi du harnais `_chk`/`_msg`, ancres à la leçon n = 1 + oracles), `SPEC_CH09.md` (labo animé en rAF + pont Python↔JS). Ce fichier décrit le **delta** du Chapitre 10 — premier chapitre quantique DYNAMIQUE, adossé au d² discret du Ch. 9 (la grille est déjà là) et au complexe du Ch. 8 (amplitudes, ⟨·⟩). Unités naturelles ħ = m = 1 TOUT LE CHAPITRE.
> **Traçabilité** : `r.wiki-schrodinger`, `r.wiki-paquet`, `r.wiki-tunnel`, `r.wiki-cn`, `r.wiki-thomas`, réutilisés `r.mit-804`, `r.fdmbook`, `r.compphysics`, `r.scilectures` — voir `INTEGRATION.md` §Chapitre 10.
> **Mission (ligne 64)** : « Ch. 10 : Équation de Schrödinger dépendante du temps (1D). *Labo : propagation d'un paquet d'onde gaussien, puits de potentiel et effet tunnel à travers une barrière.* »

---

## 1. Tableau de bord du chapitre

| Champ | Valeur |
|---|---|
| Objectif | « À la fin du chapitre : simuler l'équation de Schrödinger DÉPENDANTE DU TEMPS en 1D (unités ħ = m = 1) et vivre l'effet tunnel. La FONCTION D'ONDE est un vecteur complexe sur une grille (paquet gaussien modulé, bords nuls puis normalisé : Σ|ψ|²·dx = 1 à 1e-16 près). L'HAMILTONIEN Ĥ = le d² discret du Ch. 9 retourné : H = diag(2a + V) ± a hors-diagonales, a = 1/(2dx²) — tridiagonal EXACT, réel symétrique quel que soit V, valeurs propres ~ n²π²/2L² (E₁ = 0.012092942700308043, erreur relative max sur n = 1..10 = 0.02758225117971894 : la grille raide n'a pas les modes exacts). L'ÉVOLUTION a DEUX voix : (a) SANS pas — décomposition spectrale np.linalg.eigh, ψ(t) = vecs @ (e^(−iE·t)·(vecs†ψ₀)) : UN appel, norme et énergie conservées à ~1e-15 (dérive ≤ 7.216449660063518e-15, rotation de mode e^(−iE·t) au bit 3.7238012298709097e-16) ; (b) PAR PAS — Euler explicite est IMPOSSIBLE (chaque mode est amplifié par √(1 + E²Δt²) : fermée (1 + E²Δt²)^(n/2) vérifiée à 1.78e-15, explosion réelle 2.08e+121 à 300 pas via la contamination d'arrondi au taux du pire mode λ_max = 4a), donc Crank-Nicolson UNITAIRE PAR CONSTRUCTION (A = I + iΔtH/2, B = A† car off_c imaginaire pur), résolu par l'algorithme de Thomas en O(N) (Thomas == np.linalg.solve à 9.03e-15, dérive de norme ≤ 2.09e-14 sur 400 pas). LA BARRIÈRE : transmission analytique à DEUX branches (E < V₀ : sinh — tunnel, T = 0.020970088195902833 à E = 0.5/V₀ = 2.5/a = 1.2 ; E > V₀ : sin — réflexion partielle, T = 0.2192927164467453 à E = 2) et T MESURÉ sur le paquet après évolution (0.2864232581200776 au scénario défi) — la comparaison JUSTE est T̄ = 0.2920297324995983, le T moyenné sur le spectre en p du paquet (|T mes − T̄| = 0.0056 ≤ 0.02, contre |T mes − T_an| = 0.067 : le gap de dispersion est LE piège). Le MIROIR : le puits (V₀ = −2.5) AUSSI réfléchit (R = 0.08392081507379756 ≥ 0.05). Le défi `diagnostic_tunnel` assemble tout en un dict de DIX clés avec verdicts figés ; le labo anime la propagation CN+Thomas en JS pur (complexes manuels re/im, division complexe identique des deux côtés du pont) » |
| Durée estimée | ≈ 3 h |
| Prérequis | Chapitre 9 validé ; le d² discret (leçon 1 du Ch. 9) est REPRIS (même opérateur, même normalisation 1/(2dx²) par côté — la matrice H est sa version signée) ; le complexe natif NumPy est supposé connu (Ch. 8) — NumPy pur (aucun module externe, ni scipy : np.linalg.eigh/solve et np.fft SONT NumPy) |
| Progression | 6 étapes (5 leçons + mini-défi) — barre ÷ 6 |
| Déblocage suivant | Le mini-défi débloque le Chapitre 11 (« Circuits quantiques » : portes de Pauli, Hadamard, CNOT, superposition, états de Bell / intrication) avec son labo « éditeur de circuit et histogramme des probabilités de mesure » |
| Temps d'exécution max | 2 s (le défi : deux évolutions spectrales 400² ~ 0.08 s chacune + oracles ; les leçons : eigh ≤ 300², boucles ≤ 400 pas — tout est ponctuel) |
| Graines aléatoires | **Aucune** : chaque condition initiale est un paquet gaussien à formule exacte, chaque évolution est un opérateur déterministe (eigh / Thomas), chaque verdict découle d'un seuil figé (T > 0.1, R ≥ 0.05) — jamais un tirage |
| Labo | « Paquet d'onde en direct » (`labo_type: "paquet"`), débloqué à la leçon 5 (`estDeverrouillee("l5")`) |

## 2. Progression

### Leçon 1 — « La fonction d'onde sur une grille »

**Théorie (~190 mots)** : l'état quantique d'une particule 1D est une fonction d'onde ψ(x) COMPLEXE — |ψ(x)|² est la densité de probabilité de la trouver en x, et la norme Σ|ψ|²·dx = 1 est le « il y a UNE particule quelque part ». Un paquet d'onde gaussien modulé : ψ(x) ∝ exp(−(x − x₀)²/(2σ₀²))·exp(i·p₀·x) — une bosse gaussienne centrée x₀, de largeur σ₀, dont la PHASE tourne au rythme p₀ (le paquet porte l'impulsion moyenne p₀ : E_c = p₀²/2 en unités ħ = m = 1). Sur la grille : x = i·dx (N points, dx = L/N), puis les DEUX BORDS sont NULS par clipping (la queue gaussienne y vaut ~1e-12 de masse — mesurée 2.7775559630072166e-12 à N = 100, 9.257039579324555e-13 à N = 300 : rien de physique n'est perdu) et le reste est NORMALISÉ : ψ ← ψ/√(Σ|ψ|²·dx). Mesuré (x₀ = 4, σ₀ = 0.8, p₀ = 1) : norme 0.9999999999999999 à N = 100 (dx = 0.2), 1.0 à N = 300 ; max|ψ| = 0.8397838885309666 à x = 4.0 exactement (N = 100), 0.8397838885305549 à N = 300 ; la phase au pic : arg = −2.2831853071795867 = p₀·x₀ = 4.0 rad ramené dans (−π, π] (théorie −2.2831853071795862). Et la FORME reste gaussienne : |ψ(x₀ ± 1)|/|ψ(x₀)| = exp(−1/(2σ₀²)) = 0.4578333617716143 DES DEUX CÔTÉS (la normalisation est une constante globale, elle ne déforme rien).

**Consigne** : implémentez `paquet_gaussien(x0, sigma0, p0, dx, N)` — le vecteur complexe de N points (x = i·dx, gaussienne modulée, bords nuls par clipping, normalisation Σ|ψ|²·dx = 1) — et `norme(psi, dx)` — √(Σ|ψ|²·dx), la norme physique du vecteur.

**Départ** (`ch10_l1_depart.py`) : squelettes des DEUX fonctions (la recette exacte en docstring : `np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x)`, clip, normalise), zone de tests locale (paquet N = 100 : norme, pic, phase ; la forme aux x₀ ± 1).

**Grille de validation exacte** (6 tests)
| Test | Critère |
|---|---|
| bords nuls au bit | `paquet_gaussien(4.0, 0.8, 1.0, 0.2, 100)` : `psi[0]` == 0.0 et `psi[-1]` == 0.0 EXACTEMENT (comparaison == sur les deux complexes) ET longueur 100 — les bords sont CLIPPÉS, jamais recalculés |
| norme unitaire | norme(psi, dx) == 1 à 1e-12 près pour N = 100 (mesuré 0.9999999999999999) ET N = 300 (mesuré 1.0) ET N = 77 (grille arbitraire, dx = 20/77) — la normalisation marche sur TOUTE grille |
| le pic | max|ψ| == 0.8397838885309666 à 1e-12 près ET placé à l'index 20 (x = 4.0 = x₀) pour N = 100 ; == 0.8397838885305549 à l'index 60 pour N = 300 — le pic ne bouge pas avec la résolution |
| la phase | arg(ψ à l'index 20) == −2.2831853071795867 à 1e-12 près (N = 100 ET N = 300), soit p₀·x₀ = 4.0 rad mod 2π — la phase porte p₀ |
| la forme gaussienne | |ψ(index de x₀+1)|/|ψ(pic)| == exp(−1/(2·0.8²)) = 0.4578333617716143 à 1e-12 près, à GAUCHE (x₀−1) ET à DROITE (x₀+1) — la normalisation ne déforme rien |
| norme d'un vecteur connu | `norme` sur un cas à la main : un delta normalisé (ψ[10] = 1/√dx, le reste 0) rend 1.0 à 1e-12 ET norme(np.ones(100), 0.2) == √20 == 4.47213595499958 à 1e-12 — la définition Σ|ψ|²·dx est bien celle-là |

**Indices** (après 2/4/6 échecs) :
1. « paquet_gaussien : i = np.arange(N), x = i·dx, g = np.exp(-((x - x0) ** 2) / (2.0 * sigma0 ** 2)) * np.exp(1j * p0 * x) — puis psi[0] = psi[-1] = 0.0 (CLIP, avant de normaliser). »
2. « La normalisation : psi = g / np.sqrt(np.sum(np.abs(g) ** 2) * dx) — Σ|ψ|²·dx doit valoir 1 : si ta norme vaut 1/dx ou √dx, tu as normalisé en norme EUCLIDIENNE (np.linalg.norm) au lieu de la norme PHYSIQUE. »
3. « La phase : psi[i] = |g[i]|·e^(i·p₀·x_i) — arg(ψ au pic) = p₀·x₀ ramené dans (−π, π] : 4.0 rad = −2.283185… Si ton arg vaut +4.0, tu as oublié le module 2π (np.angle le fait tout seul). »

### Leçon 2 — « L'Hamiltonien en matrice tridiagonale »

**Théorie (~190 mots)** : l'équation de Schrödinger dépendante du temps s'écrit i·∂ψ/∂t = Ĥ·ψ avec l'HAMILTONIEN Ĥ = −(1/2)·∂²/∂x² + V(x) (unités ħ = m = 1). Sur la grille, le d² discret du Ch. 9 (déjà écrit) donne la MATRICE : H = diag(2a + V) ± a hors-diagonales, avec a = 1/(2·dx²) — le −(1/2)·(ψ[j−1] − 2ψ[j] + ψ[j+1])/dx² devient a·ψ[j−1] − 2a·ψ[j] − a·ψ[j+1], retourné en diag(2a) − a hors-diagonales. À dx = 0.2 : a = 12.499999999999998, diag = 24.999999999999996 + V. Mesuré sur la boîte libre (V = 0, N = 100, L = 20) : la matrice est TRIDIAGONALE EXACTE (tout hors des trois diagonales vaut 0.0 au bit) et RÉELLE SYMÉTRIQUE (array_equal(H, H.T) — quel que soit V, la barrière comprise) ; np.linalg.eigvalsh rend des valeurs propres qui approchent la boîte infinie théorique E_n = n²π²/(2L²) : E₁ = 0.012092942700308043 contre 0.012337005501361697 (erreur relative 1.978e-2), E₂ = 0.04836007166014924, E₅ = 0.3017390064810784, erreur relative MAX sur n = 1..10 : 0.02758225117971894 — la grille raide n'a PAS les modes exacts de la boîte, c'est l'erreur O(dx²) du d² discret (la même famille que le Ch. 9 : plus dx est petit, plus les modes approchent). L'énergie MOYENNE du paquet de la leçon 1 : ⟨ψ₀|Ĥ|ψ₀⟩·dx = 0.8781986523059131 (le produit scalaire hermitien np.vdot — Ch. 8) : c'est le garde-fou de TOUT le chapitre, chaque schéma devra le conserver.

**Consigne** : implémentez `hamiltonien(V, dx)` — la matrice dense (N, N) : diag(2a + V), a = −a = hors-diagonales (une seule formule : `np.diag(2.0*a + V) + np.diag(np.full(N-1, -a), 1) + np.diag(np.full(N-1, -a), -1)`). La suite calcule les valeurs propres AVEC np.linalg.eigvalsh — vous, vous ne construisez que la matrice.

**Départ** (`ch10_l2_depart.py`) : `paquet_gaussien` et `norme` à recopier (leçon 1), squelette d'UNE fonction, zone de tests locale (a au bit, les trois premières valeurs propres sur la boîte libre, l'énergie moyenne du paquet).

**Grille de validation exacte** (6 tests ; paquet_gaussien/norme recopiés, définis dans le harnais)
| Test | Critère |
|---|---|
| structure au bit | H (N = 100, V = 0, dx = 0.2) : shape (100, 100), diag(H)[0] == 24.999999999999996 (2a + V[0]) à 1e-12, H[k, k+1] == H[k+1, k] == −12.499999999999998 à 1e-12 sur TOUTES les N−1 paires, a == 12.499999999999998 (via le hors-diagonale) — une seule constante a règne |
| tridiagonal EXACT | tout hors des trois diagonales == 0.0 exactement (array_equal sur le masque) — PAS de troisième bande fantôme (d² au-delà des voisins = matrice FAUSSE) |
| hermitienne | np.array_equal(H, H.T) pour V = 0 ET pour une barrière (V[60:65] = 1.0) — réel symétrique quel que soit V (le message cite « réel symétrique ») |
| boîte infinie | eigvalsh (harnais) sur H (V = 0, N = 100) : E₁ == 0.012092942700308043 à 1e-12 près ET E₂ == 0.04836007166014924 à 1e-12 ET E₅ == 0.3017390064810784 à 1e-9 — la boîte à deux murs |
| erreur O(dx²) | max sur n = 1..10 de |E_n − n²π²/(2L²)|/E_n^th ≤ 0.03 (mesuré 0.02758225117971894) — la grille approche, elle ne clone pas (le message cite « l'erreur O(dx²) ») |
| énergie du paquet | ⟨ψ₀|Ĥ|ψ₀⟩·dx == 0.8781986523059131 à 1e-9 près (paquet de la leçon 1, np.vdot hermitien) — l'énergie moyenne qui devra être CONSERVÉE aux leçons 3 et 4 |

**Indices** :
1. « hamiltonien(V, dx) : a = 1.0 / (2.0 * dx * dx) ; H = np.diag(2.0*a + V) + np.diag(np.full(N-1, -a), 1) + np.diag(np.full(N-1, -a), -1) — N = len(V) ; le "+2a" est déjà DANS la diagonale, ne l'ajoute pas deux fois. »
2. « np.diag(v, k) construit la bande k : k = +1 au-dessus, k = −1 en dessous — les DEUX bandes valent −a, PAS conj(−a) : H est réel, pas de conjugaison. »
3. « L'énergie moyenne : float(np.real(np.vdot(psi, H @ psi)) * dx) — np.vdot conjugue le PREMIER argument (Ch. 8) : c'est le produit scalaire hermitien. Si ton énergie est négative, tu as retourné le signe du Laplacien. »

### Leçon 3 — « Évolution SANS pas : décomposition spectrale »

**Théorie (~190 mots)** : l'équation i·dψ/dt = H·ψ se résout EXACTEMENT sans schéma : décompose ψ₀ sur les états propres de H (np.linalg.eigh rend les valeurs E_n et les vecteurs |n⟩), puis chaque composante tourne à SA fréquence : ψ(t) = Σ_n e^(−iE_n·t)·⟨n|ψ₀⟩·|n⟩ — UNE seule « évolution », zéro pas de temps, l'exactitude de l'algèbre linéaire. Mesuré (paquet de la leçon 1, boîte libre, N = 100) : la norme est conservée à 4e-16 près (1.0000000000000004 à t = 0, 1.0000000000000002 à t = 10 — eigh rend des vecteurs orthonormés au bit près) et l'énergie AUSSI : E₀ = 0.8781986523059131, |E(t) − E₀| ≤ 2.220446049250313e-15 (t = 1), 5.10702591327572e-15 (t = 4), 7.216449660063518e-15 (t = 10). Sur UN mode propre isolé la rotation est EXACTE : mode 3 (E = 0.1932531909180835), t = 2.5 : |⟨n|ψ(t)⟩ − e^(−iE_n·t)| = 3.7238012298709097e-16 — l'argument est −E_n·t mod 2π (mesuré −0.4831329772952087 contre théorie −0.48313297729520865). Et le paquet AVANCE : ⟨x⟩(2) = 5.995753106044295 (N = 300, libre) — PAS x₀ + p₀·t = 6.0 : sur une grille, la vitesse de groupe discrète est v_g = sin(p₀·dx)/dx = 0.999259423850895 (dx = 20/300), d'où x₀ + v_g·t = 5.99851884770179, écart 0.0028 — la relation de dispersion du réseau remplace celle du continu. (Le paquet S'ÉTALE aussi : σ mesurée 1.046 à t = 1, 1.847 à t = 2 contre 1.015/1.484 théoriques continues — la boîte réfléchit déjà la queue : on ne testera PAS σ, la comparaison continue serait fausse.)

**Consigne** : recopiez `paquet_gaussien`, `norme` et `hamiltonien` (leçons 1-2) ; implémentez `evolution_spectrale(H, psi0, t)` — vals, vecs = np.linalg.eigh(H) ; c = vecs.conj().T @ psi0 ; rend vecs @ (np.exp(-1j * vals * t) * c). Une seule fonction, trois lignes, zéro boucle.

**Départ** (`ch10_l3_depart.py`) : les trois recopies, squelette d'UNE fonction, zone de tests locale (norme/énergie à t = 1, 4, 10 ; la rotation du mode 3 ; ⟨x⟩ à t = 2 sur N = 300).

**Grille de validation exacte** (6 tests ; paquet_gaussien/norme/hamiltonien recopiés dans le harnais)
| Test | Critère |
|---|---|
| t = 0 rend ψ₀ | max|evolution_spectrale(H, psi0, 0.0) − psi0| ≤ 1e-12 (mesuré ~1e-15 : la reconstruction spectrale orthonormée) — à t = 0, rien n'a tourné |
| norme conservée | |norme(ψ(t), dx) − 1| ≤ 1e-12 pour t ∈ {1, 4, 10} (mesuré ≤ 4e-16) — l'unitarité de l'évolution spectrale |
| énergie conservée | E₀ == 0.8781986523059131 à 1e-9 ET |E(t) − E₀| ≤ 1e-12 pour t ∈ {1, 4, 10} (mesuré ≤ 7.216449660063518e-15) — l'énergie moyenne ne dérive PAS (le message cite « e^(−iE_n·t) conserve les modules ») |
| rotation de phase exacte | sur le mode propre 3 (eigh du harnais) : |⟨n|ψ(t)⟩ − exp(−iE_n·t)| ≤ 1e-12 avec E_n = 0.1932531909180835, t = 2.5 (mesuré 3.7238012298709097e-16) — un mode isolé TOURNE, il ne fuit ni ne grossit |
| le paquet avance | N = 300, boîte libre : ⟨x⟩ à t = 2 == 5.995753106044295 à 0.01 près ET cohérent avec la vitesse de groupe discrète : |⟨x⟩(2) − (x₀ + v_g·2)| ≤ 0.01 avec v_g = sin(p₀·dx)/dx = 0.999259423850895 (mesuré écart 0.0028) — PAS x₀ + p₀·t : sur un réseau, la dispersion décide |
| recette == référence | max|ψ_apprenant(t) − ψ_ref(t)| ≤ 1e-10 à t = 3.0 (référence du harnais : mêmes trois lignes) — la recette spectrale EST celle-là, pas une variante aux phases retournées |

**Indices** :
1. « evolution_spectrale(H, psi0, t) : vals, vecs = np.linalg.eigh(H) ; c = vecs.conj().T @ psi0 ; return vecs @ (np.exp(-1j * vals * t) * c) — np.exp S'APPLIQUE au tableau des phases, pas à un scalaire. »
2. « ⟨x⟩ = float(np.real(np.sum(x * np.abs(psi) ** 2)) * dx) avec x = np.arange(N) * dx — |ψ|² pondère les positions ; PAS de np.abs(psi) sans carré. »
3. « La vitesse de groupe discrète : v_g = sin(p₀·dx)/dx, PAS p₀ — la relation de dispersion du réseau (E(k) = 2(1−cos(k·dx))/dx²·(1/2)…) courbe la dispersion ; à dx → 0, v_g → p₀. »

### Leçon 4 — « Le pas de Crank-Nicolson : pourquoi Euler explicite ne peut PAS marcher »

**Théorie (~195 mots)** : l'évolution PAS PAR PAS. Euler explicite ψ ← ψ − i·Δt·H·ψ (FOURNI : `euler_pas`, deux lignes, pour la démonstration) amplifie chaque mode propre par |1 − i·E_n·Δt| = √(1 + E_n²·Δt²) > 1 : après n pas, la norme vaut (1 + E²Δt²)^(n/2) PAR MODE — fermée vérifiée au bit : sur le mode propre 2 (E = 0.11990591255519943), Δt = 0.05, 20 pas, ratio norme(t)/norme(0) = 1.0003594938395255 contre la fermée 1.0003594938395237 (écart 1.7763568394002505e-15). Et l'explosion est RÉELLE, pas un artefact de mode théorique : λ_max(H) = 4a = 50 (a = 12.5), la contamination d'arrondi du pire mode grossit de √(1 + 50²·0.05²) = 2.69 par pas — norme du paquet 2.077828032024744e+121 à 300 pas (7.6457452647703135e+146 à 380 pas sur le mode ; au-delà : inf). Euler explicite ne peut PAS marcher, UN ARGUMENT : son amplification par mode est > 1 POUR TOUT Δt > 0. La parade : Crank-Nicolson, le pas implicite moyenné — (I + iΔtH/2)·ψ_new = (I − iΔtH/2)·ψ_old, soit A·ψ_new = B·ψ_old avec A = I + iΔtH/2, B = I − iΔtH/2 = A† : UNITAIRE PAR CONSTRUCTION (A et A† commutent, tous deux polynômes du H réel symétrique) — la norme est conservée QUEL QUE SOIT Δt. Mesuré : 200 pas à Δt = 0.002, N = 100, barrière V = 1 sur [60, 65) : Thomas == np.linalg.solve à 9.034002840565942e-15 près, norme finale 0.9999999999999645 ; N = 300, 400 pas : dérive de norme ≤ 2.0872192862952943e-14, d'énergie ≤ 3.907985046680551e-14 (E₀ = 0.8892339730281852) ; et à Δt = 0.05 (là où Euler explose en 300 pas) : CN, 400 pas, norme 0.9999999999999971, |norme − 1| ≤ 3.1086244689504383e-15, |E − E₀| ≤ 2.6645352591003757e-15. A est tridiagonale COMPLEXE SYMÉTRIQUE (sous-diagonale = off_c, PAS conj(off_c) — H réel symétrique ⇒ A = I + iK avec K réel symétrique) : l'algorithme de Thomas (élimination en avant des coefficients c′/d′, substitution en arrière, O(N)) la résout un pas en un balayage.

**Consigne** : recopiez `paquet_gaussien`, `norme`, `hamiltonien` ; implémentez `cn_coeffs(V, dx, dt)` — (diag_c, off_c) : diag_c = 1.0 + 1j·dt·(2a + V)/2 (N valeurs), off_c = −1j·dt·a/2 (N−1 valeurs, constant) — et `pas_cn(psi, diag_c, off_c)` : rhs = B·ψ (B = diag(conj(diag_c)) ± (−off_c)) PUIS un balayage de Thomas sur A (diag diag_c, sous- ET sur-diagonale off_c). `euler_pas(psi, H, dt)` est FOURNIE dans le depart (la démonstration du mal — copiez-la, ne la réécrivez pas).

**Départ** (`ch10_l4_depart.py`) : `euler_pas` FOURNIE (docstring « la norme grossit de √(1 + E²Δt²) par mode, à chaque pas — c'est le problème »), recopies leçons 1-2, squelettes des DEUX fonctions, zone de tests locale (un pas vs np.linalg.solve ; 200 pas ; l'explosion d'Euler à Δt = 0.05).

**Grille de validation exacte** (6 tests ; paquet_gaussien/norme/hamiltonien/euler_pas recopiés dans le harnais)
| Test | Critère |
|---|---|
| coefficients | cn_coeffs(V_barrière, 0.2, 0.002) : diag_c == 1.0 + 1j·dt·(2a + V)/2 à 1e-12 (allclose, complexe), off_c == −1j·dt·a/2 CONSTANT de longueur 99, |off_c[0]| == dt·a/2 à 1e-12 — le facteur DEMI est DANS les coefficients (le message cite « le facteur demi ») |
| un pas == np.linalg.solve | max|pas_cn(ψ₀, …) − solve(A, B@ψ₀)| ≤ 1e-12 sur le paquet (mesuré ~1e-16) — le Thomas résout le MÊME système linéaire |
| 200 pas == boucle solve | max|ψ_thomas − ψ_solve| ≤ 1e-12 après 200 pas à Δt = 0.002 (mesuré 9.034002840565942e-15) ET |norme(ψ_thomas) − 0.9999999999999645| ≤ 1e-12 — le pas implicite est reproductible au 1e-15 (message « DEMI ») |
| unitarité longue | N = 300, Δt = 0.002, 400 pas (barrière 15 cases [180, 195)) : max|norme − 1| ≤ 1e-12 (mesuré 2.0872192862952943e-14) ET max|E − E₀| ≤ 1e-12 (mesuré 3.907985046680551e-14, E₀ = 0.8892339730281852 à 1e-9) — CN est unitaire, QUEL QUE SOIT le nombre de pas |
| fermée d'Euler | euler_pas (harnais) sur le mode propre 2 (eigh du harnais, E = 0.11990591255519943), Δt = 0.05, 20 pas : ratio norme(t)/norme(0) == (1 + E²·Δt²)^(20/2) à 1e-12 près (mesuré écart 1.7763568394002505e-15) — chaque mode est amplifié par √(1 + E²Δt²), toujours > 1 |
| explosion vs CN | euler_pas sur le paquet, Δt = 0.05, 300 pas : norme > 1e100 (mesuré 2.077828032024744e+121) ET pas_cn (APPRENANT) au même Δt, 400 pas : |norme − 1| ≤ 1e-12 (mesuré 0.9999999999999971) ET |E − 0.8781986523059131| ≤ 1e-11 (mesuré 2.6645352591003757e-15) — le message cite « Euler explicite ne peut pas marcher » |

**Indices** :
1. « cn_coeffs : a = 1.0 / (2.0 * dx * dx) ; diag_c = 1.0 + 1j * dt * (2.0 * a + V) / 2.0 ; off_c = (-1j * dt * a / 2.0) * np.ones(N - 1, dtype=complex) — le /2 est LE facteur Crank-Nicolson : sans lui, tu résous un autre système. »
2. « pas_cn : rhs[j] = diag_c[j].conj()·ψ[j] − off_c·ψ[j−1] − off_c·ψ[j+1] (B = conj(A) car off_c est imaginaire pur) puis Thomas : denom = diag_c[k] − off_c·cp[k−1], cp[k] = off_c/denom, dp[k] = (rhs[k] − off_c·dp[k−1])/denom, retour sol[k] = dp[k] − cp[k]·sol[k+1]. La SOUS-diagonale de A est off_c, PAS off_c.conj() : A est complexe SYMÉTRIQUE. »
3. « Le système est résolu sur TOUTES les N inconnues (les points de bord EVOLUENT : la boîte est le Laplacien discret aux voisins virtuels, pas un mur de Dirichlet refixé à chaque pas) — c'est ce qui rend le pas exactement unitaire. »
**Contrôle négatif A** : `cn_coeffs` SANS le facteur ½ (diag_c = 1 + iΔt·(2a + V), off_c = −iΔt·a) : A = I + iΔt·H au lieu de I + iΔt·H/2 — le schéma résout une AUTRE équation, l'état dérive : max|ψ_faute − ψ_ref| = 0.33262129727375034 après 200 pas — le message d'échec porte le mot **« DEMI »**.

### Leçon 5 — « Le paquet contre la barrière »

**Théorie (~195 mots)** : une barrière rectangulaire de hauteur V₀ et de largeur a — la question : quelle FRACTION du paquet la traverse ? L'analytique (onde plane incidente, UNIQUEMENT valable à une énergie E donnée) a DEUX branches : E < V₀ (sous la barrière) : T = 1/(1 + V₀²·sinh²(κa)/(4E(V₀−E))) avec κ = √(2(V₀−E)) — l'onde DÉCROÎT exponentiellement dans la barrière mais T reste NON NUL : c'est l'EFFET TUNNEL (T(0.5, 2.5, 1.2) = 0.020970088195902833, T(0.2, 2.5, 1.2) = 0.0068796407029376155) ; E > V₀ : la MÊME formule avec sin et κ = √(2(E−V₀)) — au-dessus de la barrière il reste de la RÉFLEXION PARTIELLE (T(2.0, 2.5, 1.2) = 0.2192927164467453 ≠ 1, T(2.0, 1.0, 1.0) = 0.8912972171417729) ; E ≤ 0 → 0.0 exactement (une énergie nulle ou négative ne traverse rien) ; E = V₀ exclu (la limite T = 1/(1 + V₀²a²/4) existe mais aucune des deux branches ne la couvre). La MESURE sur un VRAI paquet : on fait évoluer le paquet (décomposition spectrale, leçon 3) jusqu'à t = 10 et on COMPTE la masse à droite de la barrière — `masse_droite(psi, dx, i_seuil)` = Σ_{j ≥ i_seuil}|ψ|²·dx. Scénario du défi (L = 40, N = 400, dx = 0.1, x₀ = 8, σ₀ = 1.5, p₀ = 2, barrière 12 cases [194, 206) = a = 1.2, V₀ = 2.5) : T mesuré = 0.2864232581200776, masse gauche = 0.7135767418799217, T + gauche = 0.9999999999999993 (la masse se PARTAGE, rien ne disparaît). LE PIÈGE : comparer à T_an = 0.2192927164467453 (l'énergie centrale seule E_c = p₀²/2 = 2) rate de |T mes − T_an| = 0.06713054167333227 — un paquet DISPERSÉ échantillonne TOUT son spectre en p ; la comparaison juste est T̄ = 0.2920297324995983, le T moyenné sur le spectre (FFT NumPy, pondération |φ(p)|² — calculé par l'ORACLE) : |T mes − T̄| = 0.005606474379520721 ≤ 0.02. Et le MIROIR : le PUITS (V₀ = −2.5, même géométrie) AUSSI réfléchit : T = 0.9160791849262024, R = 0.08392081507379756 ≥ 0.05 — une discontinuité de potentiel réfléchit quel que soit son SIGNE.

**Consigne** : recopiez vos briques (leçons 1-3) ; implémentez `transmission(E, V0, a)` — les DEUX branches + le cas E ≤ 0 — et `masse_droite(psi, dx, i_seuil)` — Σ_{j ≥ i_seuil}|ψ[j]|²·dx. La suite du harnais fait tourner les propagations elle-même et applique VOS deux fonctions.

**Départ** (`ch10_l5_depart.py`) : recopies, squelettes des DEUX fonctions (docstring de transmission : les deux branches nommées « tunnel »/« au-dessus »), zone de tests locale (les six repères T ; le scénario défi : masse droite/gauche à t = 10 ; le puits miroir).

**Grille de validation exacte** (6 tests ; paquet_gaussien/norme/hamiltonien/evolution_spectrale recopiés dans le harnais)
| Test | Critère |
|---|---|
| branche tunnel | transmission(0.5, 2.5, 1.2) == 0.020970088195902833 à 1e-12 ET transmission(0.2, 2.5, 1.2) == 0.0068796407029376155 à 1e-12 — la branche sinh (le message cite « branche E < V₀ ») |
| branche au-dessus | transmission(2.0, 2.5, 1.2) == 0.2192927164467453 ET transmission(2.0, 1.0, 1.0) == 0.8912972171417729 ET transmission(0.8, 1.0, 0.5) == 0.8609347018445624 à 1e-12 — la branche sin (le message cite « branche E > V₀ ») |
| E ≤ 0 | transmission(0.0, 2.5, 1.2) == 0.0 et transmission(−0.5, 2.5, 1.2) == 0.0 EXACTEMENT (comparaison ==) — pas de négatif qui traverse (le message cite « E ≤ 0 ») |
| masse droite mesurée | scénario défi (harnais : N = 400, t = 10) : masse_droite(ψ_f, 0.1, 206) == 0.2864232581200776 à 1e-9 ET masse_droite(ψ_f, 0.1, 0) == 0.9999999999999993 à 1e-9 — le comptage est la SOMME des carrés au-delà du seuil |
| la masse se partage | masse_droite(ψ_f, 0.1, 206) + Σ_{j < 206}|ψ_f[j]|²·dx == 1 à 1e-12 (mesuré 0.9999999999999993) — T mesuré + masse gauche = TOUT, rien ne disparaît |
| T̄ (le bon mètre) | T̄ (oracle du harnais : FFT du paquet, pondération |φ(p)|²) == 0.2920297324995983 à 1e-9 ET |masse_droite − T̄| ≤ 0.02 (mesuré 0.005606474379520721) ET masse_droite > transmission(2.0, 2.5, 1.2) = 0.2192927164467453 — la comparaison juste est le T̄ du SPECTRE (le message cite « spectre » et « dispersion ») |

**Indices** :
1. « transmission(E, V0, a) : si E <= 0 : return 0.0 ; si E < V0 : kap = sqrt(2.0*(V0−E)) et DENOMINATEUR avec sinh(kap*a)**2 sur 4·E·(V0−E) ; SINON : kap = sqrt(2.0*(E−V0)) et sin(kap*a)**2 sur 4·E·(E−V0) — les DEUX branches, ne garde pas une seule formule. »
2. « masse_droite(psi, dx, i_seuil) : float(np.sum(np.abs(psi[i_seuil:]) ** 2) * dx) — i_seuil INCLUS (le comptage commence à la case du seuil). »
3. « Le T̄ (fourni par la suite) est le T moyenné sur le spectre en quantité de mouvement du paquet : un paquet de largeur finie a un ÉVENTAIL d'énergies — le T à l'énergie centrale seule (E_c = p₀²/2) rate la mesure de 0.067 ici. »
**Contrôle négatif B** : `transmission` aux BRANCHES MÉLANGÉES (sinh pour TOUT E) : transmission_faute(2.0, 1.0, 1.0) = 0.681170860140864 contre 0.8912972171417729 — le message d'échec porte le mot **« BRANCHE »**.

### Mini-défi — « Le diagnostic tunnel complet »

**L'histoire** : tout le chapitre tient dans UN appel. On lance le paquet (x₀ = 8, σ₀ = 1.5, p₀ = 2 : E_c = 2) sur une barrière CENTRÉE à x = 20 (cases [round((20 − a/2)/dx), round((20 + a/2)/dx)) — à a = 1.2 : [194, 206) ; ATTENTION : int((19.4)/0.1) vaut 193, round() est OBLIGATOIRE), on fait évoluer jusqu'à t, puis le RAPPORT : énergies, norme, la masse de part et d'autre, le T mesuré, le T analytique, ET le même experiment sur un PUITS (−v₀) — le miroir qui prouve qu'une discontinuité réfléchit dans les deux sens.

**Consigne** : recopiez `paquet_gaussien`, `norme`, `hamiltonien`, `evolution_spectrale`, `transmission`, `masse_droite` (leçons 1-5) ; implémentez `diagnostic_tunnel(v0=V0_DEFI, a=A_DEFI, t=T_DEFI)` (constantes IMPOSÉES au niveau du module : L_DEFI = 40.0, N_DEFI = 400, X0_DEFI = 8.0, SIGMA_DEFI = 1.5, P0_DEFI = 2.0, V0_DEFI = 2.5, A_DEFI = 1.2, T_DEFI = 10.0, XC_DEFI = 20.0 — dx = L_DEFI/N_DEFI, barrière v0 sur les cases [round((XC_DEFI − a/2)/dx), round((XC_DEFI + a/2)/dx)), puits −v0 sur les MÊMES cases, DEUX propagations spectrales indépendantes). Renvoie le dictionnaire de DIX clés :

```python
resultat = {
    "norme_finale":     …,  # √(Σ|ψ_barrière|²·dx) après la propagation
    "energie_initiale": …,  # ⟨ψ₀|H_barrière|ψ₀⟩·dx (même H pour les deux runs)
    "energie_finale":   …,  # ⟨ψ_fin|H_barrière|ψ_fin⟩·dx
    "T_mesure":         …,  # masse_droite(ψ_fin_barrière, dx, i1)
    "T_analytique":     …,  # transmission(E_c, v0, a) avec E_c = P0_DEFI²/2
    "masse_gauche":     …,  # 1 − T_mesure... NON : Σ_{j < i1}|ψ_fin_barrière[j]|²·dx, calculée
    "verdict_tunnel":   …,  # "tunnel" si T_mesure > 0.1 sinon "bloque"
    "T_puits_mesure":   …,  # masse_droite(ψ_fin_puits, dx, i1)
    "R_puits_mesure":   …,  # 1 − T_puits_mesure
    "verdict_puits":    …,  # "reflechit" si R_puits_mesure ≥ 0.05 sinon "transparent"
}
```

**Théorie (~185 mots)** : les dix cases racontent UNE expérience et son miroir. Scénario par défaut (v₀ = 2.5, a = 1.2, t = 10) : le paquet E_c = 2 arrive sur la barrière : norme_finale = 0.9999999999999996 (rien n'a fui), energie_initiale = 2.102178026767525 (= ⟨Ĥ⟩, PAS E_c : le paquet dispersé a un éventail d'énergies, son centre lourd est à 2.10), energie_finale = 2.1021780267675245 — dérive 4.440892098500626e-16 : l'évolution spectrale conserve l'énergie AU BIT PRÈS. T_mesure = 0.2864232581200776, masse_gauche = 0.7135767418799217 (T + gauche = 0.9999999999999993), T_analytique = transmission(2.0, 2.5, 1.2) = 0.2192927164467453 — le T mesuré est PLUS GRAND que l'analytique à l'énergie centrale (le spectre du paquet contient des composantes plus énergétiques, plus transmises ; l'oracle T̄ = 0.2920297324995983 colle à 0.0056). Verdict_tunnel : T > 0.1 → "tunnel". Le PUITS (−2.5, mêmes cases) : T_puits_mesure = 0.9160791849262024, R_puits_mesure = 0.08392081507379756 ≥ 0.05 → verdict "reflechit" — le puits AUSSI réfléchit : une discontinuité réfléchit quel que soit son signe. Les miroirs d'arguments : v₀ = 0.5 (sous E_c = 2, branche sin) : T = 0.9030625014705417, R_puits = 0.06311640328951407 ("reflechit") ; a = 0.2 (cases [199, 201)) : T = 0.8827156808679892, R_puits = 0.10127988364273166 ("reflechit") ; t = 0.0 : T = 5.400598981908988e-31 (reconstruction spectrale de ψ₀ — la queue seule du paquet vaut 1.2624949865190948e-32) → "bloque" (le paquet n'a PAS ENCORE atteint la barrière), R = 1.0 → "reflechit" — les seuils se lisent dans les deux sens.

**Grille de validation exacte** (8 tests ; ORACLE indépendant : les dix valeurs recalculées par le harnais via ses propres recopies + le T̄ par FFT NumPy)
| Test | Critère |
|---|---|
| structure | dict avec EXACTEMENT les 10 clés {"norme_finale", "energie_initiale", "energie_finale", "T_mesure", "T_analytique", "masse_gauche", "verdict_tunnel", "T_puits_mesure", "R_puits_mesure", "verdict_puits"}, toutes non None ; verdicts de type str |
| énergie conservée | res["norme_finale"] == 0.9999999999999996 à 1e-9 près ET res["energie_initiale"] == 2.102178026767525 à 1e-9 ET |res["energie_finale"] − res["energie_initiale"]| ≤ 1e-12 (mesuré 4.440892098500626e-16) — l'évolution spectrale conserve norme ET énergie |
| la masse se partage | res["T_mesure"] == 0.2864232581200776 à 1e-9 ET res["masse_gauche"] == 0.7135767418799217 à 1e-9 ET |T_mesure + masse_gauche − 1| ≤ 1e-12 (mesuré 0.9999999999999993) — la masse se PARTAGE aux deux côtés |
| T analytique | res["T_analytique"] == transmission(2.0, 2.5, 1.2) == 0.2192927164467453 à 1e-12 (E_c = p₀²/2, branche E > V₀) — la formule à l'énergie CENTRALE |
| verdicts | res["verdict_tunnel"] == "tunnel" (T > 0.1) ET res["verdict_puits"] == "reflechit" (R ≥ 0.05) — chaînes EXACTES, minuscules |
| le puits | res["T_puits_mesure"] == 0.9160791849262024 à 1e-9 ET res["R_puits_mesure"] == 0.08392081507379756 à 1e-12 (== 1 − T_puits à 1e-12) — le puits traverse mieux MAIS réfléchit ≥ 5 % |
| miroir v₀ = 0.5 | diagnostic_tunnel(0.5, 1.2, 10.0) : res["T_mesure"] == 0.9030625014705417 à 1e-9 ET res["T_puits_mesure"] == 0.9368835967104859 à 1e-9 ET res["R_puits_mesure"] == 0.06311640328951407 à 1e-9 ET verdicts "tunnel"/"reflechit" — E = 2 > V₀ = 0.5 : la branche sin, réflexion partielle des deux côtés |
| miroirs a = 0.2 et t = 0 | diagnostic_tunnel(2.5, 0.2, 10.0) : T_mesure == 0.8827156808679892 à 1e-9, R_puits == 0.10127988364273166 à 1e-9, verdicts "tunnel"/"reflechit" ; diagnostic_tunnel(2.5, 1.2, 0.0) : T_mesure ≤ 1e-20 (mesuré 5.400598981908988e-31 en reconstruction spectrale — la queue seule de ψ₀ vaut 1.2624949865190948e-32 ; PAS d'ancre exacte, la reconstruction de vecteurs orthonormés bruite au-delà du signal), verdict_tunnel == "bloque", verdict_puits == "reflechit" (R = 1.0) — les seuils se lisent dans les DEUX sens |

**Console de succès** : « Chapitre 10 validé 🎉 — le diagnostic tunnel est complet : le paquet (E_c = 2) traverse la barrière (V₀ = 2.5, a = 1.2) à T = 0.2864232581200776, entre le T analytique à l'énergie centrale (0.2192927164467453) et le T̄ du spectre (0.2920297324995983, écart 0.0056) — un paquet dispersé échantillonne tout son éventail d'énergies. L'énergie est conservée à 4.4e-16 près (initiale 2.102178026767525), la masse se partage (0.7136 à gauche, 0.2864 à droite), et le MIROIR tranche : le puits (−2.5) AUSSI réfléchit (R = 0.0839 ≥ 0.05) — une discontinuité de potentiel réfléchit quel que soit son signe. Prochaine étape : le Ch. 11 — Circuits quantiques. »

**Console d'échec (défi)** : « le T analytique ne colle pas : transmission(E_c, v0, a) a DEUX branches — sinh quand E < V₀, sin quand E > V₀, et 0.0 si E ≤ 0 — si ton T(2.0, 1.0, 1.0) vaut 0.681170860140864 au lieu de 0.8912972171417729, tu as mélangé les branches (sinh au-dessus de la barrière) — le message porte le mot BRANCHE. » ; « la barrière n'est pas où il faut : les cases sont round((XC − a/2)/dx) à round((XC + a/2)/dx) — avec a = 1.2, [194, 206) — int() seul tronque (int(19.4/0.1) = 193) et décale la barrière d'une case : le T mesuré ne colle plus aux ancres. »

**Indices** :
1. « Recopie tes briques : paquet_gaussien + norme (l1), hamiltonien (l2), evolution_spectrale (l3), transmission + masse_droite (l5) — diagnostic_tunnel ne réinvente RIEN : i0 = round((XC_DEFI − a/2.0)/dx), i1 = round((XC_DEFI + a/2.0)/dx), round() PAS int(). »
2. « Deux propagations : psi_b = evolution_spectrale(H_barriere, psi0, t) avec H_barriere = hamiltonien(V_barriere, dx), puis psi_p avec V_puits = −v0 — les MÊMES cases i0:i1 ; energie_initiale se calcule sur H_barriere. »
3. « Les verdicts sont des CHAÎNES figées : "tunnel" si T_mesure > 0.1 sinon "bloque" ; "reflechit" si R_puits_mesure >= 0.05 sinon "transparent" — pas d'autre formulation : le test compare les chaînes exactes. »

## 3. Labo « Paquet d'onde en direct » (`labo_type: "paquet"`)

**Type** : sandbox libre (non notée), calcul en **JS pur** (découplage identique aux Ch. 1-9 : jamais le code de l'apprenant). Débloqué à la **leçon 5** (`estDeverrouillee("l5")`). Worker inchangé (aucune branche Python nouvelle — tout le contenu du chapitre reste NumPy réel pur).

**Contrôles (inspecteur — `#inspecteur-10`)** :
| Contrôle | Bornes / valeurs | Effet |
|---|---|---|
| hauteur V₀ (curseur `r-paquet-v0`) | [−1.5, 1.5], pas 0.05, défaut 1.0 | la hauteur du potentiel ; V₀ < 0 = puits (affiché bleu), V₀ > 0 = barrière (ocre) ; le potentiel est RECONSTRUIT en live, la propagation continue |
| largeur a (curseur `r-paquet-a`) | [0.2, 1.5], pas 0.05, défaut 0.6 | la largeur de la barrière/puits (cases par `Math.round((10 ∓ a/2)/dx)`) — le potentiel est reconstruit en live |
| impulsion p₀ (curseur `r-paquet-p0`) | [0.6, 2.0], pas 0.05, défaut 1.0 | l'impulsion initiale du paquet (E_c = p₀²/2) ; CHANGER p₀ REPART du paquet (il en dépend) |
| vitesse (curseur `r-paquet-vitesse`) | [1, 30], pas 1, défaut 6 | pas CN PAR image (la boucle rAF en enchaîne « vitesse ») |
| bouton `btn-paquet-reset` (« Repartir du paquet », class "bouton micro") | réinitialise ψ₀ (paquet gaussien x₀ = 4, σ₀ = 0.8, p₀ courant) et les compteurs | retour à l'état initial propre |

**Noyau unique (JS, référence — tout est original, mêmes conventions que les leçons)** :
- **grille N = 200** (L = 20, dx = 0.1, Δt = 0.002, x = i·dx — NON persistée : module vivant, réinitialisée à chaque entrée dans le labo) ; **paquet** : x₀ = 4.0, σ₀ = 0.8, p₀ = curseur : `psiRe[i] = Math.exp(-((x - 4.0) ** 2) / (2.0 * 0.8 * 0.8)) * Math.cos(p0 * x)` / `psiIm[i] = … * Math.sin(p0 * x)`, bords i = 0 et N−1 nuls (CLIP), normalisation S = √(Σ(ψre² + ψim²)·dx) puis division des deux tableaux ; repères au pont Python↔JS (p₀ = 1) : ψre[20] = 0.8397838885309666·cos(−2.2831853071795867), ψim[20] = 0.8397838885309666·sin(−2.2831853071795867), max|ψ|² initial = 0.705236979435653, norme = 1.
- **potentiel** : barrière/puits CENTRÉS à x = 10 : cases [Math.round((10 − a/2)/dx), Math.round((10 + a/2)/dx)) avec V[j] = +V₀ (barrière ocre) ou −|V₀| (puits bleu) — défaut (V₀ = 1.0, a = 0.6) : cases [97, 103), E₀ du paquet = 0.8874988339261354, T_analytique(0.5, 1.0, 0.6) = 0.7115777625872228.
- **noyau `cnPas`** : un pas Crank-Nicolson en complexes MANUELS (re/im, zéro objet complexe) — coefficients : aCoef = 1/(2·dx·dx) = 49.99999999999999, diagRe[j] = 1.0, diagIm[j] = dt·(2·aCoef + V[j])/2, offRe = 0.0, offIm = −dt·aCoef/2 ; rhs[j] = conj(diag_c[j])·ψ[j] − off_c·ψ[j−1] − off_c·ψ[j+1] en re/im manuels, PUIS balayage de Thomas (denom = diag_c[k] − off_c·cp[k−1], cp[k] = off_c/denom, dp[k] = (rhs[k] − off_c·dp[k−1])/denom, retour sol[k] = dp[k] − cp[k]·sol[k+1]) avec **division complexe MANUELLE** `cdiv(ar, ai, br, bi)` = ((ar·br + ai·bi)/(br·br + bi·bi), (ai·br − ar·bi)/(br·br + bi·bi)) — IDENTIQUE des deux côtés du pont (Python complex.__truediv__ = algorithme de Smith ≠ formule naïve JS : le miroir Python du pont utilise la MÊME cdiv manuelle, jamais `/` natif sur complexe) ; multiplication native OK ((ac−bd, ad+bc) des deux côtés).
- **boucle rAF** : `raf10` / `bouclePaquet()`, NOUVELLE, auto-terminée si `laboType() !== "paquet"` (relancée par le dispatch de `dessiner()`) ; chaque image enchaîne `etat.labo10.vitesse` pas CN puis rend ; compteur `lab10.pas`.
- **rendu (canvas 640×430, zone principale)** : axe x [0, 20] mappé [40, 620] px, sol à y = 360 ; **|ψ|² remplie** (courbe fermée jusqu'au sol, remplissage cyan translucide + trait) à échelle FIXÉE au max initial |ψ₀|² (= 0.705236979435653 à p₀ = 1 : le paquet qui s'étale reste lisible, pas de rescaling trompeur) ; **potentiel** : rectangle OCRE (rgba(201,165,58,0.45)) au-dessus du sol pour V₀ > 0, rectangle BLEU (rgba(111,183,255,0.35)) SOUS le sol pour V₀ < 0, hauteur |V₀|/1.5 × 100 px ; **marqueur ⟨x⟩** : trait vertical tireté à x(⟨x⟩) ; murs de boîte (x = 0, x = 20) en traits pleins gris.
- **console pédagogique (bloc D)** : norme (√(Σ(ψre²+ψim²)·dx)), ⟨x⟩, E = ⟨Ĥ⟩ (Σ(re·(Hψ)re + im·(Hψ)im)·dx — coefficients RÉELS), T mesuré (masse à droite de la barrière), T analytique (formule DEUX branches — Math.sinh/Math.sin), pas cumulés, et le **régime** en direct : E_c < V₀ → « tunnel (E < V₀) », E_c > V₀ → « au-dessus (E > V₀) », |E_c − V₀| ≤ 1e-9 → « frontière ».
- **état** : `etat.labo10 = { v0: 1.0, a: 0.6, p0: 1.0, vitesse: 6 }` (défauts) ; la GRILLE et ψ ne sont PAS persistés.

⚠️ Cas extrêmes couverts : V₀ = −1.5 (puits profond : réflexion visible), a = 1.5 (barrière 15 cases : quasi opaque à E = 0.5), p₀ = 2.0 (E_c = 2 > V₀ max : traversée au-dessus), V₀ = 0.0 exactement (aucun potentiel : le paquet s'étale librement — les cases de potentiel sont vides, T_analytique(0.5, 0.0, …) = 1/(1 + 0) = 1.0 : formule dégénère PROPREMENT, division par 4·E·(E−V₀) avec V₀ = 0 : numérateur V₀² = 0 → T = 1.0), vitesse = 30 (60 pas/s — la traversée en quelques secondes), changement de p₀ en cours de propagation (REPART), labos Ch. 1-9 restent intacts et récupérables.

**Ancres de console mesurées (sonde, p₀ = 1, défauts)** : E₀ = 0.8874988339261354 ; après 200 pas (t = 0.4) : norme = 1.0000000000000147, E = 0.887498833926162, ⟨x⟩ = 4.397775058717079, T = 1.3803126701996049e-18 (le paquet n'a PAS encore atteint la barrière à x = 10 — il la croise vers t ≈ 6).

## 4. Labo : intégration app (delta)

- Registre `CHAPITRES` : `{ num: 10, titre: "Équation de Schrödinger dépendante du temps (1D)", json: "../content/lecons_ch10.json", labo: "paquet" }`.
- SOURCES : ajout de `r.wiki-schrodinger`, `r.wiki-paquet`, `r.wiki-tunnel`, `r.wiki-cn`, `r.wiki-thomas` (les quatre `r.mit-804`, `r.fdmbook`, `r.compphysics`, `r.scilectures` déjà définis).
- État : `etat.labo10 = { v0: 1.0, a: 0.6, p0: 1.0, vitesse: 6 }` (défauts dans `chargerEtat`).
- `majModesLabo()` à 10 voix : un seul `#inspecteur-N` visible ; message de déblocage « dès la leçon 5 ».
- `dessiner()` : dispatch `paquet` → `dessinerPaquet()` (qui (re)lance la boucle rAF bornée).
- `initLabo10()` : cache les contrôles, greffe `input` (V₀/a/vitesse → labels live ; p₀ → labels + RESET du paquet) + bouton reset, restauration depuis `etat.labo10`.
- **Worker** : inchangé (labo JS pur).
- `index.html` : `#inspecteur-10` après `#inspecteur-9` (curseurs `r-paquet-v0` (−1.5–1.5, pas 0.05, défaut 1.0), `r-paquet-a` (0.2–1.5, pas 0.05, défaut 0.6), `r-paquet-p0` (0.6–2.0, pas 0.05, défaut 1.0), `r-paquet-vitesse` (1–30, pas 1, défaut 6), bouton `btn-paquet-reset`, note `.labo-note` « V₀ négatif = puits (bleu), positif = barrière (ocre) ; changer p₀ repart du paquet ; la console affiche norme, ⟨x⟩, E = ⟨Ĥ⟩, T mesuré et T analytique en direct ») ; pied de page « Étape 13 : 10 chapitres ».
- `styles.css` : sélecteurs groupés étendus à `#inspecteur-10` (marge/label/range ; règle `#inspecteur-10 label { grid-template-columns: 9em 1fr; }` pour les libellés longs).

## 5. Critères d'acceptation Étape 13 (code)

1. Le chapitre 10 apparaît dans le sélecteur ; son état est indépendant ; il est débloqué par le mini-défi du Ch. 9.
2. Les 5 leçons jouables : départs, sandbox, ancres déterministes DEVANT NUMPY RÉEL (paquet au 1e-12 : norme 1, pic 0.8397838885309666, phase −2.2831853071795867, forme 0.4578333617716143 ; Hamiltonien tridiagonal EXACT et hermitien, E₁ = 0.012092942700308043, erreur relative max 0.02758225117971894, énergie du paquet 0.8781986523059131 ; spectral : dérive d'énergie ≤ 1e-12 testée sur 7.216449660063518e-15, rotation de mode au bit 3.7238012298709097e-16, ⟨x⟩(2) = 5.995753106044295 à v_g discrète ; CN : Thomas == solve à 9.03e-15, unitarité 2.09e-14 sur 400 pas, fermée d'Euler à 1.78e-15, explosion 2.08e+121 ; transmission : six repères aux bits, T + masse_gauche = 1 à 1e-12, T̄ = 0.2920297324995983), messages pédagogiques conditionnels (le facteur DEMI sauté raté par le 200 pas, les BRANCHES mélangées ratées par T(2.0, 1.0, 1.0), le piège de la comparaison à l'énergie centrale seule raté par le T̄, l'indice round()/int() documenté).
3. Laboratoire « Paquet d'onde en direct » : grille N = 200 animée en JS pur (noyau CN+Thomas en complexes MANUELS re/im, division complexe manuelle identique des deux côtés du pont, boucle rAF bornée au type paquet), paquet x₀ = 4, σ₀ = 0.8, p₀ au curseur, barrière/puits centrés x = 10 (cases par Math.round) ; curseurs V₀ ∈ [−1.5, 1.5] (0.05, défaut 1.0 — négatif = puits), a ∈ [0.2, 1.5] (défaut 0.6), p₀ ∈ [0.6, 2.0] (défaut 1.0), vitesse ∈ [1, 30] (défaut 6) ; bouton « Repartir du paquet » ; canvas |ψ|² remplie + potentiel ocre/bleu + marqueur ⟨x⟩ (échelle fixée au max initial) ; console norme/⟨x⟩/E/T mesuré/T analytique + régime (E < V₀ tunnel / E > V₀ au-dessus) ; les labos Ch. 1-9 restent intacts et récupérables.
4. `python3 tools/selftest_ch10.py` : 100 % des tests avec les références + 2 contrôles négatifs probants (« DEMI » sur la leçon 4 — un cn_coeffs SANS le facteur ½ (A = I + iΔt·H : max|ψ_faute − ψ_ref| = 0.33262129727375034 après 200 pas, le message de l'échec porte le mot « DEMI ») ; « BRANCHE » sur la LEÇON 5 — une transmission aux branches mélangées (sinh pour tout E > 0 : T(2.0, 1.0, 1.0) = 0.681170860140864 au lieu de 0.8912972171417729) ; PAS sur le défi, dont le scénario par défaut (E_c = 2 < V₀ = 2.5) ne l'exerce pas — le défi le traque par son miroir v₀ = 0.5, T_analytique == 0.9843393639234475).
5. Pont Python↔JS du labo (`tools/pont_labo10.py`, exit 0, trois configurations : défauts / puits V₀ = −1 / barrière large a = 1.5) : noyau CN+Thomas en complexes MANUELS PROUVÉ bit-exact (ψ₀ JS nourri au Python identique via toPrecision(17) → ψ_end 400/400 composantes bit-identiques ET métriques norme/⟨x⟩/E/T bit-exactes, sur les TROIS configurations) ; recensement Math.exp/cos/sin documenté (exp 14/187, cos 24/587, sin 16/587 arguments différents, tous ≤ 1 ulp rel.) ; bout-en-bout : ψ₀ ≤ 1.5 ulp par composante, ψ_end ≤ 2e-15 en ABSOLU (le critère relatif par composante n'a pas de sens après propagation : l'interférence crée des composantes quasi nulles portant le bruit absolu, l'∞-norme du propagateur unitaire ~√N amplifiant la graine libm) ; norme ≤ 2.5 ulp, E ≤ 9 ulp, ⟨x⟩ ≤ 4.5e-15, échelle et T_analytique identiques au bit. Piège documenté et corrigé : 9.25/0.1 = 92.5 EXACTEMENT en float64 (a = 1.5) → round() Python (banker's) donne 92, Math.round donne 93 — le miroir Python du pont utilise un round_js = floor(x + 0.5) fidèle à Math.round (l'app reste sur Math.round, la barrière [93, 108) est correcte : 15 cases). L'ancre de référence reste celle mesurée côté Python.
6. Traçabilité : panneau sources des 5 leçons + défi reliés aux ids de `INTEGRATION.md` §Chapitre 10 (les 5 nouveaux ids HTTP 200 au 2026-11-11, titres identiques).
7. Aucune graine aléatoire dans le contenu du chapitre (paquets = formules exactes, évolutions = opérateurs déterministes, verdicts = seuils figés).
8. Total du prototype après Étape 13 : **370 tests unitaires** (332 + 38 du Ch. 10) + **19 contrôles négatifs probants** (17 + 2).
