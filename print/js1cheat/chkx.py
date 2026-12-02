import re,sys,importlib
sys.path.insert(0,'/home/claude/srcrepo/print/js1cheat')
mod,passf,gmod=sys.argv[1],sys.argv[2],sys.argv[3]
X=importlib.import_module(mod).X
G=importlib.import_module(gmod).G
N=lambda x: re.sub(r'\s+',' ',x.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"'))
T=N(' '.join(l.split(' | ')[0] for l in open(passf).read().split('\n')))
bad=0
for k,v in X.items():
    if k not in G: print('NO CELL',k); bad+=1
    for a,b in v:
        for p in re.split(r'\s*…\s*|\s*\.\.\.\s*',N(re.sub(r'</?u>','',a))):
            if p and p not in T: print('NO',k,'|',p); bad+=1
print(len(X),'/',len(G),'items',sum(len(v) for v in X.values()),'bad',bad,'missing',set(G)-set(X))
