import json, subprocess, re, html, os
from data import H
from playwright.sync_api import sync_playwright
P = {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/h2-ne-oh-L3.js');process.stdout.write(JSON.stringify(window.PKG.days))"])) if d['id'] in ('d1', 'd2', 'd3', 'p1', 'p2', 'p3', 'p4')}
E = lambda s: html.escape(s, quote=False)
CIRC = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚㉛㉜㉝㉞㉟㊱㊲㊳㊴㊵㊶㊷㊸㊹㊺㊻㊼㊽㊾㊿'
byrow = {}
for i, h in enumerate(H):
    did, r, ph, keys, lv, pt, sw = h
    t = P[did][r][1]; assert t.count(ph) == 1, (did, r, ph)
    for k in keys: assert k in ph, (k, ph)
    byrow.setdefault((did, r), []).append(i)
num = {}; n = 0
for did in ('d1', 'd2', 'd3', 'p1', 'p2', 'p3', 'p4'):
    for r in range(len(P[did])):
        for i in byrow.get((did, r), []): n += 1; num[i] = n
def mark(t, idxs):
    for i in idxs:
        did, r, ph, keys, lv, pt, sw = H[i]
        inner = E(ph)
        for k in sorted(keys, key=len, reverse=True):
            inner = inner.replace(E(k), '\x01' + E(k) + '\x02', 1)
        inner = inner.replace('\x01', '<b>').replace('\x02', '</b>')
        t = t.replace(E(ph), '<mark class="h%d">%s<sup>%s%s</sup></mark>' % (lv, inner, '★' * lv, num[i]), 1)
    return t
body = ''
LES = {'d': '3과 Life Is a Sum of Choices', 'p': '4과 Create a Greener Tomorrow'}
cur = None
for did in ('d1', 'd2', 'd3', 'p1', 'p2', 'p3', 'p4'):
    if did[0] != cur:
        cur = did[0]; body += '<h2>%s</h2>' % LES[cur]
    paras = []; notes = []
    for r, row in enumerate(P[did]):
        t = row[1]
        if re.fullmatch(r'[❶-❿]', t.strip()):
            paras.append(['<span class="chunk">%s</span> ' % t.strip(), []]); continue
        if not paras: paras.append(['', []])
        if r in (1,) and did in ('d2', 'd3', 'p2', 'p3', 'p4') and not t.endswith('.'):
            paras[-1][0] += '<span class="sub">%s</span> ' % E(t); continue
        idx = byrow.get((did, r), [])
        paras[-1][0] += mark(E(t), idx) + ' '
        paras[-1][1] += idx
    for ptxt, idx in paras:
        nt = ''.join('<div class="nt l%d"><span class="no">%s%s</span><span class="pt">%s</span><span class="sw">→ %s</span></div>' % (H[i][4], '★' * H[i][4], num[i], E(H[i][5]), re.sub(r'\[(기출[^\]]*)\]', r'<span class="kx">\1</span>', E(H[i][6]))) for i in idx)
        body += '<div class="card"><p class="ps">%s</p>%s</div>' % (ptxt, '<div class="nts">%s</div>' % nt if nt else '')
top = sorted([i for i in range(len(H)) if H[i][4] == 2], key=lambda i: num[i])
summ = ''.join('<span class="tp">★★%d %s</span>' % (num[i], E(H[i][5].split(' · ')[0])) for i in top)
CSS = '''<style>@page{size:A4;margin:8mm 9mm 10mm;@bottom-center{content:counter(page) ' / ' counter(pages);font-size:8pt}}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans KR',sans-serif;font-size:8.4pt;color:#111}
h1{font-size:15pt;font-weight:800;text-align:center}.sub0{text-align:center;font-size:8.8pt;color:#444;margin:1mm 0 2mm}
.legend{display:flex;gap:4mm;justify-content:center;font-size:8.6pt;margin-bottom:2mm}.legend span{padding:.3mm 2mm;border-radius:1mm}
.exam{border:2px solid #1e293b;border-radius:2mm;padding:1.6mm 2.2mm;margin-bottom:2mm;font-size:8.6pt}.ex5{display:grid;grid-template-columns:repeat(5,1fr);gap:1.5mm;margin:1.2mm 0}.ex5 span{background:#f1f5f9;border-radius:1.2mm;padding:1mm 1.4mm;font-size:8pt;font-weight:700;line-height:1.35}.ex5 i{font-weight:400;font-family:'Noto Serif',serif}.calm{font-size:8.4pt;color:#334155}
.tops{border:1.5px solid #ea580c;border-radius:2mm;padding:1.5mm 2mm;margin-bottom:2mm;font-size:8pt;line-height:1.7}.tops b{color:#c2410c}.tp{display:inline-block;margin-right:3mm}
h2{font-size:11pt;font-weight:800;margin:2mm 0 1mm;border-left:4px solid #1e293b;padding-left:2mm}
.card{border:1px solid #bbb;border-radius:1.5mm;padding:1.6mm 2.2mm;margin-bottom:1.8mm;break-inside:avoid}
.ps{font-family:'Noto Serif',serif;font-size:9.4pt;line-height:1.62;text-align:justify}
.chunk{font-family:'Noto Sans KR';font-weight:800;color:#1e293b}.sub{font-family:'Noto Sans KR';font-weight:700;font-size:8.6pt;color:#334155;background:#e2e8f0;padding:0 1.2mm;border-radius:1mm}
mark{padding:.2mm .4mm;border-radius:.8mm;-webkit-box-decoration-break:clone}mark.h2{background:#fed7aa}mark.h1{background:#fef9c3}
mark b{color:#b91c1c;font-weight:700}mark.h1 b{color:#a16207}
sup{font-family:'Noto Sans KR';font-size:6.6pt;font-weight:800;color:#c2410c;margin-left:.4mm}mark.h1 sup{color:#a16207}
.nts{display:grid;grid-template-columns:1fr 1fr;gap:.6mm 3mm;margin-top:1.2mm;border-top:1px dashed #ccc;padding-top:1mm}
.nt{font-size:7.7pt;line-height:1.38}.nt .no{font-weight:800;color:#c2410c;margin-right:1mm}.nt.l1 .no{color:#a16207}.nt .pt{font-weight:700}.nt .sw{display:block;color:#475569;padding-left:4mm}.nt .sw .kx{color:#fff;background:#1e293b;border-radius:.8mm;padding:0 1mm;font-weight:700}
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">'
head = ('<h1>대진고2 3·4과 본문 · 서술형 문법 콕 집기</h1><div class="sub0">본문 전체에 서술형(배열·고쳐 쓰기·조건 영작)에 나올 만한 문법을 칠했어요. 칠한 부분의 <b style="color:#b91c1c">빨간 낱말</b>이 채점 포인트예요.</div>'
        '<div class="legend"><span style="background:#fed7aa">★★ 서술형 1순위 (%d)</span><span style="background:#fef9c3">★ 어법 주의 (%d)</span></div>'
        '<div class="exam"><b>대진고 서술형은 이 5가지 틀에서 나와요</b> (10/2 2학기 1차 · 1학기 시험지)'
        '<div class="ex5"><span>① If 빼고 도치 영작<br><i>Were that the case, ~</i></span><span>② 어법 틀린 문장 고쳐 쓰기<br><i>수일치 · 능동/수동 · 관계사</i></span><span>③ 첫 글자 요약어 · 본문 단어 바꿔 요약</span><span>④ the 비교급 · so/such ~ that 영작</span><span>⑤ 보기 배열<br><i>not A but B</i></span></div>'
        '<div class="calm">겁먹지 않아도 돼요. 서술형은 새 문장이 아니라 <b>아래 칠한 본문 문장</b>을 바꿔서 나와요. <b>[기출 ○형]</b> 표시 문장부터 소리 내어 3번 읽고, 빨간 낱말을 가리고 써 보세요.</div></div>'
        '<div class="tops"><b>★★ 1순위 한눈에</b> &nbsp;%s</div>') % (len(top), len(H) - len(top), summ)
doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>' + head + body + '</body></html>'
OUT = '/home/claude/out/djhl/'; os.makedirs(OUT, exist_ok=True); name = '대진고2_3·4과_본문_서술형문법_콕집기.pdf'
open(OUT + name.replace('.pdf', '.html'), 'w', encoding='utf-8').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + name.replace('.pdf', '.html')); pg.wait_for_timeout(1500)
    pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True); b.close()
import pypdf; print(len(pypdf.PdfReader(OUT + name).pages), len(top), len(H))
