"""Dessine les visuels animés du profil GitHub de LucidForge Africa.

Tout est en SVG pur, animé en SMIL : GitHub affiche ces images sans script ni police
externe. Les textes fixes sont convertis en tracés (polices de la charte) ; les
versions des cartes restent du texte, que `actualiser.py` remet à jour chaque jour.

Le logo n'est jamais modifié : ni ses couleurs, ni ses proportions, ni l'ordre des pôles.

Usage : python3 outils/dessiner.py <dossier de la marque>
        (le dossier contient logos/ et sources/ avec les polices Inter et Instrument Serif)
Puis, pour alléger les fichiers sans toucher aux animations :
        for f in assets/{banniere,carte-forgenet,carte-lucid-core,poles,pied}.svg; do
          npx svgo@4 --config outils/svgo.config.cjs -i "$f" -o "$f"; done
        python3 outils/actualiser.py
"""

import random
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)

NUIT, NUIT2, LIGNE, OR, OR_DOUX = "#020617", "#0B1222", "#1E293B", "#D4A017", "#F0C355"
BLANC, GRIS, GRIS2 = "#F8FAFC", "#94A3B8", "#64748B"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

marque = Path(sys.argv[1])
sortie = Path(__file__).resolve().parent.parent / "assets"
INTER4 = marque / "sources/Inter-400.ttf"
INTER6 = marque / "sources/Inter-600.ttf"
SERIF = marque / "sources/InstrumentSerif-400.ttf"
_polices: dict[Path, TTFont] = {}


def police(chemin):
    if chemin not in _polices:
        _polices[chemin] = TTFont(chemin)
    return _polices[chemin]


def largeur(chemin, chaine, taille, espacement=0.0):
    f = police(chemin)
    cmap, hmtx = f.getBestCmap(), f["hmtx"]
    e = taille / f["head"].unitsPerEm
    return sum(hmtx[cmap[ord(c)]][0] * e + espacement for c in chaine) - espacement


