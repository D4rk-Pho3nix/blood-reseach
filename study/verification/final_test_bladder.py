import sys; sys.path.insert(0,'experiment')
import numpy as np, json
import loader, published, reproduction, final_test
from collections import Counter
for s in ('GSE211692','GSE113486'):
    gsm,p,v=loader.load(s); r=reproduction.records_of(s); c=published.mirbit(published.columns(v,p,published.MIRBIT_NAMES))
    lab=[r[g].label for g in gsm]; print(s,{l:(int(sum(c[i] for i in range(len(gsm)) if lab[i]==l)),n) for l,n in Counter(lab).items() if 'ladder' in l or 'roth' in l})
gsm,p,v=loader.load('GSE201359'); pl=np.array([{s.gsm:s.group for s in final_test.samples()}[g] for g in gsm]); y=published.columns(v,p,published.MIRBIT_NAMES)
votes=np.stack([y[:,i]>y[:,i+1] for i in range(0,8,2)],1).sum(1); print({g:dict(sorted(Counter(votes[pl==g].tolist()).items())) for g in np.unique(pl)},'blank in the 8 probes',int(np.isnan(y).sum()))
M=final_test.locked_models()['mixed_controls__fixed']; print('blank share in arms probes',round(float(np.isnan(v).mean()),3))
print(json.load(open('experiment/data-sources.json'))['GSE201359'])
