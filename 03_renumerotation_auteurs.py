"""Étape 3 : remplace, dans la version publique, les numéros d'ID_Auth par des numéros tirés au hasard.

TP_pets_BDD.R numérote les auteurs dans l'ordre alphabétique des noms affichés, ce qui donne un indice sur ces noms.
À lancer après 02. Le tirage n'est pas reproductible, volontairement : aucune graine ni table de correspondance n'est conservée.
Seule la colonne ID_Auth change ; les avis d'un même nom affiché gardent un identifiant commun.
"""
import csv, os, secrets
from pathlib import Path
# Dossier des données, à créer à côté des scripts (non publié, voir README)
PUB = Path(__file__).resolve().parent / "donnees" / "TP_pets_reviews_public.csv"
TMP = PUB.with_suffix(".tmp")

with open(PUB, encoding="utf-8", newline="") as f:
    ids = sorted({l["ID_Auth"] for l in csv.DictReader(f)})
numeros = list(range(1, len(ids) + 1))
secrets.SystemRandom().shuffle(numeros)
nouveau = {a: f"ID_A_{n}" for a, n in zip(ids, numeros)}

with open(PUB, encoding="utf-8", newline="") as f, open(TMP, "w", encoding="utf-8", newline="") as g:
    lecteur = csv.reader(f)
    ecrivain = csv.writer(g, lineterminator="\n")
    entete = next(lecteur)
    ecrivain.writerow(entete)
    k = entete.index("ID_Auth")
    for ligne in lecteur:
        ligne[k] = nouveau[ligne[k]]
        ecrivain.writerow(ligne)
os.replace(TMP, PUB)
print(len(ids), "identifiants renumérotés")
