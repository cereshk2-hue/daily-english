import html, os, random, re
from round2 import Q
from playwright.sync_api import sync_playwright
E = lambda s: html.escape(s, quote=False)
def shuf(order):
    r = random.Random('2|' + '|'.join(order)); nxt = {(order[i], order[i + 1]) for i in range(len(order) - 1)}
    for _ in range(20000):
        o = order[:]; r.shuffle(o)
        if o[0] != order[0] and not any((o[i], o[i + 1]) in nxt for i in range(len(o) - 1)): return o
    raise ValueError(order)
TAG = {'배열': '보기 배열', '영작': '조건 영작', '고쳐쓰기': '틀린 문장 고쳐 쓰기', '바꿔쓰기': '바꿔 쓰기'}
qs = ''; ks = ''; cur = None
for n, (les, kind, q, bx, cond, ans, ex) in enumerate(Q, 1):
    if les != cur:
        cur = les; qs += '<h2>%s %s</h2>' % (les, {'3과': 'Life Is a Sum of Choices', '4과': 'Create a Greener Tomorrow'}[les])
    box = ''
    if kind == '고쳐쓰기': box = '<div class="sbox">%s</div>' % ''.join('<p>%s</p>' % x for x in bx)
    elif bx: box = '<div class="sbox c">&lt;보 기&gt;<br>%s</div>' % ' / '.join(shuf(bx))
    cd = '<div class="cond">&lt;조건&gt; %s</div>' % ' '.join('◦ ' + x for x in cond) if cond else ''
    qs += '<div class="bq"><div class="bqh"><b>%d.</b> <span class="tg">%s</span> %s</div>%s%s<div class="ln"></div><div class="ln"></div></div>' % (n, TAG[kind], q, box, cd)
    ks += '<div class="ky"><b>%d.</b> <span class="tg">%s</span><br>%s<br><span class="kx2">▶ %s</span></div>' % (n, TAG[kind], '<br>'.join('<span class="an">%s</span>' % E(a) for a in ans), E(ex))
CSS = '''<style>@page{size:A4;margin:11mm 12mm 12mm;@bottom-center{content:counter(page) ' / ' counter(pages);font-size:9pt}}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans KR',sans-serif;font-size:11pt;color:#111}
h1{font-size:17pt;font-weight:800;text-align:center}.sub{text-align:center;font-size:10pt;color:#444;margin:1mm 0 3mm}
h2{font-size:12.5pt;font-weight:800;margin:3mm 0 2mm;border-left:5px solid #1e293b;padding-left:2.5mm}
.bq{margin-bottom:5mm;break-inside:avoid}.bqh{font-size:11.5pt;line-height:1.55}.tg{font-size:8.8pt;background:#1e293b;color:#fff;border-radius:1mm;padding:.2mm 1.6mm;margin:0 1mm;vertical-align:1px}
.sbox{border:1px solid #555;padding:1.8mm 2.6mm;margin:1.6mm 0;font-family:'Noto Serif',serif;font-size:11pt;line-height:1.65}.sbox.c{text-align:center}.cond{font-size:9.8pt;color:#334155;margin:1mm 0}
.ln{border-bottom:1px solid #888;height:10mm}.keys{break-before:page}.kcols{columns:2;column-gap:6mm}.ky{break-inside:avoid;margin-bottom:2.4mm;font-size:9.4pt;line-height:1.45}.an{font-family:'Noto Serif',serif;font-weight:700;font-size:10pt}.kx2{color:#475569}
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">'
doc = ('<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body><h1>대진고2 3·4과 본문 서술형 2차 (24문항)</h1>'
       '<div class="sub">대진고 시험지 서술형 모양 그대로 · 1차와 다른 문장 · 조건(어형 변화 · 추가 단어 · 단어 수)에 먼저 동그라미 치고 쓰세요</div>' + qs +
       '<section class="keys"><h1 style="font-size:14pt;margin-bottom:3mm">서술형 2차 정답 · 해설</h1><div class="sub">대소문자 · 마침표 · 쉼표 차이는 맞은 것으로 보세요 · (★번호)는 콕 집기 프린트의 문장 번호</div><div class="kcols">' + ks + '</div></section></body></html>')
OUT = '/home/claude/out/djhl/'; name = '대진고2_3·4과_본문_서술형_2차_24문항.pdf'
open(OUT + name.replace('.pdf', '.html'), 'w', encoding='utf-8').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + name.replace('.pdf', '.html')); pg.wait_for_timeout(1500)
    pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True); b.close()
import pypdf; print(len(pypdf.PdfReader(OUT + name).pages))
