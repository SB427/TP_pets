"""Étape 2 du masquage : remplace les prénoms par PRENOM dans text_lemma et retire title, content et text."""
import pandas as pd, re, collections
from pathlib import Path
# Dossier 1_base/ (les données ne sont pas versionnées, voir README)
BASE=Path(__file__).resolve().parents[1]
p=pd.read_csv(BASE/'donnees_brutes'/'prenoms-2024-nat.csv',sep=';'); p=p[~p.prenom.astype(str).str.startswith('_')]
births=p.groupby(p.prenom.str.lower()).valeur.sum()
d=pd.read_csv(BASE/'donnees_intermediaires'/'name_stats.csv').set_index('name')
EXCL={'france','jack','noël','noel','saint','marine','prince','hector','julius','lily','felix','félix','iban','thi','vanille','cannelle','olive','paris','lyon','chine','hollande','irlande','inde','guadeloupe','ruby','rubis','iris','jade','perle','ambre','océane','ocean','colombe','candy','praline','cerise','prime','excel','channel','sky','snow','king','russel','russell','boston','java','rolls','hilton','diamond','iron','merveille','eden','éden','espérance','esperance','alliance','raid','maire','dom','ba','mai','avril','april','july','janvier','juillet','mars'}
big={n for n,v in births.items() if v>=500 and n not in EXCL}
glob={n for n in d.index[(d.share_cap>=0.5)] if n in big}
r=pd.read_csv(BASE/'version_complete'/'TP_pets_reviews.csv',low_memory=False)
tok=re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ'-]+|[.!?\n]")
def local(t):
    s=set(); start=True
    for w in tok.findall(t):
        if w in '.!?\n': start=True; continue
        for part in re.split(r"['-]",w):
            if part and not start and part[0].isupper() and part.lower() in big and (d.share_cap.get(part.lower(),0)>=0.2 or part.lower() in ('claire','rose')): s.add(part.lower())
        start=False
    return s
loc=r.text.fillna('').map(local)
cnt=collections.Counter(); nrev=0
def mask(lem,ls):
    global nrev
    if not isinstance(lem,str): return lem
    out=[];hit=False
    for w in lem.split():
        if w in glob or w in ls: out.append('PRENOM'); cnt[w]+=1; hit=True
        else: out.append(w)
    nrev+=hit
    return ' '.join(out)
pub=r.drop(columns=['title','content','text'])
pub['text_lemma']=[mask(l,s) for l,s in zip(r.text_lemma,loc)]
# Retire le texte de remplissage (« Lorem ipsum ») relevé sur la page de Pioui : seule entrée sans note, sans date et sans statut
pub=pub[~(pub.rating.isna()&pub.published.isna()&pub.verified.isna())]
pub.to_csv(BASE/'version_publique'/'TP_pets_reviews_public.csv',index=False)
pd.Series(cnt).sort_values(ascending=False).rename_axis('prenom').rename('occurrences').to_csv(BASE/'donnees_intermediaires'/'prenoms_masques.csv')
print("masked tokens",sum(cnt.values()),"reviews",nrev,"distinct",len(cnt))
print(pd.Series(cnt).sort_values(ascending=False).head(60).to_dict())
