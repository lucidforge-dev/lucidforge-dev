"""Remet à jour les versions des cartes et la liste « Sorti de la forge » du README.

Lancé chaque jour par .github/workflows/actualiser.yml, sans dépendance : il lit les
releases publiques de forgelab-dev par l'API de GitHub (avec GITHUB_TOKEN s'il est là).

Usage : python3 outils/actualiser.py
"""

import json
import os
import re
import urllib.request
from datetime import datetime
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
ORG = "forgelab-dev"
# Dépôt public → (nom affiché, carte SVG à tenir à jour).
PRODUITS = {
    "lfa-forgenet": ("ForgeNet", "carte-forgenet.svg"),
    "lucid_core_flutter": ("lucid_core_flutter", "carte-lucid-core.svg"),
}
NOMBRE = 5
PAR_PROJET = 3  # pour que chaque projet ait sa place dans la liste


def api(chemin):
    req = urllib.request.Request(f"https://api.github.com/{chemin}",
                                 headers={"Accept": "application/vnd.github+json"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def date_fr(iso):
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).strftime("%d/%m/%Y")


def releases(depot):
    return [r for r in api(f"repos/{ORG}/{depot}/releases?per_page=10") if not r["draft"]]


def remplacer(texte, ident, valeur):
    return re.sub(rf'(<text[^>]*id="{ident}"[^>]*>)[^<]*(</text>)', rf"\g<1>{valeur}\g<2>", texte)


toutes = []
for depot, (nom, carte) in PRODUITS.items():
    liste = releases(depot)
    toutes += [(r, nom) for r in liste[:PAR_PROJET]]
    if not liste:
        continue
    derniere = liste[0]
    statut = "ALPHA" if derniere["prerelease"] else "PUBLIÉE"
    chemin = RACINE / "assets" / carte
    svg = chemin.read_text()
    svg = remplacer(svg, "version", derniere["tag_name"])
    svg = remplacer(svg, "statut", f"{statut} · {date_fr(derniere['published_at'])}")
    chemin.write_text(svg)

toutes.sort(key=lambda x: x[0]["published_at"], reverse=True)
lignes = ["| Date | Projet | Version |", "| --- | --- | --- |"]
for r, nom in toutes[:NOMBRE]:
    etat = " (alpha)" if r["prerelease"] else ""
    lignes.append(f"| {date_fr(r['published_at'])} | {nom} | [{r['tag_name']}]({r['html_url']}){etat} |")

readme = RACINE / "README.md"
texte = readme.read_text()
texte = re.sub(r"(<!-- forge:sorties -->).*?(<!-- /forge:sorties -->)",
               lambda m: m.group(1) + "\n\n" + "\n".join(lignes) + "\n\n" + m.group(2), texte, flags=re.S)
readme.write_text(texte)
print("\n".join(lignes))
