import sys,re; sys.path.insert(0,'experiment')
import numpy as np, loader, published, storage
from collections import Counter
from scipy.stats import mannwhitneyu
g1,p1,v1=loader.load('GSE73002'); g2,p2,v2=loader.load('GSE59856'); v1,v2=np.asarray(v1),np.asarray(v2)
f1,f2=storage.metadata('GSE73002'),storage.metadata('GSE59856')
print('A. overlap of records: shared GSM',len(set(g1)&set(g2)))
w1={p:i for i,p in enumerate(p1)}; c=[(w1[p],j) for j,p in enumerate(p2) if p in w1]; print('   shared probes',len(c))
a=storage.ranked(np.nan_to_num(v1[:,[i for i,_ in c]],nan=np.nanmin(v1))); b=storage.ranked(np.nan_to_num(v2[:,[j for _,j in c]],nan=np.nanmin(v2)))
s=b@a.T; dis=np.array([f2[g][1].split(': ')[1] for g in g2]); lab=np.array([f1[g][0].split(':')[0] for g in g1])
print('   best rank correlation of each GSE59856 sample with any GSE73002 sample'); 
for d in np.unique(dis): q=np.sort(s.max(1)[dis==d]); print('    ',d,len(q),'min',round(float(q[0]),3),'median',round(float(np.median(q)),3),'max',round(float(q[-1]),3))
chip={g:m[0] if (m:=re.search(r'SH[0-9A-Z]{5}_Cell\d+',f1[g][2])) else g for g in g1}
g3,p3,v3=loader.load('GSE211692'); L=storage.reproduction.records_of('GSE211692'); own={chip[g]:i for i,g in enumerate(g1)}
sh=[(own[L[g].chip],j) for j,g in enumerate(g3) if L[g].chip in own][:600]; cc=[(w1[p],j) for j,p in enumerate(p3) if p in w1]
x=storage.ranked(np.nan_to_num(v1[[i for i,_ in sh]][:,[i for i,_ in cc]],nan=np.nanmin(v1))); y=storage.ranked(np.asarray(v3)[[j for _,j in sh]][:,[j for _,j in cc]]); k=(x*y).sum(1)
print('   for scale, true copies in GSE73002 and GSE211692: min',round(float(k.min()),3),'median',round(float(np.median(k)),3))
sl1={chip[g].split('_')[0] for g in g1}; sl2={m[0] for g in g2 if (m:=re.search(r'SH[0-9A-Z]{5}',f2[g][2]))}; print('   slides',len(sl1),len(sl2),'shared',len(sl1&sl2))
print('B. scan days and slides of the breast cancer storage groups')
grp=np.array([storage.group_of(f1[g][0]) for g in g1]); day=np.array([(m[1] if (m:=re.search(r'_(20\d{6})_',f1[g][2])) else '') for g in g1]); slide=np.array([chip[g].split('_')[0] for g in g1])
W,C=grp=='breast_cancer_minus20',grp=='breast_cancer_minus80'
for d in np.unique(day[C]): print('  ',d,'-80:',int((C&(day==d)).sum()),'-20:',int((W&(day==d)).sum()))
print('   slides shared by -20 and -80:',len(set(slide[W])&set(slide[C])),'slides of -80:',len(set(slide[C])))
print('   -20 days in May 2015',dict(Counter(day[W&(np.char.startswith(day,'201505'))])))
call=published.mirbit(np.nan_to_num(published.columns(v1,p1,published.MIRBIT_NAMES),nan=0)); 
for d in np.unique(day[C]): print('   calls on',d,'-80',int(call[C&(day==d)].sum()),'/',int((C&(day==d)).sum()),' -20',int(call[W&(day==d)].sum()),'/',int((W&(day==d)).sum()))
print('C. missed breast cancers: -80',int((~call[C]).sum()),'-20 with all values',int((~call[W&~np.isnan(published.columns(v1,p1,published.MIRBIT_NAMES)).any(1)]).sum()),'published total 79')
print('D. Benjamini-Hochberg over microRNAs, May 2015')
m=np.char.startswith(day,'201505'); A,B=v1[W&m],v1[C&m]; u=~np.isnan(np.concatenate([A,B])).any(0); P=mannwhitneyu(A[:,u],B[:,u],axis=0).pvalue; o=np.sort(P)*len(P)/np.arange(1,len(P)+1); adj=np.minimum.accumulate(o[::-1])[::-1]
print('   tested',len(P),'adjusted p below 0.05:',int((adj<.05).sum()),'below 0.001:',int((adj<.001).sum()))
x8=published.columns(v1,p1,published.MIRBIT_NAMES)
for i,n in enumerate(published.MIRBIT_NAMES): print('  ',n,'median -20',round(float(np.nanmedian(x8[W&m,i])),2),'-80',round(float(np.nanmedian(x8[C&m,i])),2),'AUC',round(float(mannwhitneyu(x8[W&m,i],x8[C&m,i]).statistic/((W&m).sum()*(C&m).sum())),3))
