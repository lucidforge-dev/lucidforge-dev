<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/lfa-poles-largeur-pour-fond-sombre.svg">
    <img src="assets/lfa-poles-largeur-pour-fond-clair.svg" width="520" alt="LucidForge Africa">
  </picture>
</p>

<p align="center"><b>Studio numérique à Cotonou, Bénin.</b></p>

LucidForge Africa est un studio numérique fondé à Cotonou en 2026. Nous concevons des plateformes web, nous les mettons en ligne et nous les faisons tourner jour après jour. Avec [ForgeLab](https://github.com/forgelab-dev), notre laboratoire open source, nous construisons des outils libres pour héberger ses services et ses données sur ses propres serveurs.

<sub>*LucidForge Africa is a digital studio based in Cotonou, Benin. We design, launch and run web platforms, and through ForgeLab, our open-source lab, we build free tools that let people host their services and keep their data on their own servers.*</sub>

## ForgeNet : votre cloud, sur votre serveur

[![Version](https://img.shields.io/github/v/release/forgelab-dev/lfa-forgenet?include_prereleases&label=alpha&color=orange)](https://github.com/forgelab-dev/lfa-forgenet/releases) [![Licence](https://img.shields.io/badge/licence-Apache%202.0-blue)](https://github.com/forgelab-dev/lfa-forgenet/blob/main/LICENSE)

Un tableau de bord pour installer, mettre en ligne et surveiller ses applications sur son propre serveur Debian ou Ubuntu, sans passer par un cloud étranger.

<p>
  <a href="https://github.com/forgelab-dev/lfa-forgenet"><img src="https://raw.githubusercontent.com/forgelab-dev/lfa-forgenet/main/docs/media/demo.gif" width="760" alt="Démonstration de ForgeNet sur un serveur de test : connexion, déploiement d'une application suivi en direct, puis écran Surveillance"></a>
</p>

- Installation en une commande, avec des images signées.
- Déploiement d'applications Docker Compose, suivi en direct avec son journal.
- Catalogue de sept applications : PostgreSQL, MySQL, Valkey, Gitea, RustFS, Adminer et Uptime Kuma.
- Un domaine par service, avec un certificat HTTPS obtenu et renouvelé tout seul.
- Surveillance du serveur et de chaque conteneur, comptes d'équipe, rôles et journal d'audit.
- Mises à jour en un clic, avec retour automatique à la version précédente en cas d'échec.

ForgeNet est en alpha : à essayer sur un serveur de test, pas encore en production.

[Site](https://forgenet.lucidforgeafrica.com) · [Installation](https://github.com/forgelab-dev/lfa-forgenet#-installation) · [Code](https://github.com/forgelab-dev/lfa-forgenet)

## lucid_core_flutter : le socle de nos applications Flutter

[![pub.dev](https://img.shields.io/pub/v/lucid_core_flutter)](https://pub.dev/packages/lucid_core_flutter) [![Licence](https://img.shields.io/badge/licence-Apache%202.0-blue)](https://github.com/forgelab-dev/lucid_core_flutter/blob/master/LICENSE)

Ce qu'on finit par réécrire dans chaque application Flutter, réuni dans un seul paquet : client d'API avec cache et nouvelles tentatives, connexion par Firebase ou Supabase, stockage chiffré, thèmes clair et sombre, composants d'interface et textes en français.

```bash
flutter pub add lucid_core_flutter
```

## Nos réalisations

### [ProdPlus](https://prodplus.lucidforgeafrica.com), pour CCS Production

La plateforme de streaming des films et séries de CCS Production, au Bénin : catalogue avec bandes-annonces, achat à l'unité, pass ou abonnement, paiement par Mobile Money ou par carte, une page par talent et une application qui s'installe depuis le navigateur. En production depuis octobre 2026.

<p>
  <a href="https://lucidforgeafrica.com/realisations/prodplus/"><img src="assets/prodplus-accueil.jpg" width="760" alt="L'accueil de ProdPlus"></a>
</p>

### [SetKër](https://setker.uno), pour Kër Digital

À Dakar, une plateforme qui met en relation des familles ou des entreprises avec des ménagères au dossier vérifié (identité, casier, entretien). Un superviseur suit chaque mise en relation, les réclamations et les paiements Wave, depuis l'outil complet de l'équipe.

<p>
  <a href="https://lucidforgeafrica.com/realisations/setker/"><img src="assets/setker-accueil.jpg" width="760" alt="L'accueil de SetKër"></a>
</p>

Nous savons aussi faire des boutiques en ligne au nom du commerçant, sans commission sur ses ventes : voir la [boutique de démonstration](https://wfb.lucidforgeafrica.com) (produits et commandes fictifs).

## Ce qui nous guide

- **La souveraineté numérique** : les données et les outils d'un client lui appartiennent. Une plateforme et une base par client, exportables, jamais revendues.
- **La rigueur** : chaque livraison est vérifiée sur téléphone et sur ordinateur, et chaque changement important passe d'abord par un site de recette.
- **L'ancrage local** : Mobile Money, WhatsApp, connexion mobile. Nous construisons pour la façon dont on achète et travaille ici.

**La méthode ForgeLab** : un résultat testable en 90 jours au plus, du travail livré chaque vendredi, et des ingénieurs évalués sur les 3C (compétence, caractère, célérité).

## Notre vision : six pôles

Dans notre logo, l'enclume et la flamme sont la maison ; les six objets autour du feu sont les pôles que nous voulons construire. Aujourd'hui, ForgeLab porte nos produits ; les autres pôles sont en préparation.

<table>
<tr>
<td width="72"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/poles/lfa-pole-1-lf-general-pour-fond-sombre.svg"><img src="assets/poles/lfa-pole-1-lf-general-pour-fond-clair.svg" width="56" alt=""></picture></td>
<td><b>Direction générale</b><br>Stratégie, finances, équipe et coordination de la maison</td>
</tr>
<tr>
<td width="72"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/poles/lfa-pole-2-lf-forgelab-pour-fond-sombre.svg"><img src="assets/poles/lfa-pole-2-lf-forgelab-pour-fond-clair.svg" width="56" alt=""></picture></td>
<td><b>ForgeLab</b><br>Laboratoire d'innovation : recherche, développement et open source</td>
</tr>
<tr>
<td width="72"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/poles/lfa-pole-3-lf-gaming-pour-fond-sombre.svg"><img src="assets/poles/lfa-pole-3-lf-gaming-pour-fond-clair.svg" width="56" alt=""></picture></td>
<td><b>Gaming</b><br>Jeux vidéo, expériences interactives et éducation ludique</td>
</tr>
<tr>
<td width="72"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/poles/lfa-pole-4-lf-environment-pour-fond-sombre.svg"><img src="assets/poles/lfa-pole-4-lf-environment-pour-fond-clair.svg" width="56" alt=""></picture></td>
<td><b>Environnement</b><br>Low-tech, énergies renouvelables, économie circulaire, agriculture durable</td>
</tr>
<tr>
<td width="72"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/poles/lfa-pole-5-lf-biologie-pour-fond-sombre.svg"><img src="assets/poles/lfa-pole-5-lf-biologie-pour-fond-clair.svg" width="56" alt=""></picture></td>
<td><b>Biologie et santé</b><br>Santé, neuroéthique et biomimétisme</td>
</tr>
<tr>
<td width="72"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/poles/lfa-pole-6-lf-esc-pour-fond-sombre.svg"><img src="assets/poles/lfa-pole-6-lf-esc-pour-fond-clair.svg" width="56" alt=""></picture></td>
<td><b>Économie de l'expérience</b><br>Tourisme et accompagnement</td>
</tr>
</table>

## Nous écrire

[lucidforgeafrica.com](https://lucidforgeafrica.com) · [contact@lucidforgeafrica.com](mailto:contact@lucidforgeafrica.com) · [WhatsApp](https://wa.me/2290148157753) · [ForgeLab](https://github.com/forgelab-dev) · Cotonou, Bénin
