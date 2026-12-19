#!/usr/bin/env python3
"""Prépare les dépendances embarquées hors-ligne dans vendor/.

- Pyodide 0.26.4 (noyau WebAssembly + stdlib Python)
- NumPy 1.26.4 pour Pyodide (wheel wasm32, empreinte SHA-256 vérifiée)
- KaTeX 0.16.11 (CSS, JS, polices, extension auto-render)

Usage : python3 tools/preparer_vendor.py
Aucune dépendance Python externe (urllib, tarfile, zipfile, hashlib).
"""
from __future__ import annotations

import hashlib
import io
import shutil
import tarfile
import urllib.request
import zipfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
VENDOR = RACINE / "vendor"
PYODIDE_VERSION = "0.26.4"
KATEX_VERSION = "0.16.11"
NUMPY_FICHIER = "numpy-1.26.4-cp312-cp312-pyodide_2024_0_wasm32.whl"
NUMPY_SHA256 = "4a2f5303a88a0747c5e6c80701e0ff4ff5667e487c0c9f9c73875e4d88f4cf9a"
URL_PYODIDE = f"https://registry.npmjs.org/pyodide/-/pyodide-{PYODIDE_VERSION}.tgz"
URL_KATEX = f"https://registry.npmjs.org/katex/-/katex-{KATEX_VERSION}.tgz"
URL_NUMPY = (
    f"https://cdn.jsdelivr.net/pyodide/v{PYODIDE_VERSION}/full/{NUMPY_FICHIER}"
)
URL_LICENCE_PYODIDE = (
    f"https://raw.githubusercontent.com/pyodide/pyodide/{PYODIDE_VERSION}/LICENSE"
)
FICHIERS_PYODIDE = {
    "pyodide.js",
    "pyodide.asm.js",
    "pyodide.asm.wasm",
    "python_stdlib.zip",
    "pyodide-lock.json",
    "package.json",
}


def telecharger(url: str) -> bytes:
    print(f"  ↓ {url}")
    with urllib.request.urlopen(url, timeout=120) as reponse:
        return reponse.read()


def extraire_tar_gz(donnees: bytes, destination: Path, garder) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(donnees), mode="r:gz") as archive:
        for membre in archive.getmembers():
            if not membre.isfile() or not membre.name.startswith("package/"):
                continue
            rel = membre.name[len("package/"):]
            if not garder(rel):
                continue
            cible = (destination / rel).resolve()
            if destination.resolve() not in cible.parents and cible != destination.resolve():
                raise RuntimeError(f"chemin refusé : {rel}")
            cible.parent.mkdir(parents=True, exist_ok=True)
            source = archive.extractfile(membre)
            if source is not None:
                cible.write_bytes(source.read())


def main() -> None:
    dest_pyodide = VENDOR / "pyodide"
    dest_katex = VENDOR / "katex"
    for dossier in (dest_pyodide, dest_katex):
        if dossier.exists():
            shutil.rmtree(dossier)
        dossier.mkdir(parents=True)

    print(f"Pyodide {PYODIDE_VERSION} :")
    extraire_tar_gz(
        telecharger(URL_PYODIDE),
        dest_pyodide,
        lambda rel: rel in FICHIERS_PYODIDE,
    )
    (dest_pyodide / "LICENSE").write_bytes(telecharger(URL_LICENCE_PYODIDE))

    print(f"NumPy 1.26.4 (wheel Pyodide) :")
    wheel = telecharger(URL_NUMPY)
    empreinte = hashlib.sha256(wheel).hexdigest()
    if empreinte != NUMPY_SHA256:
        raise RuntimeError(f"SHA-256 du wheel NumPy inattendu : {empreinte}")
    (dest_pyodide / NUMPY_FICHIER).write_bytes(wheel)
    with zipfile.ZipFile(io.BytesIO(wheel)) as zf:
        for nom in zf.namelist():
            if nom.endswith("numpy-1.26.4.dist-info/LICENSE.txt"):
                (dest_pyodide / "LICENSE.numpy.txt").write_bytes(zf.read(nom))
                break

    print(f"KaTeX {KATEX_VERSION} :")
    extraire_tar_gz(
        telecharger(URL_KATEX),
        dest_katex,
        lambda rel: rel == "LICENSE" or rel.startswith("dist/"),
    )
    # Aplatit dist/ dans vendor/katex/ (les chemins de app/index.html restent ../vendor/katex/...).
    dist = dest_katex / "dist"
    if dist.is_dir():
        for element in list(dist.iterdir()):
            cible = dest_katex / element.name
            if cible.exists():
                if cible.is_dir():
                    shutil.rmtree(cible)
                else:
                    cible.unlink()
            element.rename(cible)
        dist.rmdir()

    print("vendor/ prêt :", dest_pyodide, "et", dest_katex)


if __name__ == "__main__":
    main()
