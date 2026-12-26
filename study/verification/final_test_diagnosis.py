import sys; sys.path.insert(0,'experiment')
import numpy as np, warnings; warnings.simplefilter('ignore')
import loader, published, training, final_test, linking, audit
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score
gsm,pr,v=loader.load('GSE201359'); v=np.asarray(v); g={s.gsm:s.group for s in final_test.samples()}; pl=np.array([g[i] for i in gsm])
x,groups,slides,chips,pr2=training.eligible()
print('blank share by dataset: GSE201359',round(float(np.isnan(v).mean()),3))
for s in ('GSE211692','GSE137140','GSE164174','GSE106817','GSE113486','GSE112264','GSE122497'):
    a=np.asarray(loader.load(s)[2][:300]); print(s,'blank',round(float(np.isnan(a).mean()),3),'at floor (min)',round(float(np.nanmin(a)),2),round(float((a==np.nanmin(a)).mean()),3),'median',round(float(np.nanmedian(a)),2),'detected/sample >0.5:',int(np.median((np.nan_to_num(a,nan=-9)>0.5).sum(1))))
f=np.where(np.isnan(v),0.1,v)
print('201359 detected per sample by group',{p:int(np.median((~np.isnan(v[pl==p])).sum(1))) for p in np.unique(pl)}, 'min/median/max',np.nanmin(v),np.nanmedian(v),np.nanmax(v), 'probe order same',pr==pr2,len(pr))
ref=np.median(x,0); m=np.median(f,0); w=[pr2.index(p) for p in pr]
print('spearman of probe medians vs GSE211692',round(spearmanr(m,ref[w])[0],3),'among probes detected in >90%',(lambda k:(int(k.sum()),round(spearmanr(m[k],ref[w][k])[0],3)))((~np.isnan(v)).mean(0)>.9))
a=np.asarray(loader.load('GSE113486')[2]); p3=loader.load('GSE113486')[1]; print('same check for GSE113486',round(spearmanr(np.nanmedian(a,0),ref[[pr2.index(p) for p in p3]])[0],3))
def med(names,y,p,mask): c=published.columns(y,p,names)[mask]; return {n[4:]:round(float(np.median(c[:,i])),2) for i,n in enumerate(names)}
N=(*published.MIRBIT_NAMES,'hsa-miR-1268b','hsa-miR-6075','hsa-miR-5100','hsa-miR-1290','hsa-miR-1343-3p','hsa-miR-149-3p','hsa-miR-2861','hsa-miR-4463')
for p in np.unique(pl): print('201359',p,med(N,f,pr,pl==p))
for q in ('cancer','outside','prostate'): print('211692',q,med(N,x,pr2,groups==q))
r=published.columns(f,pr,published.MIRBIT_NAMES); at={n:r[:,i] for i,n in enumerate(published.MIRBIT_NAMES)}
r2=published.columns(x,pr2,published.MIRBIT_NAMES); at2={n:r2[:,i] for i,n in enumerate(published.MIRBIT_NAMES)}
for a1,b1 in published.MIRBIT_RULES: print(a1,'>',b1,{p:round(float((at[a1]>at[b1])[pl==p].mean()),2) for p in np.unique(pl)},{q:round(float((at2[a1]>at2[b1])[groups==q].mean()),2) for q in ('cancer','outside','prostate')})
ms=final_test.locked_models(); y=np.isin(pl,['yokohama_cancers']); k=np.isin(pl,['yokohama_cancers','yokohama_controls']); wh={p:i for i,p in enumerate(pr)}
for arm in ('mixed_controls','outside_only','hospital_only'):
    M=ms[f'{arm}__fixed']; mod=M.call.args[0]; s=mod.predict_proba(f[:,[wh[p] for p in M.probes]])[:,1]; print('post hoc ranking AUC Yokohama',arm,round(roc_auc_score(y[k],s[k]),3))
li=published.lung_index(published.columns(f,pr,published.LUNG_WEIGHTS)); print('lung index AUC',round(roc_auc_score(y[k],li[k]),3),{p:round(float(np.median(li[pl==p])),2) for p in np.unique(pl)})
