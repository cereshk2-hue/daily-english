# 11/30 중산중2 외부지문 고양국제꽃박람회 인쇄용 (문제 → 정답·해설). 데이터 = 앱 DAY exgy 그대로
import json, subprocess, re, html, random
from playwright.sync_api import sync_playwright
random.seed(1130)
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m2-donga-yoon-L7.js');process.stdout.write(JSON.stringify(window.PKG))"]))
D = next(d for d in PK['days'] if d['id'] == 'exgy'); st = {s['title']: s for s in D['steps']}
e = html.escape; C = '①②③④⑤'; Q, A = [], []; n = [0]
def nq(): n[0] += 1; return n[0]
pas = [l for l in D['passage'] if l[0] != '#']
Q.append('<div class="box"><b>%s</b><br>%s</div>' % (e(pas[0][1]), '<br>'.join(e(l[1]) for l in pas[1:])))
A.append('<div class="box">%s</div>' % '<br>'.join('%s<br><span class="ko">%s</span>' % (e(l[1]), e(l[2])) for l in pas[1:]))
Q.append('<h2>A. 어휘 — 뜻 쓰기</h2><table>%s</table>' % ''.join('<tr><td>%s</td><td class="w"></td></tr>' % e(w) for w, m in st['핵심어휘·숙어']['items']))
A.append('<h2>A. 어휘</h2><p>%s</p>' % ' · '.join('%s %s' % (e(w), e(m)) for w, m in st['핵심어휘·숙어']['items']))
def pk(title, h):
    qs, as_ = [], []
    for it in st[title]['items']:
        k = nq(); m = re.search(r'\{([^|}]*)\|([^}]*)\}', it['s']); o = [m.group(1), m.group(2)]; random.shuffle(o)
        qs.append('<li><b>%d.</b> %s</li>' % (k, e(it['s'][:m.start()]) + '[ %s / %s ]' % (e(o[0]), e(o[1])) + e(it['s'][m.end():])))
        as_.append('<li><b>%d.</b> %s — %s</li>' % (k, e(m.group(1)), e(it['ex'])))
    Q.append('<h2>%s</h2><ol>%s</ol>' % (h, ''.join(qs))); A.append('<h2>%s</h2><ol>%s</ol>' % (h, ''.join(as_)))
pk('어휘선택', 'B. 문맥에 맞는 낱말 고르기')
qs, as_ = [], []
for a, b, ex, _, ev in st['T/F 내용 확인']['items']:
    k = nq(); qs.append('<li><b>%d.</b> %s ( T / F )</li>' % (k, e(a))); as_.append('<li><b>%d.</b> %s — %s</li>' % (k, 'T' if b else 'F', e(ex.split('왜')[1].split('▶')[1].strip())))
Q.append('<h2>C. T/F</h2><ol>%s</ol>' % ''.join(qs)); A.append('<h2>C. T/F</h2><ol>%s</ol>' % ''.join(as_))
def mcs(title, h):
    qs, as_ = [], []
    for it in st[title]['items']:
        k = nq(); idx = list(range(len(it['opts']))); random.shuffle(idx); o = [it['opts'][i] for i in idx]; a = idx.index(0)
        qs.append('<div class="q"><b>%d.</b> %s<ol class="o">%s</ol></div>' % (k, it['q'], ''.join('<li>%s %s</li>' % (C[i], x) for i, x in enumerate(o))))
        as_.append('<li><b>%d. %s</b> %s</li>' % (k, C[a], e(it['ex'].replace('\n', ' '))))
    Q.append('<h2>%s</h2>%s' % (h, ''.join(qs))); A.append('<h2>%s</h2><ol>%s</ol>' % (h, ''.join(as_)))
mcs('일치·불일치·제목·목적', 'D. 내용 (일치·불일치·제목·목적)')
pk('어법선택', 'E. 어법 고르기')
qs, as_ = [], []
for it in st['동사변형']['items']:
    k = nq(); qs.append('<li><b>%d.</b> %s (%s)</li>' % (k, e(it['s']).replace('___', '________'), e(it['v']))); as_.append('<li><b>%d.</b> %s — %s</li>' % (k, e(it['a'][0]), e(it['ex'])))
Q.append('<h2>F. 동사 바꿔 쓰기</h2><ol>%s</ol>' % ''.join(qs)); A.append('<h2>F. 동사 바꿔 쓰기</h2><ol>%s</ol>' % ''.join(as_))
qs, as_ = [], []
for it in st['오류찾기']['items']:
    k = nq(); c = [0]
    def rp(m):
        c[0] += 1; return '%s<u>%s</u>' % (C[c[0] - 1], e(m.group(1)))
    qs.append('<li><b>%d.</b> %s</li>' % (k, re.sub(r'\[\[(.*?)\]\]', rp, it['s']))); as_.append('<li><b>%d. %s</b> → %s — %s</li>' % (k, C[it['w']], e(it['fix']), e(it['ex'])))
Q.append('<h2>G. 어법상 틀린 곳 찾아 고치기</h2><ol>%s</ol>' % ''.join(qs)); A.append('<h2>G. 오류 고치기</h2><ol>%s</ol>' % ''.join(as_))
qs, as_ = [], []
for s, kk in zip([l[1] for l in pas[1:]], [l[2] for l in pas[1:]]):
    k = nq(); w = re.findall(r"[\w'-]+", s); random.shuffle(w)
    qs.append('<li><b>%d.</b> %s<br><span class="sc">%s</span><div class="line"></div></li>' % (k, e(kk), ' / '.join(e(x) for x in w))); as_.append('<li><b>%d.</b> %s</li>' % (k, e(s)))
Q.append('<h2>H. 배열해서 본문 쓰기</h2><ol>%s</ol>' % ''.join(qs)); A.append('<h2>H. 본문 쓰기</h2><ol>%s</ol>' % ''.join(as_))
mcs('핵심문법 (가주어 it · to부정사 · 수동태)', 'I. 핵심 문법')
CSS = '''@page{size:A4;margin:13mm 12mm}body{font-family:"Noto Sans KR",sans-serif;font-size:9.8pt;line-height:1.55}h1{font-size:14pt;margin:0}h2{font-size:10.5pt;border-bottom:1.5px solid #333;margin:10px 0 4px}
.box{border:1.5px solid #333;padding:6px 9px;margin:6px 0}.ko{color:#555;font-size:9pt}table{border-collapse:collapse;width:100%}td{border:1px solid #bbb;padding:2px 6px;width:50%}
ol{padding-left:0;list-style:none;margin:2px 0}li{margin:3px 0}.q{break-inside:avoid;margin:4px 0}.o li{margin:1px 0 1px 10px}.sc{color:#333}.line{border-bottom:1px solid #999;height:18px}.pb{break-before:page}'''
doc = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body><h1>중산중2 외부지문 · 고양국제꽃박람회 완벽 대비 <span style="float:right;font-size:9.5pt;font-weight:400">이름 ________</span></h1>%s<div class="pb"></div><h1>정답과 해설</h1>%s</body></html>' % (CSS, ''.join(Q), ''.join(A))
open('/home/claude/out/exgy/exgy.html', 'w').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file:///home/claude/out/exgy/exgy.html'); pg.wait_for_timeout(700)
    pg.pdf(path='/home/claude/out/exgy/Jungsan_M2_ext_Goyang_flower.pdf', format='A4', print_background=True); b.close()
print(n[0])
