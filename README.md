# physim-lab

**Laboratoire interactif de physique computationnelle et de simulation quantique — 16 chapitres, édition web locale et application desktop (.deb / .exe), 100 % hors-ligne.**

![Aperçu de l'interface de physim-lab](docs/screenshot.png)

> **Version 1.1.0 — édition pédagogique approfondie.** 16 chapitres, 598 tests unitaires,
> 31 contrôles négatifs probants, 16 suites de vérification, 8 ponts
> Python↔JS bit-exacts. Application desktop Electron empaquetée en `.deb`
> (Debian/Ubuntu) et en `.exe` portable (Windows x64).
>
> **Dépôt :** <https://github.com/mariano07n-sys/physim-lab> ·
> **Paquets prêts à télécharger :** <https://github.com/mariano07n-sys/physim-lab/releases/tag/v1.1.0>

---

## Sommaire

- [Présentation](#présentation)
- [Fonctionnalités](#fonctionnalités)
- [Les 16 chapitres](#les-16-chapitres)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Architecture](#architecture)
- [Tests et vérifications](#tests-et-vérifications)
- [Construire les paquets desktop](#construire-les-paquets-desktop)
- [Ressources, traçabilité et licences](#ressources-traçabilité-et-licences)
- [Historique et développement](#historique-et-développement)
- [Limites connues](#limites-connues)
- [Aide-mémoire des commandes](#aide-mémoire-des-commandes)

---

## Présentation

**physim-lab** est une application pédagogique d'apprentissage par la pratique :
chaque chapitre combine une leçon rédigée en français, un éditeur Python
exécuté dans un véritable moteur **Python/NumPy compilé en WebAssembly
(Pyodide)**, un **laboratoire de simulation en direct** dessiné sur canvas
(JavaScript pur, découplé du code de l'apprenant) et un **mini-défi** validé
automatiquement.

Le parcours couvre les fondations du calcul scientifique (algèbre linéaire,
dérivation, discrétisation, vectorisation), les équations différentielles et
aux dérivées partielles, la mécanique classique et le chaos, la mécanique
quantique et les circuits quantiques, les méthodes de Monte Carlo, la haute
performance, les réseaux de tenseurs/MPS, un projet de spécialisation
(Barnes-Hut) puis un capstone de synthèse.

L'application fonctionne **sans connexion réseau** : Pyodide, NumPy et KaTeX
sont embarqués dans `vendor/`. Les liens vers les ressources externes des
leçons s'ouvrent dans le navigateur système uniquement lorsque l'utilisateur
clique dessus.

---

## Fonctionnalités

- **16 chapitres progressifs** — 5 leçons et 1 mini-défi par chapitre, soit
  **96 étapes** ; chaque mini-défi débloque le chapitre suivant.
- **Cours approfondi pour débutant** — chaque leçon suit 11 blocs : prérequis,
  pourquoi, intuition, définition rigoureuse, raisonnement pas à pas, exemples
  résolus, erreurs fréquentes, passage maths → informatique, questions de
  vérification, exercices progressifs et récapitulatif.
- **Python réel dans le navigateur** — Pyodide 0.26.4 + NumPy 1.26.4, exécuté
  dans un Web Worker isolé avec timeout de 12 secondes et réinitialisation du
  moteur en cas de boucle infinie.
- **Validation automatique** — chaque leçon et chaque défi disposent d'une
  suite de tests à oracle indépendant, avec messages pédagogiques ciblés.
- **Laboratoires interactifs temps réel** — canvas 2D, curseurs, préréglages,
  console de métriques ; aucun temps ni `getsizeof` absolu n'est ancré dans
  les tests (seuls compteurs, entiers, résultats bit-exacts et relations
  structurelles le sont).
- **Sauvegarde locale de la progression** — `localStorage`, état indépendant
  par chapitre, codes de l'apprenant conservés, bouton de réinitialisation.
- **Thème sombre / clair** et mise en page à grande police (17 px), contrastes
  AA+, rendu mathématique KaTeX.
- **Traçabilité documentaire** — panneau « Sources & pour aller plus loin »
  dans chaque leçon, relié aux catalogues `RESSOURCES.md` et `INTEGRATION.md`.
- **Application desktop** — Electron avec protocole local `app://`, isolation
  du rendu (`contextIsolation`, `sandbox`, sans accès Node), liens externes
  ouverts dans le navigateur système.

---

## Les 16 chapitres

| # | Chapitre | Thèmes clés | Laboratoire en direct |
|---|---|---|---|
| 1 | Algèbre linéaire pour la physique | vecteurs, norme, produit scalaire/hermitien, valeurs propres | Atelier de transformation |
| 2 | Calcul différentiel et séries de Taylor | dérivée, Taylor, erreur d'approximation, plancher machine | L'erreur selon l'ordre |
| 3 | Discrétisation et erreurs numériques | trapèzes, dérivée sur grille, Richardson, chaleur explicite, CFL | Diffusion en direct |
| 4 | Calcul numérique vectorisé | boucle vs NumPy, broadcasting, `out=`, chrono honnête | Le duel en direct |
| 5 | ÉDO et méthode d'Euler | pas d'Euler, oscillateur harmonique, chute avec frottement, énergie | Dérive d'énergie en direct |
| 6 | Schéma de Runge-Kutta d'ordre 4 (RK4) | pentes 1-2-2-1, polynôme de stabilité, ordre mesuré, duel d'intégrateurs | Duel d'énergie en direct |
| 7 | Mécanique classique simulée | pendule, pendule double, Kepler, N corps, chaos et Lyapunov | Espace des phases en direct |
| 8 | Bases de la mécanique quantique | Dirac, matrices de Pauli, mesure de Born, Hadamard, sphère de Bloch | Sphère de Bloch en direct |
| 9 | Équations aux dérivées partielles | modes, chaleur FTCS 1D/2D, ondes, stabilité de von Neumann | Diffusion thermique 2D en direct |
| 10 | Équation de Schrödinger dépendante du temps (1D) | paquet d'onde, Hamiltonien, évolution spectrale, Crank-Nicolson, tunnel | Paquet d'onde en direct |
| 11 | Circuits quantiques | qubits, portes X/Z/H/S/Y, CNOT, Bell, mesure, interférence | Circuit quantique en direct |
| 12 | Méthodes de Monte Carlo et systèmes à plusieurs corps | rejet, moyenne, échantillonnage préférentiel, Metropolis, Ising 2D | Monte Carlo en direct |
| 13 | Haute Performance | chrono fiable, complexité, profilage, JIT, loi d'Amdahl, partition | Performance en direct |
| 14 | Simulation quantique à grande échelle | mur exponentiel 2ⁿ, kron, CSR, MPS, empreinte mémoire | Moniteur d'empreinte |
| 15 | Projet de spécialisation au choix | cahier des charges, Barnes-Hut, quadtree, critère θ, TEBD/EDO raide | Barnes-Hut en direct |
| 16 | Capstone et bilan | cartographie du parcours, TEBD par valeurs propres, EDO raides, Neumaier, boussole | Banc d'essai des EDO raides |

Les conventions de calcul et les valeurs attendues de chaque chapitre sont
spécifiées dans `SPEC_CH01.md` à `SPEC_CH16.md`.

---

## Installation

### Paquet Debian / Ubuntu (`.deb`)

Téléchargez `physim-lab_1.1.0_amd64.deb` depuis la
[release v1.1.0](https://github.com/mariano07n-sys/physim-lab/releases/tag/v1.1.0)
(ou construisez-le localement, voir plus bas). Le paquet est construit pour
**amd64** (x86-64) :

```bash
sudo apt install ./dist/physim-lab_1.1.0_amd64.deb
```

Ou, si `apt` n'est pas utilisé directement :

```bash
sudo dpkg -i dist/physim-lab_1.1.0_amd64.deb
sudo apt-get -f install
```

Lancement depuis le menu Applications (« physim-lab », catégorie Éducation) ou
en ligne de commande :

```bash
physim-lab
```

Le paquet installe l'application dans `/opt/physim-lab`, l'entrée
`/usr/share/applications/physim-lab.desktop` et les icônes hicolor. Il déclare
les dépendances Electron usuelles (`libgtk-3-0`, `libnss3`, `libxss1`,
`libxtst6`, `libatspi2.0-0`, `libuuid1`, `libsecret-1-0`, `xdg-utils`,
`libnotify4`).

### Windows (`.exe` portable)

`physim-lab-1.1.0-windows-x64-portable.exe` (disponible dans la
[release v1.1.0](https://github.com/mariano07n-sys/physim-lab/releases/tag/v1.1.0))
est un exécutable **portable x64** : aucun installateur ni droit administrateur
n'est nécessaire, il suffit de le lancer. Il embarque l'application complète et
fonctionne hors-ligne.

> Les binaires ne sont pas signés numériquement (aucun certificat configuré).
> Windows SmartScreen peut donc afficher un avertissement au premier
> lancement ; utilisez « Informations complémentaires » → « Exécuter quand
> même » après avoir vérifié l'empreinte SHA-256 ci-dessous.

### Version web locale

La version web statique reste disponible et fonctionne elle aussi hors-ligne
(les dépendances sont dans `vendor/`) :

```bash
cd physim-lab
python3 -m http.server 8060 --bind 127.0.0.1
# ouvrir http://127.0.0.1:8060/app/
```

> Un serveur HTTP local est nécessaire (les `fetch()` des JSON et le Web
> Worker Pyodide ne fonctionnent pas en `file://`). L'application desktop
> s'affranchit de cette contrainte grâce au protocole `app://`.

### Depuis les sources

Prérequis pour le développement et la construction :

- Node.js 20+ (testé avec Node 22.23.4) et npm 10+ ;
- Python 3.10+ pour les outils de test et la génération d'icônes/vendor
  (l'application elle-même n'a pas besoin de Python système : elle embarque
  Pyodide) ;
- sous Linux, les outils usuels de paquetage (`dpkg-deb`, `fakeroot`) et une
  session graphique ou `xvfb-run` pour le test smoke Electron.

```bash
npm install
npm start          # lance l'application Electron en mode développement
npm run smoke      # test de fumée automatique (16 chapitres + Pyodide/NumPy)
npm run dist:linux # construit dist/physim-lab_1.1.0_amd64.deb
npm run dist:win   # construit dist/physim-lab-1.1.0-windows-x64-portable.exe
npm run dist       # construit les deux paquets
```

`node_modules/` et `dist/` sont ignorés par Git. Les dépendances hors-ligne de
`vendor/` sont versionnées et peuvent être régénérées avec
`python3 tools/preparer_vendor.py` (téléchargement Pyodide/NumPy/KaTeX et
vérification SHA-256).

---

## Utilisation

1. **Choisir un chapitre** dans le sélecteur de la barre supérieure. Les
   chapitres se débloquent au fur et à mesure : le mini-défi d'un chapitre
   débloque le suivant. Le chapitre 1 est disponible immédiatement.
2. **Lire la leçon** dans le panneau de gauche, avec ses sources et « Pour
   aller plus loin ».
3. **Écrire le code Python** dans l'éditeur central. Les boutons :
   - **Exécuter** lance le code et affiche la sortie standard dans la console ;
   - **Vérifier** exécute le code puis la suite de validation et affiche les
     diagnostics test par test ;
   - les **indices** graduels se déplient sous l'éditeur.
4. **Explorer le laboratoire** du chapitre dans le panneau de droite : les
   curseurs, préréglages et boutons recalculent la vue en direct, sans
   modifier le code de l'apprenant.
5. **Valider le mini-défi** pour débloquer la suite et afficher le bandeau de
   fin. La progression est sauvegardée automatiquement dans le navigateur ou
   l'application desktop (`localStorage`, clé `physim-lab:v2`).
6. **Réinitialiser la progression** avec le bouton en bas de page (action
   irréversible, à utiliser en connaissance de cause).

Le chapitre 16 terminal affiche le bilan « Fin du prototype — 16 chapitres ».

---

## Architecture

```text
physim-lab/
├── app/
│   ├── index.html          # interface (leçon · éditeur · labo · console)
│   ├── styles.css          # thème sombre/clair, grande police
│   ├── app.js              # moteur UI, 16 chapitres, labos canvas, état
│   └── worker.js           # Worker Pyodide/NumPy (bac-à-sable)
├── content/
│   ├── lecons.json         # chapitre 1
│   ├── lecons_ch02.json … lecons_ch16.json
│   └── lecons/             # départs, tests, références Python par chapitre
├── vendor/
│   ├── pyodide/            # Pyodide 0.26.4 + wheel NumPy 1.26.4
│   ├── katex/              # KaTeX 0.16.11 (CSS, JS, polices)
│   └── LICENCES.md         # licences et empreintes des composants tiers
├── desktop/
│   └── main.js             # processus principal Electron, protocole app://
├── build/
│   ├── icon.png / icon.ico # icônes de l'application
│   └── icons/              # icônes hicolor multi-tailles
├── tools/
│   ├── selftest_ch01.py … selftest_ch16.py
│   ├── pont_labo9.py … pont_labo16.py
│   ├── preparer_vendor.py  # régénère vendor/
│   ├── generer_icone.py    # régénère build/icône*
│   └── ref/                # solutions de référence des leçons
├── docs/
│   ├── screenshot.png      # capture d'écran
│   └── DEVELOPPEMENT.md    # journal détaillé de développement
├── SPEC_CH01.md … SPEC_CH16.md
├── RESSOURCES.md           # catalogue des ressources et licences
├── INTEGRATION.md          # traçabilité pédagogique chapitre par chapitre
├── package.json            # scripts npm + configuration electron-builder
├── package-lock.json
├── README.md
└── dist/                   # paquets générés (non versionnés)
```

### Flux d'exécution

1. **Electron (`desktop/main.js`)** enregistre le protocole privilégié
   `app://` puis sert les fichiers de l'application (y compris ceux contenus
   dans `app.asar`) avec les bons types MIME. La fenêtre charge
   `app://bundle/app/index.html`. Aucun serveur HTTP externe n'est requis.
2. **Le rendu (`app/app.js`)** charge le contenu JSON du chapitre courant via
   `fetch()`, affiche les leçons et pilote les laboratoires canvas. Il crée le
   Worker `app/worker.js` et lui transmet le code de l'apprenant et le harnais
   de tests.
3. **Le Worker (`app/worker.js`)** importe Pyodide depuis
   `vendor/pyodide/`, charge le wheel NumPy local et exécute le Python dans
   un contexte WebAssembly isolé (pas d'accès fichier ni réseau). Le timeout
   de 12 s est géré par le thread principal, qui peut arrêter et recréer le
   Worker.
4. **Les laboratoires** sont des noyaux JavaScript purs, sans accès au code
   Python de l'apprenant. Plusieurs noyaux (Ch. 11-16) sont extraits
   verbatim depuis `app/app.js` par les ponts `tools/pont_labo*.py` et
   comparés bit à bit à un miroir Python.

### Sécurité et vie privée

- `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`,
  `webSecurity: true` : la page n'a aucun accès Node.js.
- Les liens `http(s)` sont interceptés et ouverts dans le navigateur par
  défaut via `shell.openExternal`; la navigation interne de la fenêtre est
  limitée au schéma `app://`.
- Aucune donnée n'est envoyée sur le réseau : Pyodide, NumPy, KaTeX, les
  contenus et les icônes sont locaux. La progression reste dans le stockage
  local de l'application.
- L'instance Electron est unique (`requestSingleInstanceLock`).

### Choix techniques

| Élément | Choix | Version |
|---|---|---|
| Shell desktop | Electron | 45.8.2 |
| Empaquetage | electron-builder | 26.18.0 |
| Python embarqué | Pyodide (WebAssembly) | 0.26.4 |
| Calcul numérique | NumPy pour Pyodide (wheel wasm32) | 1.26.4 |
| Rendu mathématique | KaTeX | 0.16.11 |
| Cible desktop | Linux `.deb` amd64, Windows `.exe` portable x64 | — |

Le paquet `pyodide` du dépôt npm ne contenant que le noyau, le wheel NumPy
est téléchargé séparément depuis le CDN Pyodide puis embarqué dans
`vendor/pyodide/`.

---

## Tests et vérifications

Toutes les vérifications sont reproductibles depuis la racine du projet.

### Suites de validation des chapitres

```bash
for f in tools/selftest_ch*.py; do
  python3 "$f" || { echo "ÉCHEC : $f"; break; }
done
```

Résultat attendu : **16/16 suites OK**, **598 tests unitaires** et
**31 contrôles négatifs probants** (code de retour 0 partout). Chaque suite
teste les leçons avec un oracle indépendant et vérifie que des implémentations
fautives déclenchent bien le message d'erreur prévu.

### Ponts Python↔JS des laboratoires

```bash
for f in tools/pont_labo*.py; do
  python3 "$f" || { echo "ÉCHEC : $f"; break; }
done
```

Les ponts extraient le noyau JavaScript entre marqueurs dans `app/app.js`,
l'exécutent avec Node et comparent les résultats au miroir Python **au bit
près** (empreintes flottantes, séries complètes, compteurs). Les ponts
couvrent les laboratoires des chapitres 9 à 16.

### Vérification syntaxique et test de fumée desktop

```bash
node --check app/app.js
npm run smoke
```

`npm run smoke` démarre Electron avec `PHYSIM_SMOKE=1` et vérifie :

- chargement de `app://bundle/app/index.html` ;
- présence des **16 chapitres** dans le sélecteur ;
- chargement de **KaTeX local** ;
- initialisation de **Pyodide + NumPy locaux** (`moteur : prêt`) ;
- exécution réelle de code Python :
  `import numpy as np; print("SMOKE", float(np.arange(4).sum()))`
  → `SMOKE 6.0` dans la console.

Le même test a été exécuté avec succès sur le binaire extrait du paquet
`.deb` (`PHYSIM_SMOKE=1 /chemin/physim-lab --no-sandbox`).

### Honnêteté des mesures

Conformément à la règle des chapitres 13 à 16, **aucun temps d'exécution ni
`getsizeof` absolu n'est ancré** dans les tests : seuls des compteurs, des
entiers, des résultats bit-exacts ou des relations structurelles sont
vérifiés. Les chronométrages affichés dans les laboratoires sont des mesures
vivantes, jamais des constantes attendues.

---

## Construire les paquets desktop

Les paquets sont générés dans `dist/` (ignoré par Git) :

```bash
npm install
npm run dist        # .deb + .exe portable
# ou séparément
npm run dist:linux
npm run dist:win
```

Artefacts de la version 1.1.0 :

| Fichier | Taille | SHA-256 |
|---|---:|---|
| `dist/physim-lab_1.1.0_amd64.deb` | 101 710 720 octets (≈ 97 Mio) | `09a4e6e8dcbb8e9fa9b7ae161f16c439ddc982c779c3a66d0be702165ffa5ab2` |
| `dist/physim-lab-1.1.0-windows-x64-portable.exe` | 118 448 633 octets (≈ 113 Mio) | `b17303153ec5423240b5ee35317e2e3220d1c476a0ccae6a3cdb9c5154b8f171` |

Ces empreintes correspondent aux constructions du 2026-12-19 (version 1.1.0) et peuvent
changer après reconstruction (horodatage/emballage Electron). Pour vérifier un
artefact :

```bash
sha256sum dist/physim-lab_1.1.0_amd64.deb \
          dist/physim-lab-1.1.0-windows-x64-portable.exe
```

Détails de configuration (`package.json`, champ `build`) :

- `appId` : `org.physimlab.desktop` ; nom produit : `physim-lab` ;
  exécutable Linux : `physim-lab` ; nom desktop : `physim-lab.desktop`.
- `.deb` : architecture `amd64`, catégorie `Education`, entrée de menu
  `/usr/share/applications/physim-lab.desktop`, icônes hicolor 16 à 512 px,
  installation dans `/opt/physim-lab`.
- `.exe` : cible `portable` NSIS x64, icône `build/icon.ico`, aucun
  installateur séparé.
- Les icônes sont régénérables par `python3 tools/generer_icone.py`
  (Pillow requis).
- Le champ `homepage` de `package.json` pointe vers le dépôt
  (`https://github.com/mariano07n-sys/physim-lab`).
- **Signature** : aucun certificat de signature Windows ni clé de dépôt
  Debian n'est configuré. Les paquets sont donc non signés ; signez-les avant
  une distribution large.

### Vérifications effectuées sur les artefacts

- `.deb` : inspection `dpkg-deb -I` / `-c`, extraction dans un répertoire
  temporaire puis test smoke complet **réussi** (16 chapitres, KaTeX,
  Pyodide/NumPy, exécution `SMOKE 6.0`).
- `.exe` portable : archive NSIS contrôlée avec `7z` (contient
  `app-64.7z`, `physim-lab.exe` et `resources/app.asar`) ; le `app.asar`
  extrait de l'exécutable portable, celui de `dist/linux-unpacked` et celui
  de `dist/win-unpacked` ont la **même empreinte SHA-256**
  (`d0a0ce6b9cb0604c4479dac2cd2aae1f5685c9b864d1d62bce52ed848b5f673f`),
  preuve qu'ils embarquent exactement les mêmes ressources.
- Le binaire Windows n'a pas pu être exécuté dans l'environnement de
  construction Linux (Wine 32 bits absent) ; le test fonctionnel desktop a
  été fait sur Electron en développement et sur le paquet `.deb`.

---

## Ressources, traçabilité et licences

- [`RESSOURCES.md`](RESSOURCES.md) : catalogue des ressources pédagogiques
  (françaises d'abord, anglais sinon), avec titres vérifiés, dates de
  vérification HTTP, licences et rôles. Les URL 404 rencontrées sont notées.
- [`INTEGRATION.md`](INTEGRATION.md) : correspondance chapitre par chapitre
  entre les leçons, les sources `r.*` et leur usage précis, avec les valeurs
  ancrées et les vérifications d'ensemble.
- [`docs/DEVELOPPEMENT.md`](docs/DEVELOPPEMENT.md) : ancien README détaillé
  (journal de développement, résultats des 16 suites, spécificités des
  laboratoires et des ponts).
- `SPEC_CH01.md` … `SPEC_CH16.md` : spécifications fonctionnelles et
  pédagogiques de chaque chapitre.
- `vendor/LICENCES.md` : licences des composants tiers embarqués
  (Pyodide MPL-2.0, NumPy BSD-3-Clause, KaTeX MIT) et empreinte SHA-256 du
  wheel NumPy.
- Le code et les contenus propres à physim-lab n'ont pas encore de fichier
  `LICENSE` explicite à la racine ; une licence devra être choisie avant une
  diffusion publique. Les composants tiers conservent leurs licences
  respectives.

---

## Historique et développement

Le projet a été construit par étapes successives, chaque chapitre faisant
l'objet d'une spécification (`SPEC_CHxx.md`), de leçons, d'un laboratoire, de
tests et de contrôles négatifs :

- chapitres 1 à 4 : fondations mathématiques et numériques ;
- chapitres 5 à 7 : équations différentielles, intégrateurs et mécanique
  classique ;
- chapitres 8 et 10-11 : mécanique quantique, Schrödinger et circuits ;
- chapitre 9 : équations aux dérivées partielles ;
- chapitre 12 : Monte Carlo et systèmes à plusieurs corps ;
- chapitres 13-14 : performance et simulation quantique à grande échelle ;
- chapitre 15 : projet de spécialisation (Barnes-Hut) ;
- chapitre 16 : capstone, bilan et clôture du prototype.

L'Étape 19 a ajouté l'empaquetage desktop et la documentation d'ensemble ;
l'Étape 20 (version 1.1.0) a approfondi le contenu pédagogique des 16 chapitres
et reconstruit les paquets desktop `.deb` et `.exe`.
Le journal exhaustif des étapes précédentes reste disponible dans
[`docs/DEVELOPPEMENT.md`](docs/DEVELOPPEMENT.md).

---

## Limites connues

- **Binaires non signés** : SmartScreen peut avertir sous Windows ; aucun
  dépôt APT Debian n'est configuré.
- **Test Windows non exécuté dans cet environnement** : le paquet a été
  construit et contrôlé structurellement, mais son lancement n'a pas pu être
  testé sous Wine (wine32 absent) ; le test smoke a été validé sur Electron
  et sur le `.deb`.
- **Débogage Python limité à stdout** : pas de débogueur pas-à-pas ; les
  variables de l'apprenant persistent entre deux exécutions dans une même
  session moteur (le timeout réinitialise le moteur).
- **Version web locale** : nécessite un serveur HTTP local (pas de `file://`)
  à cause des `fetch()` et du Worker.
- **Réseau** : l'application n'a besoin d'aucun accès réseau ; seuls les
  liens de ressources externes ouverts volontairement quittent le poste.
- **`homepage` de `package.json`** : pointe vers le dépôt GitHub du projet.

---

## Aide-mémoire des commandes

| Commande | Effet |
|---|---|
| `npm start` | lance physim-lab en mode développement Electron |
| `npm run smoke` | test de fumée desktop (16 chapitres, KaTeX, Pyodide/NumPy, exécution Python) |
| `npm run dist:linux` | construit le paquet `.deb` amd64 |
| `npm run dist:win` | construit l'exécutable `.exe` portable x64 |
| `npm run dist` | construit les deux paquets |
| `python3 tools/selftest_chXX.py` | vérifie un chapitre (ex. `selftest_ch16.py`) |
| `python3 tools/pont_labo16.py` | vérifie le pont Python↔JS d'un laboratoire |
| `python3 tools/preparer_vendor.py` | régénère `vendor/` (Pyodide, NumPy, KaTeX) |
| `python3 tools/generer_icone.py` | régénère les icônes de `build/` |
| `python3 -m http.server 8060 --bind 127.0.0.1` | sert la version web locale sur `http://127.0.0.1:8060/app/` |
