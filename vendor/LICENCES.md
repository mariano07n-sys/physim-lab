# Composants tiers embarqués dans `vendor/`

Ces composants sont redistribués tels quels pour permettre à physim-lab de
fonctionner **hors-ligne**, sans CDN. Ils conservent leurs licences d'origine.

| Composant | Version | Fichiers | Licence | Source |
|---|---|---|---|---|
| Pyodide (noyau + stdlib Python WebAssembly) | 0.26.4 | `vendor/pyodide/pyodide.js`, `pyodide.asm.js`, `pyodide.asm.wasm`, `python_stdlib.zip`, `pyodide-lock.json` | Mozilla Public License 2.0 — voir `vendor/pyodide/LICENSE` | https://github.com/pyodide/pyodide |
| NumPy pour Pyodide (wheel wasm32) | 1.26.4 | `vendor/pyodide/numpy-1.26.4-cp312-cp312-pyodide_2024_0_wasm32.whl` | BSD-3-Clause — voir `vendor/pyodide/LICENSE.numpy.txt` | https://numpy.org / https://cdn.jsdelivr.net/pyodide/v0.26.4/full/ |
| KaTeX (rendu mathématique) | 0.16.11 | `vendor/katex/*` | MIT — voir `vendor/katex/LICENSE` | https://katex.org |

Empreinte SHA-256 du wheel NumPy embarqué :

```
4a2f5303a88a0747c5e6c80701e0ff4ff5667e487c0c9f9c73875e4d88f4cf9a
```

Pour régénérer `vendor/` : `python3 tools/preparer_vendor.py`.

Les autres composants tiers utilisés à la construction ou à l'exécution
(Electron, electron-builder) sont installés via `npm` et ne sont pas versionnés
dans `vendor/`.