def texte(chemin, chaine, taille, x, y, espacement=0.0, ancre="start"):
    """Un texte converti en un seul tracé."""
    f = police(chemin)
    cmap, glyphes, hmtx = f.getBestCmap(), f.getGlyphSet(), f["hmtx"]
    e = taille / f["head"].unitsPerEm
    l = largeur(chemin, chaine, taille, espacement)
    curseur = {"start": x, "middle": x - l / 2, "end": x - l}[ancre]
    pen = SVGPathPen(glyphes, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in chaine:
        nom = cmap[ord(c)]
        glyphes[nom].draw(TransformPen(pen, (e, 0, 0, -e, curseur, y)))
        curseur += hmtx[nom][0] * e + espacement
    return pen.getCommands()


def el(parent, tag, **attrs):
    e = ET.SubElement(parent, f"{{{NS}}}{tag}")
    for k, v in attrs.items():
        e.set(k.rstrip("_").replace("__", ":").replace("_", "-"), str(v))
    return e


def racine(w, h, titre):
    svg = ET.Element(f"{{{NS}}}svg", {"width": str(w), "height": str(h), "viewBox": f"0 0 {w} {h}", "role": "img"})
    el(svg, "title").text = titre
    return svg


def grille(defs, ident="grille", pas=40):
    g = el(defs, "pattern", id=ident, width=pas, height=pas, patternUnits="userSpaceOnUse")
    el(g, "path", d=f"M{pas} 0H0V{pas}", fill="none", stroke=LIGNE, stroke_width=1)


def degrade_or(defs, ident, vertical=False):
    g = el(defs, "linearGradient", id=ident, x1=0, y1=0, x2=0 if vertical else 1, y2=1 if vertical else 0)
    for off, op in (("0", 0), ("0.5", 0.6), ("1", 0)):
        el(g, "stop", offset=off, stop_color=OR, stop_opacity=op)


def anim(parent, attr, valeurs, duree, **autres):
    return el(parent, "animate", attributeName=attr, values=valeurs, dur=duree, **autres)


def ecrire(svg, nom):
    chemin = sortie / nom
    ET.ElementTree(svg).write(chemin, encoding="unicode", xml_declaration=False)
    print(f"{nom:28} {chemin.stat().st_size // 1024} Ko")


def symbole_forge():
    """Le symbole (enclume, flamme, pôles) du logo officiel, dans un carré de 1024."""
    logo = ET.parse(marque / "logos/principal/lfa-poles-largeur-pour-fond-sombre.svg").getroot()
    enfants = [c for c in logo if not c.tag.endswith("title")]
    return logo, enfants


# ---------------------------------------------------------------- bannière

def banniere():
    W, H = 1600, 520
    logo, (symbole, mot_lucidforge, mot_africa, trait_g, trait_d) = symbole_forge()
    enclume, flamme, poles = list(symbole)

    svg = racine(W, H, "LucidForge Africa : sécurité et souveraineté numérique, depuis Cotonou, Bénin")
    defs = el(svg, "defs")
    grille(defs)
    halo = el(defs, "radialGradient", id="halo")
    for off, op in (("0", 0.55), ("0.45", 0.12), ("1", 0)):
        el(halo, "stop", offset=off, stop_color=OR, stop_opacity=op)
    degrade_or(defs, "balayage")
    fondu = el(defs, "linearGradient", id="fondu", x1=0, y1=0, x2=0, y2=1)
    el(fondu, "stop", offset="0", stop_color=NUIT, stop_opacity=0)
    el(fondu, "stop", offset="1", stop_color=NUIT, stop_opacity=1)
    cadre = el(defs, "clipPath", id="cadre")
    el(cadre, "path", d=f"M0 0H{W - 40}L{W} 40V{H}H40L0 {H - 40}Z")

    scene = el(svg, "g", clip_path="url(#cadre)")
    el(scene, "rect", width=W, height=H, fill=NUIT)
    el(scene, "rect", width=W, height=H, fill="url(#grille)", opacity=0.55)
    el(scene, "rect", y=H - 200, width=W, height=200, fill="url(#fondu)")
    ligne = el(scene, "rect", x=0, y=-2, width=W, height=2, fill="url(#balayage)", opacity=0.35)
    anim(ligne, "y", f"-2;{H}", "7s", repeatCount="indefinite")

    # Crochets dorés, comme sur le site.
    for d in (f"M{W - 120} 20H{W - 60}", f"M20 {H - 60}V{H - 20}H80"):
        el(svg, "path", d=d, fill="none", stroke=OR, stroke_width=3)

    s = 0.45
    logo_g = el(scene, "g", transform=f"translate({(W - 2753 * s) / 2:.1f},44) scale({s})")
    sym = el(logo_g, "g", transform=symbole.get("transform"))
    cx, cy = 515.69, 577.74
    h = el(sym, "circle", cx=cx, cy=cy - 150, r=330, fill="url(#halo)")
    anim(h, "opacity", "0.75;1;0.8;1;0.75", "3.2s", repeatCount="indefinite")

    rnd = random.Random(17)
    for _ in range(16):
        x0, dx = cx + rnd.uniform(-60, 60), rnd.uniform(-90, 90)
        duree, debut, r = rnd.uniform(3.2, 6.0), rnd.uniform(0, 6), rnd.uniform(6, 11)
        b = el(sym, "circle", cx=f"{x0:.1f}", cy=cy - 120, r=f"{r:.1f}", fill=OR, opacity=0)
        commun = dict(begin=f"{debut:.2f}s", repeatCount="indefinite")
        anim(b, "cy", f"{cy - 120};{cy - 520}", f"{duree:.2f}s", **commun)
        anim(b, "cx", f"{x0:.1f};{x0 + dx:.1f}", f"{duree:.2f}s", **commun)
        anim(b, "opacity", "0;0.9;0.6;0", f"{duree:.2f}s", keyTimes="0;0.15;0.6;1", **commun)

    sym.append(enclume)
    f1 = el(sym, "g", transform=f"translate({cx} {cy})")
    f2 = el(f1, "g")
    el(f2, "animateTransform", attributeName="transform", type="scale",
       values="1 1;1.035 0.97;0.975 1.045;1.02 0.985;1 1", dur="1.8s", repeatCount="indefinite")
    el(f2, "g", transform=f"translate({-cx} {-cy})").append(flamme)

    centres = [(220.00, 512.60), (259.07, 314.74), (414.84, 186.72),
               (616.53, 186.72), (772.30, 314.74), (811.37, 512.60)]
    poles_g = el(sym, "g", fill=poles.get("fill"))
    for i, pole in enumerate(list(poles)[: len(centres)]):
        env = el(poles_g, "g")
        t0 = 0.4 + i * 0.28
        anim(env, "opacity", "0;0;1", f"{t0 + 0.6:.2f}s", keyTimes=f"0;{t0 / (t0 + 0.6):.3f};1", fill="freeze")
        flotte = el(env, "g")
        el(flotte, "animateTransform", attributeName="transform", type="translate",
           values="0 0;0 -10;0 0", dur="4.5s", begin=f"{i * 0.45:.2f}s", repeatCount="indefinite")
        flotte.append(pole)

    nom = el(logo_g, "g")
    anim(nom, "opacity", "0;0;1", "1.4s", keyTimes="0;0.3;1", fill="freeze")
    el(nom, "animateTransform", attributeName="transform", type="translate",
       values="40 0;40 0;0 0", keyTimes="0;0.3;1", dur="1.4s", fill="freeze")
    nom.append(mot_lucidforge)
    nom.append(mot_africa)
    for trait, depuis_droite in ((trait_g, True), (trait_d, False)):
        x, w = float(trait.get("x")), float(trait.get("width"))
        anim(trait, "width", f"0;0;{w}", "2s", keyTimes="0;0.55;1", fill="freeze")
        if depuis_droite:
            anim(trait, "x", f"{x + w};{x + w};{x}", "2s", keyTimes="0;0.55;1", fill="freeze")
        nom.append(trait)

    acc = el(scene, "g")
    anim(acc, "opacity", "0;0;1", "2.6s", keyTimes="0;0.6;1", fill="freeze")
    el(acc, "path", d=texte(INTER6, "SÉCURITÉ ET SOUVERAINETÉ NUMÉRIQUE, DEPUIS COTONOU", 21, W / 2, 432,
                            espacement=4.2, ancre="middle"), fill=OR)
    el(acc, "path", d=texte(INTER4, "Audit de sécurité  ·  Plateformes sur mesure  ·  Outils open source",
                            26, W / 2, 474, ancre="middle"), fill=GRIS)
    ecrire(svg, "banniere.svg")


# ---------------------------------------------------------------- cartes produits

def carte(fichier, etiquette, titre, lignes, commande, version, statut):
    W, H = 800, 360
    svg = racine(W, H, f"{titre} : {' '.join(lignes)} Dernière version {version}.")
    defs = el(svg, "defs")
    grille(defs, pas=32)
    degrade_or(defs, "scan", vertical=True)
    cadre = el(defs, "clipPath", id="cadre")
    forme = f"M0 0H{W - 34}L{W} 34V{H}H34L0 {H - 34}Z"
    el(cadre, "path", d=forme)

    g = el(svg, "g", clip_path="url(#cadre)")
    el(g, "rect", width=W, height=H, fill=NUIT)
    el(g, "rect", width=W, height=H, fill="url(#grille)", opacity=0.6)
    scan = el(g, "rect", x=0, y=-60, width=W, height=60, fill="url(#scan)", opacity=0.12)
    anim(scan, "y", f"-60;{H}", "5s", repeatCount="indefinite")
    el(svg, "path", d=forme, fill="none", stroke=LIGNE, stroke_width=2)
    for d in (f"M{W - 70} 14H{W - 30}", f"M14 {H - 30}V{H - 14}H54"):
        el(svg, "path", d=d, fill="none", stroke=OR, stroke_width=2.5)

    el(svg, "path", d=texte(INTER6, etiquette, 14, 44, 58, espacement=2.8), fill=OR)
    el(svg, "path", d=texte(SERIF, titre, 60, 42, 124), fill=BLANC)
    for i, l in enumerate(lignes):
        el(svg, "path", d=texte(INTER4, l, 19, 44, 170 + i * 29), fill=GRIS)

    # Version : texte réel, remplacé chaque jour par actualiser.py.
    el(svg, "path", d=texte(INTER6, "DERNIÈRE VERSION", 12, W - 44, 52, espacement=2.4, ancre="end"), fill=GRIS2)
    v = el(svg, "text", id="version", x=W - 62, y=96, fill=BLANC, font_family=MONO, font_size=34,
           font_weight=700, text_anchor="end")
    v.text = version
    curseur = el(svg, "rect", x=W - 56, y=70, width=14, height=30, fill=OR)
    anim(curseur, "opacity", "1;1;0;0", "1.1s", keyTimes="0;0.5;0.5;1", repeatCount="indefinite")
    st = el(svg, "text", id="statut", x=W - 44, y=124, fill=OR_DOUX, font_family=MONO, font_size=14,
            letter_spacing=1, text_anchor="end")
    st.text = statut

    # Ligne de commande, tapée lettre par lettre puis gardée.
    y = H - 56
    el(svg, "rect", x=28, y=y - 32, width=W - 56, height=48, fill=NUIT2, stroke=LIGNE)
    el(svg, "text", x=46, y=y, fill=OR, font_family=MONO, font_size=17).text = "$"
    cmd_clip = el(defs, "clipPath", id="tape")
    r = el(cmd_clip, "rect", x=66, y=y - 30, width=0, height=44)
    anim(r, "width", f"0;{W - 110}", "2.4s", begin="0.6s", fill="freeze")
    el(svg, "text", x=66, y=y, fill="#CBD5E1", font_family=MONO, font_size=17,
       clip_path="url(#tape)").text = commande
    ecrire(svg, fichier)


# ---------------------------------------------------------------- bande des pôles

POLES = [
    ("lf-general", "Direction générale", "ACTIF", True),
    ("lf-forgelab", "ForgeLab", "ACTIF", True),
    ("lf-gaming", "Gaming", "EN PRÉPARATION", False),
    ("lf-environment", "Environnement", "EN VEILLE", False),
    ("lf-biologie", "Biologie et santé", "EN PRÉPARATION", False),
    ("lf-esc", "Économie de l'expérience", "EN VEILLE", False),
]


def bande_poles():
    W, H = 1600, 330
    svg = racine(W, H, "Les six pôles de LucidForge Africa : " + ", ".join(
        f"{n} ({s.lower()})" for _, n, s, _ in POLES) + ".")
    defs = el(svg, "defs")
    grille(defs)
    halo = el(defs, "radialGradient", id="halo")
    for off, op in (("0", 0.45), ("1", 0)):
        el(halo, "stop", offset=off, stop_color=OR, stop_opacity=op)
    cadre = el(defs, "clipPath", id="cadre")
    forme = f"M0 0H{W - 40}L{W} 40V{H}H40L0 {H - 40}Z"
    el(cadre, "path", d=forme)
    g = el(svg, "g", clip_path="url(#cadre)")
    el(g, "rect", width=W, height=H, fill=NUIT)
    el(g, "rect", width=W, height=H, fill="url(#grille)", opacity=0.45)
    el(svg, "path", d=forme, fill="none", stroke=LIGNE, stroke_width=2)

    col = W / 6
    cy, taille = 118, 120
    # Le fil qui relie les pôles, parcouru par une impulsion dorée.
    el(g, "path", d=f"M{col / 2} {cy}H{W - col / 2}", stroke=LIGNE, stroke_width=2)
    fil = el(g, "path", d=f"M{col / 2} {cy}H{W - col / 2}", stroke=OR, stroke_width=2,
             stroke_dasharray="60 1400", opacity=0.9)
    anim(fil, "stroke-dashoffset", f"0;-{W}", "4s", repeatCount="indefinite")

    for i, (code, nom, statut, actif) in enumerate(POLES):
        x = col * i + col / 2
        source = ET.parse(marque / f"logos/poles/lfa-pole-{i + 1}-{code}-pour-fond-sombre.svg").getroot()
        bloc = el(g, "g", opacity=0)
        anim(bloc, "opacity", "0;1", "0.6s", begin=f"{0.3 + i * 0.25:.2f}s", fill="freeze")
        if actif:
            h = el(bloc, "circle", cx=x, cy=cy, r=95, fill="url(#halo)")
            anim(h, "opacity", "0.5;1;0.5", "3s", begin=f"{i * 0.6}s", repeatCount="indefinite")
        el(bloc, "circle", cx=x, cy=cy, r=72, fill=NUIT, stroke=OR if actif else LIGNE, stroke_width=2)
        icone = el(bloc, "g", transform=f"translate({x - taille / 2} {cy - taille / 2}) scale({taille / 1024})",
                   opacity=1 if actif else 0.5)
        for enfant in source:
            if not enfant.tag.endswith("title"):
                icone.append(enfant)
        el(bloc, "path", d=texte(INTER6, f"0{i + 1}", 13, x, 228, espacement=2, ancre="middle"), fill=OR)
        t = 21 if largeur(INTER6, nom, 21) < col - 24 else 21 * (col - 24) / largeur(INTER6, nom, 21)
        el(bloc, "path", d=texte(INTER6, nom, t, x, 260, ancre="middle"), fill=BLANC)
        el(bloc, "path", d=texte(INTER6, statut, 12, x + 8, 292, espacement=2, ancre="middle"),
           fill=OR if actif else GRIS2)
        dx = x + 8 - largeur(INTER6, statut, 12, 2) / 2 - 14
        point = el(bloc, "rect", x=dx - 4, y=284, width=8, height=8, fill=OR if actif else GRIS2,
                   transform=f"rotate(45 {dx} 288)")
        if actif:
            anim(point, "opacity", "1;0.2;1", "1.6s", repeatCount="indefinite")
    ecrire(svg, "poles.svg")


# ---------------------------------------------------------------- pied dessiné

def pied():
    W, H = 1600, 256
    svg = racine(W, H, "Forgé à Cotonou, Bénin, depuis 2026.")
    defs = el(svg, "defs")
    halo = el(defs, "radialGradient", id="halo")
    for off, op in (("0", 0.5), ("1", 0)):
        el(halo, "stop", offset=off, stop_color=OR, stop_opacity=op)
    cx, cy = W / 2, 92
    
    # Deux traits d'or tirés depuis les bords jusqu'à l'enclume.
    for x0, x1 in ((40, cx - 110), (W - 40, cx + 110)):
        l = abs(x1 - x0)
        t = el(svg, "path", d=f"M{x0} {cy + 40}H{x1}", stroke=OR, stroke_width=2, stroke_dasharray=l,
               stroke_dashoffset=l)
        anim(t, "stroke-dashoffset", f"{l};0", "1.8s", fill="freeze")
        p = el(svg, "rect", x=x0 - 4 if x0 < cx else x0 - 4, y=cy + 36, width=8, height=8, fill=OR,
               transform=f"rotate(45 {x0} {cy + 40})")
        anim(p, "opacity", "1;0.3;1", "2.4s", repeatCount="indefinite")

    h = el(svg, "circle", cx=cx, cy=cy, r=110, fill="url(#halo)", opacity=0)
    anim(h, "opacity", "0;0;1", "2s", keyTimes="0;0.7;1", fill="freeze")
    logo = ET.parse(Path(__file__).resolve().parent / "forge.svg").getroot()
    s = 190 / 1024
    sym = el(svg, "g", transform=f"translate({cx - 95} {cy - 105}) scale({s})", opacity=0)
    anim(sym, "opacity", "0;0;1", "2s", keyTimes="0;0.75;1", fill="freeze")
    for enfant in logo:
        sym.append(enfant)

    rnd = random.Random(5)
    for _ in range(10):
        x0 = cx + rnd.uniform(-14, 14)
        duree, debut = rnd.uniform(2.5, 4.5), rnd.uniform(2, 6)
        b = el(svg, "circle", cx=f"{x0:.1f}", cy=cy - 20, r=f"{rnd.uniform(1.5, 3):.1f}", fill=OR, opacity=0)
        commun = dict(begin=f"{debut:.2f}s", repeatCount="indefinite")
        anim(b, "cy", f"{cy - 20};{cy - 110}", f"{duree:.2f}s", **commun)
        anim(b, "cx", f"{x0:.1f};{x0 + rnd.uniform(-30, 30):.1f}", f"{duree:.2f}s", **commun)
        anim(b, "opacity", "0;0.9;0", f"{duree:.2f}s", **commun)

    txt = el(svg, "g", opacity=0)
    anim(txt, "opacity", "0;0;1", "2.6s", keyTimes="0;0.75;1", fill="freeze")
    el(txt, "path", d=texte(INTER6, "FORGÉ À COTONOU, BÉNIN  ·  DEPUIS 2026", 15, cx, 196, espacement=3.6,
                            ancre="middle"), fill=OR)
    el(txt, "path", d=texte(SERIF, "Vos données restent chez vous.", 26, cx, 230, ancre="middle"), fill=GRIS)
    ecrire(svg, "pied.svg")


banniere()
carte("carte-forgenet.svg", "OPEN SOURCE  ·  APACHE 2.0", "ForgeNet",
      ["Votre cloud, sur votre serveur : installer, mettre en ligne",
       "et surveiller ses applications sur Debian ou Ubuntu,",
       "sans passer par un cloud étranger."],
      "sudo bash install.sh --domain forgenet.exemple.org", "v0.17.0", "ALPHA · 18/12/2026")
carte("carte-lucid-core.svg", "OPEN SOURCE  ·  APACHE 2.0", "lucid_core_flutter",
      ["Le socle de nos applications Flutter : client d'API,",
       "connexion, stockage chiffré, thèmes et composants",
       "d'interface, en un seul paquet."],
      "flutter pub add lucid_core_flutter", "v0.10.0", "PUBLIÉE · 12/11/2026")
bande_poles()
pied()
