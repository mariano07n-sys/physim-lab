"use strict";

/* =====================================================================
   physim-lab — application socle (prototype, Étape 11 : huit chapitres)
   Zones du wireframe : A leçon · B éditeur · C vue live + inspecteur · D console
   ===================================================================== */

const $ = (id) => document.getElementById(id);
const el = {
  objectif: $("objectif"),
  barreRemplie: $("barre-remplie"),
  texteProg: $("texte-progression"),
  zoneLecon: $("lecontenu"),
  listeEtapes: $("liste-etapes"),
  editeur: $("editeur"),
  gutter: $("gutter"),
  btnExec: $("btn-exec"),
  btnVerifier: $("btn-verifier"),
  editeurStatut: $("editeur-statut"),
  zoneIndices: $("zone-indices"),
  puceMoteur: $("etat-moteur"),
  cSortie: $("c-sortie"),
  cTests: $("c-tests"),
  cLabo: $("c-labo"),
  laboMode: $("labo-mode"),
  canvas: $("labo-canvas"),
  btnClair: $("btn-clair"),
};

/* Sources résolues depuis INTEGRATION.md (traçabilité, affichées par leçon) */
const SOURCES = {
  "r.3b1b-eola":     { titre: "3Blue1Brown — Essence of Linear Algebra", lien: "https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab" },
  "r.3b1b-site-la":  { titre: "3Blue1Brown — rubrique Linear Algebra", lien: "https://www.3blue1brown.com/?topic=linear-algebra" },
  "r.mit-1806":      { titre: "MIT OCW — 18.06 Linear Algebra (G. Strang)", lien: "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/" },
  "r.numpy-basics":  { titre: "NumPy — the absolute beginners", lien: "https://numpy.org/doc/stable/user/absolute_beginners.html" },
  "r.numpy-linalg":  { titre: "NumPy — Linear algebra reference", lien: "https://numpy.org/doc/stable/reference/routines.linalg.html" },
  "r.khan-fr":       { titre: "Khan Academy (FR)", lien: "https://fr.khanacademy.org/" },
  "r.mit-1801":      { titre: "MIT OCW — 18.01 Single Variable Calculus", lien: "https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2006/" },
  "r.3b1b-calc":     { titre: "3Blue1Brown — rubrique Calculus", lien: "https://www.3blue1brown.com/?topic=calculus" },
  "r.3b1b-taylor":   { titre: "3Blue1Brown — Taylor series (EoC ch. 11)", lien: "https://www.youtube.com/watch?v=3d6DsjIBzJ4" },
  "r.mit-1801sc":    { titre: "MIT OCW — 18.01SC Single Variable Calculus (Fall 2010)", lien: "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/" },
  "r.sympy":         { titre: "SymPy — documentation", lien: "https://docs.sympy.org/latest/" },
  "r.py-float":      { titre: "Python — Floating-Point Arithmetic (arrondi machine)", lien: "https://docs.python.org/3/tutorial/floatingpoint.html" },
  "r.scilectures":   { titre: "Scientific Python Lectures", lien: "https://lectures.scientific-python.org/" },
  "r.mit-1803sc":    { titre: "MIT OCW — 18.03SC Differential Equations", lien: "https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/" },
  "r.compphysics":   { titre: "Université d'Oslo — Computational Physics (notes)", lien: "https://github.com/CompPhysics/ComputationalPhysics" },
  "r.pdsh":          { titre: "Python Data Science Handbook", lien: "https://github.com/jakevdp/PythonDataScienceHandbook" },
  "r.fdmbook":       { titre: "Langtangen & Linge — Finite Difference Computing with PDEs", lien: "https://hplgit.github.io/fdm-book/doc/web/index.html" },
  "r.mit-18336":     { titre: "MIT OCW — 18.336 Numerical Methods for PDEs (Spring 2009)", lien: "https://ocw.mit.edu/courses/18-336-numerical-methods-for-partial-differential-equations-spring-2009/" },
  "r.numerical-tours": { titre: "Numerical Tours — branch Python", lien: "https://www.numerical-tours.com/python/" },
  "r.numpy-bcast":   { titre: "NumPy — Broadcasting", lien: "https://numpy.org/doc/stable/user/basics.broadcasting.html" },
  "r.py-time":       { titre: "Python — module time (perf_counter, horloge monotone)", lien: "https://docs.python.org/3/library/time.html" },
  "r.wiki-euler":    { titre: "Wikipédia — Méthode d'Euler (FR)", lien: "https://fr.wikipedia.org/wiki/M%C3%A9thode_d%27Euler" },
  "r.wiki-sympl":    { titre: "Wikipédia — Semi-implicit Euler method", lien: "https://en.wikipedia.org/wiki/Semi-implicit_Euler_method" },
  "r.wiki-drag":     { titre: "Wikipédia — Drag (physics)", lien: "https://en.wikipedia.org/wiki/Drag_(physics)" },
  "r.wiki-rk4":      { titre: "Wikipédia — Méthodes de Runge-Kutta (FR)", lien: "https://fr.wikipedia.org/wiki/M%C3%A9thodes_de_Runge-Kutta" },
  "r.scipy-ivp":     { titre: "SciPy — solve_ivp (docs)", lien: "https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html" },
  "r.wiki-dpend":    { titre: "Wikipédia — Pendule double (FR)", lien: "https://fr.wikipedia.org/wiki/Pendule_double" },
  "r.myphysicslab":  { titre: "myPhysicsLab — Double Pendulum", lien: "https://www.myphysicslab.com/pendulum/double-pendulum-en.html" },
  "r.wiki-nbody":    { titre: "Wikipédia — Problème à N corps (FR)", lien: "https://fr.wikipedia.org/wiki/Probl%C3%A8me_%C3%A0_N_corps" },
  "r.wiki-kepler":   { titre: "Wikipédia — Lois de Kepler (FR)", lien: "https://fr.wikipedia.org/wiki/Lois_de_Kepler" },
  "r.wiki-lyapunov": { titre: "Wikipédia — Exposant de Liapounov (FR)", lien: "https://fr.wikipedia.org/wiki/Exposant_de_Lyapunov" },
  "r.wiki-braket":   { titre: "Wikipédia — Notation bra-ket (FR)", lien: "https://fr.wikipedia.org/wiki/Notation_bra-ket" },
  "r.wiki-qubit":    { titre: "Wikipédia — Qubit (FR)", lien: "https://fr.wikipedia.org/wiki/Qubit" },
  "r.wiki-pauli":    { titre: "Wikipédia — Matrices de Pauli (FR)", lien: "https://fr.wikipedia.org/wiki/Matrices_de_Pauli" },
  "r.wiki-postulats": { titre: "Wikipédia — Postulats de la mécanique quantique (FR)", lien: "https://fr.wikipedia.org/wiki/Postulats_de_la_m%C3%A9canique_quantique" },
  "r.wiki-bloch":    { titre: "Wikipédia — Sphère de Bloch (FR)", lien: "https://fr.wikipedia.org/wiki/Sph%C3%A8re_de_Bloch" },
  "r.ibm-bqi":       { titre: "IBM Quantum Learning — Basics of Quantum Information", lien: "https://learning.quantum.ibm.com/course/basics-of-quantum-information" },
  "r.mit-804":       { titre: "MIT OCW — 8.04 Quantum Physics I", lien: "https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/" },
  "r.preskill":      { titre: "John Preskill — site officiel (Ph219)", lien: "https://preskill.caltech.edu/" },
  "r.aaronson":      { titre: "Scott Aaronson — Quantum Computing Since Democritus", lien: "https://www.scottaaronson.com/democritus/" },
  "r.wiki-chaleur":  { titre: "Wikipédia — Équation de la chaleur (FR)", lien: "https://fr.wikipedia.org/wiki/%C3%89quation_de_la_chaleur" },
  "r.wiki-ondes":    { titre: "Wikipédia — Équation des ondes (FR)", lien: "https://fr.wikipedia.org/wiki/%C3%89quation_d%27onde" },
  "r.wiki-diff-finies": { titre: "Wikipédia — Méthode des différences finies (FR)", lien: "https://fr.wikipedia.org/wiki/M%C3%A9thode_des_diff%C3%A9rences_finies" },
  "r.wiki-cfl":      { titre: "Wikipédia — Nombre de Courant (FR)", lien: "https://fr.wikipedia.org/wiki/Nombre_de_Courant" },
  "r.wiki-conduction": { titre: "Wikipédia — Conduction thermique (FR)", lien: "https://fr.wikipedia.org/wiki/Conduction_thermique" },
  "r.wiki-schrodinger": { titre: "Wikipédia — Équation de Schrödinger (FR)", lien: "https://fr.wikipedia.org/wiki/%C3%89quation_de_Schr%C3%B6dinger" },
  "r.wiki-paquet":     { titre: "Wikipédia — Paquet d'onde (FR)", lien: "https://fr.wikipedia.org/wiki/Paquet_d%27ondes" },
  "r.wiki-tunnel":     { titre: "Wikipédia — Effet tunnel (FR)", lien: "https://fr.wikipedia.org/wiki/Effet_tunnel" },
  "r.wiki-cn":         { titre: "Wikipédia — Méthode de Crank-Nicolson (FR)", lien: "https://fr.wikipedia.org/wiki/M%C3%A9thode_de_Crank-Nicolson" },
  "r.wiki-thomas":     { titre: "Wikipédia — Algorithme de Thomas (FR)", lien: "https://fr.wikipedia.org/wiki/Algorithme_de_Thomas" },
  "r.wiki-circuits":   { titre: "Wikipédia — Circuit quantique (FR)", lien: "https://fr.wikipedia.org/wiki/Circuit_quantique" },
  "r.wiki-portes":     { titre: "Wikipédia — Porte quantique (FR)", lien: "https://fr.wikipedia.org/wiki/Porte_quantique" },
  "r.wiki-superposition": { titre: "Wikipédia — Principe de superposition quantique (FR)", lien: "https://fr.wikipedia.org/wiki/Superposition_quantique" },
  "r.wiki-intrication": { titre: "Wikipédia — Intrication quantique (FR)", lien: "https://fr.wikipedia.org/wiki/Intrication_quantique" },
  "r.wiki-bell":       { titre: "Wikipédia — États de Bell (FR)", lien: "https://fr.wikipedia.org/wiki/%C3%89tats_de_Bell" },
  "r.wiki-montecarlo": { titre: "Wikipédia — Méthode de Monte-Carlo (FR)", lien: "https://fr.wikipedia.org/wiki/M%C3%A9thode_de_Monte-Carlo" },
  "r.wiki-pseudo-alea": { titre: "Wikipédia — Générateur de nombres pseudo-aléatoires (FR)", lien: "https://fr.wikipedia.org/wiki/G%C3%A9n%C3%A9rateur_de_nombres_pseudo-al%C3%A9atoires" },
  "r.wiki-grands-nombres": { titre: "Wikipédia — Loi des grands nombres (FR)", lien: "https://fr.wikipedia.org/wiki/Loi_des_grands_nombres" },
  "r.wiki-ech-pref":   { titre: "Wikipédia — Échantillonnage préférentiel (FR)", lien: "https://fr.wikipedia.org/wiki/%C3%89chantillonnage_pr%C3%A9f%C3%A9rentiel" },
  "r.wiki-markov":     { titre: "Wikipédia — Chaîne de Markov (FR)", lien: "https://fr.wikipedia.org/wiki/Cha%C3%AEne_de_Markov" },
  "r.wiki-metropolis": { titre: "Wikipédia — Algorithme de Metropolis-Hastings (FR)", lien: "https://fr.wikipedia.org/wiki/Algorithme_de_Metropolis-Hastings" },
  "r.wiki-ising":      { titre: "Wikipédia — Modèle d'Ising (FR)", lien: "https://fr.wikipedia.org/wiki/Mod%C3%A8le_d%27Ising" },
  "r.wiki-transition": { titre: "Wikipédia — Transition de phase (FR)", lien: "https://fr.wikipedia.org/wiki/Transition_de_phase" },
  "r.krauth":          { titre: "Coursera (ENS) — Statistical Mechanics: Algorithms and Computations (W. Krauth)", lien: "https://www.coursera.org/learn/statistical-mechanics" },
  "r.wiki-complexite": { titre: "Wikipédia — Analyse de la complexité des algorithmes (FR)", lien: "https://fr.wikipedia.org/wiki/Analyse_de_la_complexit%C3%A9_des_algorithmes" },
  "r.wiki-landau":     { titre: "Wikipédia — Comparaison asymptotique (notation de Landau, FR)", lien: "https://fr.wikipedia.org/wiki/Notation_de_Landau" },
  "r.wiki-profilage":  { titre: "Wikipédia — Profilage (programmation) (FR)", lien: "https://fr.wikipedia.org/wiki/Profilage_de_code" },
  "r.wiki-optimisation": { titre: "Wikipédia — Optimisation de code (FR)", lien: "https://fr.wikipedia.org/wiki/Optimisation_du_code" },
  "r.wiki-jit":        { titre: "Wikipédia — Compilation à la volée (FR)", lien: "https://fr.wikipedia.org/wiki/Compilation_%C3%A0_la_vol%C3%A9e" },
  "r.wiki-numba":      { titre: "Wikipédia — Numba (FR)", lien: "https://fr.wikipedia.org/wiki/Numba" },
  "r.wiki-amdahl":     { titre: "Wikipédia — Loi d'Amdahl (FR)", lien: "https://fr.wikipedia.org/wiki/Loi_d%27Amdahl" },
  "r.wiki-gil":        { titre: "Wikipédia — Global interpreter lock (GIL, FR)", lien: "https://fr.wikipedia.org/wiki/Global_interpreter_lock" },
  "r.wiki-parallelisme": { titre: "Wikipédia — Parallélisme (informatique) (FR)", lien: "https://fr.wikipedia.org/wiki/Parall%C3%A9lisme_(informatique)" },
  "r.py-multiprocessing": { titre: "Python — module multiprocessing (Process-based parallelism)", lien: "https://docs.python.org/3/library/multiprocessing.html" },
  "r.py-profile":      { titre: "Python — module profile / cProfile (profilage)", lien: "https://docs.python.org/3/library/profile.html" },
  "r.numba":           { titre: "Numba — A High Performance Python Compiler (docs)", lien: "https://numba.pydata.org/" },
  "r.wiki-croissance": { titre: "Wikipédia — Croissance exponentielle (FR)", lien: "https://fr.wikipedia.org/wiki/Croissance_exponentielle" },
  "r.wiki-produit-t":  { titre: "Wikipédia — Produit tensoriel (FR)", lien: "https://fr.wikipedia.org/wiki/Produit_tensoriel" },
  "r.wiki-hilbert":    { titre: "Wikipédia — Espace de Hilbert (FR)", lien: "https://fr.wikipedia.org/wiki/Espace_de_Hilbert" },
  "r.wiki-creuse":     { titre: "Wikipédia — Matrice creuse (FR)", lien: "https://fr.wikipedia.org/wiki/Matrice_creuse" },
  "r.scipy-sparse":    { titre: "SciPy — Sparse arrays (scipy.sparse) (docs)", lien: "https://docs.scipy.org/doc/scipy/reference/sparse.html" },
  "r.wiki-mps":        { titre: "Wikipédia — Matrix product state (EN)", lien: "https://en.wikipedia.org/wiki/Matrix_product_state" },
  "r.wiki-tenseurs":   { titre: "Wikipédia — Tensor network (EN)", lien: "https://en.wikipedia.org/wiki/Tensor_network" },
  "r.orus":            { titre: "R. Orús — A Practical Introduction to Tensor Networks: MPS and PEPS (arXiv 1306.2164)", lien: "https://arxiv.org/abs/1306.2164" },
  "r.tensornetwork":   { titre: "Tensor Network (tensornetwork.org)", lien: "https://tensornetwork.org/" },
  "r.tenpy":           { titre: "TeNPy — Tensor Network Python (docs)", lien: "https://tenpy.readthedocs.io/en/latest/" },
  "r.py-sys":          { titre: "Python — module sys (getsizeof)", lien: "https://docs.python.org/3/library/sys.html" },
  "r.py-tracemalloc":  { titre: "Python — module tracemalloc (trace mémoire)", lien: "https://docs.python.org/3/library/tracemalloc.html" },
  "r.wiki-barneshut": { titre: "Wikipédia — Barnes–Hut simulation (EN)", lien: "https://en.wikipedia.org/wiki/Barnes%E2%80%93Hut_simulation" },
  "r.nature-barnes":   { titre: "Nature — A hierarchical O(N log N) force-calculation algorithm (1986)", lien: "https://www.nature.com/articles/324446a0" },
  "r.wiki-quadtree":   { titre: "Wikipédia — Quadtree (EN)", lien: "https://en.wikipedia.org/wiki/Quadtree" },
  "r.plos-wilson":     { titre: "PLOS Biology — Best Practices for Scientific Computing", lien: "https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1001745" },
  "r.arxiv-vidal":     { titre: "arXiv — Vidal, Efficient simulation of one-dimensional quantum many-body systems (TEBD)", lien: "https://arxiv.org/abs/quant-ph/0310089" },
  "r.arxiv-schollwock":{ titre: "arXiv — Schollwöck, The density-matrix renormalization group in the age of matrix product states", lien: "https://arxiv.org/abs/1008.3477" },
  "r.wiki-stiff":      { titre: "Wikipédia — Stiff equation (EN)", lien: "https://en.wikipedia.org/wiki/Stiff_equation" },
  "r.wiki-raide-fr":   { titre: "Wikipédia — Équation différentielle raide (FR)", lien: "https://fr.wikipedia.org/wiki/%C3%89quation_diff%C3%A9rentielle_raide" },
  "r.wiki-stabilite-num": { titre: "Wikipédia — Stabilité numérique (FR)", lien: "https://fr.wikipedia.org/wiki/Stabilit%C3%A9_num%C3%A9rique" },
  "r.wiki-analyse-num": { titre: "Wikipédia — Analyse numérique (FR)", lien: "https://fr.wikipedia.org/wiki/Analyse_num%C3%A9rique" },
  "r.wiki-svd":        { titre: "Wikipédia — Décomposition en valeurs singulières (FR)", lien: "https://fr.wikipedia.org/wiki/D%C3%A9composition_en_valeurs_singuli%C3%A8res" },
  "r.wiki-entropie-intric": { titre: "Wikipédia — Entropy of entanglement (EN)", lien: "https://en.wikipedia.org/wiki/Entropy_of_entanglement" },
  "r.wiki-kahan":      { titre: "Wikipédia — Kahan summation algorithm (EN)", lien: "https://en.wikipedia.org/wiki/Kahan_summation_algorithm" },
  "r.wiki-virgule-flottante": { titre: "Wikipédia — Virgule flottante (FR)", lien: "https://fr.wikipedia.org/wiki/Virgule_flottante" },
  "r.wiki-arrondi":    { titre: "Wikipédia — Erreur d'arrondi (FR)", lien: "https://fr.wikipedia.org/wiki/Erreur_d%27arrondi" },
  "r.py-math":         { titre: "Python — module math (docs)", lien: "https://docs.python.org/3/library/math.html" },
};

/* Registre des chapitres (INTEGRATION.md : un JSON de contenu par chapitre) */
const CHAPITRES = [
  { num: 1, titre: "Algèbre linéaire pour la physique", json: "../content/lecons.json", labo: "transforme" },
  { num: 2, titre: "Calcul différentiel et séries de Taylor", json: "../content/lecons_ch02.json", labo: "erreur-ordre" },
  { num: 3, titre: "Discrétisation et erreurs numériques", json: "../content/lecons_ch03.json", labo: "diffusion" },
  { num: 4, titre: "Calcul numérique vectorisé", json: "../content/lecons_ch04.json", labo: "benchmark" },
  { num: 5, titre: "ÉDO et méthode d'Euler", json: "../content/lecons_ch05.json", labo: "euler" },
  { num: 6, titre: "Schéma de Runge-Kutta d'ordre 4 (RK4)", json: "../content/lecons_ch06.json", labo: "rk4" },
  { num: 7, titre: "Mécanique classique simulée", json: "../content/lecons_ch07.json", labo: "phases" },
  { num: 8, titre: "Bases de la mécanique quantique", json: "../content/lecons_ch08.json", labo: "bloch" },
  { num: 9, titre: "Équations aux dérivées partielles", json: "../content/lecons_ch09.json", labo: "diffusion2d" },
  { num: 10, titre: "Équation de Schrödinger dépendante du temps (1D)", json: "../content/lecons_ch10.json", labo: "paquet" },
  { num: 11, titre: "Circuits quantiques", json: "../content/lecons_ch11.json", labo: "circuit" },
  { num: 12, titre: "Méthodes de Monte Carlo et systèmes à plusieurs corps", json: "../content/lecons_ch12.json", labo: "montecarlo" },
  { num: 13, titre: "Haute Performance", json: "../content/lecons_ch13.json", labo: "performance" },
  { num: 14, titre: "Simulation quantique à grande échelle", json: "../content/lecons_ch14.json", labo: "moniteur" },
  { num: 15, titre: "Projet de spécialisation au choix", json: "../content/lecons_ch15.json", labo: "barneshut" },
  { num: 16, titre: "Capstone et bilan", json: "../content/lecons_ch16.json", labo: "banc-essai" },
];

const CLE_ETAT = "physim-lab:v2";
let contenu = null;
let ordre = [];
let parId = {};
let etat = chargerEtat();
let worker = null;
let workerPret = false;
let runEnCours = false;
let executionEncours = null;
const cacheFichiers = new Map();
const cacheContenus = new Map();

/* ================= État (par chapitre) ================= */

function chapitreEtat(num) {
  if (!etat.ch[num]) etat.ch[num] = { validees: {}, codes: {}, courante: "l1", echecs: {} };
  return etat.ch[num];
}
function ET() { /* état du chapitre courant */
  return chapitreEtat(etat.chapitre);
}

function chargerEtat() {
  const defaut = { chapitre: 1, ch: {}, clair: false, labo: null, labo2: null, labo3: null,
    labo4: { noyau: "somme", taille: 4, reps: 3 },
    labo5: { noyau: "oscillateur", dt: -1.3, gamma: 0.6, exacte: true },
    labo6: { dt: 0.25, n: 50, exacte: true },
    labo7: { th1: 2.8, th2: 2.2, duree: 10, jumelle: true },
    labo8: { theta: Math.PI / 3, phi: Math.PI / 4, proj: true, vyaw: 0.0, vpitch: 0.55 },
    labo9: { r: 0.20, vitesse: 6, pinceau: 3.2, iso: true },
    labo10: { v0: 1.0, a: 0.6, p0: 1.0, vitesse: 6 },
    labo11: { circuit: ["H:0", "C:0>1"] },
    labo12: { mode: "ising", T: 2.0, vitesse: 6 },
    labo13: { moteur: "naif", n: 200 },
    labo14: { n: 10, chi: 8 },
    labo15: { theta: 0.5, n: 100 },
    labo16: { lam: 50, n: 20 } };
  let base = null;
  try {
    const brut = localStorage.getItem(CLE_ETAT) || localStorage.getItem("physim-lab:v1");
    if (brut) base = JSON.parse(brut);
  } catch (e) { /* stockage indisponible : état en mémoire */ }
  if (base && base.ch) {
    base.clair = !!base.clair;
    return Object.assign(defaut, base);
  }
  if (base && base.validees) {
    /* migration du prototype Étape 4 (état global) vers l'état par chapitre */
    return Object.assign(defaut, {
      clair: !!base.clair,
      labo: base.labo || null,
      ch: { "1": { validees: base.validees, codes: base.codes || {}, courante: base.courante || "l1", echecs: base.echecs || {} } },
    });
  }
  return defaut;
}
function sauver() {
  try { localStorage.setItem(CLE_ETAT, JSON.stringify(etat)); } catch (e) { /* silencieux */ }
}

/* ================= Entrée ================= */

async function init() {
  if (!chapitreDeverrouille(etat.chapitre)) etat.chapitre = 1;
  if (etat.clair) document.body.classList.add("clair");
  bindUI();
  demarrerWorker();
  initLabo();
  initLabo2();
  initLabo3();
  initLabo4();
  initLabo5();
  initLabo6();
  initLabo7();
  initLabo8();
  initLabo9();
  initLabo10();
  initLabo11();
  initLabo12();
  initLabo13();
  initLabo14();
  initLabo15();
  initLabo16();
  await activerChapitre();
}

async function activerChapitre() {
  await chargerContenu(etat.chapitre);
  const chap = CHAPITRES.find((c) => c.num === etat.chapitre);
  $("etiquette-chapitre").textContent = "CHAPITRE " + chap.num;
  $("titre-chapitre-h1").textContent = chap.titre;
  el.objectif.textContent = contenu.objectif;
  document.title = "physim-lab — Chapitre " + chap.num + " : " + chap.titre;
  construireSelChapitres();
  construireListeEtapes();
  majBarre();
  await afficherLecon(estDeverrouillee(ET().courante) ? ET().courante : "l1");
}

async function chargerContenu(num) {
  const chap = CHAPITRES.find((c) => c.num === num);
  if (cacheContenus.has(num)) {
    contenu = cacheContenus.get(num);
  } else {
    contenu = await chargerJSON(chap.json);
    cacheContenus.set(num, contenu);
  }
  ordre = contenu.lecons.map((l) => l.id).concat([contenu.minidefi.id]);
  parId = {};
  contenu.lecons.forEach((l) => { parId[l.id] = l; });
  parId[contenu.minidefi.id] = contenu.minidefi;
}

function chapitreDeverrouille(num) {
  if (num <= 1) return true;
  if (!CHAPITRES.some((c) => c.num === num)) return false;
  return chapitreEtat(num - 1).validees["defi"] === true;
}

function changerChapitre(num) {
  if (!chapitreDeverrouille(num)) return;
  etat.chapitre = num;
  sauver();
  activerChapitre().catch((e) => logSortie("Erreur de changement de chapitre : " + e));
}

function chargerJSON(u) { return fetch(u).then((r) => r.json()); }
async function chargerTexte(u) {
  if (!cacheFichiers.has(u)) cacheFichiers.set(u, await (await fetch(u)).text());
  return cacheFichiers.get(u);
}

/* ================= Panneau A : étapes ================= */

function estValidee(id) { return !!ET().validees[id]; }
function nbrValidees() { return ordre.filter(estValidee).length; }

function estDeverrouillee(id) {
  const i = ordre.indexOf(id);
  if (i <= 0) return true;
  return ordre.slice(0, i).every(estValidee);
}

function construireListeEtapes() {
  el.listeEtapes.innerHTML = "";
  ordre.forEach((id, i) => {
    const lec = parId[id];
    const b = document.createElement("button");
    b.className = "etape-bouton";
    b.dataset.id = id;
    b.disabled = !estDeverrouillee(id);
    if (estValidee(id)) b.classList.add("validee");
    b.textContent = (i + 1) + ". " + lec.titre;
    b.onclick = () => { if (!b.disabled) afficherLecon(id); };
    el.listeEtapes.appendChild(b);
  });
}

function construireSelChapitres() {
  const sel = $("sel-chapitre");
  sel.innerHTML = "";
  CHAPITRES.forEach((chap) => {
    const op = document.createElement("option");
    op.value = String(chap.num);
    op.textContent = "Chapitre " + chap.num + " — " + chap.titre;
    const libre = chapitreDeverrouille(chap.num);
    op.disabled = !libre;
    op.selected = (etat.chapitre === chap.num);
    if (!libre) op.textContent += " (verrouillé : valide d'abord le mini-défi du chapitre précédent)";
    sel.appendChild(op);
  });
}

async function afficherLecon(id) {
  ET().courante = id; sauver();
  Array.from(el.listeEtapes.children).forEach((b) => {
    b.classList.toggle("courante", b.dataset.id === id);
  });

  const lec = parId[id];
  const num = ordre.indexOf(id) + 1;
  const defi = (id === contenu.minidefi.id);
  let html = "<h2>" + num + ". " + lec.titre + "</h2>" + lec.theorie_html;
  html += '<p class="consigne"><strong>Consigne :</strong> ' + lec.consigne + "</p>";

  const sources = lec.sources.map((s) =>
    '<li><a href="' + SOURCES[s.id].lien + '" target="_blank" rel="noreferrer">' + SOURCES[s.id].titre + "</a> — " + s.role + ".</li>"
  ).join("");
  html += '<p class="sous-titre-panneau">SOURCES &amp; POUR ALLER PLUS LOIN</p>';
  html += '<ul class="sources-pedagogiques">' + sources + "</ul>";

  if (defi && ET().validees[contenu.minidefi.id]) {
    html += '<div id="bandeau-suivant">' + contenu.suivant.banniere + "</div>";
  }
  el.zoneLecon.innerHTML = html;
  renderMath();

  await chargerCodeLecon(id);
  majIndices();
  majModesLabo();
}

function renderMath() {
  if (window.renderMathInElement) {
    window.renderMathInElement(el.zoneLecon, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "$", right: "$", display: false },
      ],
      throwOnError: false,
    });
  }
}

async function chargerCodeLecon(id) {
  if (typeof ET().codes[id] === "string") { setCode(ET().codes[id]); return; }
  setCode(await chargerTexte(parId[id].depart));
}
function setCode(t) { el.editeur.value = t; majGutter(); }

function majGutter() {
  const n = el.editeur.value.split("\n").length;
  if (Number(el.gutter.dataset.n) === n) return;
  el.gutter.dataset.n = n;
  el.gutter.textContent = Array.from({ length: n }, (_, i) => i + 1).join("\n");
}

/* ================= B. Exécution et validation ================= */

function bindUI() {
  el.editeur.addEventListener("input", () => {
    majGutter();
    ET().codes[ET().courante] = el.editeur.value;
    sauver();
  });
  el.editeur.addEventListener("scroll", () => { el.gutter.scrollTop = el.editeur.scrollTop; });
  el.btnExec.onclick = () => lancer("exec");
  el.btnVerifier.onclick = () => lancer("verifier");
  $("sel-chapitre").addEventListener("change", (ev) => {
    const num = Number(ev.target.value);
    if (Number.isInteger(num)) changerChapitre(num);
  });
  el.btnClair.onclick = () => {
    document.body.classList.toggle("clair");
    etat.clair = document.body.classList.contains("clair");
    sauver();
  };
  $("btn-reinit").onclick = () => {
    if (confirm("Effacer la progression, les codes et les compteurs d'échecs ?")) {
      localStorage.removeItem(CLE_ETAT);
      location.reload();
    }
  };
  el.laboMode.onchange = () => { etat.laboMode = el.laboMode.value; sauver(); dessiner(); };
}

function setBoutons(actifs) {
  el.btnExec.disabled = !actifs;
  el.btnVerifier.disabled = !actifs || !estDeverrouillee(ET().courante);
}

function puce(txt, classe) {
  el.puceMoteur.textContent = txt;
  el.puceMoteur.className = "puce " + (classe || "");
}

async function lancer(kind) {
  if (!worker) { statut("moteur indisponible"); return; }
  if (runEnCours) { statut("exécution déjà en cours…"); return; }
  runEnCours = true; setBoutons(false);
  statut("…");

  const id = ET().courante;
  const code = el.editeur.value;
  ET().codes[id] = code; sauver();

  el.cSortie.textContent = "";
  el.cTests.textContent = kind === "verifier" ? "" : "(exécution sans validation)";
  executionEncours = { kind, id };

  let harness = null;
  if (kind === "verifier") {
    harness = await chargerTexte(parId[id].harness);
    el.cTests.innerHTML = "<em>Validation en cours…</em>";
  }
  const limite = (contenu.temps_execution_max_s || 12) * 1000;
  executionEncours.tmo = setTimeout(causeTimeout, limite);
  worker.postMessage({ type: "run", code, harness });
}

function statut(t) { el.editeurStatut.textContent = t; }

function causeTimeout() {
  logSortie("⏱ Dépassement du temps imparti (" + (contenu.temps_execution_max_s || 12) + " s).");
  el.cTests.innerHTML = '<span class="t-ligne t-echec">✖ dépassement de temps</span>' +
    '<span class="t-ligne">« Ta fonction tourne trop longtemps — revois ta boucle : évite les boucles infinies, borne ta condition d\'arrêt. Le moteur a été réinitialisé. »</span>';
  puce("moteur : réinitialisation", "echec");
  terminerExecution();
  if (worker) worker.terminate();
  demarrerWorker();
}

function terminerExecution() {
  if (executionEncours && executionEncours.tmo) clearTimeout(executionEncours.tmo);
  executionEncours = null;
  runEnCours = false;
  setBoutons(true);
}

function demarrerWorker() {
  worker = null; workerPret = false;
  try { worker = new Worker("worker.js"); }
  catch (e) { puce("moteur : indisponible", "echec"); return; }
  worker.onmessage = surMessageWorker;
  worker.onerror = (ev) => { puce("moteur : erreur", "echec"); logSortie("Erreur moteur : " + ev.message); };
  puce("moteur : initialisation…", "attente");
  worker.postMessage({ type: "init" });
}

function surMessageWorker(mEvent) {
  const m = mEvent.data;
  switch (m.type) {
    case "statut": puce("moteur : " + m.texte, "attente"); break;
    case "pret": workerPret = true; puce("moteur : prêt", "ok"); statut("prêt"); break;
    case "stdout": logSortie(m.texte); break;
    case "erreur_apprenant":
      logSortie("— fin de sortie —");
      el.cTests.innerHTML = '<span class="t-ligne t-echec">✖ erreur d\'exécution</span>' +
        '<span class="t-ligne">' + echappement(String(m.texte).slice(0, 400)) + "</span>" +
        '<span class="t-ligne">' + messagePedagogique(m.texte) + "</span>";
      statut("erreur d'exécution");
      terminerExecution();
      break;
    case "erreur_tests":
      logSortie("(suite de validation : erreur interne)");
      el.cTests.innerHTML = '<span class="t-ligne t-echec">✖ erreur interne des tests</span>' +
        '<span class="t-ligne">' + echappement(String(m.texte).slice(0, 400)) + "</span>";
      statut("erreur de tests");
      terminerExecution();
      break;
    case "resultats":
      traiterResultats(m.tests, executionEncours ? executionEncours.kind : "exec", executionEncours ? executionEncours.id : etat.courante);
      statut(m.tests.every((t) => t.ok) ? "✔ tout passe" : "✖ des tests échouent — voir la console");
      terminerExecution();
      break;
    case "fin_exec":
      // Fin d'une exécution simple (sans suite de validation) ou appels en double.
      if (runEnCours) { statut("exécution terminée"); terminerExecution(); }
      break;
    case "labo-donnees":
      if (!labo4Tmo) break;                 /* réponse obsolète : ignorée */
      clearTimeout(labo4Tmo); labo4Tmo = null;
      runEnCours = false; setBoutons(true);
      if (lab4.btn) lab4.btn.disabled = false;
      labo4Res = m.donnees || null;
      statut("✔ mesure terminée");
      puce("moteur : prêt", "ok");
      dessiner();
      break;
    case "labo-erreur":
      if (!labo4Tmo) break;
      clearTimeout(labo4Tmo); labo4Tmo = null;
      runEnCours = false; setBoutons(true);
      if (lab4.btn) lab4.btn.disabled = false;
      puce("moteur : prêt", "echec");
      statut("erreur de mesure");
      logSortie("Mesure impossible : " + String(m.texte || "").slice(0, 300));
      dessiner();
      break;
  }
}

