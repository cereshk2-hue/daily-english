import json,subprocess,sys
def load(u):
    return json.loads(subprocess.check_output(['node','-e',"global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.days))"%u]))
for u,ids in (('h2-mock-2609-angok',sys.argv[1].split(',')),):
    for d in load(u):
        if d['id'] in ids:
            print('=====',d['id'],d.get('range'),d.get('story'))
            for i,r in enumerate(d['passage']): print(i,r[0],r[1][:400])
