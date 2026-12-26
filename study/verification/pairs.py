import json,itertools,numpy as np
G=('GSE112264','GSE122497','GSE137140','GSE164174'); M={g:np.load(f'meta/m_{g}.npy') for g in G}; C={g:json.load(open(f'meta/prof_{g}.json'))['chip'] for g in G}
rng=np.random.default_rng(0)
def cor(a,b):
    a=a-a.mean(1,keepdims=True); b=b-b.mean(1,keepdims=True); return (a*b).sum(1)/np.sqrt((a*a).sum(1)*(b*b).sum(1))
for a,b in itertools.combinations(G,2):
    ib={c:i for i,c in enumerate(C[b])}; p=[(i,ib[c]) for i,c in enumerate(C[a]) if c in ib]; i,j=map(np.array,zip(*p))
    A,B=M[a][i],M[b][j]; r=cor(A,B); d=np.abs(A-B); q=cor(A,B[rng.permutation(len(j))])
    print(a,b,'pairs',len(p),'| same chip r min %.5f median %.5f, r>0.999: %d'%(r.min(),np.median(r),(r>.999).sum()),'| share of probes within 0.01 median %.3f min %.3f'%(np.median((d<=.011).mean(1)),(d<=.011).mean(1).min()),'| random pair r median %.3f max %.4f'%(np.median(q),q.max()))