function echappement(s) {
  return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function messagePedagogique(err) {
  const s = String(err);
  if (/SyntaxError/.test(s)) {
    return "« Le moteur n'a pas pu lire ton code — souvent une parenthèse ou un deux-points » manquant. La ligne est indiquée ci-dessus. »";
  }
  if (/NameError/.test(s)) {
    return "« Nom inconnu : la variable ou la fonction citée n'existe pas encore. As-tu bien écrit `def nom(...):` sans faute d'orthographe ? »";
  }
  if (/RecursionError/.test(s)) {
    return "« Une fonction s'appelle elle-même sans condition d'arrêt. Ici, une simple boucle suffit. »";
  }
  if (/ValueError|shape|broadcast/i.test(s)) {
    return "« Problème de forme de tableaux NumPy : un vecteur s'écrit np.array([...]), pas une liste Python mélangée. »";
  }
  return "« Erreur d'exécution : relis le message Python ci-dessus. »";
}

function logSortie(t) {
  if (el.cSortie.textContent === "—") el.cSortie.textContent = "";
  el.cSortie.textContent += t + "\n";
  el.cSortie.scrollTop = el.cSortie.scrollHeight;
}

function traiterResultats(tests, kind, idLecon) {
  const lignes = tests.map((t) =>
    t.ok
      ? '<span class="t-ligne t-ok">✔ ' + echappement(t.nom) + "</span>"
      : '<span class="t-ligne t-echec">✖ ' + echappement(t.nom) + "</span>" +
        '<span class="t-ligne">↳ ' + echappement(t.message) + "</span>"
  );
  el.cTests.innerHTML = lignes.join("") ||
    '<span class="t-ligne t-echec">✖ aucune suite de tests disponible</span>';

  const nbEchecs = tests.filter((t) => !t.ok).length;
  if (kind === "verifier") {
    if (nbEchecs === 0) valider(idLecon);
    else {
      ET().echecs[idLecon] = (ET().echecs[idLecon] || 0) + 1;
      majIndices();
      sauver();
    }
  }
}

function valider(idLecon) {
  const dejaval = estValidee(idLecon);
  ET().validees[idLecon] = true;
  delete ET().echecs[idLecon];
  majBarre();
  construireListeEtapes();
  construireSelChapitres();
  majModesLabo();
  if (!dejaval) {
    const lec = parId[idLecon];
    el.cTests.insertAdjacentHTML("beforeend",
      '<span class="t-ligne t-ok">🎉 Étape validée : ' + echappement(lec.titre) + "</span>");
    if (idLecon === contenu.minidefi.id) afficherLecon(idLecon); // affiche le bandeau « suite du parcours »
  }
  sauver();
}

function majBarre() {
  const n = nbrValidees(), total = contenu ? contenu.progression_total : 6;
  el.barreRemplie.style.width = (100 * n / total).toFixed(1) + "%";
  if (el.texteProg) el.texteProg.textContent = n + " / " + total;
}

function majIndices() {
  const id = ET().courante;
  const lec = parId[id];
  const echecs = ET().echecs[id] || 0;
  const seuils = [2, 4, 6];
  let html = "";
  seuils.forEach((seuil, i) => {
    if (echecs >= seuil && lec.hints && lec.hints[i]) {
      html += '<div class="indice">' + echappement(lec.hints[i]) + "</div>";
    }
  });
  el.zoneIndices.innerHTML = html;
}

/* ================= C. Laboratoire ================= */

function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const NUAGE = (() => {
  const rd = mulberry32(42), pts = [];
  for (let i = 0; i < 200; i++) pts.push([rd() * 3.6 - 1.8, rd() * 3.6 - 1.8]);
  return pts;
})();

const inp = {};
function initLabo() {
  ["theta", "kx", "ky", "c", "t"].forEach((k) => {
    inp[k] = $("r-" + k);
    inp[k].addEventListener("input", () => { majLabels(); dessiner(); });
  });
  ["grille", "base", "nuage", "spectre"].forEach((k) => {
    inp[k] = $("cb-" + k);
    inp[k].addEventListener("change", dessiner);
  });
  document.querySelectorAll("[data-prefab]").forEach((b) => {
    b.onclick = () => { appliquerPrefab(b.dataset.prefab); };
  });
  // État du labo mémorisé
  const L = etat.labo;
  if (L) {
    ["theta", "kx", "ky", "c", "t"].forEach((k) => { if (typeof L[k] === "number") inp[k].value = L[k]; });
    ["grille", "base", "nuage", "spectre"].forEach((k) => { if (typeof L[k] === "boolean") inp[k].checked = L[k]; });
    if (L.mode) el.laboMode.value = L.mode;
  }
  majLabels();
  dessiner();
  canvasInteractions();
}
function majLabels() {
  $("v-theta").textContent = inp.theta.value + "°";
  $("v-kx").textContent = (+inp.kx.value).toFixed(2);
  $("v-ky").textContent = (+inp.ky.value).toFixed(2);
  $("v-c").textContent = (+inp.c.value).toFixed(2);
  $("v-t").textContent = (+inp.t.value).toFixed(2);
  enregistrerLabo();
}
function enregistrerLabo() {
  etat.labo = {
    theta: +inp.theta.value, kx: +inp.kx.value, ky: +inp.ky.value, c: +inp.c.value, t: +inp.t.value,
    grille: inp.grille.checked, base: inp.base.checked, nuage: inp.nuage.checked, spectre: inp.spectre.checked,
    mode: el.laboMode.value,
  };
  sauver();
}
function appliquerPrefab(nom) {
  const p = {
    identite: { theta: 0, kx: 1, ky: 1, c: 0, t: 1 },
    rot90: { theta: 90, kx: 1, ky: 1, c: 0, t: 1 },
    cisaille: { theta: 0, kx: 1, ky: 1, c: 0.7, t: 1 },
    miroir: { theta: 0, kx: -1, ky: 1, c: 0, t: 1 },
    singularite: { theta: 0, kx: 1, ky: 0, c: 0, t: 1 },
  }[nom];
  if (!p) return;
  Object.keys(p).forEach((k) => { inp[k].value = p[k]; });
  majLabels(); dessiner();
}

function mul2(A, B) {
  return [
    [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
    [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
  ];
}
function matriceCible() {
  const th = (+inp.theta.value) * Math.PI / 180;
  const co = Math.cos(th), si = Math.sin(th);
  const R = [[co, -si], [si, co]];
  const S = [[+inp.kx.value, +inp.c.value], [0, +inp.ky.value]];
  return mul2(R, S);
}
function matriceCourante() {
  const t = +inp.t.value;
  const A = matriceCible();
  return [
    [(1 - t) * 1 + t * A[0][0], t * A[0][1]],
    [t * A[1][0], (1 - t) * 1 + t * A[1][1]],
  ];
}
function applique(m, v) {
  return [m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1]];
}

/* Modes débloqués par leçon (spec §7 / SPEC_CH02.md §5) */
function modeDisponible(mode) {
  if (mode === "transforme") return estValidee("l2") || estDeverrouillee("l2");
  if (mode === "spectre") return estValidee("l3");
  if (mode === "trajectoire") return estValidee("l5");
  return false;
}
function laboType() {
  const chap = CHAPITRES.find((c) => c.num === etat.chapitre);
  return (chap && chap.labo) || "transforme";
}
function majModesLabo() {
  const type = laboType();
  const lab2 = (type === "erreur-ordre");
  const lab3 = (type === "diffusion");
  const lab4 = (type === "benchmark");
  const lab5 = (type === "euler");
  const lab6 = (type === "rk4");
  const lab7 = (type === "phases");
  const lab8 = (type === "bloch");
  const lab9 = (type === "diffusion2d");
  const lab10 = (type === "paquet");
  const lab11 = (type === "circuit");
  const lab12 = (type === "montecarlo");
  const lab13 = (type === "performance");
  const lab14 = (type === "moniteur");
  const lab15 = (type === "barneshut");
  const lab16 = (type === "banc-essai");
  $("labo-mode").classList.toggle("cache", lab2 || lab3 || lab4 || lab5 || lab6 || lab7 || lab8 || lab9 || lab10 || lab11 || lab12 || lab13 || lab14 || lab15 || lab16);
  $("inspecteur").classList.toggle("cache", lab2 || lab3 || lab4 || lab5 || lab6 || lab7 || lab8 || lab9 || lab10 || lab11 || lab12 || lab13 || lab14 || lab15 || lab16);
  $("inspecteur-2").classList.toggle("cache", !lab2 || !estDeverrouillee("l2"));
  $("inspecteur-3").classList.toggle("cache", !lab3 || !estDeverrouillee("l4"));
  $("inspecteur-4").classList.toggle("cache", !lab4 || !estDeverrouillee("l4"));
  $("inspecteur-5").classList.toggle("cache", !lab5 || !estDeverrouillee("l4"));
  $("inspecteur-6").classList.toggle("cache", !lab6 || !estDeverrouillee("l4"));
  $("inspecteur-7").classList.toggle("cache", !lab7 || !estDeverrouillee("l4"));
  $("inspecteur-8").classList.toggle("cache", !lab8 || !estDeverrouillee("l4"));
  $("inspecteur-9").classList.toggle("cache", !lab9 || !estDeverrouillee("l5"));
  $("inspecteur-10").classList.toggle("cache", !lab10 || !estDeverrouillee("l5"));
  $("inspecteur-11").classList.toggle("cache", !lab11 || !estDeverrouillee("l5"));
  $("inspecteur-12").classList.toggle("cache", !lab12 || !estDeverrouillee("l5"));
  $("inspecteur-13").classList.toggle("cache", !lab13 || !estDeverrouillee("l5"));
  $("inspecteur-14").classList.toggle("cache", !lab14 || !estDeverrouillee("l5"));
  $("inspecteur-15").classList.toggle("cache", !lab15 || !estDeverrouillee("l2"));
  $("inspecteur-16").classList.toggle("cache", !lab16 || !estDeverrouillee("l3"));
  $("labo-nom").textContent = lab2
    ? "Laboratoire « L'erreur selon l'ordre »"
    : lab3
      ? "Laboratoire « Diffusion en direct »"
      : lab4
        ? "Laboratoire « Le duel en direct »"
        : lab5
          ? "Laboratoire « Dérive d'énergie en direct »"
          : lab6
            ? "Laboratoire « Duel d'énergie en direct »"
            : lab7
              ? "Laboratoire « Espace des phases en direct »"
              : lab8
                ? "Laboratoire « Sphère de Bloch en direct »"
                : lab9
                  ? "Laboratoire « Diffusion thermique 2D en direct »"
                  : lab10
                    ? "Laboratoire « Paquet d'onde en direct »"
                    : lab11
                      ? "Laboratoire « Circuit quantique en direct »"
                      : lab12
                        ? "Laboratoire « Monte Carlo en direct »"
                        : lab13
                          ? "Laboratoire « Performance en direct »"
                          : lab14
                            ? "Laboratoire « Moniteur d'empreinte »"
                            : lab15
                              ? "Laboratoire « Barnes-Hut en direct »"
                              : lab16
                                ? "Laboratoire « Banc d'essai des EDO raides »"
                            : "Laboratoire « Atelier de transformation »";
  if (lab2) {
    if (!estDeverrouillee("l2")) {
      el.cLabo.textContent =
        "Le laboratoire « L'erreur selon l'ordre » est accessible dès la leçon 2. Traite d'abord la leçon 1.";
    }
  } else if (lab3) {
    if (!estDeverrouillee("l4")) {
      el.cLabo.textContent =
        "Le laboratoire « Diffusion en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    }
  } else if (lab4) {
    if (!estDeverrouillee("l4")) {
      el.cLabo.textContent =
        "Le laboratoire « Le duel en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    }
  } else if (lab5) {
    if (!estDeverrouillee("l4")) {
      el.cLabo.textContent =
        "Le laboratoire « Dérive d'énergie en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    }
  } else if (lab6) {
    if (!estDeverrouillee("l4")) {
      el.cLabo.textContent =
        "Le laboratoire « Duel d'énergie en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    }
  } else if (lab7) {
    if (!estDeverrouillee("l4")) {
      el.cLabo.textContent =
        "Le laboratoire « Espace des phases en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    }
  } else if (lab8) {
    if (!estDeverrouillee("l4")) {
      el.cLabo.textContent =
        "Le laboratoire « Sphère de Bloch en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    }
  } else if (lab9) {
    if (!estDeverrouillee("l5")) {
      el.cLabo.textContent =
        "Le laboratoire « Diffusion thermique 2D en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
    }
  } else if (lab10) {
    if (!estDeverrouillee("l5")) {
      el.cLabo.textContent =
        "Le laboratoire « Paquet d'onde en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
    }
  } else if (lab11) {
    if (!estDeverrouillee("l5")) {
      el.cLabo.textContent =
        "Le laboratoire « Circuit quantique en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
    }
  } else if (lab12) {
    if (!estDeverrouillee("l5")) {
      el.cLabo.textContent =
        "Le laboratoire « Monte Carlo en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
    }
  } else if (lab13) {
    if (!estDeverrouillee("l5")) {
      el.cLabo.textContent =
        "Le laboratoire « Performance en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
    }
  } else if (lab14) {
    if (!estDeverrouillee("l5")) {
      el.cLabo.textContent =
        "Le laboratoire « Moniteur d'empreinte » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
    }
  } else if (lab15) {
    if (!estDeverrouillee("l2")) {
      el.cLabo.textContent =
        "Le laboratoire « Barnes-Hut en direct » est accessible dès la leçon 2. Traite d'abord la leçon 1.";
    }
  } else if (lab16) {
    if (!estDeverrouillee("l3")) {
      el.cLabo.textContent =
        "Le laboratoire « Banc d'essai des EDO raides » est accessible dès la leçon 3. Traite d'abord les leçons 1 et 2.";
    }
  } else {
    Array.from(el.laboMode.options).forEach((op) => {
      const dispo = modeDisponible(op.value);
      op.disabled = !dispo;
      if (op.value === el.laboMode.value && !dispo) {
        el.laboMode.value = "transforme";
        etat.laboMode = "transforme"; sauver();
      }
    });
    if (estDeverrouillee("l2") === false) {
      el.cLabo.textContent = "Le laboratoire est accessible dès la leçon 2 (mode « Transformer »). Les modes « Spectre » et « Trajectoire » débloquent respectivement avec les leçons 3 et 5.";
    }
  }
  dessiner();
}

/* Dessin */
const ctx = el.canvas.getContext("2d");
const FOND = "#0b0d12";
let x0 = [1.0, 0.0];
let dragActif = false;

function dessiner() {
  const type = laboType();
  if (type === "erreur-ordre") { dessinerErreurOrdre(); return; }
  if (type === "diffusion") { dessinerDiffusion(); return; }
  if (type === "benchmark") { dessinerDuel(); return; }
  if (type === "euler") { dessinerEuler(); return; }
  if (type === "rk4") { dessinerRk4(); return; }
  if (type === "phases") { dessinerPhases(); return; }
  if (type === "bloch") { dessinerBloch(); return; }
  if (type === "diffusion2d") { dessinerDiffusion2D(); return; }
  if (type === "paquet") { dessinerPaquet(); return; }
  if (type === "circuit") { dessinerLab11(); return; }
  if (type === "montecarlo") { dessinerLab12(); return; }
  if (type === "performance") { dessinerLab13(); return; }
  if (type === "moniteur") { dessinerLab14(); return; }
  if (type === "barneshut") { dessinerLab15(); return; }
  if (type === "banc-essai") { dessinerLab16(); return; }
  dessinerTransformation();
}

function dessinerTransformation() {
  if (!contenu) return;
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  const s = Math.min(w, h) / 9;
  const cx = w / 2, cy = h / 2;
  const pc = (p) => [cx + s * p[0], cy - s * p[1]];
  const m = matriceCourante();
  const A02 = matriceCible();

  // Grille transformée
  if (inp.grille.checked) {
    ctx.strokeStyle = "#28313f"; ctx.lineWidth = 1;
    for (let k = -4; k <= 4; k++) {
      ctx.beginPath(); ctx.moveTo(...pc(applique(m, [k, -4]))); ctx.lineTo(...pc(applique(m, [k, 4]))); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(...pc(applique(m, [-4, k]))); ctx.lineTo(...pc(applique(m, [4, k]))); ctx.stroke();
    }
    // Axes et vecteurs de base d'origine (traits pleins clairs)
    ctx.strokeStyle = "#3d4757";
    ctx.beginPath(); ctx.moveTo(...pc([-4, 0])); ctx.lineTo(...pc([4, 0])); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(...pc([0, -4])); ctx.lineTo(...pc([0, 4])); ctx.stroke();
  }

  // Nuage transformé
  if (inp.nuage.checked) {
    ctx.fillStyle = "#7a8aa0";
    NUAGE.forEach((p) => {
      const c2 = pc(applique(m, p));
      ctx.beginPath(); ctx.arc(c2[0], c2[1], 1.7, 0, Math.PI * 2); ctx.fill();
    });
  }

  // Trajectoire (mode avancé)
  if (el.laboMode.value === "trajectoire") {
    let x = x0.slice();
    const chemin = [x.slice()];
    for (let k = 0; k < 160; k++) { x = applique(m, x); chemin.push(x.slice()); }
    ctx.lineWidth = 2;
    chemin.forEach((p, i) => {
      if (i === 0) return;
      const a = pc(chemin[i - 1]), b = pc(p);
      ctx.strokeStyle = "rgba(159,208,255," + (1 - i / chemin.length) + ")";
      ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
    });
    // poignée déplaçable x0
    const c0 = pc(x0);
    ctx.fillStyle = "#9fd0ff"; ctx.beginPath(); ctx.arc(c0[0], c0[1], 6, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = "#0b0d12"; ctx.stroke();
    ctx.fillStyle = "#aeb7c6"; ctx.font = "12px sans-serif";
    ctx.fillText("x₀ (cliquer-glisser)", c0[0] + 9, c0[1] - 6);
  }

  // Vecteurs de base : originaux (pointillés) et transformés (pleins)
  if (inp.base.checked) {
    fl(pc([0, 0]), pc([1, 0]), "#5a6577", [4, 4], "e₁");
    fl(pc([0, 0]), pc([0, 1]), "#5a6577", [4, 4], "e₂");
    fl(pc([0, 0]), pc(applique(m, [1, 0])), "#6fb7ff", null, "e₁′");
    fl(pc([0, 0]), pc(applique(m, [0, 1])), "#ef6b73", null, "e₂′");
  }

  // Spectre (vecteurs propres réels, superposés) — sur la matrice COURANTE (morphing inclus)
  if (inp.spectre.checked) {
    const sp = spectre2x2(m);
    sp.forEach((e) => {
      if (!e.reel) return;
      const v = e.dir;
      fl(pc([0, 0]), pc(applique(m, v)), "#ffd166", [2, 2], "λ=" + fmtNum(e.val));
    });
  }

  majMetrics(m);
}
function fl(a, b, couleur, tiret, label) {
  ctx.strokeStyle = couleur; ctx.fillStyle = couleur;
  if (tiret) ctx.setLineDash(tiret); else ctx.setLineDash([]);
  ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
  // tête de flèche
  const ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
  ctx.beginPath();
  ctx.moveTo(b[0], b[1]);
  ctx.lineTo(b[0] - 9 * Math.cos(ang - Math.PI / 8), b[1] - 9 * Math.sin(ang - Math.PI / 8));
  ctx.lineTo(b[0] - 9 * Math.cos(ang + Math.PI / 8), b[1] - 9 * Math.sin(ang + Math.PI / 8));
  ctx.closePath(); ctx.fill();
  if (label) { ctx.fillText(label, b[0] + 6, b[1] - 6); }
  ctx.setLineDash([]);
}
function spectre2x2(A) {
  const [[a, b], [c, d]] = A;
  const tr = a + d, det = a * d - b * c;
  const disc = tr * tr - 4 * det;
  if (disc >= 0) {
    const r = Math.sqrt(disc);
    const l1 = (tr + r) / 2, l2 = (tr - r) / 2;
    return [
      { val: l1, reel: true, dir: dirPropre(A, l1) },
      { val: l2, reel: true, dir: dirPropre(A, l2) },
    ];
  }
  const r = Math.sqrt(-disc);
  return [{ val: { re: tr / 2, im: r / 2 }, reel: false }, { val: { re: tr / 2, im: -r / 2 }, reel: false }];
}
function dirPropre(A, lambda) {
  const [[a, b], [c, d]] = A;
  let v;
  if (Math.abs(b) > 1e-9) v = [1, (lambda - a) / b];
  else if (Math.abs(c) > 1e-9) v = [(lambda - d) / c, 1];
  else v = [Math.abs(a - lambda) < 1e-9 ? 1 : 0, Math.abs(d - lambda) < 1e-9 ? 1 : 0];
  const n = Math.hypot(v[0], v[1]) || 1;
  return [v[0] / n, v[1] / n];
}
function fmtNum(v) {
  return typeof v === "number"
    ? (Math.abs(v) < 1e-4 ? "≈0" : (+v.toFixed(3)).toString())
    : (v.im === 0 ? (+v.re.toFixed(3)).toString() : (+v.re.toFixed(3)) + (v.im > 0 ? "+" : "") + (+v.im.toFixed(3)) + "i");
}
function majMetrics(m) {
  const det = m[0][0] * m[1][1] - m[0][1] * m[1][0];
  const tr = m[0][0] + m[1][1];
  const sp = spectre2x2(m);
  const e1 = [1, 0], e1p = applique(m, e1);
  const nP = Math.hypot(e1p[0], e1p[1]) || 0;
  const ang = (Math.atan2(e1p[1], e1p[0]) * 180 / Math.PI).toFixed(1);
  let note = "";
  if (det < -1e-9) note = "\nnote : det < 0 → le plan est retourné (orientation inversée)";
  if (Math.abs(det) < 0.05) note = "\nnote : |det| ≈ 0 → la transformation écrase presque le plan";
  const lamTxt = sp[0].reel
    ? "λ₁ = " + fmtNum(sp[0].val) + "  λ₂ = " + fmtNum(sp[1].val)
    : "λ₁,₂ = " + fmtNum(sp[0].val) + " (tourne — pas de direction propre)";
  el.cLabo.textContent =
    "A = [[" + fmtNum(m[0][0]) + ", " + fmtNum(m[0][1]) + "], [" + fmtNum(m[1][0]) + ", " + fmtNum(m[1][1]) + "]]\n" +
    "det = " + fmtNum(det) + "   trace = " + fmtNum(tr) + "\n" + lamTxt + "\n" +
    "‖e₁′‖ / ‖e₁‖ = " + fmtNum(nP) + "   angle(e₁ → e₁′) = " + ang + "°" + note;
}

function canvasInteractions() {
  const pos = (ev) => {
    const r = el.canvas.getBoundingClientRect();
    return {
      x: (ev.clientX - r.left) * el.canvas.width / r.width,
      y: (ev.clientY - r.top) * el.canvas.height / r.height,
    };
  };
  const s = () => Math.min(el.canvas.width, el.canvas.height) / 9;
  el.canvas.addEventListener("pointerdown", (ev) => {
    if (laboType() !== "transforme") return;
    if (el.laboMode.value !== "trajectoire") return;
    const w = el.canvas.width, h = el.canvas.height;
    const cx = w / 2, cy = h / 2;
    const c0 = pcG([cx, cy, s()], x0);
    const p = pos(ev);
    if (Math.hypot(p.x - c0[0], p.y - c0[1]) < 14) {
      dragActif = true; el.canvas.setPointerCapture(ev.pointerId);
    }
  });
  el.canvas.addEventListener("pointermove", (ev) => {
    if (!dragActif) return;
    const w = el.canvas.width, h = el.canvas.height;
    const p = pos(ev);
    x0 = [Math.max(-4, Math.min(4, (p.x - w / 2) / s())), Math.max(-4, Math.min(4, -(p.y - h / 2) / s()))];
    dessiner();
  });
  el.canvas.addEventListener("pointerup", () => { dragActif = false; });
}
function pcG(c, p) { return [c[0] + c[2] * p[0], c[1] - c[2] * p[1]]; }

/* ================= C2. Laboratoire Ch. 2 « L'erreur selon l'ordre » ================= */

const lab2 = {};

function initLabo2() {
  lab2.fonc = $("r-fonction");
  lab2.rayon = $("r-rayon");
  lab2.ordre = $("r-ordre");
  lab2.log = $("cb-log");
  lab2.seuil = $("cb-seuil");
  [lab2.fonc, lab2.rayon, lab2.ordre, lab2.log, lab2.seuil].forEach((inpEl) => {
    const evt = (inpEl.type === "checkbox" || inpEl.tagName === "SELECT") ? "change" : "input";
    inpEl.addEventListener(evt, () => { majLabelsErreur(); dessiner(); });
  });
  const L = etat.labo2;
  if (L) {
    if (L.fonc && ["exp", "sin", "cos"].includes(L.fonc)) lab2.fonc.value = L.fonc;
    if (typeof L.rayon === "number") lab2.rayon.value = L.rayon;
    if (typeof L.ordre === "number") lab2.ordre.value = L.ordre;
    if (typeof L.log === "boolean") lab2.log.checked = L.log;
    if (typeof L.seuil === "boolean") lab2.seuil.checked = L.seuil;
  }
  majLabelsErreur();
  dessiner();
}

function enregistrerLabo2() {
  etat.labo2 = {
    fonc: lab2.fonc.value, rayon: +lab2.rayon.value, ordre: +lab2.ordre.value,
    log: lab2.log.checked, seuil: lab2.seuil.checked,
  };
  sauver();
}

function majLabelsErreur() {
  if (!lab2.fonc) return;
  $("v-fonction").textContent = lab2.fonc.value;
  $("v-rayon").textContent = (+lab2.rayon.value).toFixed(1);
  $("v-ordre").textContent = lab2.ordre.value;
  enregistrerLabo2();
}

const EPS_MACHINE = 2.220446049250313e-16;   /* ε ≈ 2.22e-16 (double IEEE-754) */

function factJS(k) {
  let f = 1;
  for (let i = 2; i <= k; i++) f *= i;
  return f;
}
function coefMaclaurin(fonc, k) {
  if (k === 0) return 1.0;
  if (fonc === "exp") return 1.0 / factJS(k);
  if (k % 2 === 0 && fonc === "cos") return ((k / 2) % 2 === 0 ? 1.0 : -1.0) / factJS(k);
  if (k % 2 === 1 && fonc === "sin") return (((k - 1) / 2) % 2 === 0 ? 1.0 : -1.0) / factJS(k);
  return 0.0;
}

/* E(n) = max_x |f(x) − P_n(x)| sur la grille [−R, R] (601 points, en JS) */
function courbeE(fonc, rayon) {
  const N = 601;
  const xs = new Float64Array(N);
  const fj = new Float64Array(N);
  const cumul = new Float64Array(N);
  const res = new Float64Array(41);
  for (let i = 0; i < N; i++) {
    const x = -rayon + 2 * rayon * i / (N - 1);
    xs[i] = x;
    fj[i] = fonc === "exp" ? Math.exp(x) : fonc === "sin" ? Math.sin(x) : Math.cos(x);
    cumul[i] = coefMaclaurin(fonc, 0);   /* terme k=0 : 1 pour exp/cos, 0 pour sin */
  }
  let e0 = 0;
  for (let i = 0; i < N; i++) { const d = Math.abs(cumul[i] - fj[i]); if (d > e0) e0 = d; }
  res[0] = e0;
  for (let k = 1; k <= 40; k++) {
    const c = coefMaclaurin(fonc, k);
    if (c !== 0.0) {
      for (let i = 0; i < N; i++) cumul[i] += c * Math.pow(xs[i], k);
    }
    let m = 0;
    for (let i = 0; i < N; i++) { const d = Math.abs(cumul[i] - fj[i]); if (d > m) m = d; }
    res[k] = m;
  }
  return res;
}

function enLog(v) { return Math.log10(Math.max(v, EPS_MACHINE)); }
function fmtSci(v) { return v.toExponential(2); }

function dessinerErreurOrdre() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  if (!estDeverrouillee("l2")) {
    ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("Déblocage avec la leçon 2", w / 2, h / 2 - 8);
    ctx.fillText("« L'erreur selon l'ordre » : E(n) = max_x |f(x) − Pₙ(x)|", w / 2, h / 2 + 16);
    ctx.textAlign = "left";
    return;
  }

  const fonc = lab2.fonc.value, nOrdre = Math.min(40, Math.max(0, +lab2.ordre.value));
  const E = courbeE(fonc, +lab2.rayon.value);

  const mL = 58, mR = 14, mT = 16, mB = 36;
  const dx = w - mL - mR, dy = h - mT - mB;
  const X = (n) => mL + dx * n / 40;

  /* plafond haut : log10 du max des erreurs ; bas : plancher machine − marge */
  let logHaut = -3.0;
  for (let k = 0; k <= 40; k++) logHaut = Math.max(logHaut, enLog(E[k]));
  logHaut += 0.35;
  const pMin = Math.floor(Math.log10(EPS_MACHINE) - 0.3);
  const pMax = Math.ceil(logHaut);
  const Y = (v) => mT + dy * (1 - (enLog(v) - pMin) / (pMax - pMin));

  ctx.font = "11px sans-serif";
  ctx.strokeStyle = "#212a36"; ctx.fillStyle = "#647082"; ctx.lineWidth = 1;
  for (let p = pMin; p <= pMax; p++) {
    const y = mT + dy * (1 - (p - pMin) / (pMax - pMin));
    ctx.beginPath(); ctx.moveTo(mL, y); ctx.lineTo(w - mR, y); ctx.stroke();
    ctx.fillText("1e" + p, 8, y + 3);
  }
  for (let n = 0; n <= 40; n += 5) {
    ctx.fillText(String(n), X(n) - (n > 9 ? 7 : 3), h - 14);
  }

  /* seuil 1e-4 + n_min marqué */
  if (lab2.seuil.checked) {
    const ySeuil = Y(1e-4);
    if (ySeuil > mT) {
      ctx.strokeStyle = "#c9a53a"; ctx.setLineDash([6, 4]);
      ctx.beginPath(); ctx.moveTo(mL, ySeuil); ctx.lineTo(w - mR, ySeuil); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = "#c9a53a"; ctx.fillText("seuil 1e-4", w - mR - 62, ySeuil - 5);
    }
    let nMin = -1;
    for (let k = 0; k <= 40; k++) { if (E[k] < 1e-4) { nMin = k; break; } }
    if (nMin >= 0) {
      ctx.strokeStyle = "#c9a53a"; ctx.setLineDash([3, 3]);
      ctx.beginPath(); ctx.moveTo(X(nMin), mT); ctx.lineTo(X(nMin), h - mB); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillText("n_min = " + nMin, X(nMin) + 4, mT + 12);
    }
  }

  /* plancher machine */
  const yPlan = Y(EPS_MACHINE);
  ctx.strokeStyle = "#7a6ff0"; ctx.setLineDash([2, 3]);
  ctx.beginPath(); ctx.moveTo(mL, yPlan); ctx.lineTo(w - mR, yPlan); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = "#9a90f2"; ctx.fillText("ε = 2.22e-16", mL + 4, yPlan - 5);

  /* courbe E(n) */
  ctx.strokeStyle = "#6fb7ff"; ctx.lineWidth = 2; ctx.setLineDash([]);
  ctx.beginPath();
  for (let k = 0; k <= 40; k++) {
    const px = X(k), py = Y(E[k]);
    if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.stroke();

  /* marqueur de l'ordre courant */
  ctx.strokeStyle = "#93a1b5"; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(X(nOrdre), mT); ctx.lineTo(X(nOrdre), h - mB); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = "#ffd166";
  ctx.beginPath(); ctx.arc(X(nOrdre), Y(E[nOrdre]), 4.5, 0, Math.PI * 2); ctx.fill();

  majMetricsErreur(E, nOrdre);
}

function majMetricsErreur(E, nOrdre) {
  let nMin = -1;
  for (let k = 0; k <= 40; k++) { if (E[k] < 1e-4) { nMin = k; break; } }
  let minE = E[0], argMin = 0;
  for (let k = 1; k <= 40; k++) { if (E[k] < minE) { minE = E[k]; argMin = k; } }
  const auPlancher = E[nOrdre] <= 10 * minE;
  el.cLabo.textContent =
    "fonction = " + lab2.fonc.value + "   R = " + (+lab2.rayon.value).toFixed(1) +
    "   ordre = " + nOrdre + "\n" +
    "E(" + nOrdre + ") = " + fmtSci(E[nOrdre]) + "\n" +
    "n_min (seuil 1e-4) = " + (nMin < 0 ? "—" : nMin) + "\n" +
    "plancher ≈ " + fmtSci(minE) + " (à n = " + argMin + ") — ordre courant au plancher : "
    + (auPlancher ? "oui" : "non") + "\n" +
    "ε_machine = 2.22e-16";
}

/* ================= C3. Laboratoire Ch. 3 « Diffusion en direct » ================= */

const lab3 = {};

function initLabo3() {
  lab3.r = $("r-cfl");
  lab3.pas = $("r-pas");
  lab3.profil = $("cb-profil");
  lab3.damier = $("cb-damier");
  lab3.bumerang = $("cb-bumerang");
  [lab3.r, lab3.pas].forEach((cEl) => {
    cEl.addEventListener("input", () => { majLabelsDiffusion(); dessiner(); });
  });
  [lab3.profil, lab3.damier, lab3.bumerang].forEach((cEl) => {
    cEl.addEventListener("change", dessiner);
  });
  const L = etat.labo3;
  if (L) {
    if (typeof L.r === "number") lab3.r.value = L.r;
    if (typeof L.pas === "number") lab3.pas.value = L.pas;
    if (typeof L.profil === "boolean") lab3.profil.checked = L.profil;
    if (typeof L.damier === "boolean") lab3.damier.checked = L.damier;
    if (typeof L.bumerang === "boolean") lab3.bumerang.checked = L.bumerang;
  }
  majLabelsDiffusion();
  dessiner();
}

function enregistrerLabo3() {
  etat.labo3 = {
    r: +lab3.r.value, pas: +lab3.pas.value,
    profil: lab3.profil.checked, damier: lab3.damier.checked, bumerang: lab3.bumerang.checked,
  };
  sauver();
}

function majLabelsDiffusion() {
  if (!lab3.r) return;
  $("v-cfl").textContent = (+lab3.r.value).toFixed(2);
  $("v-pas").textContent = lab3.pas.value;
  enregistrerLabo3();
}

/* Grille : [0,1] en J = 161 points ; u₀ = bosse sin²(πx) (+ damier 0.5·(−1)^j) ;
   les bords restent à 0 (condition u = 0, figée dans le schéma). */
const DIFF_J = 161;

function profilInitialDiffusion() {
  const u = new Float64Array(DIFF_J);
  for (let j = 0; j < DIFF_J; j++) {
    const x = j / (DIFF_J - 1);
    u[j] = Math.sin(Math.PI * x) ** 2;
    if (lab3.damier.checked) u[j] += 0.5 * (j % 2 === 0 ? 1.0 : -1.0);
  }
  u[0] = 0.0; u[DIFF_J - 1] = 0.0;
  return u;
}

function pasDiffusionJS(u, r) {
  /* Identique au schéma de la leçon 4, écrit en JS (le labo reste découplé du code apprenant). */
  const J = u.length;
  const v = new Float64Array(J);
  for (let j = 1; j < J - 1; j++) {
    v[j] = u[j] + r * (u[j + 1] - 2.0 * u[j] + u[j - 1]);
  }
  v[0] = u[0]; v[J - 1] = u[J - 1];
  return v;
}

function normeL2JS(u, dx) {
  let s = 0.0;
  for (let j = 0; j < u.length; j++) s += u[j] * u[j];
  return Math.sqrt(s * dx);
}

function dessinerDiffusion() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  if (!estDeverrouillee("l4")) {
    ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("Déblocage avec la leçon 4", w / 2, h / 2 - 8);
    ctx.fillText("« Diffusion en direct » : la bosse sin² s'étale… ou explose en damier", w / 2, h / 2 + 16);
    ctx.textAlign = "left";
    el.cLabo.textContent =
      "Le laboratoire « Diffusion en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    return;
  }

  const r = +lab3.r.value;
  const mpas = Math.min(400, Math.max(0, Math.round(+lab3.pas.value)));
  const u0 = profilInitialDiffusion();
  const J = DIFF_J;
  const dx = 1.0 / (J - 1);

  /* Évolution : m itérations du schéma + échantillonnage de ‖u‖ (courbe « bumerang », ≤ 64 points) */
  const MAX_ECHAN = 64;
  const echan = new Float64Array(MAX_ECHAN + 1);
  let nbEchan = 1;
  echan[0] = normeL2JS(u0, dx);

  let u = Float64Array.from(u0);
  if (mpas > 0) {
    const pasParEchan = Math.max(1, Math.ceil(mpas / MAX_ECHAN));
    for (let m = 1; m <= mpas; m++) {
      u = pasDiffusionJS(u, r);
      if (m % pasParEchan === 0 && nbEchan <= MAX_ECHAN) {
        echan[nbEchan++] = normeL2JS(u, dx);
      }
    }
  }
  const echans = echan.slice(0, nbEchan);

  /* Mesures d'état */
  let maxU = 0.0, maxU0 = 0.0;
  for (let j = 0; j < J; j++) { maxU = Math.max(maxU, Math.abs(u[j])); maxU0 = Math.max(maxU0, Math.abs(u0[j])); }
  const norme = normeL2JS(u, dx);
  const explosion = maxU > 1e4;
  const croissance = maxU > maxU0 * 1.001;

  /* Rendu */
  const mL = 40, mR = 14, mT = 16, mB = 30;
  const dxp = w - mL - mR, dyp = h - mT - mB;
  /* Échelle verticale adaptative : [0, plaf] tant que u reste ≥ 0 (bosse seule) ;
     symétrique [−plaf, plaf] dès que le damier rend le profil négatif.
     En explosion on borne le tracé (la couleur rouge + la console disent le reste). */
  let uNeg = false;
  for (let j = 0; j < J && !uNeg; j++) {
    if (u0[j] < -0.05 || (!explosion && u[j] < -0.05)) uNeg = true;
  }
  const plaf = (explosion
    ? Math.max(2.5 * maxU0, 1.5)
    : Math.max(Math.max(maxU, maxU0), 1e-12)) * 1.08;
  const X = (j) => mL + dxp * (j / (J - 1));
  const Y = (val) => uNeg
    ? mT + dyp * (1 - (val / plaf + 1.0) / 2.0)
    : mT + dyp * (1 - val / plaf);

  /* axes */
  ctx.strokeStyle = "#3d4757"; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(mL, Y(0)); ctx.lineTo(w - mR, Y(0)); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(X(0), mT); ctx.lineTo(X(0), h - mB); ctx.stroke();
  ctx.font = "11px sans-serif"; ctx.fillStyle = "#647082";
  ctx.fillText("x = 0", mL + 2, h - 12);
  ctx.fillText("x = 1", w - mR - 26, h - 12);
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("+" + plaf.toFixed(2), 6, Y(plaf) + 3);
  ctx.fillText(uNeg ? "−" + plaf.toFixed(2) : "0", 6, Y(uNeg ? -plaf : 0) + 3);

  /* courbe ‖u‖ vs m (log₁₀) derrière, dans une bande haute — la « bumerang » */
  if (lab3.bumerang.checked && nbEchan > 1) {
    let pMin = Infinity, pMax = -Infinity;
    for (let i = 0; i < nbEchan; i++) {
      const p = Math.log10(Math.max(echans[i], 1e-300));
      if (p < pMin) pMin = p;
      if (p > pMax) pMax = p;
    }
    pMin = Math.min(pMin, 0); pMax = Math.max(pMax, 0);
    if (pMax - pMin < 1) { pMax = pMin + 1; }
    const stripH = 34;
    const YC = (norm) => mT + stripH * (1 - (Math.log10(Math.max(norm, 1e-300)) - pMin) / (pMax - pMin));
    const XC = (i) => mL + dxp * i / (nbEchan - 1);
    ctx.fillStyle = "rgba(255, 209, 102, 0.07)";
    ctx.fillRect(mL, mT, dxp, stripH);
    ctx.strokeStyle = "#ffd166"; ctx.setLineDash([4, 3]); ctx.lineWidth = 1.4;
    ctx.beginPath();
    for (let i = 0; i < nbEchan; i++) {
      const px = XC(i), py = YC(echans[i]);
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = "#c9a53a";
    ctx.fillText("‖u‖₂ vs pas (log₁₀ : " + pMax + "→" + pMin + ")", mL + 4, mT + 11);
  }

  /* profil initial */
  if (lab3.profil.checked) {
    ctx.strokeStyle = "#7a8aa0"; ctx.setLineDash([5, 4]); ctx.lineWidth = 1.2;
    ctx.beginPath();
    for (let j = 0; j < J; j++) {
      const px = X(j), py = Y(u0[j]);
      if (j === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke(); ctx.setLineDash([]);
  }

  /* profil au pas m — la couleur dit l'état */
  const couleur = explosion ? "#ff5a63" : (croissance ? "#ef6b73" : "#6fb7ff");
  ctx.strokeStyle = couleur; ctx.lineWidth = 2.2; ctx.setLineDash([]);
  ctx.beginPath();
  for (let j = 0; j < J; j++) {
    const py = Math.max(mT, Math.min(h - mB, Y(u[j])));
    if (j === 0) ctx.moveTo(X(j), py); else ctx.lineTo(X(j), py);
  }
  ctx.stroke();

  /* console métriques */
  const etatTxt = explosion
    ? "EXPLOSION ! (oscillations en damier, |u| > 1e4)"
    : (croissance ? "croissance (instable : r > ½)" : "diffusion (stable : r ≤ ½)");
  el.cLabo.textContent =
    "r = " + r.toFixed(2) + "   pas = " + mpas + "   J = " + J + " (Δx = " + dx.toExponential(1) + ")\n" +
    "max|u₀| = " + fmtSci(maxU0) + "   max|uₘ| = " + fmtSci(maxU) + "\n" +
    "énergie ‖u‖₂·Δx = " + fmtSci(norme) + "\n" +
    "état : " + etatTxt;
  if (r > 0.5) {
    ctx.fillStyle = explosion ? "#ff5a63" : "#c9a53a";
    ctx.font = "bold 12px sans-serif";
    ctx.fillText("r = " + r.toFixed(2) + " > 0.5 — au-delà de la limite CFL", mL + 4, h - 6);
  }
}

/* ================= C4. Laboratoire Ch. 4 « Le duel en direct » (SPEC_CH04.md §3) ================= */

const lab4 = {};
let labo4Res = null;        /* données de la dernière mesure (renvoyées par le worker) */
let labo4Tmo = null;        /* minuteur de la mesure en cours (15 s, moteur indépendant) */

function tailleN() {
  return Math.max(100, Math.min(1000000, Math.round(Math.pow(10, +lab4.taille.value))));
}

function initLabo4() {
  lab4.noyau = $("r-noyau");
  lab4.taille = $("r-taille");
  lab4.reps = $("r-reps");
  lab4.btn = $("btn-mesurer");
  if (!lab4.btn) return;
  etat.labo4 = Object.assign({ noyau: "somme", taille: 4, reps: 3 }, etat.labo4 || {});
  lab4.noyau.value = etat.labo4.noyau;
  lab4.taille.value = String(etat.labo4.taille);
  lab4.reps.value = String(etat.labo4.reps);
  [lab4.noyau, lab4.taille, lab4.reps].forEach((c) => {
    const evt = (c.tagName === "SELECT") ? "change" : "input";
    c.addEventListener(evt, majLabelsDuel);
  });
  lab4.btn.addEventListener("click", lancerLabo4);
  majLabelsDuel();
}

function majLabelsDuel() {
  if (!lab4.btn) return;
  etat.labo4 = {
    noyau: lab4.noyau.value,
    taille: +lab4.taille.value,
    reps: Math.max(1, Math.min(8, Math.round(+lab4.reps.value))),
  };
  if (String(etat.labo4.reps) !== lab4.reps.value) lab4.reps.value = String(etat.labo4.reps);
  $("v-noyau").textContent = etat.labo4.noyau === "diffusion" ? "pas de diffusion" : "somme des carrés";
  $("v-taille").textContent = tailleN().toLocaleString("fr-FR");
  $("v-reps").textContent = String(etat.labo4.reps);
  labo4Res = null;            /* tout changement de contrôle invalide la mesure */
  sauver();
  dessiner();
}

/* Code Python généré (isolé dans une fonction : aucun global ne fuite) ;
   exécuté par le worker en NumPy RÉEL — le labo reste découplé du code apprenant. */
function codeLabo4() {
  const noyau = (etat.labo4.noyau === "diffusion") ? "diffusion" : "somme";
  const N = tailleN();
  const reps = etat.labo4.reps;
  return `def _duel_labo4():
    import numpy as np
    import time
    noyau = ${JSON.stringify(noyau)}
    N = ${N}
    reps_max = ${reps}

    def mesure(fn):
        fn()                      # préchauffage : exécuté, NON compté
        t0 = time.perf_counter(); fn(); t1 = time.perf_counter()
        est = t1 - t0
        nb = reps_max if est < 0.05 else (3 if est < 0.15 else 1)
        temps = []
        for _ in range(nb):
            t0 = time.perf_counter(); fn(); t1 = time.perf_counter()
            temps.append(t1 - t0)
        return min(temps), nb

    lignes = []
    if noyau == "somme":
        xs = np.arange(1.0, N + 1.0)
        def vrai_boucle():
            s = 0.0
            for x in xs:
                s += x * x
            return s
        def vrai_vect():
            return float(np.sum(xs * xs))
        def vrai_dot():
            return float(np.dot(xs, xs))
        variantes = [("boucle Python (for)", vrai_boucle),
                     ("NumPy np.sum (avec temporaire)", vrai_vect),
                     ("NumPy np.dot (BLAS, fusionné)", vrai_dot)]
    else:
        bosse = np.sin(np.pi * np.linspace(0.0, 1.0, N)) ** 2
        r = 0.35
        def pas_boucle():
            v = bosse.copy()
            for j in range(1, N - 1):
                v[j] = bosse[j] + r * (bosse[j + 1] - 2.0 * bosse[j] + bosse[j - 1])
            return v
        def pas_vect():
            v = bosse.copy()
            v[1:-1] = bosse[1:-1] + r * (bosse[2:] - 2.0 * bosse[1:-1] + bosse[:-2])
            return v
        variantes = [("boucle Python (for)", pas_boucle),
                     ("NumPy vectorisé (slicing)", pas_vect)]

    valeurs = []
    for nom, fn in variantes:
        t, nb = mesure(fn)
        lignes.append({"nom": nom, "t": t, "reps": nb})
        valeurs.append(np.asarray(fn(), dtype=float))
    ref = valeurs[0]
    echelle = max(1.0, float(np.abs(ref).max()) if np.size(ref) else 1.0)
    coherent = all(float(np.abs(v - ref).max()) <= 1e-9 * echelle for v in valeurs)
    t_boucle = lignes[0]["t"]
    t_num = min(l["t"] for l in lignes[1:])
    ratio = (t_boucle / t_num) if t_num > 0.0 else None
    return {"noyau": noyau, "N": N, "lignes": lignes, "ratio": ratio, "coherent": bool(coherent)}

labo4_donnees = _duel_labo4()
`;
}

function lancerLabo4() {
  if (!worker || !workerPret) { puce("moteur : pas encore prêt", "attente"); return; }
  if (runEnCours) { statut("exécution déjà en cours…"); return; }
  majLabelsDuel();
  runEnCours = true;
  setBoutons(false);
  lab4.btn.disabled = true;
  statut("mesure en cours…");
  el.cLabo.textContent = "Mesure en cours — le moteur exécute le benchmark en NumPy réel…";
  logSortie("— mesure « " + $("v-noyau").textContent + " », N = " + tailleN().toLocaleString("fr-FR") +
    ", ≤ " + etat.labo4.reps + " répétition(s) —");
  if (labo4Tmo) clearTimeout(labo4Tmo);
  labo4Tmo = setTimeout(causeMesureTropLongue, 15000);
  worker.postMessage({ type: "labo", code: codeLabo4() });
}

function causeMesureTropLongue() {
  labo4Tmo = null;
  runEnCours = false;
  setBoutons(true);
  if (lab4.btn) lab4.btn.disabled = false;
  puce("moteur : réinitialisation", "echec");
  statut("mesure interrompue");
  logSortie("⏱ La mesure a dépassé 15 s — le moteur a été réinitialisé. Essaie une taille plus petite ou moins de répétitions.");
  if (worker) worker.terminate();
  demarrerWorker();
}

function fmtTemps(t) {
  return t >= 1.0 ? t.toFixed(2) + " s"
    : t >= 1e-3 ? (t * 1e3).toFixed(2) + " ms"
      : (t * 1e6).toFixed(1) + " µs";
}

function dessinerDuel() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  if (!contenu) return;
  if (!estDeverrouillee("l4")) {
    ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("Déblocage avec la leçon 4", w / 2, h / 2 - 8);
    ctx.fillText("« Le duel en direct » : la boucle Python contre NumPy, mesuré pour de vrai", w / 2, h / 2 + 16);
    ctx.textAlign = "left";
    el.cLabo.textContent =
      "Le laboratoire « Le duel en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    return;
  }
  if (!labo4Res) {
    ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("Cliquez « Mesurer »", w / 2, h / 2 - 10);
    ctx.font = "12px sans-serif";
    ctx.fillText("préchauffage non compté + répétitions adaptatives, min des mesures (time.perf_counter)", w / 2, h / 2 + 14);
    ctx.textAlign = "left";
    el.cLabo.textContent =
      "prêt : noyau = " + $("v-noyau").textContent +
      "   N = " + tailleN().toLocaleString("fr-FR") +
      "   répétitions ≤ " + etat.labo4.reps + "\n" +
      "horloge : time.perf_counter — préchauffage exécuté et non compté, min des mesures (méthode de la leçon 4)\n" +
      "note : la boucle Python paye l'interpréteur à chaque élément ; NumPy délègue la série entière à une routine C.";
    return;
  }

  const d = labo4Res;
  const lignes = d.lignes || [];
  const couleurs = ["#ff5a63", "#6fb7ff", "#7ad97a"];

  /* barres horizontales, largeur ∝ log₁₀(t) (échelle honnête entre les variantes) */
  const mL = 14, mD = 220, lR = 90, mT = 46;
  const largeur = w - mL - mD - lR;
  const logs = lignes.map((l) => Math.log10(Math.max(l.t, 1e-9)));
  const Lmin = Math.min(...logs), Lmax = Math.max(...logs);
  const span = Math.max(Lmax - Lmin, 1.0);
  const rowH = Math.min(64, (h - mT - 14) / Math.max(lignes.length, 1));

  /* ratio + cohérence, tout en haut */
  ctx.font = "bold 15px sans-serif";
  ctx.fillStyle = "#ffd166";
  const ratioTxt = d.ratio == null ? "—" : (d.ratio >= 100 ? d.ratio.toFixed(0) : d.ratio.toFixed(1));
  ctx.fillText("gain boucle → meilleur NumPy : ×" + ratioTxt, mL, 24);
  ctx.font = "12px sans-serif";
  ctx.fillStyle = d.coherent ? "#7ad97a" : "#ff5a63";
  ctx.fillText(d.coherent ? "✔ même résultat des variantes (cohérence numérique)" : "✖ résultats divergents !", w - mD - lR - 190, 24);

  lignes.forEach((l, i) => {
    const y = mT + i * rowH;
    ctx.font = "12px sans-serif";
    ctx.fillStyle = "#aeb7c6";
    ctx.fillText(l.nom, mL, y + 10);
    const frac = 0.28 + 0.72 * (logs[i] - Lmin) / span;
    ctx.fillStyle = couleurs[i % couleurs.length];
    ctx.fillRect(mL + mD, y, Math.max(10, frac * largeur), 20);
    ctx.textAlign = "right";
    ctx.fillStyle = couleurs[i % couleurs.length];
    ctx.fillText(fmtTemps(l.t) + "  (min sur " + l.reps + ")", w - 10, y + 15);
    ctx.textAlign = "left";
  });

  el.cLabo.textContent =
    "noyau = " + $("v-noyau").textContent + "   N = " + d.N.toLocaleString("fr-FR") + "\n" +
    lignes.map((l) => l.nom + " = " + fmtTemps(l.t)).join("   ") + "\n" +
    "ratio boucle → meilleur : ×" + ratioTxt +
    (d.coherent ? "   ✔ cohérence numérique ok" : "   ✖ résultats divergents !") + "\n" +
    "lecture : la boucle paye l'interpréteur à chaque élément ; NumPy délègue à une routine C —\n" +
    "l'allocation du temporaire de np.sum est le sujet de la leçon 3, la méthode de mesure celle de la leçon 4.";
}

/* ================= C5. Laboratoire Ch. 5 « Dérive d'énergie en direct » =================
   Calcul 100 % JS (jamais le code apprenant), mêmes conventions que les leçons :
   Euler explicite sur le système — la vitesse avance d'abord (ancienne v),
   la position avance avec l'ANCIENNE v (retard d'un pas, assumé). */

const lab5 = {};

function initLabo5() {
  lab5.noyau = $("r-noyau-euler");
  lab5.dt = $("r-dt-euler");
  lab5.gamma = $("r-gamma-euler");
  lab5.exacte = $("cb-exacte-euler");
  if (!lab5.dt) return;
  etat.labo5 = Object.assign({ noyau: "oscillateur", dt: -1.3, gamma: 0.6, exacte: true }, etat.labo5 || {});
  lab5.noyau.value = etat.labo5.noyau;
  lab5.dt.value = String(etat.labo5.dt);
  lab5.gamma.value = String(etat.labo5.gamma);
  lab5.exacte.checked = etat.labo5.exacte;
  [lab5.noyau, lab5.dt, lab5.gamma].forEach((cEl) => {
    const evt = (cEl.tagName === "SELECT") ? "change" : "input";
    cEl.addEventListener(evt, () => { majLabelsEuler(); dessiner(); });
  });
  lab5.exacte.addEventListener("change", () => { majLabelsEuler(); dessiner(); });
  majLabelsEuler();
}

function majLabelsEuler() {
  if (!lab5.dt) return;
  etat.labo5 = {
    noyau: lab5.noyau.value, dt: +lab5.dt.value,
    gamma: +lab5.gamma.value, exacte: lab5.exacte.checked,
  };
  sauver();
  $("v-noyau-euler").textContent = etat.labo5.noyau === "chute" ? "chute avec frottement" : "oscillateur harmonique";
  $("v-dt-euler").textContent = Math.pow(10, etat.labo5.dt).toFixed(3);
  $("v-gamma-euler").textContent = etat.labo5.gamma.toFixed(2);
}

/* Graduations de temps lisibles : la première des candidates qui laisse ≤ 8 traits */
function tickTemps(tMax) {
  const cands = [0.05, 0.1, 0.2, 0.25, 0.5, 1, 2, 2.5, 5, 10];
  for (let i = 0; i < cands.length; i++) {
    if (tMax / cands[i] <= 8.0) return cands[i];
  }
  return 10;
}
function txtTemps(t) {
  const arr = t.toFixed(2);
  return (parseFloat(arr) % 1 === 0 ? parseFloat(arr).toFixed(0) : parseFloat(arr).toFixed(2));
}

function dessinerEuler() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  if (!contenu || !lab5.dt) return;
  if (!estDeverrouillee("l4")) {
    ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("Déblocage avec la leçon 4", w / 2, h / 2 - 8);
    ctx.fillText("« Dérive d'énergie en direct » : le pas Δt enfle l'énergie de l'oscillateur en (1 + Δt²)^n", w / 2, h / 2 + 16);
    ctx.textAlign = "left";
    el.cLabo.textContent =
      "Le laboratoire « Dérive d'énergie en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    return;
  }
  const dt = Math.pow(10, +lab5.dt.value);
  const exacte = lab5.exacte.checked;
  if (lab5.noyau.value === "chute") {
    dessinerEulerChute(dt, +lab5.gamma.value, exacte);
  } else {
    dessinerEulerOscillateur(dt, exacte);
  }
}

/* ---- noyau « oscillateur harmonique » (ω = 1) : la dérive d'énergie fermée ---- */
function dessinerEulerOscillateur(dt, exacte) {
  const w = el.canvas.width, h = el.canvas.height;
  const mL = 44, mR = 12, mT = 14;
  const bandeTop = h - 24 - 78, bandeBas = h - 24, basMain = bandeTop - 26;

  /* série d'Euler : x_new = x + Δt·v (ancienne v) ; v_new = v − Δt·x (ancienne x) */
  const TMAX = 4 * Math.PI;
  const n = Math.min(20000, Math.max(1, Math.ceil(TMAX / dt)));
  const ts = new Float64Array(n + 1), xs = new Float64Array(n + 1), eer = new Float64Array(n + 1);
  ts[0] = 0.0; xs[0] = 1.0; eer[0] = 1.0;
  let xx = 1.0, vv = 0.0;
  for (let k = 1; k <= n; k++) {
    const xn = xx + dt * vv;     /* tout l'état est évalué AVANT d'avancer */
    const vn = vv - dt * xx;
    xx = xn; vv = vn;
    ts[k] = k * dt; xs[k] = xx;
    eer[k] = xx * xx + vv * vv;  /* E/E₀, car E₀ = 0.5·(1² + 0²) */
  }
  let maxAmp = 1.0;
  for (let k = 0; k <= n; k++) maxAmp = Math.max(maxAmp, Math.abs(xs[k]));
  const plaf = maxAmp * 1.08;
  const dxp = w - mL - mR, duree = n * dt;
  const XM = (t) => mL + dxp * (t / duree);
  const YM = (val) => mT + (basMain - mT) * (1 - (val / plaf + 1.0) / 2.0);

  /* cadre, axe zéro, graduations de temps (partagées par les deux zones) */
  ctx.strokeStyle = "#3d4757"; ctx.lineWidth = 1; ctx.setLineDash([]);
  ctx.beginPath(); ctx.moveTo(mL, YM(0)); ctx.lineTo(w - mR, YM(0)); ctx.stroke();
  const tick = tickTemps(duree);
  ctx.font = "11px sans-serif"; ctx.fillStyle = "#647082";
  for (let t = tick; t <= duree + 1e-12; t += tick) {
    ctx.strokeStyle = "#212a36";
    ctx.beginPath(); ctx.moveTo(XM(t), mT); ctx.lineTo(XM(t), bandeTop); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(XM(t), bandeTop); ctx.lineTo(XM(t), bandeBas); ctx.stroke();
    ctx.fillText(txtTemps(t) + " s", XM(t) - 8, h - 12);
  }
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("+" + plaf.toFixed(2), 6, YM(plaf) + 3);
  ctx.fillText("−" + plaf.toFixed(2), 6, YM(-plaf) + 3);

  /* courbes principales : exact (pointillé, gris) puis Euler (bleu) */
  if (exacte) {
    ctx.strokeStyle = "#7a8aa0"; ctx.lineWidth = 1.4; ctx.setLineDash([5, 4]);
    ctx.beginPath();
    for (let k = 0; k <= n; k++) {
      const px = XM(ts[k]), py = YM(Math.cos(ts[k]));
      if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke(); ctx.setLineDash([]);
  }
  ctx.strokeStyle = "#6fb7ff"; ctx.lineWidth = 2.2; ctx.setLineDash([]);
  ctx.beginPath();
  for (let k = 0; k <= n; k++) {
    const px = XM(ts[k]), py = Math.max(mT, Math.min(bandeTop, YM(xs[k])));
    if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.stroke();
  ctx.font = "12px sans-serif";
  ctx.fillStyle = "#6fb7ff"; ctx.fillText("x(t) — Euler", w - mR - 74, mT + 12);
  if (exacte) {
    ctx.fillStyle = "#7a8aa0"; ctx.fillText("cos(t) — exact", w - mR - 74, mT + 28);
  }

  /* bande d'énergie : E/E₀ mesurée (jaune) contre la formule (1 + Δt²)^n (vert pointillé) */
  const plafE = Math.max(1.05, eer[n]) * 1.08;
  const YB = (val) => bandeTop + (bandeBas - bandeTop) * (1 - val / plafE);
  ctx.strokeStyle = "#3d4757";
  ctx.beginPath(); ctx.moveTo(mL, YB(0)); ctx.lineTo(w - mR, YB(0)); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(mL, bandeTop); ctx.lineTo(mL, bandeBas); ctx.stroke();
  ctx.strokeStyle = "#c9a53a"; ctx.setLineDash([3, 3]);
  ctx.beginPath(); ctx.moveTo(mL, YB(1)); ctx.lineTo(w - mR, YB(1)); ctx.stroke();
  ctx.setLineDash([]);
  ctx.font = "11px sans-serif"; ctx.fillStyle = "#c9a53a";
  ctx.fillText("E₀ = 1", w - mR - 40, YB(1) - 4);
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("0", mL - 10, bandeBas + 3);
  ctx.fillStyle = "#ffd166"; ctx.lineWidth = 1.8;
  ctx.beginPath();
  for (let k = 0; k <= n; k++) {
    const px = XM(ts[k]), py = YB(eer[k]);
    if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.stroke();
  if (exacte) {
    ctx.strokeStyle = "#7ad97a"; ctx.lineWidth = 1.4; ctx.setLineDash([4, 3]);
    let form = 1.0;
    ctx.beginPath();
    for (let k = 0; k <= n; k++) {
      const px = XM(ts[k]), py = YB(form);
      if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      form *= 1.0 + dt * dt;
    }
    ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = "#7ad97a";
    ctx.fillText("formule (1 + Δt²)^n", mL + 6, bandeTop + 12);
    ctx.fillStyle = "#ffd166";
    ctx.fillText("E/E₀ mesurée", mL + 122, bandeTop + 12);
  } else {
    ctx.fillStyle = "#ffd166";
    ctx.fillText("E/E₀ mesurée", mL + 6, bandeTop + 12);
  }

  const eFin = eer[n];
  const formuleFin = Math.pow(1.0 + dt * dt, n);
  const ecart = Math.abs(eFin / formuleFin - 1.0);
  el.cLabo.textContent =
    "oscillateur harmonique · Δt = " + dt.toFixed(4) + " s   n_pas = " + n +
    "   t = " + duree.toFixed(2) + " s (≈ 2 périodes)\n" +
    "E_fin/E₀ mesurée = " + eFin.toFixed(6) + "   formule (1 + Δt²)^n = " + formuleFin.toFixed(6) +
    "   écart relatif = " + ecart.toExponential(1) + "\n" +
    "lecture : la dérive est FERMÉE, pas un artefact d'arrondi — E/E₀ = (1 + Δt²)^n croît en Δt à temps fixé ;\n" +
    "diminue Δt au curseur et la bande se resserre autour de E₀. Le Ch. 6 comparera avec RK4.";
}

/* ---- noyau « chute avec frottement » : le plafond, la fenêtre jusqu'au sol ---- */
function dessinerEulerChute(dt, gamma, exacte) {
  const w = el.canvas.width, h = el.canvas.height;
  const mL = 44, mR = 12, mT = 14;
  const bandeTop = h - 24 - 78, bandeBas = h - 24, basMain = bandeTop - 26;
  const g = 9.81, c = gamma, vlim = g / c, H = 2.0;

  /* Euler explicite jusqu'au sol — ① la vitesse avance (ancienne v),
     ② la position avance avec l'ANCIENNE v (x ne bouge pas au 1er pas). */
  const CAP = 20000;
  const vs = new Float64Array(CAP + 1), xs2 = new Float64Array(CAP + 1);
  vs[0] = 0.0; xs2[0] = 0.0;
  let v = 0.0, x = 0.0, k = 0;
  while (x < H && k < CAP) {
    const vn = v + dt * (g - c * v);
    const xn = x + dt * v;
    v = vn; x = xn; k++;
    vs[k] = v; xs2[k] = x;
  }
  const tSolEuler = k * dt;
  const vexT = (t) => vlim * (1 - Math.exp(-c * t));
  const xexT = (t) => vlim * t - (vlim / c) * (1 - Math.exp(-c * t));
  let lo = 0.0, hi = 10.0;
  for (let i = 0; i < 80; i++) {
    const tm = 0.5 * (lo + hi);
    if (xexT(tm) >= H) hi = tm; else lo = tm;
  }
  const tSolExact = 0.5 * (lo + hi);
  const TMAX = Math.min(Math.max(tSolEuler, tSolExact) * 1.06, CAP * dt + dt);

  const dxp = w - mL - mR;
  const XM = (t) => mL + dxp * (t / TMAX);
  let maxV = 0.0;
  for (let j = 0; j <= k; j++) maxV = Math.max(maxV, vs[j]);
  const plafV = Math.max(maxV, exacte ? vexT(TMAX) : 0.0) * 1.15;
  const YM = (val) => basMain - (basMain - mT) * (val / plafV);
  const montreVlim = vlim <= plafV * 1.02;

  /* cadre + graduations */
  ctx.strokeStyle = "#3d4757"; ctx.lineWidth = 1; ctx.setLineDash([]);
  ctx.beginPath(); ctx.moveTo(mL, YM(0)); ctx.lineTo(w - mR, YM(0)); ctx.stroke();
  const tick = tickTemps(TMAX);
  ctx.font = "11px sans-serif"; ctx.fillStyle = "#647082";
  for (let t = tick; t <= TMAX + 1e-12; t += tick) {
    ctx.strokeStyle = "#212a36";
    ctx.beginPath(); ctx.moveTo(XM(t), mT); ctx.lineTo(XM(t), bandeTop); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(XM(t), bandeTop); ctx.lineTo(XM(t), bandeBas); ctx.stroke();
    ctx.fillText(txtTemps(t) + " s", XM(t) - 8, h - 12);
  }
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText(plafV.toFixed(1), 6, YM(plafV) + 3);
  ctx.fillText("0", mL - 10, YM(0) + 3);

  /* franchissements marqués : exact (gris) puis Euler (bleu pâle) */
  ctx.strokeStyle = "#4d5768"; ctx.setLineDash([2, 3]);
  ctx.beginPath(); ctx.moveTo(XM(tSolExact), mT); ctx.lineTo(XM(tSolExact), YM(0)); ctx.stroke();
  ctx.strokeStyle = "#35507a";
  ctx.beginPath(); ctx.moveTo(XM(tSolEuler), mT); ctx.lineTo(XM(tSolEuler), YM(0)); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = "#7a8aa0"; ctx.fillText("sol exact", XM(tSolExact) + 3, mT + 10);

  /* courbes : exact v(t) (pointillé gris) puis Euler (bleu) ; plafond v_lim (jaune) */
  if (exacte) {
    ctx.strokeStyle = "#7a8aa0"; ctx.lineWidth = 1.4; ctx.setLineDash([5, 4]);
    ctx.beginPath();
    for (let j = 0; j <= k; j++) {
      const t = j * dt, px = XM(t), py = YM(vexT(t));
      if (j === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke(); ctx.setLineDash([]);
  }
  ctx.strokeStyle = "#6fb7ff"; ctx.lineWidth = 2.2; ctx.setLineDash([]);
  ctx.beginPath();
  for (let j = 0; j <= k; j++) {
    const px = XM(j * dt), py = YM(vs[j]);
    if (j === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.stroke();
  ctx.font = "12px sans-serif";
  ctx.fillStyle = "#6fb7ff"; ctx.fillText("v(t) — Euler", w - mR - 76, mT + 12);
  if (exacte) { ctx.fillStyle = "#7a8aa0"; ctx.fillText("exact", w - mR - 76, mT + 28); }
  ctx.fillStyle = "#ffd166";
  if (montreVlim) {
    ctx.strokeStyle = "#ffd166"; ctx.setLineDash([6, 4]); ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(mL, YM(vlim)); ctx.lineTo(w - mR, YM(vlim)); ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillText("v_lim = g/γ = " + vlim.toFixed(1), mL + 6, YM(vlim) - 5);
  } else {
    ctx.fillText("v_lim = g/γ = " + vlim.toFixed(1) + " (au-dessus de la fenêtre)", mL + 6, mT + 10);
  }

  /* bande d'énergie : E(t)/E₀ des DEUX trajectoires, (½v² + g·(H−x))/(g·H) */
  const YB = (val) => bandeTop + (bandeBas - bandeTop) * (1 - val / 1.1);
  ctx.strokeStyle = "#3d4757";
  ctx.beginPath(); ctx.moveTo(mL, YB(0)); ctx.lineTo(w - mR, YB(0)); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(mL, bandeTop); ctx.lineTo(mL, bandeBas); ctx.stroke();
  ctx.strokeStyle = "#c9a53a"; ctx.setLineDash([3, 3]);
  ctx.beginPath(); ctx.moveTo(mL, YB(1)); ctx.lineTo(w - mR, YB(1)); ctx.stroke();
  ctx.setLineDash([]);
  ctx.font = "11px sans-serif"; ctx.fillStyle = "#c9a53a";
  ctx.fillText("E₀ = 1", w - mR - 40, YB(1) - 4);
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("0", mL - 10, bandeBas + 3);
  const eEuler = (j) => (0.5 * vs[j] * vs[j] + g * (H - xs2[j])) / (g * H);
  ctx.strokeStyle = "#ffd166"; ctx.lineWidth = 1.8; ctx.setLineDash([]);
  ctx.beginPath();
  for (let j = 0; j <= k; j++) {
    const px = XM(j * dt), py = YB(Math.max(0, eEuler(j)));
    if (j === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.stroke();
  if (exacte) {
    ctx.strokeStyle = "#7ad97a"; ctx.lineWidth = 1.4; ctx.setLineDash([4, 3]);
    ctx.beginPath();
    for (let j = 0; j <= k; j++) {
      const t = j * dt;
      const eEx = (0.5 * vexT(t) * vexT(t) + g * (H - xexT(t))) / (g * H);
      const px = XM(t), py = YB(Math.max(0, eEx));
      if (j === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = "#7ad97a";
    ctx.fillText("E(t)/E₀ exact", mL + 6, bandeTop + 12);
    ctx.fillStyle = "#ffd166";
    ctx.fillText("Euler", mL + 96, bandeTop + 12);
  } else {
    ctx.fillStyle = "#ffd166";
    ctx.fillText("E(t)/E₀ Euler", mL + 6, bandeTop + 12);
  }

  el.cLabo.textContent =
    "chute avec frottement · γ = " + gamma.toFixed(2) + " N·s/m → c = γ/m = " + c.toFixed(2) + " s⁻¹" +
    "   Δt = " + dt.toFixed(4) + " s   v_lim = g/γ = " + vlim.toFixed(2) + " m/s\n" +
    "fenêtre : " + TMAX.toFixed(2) + " s (jusqu'au sol, H = 2 m)   E_impact/E₀ (Euler) = " +
    eEuler(k).toFixed(3) + "\n" +
    "sol (Euler) : n_pas = " + k + ", t = " + tSolEuler.toFixed(3) + " s, v_impact = " + vs[k].toFixed(3) +
    " m/s    sol (exact) : t = " + tSolExact.toFixed(3) + " s\n" +
    "lecture : la position d'Euler prend un retard d'un pas (repère bleu après le gris) ; l'énergie se vide des\n" +
    "deux côtés à cause du frottement — la dérive propre d'Euler se lit sur l'écart bleu/pointillé (courbe principale).";
}

/* ================= Laboratoire du Chapitre 6 : « Duel d'énergie en direct » ================= */

const lab6 = {};

function initLabo6() {
  lab6.dt = $("r-dt-rk4");
  lab6.n = $("r-n-rk4");
  lab6.exacte = $("cb-exacte-rk4");
  if (!lab6.dt) return;
  etat.labo6 = Object.assign({ dt: 0.25, n: 50, exacte: true }, etat.labo6 || {});
  lab6.dt.value = String(etat.labo6.dt);
  lab6.n.value = String(etat.labo6.n);
  lab6.exacte.checked = etat.labo6.exacte;
  [lab6.dt, lab6.n].forEach((cEl) => {
    cEl.addEventListener("input", () => { majLabelsRk6(); dessiner(); });
  });
  lab6.exacte.addEventListener("change", () => { majLabelsRk6(); dessiner(); });
  majLabelsRk6();
}

function majLabelsRk6() {
  if (!lab6.dt) return;
  etat.labo6 = { dt: +lab6.dt.value, n: +lab6.n.value, exacte: lab6.exacte.checked };
  sauver();
  $("v-dt-rk4").textContent = etat.labo6.dt.toFixed(2);
  $("v-n-rk4").textContent = String(etat.labo6.n);
}

function dessinerRk4() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  if (!contenu || !lab6.dt) return;
  if (!estDeverrouillee("l4")) {
    ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("Déblocage avec la leçon 4", w / 2, h / 2 - 8);
    ctx.fillText("« Duel d'énergie en direct » : trois intégrateurs, une même énergie — le classement se chiffre", w / 2, h / 2 + 16);
    ctx.textAlign = "left";
    el.cLabo.textContent =
      "Le laboratoire « Duel d'énergie en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    return;
  }
  dessinerRk4Duel(+lab6.dt.value, +lab6.n.value, lab6.exacte.checked);
}

/* ---- noyau « duel » : les trois intégrateurs alignés sur l'oscillateur ω = 1 ---- */
function dessinerRk4Duel(dt, n, exacte) {
  const w = el.canvas.width, h = el.canvas.height;
  const mL = 44, mR = 12, mT = 14;
  const bandeTop = h - 24 - 78, bandeBas = h - 24, basMain = bandeTop - 26;

  /* Duel imposé : (x₀, v₀) = (1, 0), sans frottement, TROIS états séparés.
     Les pas recopient les formules verrouillées des leçons 1 à 5 :
       Euler explicite    : v ← v − Δt·x  puis  x ← x + Δt·v_ancienne ;
       Euler symplectique : v ← v − Δt·x  puis  x ← x + Δt·v_fraîche ;
       RK4                : quatre pentes chaînées 1-2-2-1 sur le vecteur [x, v],
                            f(t, y) = [v, −x]. */
  const duree = n * dt;
  const ts = new Float64Array(n + 1);
  const xE = new Float64Array(n + 1), xS = new Float64Array(n + 1), xR = new Float64Array(n + 1);
  const eE = new Float64Array(n + 1), eS = new Float64Array(n + 1), eR = new Float64Array(n + 1);
  ts[0] = 0.0;
  xE[0] = 1.0; xS[0] = 1.0; xR[0] = 1.0;
  eE[0] = 1.0; eS[0] = 1.0; eR[0] = 1.0;   /* E/E₀, car E₀ = ½·(1² + 0²) */
  let xe = 1.0, ve = 0.0;   /* Euler explicite */
  let xs = 1.0, vs = 0.0;   /* Euler symplectique */
  let xr = 1.0, vr = 0.0;   /* RK4 */
  for (let k = 1; k <= n; k++) {
    /* Euler explicite : la position avance avec l'ANCIENNE vitesse */
    const ven = ve - dt * xe;
    xe = xe + dt * ve;
    ve = ven;
    /* Euler symplectique : la position avance avec la vitesse FRAÎCHE — toute la différence */
    const vsn = vs - dt * xs;
    xs = xs + dt * vsn;
    vs = vsn;
    /* RK4 : les quatre pentes, chacune évaluée depuis l'état construit avec la précédente */
    const k1x = vr, k1v = -xr;
    const k2x = vr + dt / 2.0 * k1v, k2v = -(xr + dt / 2.0 * k1x);
    const k3x = vr + dt / 2.0 * k2v, k3v = -(xr + dt / 2.0 * k2x);
    const k4x = vr + dt * k3v, k4v = -(xr + dt * k3x);
    xr = xr + dt * (k1x + 2.0 * k2x + 2.0 * k3x + k4x) / 6.0;
    vr = vr + dt * (k1v + 2.0 * k2v + 2.0 * k3v + k4v) / 6.0;
    ts[k] = k * dt;
    xE[k] = xe; xS[k] = xs; xR[k] = xr;
    eE[k] = xe * xe + ve * ve; eS[k] = xs * xs + vs * vs; eR[k] = xr * xr + vr * vr;
  }

  /* zone principale : les trois positions, plafond automatique (Euler peut enfler) */
  let maxAmp = 1.0;
  for (let k = 0; k <= n; k++) {
    maxAmp = Math.max(maxAmp, Math.abs(xE[k]), Math.abs(xS[k]), Math.abs(xR[k]));
  }
  const plaf = maxAmp * 1.08;
  const dxp = w - mL - mR;
  const XM = (t) => mL + dxp * (t / duree);
  const YM = (val) => mT + (basMain - mT) * (1 - (val / plaf + 1.0) / 2.0);

  /* cadre, axe zéro, graduations de temps (partagées par les deux zones) */
  ctx.strokeStyle = "#3d4757"; ctx.lineWidth = 1; ctx.setLineDash([]);
  ctx.beginPath(); ctx.moveTo(mL, YM(0)); ctx.lineTo(w - mR, YM(0)); ctx.stroke();
  const tick = tickTemps(duree);
  ctx.font = "11px sans-serif"; ctx.fillStyle = "#647082";
  for (let t = tick; t <= duree + 1e-12; t += tick) {
    ctx.strokeStyle = "#212a36";
    ctx.beginPath(); ctx.moveTo(XM(t), mT); ctx.lineTo(XM(t), bandeTop); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(XM(t), bandeTop); ctx.lineTo(XM(t), bandeBas); ctx.stroke();
    ctx.fillText(txtTemps(t) + " s", XM(t) - 8, h - 12);
  }
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("+" + plaf.toFixed(2), 6, YM(plaf) + 3);
  ctx.fillText("−" + plaf.toFixed(2), 6, YM(-plaf) + 3);

  /* exact en pointillé gris, puis les trois concurrents (plafonnés au cadre) */
  if (exacte) {
    ctx.strokeStyle = "#7a8aa0"; ctx.lineWidth = 1.4; ctx.setLineDash([5, 4]);
    ctx.beginPath();
    for (let k = 0; k <= n; k++) {
      const px = XM(ts[k]), py = YM(Math.cos(ts[k]));
      if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke(); ctx.setLineDash([]);
  }
  const trace = (courbe, couleur) => {
    ctx.strokeStyle = couleur; ctx.lineWidth = 1.9; ctx.setLineDash([]);
    ctx.beginPath();
    for (let k = 0; k <= n; k++) {
      const px = XM(ts[k]);
      const py = Math.max(mT, Math.min(bandeTop, YM(courbe[k])));
      if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();
  };
  trace(xE, "#6fb7ff");
  trace(xS, "#ffa552");
  trace(xR, "#7ad97a");
  ctx.font = "12px sans-serif";
  ctx.fillStyle = "#6fb7ff"; ctx.fillText("x(t) — Euler", w - mR - 88, mT + 12);
  ctx.fillStyle = "#ffa552"; ctx.fillText("symplectique", w - mR - 88, mT + 28);
  ctx.fillStyle = "#7ad97a"; ctx.fillText("RK4", w - mR - 88, mT + 44);
  if (exacte) {
    ctx.fillStyle = "#7a8aa0"; ctx.fillText("cos(t) — exact", w - mR - 88, mT + 60);
  }

  /* bande d'énergie : E/E₀ des trois, échelle automatique [0, 1.15·max(E, 1)] */
  let maxE = 1.0;
  for (let k = 0; k <= n; k++) maxE = Math.max(maxE, eE[k], eS[k], eR[k]);
  const plafE = maxE * 1.15;
  const YB = (val) => bandeTop + (bandeBas - bandeTop) * (1 - val / plafE);
  ctx.strokeStyle = "#3d4757"; ctx.lineWidth = 1; ctx.setLineDash([]);
  ctx.beginPath(); ctx.moveTo(mL, YB(0)); ctx.lineTo(w - mR, YB(0)); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(mL, bandeTop); ctx.lineTo(mL, bandeBas); ctx.stroke();
  ctx.strokeStyle = "#c9a53a"; ctx.setLineDash([3, 3]);
  ctx.beginPath(); ctx.moveTo(mL, YB(1)); ctx.lineTo(w - mR, YB(1)); ctx.stroke();
  ctx.setLineDash([]);
  ctx.font = "11px sans-serif"; ctx.fillStyle = "#c9a53a";
  ctx.fillText("E₀ = 1", w - mR - 40, YB(1) - 4);
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("0", mL - 10, bandeBas + 3);
  const traceE = (courbe, couleur) => {
    ctx.strokeStyle = couleur; ctx.lineWidth = 1.6; ctx.setLineDash([]);
    ctx.beginPath();
    for (let k = 0; k <= n; k++) {
      const px = XM(ts[k]), py = Math.max(bandeTop, Math.min(bandeBas, YB(courbe[k])));
      if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();
  };
  traceE(eE, "#6fb7ff");
  traceE(eS, "#ffa552");
  traceE(eR, "#7ad97a");
  if (exacte) {
    /* les deux fermes en pointillé : (1 + Δt²)^k pour Euler, (a² + b²)^k pour RK4
       (a = 1 − Δt²/2 + Δt⁴/24, b = Δt − Δt³/6) — elles recouvrent la mesure. */
    ctx.strokeStyle = "#6fb7ff"; ctx.lineWidth = 1.2; ctx.setLineDash([4, 3]);
    let fe = 1.0;
    ctx.beginPath();
    for (let k = 0; k <= n; k++) {
      const px = XM(ts[k]), py = Math.max(bandeTop, Math.min(bandeBas, YB(fe)));
      if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      fe *= 1.0 + dt * dt;
    }
    ctx.stroke();
    const a = 1.0 - dt * dt / 2.0 + dt * dt * dt * dt / 24.0;
    const b = dt - dt * dt * dt / 6.0;
    ctx.strokeStyle = "#7ad97a"; ctx.setLineDash([4, 3]);
    let fr = 1.0;
    ctx.beginPath();
    for (let k = 0; k <= n; k++) {
      const px = XM(ts[k]), py = Math.max(bandeTop, Math.min(bandeBas, YB(fr)));
      if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      fr *= a * a + b * b;
    }
    ctx.stroke(); ctx.setLineDash([]);
  }
  ctx.fillStyle = "#6fb7ff"; ctx.fillText("E/E₀ Euler", mL + 6, bandeTop + 12);
  ctx.fillStyle = "#ffa552"; ctx.fillText("sympl.", mL + 78, bandeTop + 12);
  ctx.fillStyle = "#7ad97a"; ctx.fillText("RK4", mL + 126, bandeTop + 12);
  if (exacte) {
    ctx.fillStyle = "#5f6b7d";
    ctx.fillText("fermes (1 + Δt²)^n · (a² + b²)^n en pointillé", mL + 162, bandeTop + 12);
  }

  /* console : les ancres chiffrées du duel (à Δt = 0.25, n = 50 : 20.72 / 1.0085 / 0.99983) */
  const cosRef = Math.cos(duree);
  el.cLabo.textContent =
    "duel d'énergie · Δt = " + dt.toFixed(2) + " s   n = " + n + " pas   t = " + duree.toFixed(2) + " s" +
    "   exact : cos(t) = " + cosRef.toFixed(4) + "\n" +
    "E/E₀ final — Euler : " + eE[n].toFixed(4) + "   symplectique : " + eS[n].toFixed(4) +
    "   RK4 : " + eR[n].toFixed(5) + "\n" +
    "x final — Euler : " + xE[n].toFixed(4) + " (écart " + Math.abs(xE[n] - cosRef).toFixed(4) + ")" +
    "   sympl. : " + xS[n].toFixed(4) + " (écart " + Math.abs(xS[n] - cosRef).toFixed(4) + ")" +
    "   RK4 : " + xR[n].toFixed(4) + " (écart " + Math.abs(xR[n] - cosRef).toFixed(4) + ")\n" +
    "lecture : Euler explicite déraille — son énergie enfle EXACTEMENT en (1 + Δt²)^n ; le symplectique" +
    " reste borné mais décale la fréquence ; RK4 colle (4 évaluations de f par pas, léger amortissement" +
    " en Δt⁶/72). Le chiffre juge, pas l'œil.";
}

/* ================= Laboratoire du Chapitre 7 : « Espace des phases en direct » ================= */

const lab7 = {};

function initLabo7() {
  lab7.th1 = $("r-th1-phases");
  lab7.th2 = $("r-th2-phases");
  lab7.duree = $("r-duree-phases");
  lab7.jumelle = $("cb-jumelle-phases");
  if (!lab7.th1) return;
  etat.labo7 = Object.assign({ th1: 2.8, th2: 2.2, duree: 10, jumelle: true }, etat.labo7 || {});
  lab7.th1.value = String(etat.labo7.th1);
  lab7.th2.value = String(etat.labo7.th2);
  lab7.duree.value = String(etat.labo7.duree);
  lab7.jumelle.checked = etat.labo7.jumelle;
  [lab7.th1, lab7.th2, lab7.duree].forEach((cEl) => {
    cEl.addEventListener("input", () => { majLabelsPhases(); dessiner(); });
  });
  lab7.jumelle.addEventListener("change", () => { majLabelsPhases(); dessiner(); });
  majLabelsPhases();
}

function majLabelsPhases() {
  if (!lab7.th1) return;
  etat.labo7 = {
    th1: +lab7.th1.value, th2: +lab7.th2.value,
    duree: +lab7.duree.value, jumelle: lab7.jumelle.checked,
  };
  sauver();
  $("v-th1-phases").textContent = etat.labo7.th1.toFixed(2) + " rad";
  $("v-th2-phases").textContent = etat.labo7.th2.toFixed(2) + " rad";
  $("v-duree-phases").textContent = String(etat.labo7.duree) + " s";
}

/* ---- noyau « phases » : le double pendule (leçon 2) en JavaScript pur ---- */
/* Mêmes conventions que les leçons : y = (θ₁, θ₂, ω₁, ω₂), m = L = g = 1,
   RK4 : quatre pentes chaînées 1-2-2-1, Δt = 0.002 s FIGÉE. */
const DT_PHASES = 0.002;

function deriveeDoubleJS(y) {
  const th1 = y[0], th2 = y[1], w1 = y[2], w2 = y[3];
  const d = th1 - th2;
  const den = 3.0 - Math.cos(2.0 * d);
  const a1 = (-3.0 * Math.sin(th1) - Math.sin(th1 - 2.0 * th2)
    - 2.0 * Math.sin(d) * (w2 * w2 + w1 * w1 * Math.cos(d))) / den;
  const a2 = (2.0 * Math.sin(d) * (2.0 * w1 * w1 + 2.0 * Math.cos(th1)
    + w2 * w2 * Math.cos(d))) / den;
  return [w1, w2, a1, a2];
}

function pasDoubleJS(y, dt) {
  const e0 = deriveeDoubleJS(y);
  const y2 = y.map((v, i) => v + dt / 2.0 * e0[i]);
  const e1 = deriveeDoubleJS(y2);
  const y3 = y.map((v, i) => v + dt / 2.0 * e1[i]);
  const e2 = deriveeDoubleJS(y3);
  const y4 = y.map((v, i) => v + dt * e2[i]);
  const e3 = deriveeDoubleJS(y4);
  return y.map((v, i) => v + dt * (e0[i] + 2.0 * e1[i] + 2.0 * e2[i] + e3[i]) / 6.0);
}

function energieDoubleJS(y) {
  const d = y[0] - y[1];
  return y[2] * y[2] + 0.5 * y[3] * y[3] + y[2] * y[3] * Math.cos(d)
    - 2.0 * Math.cos(y[0]) - Math.cos(y[1]);
}

function seriesPhases(th1, th2, duree) {
  /* Les DEUX séries : la principale et la jumelle VISUELLE (écart exagéré
     1e-3 — cent mille fois le 1e-8 honnête des leçons, documenté en sortie) ;
     chaque énergie est ramenée à SA PROPRE E₀ (le piège du défi, cité aussi). */
  const n = Math.round(duree / DT_PHASES);
  let yA = [th1, th2, 0.0, 0.0];
  let yB = [th1 + 1e-3, th2, 0.0, 0.0];
  const e0A = energieDoubleJS(yA);
  const e0B = energieDoubleJS(yB);
  const th1A = [yA[0]], w1A = [yA[2]], th1B = [yB[0]], w1B = [yB[2]];
  const eA = [1.0], eB = [1.0];
  for (let k = 1; k <= n; k++) {
    yA = pasDoubleJS(yA, DT_PHASES);
    yB = pasDoubleJS(yB, DT_PHASES);
    th1A.push(yA[0]); w1A.push(yA[2]);
    th1B.push(yB[0]); w1B.push(yB[2]);
    eA.push(energieDoubleJS(yA) / e0A);
    eB.push(energieDoubleJS(yB) / e0B);
  }
  const distFin = Math.hypot(yA[0] - yB[0], yA[1] - yB[1],
    yA[2] - yB[2], yA[3] - yB[3]);
  return { n, th1A, w1A, th1B, w1B, eA, eB, e0A, e0B,
    finA: yA, finB: yB, distFin,
    driftA: energieDoubleJS(yA) / e0A - 1.0,
    driftB: energieDoubleJS(yB) / e0B - 1.0 };
}

function dessinerPhases() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  if (!contenu || !lab7.th1) return;
  if (!estDeverrouillee("l4")) {
    ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("Déblocage avec la leçon 4", w / 2, h / 2 - 8);
    ctx.fillText("« Espace des phases en direct » : le chaos du double pendule, VU puis CHIFFRÉ", w / 2, h / 2 + 16);
    ctx.textAlign = "left";
    el.cLabo.textContent =
      "Le laboratoire « Espace des phases en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    return;
  }
  const th1 = +lab7.th1.value, th2 = +lab7.th2.value, duree = +lab7.duree.value;
  const afficheJumelle = lab7.jumelle.checked;
  const S = seriesPhases(th1, th2, duree);

  const mL = 44, mR = 12, mT = 14;
  const bandeTop = h - 24 - 78, bandeBas = h - 24, basMain = bandeTop - 26;
  const cx = (mL + w - mR) / 2, cy = (mT + basMain) / 2;

  /* échelle automatique du plan (θ₁, ω₁) : max |θ₁| et ±max |ω₁| des TRAJECTOIRES */
  let plafTh = Math.abs(th1), plafW = 1e-9;
  for (let k = 0; k <= S.n; k++) {
    plafTh = Math.max(plafTh, Math.abs(S.th1A[k]), Math.abs(S.th1B[k]));
    plafW = Math.max(plafW, Math.abs(S.w1A[k]), Math.abs(S.w1B[k]));
  }
  plafTh *= 1.08; plafW *= 1.12;
  const dxp = (w - mL - mR) / 2 / plafTh;
  const dyp = (basMain - mT) / 2 / plafW;
  const XP = (t) => cx + dxp * t;
  const YP = (v) => cy - dyp * v;

  /* cadre, axes zéro, graduations de temps (partagées par les deux zones) */
  ctx.strokeStyle = "#3d4757"; ctx.lineWidth = 1; ctx.setLineDash([]);
  ctx.beginPath(); ctx.moveTo(mL, YP(0)); ctx.lineTo(w - mR, YP(0)); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(XP(0), mT); ctx.lineTo(XP(0), bandeTop); ctx.stroke();
  const dureeVraie = S.n * DT_PHASES;
  const tick = tickTemps(dureeVraie);
  ctx.font = "11px sans-serif"; ctx.fillStyle = "#647082";
  for (let t = tick; t <= dureeVraie + 1e-12; t += tick) {
    ctx.strokeStyle = "#212a36";
    ctx.beginPath(); ctx.moveTo(XP(t), mT); ctx.lineTo(XP(t), bandeTop); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(XP(t), bandeTop); ctx.lineTo(XP(t), bandeBas); ctx.stroke();
    ctx.fillText(txtTemps(t) + " s", XP(t) - 8, h - 12);
  }
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("θ₁ → −" + plafTh.toFixed(1), 6, YP(0) + 3);
  ctx.fillText("θ₁ → +" + plafTh.toFixed(1), w - mR - 62, YP(0) + 3);
  ctx.fillText("ω₁ +", XP(0) + 6, mT + 10);
  ctx.fillText("ω₁ −", XP(0) + 6, bandeTop - 4);

  /* les trajectoires : main BLEUE, jumelle ORANGE (écart VISUEL exagéré 1e-3) */
  if (afficheJumelle) {
    ctx.strokeStyle = "#ffa552"; ctx.lineWidth = 1.5; ctx.setLineDash([]);
    ctx.beginPath();
    for (let k = 0; k <= S.n; k++) {
      const px = XP(S.th1B[k]), py = YP(Math.max(-plafW, Math.min(plafW, S.w1B[k])));
      if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();
  }
  ctx.strokeStyle = "#6fb7ff"; ctx.lineWidth = 1.9; ctx.setLineDash([]);
  ctx.beginPath();
  for (let k = 0; k <= S.n; k++) {
    const px = XP(S.th1A[k]), py = YP(Math.max(-plafW, Math.min(plafW, S.w1A[k])));
    if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.stroke();

  /* points de départ : deux cercles pleins DISTINCTS (l'écart 1e-3, visible) */
  ctx.fillStyle = "#6fb7ff";
  ctx.beginPath(); ctx.arc(XP(th1), YP(0), 3.5, 0, 2 * Math.PI); ctx.fill();
  if (afficheJumelle) {
    ctx.fillStyle = "#ffa552";
    ctx.beginPath(); ctx.arc(XP(th1 + 1e-3), YP(0), 3.5, 0, 2 * Math.PI); ctx.fill();
  }
  ctx.font = "12px sans-serif";
  ctx.fillStyle = "#6fb7ff"; ctx.fillText("principale (θ₁₀, ω₁)", mL + 8, mT + 12);
  ctx.fillStyle = "#ffa552";
  if (afficheJumelle) ctx.fillText("jumelle VISUELLE (θ₁₀ + 0.001)", mL + 8, mT + 28);

  /* bande d'énergie : E(t)/E₀ chacune à SA PROPRE E₀ + repère E₀ ocre + zéro */
  let maxE = 1.0;
  for (let k = 0; k <= S.n; k++) maxE = Math.max(maxE, Math.abs(S.eA[k]), Math.abs(S.eB[k]));
  const plafE = maxE * 1.15;
  const YB = (val) => bandeTop + (bandeBas - bandeTop) * (1 - val / plafE);
  ctx.strokeStyle = "#3d4757"; ctx.lineWidth = 1; ctx.setLineDash([]);
  ctx.beginPath(); ctx.moveTo(mL, YB(0)); ctx.lineTo(w - mR, YB(0)); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(mL, bandeTop); ctx.lineTo(mL, bandeBas); ctx.stroke();
  ctx.strokeStyle = "#c9a53a"; ctx.setLineDash([3, 3]);
  ctx.beginPath(); ctx.moveTo(mL, YB(1)); ctx.lineTo(w - mR, YB(1)); ctx.stroke();
  ctx.setLineDash([]);
  ctx.font = "11px sans-serif"; ctx.fillStyle = "#c9a53a";
  ctx.fillText("E₀ = 1", w - mR - 40, YB(1) - 4);
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("0", mL - 10, bandeBas + 3);
  const traceE = (courbe, couleur) => {
    ctx.strokeStyle = couleur; ctx.lineWidth = 1.6; ctx.setLineDash([]);
    ctx.beginPath();
    for (let k = 0; k <= S.n; k++) {
      const px = mL + (w - mL - mR) * (k / S.n);
      const py = Math.max(bandeTop, Math.min(bandeBas, YB(courbe[k])));
      if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();
  };
  traceE(S.eA, "#6fb7ff");
  if (afficheJumelle) traceE(S.eB, "#ffa552");
  ctx.fillStyle = "#6fb7ff"; ctx.fillText("E/E₀ principale", mL + 6, bandeTop + 12);
  if (afficheJumelle) {
    ctx.fillStyle = "#ffa552"; ctx.fillText("E/E₀jumelle (SA PROPRE E₀)", mL + 116, bandeTop + 12);
  }

  /* console : les ancres chiffrées du chaos en direct */
  el.cLabo.textContent =
    "espace des phases · double pendule (m = L = g = 1) · Δt = 0.002 s figé   n = " + S.n +
    " pas   t = " + dureeVraie.toFixed(1) + " s\n" +
    "lancement : θ₁₀ = " + th1.toFixed(2) + " rad   θ₂₀ = " + th2.toFixed(2) + " rad   E₀ principale = " +
    S.e0A.toFixed(4) + "   E₀jumelle (SA PROPRE, décalée) = " + S.e0B.toFixed(4) + "\n" +
    "plan (θ₁, ω₁) auto-échelle : max |θ₁| = " + (plafTh / 1.08).toFixed(2) + " rad   max |ω₁| = " +
    (plafW / 1.12).toFixed(2) + " rad/s\n" +
    (afficheJumelle
      ? "distance finale des deux traces (4 composantes, écart VISUEL 1e-3) = " + S.distFin.toFixed(4) + "\n"
      : "jumelle masquée (case) — distance finale quand même chiffrée : " + S.distFin.toFixed(4) + "\n") +
    "dérive d'énergie — principale : " + S.driftA.toExponential(1) +
    "   jumelle : " + S.driftB.toExponential(1) + " (chacune à sa PROPRE E₀)\n" +
    "lecture : l'écart de la jumelle AFFICHÉE est exagéré (0.001, cent mille fois le 1e-8 des leçons, sinon les\ncourbes se recouvrent) pour être VU ; le λ CHIFFRÉ honnête se mesure à la leçon 5 et au défi — écart fixe\n1e-8, DÉTERMINISTE, aucune graine. Le chiffre juge, pas l'œil.";
}


/* ================= Laboratoire du Chapitre 8 : « Sphère de Bloch en direct » ================= */
/* Le qubit θ/φ rendu géométrique : projection orthographique d'une sphère
   wireframe manipulable (yaw libre autour de l'axe Bloch Z + tangage borné),
   flèche d'état, projections en tirets, console Born/⟨σ⟩ — tout est CALCULÉ
   en JS pur (mêmes conventions que les leçons), AUCUNE graine : la mesure
   AFFICHE les probabilités de Born, jamais un tirage. */

const lab8 = {};

function initLabo8() {
  lab8.theta = $("r-theta-bloch");
  lab8.phi = $("r-phi-bloch");
  lab8.proj = $("cb-proj-bloch");
  if (!lab8.theta) return;
  etat.labo8 = Object.assign(
    { theta: Math.PI / 3, phi: Math.PI / 4, proj: true, vyaw: 0.0, vpitch: 0.55 },
    etat.labo8 || {}
  );
  lab8.theta.value = String(etat.labo8.theta);
  lab8.phi.value = String(etat.labo8.phi);
  lab8.proj.checked = etat.labo8.proj;
  lab8.drague = false;
  [lab8.theta, lab8.phi].forEach((cEl) => {
    cEl.addEventListener("input", () => { majLabelsBloch(); dessiner(); });
  });
  lab8.proj.addEventListener("change", () => { majLabelsBloch(); dessiner(); });
  /* glisser 3D : la caméra est un ÉTAT SÉPARÉ (vyaw/vpitch), les curseurs
     θ/φ figurent l'ÉTAT quantique — les deux ne se mélangent jamais. */
  el.canvas.addEventListener("pointerdown", (ev) => {
    if (laboType() !== "bloch") return;
    lab8.drague = true;
    lab8.px = ev.clientX;
    lab8.py = ev.clientY;
    try { el.canvas.setPointerCapture(ev.pointerId); } catch (e) { /* rien */ }
  });
  el.canvas.addEventListener("pointermove", (ev) => {
    if (!lab8.drague || laboType() !== "bloch") return;
    const dx = ev.clientX - lab8.px, dy = ev.clientY - lab8.py;
    lab8.px = ev.clientX;
    lab8.py = ev.clientY;
    etat.labo8.vyaw += dx * 0.008;
    etat.labo8.vpitch = Math.max(-1.4, Math.min(1.4, etat.labo8.vpitch + dy * 0.008));
    sauver();
    dessiner();
  });
  el.canvas.addEventListener("pointerup", () => { lab8.drague = false; });
  majLabelsBloch();
}

function majLabelsBloch() {
  if (!lab8.theta) return;
  etat.labo8 = Object.assign(
    { theta: Math.PI / 3, phi: Math.PI / 4, proj: true, vyaw: 0.0, vpitch: 0.55 },
    etat.labo8 || {},
    { theta: +lab8.theta.value, phi: +lab8.phi.value, proj: lab8.proj.checked }
  );
  sauver();
  $("v-theta-bloch").textContent = etat.labo8.theta.toFixed(2) + " rad";
  $("v-phi-bloch").textContent = etat.labo8.phi.toFixed(2) + " rad";
}

/* noyau « bloch » : |ψ(θ, φ)⟩ = cos(θ/2)|0⟩ + e^(iφ)·sin(θ/2)|1⟩, en JS pur.
   Valeurs au défaut (π/3, π/4) collées aux ancres Python du chapitre :
   α = 0.8660254037844387, β = 0.35355339059327373 + 0.3535533905932737i,
   P₀ = 0.7500000000000001, (x, y, z) = (0.6123724356957945, 0.6123724356957945,
   0.5000000000000002), ‖⟨σ⟩‖ = 1, P₀ − (1+z)/2 = 0. */
function noyauBloch(th, ph) {
  const al = Math.cos(th / 2.0);
  const sb = Math.sin(th / 2.0);
  const bRe = sb * Math.cos(ph);
  const bIm = sb * Math.sin(ph);
  const p0 = al * al;
  const p1 = sb * sb;
  const xB = 2.0 * al * bRe;
  const yB = 2.0 * al * bIm;
  const zB = al * al - sb * sb;
  return { al, bRe, bIm, p0, p1, xB, yB, zB,
    norme: Math.hypot(xB, yB, zB) };
}

/* projection orthographique : yaw autour de l'axe Bloch Z, puis tangage ;
   sx = x′, sy = −z′, profondeur (devant = +) = y′ */
function projBloch(p, R, cx, cy, vyaw, vpitch) {
  const ca = Math.cos(vyaw), sa = Math.sin(vyaw);
  const cp = Math.cos(vpitch), sp = Math.sin(vpitch);
  const x1 = p[0] * ca + p[1] * sa;
  const y1 = -p[0] * sa + p[1] * ca;
  const y2 = y1 * cp + p[2] * sp;
  const z2 = -y1 * sp + p[2] * cp;
  return [cx + R * x1, cy - R * z2, y2];
}

function dessinerBloch() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  if (!contenu || !lab8.theta) return;
  if (!estDeverrouillee("l4")) {
    ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("Déblocage avec la leçon 4", w / 2, h / 2 - 8);
    ctx.fillText("« Sphère de Bloch en direct » : le qubit VU puis CHIFFRÉ — Born calculé, jamais un tirage", w / 2, h / 2 + 16);
    ctx.textAlign = "left";
    el.cLabo.textContent =
      "Le laboratoire « Sphère de Bloch en direct » est accessible dès la leçon 4. Traite d'abord les leçons 1 à 3.";
    return;
  }
  const th = +lab8.theta.value, ph = +lab8.phi.value;
  const vyaw = etat.labo8.vyaw, vpitch = etat.labo8.vpitch;
  const R = Math.min(w, h) / 2 - 46;
  const cx = w / 2, cy = h / 2;
  const P = (p) => projBloch(p, R, cx, cy, vyaw, vpitch);
  const K = noyauBloch(th, ph);

  /* sphère wireframe : 2 latitudes (z = ±0.5) + 6 méridiennes (tous les 30°),
     alpha deux tons selon la profondeur (arrière 0.26 / devant 0.72) */
  const segmente = (points) => {
    ctx.lineWidth = 1; ctx.setLineDash([]);
    for (let k = 0; k < points.length - 1; k++) {
      const a = P(points[k]), b = P(points[k + 1]);
      ctx.strokeStyle = (a[2] + b[2]) / 2 >= 0
        ? "rgba(139, 150, 165, 0.72)"
        : "rgba(139, 150, 165, 0.26)";
      ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
    }
  };
  const n = 72;
  for (const zc of [-0.5, 0.5]) {
    const r = Math.sqrt(1.0 - zc * zc);
    const pts = [];
    for (let k = 0; k <= n; k++) {
      const t = (k / n) * 2.0 * Math.PI;
      pts.push([r * Math.cos(t), r * Math.sin(t), zc]);
    }
    segmente(pts);
  }
  for (let m = 0; m < 6; m++) {
    const ang = m * Math.PI / 6.0;
    const pts = [];
    for (let k = 0; k <= n; k++) {
      const t = (k / n) * 2.0 * Math.PI;
      pts.push([Math.sin(t) * Math.cos(ang), Math.sin(t) * Math.sin(ang), Math.cos(t)]);
    }
    segmente(pts);
  }

  /* axes X/Y/Z étiquetés (bras négatifs atténués, étiquettes au bout) */
  const orig = P([0, 0, 0]);
  ctx.lineWidth = 1; ctx.setLineDash([]);
  for (const [dir, nom] of [[[1, 0, 0], "X"], [[0, 1, 0], "Y"], [[0, 0, 1], "Z"]]) {
    const neg = P([-dir[0] * 1.0, -dir[1] * 1.0, -dir[2] * 1.0]);
    const pos = P([dir[0] * 1.12, dir[1] * 1.12, dir[2] * 1.12]);
    ctx.strokeStyle = "rgba(139, 150, 165, 0.30)";
    ctx.beginPath(); ctx.moveTo(orig[0], orig[1]); ctx.lineTo(neg[0], neg[1]); ctx.stroke();
    ctx.strokeStyle = "rgba(139, 150, 165, 0.62)";
    ctx.beginPath(); ctx.moveTo(orig[0], orig[1]); ctx.lineTo(pos[0], pos[1]); ctx.stroke();
    ctx.font = "12px sans-serif"; ctx.fillStyle = "#8b96a5"; ctx.textAlign = "center";
    ctx.fillText(nom, pos[0] + (dir[0] ? 9 : 0), pos[1] + (dir[2] ? -6 : 4));
    ctx.textAlign = "left";
  }

  /* pôles repérés : |0⟩ ocre au nord, |1⟩ atténué au sud */
  const pn = P([0, 0, 1]), ps = P([0, 0, -1]);
  ctx.fillStyle = "#c9a53a";
  ctx.beginPath(); ctx.arc(pn[0], pn[1], 2.2, 0, 2 * Math.PI); ctx.fill();
  ctx.font = "12px sans-serif"; ctx.textAlign = "left";
  ctx.fillText("|0⟩", pn[0] + 6, pn[1] - 4);
  ctx.fillStyle = "#5f6b7d";
  ctx.beginPath(); ctx.arc(ps[0], ps[1], 2.2, 0, 2 * Math.PI); ctx.fill();
  ctx.fillText("|1⟩", ps[0] + 6, ps[1] + 12);

  /* projections en tirets (case) : chute vers le plan équatorial, retour à
     l'origine, horizontale vers l'axe Z à la hauteur z + marqueur ocre */
  const bout = P([K.xB, K.yB, K.zB]);
  if (lab8.proj.checked) {
    const pied = P([K.xB, K.yB, 0]);
    const haut = P([0, 0, K.zB]);
    ctx.strokeStyle = "#647082"; ctx.lineWidth = 1.2; ctx.setLineDash([4, 3]);
    ctx.beginPath(); ctx.moveTo(bout[0], bout[1]); ctx.lineTo(pied[0], pied[1]); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(pied[0], pied[1]); ctx.lineTo(orig[0], orig[1]); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(bout[0], bout[1]); ctx.lineTo(haut[0], haut[1]); ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = "#c9a53a";
    ctx.beginPath(); ctx.arc(haut[0], haut[1], 2.6, 0, 2 * Math.PI); ctx.fill();
  }

  /* la flèche d'état BLEUE, du centre au point (x, y, z), disque au bout */
  ctx.strokeStyle = "#6fb7ff"; ctx.lineWidth = 2.4; ctx.setLineDash([]);
  ctx.beginPath(); ctx.moveTo(orig[0], orig[1]); ctx.lineTo(bout[0], bout[1]); ctx.stroke();
  ctx.fillStyle = "#6fb7ff";
  ctx.beginPath(); ctx.arc(bout[0], bout[1], 4.5, 0, 2 * Math.PI); ctx.fill();

  /* console : le qubit chiffré — Born CALCULÉ (aucune graine), ⟨σ⟩, suture */
  const ecart = K.p0 - (1.0 + K.zB) / 2.0;
  const bImTxt = (K.bIm >= 0 ? "+" : "−") + Math.abs(K.bIm).toFixed(4) + "i";
  el.cLabo.textContent =
    "sphère de Bloch · qubit unique   θ = " + th.toFixed(2) + " rad   φ = " + ph.toFixed(2) + " rad\n" +
    "ket : α = " + K.al.toFixed(4) + "+0.0000i   β = " + K.bRe.toFixed(4) + bImTxt +
    "   |α|² + |β|² = " + (K.p0 + K.p1).toFixed(6) + "\n" +
    "Born (CALCULÉES, aucune graine) : P₀ = " + K.p0.toFixed(6) + "   P₁ = " + K.p1.toFixed(6) +
    "   ⟨σ⟩ : x = " + K.xB.toFixed(4) + "   y = " + K.yB.toFixed(4) + "   z = " + K.zB.toFixed(4) +
    "   ‖⟨σ⟩‖ = " + K.norme.toFixed(6) + "\n" +
    "suture Born-Bloch : P₀ − (1+z)/2 = " + ecart.toFixed(6) +
    "   (θ = 0 : pôle nord — la longitude φ dégénère, elle ne se voit plus)\n" +
    "vue : yaw = " + vyaw.toFixed(2) + " rad   tangage = " + vpitch.toFixed(2) + " rad (glisser la sphère : yaw libre, tangage borné ±1.4) · la mesure AFFICHE P₀/P₁, jamais un tirage";
}


/* ================= Laboratoire du Chapitre 9 : « Diffusion thermique 2D en direct » ================= */
/* La plaque qui refroidit : FTCS 2D (le pas_chaleur_2d de la leçon 5, miroir
   bit-exact en JS — MÊME groupement d'expression par cellule), grille 64×48
   animée en boucle rAF, bords froids (Dirichlet 0), source gaussienne σ = 3.2
   au centre par AFFECTATION de cellule, peinture au glisser (pinceau
   gaussien — un geste humain, AUCUNE graine), colormap relative au max,
   isolignes et console de comptabilité (S, max, pas, verdict 2D, bilan
   anneau). La grille n'est PAS persistée : elle est réinitialisée à chaque
   entrée dans le labo. */

const lab9 = { actif: false, grille: null, pas: 0, pireAnneau: 0.0, drague: false };
const LAB9_WX = 64;            /* colonnes (i = 0..63) */
const LAB9_WY = 48;            /* lignes (j = 0..47) */
const LAB9_SIG_SOURCE = 3.2;
const LAB9_ISOLIGNES = [0.05, 0.15, 0.35, 0.65, 0.9];
const LAB9_COULEURS = [
  [0.00, 11, 13, 18],          /* #0b0d12 noir (fond) */
  [0.26, 18, 56, 105],         /* bleu profond */
  [0.52, 111, 183, 255],       /* #6fb7ff */
  [0.72, 201, 165, 58],        /* #c9a53a ocre */
  [0.86, 255, 165, 82],        /* #ffa552 orange */
  [1.00, 255, 232, 200],       /* blanc chaud #ffe8c8 */
];
let raf9 = null;

function initLabo9() {
  lab9.r = $("r-diff2d-r");
  lab9.vitesse = $("r-diff2d-vitesse");
  lab9.pinceau = $("r-diff2d-pinceau");
  lab9.iso = $("cb-diff2d-iso");
  lab9.reset = $("btn-diff2d-reset");
  if (!lab9.r) return;
  etat.labo9 = Object.assign(
    { r: 0.20, vitesse: 6, pinceau: 3.2, iso: true },
    etat.labo9 || {}
  );
  lab9.r.value = String(etat.labo9.r);
  lab9.vitesse.value = String(etat.labo9.vitesse);
  lab9.pinceau.value = String(etat.labo9.pinceau);
  lab9.iso.checked = etat.labo9.iso;
  [lab9.r, lab9.vitesse, lab9.pinceau].forEach((cEl) => {
    cEl.addEventListener("input", majLabelsDiffusion2D);
  });
  lab9.iso.addEventListener("change", () => {
    etat.labo9.iso = lab9.iso.checked; sauver();
  });
  lab9.reset.addEventListener("click", () => {
    if (laboType() !== "diffusion2d") return;
    initGrilleDiffusion2D();
  });
  /* peinture au glisser : chaque cellule survolée prend
     max(courant, exp(−(di² + dj²)/(2σ²))) — le pinceau n'AJOUTE que de la
     chaleur ; les bords sont ré-imposés froids après chaque geste. */
  el.canvas.addEventListener("pointerdown", (ev) => {
    if (laboType() !== "diffusion2d" || !estDeverrouillee("l5")) return;
    lab9.drague = true;
    try { el.canvas.setPointerCapture(ev.pointerId); } catch (e) { /* rien */ }
    peindreDiffusion2D(ev);
    ev.preventDefault();
  });
  el.canvas.addEventListener("pointermove", (ev) => {
    if (!lab9.drague || laboType() !== "diffusion2d") return;
    peindreDiffusion2D(ev);
    ev.preventDefault();
  });
  el.canvas.addEventListener("pointerup", () => { lab9.drague = false; });
  majLabelsDiffusion2D();
}

function majLabelsDiffusion2D() {
  if (!lab9.r) return;
  etat.labo9 = Object.assign(
    { r: 0.20, vitesse: 6, pinceau: 3.2, iso: true },
    etat.labo9 || {},
    { r: +lab9.r.value, vitesse: +lab9.vitesse.value,
      pinceau: +lab9.pinceau.value, iso: lab9.iso.checked }
  );
  sauver();
  $("v-diff2d-r").textContent = etat.labo9.r.toFixed(2);
  $("v-diff2d-vitesse").textContent = String(etat.labo9.vitesse) + " pas/image";
  $("v-diff2d-pinceau").textContent = "σ = " + etat.labo9.pinceau.toFixed(1);
}

/* source : gaussienne σ = 3.2 au centre (colonne 32, ligne 24) par
   AFFECTATION de cellule — miroir de la référence Python du pont (f₀) :
   grille[24][32] = 1.0, grille[24][33] = grille[24][31] = 0.9523447998951764,
   grille[25][24] = grille[23][24] = 0.0418431102595916, bords = 0.0. */
function initGrilleDiffusion2D() {
  const g = new Array(LAB9_WY);
  for (let j = 0; j < LAB9_WY; j++) {
    g[j] = new Float64Array(LAB9_WX);
    for (let i = 0; i < LAB9_WX; i++) {
      g[j][i] = Math.exp(-(((i - 32) ** 2 + (j - 24) ** 2)
                           / (2.0 * LAB9_SIG_SOURCE * LAB9_SIG_SOURCE)));
    }
  }
  for (let i = 0; i < LAB9_WX; i++) {
    g[0][i] = 0.0;
    g[LAB9_WY - 1][i] = 0.0;
  }
  for (let j = 0; j < LAB9_WY; j++) {
    g[j][0] = 0.0;
    g[j][LAB9_WX - 1] = 0.0;
  }
  lab9.grille = g;
  lab9.pas = 0;
  lab9.pireAnneau = 0.0;
}

/* noyau FTCS 2D : miroir bit-exact du stencil NumPy de la leçon 5, avec le
   MÊME groupement d'expression par cellule :
   s[j][i] = u[j][i] + rx·(u[j−1][i] − 2·u[j][i] + u[j+1][i])
                      + ry·(u[j][i−1] − 2·u[j][i] + u[j][i+1])
   (bords recopiés : le stencil n'a pas de voisin au-dehors). */
function pasChaleur2D(u, rx, ry) {
  const s = new Array(LAB9_WY);
  for (let j = 0; j < LAB9_WY; j++) s[j] = u[j].slice();
  for (let j = 1; j < LAB9_WY - 1; j++) {
    for (let i = 1; i < LAB9_WX - 1; i++) {
      s[j][i] = u[j][i]
        + rx * (u[j - 1][i] - 2.0 * u[j][i] + u[j + 1][i])
        + ry * (u[j][i - 1] - 2.0 * u[j][i] + u[j][i + 1]);
    }
  }
  return s;
}

/* sommes ligne-major (référence du pont : boucles j puis i, s part de 0.0) */
function sommeLignes(u) {
  let s = 0.0;
  for (let j = 0; j < LAB9_WY; j++) {
    for (let i = 0; i < LAB9_WX; i++) s += u[j][i];
  }
  return s;
}

/* l'anneau de bord de la leçon 5 : haut + bas + gauche + droite (les coins,
   eux, ne bougent jamais) — haut/bas en lignes 1 et WY−2, gauche/droite en
   colonnes 1 et WX−2, sans recouvrement. */
function sommeAnneau(u) {
  let s = 0.0;
  for (let i = 1; i < LAB9_WX - 1; i++) s += u[1][i];
  for (let i = 1; i < LAB9_WX - 1; i++) s += u[LAB9_WY - 2][i];
  for (let j = 1; j < LAB9_WY - 1; j++) s += u[j][1];
  for (let j = 1; j < LAB9_WY - 1; j++) s += u[j][LAB9_WX - 2];
  return s;
}

function peindreDiffusion2D(ev) {
  if (!lab9.grille) return;
  const rect = el.canvas.getBoundingClientRect();
  const x = (ev.clientX - rect.left) * (el.canvas.width / rect.width);
  const y = (ev.clientY - rect.top) * (el.canvas.height / rect.height);
  const ci = Math.floor(x / (el.canvas.width / LAB9_WX));
  const cj = Math.floor(y / (el.canvas.height / LAB9_WY));
  const sigma = Math.max(0.5, +etat.labo9.pinceau || 3.2);
  const rayon = Math.ceil(sigma * 2.5);
  let touche = false;
  for (let dj = -rayon; dj <= rayon; dj++) {
    const j = cj + dj;
    if (j < 0 || j >= LAB9_WY) continue;
    for (let di = -rayon; di <= rayon; di++) {
      const i = ci + di;
      if (i < 0 || i >= LAB9_WX) continue;
      const v = Math.exp(-((di * di + dj * dj) / (2.0 * sigma * sigma)));
      if (v > lab9.grille[j][i]) {
        lab9.grille[j][i] = v;
        touche = true;
      }
    }
  }
  if (touche) {
    for (let i = 0; i < LAB9_WX; i++) {
      lab9.grille[0][i] = 0.0;
      lab9.grille[LAB9_WY - 1][i] = 0.0;
    }
    for (let j = 0; j < LAB9_WY; j++) {
      lab9.grille[j][0] = 0.0;
      lab9.grille[j][LAB9_WX - 1] = 0.0;
    }
    /* la peinture est une source EXTERNE : la comptabilité pure du bilan
       anneau repart à zéro (comme au moment du reset) */
    lab9.pireAnneau = 0.0;
  }
}

function couleurDiffusion2D(t) {
  const u = t < 0 ? 0 : (t > 1 ? 1 : t);
  for (let k = 1; k < LAB9_COULEURS.length; k++) {
    const a = LAB9_COULEURS[k - 1], b = LAB9_COULEURS[k];
    if (u <= b[0]) {
      const f = (u - a[0]) / (b[0] - a[0]);
      return "rgb(" + Math.round(a[1] + f * (b[1] - a[1])) + ", "
        + Math.round(a[2] + f * (b[2] - a[2])) + ", "
        + Math.round(a[3] + f * (b[3] - a[3])) + ")";
    }
  }
  return "rgb(255, 232, 200)";
}

/* isolignes en tireté gris : traits d'arêtes entre deux cellules de part et
   d'autre du seuil (relatif au max courant) */
function dessinerIsolignesDiffusion2D(mx, cw, ch) {
  ctx.save();
  ctx.strokeStyle = "rgba(139, 150, 165, 0.55)";
  ctx.lineWidth = 1;
  ctx.setLineDash([3, 3]);
  for (const part of LAB9_ISOLIGNES) {
    const seuil = part * mx;
    ctx.beginPath();
    for (let j = 0; j < LAB9_WY; j++) {
      for (let i = 0; i < LAB9_WX - 1; i++) {
        const a = lab9.grille[j][i], b = lab9.grille[j][i + 1];
        if ((a < seuil && b >= seuil) || (b < seuil && a >= seuil)) {
          const x = (i + 1) * cw;
          ctx.moveTo(x, j * ch);
          ctx.lineTo(x, (j + 1) * ch);
        }
      }
    }
    for (let j = 0; j < LAB9_WY - 1; j++) {
      for (let i = 0; i < LAB9_WX; i++) {
        const a = lab9.grille[j][i], b = lab9.grille[j + 1][i];
        if ((a < seuil && b >= seuil) || (b < seuil && a >= seuil)) {
          const y = (j + 1) * ch;
          ctx.moveTo(i * cw, y);
          ctx.lineTo((i + 1) * cw, y);
        }
      }
    }
    ctx.stroke();
  }
  ctx.restore();
}

function ecranDeblocage9() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
  ctx.fillText("Déblocage avec la leçon 5", w / 2, h / 2 - 8);
  ctx.fillText("« Diffusion thermique 2D en direct » : la plaque qui refroidit — FTCS 2D, bords froids, peinture à la main",
    w / 2, h / 2 + 16);
  ctx.textAlign = "left";
  el.cLabo.textContent =
    "Le laboratoire « Diffusion thermique 2D en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
}

/* boucle rAF (nouvelle pour ce labo : les labos Ch. 1-8 redessinent sur
   événement) — auto-terminée si laboType() ≠ "diffusion2d" (relancée par le
   dispatch de dessiner()), chaque image enchaîne « vitesse » pas du schéma */
function boucleDiffusion2D() {
  raf9 = null;
  if (laboType() !== "diffusion2d" || !estDeverrouillee("l5") || !lab9.grille) {
    lab9.actif = false;
    return;
  }
  const r = Math.min(0.49, Math.max(0.05, +etat.labo9.r || 0.20));
  const vitesse = Math.min(30, Math.max(1, Math.round(+etat.labo9.vitesse || 6)));
  for (let k = 0; k < vitesse; k++) {
    const avantS = sommeLignes(lab9.grille);
    const anneauS = sommeAnneau(lab9.grille);
    const apres = pasChaleur2D(lab9.grille, r, r);
    const ds = sommeLignes(apres) - avantS;
    /* la comptabilité de la leçon 5, en direct : ΔS = −r·anneau à l'epsilon
       machine près (mesuré ~1e-13 sur la référence Python) */
    lab9.pireAnneau = Math.max(lab9.pireAnneau, Math.abs(ds - (-r * anneauS)));
    lab9.grille = apres;
  }
  lab9.pas += vitesse;
  renduDiffusion2D();
  raf9 = requestAnimationFrame(boucleDiffusion2D);
}

function dessinerDiffusion2D() {
  if (!lab9.r) return;
  if (!estDeverrouillee("l5")) {
    if (raf9 !== null) { cancelAnimationFrame(raf9); raf9 = null; }
    lab9.actif = false;
    ecranDeblocage9();
    return;
  }
  if (!lab9.actif) {
    lab9.actif = true;
    initGrilleDiffusion2D();
  }
  if (raf9 === null) raf9 = requestAnimationFrame(boucleDiffusion2D);
}

function renduDiffusion2D() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  const cw = w / LAB9_WX, ch = h / LAB9_WY;
  let mx = 0.0;
  for (let j = 0; j < LAB9_WY; j++) {
    for (let i = 0; i < LAB9_WX; i++) {
      const v = lab9.grille[j][i];
      if (v > mx) mx = v;
    }
  }
  const denom = mx > 1e-12 ? mx : 1.0;  /* plaque froide : colormap dégénère proprement */
  for (let j = 0; j < LAB9_WY; j++) {
    const y = j * ch;
    for (let i = 0; i < LAB9_WX; i++) {
      ctx.fillStyle = couleurDiffusion2D(lab9.grille[j][i] / denom);
      ctx.fillRect(i * cw, y, cw + 1, ch + 1);
    }
  }
  if (lab9.iso.checked && mx > 1e-12) dessinerIsolignesDiffusion2D(mx, cw, ch);
  const S = sommeLignes(lab9.grille);
  const r = +etat.labo9.r || 0.20;
  const somme = 2.0 * r;
  const verdict = somme <= 0.5
    ? "stable (rx + ry = " + somme.toFixed(2) + " ≤ 0.50)"
    : "instable (rx + ry = " + somme.toFixed(2) + " > 0.50)";
  el.cLabo.textContent =
    "diffusion thermique 2D · grille " + LAB9_WX + "×" + LAB9_WY +
    ", bords froids (Dirichlet 0) · source gaussienne σ = " +
    LAB9_SIG_SOURCE.toFixed(1) + " au centre (col 32, ligne 24)\n" +
    "S = " + S.toFixed(6) + "   max = " + mx.toFixed(6) +
    "   pas = " + lab9.pas + "   r = rx = ry = " + r.toFixed(2) + "\n" +
    "verdict 2D : " + verdict + "   (condition de la leçon 5 : rx + ry ≤ 0.50)\n" +
    "bilan anneau : max|ΔS − (−r·anneau)| = " + lab9.pireAnneau.toExponential(2) +
    "  (comptabilité pure depuis la dernière peinture — attendu ~1e-13)\n" +
    "peinture : glisser sur la plaque pour AJOUTER de la chaleur (pinceau σ = " +
    (+etat.labo9.pinceau || 3.2).toFixed(1) + ") · les bords restent froids · « Repartir de la source » réinitialise";
}


/* ================= Labo 10 : Paquet d'onde en direct (Ch. 10) =================
   Grille N = 200 (L = 20, dx = 0.1, dt = 0.002) NON persistée ; paquet
   gaussien x₀ = 4, σ₀ = 0.8, p₀ au curseur ; barrière/puits centrés x = 10
   (cases par Math.round) ; un pas de Crank-Nicolson résolu par l'algorithme
   de Thomas, en complexes MANUELS re/im — division complexe manuelle cdiv
   (la division native Python suit l'algorithme de Smith : le miroir Python
   du pont tools/pont_labo10.py utilise la MÊME cdiv, jamais `/` natif). */

const lab10 = { actif: false, psiRe: null, psiIm: null, V: null, pas: 0,
  maxInit: 0.0, i0: 0, i1: 0 };
const LAB10_N = 200;             /* points (i = 0..199) */
const LAB10_L = 20.0;            /* boîte [0, 20) */
const LAB10_DT = 0.002;
const LAB10_X0 = 4.0;            /* centre initial du paquet */
const LAB10_SIG0 = 0.8;          /* largeur initiale du paquet */
const LAB10_XC = 10.0;           /* centre de la barrière / du puits */
let raf10 = null;

function lab10Dx() { return LAB10_L / LAB10_N; }

/* cmul/cdiv : multiplication native OK ((ac−bd, ad+bc) des deux côtés) ;
   division MANUELLE identique des deux côtés du pont (formule naïve). */
function cmulLab10(ar, ai, br, bi) {
  return [ar * br - ai * bi, ar * bi + ai * br];
}
function cdivLab10(ar, ai, br, bi) {
  const d = br * br + bi * bi;
  return [(ar * br + ai * bi) / d, (ai * br - ar * bi) / d];
}

/* ψ₀ : gaussienne modulée env·e^(i·p₀·x), carré EXPLICITE (pas de **), bords
   i = 0 et N−1 clippés à 0, normalisation séquentielle Σ(ψre²+ψim²)·dx. */
function paquetLab10(p0) {
  const dx = lab10Dx();
  const re = new Float64Array(LAB10_N);
  const im = new Float64Array(LAB10_N);
  for (let i = 0; i < LAB10_N; i++) {
    const x = i * dx;
    const d = ((x - LAB10_X0) * (x - LAB10_X0)) / (2.0 * LAB10_SIG0 * LAB10_SIG0);
    const env = Math.exp(-d);
    re[i] = env * Math.cos(p0 * x);
    im[i] = env * Math.sin(p0 * x);
  }
  re[0] = 0.0; re[LAB10_N - 1] = 0.0;
  im[0] = 0.0; im[LAB10_N - 1] = 0.0;
  let s = 0.0;
  for (let i = 0; i < LAB10_N; i++) {
    s += (re[i] * re[i] + im[i] * im[i]) * dx;
  }
  const nrm = Math.sqrt(s);
  for (let i = 0; i < LAB10_N; i++) { re[i] /= nrm; im[i] /= nrm; }
  return { re, im };
}

/* potentiel : barrière (+V₀) ou puits (−|V₀|... V₀ porte le signe) sur les
   cases CENTRÉES x = 10, bornes par Math.round — défaut a = 0.6 : [97, 103). */
function potentielLab10() {
  const dx = lab10Dx();
  const a = Math.min(1.5, Math.max(0.2, +etat.labo10.a || 0.6));
  const v0 = Math.min(1.5, Math.max(-1.5, +etat.labo10.v0 || 0.0));
  const i0 = Math.round((LAB10_XC - a / 2.0) / dx);
  const i1 = Math.round((LAB10_XC + a / 2.0) / dx);
  const V = new Float64Array(LAB10_N);
  for (let j = i0; j < i1; j++) V[j] = v0;
  return { V, i0, i1 };
}

/* un pas de Crank-Nicolson : (I + iΔtH/2)ψ⁺ = (I − iΔtH/2)ψ — coefficients
   diag_c = 1 + i·Δt·(2a+V)/2, off_c = −i·Δt·a/2 (a = 1/(2dx²)) ; rhs =
   conj(diag_c)·ψ − off_c·ψ[voisins] (les DEUX côtés reçoivent −off_c) puis
   balayage de Thomas, sous-diagonale de A = off_c (A complexe symétrique). */
function cnPasLab10(re, im, V) {
  const N = LAB10_N;
  const dx = lab10Dx();
  const dt = LAB10_DT;
  const aCoef = 1.0 / (2.0 * dx * dx);
  const offRe = 0.0;
  const offIm = -(dt * aCoef) / 2.0;
  const diagRe = new Float64Array(N);
  const diagIm = new Float64Array(N);
  for (let j = 0; j < N; j++) {
    diagRe[j] = 1.0;
    diagIm[j] = dt * (2.0 * aCoef + V[j]) / 2.0;
  }
  const rhsRe = new Float64Array(N);
  const rhsIm = new Float64Array(N);
  for (let j = 0; j < N; j++) {
    const m1 = cmulLab10(diagRe[j], -diagIm[j], re[j], im[j]);
    rhsRe[j] = m1[0]; rhsIm[j] = m1[1];
  }
  for (let j = 0; j < N - 1; j++) {
    const m2 = cmulLab10(-offRe, -offIm, re[j + 1], im[j + 1]);
    rhsRe[j] += m2[0]; rhsIm[j] += m2[1];
  }
  for (let j = 1; j < N; j++) {
    const m3 = cmulLab10(-offRe, -offIm, re[j - 1], im[j - 1]);
    rhsRe[j] += m3[0]; rhsIm[j] += m3[1];
  }
  const cpRe = new Float64Array(N - 1), cpIm = new Float64Array(N - 1);
  const dpRe = new Float64Array(N), dpIm = new Float64Array(N);
  let c = cdivLab10(offRe, offIm, diagRe[0], diagIm[0]);
  cpRe[0] = c[0]; cpIm[0] = c[1];
  let d0 = cdivLab10(rhsRe[0], rhsIm[0], diagRe[0], diagIm[0]);
  dpRe[0] = d0[0]; dpIm[0] = d0[1];
  for (let k = 1; k < N; k++) {
    const m = cmulLab10(offRe, offIm, cpRe[k - 1], cpIm[k - 1]);
    const denRe = diagRe[k] - m[0], denIm = diagIm[k] - m[1];
    if (k < N - 1) {
      c = cdivLab10(offRe, offIm, denRe, denIm);
      cpRe[k] = c[0]; cpIm[k] = c[1];
    }
    const m2 = cmulLab10(offRe, offIm, dpRe[k - 1], dpIm[k - 1]);
    d0 = cdivLab10(rhsRe[k] - m2[0], rhsIm[k] - m2[1], denRe, denIm);
    dpRe[k] = d0[0]; dpIm[k] = d0[1];
  }
  const solRe = new Float64Array(N), solIm = new Float64Array(N);
  solRe[N - 1] = dpRe[N - 1]; solIm[N - 1] = dpIm[N - 1];
  for (let k = N - 2; k >= 0; k--) {
    const m = cmulLab10(cpRe[k], cpIm[k], solRe[k + 1], solIm[k + 1]);
    solRe[k] = dpRe[k] - m[0]; solIm[k] = dpIm[k] - m[1];
  }
  return { re: solRe, im: solIm };
}

/* métriques (boucles séquentielles — MÊME ordre des deux côtés du pont) */
function normeLab10(re, im) {
  const dx = lab10Dx();
  let s = 0.0;
  for (let i = 0; i < LAB10_N; i++) {
    s += (re[i] * re[i] + im[i] * im[i]) * dx;
  }
  return Math.sqrt(s);
}
function xMoyLab10(re, im) {
  const dx = lab10Dx();
  let s = 0.0;
  for (let i = 0; i < LAB10_N; i++) {
    const w = re[i] * re[i] + im[i] * im[i];
    s += w * (i * dx) * dx;
  }
  return s;
}
function energieLab10(re, im, V) {
  const N = LAB10_N, dx = lab10Dx();
  const aCoef = 1.0 / (2.0 * dx * dx);
  let e = 0.0;
  for (let j = 0; j < N; j++) {
    const hr = (2.0 * aCoef + V[j]) * re[j]
      - aCoef * (j > 0 ? re[j - 1] : 0.0) - aCoef * (j < N - 1 ? re[j + 1] : 0.0);
    const hi = (2.0 * aCoef + V[j]) * im[j]
      - aCoef * (j > 0 ? im[j - 1] : 0.0) - aCoef * (j < N - 1 ? im[j + 1] : 0.0);
    e += (re[j] * hr + im[j] * hi) * dx;
  }
  return e;
}
function masseDroiteLab10(re, im, seuil) {
  const dx = lab10Dx();
  let s = 0.0;
  for (let j = seuil; j < LAB10_N; j++) {
    s += (re[j] * re[j] + im[j] * im[j]) * dx;
  }
  return s;
}

/* transmission analytique : DEUX branches (tunnel sinh / au-dessus sin) ;
   |E − V₀| ≈ 0 → limite 1/(1 + V₀²a²/4) ; E ≤ 0 → 0 */
function tAnalytiqueLab10(E, V0, a) {
  if (E <= 0.0) return 0.0;
  const dd = E - V0;
  if (Math.abs(dd) <= 1e-9) {
    return 1.0 / (1.0 + (V0 * V0) * (a * a) / 4.0);
  }
  if (dd < 0.0) {
    const kap = Math.sqrt(2.0 * -dd);
    const ss = Math.sinh(kap * a);
    return 1.0 / (1.0 + (V0 * V0) * (ss * ss) / (4.0 * E * -dd));
  }
  const kap = Math.sqrt(2.0 * dd);
  const ss = Math.sin(kap * a);
  return 1.0 / (1.0 + (V0 * V0) * (ss * ss) / (4.0 * E * dd));
}

function initLabo10() {
  lab10.v0 = $("r-paquet-v0");
  lab10.a = $("r-paquet-a");
  lab10.p0 = $("r-paquet-p0");
  lab10.vitesse = $("r-paquet-vitesse");
  lab10.reset = $("btn-paquet-reset");
  if (!lab10.v0) return;
  etat.labo10 = Object.assign(
    { v0: 1.0, a: 0.6, p0: 1.0, vitesse: 6 },
    etat.labo10 || {}
  );
  lab10.v0.value = String(etat.labo10.v0);
  lab10.a.value = String(etat.labo10.a);
  lab10.p0.value = String(etat.labo10.p0);
  lab10.vitesse.value = String(etat.labo10.vitesse);
  [lab10.v0, lab10.a, lab10.vitesse].forEach((cEl) => {
    cEl.addEventListener("input", () => {
      etat.labo10.v0 = +lab10.v0.value;
      etat.labo10.a = +lab10.a.value;
      etat.labo10.vitesse = +lab10.vitesse.value;
      sauver();
      if (lab10.actif) lab10.V = potentielLab10();  /* reconstruit en live, propagation continue */
      majLabelsPaquet();
    });
  });
  /* p₀ entre DANS l'état initial du paquet : changer p₀ REPART du paquet */
  lab10.p0.addEventListener("input", () => {
    etat.labo10.p0 = +lab10.p0.value;
    sauver();
    majLabelsPaquet();
    if (lab10.actif) resetPaquetLab10();
  });
  lab10.reset.addEventListener("click", () => {
    if (laboType() !== "paquet") return;
    resetPaquetLab10();
  });
  majLabelsPaquet();
}

function majLabelsPaquet() {
  if (!lab10.v0) return;
  const v0 = +lab10.v0.value, a = +lab10.a.value, p0 = +lab10.p0.value;
  const ec = (p0 * p0) / 2.0;
  const nomV0 = v0 > 0 ? " (barrière)" : v0 < 0 ? " (puits)" : " (aucun)";
  $("v-paquet-v0").textContent = "V₀ = " + v0.toFixed(2) + nomV0;
  $("v-paquet-a").textContent = "a = " + a.toFixed(2);
  $("v-paquet-p0").textContent = "p₀ = " + p0.toFixed(2) + " · E_c = " + ec.toFixed(2);
  $("v-paquet-vitesse").textContent = (+lab10.vitesse.value) + " pas/image";
}

function resetPaquetLab10() {
  const p0 = Math.min(2.0, Math.max(0.6, +etat.labo10.p0 || 1.0));
  const paq = paquetLab10(p0);
  lab10.psiRe = paq.re;
  lab10.psiIm = paq.im;
  lab10.V = potentielLab10();
  lab10.i0 = lab10.V.i0;
  lab10.i1 = lab10.V.i1;
  lab10.pas = 0;
  let mx = 0.0;
  for (let i = 0; i < LAB10_N; i++) {
    const w = lab10.psiRe[i] * lab10.psiRe[i] + lab10.psiIm[i] * lab10.psiIm[i];
    if (w > mx) mx = w;
  }
  lab10.maxInit = mx;   /* échelle du tracé FIXÉE au max initial (pas de rescaling) */
}

function ecranDeblocage10() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
  ctx.fillText("Déblocage avec la leçon 5", w / 2, h / 2 - 8);
  ctx.fillText("« Paquet d'onde en direct » : le paquet gaussien contre la barrière — Crank-Nicolson, effet tunnel",
    w / 2, h / 2 + 16);
  ctx.textAlign = "left";
  el.cLabo.textContent =
    "Le laboratoire « Paquet d'onde en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
}

/* boucle rAF (nouvelle pour ce labo) — auto-terminée si laboType() ≠ "paquet"
   (relancée par le dispatch de dessiner()), chaque image enchaîne « vitesse »
   pas CN puis rend */
function bouclePaquet() {
  raf10 = null;
  if (laboType() !== "paquet" || !estDeverrouillee("l5") || !lab10.psiRe) {
    lab10.actif = false;
    return;
  }
  const vitesse = Math.min(30, Math.max(1, Math.round(+etat.labo10.vitesse || 6)));
  for (let k = 0; k < vitesse; k++) {
    const ap = cnPasLab10(lab10.psiRe, lab10.psiIm, lab10.V.V);
    lab10.psiRe = ap.re;
    lab10.psiIm = ap.im;
  }
  lab10.pas += vitesse;
  renduPaquet();
  raf10 = requestAnimationFrame(bouclePaquet);
}

function dessinerPaquet() {
  if (!lab10.v0) return;
  if (!estDeverrouillee("l5")) {
    if (raf10 !== null) { cancelAnimationFrame(raf10); raf10 = null; }
    lab10.actif = false;
    ecranDeblocage10();
    return;
  }
  if (!lab10.actif) {
    lab10.actif = true;
    resetPaquetLab10();
  }
  if (raf10 === null) raf10 = requestAnimationFrame(bouclePaquet);
}

/* rendu : axe x [0, 20] → [40, 620] px, sol y = 360 ; |ψ|² remplie (cyan
   translucide) à échelle FIXÉE au max initial ; potentiel ocre (barrière,
   au-dessus du sol) ou bleu (puits, sous le sol) ; marqueur ⟨x⟩ tireté. */
function renduPaquet() {
  const w = el.canvas.width, h = el.canvas.height;
  const dx = lab10Dx();
  const XP0 = 40, XP1 = 620, SOL = 360, HMAX = 300;
  const px = (x) => XP0 + (x / LAB10_L) * (XP1 - XP0);
  const denom = lab10.maxInit > 1e-300 ? lab10.maxInit : 1.0;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  /* potentiel */
  const v0 = lab10.V.V[lab10.i0] || 0.0;
  if (v0 !== 0.0) {
    const hpot = Math.abs(v0) / 1.5 * 100;
    ctx.fillStyle = v0 > 0 ? "rgba(201,165,58,0.45)" : "rgba(111,183,255,0.35)";
    if (v0 > 0) {
      ctx.fillRect(px(lab10.i0 * dx), SOL - hpot, px(lab10.i1 * dx) - px(lab10.i0 * dx), hpot);
    } else {
      ctx.fillRect(px(lab10.i0 * dx), SOL, px(lab10.i1 * dx) - px(lab10.i0 * dx), hpot);
    }
  }
  /* sol */
  ctx.strokeStyle = "#39414f"; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(XP0, SOL + 0.5); ctx.lineTo(XP1, SOL + 0.5); ctx.stroke();
  /* |ψ|² : remplissage fermé jusqu'au sol + trait de courbe */
  ctx.beginPath();
  ctx.moveTo(px(0), SOL);
  for (let i = 0; i < LAB10_N; i++) {
    const ww = lab10.psiRe[i] * lab10.psiRe[i] + lab10.psiIm[i] * lab10.psiIm[i];
    ctx.lineTo(px(i * dx), SOL - (ww / denom) * HMAX);
  }
  ctx.lineTo(px((LAB10_N - 1) * dx), SOL);
  ctx.closePath();
  ctx.fillStyle = "rgba(111,183,255,0.28)";
  ctx.fill();
  ctx.beginPath();
  for (let i = 0; i < LAB10_N; i++) {
    const ww = lab10.psiRe[i] * lab10.psiRe[i] + lab10.psiIm[i] * lab10.psiIm[i];
    const y = SOL - (ww / denom) * HMAX;
    if (i === 0) ctx.moveTo(px(i * dx), y); else ctx.lineTo(px(i * dx), y);
  }
  ctx.strokeStyle = "rgba(111,183,255,0.9)"; ctx.lineWidth = 1.5; ctx.stroke();
  /* marqueur ⟨x⟩ (tireté) */
  const xm = xMoyLab10(lab10.psiRe, lab10.psiIm);
  if (xm >= 0.0 && xm <= LAB10_L) {
    ctx.setLineDash([4, 4]);
    ctx.strokeStyle = "#ffa552"; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(px(xm), 30); ctx.lineTo(px(xm), SOL); ctx.stroke();
    ctx.setLineDash([]);
  }
  /* murs de la boîte */
  ctx.strokeStyle = "#5f6b7d"; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(XP0, 30); ctx.lineTo(XP0, SOL); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(XP1, 30); ctx.lineTo(XP1, SOL); ctx.stroke();
  /* console pédagogique */
  const nrm = normeLab10(lab10.psiRe, lab10.psiIm);
  const en = energieLab10(lab10.psiRe, lab10.psiIm, lab10.V.V);
  const tMes = masseDroiteLab10(lab10.psiRe, lab10.psiIm, lab10.i1);
  const p0 = Math.min(2.0, Math.max(0.6, +etat.labo10.p0 || 1.0));
  const ec = (p0 * p0) / 2.0;
  const v0c = Math.min(1.5, Math.max(-1.5, +etat.labo10.v0 || 0.0));
  const ac = Math.min(1.5, Math.max(0.2, +etat.labo10.a || 0.6));
  const tan = tAnalytiqueLab10(ec, v0c, ac);
  const regime = Math.abs(ec - v0c) <= 1e-9
    ? "frontière (E = V₀)"
    : ec < v0c ? "tunnel (E < V₀)" : "au-dessus (E > V₀)";
  el.cLabo.textContent =
    "paquet d'onde · N = " + LAB10_N + " (L = " + LAB10_L + ", dx = " + dx +
    ", dt = " + LAB10_DT + ") · Crank-Nicolson + Thomas en complexes manuels\n" +
    "pas = " + lab10.pas + " (t = " + (lab10.pas * LAB10_DT).toFixed(3) + ")" +
    "   norme = " + nrm.toFixed(10) +
    "   ⟨x⟩ = " + xm.toFixed(4) +
    "   E = ⟨Ĥ⟩ = " + en.toFixed(6) + "\n" +
    "T mesuré = " + tMes.toExponential(3) +
    "   T analytique(E_c = " + ec.toFixed(2) + ") = " + tan.toFixed(6) +
    "   régime : " + regime + "\n" +
    "V₀ = " + v0c.toFixed(2) + (v0c > 0 ? " (barrière ocre)" : v0c < 0 ? " (puits bleu)" : " (aucun potentiel)") +
    " · a = " + ac.toFixed(2) + " (cases [" + lab10.i0 + ", " + lab10.i1 + "))" +
    " · p₀ = " + p0.toFixed(2) +
    " · vitesse = " + Math.round(+etat.labo10.vitesse || 6) + " pas/image\n" +
    "V₀ négatif = puits (bleu), positif = barrière (ocre) · changer p₀ repart du paquet · échelle fixée au max initial";
}


/* ============================================================
   Laboratoire 11 — « Circuit quantique en direct » (Ch. 11)
   Éditeur à 2 fils : portes X/Z/H/S/Y par fil, CNOT 0→1 / 1→0,
   « Retirer la dernière porte », « Vider le circuit », 4 préréglages.
   PAS de boucle rAF : redessin ÉVÉNEMENTIEL (clic → dessiner()).
   L'histogramme affiche les PROBABILITÉS de Born (déterministes,
   échelle fixée [0, 1.05]), JAMAIS un tirage — aucune graine.
   Noyau en complexes MANUELS re/im (cmul), s = Math.sqrt(0.5) :
   le miroir Python du pont (tools/pont_labo11.py) est BIT-EXACT
   (aucune fonction transcendante dans le noyau : sqrt seulement).
   ============================================================ */

const lab11 = { pret: false };
const LAB11_MAX = 12;            /* limite de portes par circuit */
const LAB11_PRESETS = {
  bell: ["H:0", "C:0>1"],        /* Φ⁺ */
  psi: ["X:1", "H:0", "C:0>1"],  /* Ψ⁺ */
  unif: ["H:0", "H:1"],          /* superposition uniforme */
  prod: ["H:0", "X:1"],          /* produit séparable */
};

/* portes 2×2 aplaties [g00re, g00im, g01re, g01im, g10re, g10im, g11re, g11im] */
const LAB11_S = Math.sqrt(0.5);  /* 0.7071067811865476 — sqrt exactement arrondi ; JAMAIS 1/Math.sqrt(2) = 0.7071067811865475 */
const LAB11_PORTES = {
  "X": [0, 0, 1, 0, 1, 0, 0, 0],
  "Z": [1, 0, 0, 0, 0, 0, -1, 0],
  "H": [LAB11_S, 0, LAB11_S, 0, LAB11_S, 0, -LAB11_S, 0],
  "Y": [0, 0, 0, -1, 0, 1, 0, 0],
  "S": [1, 0, 0, 0, 0, 0, 0, 1],
  "Sd": [1, 0, 0, 0, 0, 0, 0, -1],  /* adjointe de S : interne, jamais posée */
};

/* multiplication complexe MANUELLE — identique au miroir Python du pont */
function cmul11(ar, ai, br, bi) {
  return [ar * br - ai * bi, ar * bi + ai * br];
}

/* applique la porte g sur le fil q (q = 0 = bit fort) : PAIRES (i, i|masque),
   masque = 1 << (1 − q) ; ordre figé t0+t1 / t2+t3 (identique au miroir) */
function porteLab11(re, im, g, q) {
  const masque = 1 << (1 - q);
  for (let i = 0; i < 4; i++) {
    const j = i | masque;
    if (j === i) continue;
    const t0 = cmul11(g[0], g[1], re[i], im[i]);
    const t1 = cmul11(g[2], g[3], re[j], im[j]);
    const t2 = cmul11(g[4], g[5], re[i], im[i]);
    const t3 = cmul11(g[6], g[7], re[j], im[j]);
    re[i] = t0[0] + t1[0]; im[i] = t0[1] + t1[1];
    re[j] = t2[0] + t3[0]; im[j] = t2[1] + t3[1];
  }
}

/* CNOT : permutation exacte d'indices (zéro arithmétique flottante) :
   (c, t) = (0, 1) → échange 2 ↔ 3 ; (c, t) = (1, 0) → échange 1 ↔ 3 */
function cnotLab11(re, im, c, t) {
  let i, j;
  if (c === 0 && t === 1) { i = 2; j = 3; } else { i = 1; j = 3; }
  const tr = re[i]; re[i] = re[j]; re[j] = tr;
  const ti = im[i]; im[i] = im[j]; im[j] = ti;
}

/* le noyau : |00⟩ puis chaque op dans l'ORDRE ; probs = re² + im² (règle de
   Born), norme = sqrt(p0+p1+p2+p3) (ordre figé), marginales (p0+p1, p0+p2),
   concurrence = 2·sqrt(dr² + di²) avec (dr, di) = cmul(c0,c3) − cmul(c1,c2),
   ecart_bell = max_k sqrt((re[k]−φ[k])² + im[k]²) avec φ = (s, 0, 0, s) */
function calculeLab11(circuit) {
  const re = [1.0, 0.0, 0.0, 0.0];
  const im = [0.0, 0.0, 0.0, 0.0];
  for (let k = 0; k < circuit.length; k++) {
    const op = circuit[k];
    if (op.charAt(0) === "C") {
      cnotLab11(re, im, +op.charAt(2), +op.charAt(4));
    } else {
      porteLab11(re, im, LAB11_PORTES[op.charAt(0)], +op.charAt(2));
    }
  }
  const p = [
    re[0] * re[0] + im[0] * im[0],
    re[1] * re[1] + im[1] * im[1],
    re[2] * re[2] + im[2] * im[2],
    re[3] * re[3] + im[3] * im[3],
  ];
  const norme = Math.sqrt(p[0] + p[1] + p[2] + p[3]);
  const marg = [p[0] + p[1], p[0] + p[2]];
  const c03 = cmul11(re[0], im[0], re[3], im[3]);
  const c12 = cmul11(re[1], im[1], re[2], im[2]);
  const dr = c03[0] - c12[0], di = c03[1] - c12[1];
  const conc = 2 * Math.sqrt(dr * dr + di * di);
  const phi = [LAB11_S, 0.0, 0.0, LAB11_S];
  let ecart = 0.0;
  for (let k = 0; k < 4; k++) {
    const d = Math.sqrt((re[k] - phi[k]) * (re[k] - phi[k]) + im[k] * im[k]);
    if (d > ecart) ecart = d;
  }
  return { re, im, p, norme, marg, conc, ecart, nb: circuit.length };
}

function initLabo11() {
  if (!$("inspecteur-11")) return;
  const valide = (op) => /^(X|Z|H|S|Y):[01]$/.test(op) || /^C:[01]>[01]$/.test(op);
  let circuit = (etat.labo11 && Array.isArray(etat.labo11.circuit))
    ? etat.labo11.circuit.filter((op) => typeof op === "string" && valide(op))
    : [];
  if (circuit.length > LAB11_MAX) circuit = circuit.slice(0, LAB11_MAX);
  etat.labo11 = { circuit };
  sauver();
  Array.from(document.querySelectorAll("#inspecteur-11 [data-op]")).forEach((b) => {
    b.addEventListener("click", () => {
      if (laboType() !== "circuit") return;
      ajouteOpLab11(b.getAttribute("data-op"));
    });
  });
  Array.from(document.querySelectorAll("#inspecteur-11 [data-preset]")).forEach((b) => {
    b.addEventListener("click", () => {
      if (laboType() !== "circuit") return;
      const pre = LAB11_PRESETS[b.getAttribute("data-preset")];
      if (!pre) return;
      etat.labo11.circuit = pre.slice();
      sauver();
      dessiner();
    });
  });
  $("btn-lab11-pop").addEventListener("click", () => {
    if (laboType() !== "circuit") return;
    etat.labo11.circuit.pop();
    sauver();
    dessiner();
  });
  $("btn-lab11-clear").addEventListener("click", () => {
    if (laboType() !== "circuit") return;
    etat.labo11.circuit = [];
    sauver();
    dessiner();
  });
  lab11.pret = true;
}

function ajouteOpLab11(op) {
  if (etat.labo11.circuit.length >= LAB11_MAX) {
    el.cLabo.textContent =
      "circuit plein (" + LAB11_MAX + " portes max) — « Retirer la dernière porte » ou « Vider le circuit » avant d'ajouter.";
    return;
  }
  etat.labo11.circuit.push(op);
  sauver();
  dessiner();
}

function ecranDeblocage11() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
  ctx.fillText("Déblocage avec la leçon 5", w / 2, h / 2 - 8);
  ctx.fillText("« Circuit quantique en direct » : pose des portes sur les fils — l'histogramme affiche les probabilités de mesure",
    w / 2, h / 2 + 16);
  ctx.textAlign = "left";
  el.cLabo.textContent =
    "Le laboratoire « Circuit quantique en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
}

function dessinerLab11() {
  if (!lab11.pret) return;
  if (!estDeverrouillee("l5")) { ecranDeblocage11(); return; }
  renduLab11();
}

/* rendu : 2 fils (q0 en haut y = 84, q1 en bas y = 148), boîtes 34×30 posées
   à x = 96 + k·44 (l'axe horizontal = le temps), CNOT ● + ⊕ + ligne
   verticale, numéro de pas sous chaque porte ; PUIS histogramme des quatre
   probabilités (barres 96 px, échelle FIXÉE [0, 1.05], repères 0.25..1.0) —
   déterministe : les probabilités de Born, pas des échantillons. */
function renduLab11() {
  const w = el.canvas.width, h = el.canvas.height;
  const circuit = etat.labo11.circuit;
  const d = calculeLab11(circuit);
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);

  /* --- les deux fils --- */
  const Y0 = 84, Y1 = 148, X0 = 88, X1 = 612;
  ctx.font = "12px sans-serif"; ctx.textAlign = "left";
  ctx.strokeStyle = "#39414f"; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(X0, Y0 + 0.5); ctx.lineTo(X1, Y0 + 0.5); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(X0, Y1 + 0.5); ctx.lineTo(X1, Y1 + 0.5); ctx.stroke();
  ctx.fillStyle = "#8fa3bf";
  ctx.fillText("|0⟩ q0", 12, Y0 + 4);
  ctx.fillText("|1⟩ q1", 12, Y1 + 4);

  /* --- les portes posées sur les fils (x = 96 + k·44) --- */
  for (let k = 0; k < circuit.length; k++) {
    const op = circuit[k];
    const gx = 96 + k * 44;
    if (op.charAt(0) === "C") {
      const c = +op.charAt(2), t = +op.charAt(4);
      const yc = (c === 0) ? Y0 : Y1;
      const yt = (t === 0) ? Y0 : Y1;
      const cx = gx + 17;
      ctx.strokeStyle = "#5f6b7d"; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(cx, yc); ctx.lineTo(cx, yt); ctx.stroke();
      ctx.fillStyle = "#ffa552";
      ctx.beginPath(); ctx.arc(cx, yc, 6, 0, Math.PI * 2); ctx.fill();  /* ● contrôle */
      ctx.strokeStyle = "#ffa552"; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(cx, yt, 9, 0, Math.PI * 2); ctx.stroke(); /* ⊕ cible */
      ctx.beginPath();
      ctx.moveTo(cx - 9, yt); ctx.lineTo(cx + 9, yt);
      ctx.moveTo(cx, yt - 9); ctx.lineTo(cx, yt + 9);
      ctx.stroke();
      ctx.fillStyle = "#5f6b7d"; ctx.font = "10px sans-serif"; ctx.textAlign = "center";
      ctx.fillText(String(k + 1), cx, Math.max(Y0, Y1) + 27);
      ctx.font = "12px sans-serif"; ctx.textAlign = "left";
    } else {
      const y = (+op.charAt(2) === 0) ? Y0 : Y1;
      ctx.fillStyle = "rgba(143,208,255,0.16)";
      ctx.strokeStyle = "#8fd0ff"; ctx.lineWidth = 1.5;
      ctx.fillRect(gx, y - 15, 34, 30);
      ctx.strokeRect(gx + 0.5, y - 14.5, 34, 30);
      ctx.fillStyle = "#cfe6ff"; ctx.font = "14px sans-serif"; ctx.textAlign = "center";
      ctx.fillText(op.charAt(0), gx + 17, y + 5);
      ctx.fillStyle = "#5f6b7d"; ctx.font = "10px sans-serif";
      ctx.fillText(String(k + 1), gx + 17, y + 27);
      ctx.font = "12px sans-serif"; ctx.textAlign = "left";
    }
  }

  /* --- histogramme des probabilités (échelle fixée [0, 1.05]) --- */
  const BASE = 396, HMAX = 150, BW = 96;
  ctx.fillStyle = "#5f6b7d"; ctx.font = "12px sans-serif"; ctx.textAlign = "left";
  ctx.fillText("Histogramme des probabilités de mesure — règle de Born, échelle fixée [0, 1.05] (déterministe : ce ne sont PAS des tirages)", 16, 228);
  ctx.strokeStyle = "#2a3140"; ctx.lineWidth = 1;
  ctx.setLineDash([3, 3]);
  const fracs = [0.25, 0.5, 0.75, 1.0];
  for (let f = 0; f < fracs.length; f++) {
    const y = BASE - (fracs[f] / 1.05) * HMAX;
    ctx.beginPath(); ctx.moveTo(88, y + 0.5); ctx.lineTo(612, y + 0.5); ctx.stroke();
    ctx.fillStyle = "#4d5867"; ctx.textAlign = "right";
    ctx.fillText(fracs[f].toFixed(2), 84, y + 4);
    ctx.textAlign = "left";
  }
  ctx.setLineDash([]);
  ctx.strokeStyle = "#39414f"; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(88, BASE + 0.5); ctx.lineTo(612, BASE + 0.5); ctx.stroke();
  const noms = ["|00⟩", "|01⟩", "|10⟩", "|11⟩"];
  for (let i = 0; i < 4; i++) {
    const bx = 96 + i * 136;
    const hp = (d.p[i] / 1.05) * HMAX;
    ctx.fillStyle = "rgba(111,183,255,0.5)";
    ctx.fillRect(bx, BASE - hp, BW, hp);
    ctx.strokeStyle = "rgba(111,183,255,0.95)"; ctx.lineWidth = 1;
    ctx.strokeRect(bx + 0.5, BASE - hp + 0.5, BW - 1, Math.max(0, hp - 1));
    ctx.fillStyle = "#cfe6ff"; ctx.font = "11px sans-serif"; ctx.textAlign = "center";
    ctx.fillText(d.p[i].toFixed(4), bx + BW / 2, BASE - hp - 6);
    ctx.fillStyle = "#8fa3bf"; ctx.font = "12px sans-serif";
    ctx.fillText(noms[i], bx + BW / 2, BASE + 16);
    ctx.textAlign = "left";
  }

  /* --- console pédagogique --- */
  const verdict = d.conc > 1e-12 ? "INTRIQUÉ(e)" : "séparable";
  const ecartTxt = d.ecart <= LAB11_S + 1e-9
    ? "écart à Φ⁺ = " + d.ecart.toFixed(6)
    : "écart à Φ⁺ > s";
  el.cLabo.textContent =
    "circuit = [" + circuit.map((o) => '"' + o + '"').join(", ") + "] (" + d.nb +
    (d.nb === 1 ? " porte" : " portes") + ")\n" +
    "état : re = (" + d.re.map((v) => v.toFixed(6)).join(", ") + ")" +
    "  im = (" + d.im.map((v) => v.toFixed(6)).join(", ") + ")\n" +
    "norme = " + d.norme.toFixed(10) +
    "   marginales : P(q0=0) = " + d.marg[0].toFixed(10) +
    ", P(q1=0) = " + d.marg[1].toFixed(10) + "\n" +
    "concurrence = " + d.conc.toFixed(10) + " → " + verdict +
    "   " + ecartTxt + "\n" +
    "l'histogramme affiche les PROBABILITÉS de mesure (re² + im²), jamais un tirage : " +
    "S et Z ne changent PAS les barres (phase invisible), c'est la concurrence > 0 qui trahit l'intrication";
}


/* ============================================================
   Laboratoire 12 — « Monte Carlo en direct » (Ch. 12)
   PREMIER labo STOCHASTIQUE : le hasard est SEMÉ et REPRODUCTIBLE.
   PRNG maison mulberry32 (bryc canonique : arithmétique entière 32 bits
   Math.imul / >>> 0) — graine 42 (Ising) / graine 43 (Intégration),
   re-seedées au « Repartir » : le miroir Python du pont
   (tools/pont_labo12.py) est BIT-EXACT (aucune transcendante hors
   Math.exp des facteurs, Math.log/Math.sqrt de T_c — exactement arrondis).
   DEUX modes togglables persistés (etat.labo12.mode) :
     - « Ising » animé rAF : réseau 64 rangées × 48 colonnes = 3 072 spins
       (Int8Array ±1), départ FROID, bords périodiques, scan row-major,
       ΔE = 2·s·Σvoisins RECALCULÉ FRAIS à chaque site, UN tirage
       SYSTÉMATIQUE par site par balayage (contrat DISTINCT du noyau
       leçon, qui ne tire que si ΔE > 0 — documenté aux deux endroits) ;
       facteurs de Boltzmann PRÉCALCULÉS par T (2 Math.exp par changement
       de T, JAMAIS par site) ; trace |m| (tampon 480 balayages) ;
       verdict T < T_c → ferromagnétique / paramagnétique.
     - « Intégration » ÉVÉNEMENTIEL (aucun rAF) : π par rejet sur
       [−1, 1)², chunks de 1 000 / 10 000 points, CAP 200 000
       (chunk PARTIEL au cap, no-op ensuite), π̂ = 4·dedans/n,
       bande ±3σ = σ_th = √(π(4−π)/n).
   ============================================================ */

let raf12 = null;
const lab12 = { pret: false, actif: false, grillePrete: false,
  grille: null, rngIsing: null, facteurs: null, trace: [], balayages: 0,
  rngInteg: null, n: 0, dedans: 0, points: [] };
const LAB12_RANGEES = 64;        /* rangées du noyau (i = 0..63) — peintes en x */
const LAB12_COLONNES = 48;       /* colonnes du noyau (j = 0..47) — peintes en y */
const LAB12_N = 3072;
const LAB12_CAP = 200000;
const LAB12_TRACE_MAX = 480;
const LAB12_POINTS_MAX = 4000;
const LAB12_PLUS = "rgba(143,208,255,0.92)";   /* spin +1 : carré clair (accent) */
const LAB12_MOINS = "#10141c";                  /* spin −1 : carré sombre (fond) */

/* === NOYAU LABO 12 — debut (extrait verbatim par tools/pont_labo12.py) === */

/* mulberry32 (bryc canonique) — la graine devient UNE fonction de tirage ;
   corollaire du pont : chaque u consommé avance la suite de façon
   reproductible (même graine → même physique, bit pour bit). */
function mulberry32(a) {
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    var t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

function tcLab12() {
  return 2 / Math.log(1 + Math.sqrt(2));
}

/* deux appels d'exponentielle PAR CHANGEMENT de T (précalcul), jamais par site */
function fabriqueFacteursLab12(T) {
  return { 4: Math.exp(-4.0 / T), 8: Math.exp(-8.0 / T) };
}

/* UN balayage row-major COMPLET : ΔE = 2·s·som RECALCULÉ FRAIS à chaque
   site sur la grille courante (les flips précédents du balayage comptent),
   UN tirage SYSTÉMATIQUE par site (u est consommé AVANT le test, même si
   ΔE ≤ 0) ; flip si dE ≤ 0 ou u < facteur[dE]. */
function pasIsingLab12(grille, facteurs, rng) {
  const R = 64, C = 48;
  for (let i = 0; i < R; i++) {
    const im = i > 0 ? i - 1 : R - 1;
    const ip = i < R - 1 ? i + 1 : 0;
    const row = i * C;
    const rowUp = im * C;
    const rowDn = ip * C;
    for (let j = 0; j < C; j++) {
      const jm = j > 0 ? j - 1 : C - 1;
      const jp = j < C - 1 ? j + 1 : 0;
      const s = grille[row + j];
      const som = grille[rowUp + j] + grille[rowDn + j] + grille[row + jm] + grille[row + jp];
      const dE = 2 * s * som;
      const u = rng();
      if (dE <= 0 || u < facteurs[dE]) grille[row + j] = -s;
    }
  }
}

function magnetisationLab12(grille) {
  let s = 0;
  for (let k = 0; k < grille.length; k++) s += grille[k];
  return Math.abs(s) / 3072.0;
}

/* E/spin = −(Σ s·Σvoisins) / (2·3072) — tout +1 (froid) : −2.0 exact */
function energieSpinLab12(grille) {
  let som = 0;
  for (let i = 0; i < 64; i++) {
    const im = i > 0 ? i - 1 : 63;
    const ip = i < 63 ? i + 1 : 0;
    const row = i * 48;
    const rowUp = im * 48;
    const rowDn = ip * 48;
    for (let j = 0; j < 48; j++) {
      const jm = j > 0 ? j - 1 : 47;
      const jp = j < 47 ? j + 1 : 0;
      som += grille[row + j] * (grille[rowUp + j] + grille[rowDn + j] + grille[row + jm] + grille[row + jp]);
    }
  }
  return -som / (2.0 * 3072.0);
}

/* m points tirés d'UN flux (x puis y), dedans si x² + y² ≤ 1 ;
   rend SEULEMENT le compte (l'app garde les points pour le rendu avec la
   MÊME formule — aucun double tirage) */
function chunkIntegraleLab12(rng, m) {
  let dedans = 0;
  for (let q = 0; q < m; q++) {
    const x = rng() * 2.0 - 1.0;
    const y = rng() * 2.0 - 1.0;
    if (x * x + y * y <= 1.0) dedans++;
  }
  return dedans;
}

/* === NOYAU LABO 12 — fin === */

function initLabo12() {
  if (!$("inspecteur-12")) return;
  etat.labo12 = Object.assign(
    { mode: "ising", T: 2.0, vitesse: 6 },
    etat.labo12 || {}
  );
  if (etat.labo12.mode !== "ising" && etat.labo12.mode !== "integ") etat.labo12.mode = "ising";
  /* T remis sur la grille du curseur : T = k/20, k ∈ [10, 100] (91 valeurs) */
  const k12 = Math.min(100, Math.max(10, Math.round((+etat.labo12.T || 2.0) * 20.0)));
  etat.labo12.T = k12 / 20.0;
  etat.labo12.vitesse = Math.min(30, Math.max(1, Math.round(+etat.labo12.vitesse || 6)));
  lab12.t = $("lab12-t");
  lab12.vitesse = $("lab12-vitesse");
  if (lab12.t) lab12.t.value = String(etat.labo12.T);
  if (lab12.vitesse) lab12.vitesse.value = String(etat.labo12.vitesse);
  lab12.facteurs = fabriqueFacteursLab12(etat.labo12.T);
  Array.from(document.querySelectorAll("#inspecteur-12 [data-mode]")).forEach((b) => {
    b.addEventListener("click", () => {
      if (laboType() !== "montecarlo") return;
      const m = b.getAttribute("data-mode");
      if (m !== "ising" && m !== "integ") return;
      if (etat.labo12.mode === m) return;
      etat.labo12.mode = m;
      sauver();
      majBoutonsMode12();
      dessiner();
    });
  });
  if (lab12.t) lab12.t.addEventListener("input", () => {
    const k = Math.round((+lab12.t.value) * 20.0);
    etat.labo12.T = Math.min(100, Math.max(10, k)) / 20.0;
    lab12.facteurs = fabriqueFacteursLab12(etat.labo12.T);   /* 2 Math.exp par changement de T */
    sauver();
    majLabelsLab12();
  });
  if (lab12.vitesse) lab12.vitesse.addEventListener("input", () => {
    etat.labo12.vitesse = Math.min(30, Math.max(1, Math.round(+lab12.vitesse.value)));
    sauver();
    majLabelsLab12();
  });
  $("btn-lab12-plus1k").addEventListener("click", () => {
    if (laboType() !== "montecarlo") return;
    chunkInteg12(1000);
  });
  $("btn-lab12-plus10k").addEventListener("click", () => {
    if (laboType() !== "montecarlo") return;
    chunkInteg12(10000);
  });
  $("btn-lab12-repartir").addEventListener("click", () => {
    if (laboType() !== "montecarlo") return;
    if (etat.labo12.mode === "ising") resetIsingLab12();
    else {
      lab12.rngInteg = mulberry32(43);   /* re-seed : même physique exactement */
      lab12.n = 0;
      lab12.dedans = 0;
      lab12.points = [];
    }
    dessiner();
  });
  majBoutonsMode12();
  majLabelsLab12();
  lab12.pret = true;
}

function majBoutonsMode12() {
  Array.from(document.querySelectorAll("#inspecteur-12 [data-mode]")).forEach((b) => {
    b.classList.toggle("lab12-mode-actif", b.getAttribute("data-mode") === etat.labo12.mode);
  });
}

function majLabelsLab12() {
  const tc = tcLab12();
  const t = +etat.labo12.T || 2.0;
  if ($("v-lab12-t")) $("v-lab12-t").textContent = "T = " + t.toFixed(2) + (t < tc ? " (ferro)" : " (para)");
  if ($("v-lab12-vitesse")) $("v-lab12-vitesse").textContent = Math.round(+etat.labo12.vitesse || 6) + " balayages/image";
}

function resetIsingLab12() {
  lab12.grille = new Int8Array(LAB12_N);
  lab12.grille.fill(1);                 /* départ FROID : tout +1 */
  lab12.rngIsing = mulberry32(42);      /* graine FIGÉE 42 (Ising) */
  lab12.facteurs = fabriqueFacteursLab12(etat.labo12.T);
  lab12.trace = [];
  lab12.balayages = 0;
  lab12.grillePrete = true;
}

/* un clic = UN chunk : même tirage que chunkIntegraleLab12 (les points sont
   gardés pour le rendu), chunk PARTIEL au cap, no-op ensuite */
function chunkInteg12(m) {
  if (lab12.n >= LAB12_CAP) {
    renduInteg12();
    return;
  }
  const c = Math.min(m, LAB12_CAP - lab12.n);
  for (let q = 0; q < c; q++) {
    const x = lab12.rngInteg() * 2.0 - 1.0;
    const y = lab12.rngInteg() * 2.0 - 1.0;
    const dans = (x * x + y * y <= 1.0);
    if (dans) lab12.dedans++;
    lab12.points.push([x, y, dans]);
    if (lab12.points.length > LAB12_POINTS_MAX) lab12.points.shift();
  }
  lab12.n += c;
  renduInteg12();
}

/* boucle rAF (mode Ising seulement) — auto-terminée si on n'est plus dans
   le labo « montecarlo » ou si le mode a basculé (relancée par le dispatch
   de dessiner()), chaque image enchaîne « vitesse » balayages puis rend */
function boucleIsing12() {
  raf12 = null;
  if (laboType() !== "montecarlo" || !estDeverrouillee("l5")
    || etat.labo12.mode !== "ising" || !lab12.grille) {
    lab12.actif = false;
    return;
  }
  const vitesse = Math.min(30, Math.max(1, Math.round(+etat.labo12.vitesse || 6)));
  for (let k = 0; k < vitesse; k++) {
    pasIsingLab12(lab12.grille, lab12.facteurs, lab12.rngIsing);
    lab12.trace.push(magnetisationLab12(lab12.grille));
    if (lab12.trace.length > LAB12_TRACE_MAX) lab12.trace.shift();
    lab12.balayages++;
  }
  renduIsing12();
  raf12 = requestAnimationFrame(boucleIsing12);
}

function ecranDeblocage12() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
  ctx.fillText("Déblocage avec la leçon 5", w / 2, h / 2 - 8);
  ctx.fillText("« Monte Carlo en direct » : réseau d'Ising animé et intégration de π par rejet — hasard SEMÉ et reproductible",
    w / 2, h / 2 + 16);
  ctx.textAlign = "left";
  el.cLabo.textContent =
    "Le laboratoire « Monte Carlo en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
}

function dessinerLab12() {
  if (!lab12.pret) return;
  if (!estDeverrouillee("l5")) {
    if (raf12 !== null) { cancelAnimationFrame(raf12); raf12 = null; }
    lab12.actif = false;
    ecranDeblocage12();
    return;
  }
  if (etat.labo12.mode === "integ") {
    if (raf12 !== null) { cancelAnimationFrame(raf12); raf12 = null; }
    lab12.actif = false;             /* l'animation Ising se SUSPEND */
    renduInteg12();
    return;
  }
  if (!lab12.grillePrete) resetIsingLab12();
  if (!lab12.actif) {
    lab12.actif = true;
    if (raf12 === null) raf12 = requestAnimationFrame(boucleIsing12);
  }
}

/* rendu Ising : grille 64×48 à cellule 6 px = 384×288 px à (128, 12)
   (la rangée i du noyau est peinte en x, la colonne j en y) ; à droite
   (x = 528..632) : T, T_c, |m|, E/spin, verdict ; bande du bas
   (y = 316..414) : trace |m| (tampon 480, échelle [0, 1], repères
   0.25/0.5/0.75/1.0) + repère T_c vertical à sa position sur l'échelle
   du curseur T ∈ [0.5, 5.0]. */
function renduIsing12() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  const GX = 128, GY = 12, CELL = 6;
  ctx.fillStyle = LAB12_PLUS;
  for (let k = 0; k < LAB12_N; k++) {
    if (lab12.grille[k] === 1) ctx.fillRect(GX + ((k / 48) | 0) * CELL, GY + (k % 48) * CELL, CELL, CELL);
  }
  ctx.fillStyle = LAB12_MOINS;
  for (let k = 0; k < LAB12_N; k++) {
    if (lab12.grille[k] === -1) ctx.fillRect(GX + ((k / 48) | 0) * CELL, GY + (k % 48) * CELL, CELL, CELL);
  }
  ctx.strokeStyle = "#2a3140"; ctx.lineWidth = 1;
  ctx.strokeRect(GX + 0.5, GY + 0.5, 384, 288);

  /* --- colonne de droite : T, T_c, |m|, E/spin, verdict --- */
  const tc = tcLab12();
  const t = +etat.labo12.T || 2.0;
  const m = magnetisationLab12(lab12.grille);
  const es = energieSpinLab12(lab12.grille);
  const ferro = t < tc;
  ctx.textAlign = "left"; ctx.font = "13px sans-serif";
  ctx.fillStyle = "#cfe6ff"; ctx.fillText("T = " + t.toFixed(2), 528, 36);
  ctx.fillStyle = "#8fa3bf"; ctx.font = "12px sans-serif";
  ctx.fillText("T_c = " + tc.toFixed(6), 528, 58);
  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("|m| = " + m.toFixed(6), 528, 80);
  ctx.fillText("E/spin = " + es.toFixed(6), 528, 102);
  ctx.fillStyle = ferro ? "#8fd0ff" : "#ffa552";
  ctx.fillText(ferro ? "ferromagnétique" : "paramagnétique", 528, 130);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "11px sans-serif";
  ctx.fillText("T < T_c → ferro", 528, 150);

  /* --- bande du bas : trace |m| + repère T_c --- */
  const BX0 = 128, BX1 = 512, BY0 = 316, BY1 = 414;
  const yM = (val) => (BY1 - 2) - val * 94;
  ctx.fillStyle = "#5f6b7d"; ctx.font = "12px sans-serif";
  ctx.fillText("trace |m| — 480 derniers balayages", BX0, 310);
  ctx.strokeStyle = "#2a3140"; ctx.lineWidth = 1;
  ctx.setLineDash([3, 3]);
  [0.25, 0.5, 0.75, 1.0].forEach((f) => {
    const y = yM(f);
    ctx.beginPath(); ctx.moveTo(BX0, y + 0.5); ctx.lineTo(BX1, y + 0.5); ctx.stroke();
    ctx.fillStyle = "#4d5867"; ctx.font = "10px sans-serif"; ctx.textAlign = "right";
    ctx.fillText(f.toFixed(2), BX0 - 4, y + 3);
    ctx.textAlign = "left"; ctx.font = "12px sans-serif";
  });
  ctx.setLineDash([]);
  ctx.strokeStyle = "#39414f"; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(BX0, (BY1 - 2) + 0.5); ctx.lineTo(BX1, (BY1 - 2) + 0.5); ctx.stroke();
  /* repère T_c : position de T_c sur l'échelle du curseur T ∈ [0.5, 5.0] */
  const xTc = BX0 + ((tc - 0.5) / 4.5) * (BX1 - BX0);
  ctx.strokeStyle = "#ffa552"; ctx.lineWidth = 1;
  ctx.setLineDash([5, 4]);
  ctx.beginPath(); ctx.moveTo(xTc, BY0); ctx.lineTo(xTc, BY1); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = "#ffa552"; ctx.font = "11px sans-serif";
  ctx.fillText("T_c", xTc - 6, BY0 + 12);
  /* la trace elle-même */
  const tr = lab12.trace;
  if (tr.length > 1) {
    ctx.strokeStyle = "rgba(111,183,255,0.9)"; ctx.lineWidth = 1.5;
    ctx.beginPath();
    for (let k = 0; k < tr.length; k++) {
      const x = BX0 + (k / (LAB12_TRACE_MAX - 1)) * (BX1 - BX0);
      const y = yM(tr[k]);
      if (k === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();
  }

  /* --- console pédagogique --- */
  const der = tr.length ? tr[tr.length - 1] : m;
  const mx = tr.length ? Math.max.apply(null, tr) : m;
  const mn = tr.length ? Math.min.apply(null, tr) : m;
  el.cLabo.textContent =
    "Ising · réseau 64×48 = 3072 spins (Int8Array, bords périodiques, scan row-major, ΔE frais)\n" +
    "T = " + t.toFixed(2) + (ferro ? " < " : " ≥ ") + "T_c = " + tc.toFixed(10) + " → " +
    (ferro ? "ferromagnétique" : "paramagnétique") +
    " · balayages = " + lab12.balayages +
    " · vitesse = " + Math.round(+etat.labo12.vitesse || 6) + " balayages/image\n" +
    "|m| = " + m.toFixed(6) + "   E/spin = " + es.toFixed(6) +
    "   trace (480 max) : dernier " + der.toFixed(6) +
    " · max " + mx.toFixed(6) + " · min " + mn.toFixed(6) + "\n" +
    "hasard SEMÉ : mulberry32 graine 42 — « Repartir » re-seed et relance EXACTEMENT la même physique\n" +
    "contrat labo : UN tirage par site PAR balayage (systématique, même si ΔE ≤ 0) — le noyau leçon ne tire que si ΔE > 0";
}

/* rendu Intégration : carré [−1, 1)² centré (50, 50)..(350, 350), cercle
   r = 150 px à (200, 200), les 4 000 DERNIERS points en pastilles 2 px
   (dedans : accent, dehors : neutre) ; à droite : n, dedans, π̂, |π̂ − π|,
   σ_th, bande ±3σ ; ÉVÉNEMENTIEL — aucun rAF. */
function renduInteg12() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  const CX = 200, CY = 200, R = 150;
  ctx.strokeStyle = "#39414f"; ctx.lineWidth = 2;
  ctx.strokeRect(50, 50, 300, 300);
  ctx.beginPath(); ctx.arc(CX, CY, R, 0, Math.PI * 2);
  ctx.fillStyle = "rgba(111,183,255,0.10)"; ctx.fill();
  ctx.strokeStyle = "rgba(111,183,255,0.85)"; ctx.lineWidth = 1.5; ctx.stroke();
  ctx.strokeStyle = "#232a36"; ctx.lineWidth = 1;
  ctx.setLineDash([3, 3]);
  ctx.beginPath(); ctx.moveTo(50, CY); ctx.lineTo(350, CY); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(CX, 50); ctx.lineTo(CX, 350); ctx.stroke();
  ctx.setLineDash([]);
  /* pastilles : les 4 000 DERNIERS points tirés */
  for (let k = 0; k < lab12.points.length; k++) {
    const p = lab12.points[k];
    ctx.fillStyle = p[2] ? "#6fb7ff" : "#5f6b7d";
    ctx.fillRect(50 + (p[0] + 1.0) * 150 - 1, 350 - (p[1] + 1.0) * 150 - 1, 2, 2);
  }
  ctx.fillStyle = "#5f6b7d"; ctx.font = "11px sans-serif"; ctx.textAlign = "left";
  ctx.fillText("carré [−1, 1)² · cercle unité r = 150 px", 52, 44);

  /* --- colonne de droite : statistiques --- */
  const n = lab12.n;
  if (n === 0) {
    ctx.fillStyle = "#8fa3bf"; ctx.font = "13px sans-serif";
    ctx.fillText("Clique « +1 000 » ou « +10 000 » :", 380, 90);
    ctx.fillText("chaque clic tire UN chunk de points sur le", 380, 112);
    ctx.fillText("flux mulberry32 graine 43 (cap 200 000).", 380, 134);
    el.cLabo.textContent =
      "Intégration · π par rejet sur [−1, 1)² · points = 0 (cap 200 000)\n" +
      "clique « +1 000 » ou « +10 000 » — chaque clic tire un chunk sur le flux semé (graine 43)\n" +
      "π̂ = 4·dedans/n ; σ_th = √(π(4−π)/n) ; bande ±3σ — l'erreur statistique tombe en 1/√n\n" +
      "hasard SEMÉ : mulberry32 graine 43 — « Repartir » re-seed et relance EXACTEMENT la même physique";
    return;
  }
  const pihat = 4.0 * lab12.dedans / n;
  const ecart = Math.abs(pihat - Math.PI);
  const sth = Math.sqrt(Math.PI * (4.0 - Math.PI) / n);
  const dans = (ecart <= 3.0 * sth);
  ctx.font = "12px sans-serif";
  ctx.fillStyle = "#cfe6ff"; ctx.fillText("points = " + n + " / 200 000", 380, 60);
  ctx.fillText("dedans = " + lab12.dedans, 380, 82);
  ctx.fillStyle = "#8fd0ff";
  ctx.fillText("π̂ = 4·dedans/n = " + pihat.toFixed(6), 380, 104);
  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("|π̂ − π| = " + ecart.toFixed(6), 380, 126);
  ctx.fillText("σ_th = √(π(4−π)/n) = " + sth.toFixed(6), 380, 148);
  ctx.fillText("bande ±3σ :", 380, 170);
  ctx.fillStyle = "#8fa3bf";
  ctx.fillText("[" + (pihat - 3.0 * sth).toFixed(6) + " ; " + (pihat + 3.0 * sth).toFixed(6) + "]", 380, 190);
  if (n >= LAB12_CAP) {
    ctx.fillStyle = "#ffa552";
    ctx.fillText("cap 200 000 atteint — Repartir re-seed", 380, 214);
  }
  ctx.fillStyle = dans ? "#46c07c" : "#ef6b73"; ctx.font = "12px sans-serif";
  ctx.fillText(dans ? "π = 3.141592653589793 dans la bande ✓" : "π HORS de la bande ✗ (3σ ≈ 0.3 %)", 380, 236);

  /* --- console pédagogique --- */
  el.cLabo.textContent =
    "Intégration · π par rejet sur [−1, 1)² · points = " + n + " (cap 200 000) · dedans = " + lab12.dedans + "\n" +
    "π̂ = 4·dedans/n = " + pihat.toFixed(6) + "   |π̂ − π| = " + ecart.toFixed(6) +
    "   σ_th = √(π(4−π)/n) = " + sth.toFixed(6) + "\n" +
    "bande ±3σ = [" + (pihat - 3.0 * sth).toFixed(6) + " ; " + (pihat + 3.0 * sth).toFixed(6) + "]" +
    " → π = 3.141592653589793 " + (dans ? "DANS la bande" : "HORS de la bande (probabilité ≈ 0.3 %)") + "\n" +
    "l'erreur tombe en 1/√n : ×100 points → erreur ÷10 — le hasard est SEMÉ (graine 43, reproductible)";
}


/* ============================================================
   Laboratoire 13 — « Performance en direct » (Ch. 13)
   Le labo de l'OPTIMISATION MESURÉE : trois moteurs pour UNE physique,
   un chrono par image, le mur O(N²) vécu au curseur N.
   Noyau N-corps canonique (le problème N-corps du Ch. 7 remis au
   travail) : lattice carrée k = ceil(√n), espacement 1.0, vitesses
   patterns entiers ×0.02, masses 1.0 + 0.25·(i%4) — AUCUNE graine, tout
   est DÉTERMINISTE ; force adoucie G·m·d/(r²+eps²)^{3/2} avec dt = 0.05,
   G = 0.5, eps² = 2.0, Euler symplectique SYNCHRONE — Math.sqrt
   UNIQUEMENT comme transcendante (le miroir Python du pont
   tools/pont_labo13.py est BIT-EXACT : sqrt exactement arrondi glibc↔V8).
   TROIS moteurs togglables À CHAUD (etat.labo13.moteur) :
     - « Naïf »  : helper paireLab13 PAR PAIRE (n·(n−1) évaluations —
       double comptage), scratch alloué PAR IMAGE ;
     - « Plat »  : arithmétique INLIGNÉE, scratch PRÉALLOUÉ
       (assureScratch13) — même association, BIT-IDENTIQUE au naïf ;
     - « Symétrie » : UNE évaluation par paire unique j > i (n·(n−1)/2 —
       ×2 sur le travail), facteur G·m[j] pour le corps i ET G·m[i] pour
       le corps j (3ᵉ loi de Newton) — BIT-IDENTIQUE aussi.
   La propriété clé (prouvée par le miroir et le pont) : |ΔE| = 0.0
   entre les trois moteurs après 100 pas — l'ordre lexicographique des
   paires conserve l'accumulation par particule : changer de moteur à
   chaud ne fait JAMAIS sauter la physique. Les DIFFÉRENCES de
   performance (ms/image, FPS, ×accél) sont mesurées EN DIRECT à
   performance.now() — JAMAIS ancrées : la structure est le contrat, la
   seconde est l'opinion de la machine (leçon 1 du chapitre).
   ============================================================ */

let raf13 = null;
const lab13 = { pret: false, actif: false, st: null, n: 0,
  msDernier: 0.0, roulement: [], sparkline: [], e: 0.0, baseline: null,
  nCurseur: null };
const LAB13_ROULEMENT = 30;      /* médiane glissante des 30 dernières ms */
const LAB13_SPARK_MAX = 60;      /* sparkline : 60 dernières images */
const LAB13_MS_MAX = 40.0;       /* échelle verticale de la sparkline (ms) */
const LAB13_BUDGET_MS = 16.67;   /* ligne budget (1000/60 = 16.666...) */
const LAB13_ECHELLE = 4.0;       /* 4 px/unité (lattice ±7 à n = 200) */
const RAYONS13 = [2, 2.5, 3, 3.5];   /* rayons px par masse 1.0/1.25/1.5/1.75 */

/* === NOYAU LABO 13 — debut (extrait verbatim par tools/pont_labo13.py) === */

const DT13 = 0.05;
const G13 = 0.5;
const EPS2_13 = 2.0;

/* état initial en LATTICE carrée : k = ceil(√n), espacement 1.0 ;
   AUCUNE fonction trigonométrique — positions en arithmétique pure. */
function etatLab13(n) {
  const k = Math.ceil(Math.sqrt(n));
  const kmoins = (k - 1) * 0.5;
  const x = new Float64Array(n);
  const y = new Float64Array(n);
  const vx = new Float64Array(n);
  const vy = new Float64Array(n);
  const m = new Float64Array(n);
  for (let i = 0; i < n; i++) {
    x[i] = ((i % k) - kmoins) * 1.0;
    y[i] = (Math.floor(i / k) - kmoins) * 1.0;
    vx[i] = 0.02 * ((((i * 7) % 5) - 2));
    vy[i] = 0.02 * ((((i * 11) % 5) - 2));
    m[i] = 1.0 + 0.25 * (i % 4);
  }
  const st = { x: x, y: y, vx: vx, vy: vy, m: m };
  const e0 = energieLab13(st, n);
  return { x: x, y: y, vx: vx, vy: vy, m: m, k: k, e0: e0 };
}

/* le helper NOMMÉ du moteur naïf : force du corps i attiré par le corps j
   (facteur G·m[j] — le partenaire), rend [f·dx, f·dy] */
function paireLab13(x, y, m, i, j) {
  const dx = x[j] - x[i];
  const dy = y[j] - y[i];
  const r2 = dx * dx + dy * dy + EPS2_13;
  const inv3 = 1.0 / (r2 * Math.sqrt(r2));
  const f = G13 * m[j] * inv3;
  return [f * dx, f * dy];
}

/* Euler symplectique SYNCHRONE : toutes les accélérations depuis les
   positions courantes, PUIS v += a·dt, PUIS x += v·dt */
function integreLab13(st, n, ax, ay) {
  const x = st.x, y = st.y, vx = st.vx, vy = st.vy;
  for (let i = 0; i < n; i++) {
    vx[i] += ax[i] * DT13;
    vy[i] += ay[i] * DT13;
    x[i] += vx[i] * DT13;
    y[i] += vy[i] * DT13;
  }
}

/* moteur NAÏF : helper paireLab13 PAR PAIRE (n·(n−1) évaluations — le
   double comptage (i, j) puis (j, i)), scratch ALLOUÉ PAR IMAGE : le
   coût de l'allocation fait partie du naïf, c'est le point. */
function pasNaifLab13(st, n) {
  const ax = new Float64Array(n);
  const ay = new Float64Array(n);
  const x = st.x, y = st.y, m = st.m;
  for (let i = 0; i < n; i++) {
    let s = 0.0, t = 0.0;
    for (let j = 0; j < n; j++) {
      if (j === i) continue;
      const fxy = paireLab13(x, y, m, i, j);
      s += fxy[0];
      t += fxy[1];
    }
    ax[i] = s;
    ay[i] = t;
  }
  integreLab13(st, n, ax, ay);
}

/* scratch PRÉALLOUÉ du plat et de la symétrie : tampons module qui
   grandissent au besoin (remis à zéro par les moteurs, jamais réalloués
   au-delà du maximum atteint) */
let axScratch13 = null;
let ayScratch13 = null;
function assureScratch13(n) {
  if (axScratch13 === null || axScratch13.length < n) {
    axScratch13 = new Float64Array(n);
    ayScratch13 = new Float64Array(n);
  }
}

/* moteur PLAT : arithmétique INLIGNÉE (zéro appel de helper — la
   mécanique du JIT enseignée à la leçon 4), scratch PRÉALLOUÉ ; MÊME
   association ((G·m[j])·inv3)·dx, MÊME ordre j croissant : BIT-IDENTIQUE
   au naïf. */
function pasPlatLab13(st, n) {
  assureScratch13(n);
  const ax = axScratch13, ay = ayScratch13;
  ax.fill(0.0); ay.fill(0.0);
  const x = st.x, y = st.y, m = st.m;
  for (let i = 0; i < n; i++) {
    let s = 0.0, t = 0.0;
    for (let j = 0; j < n; j++) {
      if (j === i) continue;
      const dx = x[j] - x[i];
      const dy = y[j] - y[i];
      const r2 = dx * dx + dy * dy + EPS2_13;
      const inv3 = 1.0 / (r2 * Math.sqrt(r2));
      const f = G13 * m[j] * inv3;
      s += f * dx;
      t += f * dy;
    }
    ax[i] = s;
    ay[i] = t;
  }
  integreLab13(st, n, ax, ay);
}

/* moteur SYMÉTRIE : UNE évaluation par paire unique j > i (n·(n−1)/2 —
   ×2 sur le travail), 3ᵉ loi de Newton : fi = G·m[j]·inv3 pour le corps
   i (masse du PARTENAIRE j) et fj = G·m[i]·inv3 pour le corps j (masse
   du partenaire i) — l'ordre lexicographique des paires conserve
   l'accumulation par particule : BIT-IDENTIQUE au naïf. */
function pasSymLab13(st, n) {
  assureScratch13(n);
  const ax = axScratch13, ay = ayScratch13;
  ax.fill(0.0); ay.fill(0.0);
  const x = st.x, y = st.y, m = st.m;
  for (let i = 0; i < n; i++) {
    const xi = x[i], yi = y[i], mi = m[i];
    for (let j = i + 1; j < n; j++) {
      const dx = x[j] - xi;
      const dy = y[j] - yi;
      const r2 = dx * dx + dy * dy + EPS2_13;
      const inv3 = 1.0 / (r2 * Math.sqrt(r2));
      const fi = G13 * m[j] * inv3;      /* facteur du corps i : masse m_j */
      ax[i] += fi * dx;
      ay[i] += fi * dy;
      const fj = G13 * mi * inv3;        /* facteur du corps j : masse m_i */
      ax[j] -= fj * dx;
      ay[j] -= fj * dy;
    }
  }
  integreLab13(st, n, ax, ay);
}

/* énergie mécanique : Σ½·m·v² − Σ_{i<j} G·m[i]·m[j]/√(r²+eps²) —
   le diagnostic de qualité du noyau (dérive relative affichée en direct) */
function energieLab13(st, n) {
  const x = st.x, y = st.y, vx = st.vx, vy = st.vy, m = st.m;
  let ec = 0.0;
  for (let i = 0; i < n; i++) {
    ec += 0.5 * m[i] * (vx[i] * vx[i] + vy[i] * vy[i]);
  }
  let ep = 0.0;
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      const dx = x[j] - x[i];
      const dy = y[j] - y[i];
      const r2 = dx * dx + dy * dy + EPS2_13;
      ep -= G13 * m[i] * m[j] / Math.sqrt(r2);
    }
  }
  return ec + ep;
}

/* vmax = √(max(v²)) — UNE racine carrée par appel (diagnostic affiché) */
function vmaxLab13(st, n) {
  const vx = st.vx, vy = st.vy;
  let v2max = 0.0;
  for (let i = 0; i < n; i++) {
    const v2 = vx[i] * vx[i] + vy[i] * vy[i];
    if (v2 > v2max) v2max = v2;
  }
  return Math.sqrt(v2max);
}

/* === NOYAU LABO 13 — fin === */

function initLabo13() {
  if (!$("inspecteur-13")) return;
  etat.labo13 = Object.assign(
    { moteur: "naif", n: 200 },
    etat.labo13 || {}
  );
  if (etat.labo13.moteur !== "naif" && etat.labo13.moteur !== "plat"
    && etat.labo13.moteur !== "sym") etat.labo13.moteur = "naif";
  /* N remis sur la grille du curseur : multiples de 100 dans [100, 1600] */
  const n13 = Math.round((+etat.labo13.n || 200) / 100) * 100;
  etat.labo13.n = Math.min(1600, Math.max(100, n13));
  lab13.nCurseur = $("lab13-n");
  if (lab13.nCurseur) lab13.nCurseur.value = String(etat.labo13.n);
  Array.from(document.querySelectorAll("#inspecteur-13 [data-moteur]")).forEach((b) => {
    b.addEventListener("click", () => {
      if (laboType() !== "performance") return;
      const mo = b.getAttribute("data-moteur");
      if (mo !== "naif" && mo !== "plat" && mo !== "sym") return;
      if (etat.labo13.moteur === mo) return;
      /* baseline ×accél : capturée au moment de QUITTER le naïf (médiane
         du roulement COMPLET au N courant), invalidée au changement de N */
      if (etat.labo13.moteur === "naif" && lab13.roulement.length >= LAB13_ROULEMENT) {
        lab13.baseline = medianeRoulement13();
      }
      etat.labo13.moteur = mo;
      sauver();
      majBoutonsMoteur13();
      dessiner();
    });
  });
  if (lab13.nCurseur) lab13.nCurseur.addEventListener("input", () => {
    if (laboType() !== "performance") return;
    const n = Math.min(1600, Math.max(100, Math.round((+lab13.nCurseur.value) / 100) * 100));
    if (n === etat.labo13.n) return;
    etat.labo13.n = n;
    lab13.baseline = null;          /* changement de N → baseline invalidée */
    reconstruireLab13();
    sauver();
    majLabelsLab13();
    dessiner();
  });
  $("btn-lab13-repartir").addEventListener("click", () => {
    if (laboType() !== "performance") return;
    lab13.baseline = null;
    reconstruireLab13();
    majLabelsLab13();
    dessiner();
  });
  majBoutonsMoteur13();
  majLabelsLab13();
  lab13.pret = true;
}

function majBoutonsMoteur13() {
  Array.from(document.querySelectorAll("#inspecteur-13 [data-moteur]")).forEach((b) => {
    b.classList.toggle("lab13-moteur-actif", b.getAttribute("data-moteur") === etat.labo13.moteur);
  });
}

function majLabelsLab13() {
  if ($("v-lab13-n")) {
    const n = etat.labo13.n;
    $("v-lab13-n").textContent = "N = " + n + " · " + formateNombre13(n * (n - 1) / 2) + " paires";
  }
}

/* 1 279 200 → « 1 279 200 » (affichage seul, hors noyau) */
function formateNombre13(v) {
  return String(v).replace(/\B(?=(\d{3})+(?!\d))/g, " ");
}

/* lattice FRAÎCHE + timers remis à zéro (curseur N et Repartir) — les
   positions ne sont JAMAIS persistées : chaque entrée repart du lattice */
function reconstruireLab13() {
  lab13.st = etatLab13(etat.labo13.n);
  lab13.n = etat.labo13.n;
  lab13.roulement = [];
  lab13.sparkline = [];
  lab13.msDernier = 0.0;
  lab13.e = lab13.st.e0;
}

/* la médiane SUPÉRIEURE du roulement (même convention que la leçon 1 :
   sorted[len//2] — supérieure si longueur paire) */
function medianeRoulement13() {
  const t = lab13.roulement.slice().sort((a, b) => a - b);
  return t[t.length >> 1];
}

function moteurLab13() {
  const mo = etat.labo13.moteur;
  return mo === "plat" ? pasPlatLab13 : (mo === "sym" ? pasSymLab13 : pasNaifLab13);
}

/* boucle rAF — UN pas de simulation par image ; le chrono (performance.now)
   mesure LE PAS SEUL : calcul + énergie, le RENDU est exclu (affiché :
   « FPS estimé du calcul ») ; auto-terminée hors labo 13 (relancée par le
   dispatch de dessiner()) */
function boucleLab13() {
  raf13 = null;
  if (laboType() !== "performance" || !estDeverrouillee("l5") || !lab13.st) {
    lab13.actif = false;
    return;
  }
  const t0 = performance.now();
  moteurLab13()(lab13.st, lab13.n);
  lab13.e = energieLab13(lab13.st, lab13.n);
  const t1 = performance.now();
  const ms = t1 - t0;
  lab13.msDernier = ms;
  lab13.roulement.push(ms);
  if (lab13.roulement.length > LAB13_ROULEMENT) lab13.roulement.shift();
  lab13.sparkline.push(ms);
  if (lab13.sparkline.length > LAB13_SPARK_MAX) lab13.sparkline.shift();
  renduLab13();
  raf13 = requestAnimationFrame(boucleLab13);
}

function ecranDeblocage13() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
  ctx.fillText("Déblocage avec la leçon 5", w / 2, h / 2 - 8);
  ctx.fillText("« Performance en direct » : trois moteurs N-corps, un chrono par image et le mur O(N²) vécu au curseur",
    w / 2, h / 2 + 16);
  ctx.textAlign = "left";
  el.cLabo.textContent =
    "Le laboratoire « Performance en direct » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
}

function dessinerLab13() {
  if (!lab13.pret) return;
  if (!estDeverrouillee("l5")) {
    if (raf13 !== null) { cancelAnimationFrame(raf13); raf13 = null; }
    lab13.actif = false;
    ecranDeblocage13();
    return;
  }
  if (!lab13.st || lab13.n !== etat.labo13.n) reconstruireLab13();
  if (!lab13.actif) {
    lab13.actif = true;
    if (raf13 === null) raf13 = requestAnimationFrame(boucleLab13);
  }
}

/* rendu : particules à 4 px/unité (px = 320 + 4·x, py = 215 − 4·y), rayon
   par masse [2, 2.5, 3, 3.5] px, accent unique ; panneau droit
   (x = 500..632) : N, paires, moteur, ms (dernière + médiane 30), FPS,
   ×accél, E + dérive relative, RAM, verdict ; bande du bas (y = 316..414)
   : sparkline des 60 dernières images (échelle [0, 40] ms) + ligne budget
   16.67 ms. TOUTES les ms/FPS sont des mesures VIVANTES, jamais ancrées. */
function renduLab13() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  const st = lab13.st, n = lab13.n;
  const mo = etat.labo13.moteur;
  const nomMoteur = mo === "plat" ? "Plat" : (mo === "sym" ? "Symétrie" : "Naïf");

  /* --- particules --- */
  ctx.fillStyle = "#8fd0ff";
  const rayon0 = 2 * Math.PI;
  for (let i = 0; i < n; i++) {
    const px = 320 + LAB13_ECHELLE * st.x[i];
    const py = 215 - LAB13_ECHELLE * st.y[i];
    ctx.beginPath();
    ctx.arc(px, py, RAYONS13[i % 4], 0, rayon0);
    ctx.fill();
  }

  /* --- panneau droit : les mesures vivantes --- */
  const paires = n * (n - 1) / 2;
  const msMed = medianeRoulement13();
  const fps = msMed > 0 ? 1000.0 / msMed : 0.0;
  const verdict = fps >= 50 ? "fluide" : (fps < 24 ? "saccadé" : "limite");
  const derive = Math.abs(lab13.e - st.e0) / Math.abs(st.e0);
  const vmax = vmaxLab13(st, n);
  const accelOk = lab13.baseline !== null && mo !== "naif";
  ctx.textAlign = "left"; ctx.font = "13px sans-serif";
  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("N = " + n + "  (" + formateNombre13(paires) + " paires)", 500, 30);
  ctx.fillStyle = "#8fa3bf"; ctx.font = "12px sans-serif";
  ctx.fillText("moteur : " + nomMoteur, 500, 52);
  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("ms/image : " + lab13.msDernier.toFixed(2) + " (méd30 " + msMed.toFixed(2) + ")", 500, 74);
  ctx.fillStyle = "#8fd0ff";
  ctx.fillText("FPS ≈ " + fps.toFixed(1), 500, 96);
  if (accelOk) {
    ctx.fillStyle = "#46c07c";
    ctx.fillText("×accél vs naïf : " + (lab13.baseline / msMed).toFixed(2), 500, 118);
  } else {
    ctx.fillStyle = "#5f6b7d";
    ctx.fillText(mo === "naif" ? "×? — passe par un autre moteur" : "×? — repasse par Naïf d'abord", 500, 118);
  }
  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("E = " + lab13.e.toFixed(3), 500, 144);
  ctx.fillText("dérive = " + derive.toExponential(2), 500, 164);
  ctx.fillStyle = "#8fa3bf";
  ctx.fillText("vmax = " + vmax.toFixed(3), 500, 184);
  ctx.fillText("RAM = " + formateNombre13(n * 40) + " octets", 500, 204);
  ctx.fillStyle = fps >= 50 ? "#46c07c" : (fps < 24 ? "#ef6b73" : "#ffa552");
  ctx.fillText(verdict, 500, 230);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "11px sans-serif";
  ctx.fillText("FPS estimé du calcul (pas seul, rendu non compté)", 500, 252);
  ctx.fillText("fluide ≥ 50 · limite · saccadé < 24", 500, 268);

  /* --- bande du bas : sparkline des ms + ligne budget --- */
  const BX0 = 8, BX1 = 492, BY0 = 316, BY1 = 414;
  ctx.strokeStyle = "#2a3140"; ctx.lineWidth = 1;
  ctx.strokeRect(BX0 + 0.5, BY0 + 0.5, BX1 - BX0, BY1 - BY0);
  const yMs = (val) => (BY1 - 4) - Math.min(val, LAB13_MS_MAX) / LAB13_MS_MAX * (BY1 - BY0 - 8);
  /* ligne budget : 1000/60 = 16.666… ms */
  const yBudget = yMs(LAB13_BUDGET_MS);
  ctx.strokeStyle = "#ffa552"; ctx.setLineDash([4, 4]);
  ctx.beginPath(); ctx.moveTo(BX0 + 1, yBudget); ctx.lineTo(BX1 - 1, yBudget); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = "#ffa552";
  ctx.fillText("budget 16.67 ms (60 FPS)", BX0 + 6, yBudget - 4);
  /* la sparkline : les 60 dernières ms/image, mesure vivante */
  ctx.strokeStyle = "#8fd0ff"; ctx.lineWidth = 1.5;
  ctx.beginPath();
  const nb = lab13.sparkline.length;
  for (let k = 0; k < nb; k++) {
    const xk = BX0 + 1 + (BX1 - BX0 - 2) * (nb === 1 ? 1 : k / (nb - 1));
    const yk = yMs(lab13.sparkline[k]);
    if (k === 0) ctx.moveTo(xk, yk); else ctx.lineTo(xk, yk);
  }
  ctx.stroke();
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("sparkline : 60 dernières images · échelle [0, " + LAB13_MS_MAX + "] ms (saturée)", BX0 + 6, BY1 - 6);

  /* --- console pédagogique --- */
  el.cLabo.textContent =
    "performance · N = " + n + " · " + formateNombre13(paires) + " paires · moteur " + nomMoteur + "\n" +
    "ms/image = " + lab13.msDernier.toFixed(2) + " (médiane 30 = " + msMed.toFixed(2) + ") · FPS ≈ " + fps.toFixed(1) +
    " → " + verdict + "\n" +
    (accelOk
      ? "×accél vs naïf (mesuré au même N) = " + (lab13.baseline / msMed).toFixed(2) + " · baseline naïf = " + lab13.baseline.toFixed(2) + " ms\n"
      : "×accél indisponible — " + (mo === "naif"
        ? "le moteur NAÏF est la baseline : passe par Plat ou Symétrie pour la mesurer\n"
        : "passe d'abord par Naïf (30 images) pour capturer la baseline au même N\n")) +
    "E = " + lab13.e.toFixed(6) + " · dérive |E−E₀|/|E₀| = " + derive.toExponential(3) +
    " · vmax = " + vmax.toFixed(4) + " · RAM = " + formateNombre13(n * 40) + " octets (5 × 8 × N)\n" +
    "trois moteurs, UNE physique : naïf ≡ plat ≡ symétrie au bit (le pont le prouve) — " +
    "ms mesurés en direct, JAMAIS ancrés";
}


/* ============================================================
   Laboratoire 14 — « Moniteur d'empreinte » (Ch. 14)
   Le labo du MUR EXPONENTIEL : N est le levier 2^N — le dense double
   à chaque qubit (1 Gio à N = 26, 1 Tio à N = 36, 1 Pio à N = 46),
   l'MPS plafonne à χ. ÉVÉNEMENTIEL, SANS rAF : rien ne bouge tout
   seul — les barres (du MODÈLE) se redessinent aux curseurs, la
   mesure (ops, ms, octets) n'a lieu qu'au clic « Mesurer ».
   L'honnêteté du refus : au-delà de N = 22 (16·2^N > LIMITE14 =
   67108864), l'allocation est REFUSÉE — bandeau « MUR », PAS de
   mesure tentée. La mesure elle-même porte H sur TOUTES les qubits :
   ops = n·2^(n−1) est un COMPTEUR EXACT ancré (32 à n = 4, 5120 à
   n = 10) ; les ms sont des mesures VIVANTES à performance.now(),
   JAMAIS ancrées. Math.sqrt(0.5) UNIQUEMENT comme transcendante —
   le miroir Python de tools/pont_labo14.py est BIT-EXACT
   (sn(4) = 0.25000000000000006, sn(10) = 0.03125000000000001,
   norme² = 1.0000000000000004).
   ============================================================ */

let lab14 = { pret: false, mesure: null, nCurseur: null, chiCurseur: null };

/* === NOYAU LABO 14 — debut (extrait verbatim par tools/pont_labo14.py) === */

/* 64 Mio = 2^26 : le plafond d'ALLOCATION de l'état simulé
   (16·2^22 <= LIMITE14 → N = 22 simulable, 16·2^23 > → refus). */
const LIMITE14 = 67108864;

function octetsDenseLab14(n) {
  return 16 * (2 ** n);
}

/* le compte de paramètres MPS : Σ pré·2·b — pré = bond d'ENTRÉE (1 pour
   le premier site, puis le bond précédent) ; bond_i = min(2^i, 2^(n−i), χ). */
function paramsMpsLab14(n, chi) {
  let total = 0;
  let pre = 1;
  for (let i = 1; i < n; i++) {
    const b = Math.min(2 ** i, 2 ** (n - i), chi);
    total += pre * 2 * b;
    pre = b;
  }
  return total;
}

function bondsMaxLab14(n, chi) {
  return Math.min(2 ** Math.floor(n / 2), chi);
}

function allocableLab14(n) {
  return octetsDenseLab14(n) <= LIMITE14;
}

/* la porte H appliquée à TOUTES les qubits : pour q ∈ 0..n−1, paires
   (j, j+2^q) dans les blocs de 2·2^q — lectures AVANT écriture,
   (a+b)·s / (a−b)·s — s = √0.5 (Miroir Python bit-exact). */
function porteHToutesLab14(re, im, n) {
  const s = Math.sqrt(0.5);
  for (let q = 0; q < n; q++) {
    const pas = 2 ** q;
    const bloc = 2 * pas;
    for (let i = 0; i < re.length; i += bloc) {
      for (let j = i; j < i + pas; j++) {
        const ar = re[j], ai = im[j];
        const br = re[j + pas], bi = im[j + pas];
        re[j] = (ar + br) * s;
        im[j] = (ai + bi) * s;
        re[j + pas] = (ar - br) * s;
        im[j + pas] = (ai - bi) * s;
      }
    }
  }
}

/* la mesure : alloue re/im Float64Array(2^n) APRÈS le test allocable (si
   refus : null — RIEN n'est alloué), pose |0…0⟩ (re[0] = 1), chronomètre
   performance.now() autour de la porte H sur toutes les qubits ; ops est
   un COMPTEUR EXACT (n·2^(n−1) paires), octets = 16·2^n — ms JAMAIS ancré */
function mesureLab14(n) {
  if (!allocableLab14(n)) return null;
  const taille = 2 ** n;
  const re = new Float64Array(taille);
  const im = new Float64Array(taille);
  re[0] = 1.0;
  const ops = n * (2 ** (n - 1));
  const t0 = performance.now();
  porteHToutesLab14(re, im, n);
  const t1 = performance.now();
  return { ops: ops, ms: t1 - t0, octets: 16 * taille };
}

/* === NOYAU LABO 14 — fin === */

function initLabo14() {
  if (!$("inspecteur-14")) return;
  etat.labo14 = Object.assign(
    { n: 10, chi: 8 },
    etat.labo14 || {}
  );
  /* bornes : N ∈ [1, 30] (le curseur refuse au-delà), χ ∈ [1, 32] */
  etat.labo14.n = Math.min(30, Math.max(1, Math.round(+etat.labo14.n || 10)));
  etat.labo14.chi = Math.min(32, Math.max(1, Math.round(+etat.labo14.chi || 8)));
  lab14.nCurseur = $("lab14-n");
  lab14.chiCurseur = $("lab14-chi");
  if (lab14.nCurseur) lab14.nCurseur.value = String(etat.labo14.n);
  if (lab14.chiCurseur) lab14.chiCurseur.value = String(etat.labo14.chi);
  const auCurseur14 = () => {
    if (laboType() !== "moniteur") return;
    const n = Math.min(30, Math.max(1, Math.round(+lab14.nCurseur.value)));
    const chi = Math.min(32, Math.max(1, Math.round(+lab14.chiCurseur.value)));
    if (n === etat.labo14.n && chi === etat.labo14.chi) return;
    etat.labo14.n = n;
    etat.labo14.chi = chi;
    /* la mesure est CONSERVÉE mais marquée obsolète par le rendu (elle porte
       son n) : les barres du modèle changent, la mesure ne suit plus */
    sauver();
    majLabelsLab14();
    dessiner();
  };
  if (lab14.nCurseur) lab14.nCurseur.addEventListener("input", auCurseur14);
  if (lab14.chiCurseur) lab14.chiCurseur.addEventListener("input", auCurseur14);
  $("btn-lab14-mesurer").addEventListener("click", () => {
    if (laboType() !== "moniteur") return;
    if (!allocableLab14(etat.labo14.n)) {
      /* l'honnêteté du refus : RIEN n'est alloué, PAS de mesure tentée */
      lab14.mesure = null;
      dessiner();
      return;
    }
    const m = mesureLab14(etat.labo14.n);
    if (m) lab14.mesure = { n: etat.labo14.n, ops: m.ops, ms: m.ms, octets: m.octets };
    dessiner();
  });
  majLabelsLab14();
  lab14.pret = true;
}

function majLabelsLab14() {
  if ($("v-lab14-n")) {
    const n = etat.labo14.n;
    $("v-lab14-n").textContent = "N = " + n + " · " + formateNombre13(2 ** n) + " amplitudes";
  }
  if ($("v-lab14-chi")) {
    const chi = etat.labo14.chi;
    $("v-lab14-chi").textContent = "χ = " + chi + " · plafond " + bondsMaxLab14(etat.labo14.n, chi);
  }
}

function ecranDeblocage14() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
  ctx.fillText("Déblocage avec la leçon 5", w / 2, h / 2 - 8);
  ctx.fillText("« Moniteur d'empreinte » : le mur 2^N, les barres log dense/MPS et le refus vécu au curseur N",
    w / 2, h / 2 + 16);
  ctx.textAlign = "left";
  el.cLabo.textContent =
    "Le laboratoire « Moniteur d'empreinte » est accessible dès la leçon 5. Traite d'abord les leçons 1 à 4.";
}

function dessinerLab14() {
  if (!lab14.pret) return;
  if (!estDeverrouillee("l5")) {
    ecranDeblocage14();
    return;
  }
  renduLab14();
}

/* rendu : deux BARRES horizontales sur échelle log2 des octets — le dense
   (16·2^N, accent) et l'MPS (16·paramètres, deuxième couleur), plancher
   2^20 (1 Mio) plafond 2^52 (4 Pio) ; marques 1 Gio (2^30), 1 Tio (2^40),
   1 Pio (2^50) avec les repères N = 26 / 36 / 46 (16·2^26 == 1 Gio pile) ;
   bandeau « MUR : allocation refusée » au-delà de N = 22 (PAS de mesure) ;
   panneau droit (x = 500..632) : N, χ, amplitudes, params, gain, ops, ms,
   octets, verdict — ops et octets EXACTS, ms vivant JAMAIS ancré. */
function renduLab14() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  const n = etat.labo14.n;
  const chi = etat.labo14.chi;
  const octetsDense = octetsDenseLab14(n);
  const params = paramsMpsLab14(n, chi);
  const octetsMps = 16 * params;
  const allocable = allocableLab14(n);
  const gains = 2 ** n / params;

  /* --- échelle log2 des octets : [2^20, 2^52] sur x = 8..492 --- */
  const AX0 = 8, AX1 = 492;
  const lgO = (oct) => Math.log2(Math.max(oct, 1));
  const posO = (oct) => AX0 + (Math.max(0, Math.min(1, (lgO(oct) - 20) / 32))) * (AX1 - AX0);
  const BY = 340;
  ctx.strokeStyle = "#2a3140"; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.moveTo(AX0, BY + 0.5); ctx.lineTo(AX1, BY + 0.5); ctx.stroke();
  /* marques d'axe : 1 Gio / 1 Tio / 1 Pio + repères N = 26 / 36 / 46 */
  const marques = [[2 ** 30, "1 Gio", 26], [2 ** 40, "1 Tio", 36], [2 ** 50, "1 Pio", 46]];
  ctx.font = "11px sans-serif"; ctx.textAlign = "center";
  marques.forEach(([oct, txt, nq]) => {
    const x = posO(oct);
    ctx.strokeStyle = "#39445c";
    ctx.beginPath(); ctx.moveTo(x, 30); ctx.lineTo(x, BY); ctx.stroke();
    ctx.fillStyle = "#8fa3bf";
    ctx.fillText(txt, x, 22);
    ctx.fillStyle = "#5f6b7d";
    ctx.fillText("N = " + nq, x, BY + 14);
  });

  /* --- barre dense (accent ; ROUGE au-delà de la LIMITE) --- */
  const yD = 70, yM = 130, HBA = 22;
  ctx.fillStyle = allocable ? "#8fd0ff" : "#ef6b73";
  ctx.fillRect(AX0, yD, Math.max(2, posO(octetsDense) - AX0), HBA);
  ctx.fillStyle = allocable ? "#cfe6ff" : "#ffb3b8";
  ctx.textAlign = "left"; ctx.font = "12px sans-serif";
  ctx.fillText("dense · 16·2^N = " + formateNombre13(octetsDense) + " octets",
    AX0 + 6, yD + 15);
  /* --- barre MPS (l'MPS plafonne à χ) --- */
  ctx.fillStyle = "#46c07c";
  ctx.fillRect(AX0, yM, Math.max(2, posO(octetsMps) - AX0), HBA);
  ctx.fillStyle = "#bfe8d2";
  ctx.fillText("MPS · 16·" + formateNombre13(params) + " = " + formateNombre13(octetsMps) + " octets",
    AX0 + 6, yM + 15);

  /* --- bandeau MUR (l'honnêteté du refus : PAS de mesure tentée) --- */
  if (!allocable) {
    ctx.fillStyle = "rgba(239, 107, 115, 0.16)";
    ctx.fillRect(AX0, 200, AX1 - AX0, 44);
    ctx.strokeStyle = "#ef6b73";
    ctx.strokeRect(AX0 + 0.5, 200.5, AX1 - AX0 - 1, 43);
    ctx.fillStyle = "#ef6b73"; ctx.font = "13px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("MUR : allocation refusée — 16·2^N = " + formateNombre13(octetsDense) +
      " octets dépassent la limite", (AX0 + AX1) / 2, 218);
    ctx.fillStyle = "#ffb3b8"; ctx.font = "11px sans-serif";
    ctx.fillText("N = " + n + " > 22 — rien n'est alloué, RIEN n'est mesuré (16·2^22 = 67 108 864 pile)",
      (AX0 + AX1) / 2, 234);
    ctx.textAlign = "left";
  }

  /* --- panneau droit : N, χ, amplitudes, params, gain, ops, ms, octets --- */
  const mesureValide = lab14.mesure && lab14.mesure.n === n;
  ctx.textAlign = "left"; ctx.font = "13px sans-serif";
  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("N = " + n + "  χ = " + chi, 500, 30);
  ctx.font = "12px sans-serif";
  ctx.fillStyle = "#8fa3bf";
  ctx.fillText("amplitudes 2^N : " + formateNombre13(2 ** n), 500, 52);
  ctx.fillText("params MPS : " + formateNombre13(params), 500, 70);
  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("gain 2^N/params : ×" + gains.toPrecision(6), 500, 88);
  ctx.fillStyle = "#8fa3bf";
  ctx.fillText("ops (porte H, toutes q) : " + (mesureValide ? formateNombre13(lab14.mesure.ops) : "—"), 500, 110);
  ctx.fillStyle = "#8fd0ff";
  ctx.fillText("ms (vivant) : " + (mesureValide ? lab14.mesure.ms.toFixed(3) : "—"), 500, 128);
  ctx.fillText("octets : " + (mesureValide ? formateNombre13(lab14.mesure.octets) : "—"), 500, 146);
  if (lab14.mesure && !mesureValide) {
    ctx.fillStyle = "#ffa552";
    ctx.fillText("mesure obsolète (N a changé)", 500, 164);
  }
  ctx.fillStyle = allocable ? "#46c07c" : "#ef6b73";
  ctx.fillText(allocable ? "simulable" : "REFUSÉ — mur", 500, allocable ? 164 : 184);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "11px sans-serif";
  ctx.fillText("clique « Mesurer » pour ops/ms/octets", 500, 186);
  ctx.fillText("ops = n·2^(n−1) : compte EXACT · ms jamais ancré", 500, 202);

  /* --- console pédagogique --- */
  el.cLabo.textContent =
    "moniteur · N = " + n + " · χ = " + chi + " · 2^N = " + formateNombre13(2 ** n) + " amplitudes\n" +
    "dense 16·2^N = " + formateNombre13(octetsDense) + " octets · MPS = " + formateNombre13(params) +
    " paramètres (" + formateNombre13(octetsMps) + " octets) · gain ×" + gains.toPrecision(8) + "\n" +
    (allocable
      ? (mesureValide
        ? "mesure : ops = " + formateNombre13(lab14.mesure.ops) + " (= n·2^(n−1), compte EXACT) · ms = " +
          lab14.mesure.ms.toFixed(3) + " (vivant, jamais ancré) · octets = " + formateNombre13(lab14.mesure.octets) + "\n"
        : "mesure : — clique « Mesurer » (ops, ms, octets)\n")
      : "MUR : 16·2^N = " + formateNombre13(octetsDense) + " octets > limite 67 108 864 — allocation REFUSÉE, rien n'est mesuré\n") +
    "le dense double à chaque qubit (1 Gio à N = 26, 1 Tio à N = 36, 1 Pio à N = 46) — " +
    "l'MPS plafonne à χ = " + chi + " (bonds max " + bondsMaxLab14(n, chi) + ")";
}



/* ============================================================
   CHAPITRE 15 — LABORATOIRE « Barnes-Hut en direct » (rAF animé)
   N-corps O(N log N) avec quadtree, overlay réel et barres d'ops.
   ============================================================ */

let raf15 = null;
let lab15 = {
  pret: false,
  actif: false,
  lecture: false,
  pts: null,
  vit: null,
  e0: 0,
  opsDernier: 0,
  msDernier: 0,
  driftDernier: 0,
  ouverts: null,
  thetaCurseur: null,
  nCurseur: null
};

/* === NOYAU LABO 15 — debut (extrait verbatim par tools/pont_labo15.py) === */

const G15 = 1.0;
const EPS15 = 0.1;
const DT15 = 0.01;
const OMEGA15 = 0.5;

function latticeLab15(n) {
  const k = n > 1 ? Math.floor(Math.sqrt(n - 1)) + 1 : 1;
  const pts = [];
  for (let i = 0; i < n; i++) {
    const col = i % k;
    const lig = Math.floor(i / k);
    pts.push([col + 0.5 * lig, lig, 1.0]);
  }
  return pts;
}

function racineLab15(pts) {
  let minX = pts[0][0], maxX = pts[0][0];
  let minY = pts[0][1], maxY = pts[0][1];
  for (let i = 1; i < pts.length; i++) {
    const x = pts[i][0], y = pts[i][1];
    if (x < minX) minX = x;
    if (x > maxX) maxX = x;
    if (y < minY) minY = y;
    if (y > maxY) maxY = y;
  }
  const span = Math.max(maxX - minX, maxY - minY);
  const bl = Math.max(1, 32 - Math.clz32(Math.floor(span)));
  let s0 = 2.0;
  for (let i = 1; i < bl; i++) {
    s0 += s0;
  }
  return {
    x0: (minX + maxX) / 2.0 - s0 / 2.0,
    y0: (minY + maxY) / 2.0 - s0 / 2.0,
    s: s0,
    m: 0.0,
    cx: 0.0,
    cy: 0.0,
    enf: null,
    pt: null
  };
}

function sousLab15(nd, i) {
  const s2 = nd.s / 2.0;
  return {
    x0: nd.x0 + (i % 2 === 1 ? s2 : 0.0),
    y0: nd.y0 + (i >= 2 ? s2 : 0.0),
    s: s2,
    m: 0.0,
    cx: 0.0,
    cy: 0.0,
    enf: null,
    pt: null
  };
}

function quadrantLab15(nd, px, py) {
  let q = 0;
  if (px >= nd.x0 + nd.s / 2.0) q += 1;
  if (py >= nd.y0 + nd.s / 2.0) q += 2;
  return q;
}

function insererLab15(nd, x, y, m) {
  const M = nd.m + m;
  nd.cx = (nd.cx * nd.m + x * m) / M;
  nd.cy = (nd.cy * nd.m + y * m) / M;
  nd.m = M;
  if (nd.enf === null && nd.pt === null) {
    nd.pt = [x, y, m];
    return;
  }
  if (nd.enf === null) {
    const px = nd.pt[0], py = nd.pt[1], pm = nd.pt[2];
    if (px === x && py === y) {
      nd.pt[2] = pm + m;
      return;
    }
    nd.enf = [
      sousLab15(nd, 0),
      sousLab15(nd, 1),
      sousLab15(nd, 2),
      sousLab15(nd, 3)
    ];
    const q0 = quadrantLab15(nd, px, py);
    const f = nd.enf[q0];
    f.pt = [px, py, pm];
    f.m = pm;
    f.cx = px;
    f.cy = py;
    nd.pt = null;
  }
  insererLab15(nd.enf[quadrantLab15(nd, x, y)], x, y, m);
}

function construireLab15(pts) {
  const r = racineLab15(pts);
  for (let i = 0; i < pts.length; i++) {
    insererLab15(r, pts[i][0], pts[i][1], pts[i][2]);
  }
  return r;
}

function forceLab15(nd, x, y, theta, ops, ouverts) {
  if (nd.m === 0.0) return [0.0, 0.0];
  if (nd.pt !== null) {
    const px = nd.pt[0], py = nd.pt[1], pm = nd.pt[2];
    const dx = px - x, dy = py - y;
    if (dx === 0.0 && dy === 0.0) return [0.0, 0.0];
    ops[0]++;
    const r2 = dx * dx + dy * dy + EPS15 * EPS15;
    const t = Math.sqrt(r2);
    const f = G15 * pm / (r2 * t);
    return [f * dx, f * dy];
  }
  const dx = nd.cx - x, dy = nd.cy - y;
  const d2 = dx * dx + dy * dy;
  const d = Math.sqrt(d2);
  if (d > 0.0 && nd.s / d < theta) {
    ops[0]++;
    const r2 = d2 + EPS15 * EPS15;
    const t = Math.sqrt(r2);
    const f = G15 * nd.m / (r2 * t);
    return [f * dx, f * dy];
  }
  if (ouverts) {
    ouverts.push({ x0: nd.x0, y0: nd.y0, s: nd.s });
  }
  let fx = 0.0, fy = 0.0;
  for (let i = 0; i < 4; i++) {
    const a = forceLab15(nd.enf[i], x, y, theta, ops, ouverts);
    fx += a[0];
    fy += a[1];
  }
  return [fx, fy];
}

function forcesToutesLab15(rac, pts, theta, collecterOuverts) {
  const ops = [0];
  const forces = [];
  let ouverts = null;
  for (let i = 0; i < pts.length; i++) {
    const sauvOuverts = (collecterOuverts && i === 0) ? [] : null;
    const f = forceLab15(rac, pts[i][0], pts[i][1], theta, ops, sauvOuverts);
    forces.push(f);
    if (sauvOuverts) ouverts = sauvOuverts;
  }
  return { forces: forces, ops: ops[0], ouverts: ouverts };
}

function energieLab15(pts, vit) {
  let cin = 0.0;
  for (let i = 0; i < pts.length; i++) {
    cin += 0.5 * pts[i][2] * (vit[i][0] * vit[i][0] + vit[i][1] * vit[i][1]);
  }
  let pot = 0.0;
  for (let i = 0; i < pts.length; i++) {
    for (let j = i + 1; j < pts.length; j++) {
      const dx = pts[j][0] - pts[i][0];
      const dy = pts[j][1] - pts[i][1];
      pot += -G15 * pts[i][2] * pts[j][2] / Math.sqrt(dx * dx + dy * dy + EPS15 * EPS15);
    }
  }
  return cin + pot;
}

function vitessesLab15(pts) {
  const n = pts.length;
  let sx = 0.0, sy = 0.0;
  for (let i = 0; i < n; i++) {
    sx += pts[i][0];
    sy += pts[i][1];
  }
  const cx = sx / n, cy = sy / n;
  const vit = [];
  for (let i = 0; i < n; i++) {
    vit.push([-OMEGA15 * (pts[i][1] - cy), OMEGA15 * (pts[i][0] - cx)]);
  }
  return { vit: vit, centre: [cx, cy] };
}

function pasLab15(pts, vit, theta, collecterOuverts) {
  const rac = construireLab15(pts);
  const resF = forcesToutesLab15(rac, pts, theta, collecterOuverts);
  const nvit = [];
  for (let i = 0; i < pts.length; i++) {
    nvit.push([
      vit[i][0] + resF.forces[i][0] * DT15,
      vit[i][1] + resF.forces[i][1] * DT15
    ]);
  }
  const npts = [];
  for (let i = 0; i < pts.length; i++) {
    npts.push([
      pts[i][0] + nvit[i][0] * DT15,
      pts[i][1] + nvit[i][1] * DT15,
      pts[i][2]
    ]);
  }
  return { pts: npts, vit: nvit, ops: resF.ops, ouverts: resF.ouverts, racine: rac };
}

/* === NOYAU LABO 15 — fin === */

function reconstruireLab15() {
  const n = etat.labo15.n;
  const pts = latticeLab15(n);
  const rot = vitessesLab15(pts);
  lab15.pts = pts;
  lab15.vit = rot.vit;
  lab15.e0 = energieLab15(pts, rot.vit);
  lab15.driftDernier = 0.0;
  lab15.opsDernier = 0;
  lab15.msDernier = 0.0;
  lab15.ouverts = null;
}

function boucleLab15() {
  if (!lab15.lecture || !lab15.actif) return;
  const t0 = performance.now();
  const res = pasLab15(lab15.pts, lab15.vit, etat.labo15.theta, true);
  const t1 = performance.now();
  lab15.pts = res.pts;
  lab15.vit = res.vit;
  lab15.opsDernier = res.ops;
  lab15.ouverts = res.ouverts;
  lab15.msDernier = t1 - t0;
  const eAct = energieLab15(lab15.pts, lab15.vit);
  lab15.driftDernier = lab15.e0 !== 0 ? (eAct / lab15.e0 - 1.0) : 0.0;
  renduLab15();
  if (lab15.lecture && lab15.actif) {
    raf15 = requestAnimationFrame(boucleLab15);
  }
}

function ecranDeblocage15() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
  ctx.fillText("Déblocage avec la leçon 2", w / 2, h / 2 - 8);
  ctx.fillText("« Barnes-Hut en direct » : N corps O(N log N), overlay du quadtree et dérive symplectique",
    w / 2, h / 2 + 16);
  ctx.textAlign = "left";
  el.cLabo.textContent =
    "Le laboratoire « Barnes-Hut en direct » est accessible dès la leçon 2. Traite d'abord la leçon 1.";
}

function initLabo15() {
  if (!$("inspecteur-15")) return;
  etat.labo15 = Object.assign(
    { theta: 0.5, n: 100 },
    etat.labo15 || {}
  );
  etat.labo15.theta = Math.min(1.0, Math.max(0.0, +etat.labo15.theta || 0.5));
  etat.labo15.n = Math.min(500, Math.max(16, Math.round(+etat.labo15.n || 100)));
  lab15.thetaCurseur = $("lab15-theta");
  lab15.nCurseur = $("lab15-n");
  if (lab15.thetaCurseur) lab15.thetaCurseur.value = String(etat.labo15.theta);
  if (lab15.nCurseur) lab15.nCurseur.value = String(etat.labo15.n);

  function mettreAJourLabels() {
    $("v-lab15-theta").textContent = "θ = " + etat.labo15.theta.toFixed(2);
    $("v-lab15-n").textContent = "N = " + etat.labo15.n;
  }
  mettreAJourLabels();

  function onCurseur() {
    const th = Math.min(1.0, Math.max(0.0, +lab15.thetaCurseur.value));
    const n = Math.min(500, Math.max(16, Math.round(+lab15.nCurseur.value)));
    etat.labo15.theta = th;
    etat.labo15.n = n;
    mettreAJourLabels();
    sauver();
    reconstruireLab15();
    renduLab15();
  }

  if (lab15.thetaCurseur) lab15.thetaCurseur.addEventListener("input", onCurseur);
  if (lab15.nCurseur) lab15.nCurseur.addEventListener("input", onCurseur);

  const btnLecture = $("btn-lab15-lecture");
  if (btnLecture) {
    btnLecture.addEventListener("click", () => {
      lab15.lecture = !lab15.lecture;
      btnLecture.textContent = lab15.lecture ? "Pause" : "Lecture";
      if (lab15.lecture) {
        if (raf15 === null) raf15 = requestAnimationFrame(boucleLab15);
      } else {
        if (raf15 !== null) { cancelAnimationFrame(raf15); raf15 = null; }
      }
    });
  }

  const btnReinit = $("btn-lab15-reinit");
  if (btnReinit) {
    btnReinit.addEventListener("click", () => {
      reconstruireLab15();
      renduLab15();
    });
  }

  reconstruireLab15();
  lab15.pret = true;
}

function dessinerLab15() {
  if (!lab15.pret) return;
  if (!estDeverrouillee("l2")) {
    if (raf15 !== null) { cancelAnimationFrame(raf15); raf15 = null; }
    lab15.actif = false;
    lab15.lecture = false;
    const btnLecture = $("btn-lab15-lecture");
    if (btnLecture) btnLecture.textContent = "Lecture";
    ecranDeblocage15();
    return;
  }
  lab15.actif = true;
  if (!lab15.pts || lab15.pts.length !== etat.labo15.n) {
    reconstruireLab15();
  }
  renduLab15();
}

function renduLab15() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  if (!lab15.pts || lab15.pts.length === 0) return;

  const pts = lab15.pts;
  const n = pts.length;
  const theta = etat.labo15.theta;
  const opsDirect = n * (n - 1);
  const opsBH = lab15.opsDernier;
  const gain = opsBH > 0 ? (opsDirect / opsBH) : 1.0;

  /* Centre et échelle du champ de simulation */
  let minX = pts[0][0], maxX = pts[0][0];
  let minY = pts[0][1], maxY = pts[0][1];
  for (let i = 1; i < n; i++) {
    if (pts[i][0] < minX) minX = pts[i][0];
    if (pts[i][0] > maxX) maxX = pts[i][0];
    if (pts[i][1] < minY) minY = pts[i][1];
    if (pts[i][1] > maxY) maxY = pts[i][1];
  }
  const comX = (minX + maxX) / 2.0;
  const comY = (minY + maxY) / 2.0;
  const span = Math.max(maxX - minX, maxY - minY, 1.0);
  const echelle = Math.min(380.0 / (span * 1.3), 28.0);
  const scx = 240, scy = 215;

  /* --- Overlay du quadtree (boîtes ouvertes par le corps 0) --- */
  if (lab15.ouverts && lab15.ouverts.length > 0) {
    ctx.strokeStyle = "rgba(143, 208, 255, 0.22)";
    ctx.lineWidth = 1;
    for (let i = 0; i < lab15.ouverts.length; i++) {
      const b = lab15.ouverts[i];
      const bx = scx + (b.x0 - comX) * echelle;
      const by = scy - (b.y0 + b.s - comY) * echelle;
      const bw = b.s * echelle;
      const bh = b.s * echelle;
      ctx.strokeRect(bx, by, bw, bh);
    }
  }

  /* --- Particules --- */
  for (let i = 0; i < n; i++) {
    const px = scx + (pts[i][0] - comX) * echelle;
    const py = scy - (pts[i][1] - comY) * echelle;
    ctx.beginPath();
    if (i === 0) {
      ctx.fillStyle = "#ffa552";
      ctx.arc(px, py, 3.5, 0, 2 * Math.PI);
    } else {
      ctx.fillStyle = "#cfe6ff";
      ctx.arc(px, py, 2.0, 0, 2 * Math.PI);
    }
    ctx.fill();
  }

  /* --- Panneau droit : paramètres, opérations, métriques --- */
  ctx.textAlign = "left"; ctx.font = "13px sans-serif";
  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("Barnes-Hut (N corps)", 500, 30);
  ctx.font = "12px sans-serif";
  ctx.fillStyle = "#8fa3bf";
  ctx.fillText("N = " + n + " corps", 500, 52);
  ctx.fillText("θ = " + theta.toFixed(2), 500, 70);

  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("ops BH : " + (opsBH > 0 ? formateNombre13(opsBH) : "—"), 500, 96);
  ctx.fillStyle = "#8fa3bf";
  ctx.fillText("ops N² : " + formateNombre13(opsDirect), 500, 114);
  ctx.fillStyle = "#46c07c";
  ctx.fillText("gain : " + (opsBH > 0 ? ("×" + gain.toFixed(2)) : "—"), 500, 132);

  /* Barres comparatives d'opérations */
  const barX0 = 500, barW = 125, barH = 10;
  ctx.fillStyle = "rgba(255, 255, 255, 0.08)";
  ctx.fillRect(barX0, 146, barW, barH);
  ctx.fillRect(barX0, 160, barW, barH);
  // Barre directe (100%)
  ctx.fillStyle = "#8fa3bf";
  ctx.fillRect(barX0, 146, barW, barH);
  // Barre BH
  const ratioBH = opsBH > 0 ? Math.min(1.0, opsBH / opsDirect) : (theta === 0 ? 1.0 : 0.5);
  ctx.fillStyle = "#8fd0ff";
  ctx.fillRect(barX0, 160, barW * ratioBH, barH);

  ctx.font = "11px sans-serif";
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("directe (100%)", barX0, 142);
  ctx.fillText("Barnes-Hut (" + (ratioBH * 100).toFixed(0) + "%)", barX0, 180);

  ctx.font = "12px sans-serif";
  ctx.fillStyle = "#8fd0ff";
  ctx.fillText("ms vivant : " + (lab15.msDernier > 0 ? lab15.msDernier.toFixed(2) : "—"), 500, 208);
  ctx.fillStyle = "#cfe6ff";
  ctx.fillText("drift E(t)/E0 : " + (lab15.driftDernier !== 0 ? lab15.driftDernier.toExponential(2) : "0.00e+0"), 500, 226);

  ctx.font = "11px sans-serif";
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("point orange = corps sentinelle", 500, 260);
  ctx.fillText("boîtes = quadtree ouvert", 500, 276);
  ctx.fillText("ops : compteurs EXACTS", 500, 292);
  ctx.fillText("ms : temps réel, jamais ancré", 500, 308);

  /* --- Console pédagogique --- */
  el.cLabo.textContent =
    "Barnes-Hut · N = " + n + " · θ = " + theta.toFixed(2) + " · ops BH = " +
    (opsBH > 0 ? formateNombre13(opsBH) : "—") + " vs directe " + formateNombre13(opsDirect) +
    " (gain ×" + gain.toFixed(2) + ")\n" +
    "drift d'énergie E(t)/E0 = " + (lab15.driftDernier !== 0 ? lab15.driftDernier.toExponential(3) : "0.000e+0") +
    " · chrono pas = " + (lab15.msDernier > 0 ? lab15.msDernier.toFixed(2) + " ms (vivant, jamais ancré)" : "—") + "\n" +
    (theta === 0
      ? "θ = 0 : l'arbre refuse tout et dégénère exactement en somme directe (ops == N²)"
      : "le quadtree groupe les corps lointains (s/d < θ) en multipôles — le mur O(N²) est franchi");
}

/* ============================================================
   CHAPITRE 16 — LABORATOIRE « Banc d'essai des EDO raides »
   y' = −λy : facteurs R(z), stabilité et séries y_k en échelle log.
   ============================================================ */

let lab16 = {
  pret: false,
  lamCurseur: null,
  nCurseur: null
};

/* === NOYAU LABO 16 — debut (extrait verbatim par tools/pont_labo16.py) === */

function facteurLab16(methode, z) {
  if (methode === "explicite") return 1.0 - z;
  if (methode === "rk4") {
    const z2 = z * z;
    return 1.0 - z + z2 / 2.0 - z2 * z / 6.0 + z2 * z2 / 24.0;
  }
  if (methode === "implicite") return 1.0 / (1.0 + z);
  return NaN;
}

function stableLab16(methode, z) {
  return Math.abs(facteurLab16(methode, z)) <= 1.0;
}

function serieLab16(lam, n, methode) {
  const dt = 1.0 / n;
  const z = lam * dt;
  const f = facteurLab16(methode, z);
  const ys = [1.0];
  let y = 1.0;
  for (let k = 1; k <= n; k++) {
    y *= f;
    ys.push(y);
  }
  return ys;
}

/* === NOYAU LABO 16 — fin === */

function ecranDeblocage16() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = "#5f6b7d"; ctx.font = "15px sans-serif"; ctx.textAlign = "center";
  ctx.fillText("Déblocage avec la leçon 3", w / 2, h / 2 - 8);
  ctx.fillText("« Banc d'essai des EDO raides » : explicite, RK4 et implicite face à z = λ·dt",
    w / 2, h / 2 + 16);
  ctx.textAlign = "left";
  el.cLabo.textContent =
    "Le laboratoire « Banc d'essai des EDO raides » est accessible dès la leçon 3. Traite d'abord les leçons 1 et 2.";
}

function initLabo16() {
  if (!$("inspecteur-16")) return;
  etat.labo16 = Object.assign({ lam: 50, n: 20 }, etat.labo16 || {});
  etat.labo16.lam = Math.min(100, Math.max(5, Math.round(+etat.labo16.lam || 50)));
  etat.labo16.n = Math.min(40, Math.max(8, Math.round(+etat.labo16.n || 20)));
  lab16.lamCurseur = $("lab16-lam");
  lab16.nCurseur = $("lab16-n");
  if (lab16.lamCurseur) lab16.lamCurseur.value = String(etat.labo16.lam);
  if (lab16.nCurseur) lab16.nCurseur.value = String(etat.labo16.n);

  function mettreAJourLabels() {
    const z = etat.labo16.lam * (1.0 / etat.labo16.n);
    $("v-lab16-lam").textContent = "λ = " + etat.labo16.lam;
    $("v-lab16-n").textContent = "n = " + etat.labo16.n + " · z = " + z.toFixed(3);
  }
  mettreAJourLabels();

  function onCurseur() {
    etat.labo16.lam = Math.min(100, Math.max(5, Math.round(+lab16.lamCurseur.value)));
    etat.labo16.n = Math.min(40, Math.max(8, Math.round(+lab16.nCurseur.value)));
    mettreAJourLabels();
    sauver();
    renduLab16();
  }
  if (lab16.lamCurseur) lab16.lamCurseur.addEventListener("input", onCurseur);
  if (lab16.nCurseur) lab16.nCurseur.addEventListener("input", onCurseur);

  Array.from(document.querySelectorAll("[data-lab16-preset]")).forEach((btn) => {
    btn.addEventListener("click", () => {
      const parts = btn.dataset.lab16Preset.split(",");
      etat.labo16.lam = Math.min(100, Math.max(5, Math.round(+parts[0] || 50)));
      etat.labo16.n = Math.min(40, Math.max(8, Math.round(+parts[1] || 20)));
      if (lab16.lamCurseur) lab16.lamCurseur.value = String(etat.labo16.lam);
      if (lab16.nCurseur) lab16.nCurseur.value = String(etat.labo16.n);
      mettreAJourLabels();
      sauver();
      renduLab16();
    });
  });

  lab16.pret = true;
}

function dessinerLab16() {
  if (!lab16.pret) return;
  if (!estDeverrouillee("l3")) {
    ecranDeblocage16();
    return;
  }
  renduLab16();
}

function renduLab16() {
  const w = el.canvas.width, h = el.canvas.height;
  ctx.fillStyle = FOND; ctx.fillRect(0, 0, w, h);

  const lam = etat.labo16.lam;
  const n = etat.labo16.n;
  const dt = 1.0 / n;
  const z = lam * dt;
  const methodes = [
    ["explicite", "explicite 1−z", "#ff8a5b"],
    ["rk4", "RK4", "#8fd0ff"],
    ["implicite", "implicite 1/(1+z)", "#46c07c"]
  ];

  const series = {};
  let minLog = Infinity, maxLog = -Infinity;
  for (let i = 0; i < methodes.length; i++) {
    const m = methodes[i][0];
    const ys = serieLab16(lam, n, m);
    series[m] = ys;
    for (let k = 0; k < ys.length; k++) {
      const a = Math.abs(ys[k]);
      if (a > 0) {
        const lg = Math.log10(a);
        if (lg < minLog) minLog = lg;
        if (lg > maxLog) maxLog = lg;
      }
    }
  }
  if (!isFinite(minLog)) { minLog = -1; maxLog = 1; }

  const lo = Math.max(-18, Math.min(-1, Math.floor(minLog)));
  const hi = Math.max(2, Math.ceil(maxLog));
  const xg = 52, yg = 24, lw = 398, lh = 352;

  /* grille et axes */
  const pasExp = (hi - lo <= 8) ? 1 : Math.ceil((hi - lo) / 6);
  ctx.font = "10px monospace";
  ctx.textAlign = "right";
  for (let e = lo; e <= hi; e += pasExp) {
    const y = yg + (hi - e) / (hi - lo) * lh;
    ctx.strokeStyle = "#1c2430";
    ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(xg, y); ctx.lineTo(xg + lw, y); ctx.stroke();
    ctx.fillStyle = "#5f6b7d";
    ctx.fillText("1e" + (e >= 0 ? "+" : "") + e, xg - 6, y + 3);
  }
  ctx.strokeStyle = "#3d4757";
  ctx.beginPath();
  ctx.moveTo(xg, yg); ctx.lineTo(xg, yg + lh); ctx.lineTo(xg + lw, yg + lh);
  ctx.stroke();

  /* seuil |y| = 1 */
  const y1 = yg + (hi - 0) / (hi - lo) * lh;
  ctx.strokeStyle = "rgba(207, 230, 255, 0.45)";
  ctx.setLineDash([5, 4]);
  ctx.beginPath(); ctx.moveTo(xg, y1); ctx.lineTo(xg + lw, y1); ctx.stroke();
  ctx.setLineDash([]);
  ctx.fillStyle = "#8fa3bf";
  ctx.textAlign = "left";
  ctx.fillText("|y| = 1 (seuil de stabilité)", xg + 6, y1 - 5);

  /* graduations en k */
  ctx.fillStyle = "#5f6b7d";
  ctx.textAlign = "center";
  ctx.fillText("k = 0", xg, yg + lh + 14);
  ctx.fillText("k = " + Math.round(n / 2), xg + lw / 2, yg + lh + 14);
  ctx.fillText("k = " + n, xg + lw, yg + lh + 14);
  ctx.textAlign = "left";
  ctx.fillStyle = "#8fa3bf";
  ctx.font = "11px sans-serif";
  ctx.fillText("|y_k| en échelle log₁₀ — y_k = R(z)^k", xg + 4, 15);

  /* courbes */
  for (let i = 0; i < methodes.length; i++) {
    const m = methodes[i][0];
    const couleur = methodes[i][2];
    const ys = series[m];
    ctx.strokeStyle = couleur;
    ctx.lineWidth = 2;
    ctx.beginPath();
    let premier = true;
    for (let k = 0; k < ys.length; k++) {
      const a = Math.abs(ys[k]);
      if (!(a > 0)) { premier = true; continue; }
      let lg = Math.log10(a);
      if (lg < lo) lg = lo;
      if (lg > hi) lg = hi;
      const x = xg + (k / n) * lw;
      const y = yg + (hi - lg) / (hi - lo) * lh;
      if (premier) { ctx.moveTo(x, y); premier = false; }
      else ctx.lineTo(x, y);
    }
    ctx.stroke();
    /* point final */
    const yf = ys[ys.length - 1];
    if (Math.abs(yf) > 0) {
      let lg = Math.log10(Math.abs(yf));
      if (lg < lo) lg = lo;
      if (lg > hi) lg = hi;
      const xf = xg + lw;
      const yfPix = yg + (hi - lg) / (hi - lo) * lh;
      ctx.fillStyle = couleur;
      ctx.beginPath(); ctx.arc(xf, yfPix, 3.5, 0, 2 * Math.PI); ctx.fill();
    }
  }

  /* légende */
  ctx.font = "11px sans-serif";
  for (let i = 0; i < methodes.length; i++) {
    const ly = 36 + i * 16;
    ctx.fillStyle = methodes[i][2];
    ctx.fillRect(xg + 300, ly - 7, 10, 3);
    ctx.fillStyle = "#cfe6ff";
    ctx.fillText(methodes[i][1], xg + 314, ly - 2);
  }

  /* --- panneau droit : facteurs, stabilité, suites --- */
  ctx.textAlign = "left";
  ctx.fillStyle = "#cfe6ff";
  ctx.font = "13px sans-serif";
  ctx.fillText("EDO raide y' = −λy", 470, 28);
  ctx.font = "12px sans-serif";
  ctx.fillStyle = "#8fa3bf";
  ctx.fillText("λ = " + lam + " · n = " + n + " · dt = " + dt.toFixed(4), 470, 48);
  ctx.fillText("z = λ·dt = " + z.toFixed(4), 470, 65);

  const exact = Math.exp(-lam);
  for (let i = 0; i < methodes.length; i++) {
    const m = methodes[i][0];
    const couleur = methodes[i][2];
    const yy = 92 + i * 82;
    const f = facteurLab16(m, z);
    const st = stableLab16(m, z);
    const yf = series[m][n];
    ctx.fillStyle = couleur;
    ctx.font = "12px sans-serif";
    ctx.fillText(methodes[i][1], 470, yy);
    ctx.fillStyle = "#cfe6ff";
    ctx.font = "11px monospace";
    ctx.fillText("R(z) = " + f.toPrecision(8), 470, yy + 16);
    ctx.fillStyle = st ? "#46c07c" : "#ff6b6b";
    ctx.fillText("stable : " + (st ? "OUI" : "NON"), 470, yy + 32);
    ctx.fillStyle = "#cfe6ff";
    ctx.fillText("y_fin = " + yf.toExponential(4), 470, yy + 48);
  }

  ctx.font = "11px sans-serif";
  ctx.fillStyle = "#5f6b7d";
  ctx.fillText("exact e^(−λ) = " + exact.toExponential(4), 470, 346);
  ctx.fillText("facteurs & compteurs EXACTS", 470, 364);
  ctx.fillText("aucun temps ancré", 470, 380);
  ctx.fillText("lo = " + lo + " · hi = " + hi, 470, 396);

  /* --- console pédagogique --- */
  const lignes = [];
  lignes.push("Banc d'essai des EDO raides · y' = −λy · λ = " + lam + " · n = " + n +
    " · dt = " + dt.toFixed(4) + " · z = " + z.toFixed(4));
  for (let i = 0; i < methodes.length; i++) {
    const m = methodes[i][0];
    lignes.push("  " + methodes[i][1] + " : R(z) = " + facteurLab16(m, z).toPrecision(10) +
      " · " + (stableLab16(m, z) ? "stable" : "INSTABLE") +
      " · y_fin = " + series[m][n].toExponential(6));
  }
  lignes.push("  solution exacte e^(−λ) = " + exact.toExponential(6) +
    " · aucun temps ancré, zéro graine");
  const sExp = stableLab16("explicite", z);
  const sRk4 = stableLab16("rk4", z);
  const sImp = stableLab16("implicite", z);
  lignes.push("  verdict : explicite " + (sExp ? "tient" : "explose") +
    ", RK4 " + (sRk4 ? "tient" : "explose") +
    ", implicite " + (sImp ? "tient toujours (inconditionnel)" : "?"));
  el.cLabo.textContent = lignes.join("\n");
}

init().catch((e) => {
  logSortie("Erreur de démarrage : " + e);
});
