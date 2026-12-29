# TP_pets

Code de constitution de **TP_pets**, une base de 341 612 avis clients en français publiés sur Trustpilot entre 2011 et 2023, à propos des 220 sites de la catégorie « Animaux » comptant plus de dix avis.

Autrice : Sophie Balech

## Données

Ce dépôt ne contient que du code. Les données sont déposées sur NAKALA : https://doi.org/10.34847/nkl.77cdrwrz

Les textes complets des avis ne sont pas diffusés ici ; ils sont accessibles sur demande auprès de l'autrice, pour la recherche.

## Contenu

| Script | Rôle |
|---|---|
| `TP_pets_BDD.R` | Collecte des avis et constitution de la base complète |
| `01_stats_prenoms.py` | Repérage des prénoms : compte, pour chaque prénom du fichier de l'INSEE, ses occurrences avec et sans majuscule dans les textes bruts |
| `02_masquage_prenoms_version_publique.py` | Création de la version publique : remplace les prénoms par `PRENOM` dans le texte lemmatisé, retire les colonnes `title`, `content` et `text` ainsi qu'une entrée qui n'est pas un avis |
| `03_renumerotation_auteurs.py` | Fin de la pseudonymisation : remplace les numéros d'`ID_Auth` de la version publique, qui suivaient l'ordre alphabétique des noms affichés, par des numéros tirés au hasard |
| `05_figure_avis_par_an.py` | Figure 2 de l'article : nombre d'avis par année |

### Étapes de `TP_pets_BDD.R`

| Étape | Résultat |
|---|---|
| Collecte de la liste des sites de la catégorie « Animaux » | `TP_pets_website.csv` |
| Détection du nombre de pages d'avis, puis collecte des avis | `animaux_trustpilot_reviews.rds` (fichier intermédiaire, non diffusé) |
| Concaténation du titre et du texte, remplacement du nom des auteurs par un identifiant | |
| Indicateurs stylométriques (quanteda) : nombre de caractères, de tokens et de phrases, ARI, CTTR | |
| Scores de sentiments et d'émotions NRC en français (syuzhet) | |
| Étiquetage morphosyntaxique et lemmatisation (udpipe) | `TP_pets_reviews_annotation.rds` (non diffusé) |
| Assemblage final | `TP_pets_reviews.rds` et `TP_pets_reviews.csv` |

## Utilisation des scripts Python

Créer un dossier `donnees/` à côté des scripts et y placer :

- `TP_pets_reviews.csv`, la version complète, accessible sur demande (scripts 01 et 02) ;
- `prenoms-2024-nat.csv`, le [fichier des prénoms de l'INSEE](https://www.insee.fr/fr/statistiques/8894961) (scripts 01 et 02) ;
- `TP_pets_reviews_public.csv`, à télécharger sur NAKALA ou produit par le script 02 (scripts 03 et 05).

Lancer ensuite les scripts dans l'ordre. Les résultats sont enregistrés dans `donnees/`.

Le script 02 recrée `TP_pets_reviews_public.csv` avec les numéros d'auteurs d'origine : relancer toujours le script 03 après lui. Le tirage du script 03 n'est volontairement pas reproductible : les numéros obtenus diffèrent de ceux du fichier déposé sur NAKALA, mais les avis d'un même nom affiché gardent un identifiant commun.

## Logiciels

- R : tidyverse, scales, httr, rvest, polite, quanteda, quanteda.textstats, syuzhet, udpipe
- Python : pandas, matplotlib

## Code de collecte : à lire comme une archive

La partie collecte de `TP_pets_BDD.R` a été écrite pour les pages de Trustpilot de novembre 2023. **Elle n'est plus d'actualité et n'est pas destinée à être relancée** : les balises et sélecteurs CSS qu'elle utilise dépendent de la structure du site à cette date.

Elle est conservée pour documenter la démarche (liste des sites, détection du nombre de pages, extraction avis par avis, délai de cinq secondes entre les requêtes) et pour indiquer de quel élément de la page provient chaque variable.

## Notes de reproduction

Le script `TP_pets_BDD.R` est publié tel qu'il a été conservé. Il documente la démarche et ne s'exécute pas d'une traite :

- la colonne `published` contient la date affichée sous le libellé « Date de l'expérience », et non la date de publication de l'avis ;
- le filtre `filter(nb_avis>10)` porte sur la colonne renommée `TP_nb_avis` ;
- quelques lignes d'essai (objets `hak2` et `tp_r`) ne sont pas nécessaires à la constitution de la base ;
- la colonne `N_avis` de `TP_pets_website.csv` (classe de nombre d'avis) n'est pas créée par ce script.

## Licence

Le code est sous licence MIT (voir `LICENSE`). Les données déposées sur NAKALA sont sous licence CC BY 4.0.
