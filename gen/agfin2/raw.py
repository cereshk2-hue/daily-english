import json,subprocess
def load(u):
    return {d['id']:d['passage'] for d in json.loads(subprocess.check_output(['node','-e',"global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.days))"%u]))}
D=load('h2-mock-2609-angok'); D.update({k:v for k,v in load('h2-chunjae-cho-L5').items() if k in ('d1','d2','d3','d4')})
for did,i in [('ax6',8),('ax6',6),('q30',1),('e2',5),('e6',4),('ax4',3),('ax4',10),('d2',12),('d2',18),('q41',7),('e3',5),('ax1',2),('ax1',3),('e10',2),('e10',6)]:
    print(did,i,repr(D[did][i][1]))
