"""Remet à jour les versions des cartes et le tableau « Sorti de la forge » du README :
la dernière version de chaque projet, avec un lien vers toutes les autres.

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
    toutes += [(r, nom) for r in liste[:1]]
    if not liste:
        continue
    derniere = liste[0]
    statut = "ALPHA" if derniere["prerelease"] else "PUBLIÉE"
    chemin = RACINE / "assets" / carte
    svg = chemin.read_text()
    svg = remplacer(svg, "version", derniere["tag_name"])
    svg = remplacer(svg, "statut", f"{statut} · {date_fr(derniere['published_at'])}")
    chemin.write_text(svg)

lignes = ["| Projet | Dernière version | Date | Historique |", "| --- | --- | --- | --- |"]
for depot, (nom, _) in PRODUITS.items():
    derniere = next((r for r, n in toutes if n == nom), None)
    if not derniere:
        continue
    etat = " (alpha)" if derniere["prerelease"] else ""
    lignes.append(f"| {nom} | [{derniere['tag_name']}]({derniere['html_url']}){etat} "
                  f"| {date_fr(derniere['published_at'])} "
                  f"| [Toutes les versions](https://github.com/{ORG}/{depot}/releases) |")

readme = RACINE / "README.md"
texte = readme.read_text()
texte = re.sub(r"(<!-- forge:sorties -->).*?(<!-- /forge:sorties -->)",
               lambda m: m.group(1) + "\n\n" + "\n".join(lignes) + "\n\n" + m.group(2), texte, flags=re.S)
readme.write_text(texte)
print("\n".join(lignes))
