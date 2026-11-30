# 11/30 안곡고2 모고 번호별 문장 삽입(oi*) 인쇄용: 문제 → 정답·단서(화살표)
import json, subprocess, html
from playwright.sync_api import sync_playwright
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/h2-mock-2609-angok.js');process.stdout.write(JSON.stringify(window.PKG))"]))
e = html.escape; C = '①②③④⑤'; Q, A, n = [], [], 0
for d in [x for x in PK['days'] if x['id'].startswith('oi')]:
    lab = d['range'].split(' · ')[1]; Q.append('<h2>%s</h2>' % lab); A.append('<h3>%s</h3>' % lab)
    for it in d['steps'][0]['items']:
        n += 1; g = it['lines'][it['given']]; rest = [l for j, l in enumerate(it['lines']) if j != it['given']]
        Q.append('<div class="q"><b>%d.</b> 글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?<div class="g">%s</div><div class="w">%s</div></div>' % (n, e(g), ' '.join('%s ( %s )' % (e(l), C[k]) for k, l in enumerate(rest))))
        ex = it['ex'].split('단서 ▶ ', 1)[1]
        A.append('<div class="a"><b>%d. %s</b> %s</div>' % (n, C[it['given'] - 1], e(ex).replace('\n', '<br>')))
css = '''@page{size:A4;margin:13mm 11mm}body{font-family:"Noto Sans KR",sans-serif;font-size:9.6pt;line-height:1.5}h1{font-size:14pt;margin:0 0 4px}h2{font-size:11pt;border-bottom:2px solid #333;margin:10px 0 4px;column-span:all}h3{font-size:10pt;margin:8px 0 2px;color:#2b4bb8}
.cols{columns:2;column-gap:7mm}.q{break-inside:avoid;margin:0 0 10px}.g{border:1.5px solid #333;padding:4px 7px;margin:4px 0}.w{border:1px solid #aaa;padding:5px 7px}.a{break-inside:avoid;margin:0 0 6px;font-size:9.2pt}.pb{break-before:page}'''
doc = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body><h1>안곡고2 모의고사 번호별 문장 삽입 (%d문항) <span style="float:right;font-size:9.5pt;font-weight:400">이름 ________</span></h1><div class="cols">%s</div><div class="pb"></div><h1>정답 · 단서</h1><div class="cols">%s</div></body></html>' % (css, n, ''.join(Q), ''.join(A))
open('/home/claude/out/agins/agins.html', 'w').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file:///home/claude/out/agins/agins.html'); pg.wait_for_timeout(700)
    pg.pdf(path='/home/claude/out/agins/Angok_H2_mock_insert.pdf', format='A4', print_background=True); b.close()
print(n)
