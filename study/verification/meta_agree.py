import json,re,glob,os,collections
def load(f):
    rows=json.load(open(f)); c={}; A=collections.defaultdict(dict)
    for k,v in rows:
        for i,x in enumerate(v):
            m=re.search(r'SH[0-9A-Z]{5}_Cell\d+',x)
            if m:c[i]=m[0]
            if k.startswith('!Sample_char') and ':' in x:
                a,b=x.split(':',1);A[i][a.strip().lower()]=b.strip().lower()
            if k.startswith('!Sample_source'):A[i]['source']=x.lower()
    return {c[i]:A[i] for i in c}
D={os.path.basename(f)[:-5]:load(f) for f in glob.glob('meta/GSE*.json')}
for g,d in D.items(): print(g,dict(list(d.values())[0]))
t=D['GSE211692']
num=lambda s:re.sub(r'\D','',(s or '').split('.')[0]); sx=lambda s:(s or '')[:1]
for g,d in D.items():
    if g=='GSE211692':continue
    s=[c for c in d if c in t]
    if not s:continue
    ak=[k for k in d[s[0]] if k.startswith('age')];gk=[k for k in d[s[0]] if k in('sex','gender')]
    ag=[(num(d[c].get(ak[0])),num(t[c].get('age'))) for c in s] if ak else []; ag=[p for p in ag if all(p)]
    se=[(sx(d[c].get(gk[0])),sx(t[c].get('sex',t[c].get('gender')))) for c in s] if gk else []; se=[p for p in se if all(p)]
    print(g,'shared',len(s),'age same',sum(a==b for a,b in ag),'/',len(ag),'sex same',sum(a==b for a,b in se),'/',len(se))
