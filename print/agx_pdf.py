# 11/30 안곡고2 추가지문 프린트 6지문 완벽 대비(ax1~6) 인쇄용: 지문별 문제 → 뒤에 정답·해설
import json, subprocess, re, html, random
from playwright.sync_api import sync_playwright
random.seed(1130)
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/h2-mock-2609-angok.js');process.stdout.write(JSON.stringify(window.PKG))"]))
e = html.escape; C = '①②③④⑤'; Q, A = [], []; n = [0]
def nq(): n[0] += 1; return n[0]
for d in [x for x in PK['days'] if x['id'].startswith('ax')]:
    st = d['steps']; pas = [l for l in d['passage'] if l[0] != '#']
    Q.append('<h1 class="pb">%s</h1><div class="box"><b>%s</b><br>%s</div>' % (e(d['range']), e(pas[0][1]), ' '.join(e(l[1]) for l in pas[1:])))
    A.append('<h2>%s</h2>' % e(d['range']))
    Q.append('<h3>어휘</h3><p class="voc">%s</p>' % ' · '.join('%s ( &nbsp; &nbsp; &nbsp; &nbsp; )' % e(w) for w, m in st[0]['items']))
    A.append('<p class="s">어휘: %s</p>' % ' · '.join('%s %s' % (e(w), e(m)) for w, m in st[0]['items']))
    qs, a = [], []
    for it in st[1]['items']:
        k = nq(); m = re.search(r'\{([^|}]*)\|([^}]*)\}', it['s']); o = [m.group(1), m.group(2)]; random.shuffle(o)
        qs.append('<li><b>%d.</b> %s[ %s / %s ]%s</li>' % (k, e(it['s'][:m.start()]), e(o[0]), e(o[1]), e(it['s'][m.end():]))); a.append('%d. %s' % (k, e(m.group(1))))
    for t in st[2]['items']:
        k = nq(); qs.append('<li><b>%d.</b> %s ( T / F )</li>' % (k, e(t[0]))); a.append('%d. %s' % (k, 'T' if t[1] else 'F'))
    Q.append('<h3>어휘선택 · T/F</h3><ol>%s</ol>' % ''.join(qs)); A.append('<p class="s">%s</p>' % ' / '.join(a))
    def mc(items):
        out = []
        for it in items:
            k = nq()
            if it.get('keep'): o, ai = it['opts'], it['a']
            else:
                idx = list(range(5)); random.shuffle(idx); o = [it['opts'][i] for i in idx]; ai = idx.index(0)
            ops = '' if o[0] == '①' else '<ol class="o">%s</ol>' % ''.join('<li>%s %s</li>' % (C[i], x) for i, x in enumerate(o))
            Q.append('<div class="q"><b>%d.</b> %s%s</div>' % (k, it['q'], ops)); out.append('<li><b>%d. %s</b> %s</li>' % (k, C[ai], e(it['ex'].split('\n', 1)[1]).replace('\n', ' ')))
        return out
    Q.append('<h3>내용 · 모의고사 유형</h3>'); ra = mc(st[3]['items'])
    Q.append('<h3>빈칸 · 요약</h3>')
    for it in st[4]['items']:
        k = nq(); o = it['opts'][:]; random.shuffle(o)
        Q.append('<div class="q"><b>%d.</b> %s<ol class="o">%s</ol></div>' % (k, e(it['s']).replace('____', '__________'), ''.join('<li>%s %s</li>' % (C[i], e(x)) for i, x in enumerate(o))))
        ra.append('<li><b>%d. %s</b> %s</li>' % (k, C[o.index(it['opts'][0])], e(it['ex'])))
    ra += mc(st[5]['items'])
    Q.append('<h3>문장 삽입</h3>')
    for it in st[6]['items']:
        k = nq(); g = it['lines'][it['given']]; rest = [l for j, l in enumerate(it['lines']) if j != it['given']]
        Q.append('<div class="q"><b>%d.</b> 주어진 문장이 들어가기에 가장 적절한 곳은?<div class="g">%s</div><div class="w">%s</div></div>' % (k, e(g), ' '.join('%s ( %s )' % (e(l), C[j]) for j, l in enumerate(rest))))
        ra.append('<li><b>%d. %s</b> %s</li>' % (k, C[it['given'] - 1], e(it['ex'].split('단서 ▶ ', 1)[1]).replace('\n', ' ')))
    Q.append('<h3>무관한 문장</h3>')
    for it in st[7]['items']:
        k = nq(); Q.append('<div class="q"><b>%d.</b> 흐름과 관계없는 문장은?<div class="w">%s</div></div>' % (k, ' '.join('%s %s' % (C[j], e(l)) for j, l in enumerate(it['lines']))))
        ra.append('<li><b>%d. %s</b> %s</li>' % (k, C[it['odd']], e(it['ex'])))
    A.append('<ol>%s</ol>' % ''.join(ra))
CSS = '''@page{size:A4;margin:12mm 11mm}body{font-family:"Noto Sans KR",sans-serif;font-size:9.5pt;line-height:1.5}h1{font-size:13pt;margin:0 0 4px}h1.pb{break-before:page}h1.first{break-before:avoid}h2{font-size:11pt;border-bottom:1.5px solid #333;margin:10px 0 3px}h3{font-size:10pt;margin:8px 0 3px;color:#2b4bb8}
.box{border:1.5px solid #333;padding:6px 9px}.voc{font-size:9pt;line-height:1.9}ol{padding-left:0;list-style:none;margin:2px 0}li{margin:2px 0}.q{break-inside:avoid;margin:5px 0}.o li{margin:1px 0 1px 10px}.g{border:1.5px solid #333;padding:3px 7px;margin:3px 0}.w{border:1px solid #aaa;padding:4px 7px}.s{font-size:9pt;margin:2px 0}.wbox{border:1px solid #aaa;padding:4px 7px;margin:3px 0}.wbox p{margin:0 0 3px}.wgiven{border:1.5px solid #333;padding:3px 7px;margin:3px 0}'''
doc = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body><h1 class="first">안곡고2 영어Ⅱ 2학기 2차 지필 추가지문 6지문 완벽 대비 <span style="float:right;font-size:9pt;font-weight:400">이름 ________</span></h1>%s<h1 class="pb">정답과 해설</h1>%s</body></html>' % (CSS, ''.join(Q).replace('<h1 class="pb">', '<h1 class="pb">', 1), ''.join(A))
doc = doc.replace('</h1><h1 class="pb">', '</h1><h1>', 1)
open('/home/claude/out/agx/agx.html', 'w').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file:///home/claude/out/agx/agx.html'); pg.wait_for_timeout(800)
    pg.pdf(path='/home/claude/out/agx/Angok_H2_extra6_perfect.pdf', format='A4', print_background=True); b.close()
print(n[0])
