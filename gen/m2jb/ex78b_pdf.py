# 중산중2 족보 최다오답 공략 7·8과(02)(03) 친절한 해설지 PDF (python3 ex78b_pdf.py m2jb-7b|8b|7c|8c)
import sys, html
sys.path.insert(0, '/home/claude/srcrepo/gen/m1jb')
import re
SID = sys.argv[1]
if SID in ('m2jb-7c', 'm2jb-8c'):
    from ex78c import SET
    TTL, KEY, _typ, DOT, EX = SET[SID]; W = {}
    TT = (TTL, {'m2jb-7c': 'Jungsan_M2_L7_choda03_explained', 'm2jb-8c': 'Jungsan_M2_L8_choda03_explained'}[SID])
else:
    from ex78b import EX as EXA, DOT as DOTA
    src = open('/home/claude/srcrepo/gen/m2jb/build.py').read()
    seg = src[src.index("'id': '%s'" % SID):]; seg = seg[seg.index("'key': ["):seg.index(']}')]
    KEY = {k + 1: v[0] for k, v in enumerate(eval('[' + seg.split('[', 1)[1] + ']'))}
    EX, DOT, W = EXA[SID], DOTA[SID], {}
    TT = {'m2jb-7b': ("7.Let's Enjoy Festivals(02)_동아(윤정미)", 'Jungsan_M2_L7_choda02_explained'), 'm2jb-8b': ('8.Time Travel(02)_동아(윤정미)', 'Jungsan_M2_L8_choda02_explained')}[SID]
from playwright.sync_api import sync_playwright
C = '①②③④⑤'
ANS = KEY
e = html.escape
def mark(a):
    if a is None: return '서술형'
    return ''.join(C[x - 1] for x in a) if isinstance(a, list) else C[a - 1]
rows = []
for n in range(1, 21):
    core, notes, point = EX[n]; lab = ['·'] * 5 if n in DOT or n in W else list(C)
    li = ''.join('<li class="%s"><b>%s</b> %s</li>' % ('ok' if '✔' in x[:3] else ('no' if '✘' in x[:3] else ''), l, e(x)) for l, x in zip(lab, notes))
    rows.append('<div class="q"><div class="h"><span class="n">%d번</span><span class="a">정답 %s</span></div>%s<p class="c"><b>핵심</b> %s</p><ul>%s</ul><p class="p"><b>포인트</b> %s</p></div>' % (n, mark(ANS.get(n)), ('<p class="m"><b>모범답안</b> %s</p>' % e(W[n]['model'])) if n in W else '', e(core), li, e(point)))
key = ''.join('<td><b>%d</b><br>%s</td>' % (n, mark(ANS.get(n))) for n in range(1, 21))
doc = '''<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4;margin:13mm 12mm}body{font-family:"Noto Sans KR",sans-serif;font-size:9.6pt;line-height:1.55;color:#222}
h1{font-size:15pt;margin:0}.sub{color:#666;font-size:9pt;margin:2px 0 8px}table{border-collapse:collapse;width:100%%;margin:0 0 10px}td{border:1px solid #bbb;text-align:center;padding:3px 0;font-size:9pt}
.cols{columns:2;column-gap:7mm}.q{break-inside:avoid;border:1px solid #c9cfe0;border-radius:8px;padding:7px 9px;margin:0 0 9px}.h{display:flex;justify-content:space-between;border-bottom:1px solid #e1e5f0;padding-bottom:3px;margin-bottom:4px}
.n{font-weight:800;color:#2b4bb8;font-size:11pt}.a{font-weight:800;color:#c8372d}.c{margin:2px 0 4px}.c b,.p b{background:#eef2ff;color:#2b4bb8;border-radius:4px;padding:0 4px;margin-right:4px;font-size:8.5pt}
ul{list-style:none;padding:0;margin:0}li{margin:2px 0;padding-left:1.4em;text-indent:-1.4em}li.ok{color:#1d6b3a}li.no{color:#333}.m{margin:2px 0 4px;color:#c8372d;font-weight:600}.m b{background:#fdecea;border-radius:4px;padding:0 4px;margin-right:4px;font-size:8.5pt}.p{margin:5px 0 0;font-size:9pt;background:#fffbe8;border-radius:5px;padding:3px 6px}</style></head><body>
<h1>[최다오답 공략] %s · 친절한 해설지</h1><div class="sub">족보닷컴 최다오답 공략 · 중2 영어 · 중산중2 족보 OMR · 20문항 · 선지마다 맞고 틀린 이유</div>
<table><tr>%s</tr></table><div class="cols">%s</div></body></html>''' % (TT[0], key, ''.join(rows))
open('/home/claude/out/m2jb/%s.html' % SID, 'w', encoding='utf-8').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file:///home/claude/out/m2jb/%s.html' % SID); pg.wait_for_timeout(800)
    pg.pdf(path='/home/claude/out/m2jb/%s.pdf' % TT[1], format='A4', print_background=True); b.close()
print('ok')
