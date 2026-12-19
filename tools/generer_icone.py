#!/usr/bin/env python3
"""Génère les icônes de l'application desktop (PNG multi-tailles + ICO).

Usage : python3 tools/generer_icone.py
Sortie : build/icon.png, build/icon.ico, build/icons/{16..512}.png
Dépendance : Pillow.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math

RACINE = Path(__file__).resolve().parent.parent
BUILD = RACINE / "build"
ICONES = BUILD / "icons"
ICONES.mkdir(parents=True, exist_ok=True)

S = 1024  # rendu en grand puis réduction antialiasing


def melange(c1, c2, t):
    return tuple(round(a + (b - a) * t) for a, b in zip(c1, c2))


def dessiner():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # Fond arrondi avec dégradé vertical sombre.
    fond = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fond)
    for y in range(S):
        c = melange((11, 18, 32), (22, 38, 64), y / (S - 1))
        fd.line([(0, y), (S, y)], fill=c + (255,))
    masque = Image.new("L", (S, S), 0)
    ImageDraw.Draw(masque).rounded_rectangle([36, 36, S - 36, S - 36], radius=210, fill=255)
    img.paste(fond, (0, 0), masque)
    d = ImageDraw.Draw(img)

    # Liseré et grille discrète.
    d.rounded_rectangle([36, 36, S - 36, S - 36], radius=210, outline=(70, 100, 142, 255), width=14)
    for i in range(1, 8):
        x = 36 + (S - 72) * i / 8
        y = 36 + (S - 72) * i / 8
        d.line([(x, 80), (x, S - 80)], fill=(111, 183, 255, 28), width=4)
        d.line([(80, y), (S - 80, y)], fill=(111, 183, 255, 28), width=4)

    # Axes.
    d.line([(120, S // 2), (S - 120, S // 2)], fill=(174, 183, 198, 180), width=8)
    d.line([(S // 2, 120), (S // 2, S - 120)], fill=(174, 183, 198, 180), width=8)

    # Onde lumineuse (série de Gaussiennes pour un trait lisse).
    for brume, alpha, largeur in [(38, 55, 46), (14, 190, 22), (0, 255, 14)]:
        couche = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        cd = ImageDraw.Draw(couche)
        pts = []
        for i in range(0, 241):
            x = 130 + (S - 260) * i / 240
            u = (x - S / 2) / (S / 2)
            y = S / 2 - 195 * math.sin(2.35 * math.pi * u) * math.exp(-0.42 * u * u)
            pts.append((x, y))
        cd.line(pts, fill=(111, 183, 255, alpha), width=largeur, joint="curve")
        if brume:
            couche = couche.filter(ImageFilter.GaussianBlur(brume))
        img.alpha_composite(couche)

    # Courbe secondaire (décroissance / énergie), en vert.
    pts2 = []
    for i in range(0, 181):
        x = 170 + (S - 340) * i / 180
        u = (x - S / 2) / (S / 2)
        y = S / 2 + 290 * math.exp(-3.1 * abs(u)) * math.cos(1.6 * math.pi * u)
        pts2.append((x, y))
    d.line(pts2, fill=(70, 192, 124, 235), width=16, joint="curve")

    # Symbole psi.
    try:
        police = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 410)
    except OSError:
        police = ImageFont.load_default()
    texte = "ψ"
    bbox = d.textbbox((0, 0), texte, font=police)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text((S - 170 - tw - bbox[0], 150 - bbox[1]), texte, font=police, fill=(233, 237, 245, 245))
    # Petits points (mesure / échantillons).
    for x, y, c in [(205, 270, (255, 165, 95)), (S - 215, S - 250, (255, 165, 95)), (230, S - 230, (159, 208, 255))]:
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=c + (255,))

    return img


def main():
    grand = dessiner()
    grand.resize((512, 512), Image.LANCZOS).save(BUILD / "icon.png")
    tailles = [16, 24, 32, 48, 64, 128, 256, 512]
    for t in tailles:
        grand.resize((t, t), Image.LANCZOS).save(ICONES / f"{t}x{t}.png")
    # ICO multi-résolutions (Windows).
    ico_sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    grand.resize((256, 256), Image.LANCZOS).save(BUILD / "icon.ico", format="ICO", sizes=ico_sizes)
    print("Icônes générées :", BUILD / "icon.png", BUILD / "icon.ico", ICONES)


if __name__ == "__main__":
    main()
