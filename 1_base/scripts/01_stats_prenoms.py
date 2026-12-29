"""Étape 1 du masquage : compte, pour chaque prénom INSEE, ses occurrences avec et sans majuscule dans les textes bruts."""
import pandas as pd, re, collections, json
from pathlib import Path
# Dossier 1_base/ (les données ne sont pas versionnées, voir README)
BASE=Path(__file__).resolve().parents[1]
p=pd.read_csv(BASE/'donnees_brutes'/'prenoms-2024-nat.csv',sep=';')
p=p[~p.prenom.astype(str).str.startswith('_')]
tot=p.groupby(p.prenom.str.lower()).valeur.sum()
names=set(tot.index)
r=pd.read_csv(BASE/'version_complete'/'TP_pets_reviews.csv',usecols=['doc_id','text','text_lemma'],low_memory=False)
cap=collections.Counter(); low=collections.Counter()
tok=re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ'-]+|[.!?\n]")
for t in r.text.fillna(''):
    start=True
    for w in tok.findall(t):
        if w in '.!?\n': start=True; continue
        for part in re.split(r"['-]",w):
            if not part: continue
            l=part.lower()
            if l in names:
                if part[0].isupper():
                    if not start: cap[l]+=1
                else: low[l]+=1
        start=False
rows=[]
for n in set(cap)|set(low):
    c,lo=cap[n],low[n]; rows.append((n,c,lo,c/(c+lo),int(tot[n])))
d=pd.DataFrame(rows,columns=['name','cap_mid','lower','share_cap','births']).sort_values('cap_mid',ascending=False)
d.to_csv(BASE/'donnees_intermediaires'/'name_stats.csv',index=False)
# lemma occurrences
lem=collections.Counter(w for s in r.text_lemma.fillna('') for w in s.split() if w in names)
d['in_lemma']=d.name.map(lambda x: lem.get(x,0))
d.to_csv(BASE/'donnees_intermediaires'/'name_stats.csv',index=False)
print(d[d.in_lemma>0].sort_values('in_lemma',ascending=False).head(80).to_string())
print(len(d[d.in_lemma>0]))
