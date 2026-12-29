# TP_pets

Code de constitution de **TP_pets**, une base de 341 612 avis clients en français publiés sur Trustpilot entre 2011 et 2023, à propos des 220 sites de la catégorie « Animaux » comptant plus de dix avis.

Autrice : Sophie Balech

## Données

Ce dépôt ne contient que du code. Les données sont déposées sur NAKALA : https://doi.org/10.34847/nkl.77cdrwrz

Les textes complets des avis ne sont pas diffusés ici ; ils sont accessibles sur demande auprès de l'autrice, pour la recherche.

## Contenu

`collecte_et_pretraitement/TP_pets_BDD.R` contient, dans l'ordre :

| Étape | Résultat |
|---|---|
| Collecte de la liste des sites de la catégorie « Animaux » | `TP_pets_website.csv` |
| Détection du nombre de pages d'avis, puis collecte des avis | `animaux_trustpilot_reviews.rds` (fichier intermédiaire, non diffusé) |
| Concaténation du titre et du texte, remplacement du nom des auteurs par un identifiant | |
| Indicateurs stylométriques (quanteda) : nombre de caractères, de tokens et de phrases, ARI, CTTR | |
| Scores de sentiments et d'émotions NRC en français (syuzhet) | |
| Étiquetage morphosyntaxique et lemmatisation (udpipe) | `TP_pets_reviews_annotation.rds` (non diffusé) |
| Assemblage final | `TP_pets_reviews.rds` et `TP_pets_reviews.csv` |

## Packages R

tidyverse, scales, httr, rvest, polite, quanteda, quanteda.textstats, syuzhet, udpipe

## Notes de reproduction

Le script est publié tel qu'il a été conservé. Il documente la démarche et ne s'exécute pas d'une traite :

- les sélecteurs CSS correspondent aux pages de Trustpilot au moment de la collecte et sont susceptibles d'avoir changé ;
- le filtre `filter(nb_avis>10)` porte sur la colonne renommée `TP_nb_avis` ;
- quelques lignes d'essai (objets `hak2` et `tp_r`) ne sont pas nécessaires à la constitution de la base ;
- la colonne `N_avis` de `TP_pets_website.csv` (classe de nombre d'avis) n'est pas créée par ce script.
