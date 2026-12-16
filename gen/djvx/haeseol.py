# 12/16 대진고2 기말 최종 예상 1·2회 친절한 해설지 (set4·set5 데이터에서)
import html, re, importlib, os, sys
sys.path.insert(0, '.')
from xcommon import C, PTS, WPTS
from playwright.sync_api import sync_playwright
E = lambda s: html.escape(s, quote=False)
def plain(s): return re.sub(r'<[^>]+>', '', s)
def card_mc(k, x):
    lines = x['ex'].split('\n')
    core = lines[0].replace('핵심 ▶ ', ''); point = lines[-1].replace('포인트 ▶ ', ''); opt = lines[1:-1]
    rows = ''
    for i, l in enumerate(opt):
        ok = '← 정답' in l
        t = l[1:].replace(' ← 정답 · ', ' ').strip()
        o = x['opts'][i]
        otxt = '' if o in C else ' <span class="ot">%s</span>' % E(plain(o))
        rows += '<div class="op%s"><b>%s</b>%s<br><span class="nt">%s</span></div>' % (' ok' if ok else '', C[i], otxt, E(t))
    return ('<div class="card"><div class="hd"><span class="no">%d</span> <span class="src">%s</span> <span class="ans">정답 %s</span> <span class="pts">%.1f점</span></div>'
            '<div class="q">%s</div><div class="core"><b>이렇게 풀어요</b> %s</div><div class="ops">%s</div><div class="pt"><b>기억할 것</b> %s</div></div>') % (
        k + 1, E(x['src']), C[x['ans']], PTS[k], plain(x['stem']), E(core), rows, E(point))
def card_w(w, x):
    ex = x['ex'].split('\n')
    bl = ''.join('<div class="bl"><b>%s</b> %s</div>' % (E(b['label'] or '정답'), ' / '.join('<span class="an">%s</span>' % E(a) for a in b['ans'])) for b in x['blanks'])
    body = '<br>'.join(E(l) for l in ex)
    return ('<div class="card w"><div class="hd"><span class="no">논술형 %d</span> <span class="src">%s</span> <span class="pts">%d점</span></div>'
            '<div class="q">%s</div><div class="core"><b>모범 답안</b><br><span class="an big">%s</span></div><div class="ops">%s</div><div class="pt"><b>채점 포인트 · 자주 틀리는 것</b><br>%s</div>'
            '<div class="tip">대소문자·끝 마침표는 상관없어요. 조건(유의어 사용·어형 변화·단어 수)을 하나라도 어기면 감점이에요.</div></div>') % (
        w + 1, E(x['src']), WPTS[w], plain(x['stem']), E(x['model']), bl, body)
CSS = '''<style>@page{size:A4;margin:11mm 11mm 12mm;@bottom-center{content:counter(page) ' / ' counter(pages);font-size:8pt}}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans KR',sans-serif;font-size:10pt;color:#111;line-height:1.55}
h1{font-size:17pt;text-align:center;font-weight:800}.sub{text-align:center;color:#475569;font-size:9.6pt;margin:1mm 0 3mm}
table.key{border-collapse:collapse;width:100%;margin:2mm 0 3mm}table.key td,table.key th{border:1px solid #888;text-align:center;padding:1mm;font-size:10pt}table.key th{background:#f1f5f9}
.how{border:1.5px solid #ea580c;border-radius:2mm;padding:2.5mm 3.5mm;margin-bottom:4mm;font-size:9.8pt}
.card{border:1px solid #bbb;border-radius:2mm;padding:2.6mm 3.2mm;margin-bottom:3.2mm;break-inside:avoid}
.hd{display:flex;gap:2.5mm;align-items:center;margin-bottom:1.2mm}.no{background:#1e293b;color:#fff;font-weight:800;border-radius:1mm;padding:0 2mm}.src{color:#475569;font-size:9pt}
.ans{background:#ea580c;color:#fff;font-weight:800;border-radius:1mm;padding:0 2mm}.pts{margin-left:auto;font-size:8.6pt;color:#64748b}
.q{font-size:9.4pt;color:#334155;margin-bottom:1.2mm}.core{background:#fff7ed;border-radius:1.5mm;padding:1.6mm 2.4mm;margin-bottom:1.4mm}
.ops{display:grid;grid-template-columns:1fr;gap:.8mm;margin-bottom:1.4mm}.op{font-size:9.4pt;padding:.6mm 1.6mm;border-left:3px solid #e2e8f0}.op.ok{border-left-color:#16a34a;background:#f0fdf4}
.op b{margin-right:1.5mm}.ot{font-family:'Noto Serif',serif;font-size:9.2pt}.nt{color:#334155}
.pt{font-size:9.4pt;color:#1e3a8a}.an{font-family:'Noto Serif',serif;font-weight:700}.an.big{font-size:10.4pt}.bl{font-size:9.4pt}.tip{font-size:8.6pt;color:#64748b;margin-top:1mm}
.pb{break-before:page}h2{font-size:13pt;border-left:5px solid #1e293b;padding-left:2.5mm;margin:1mm 0 3mm}
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">'
OUT = '/home/claude/work/djvx/'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for n, mod in ((1, 'set4'), (2, 'set5')):
        I = importlib.import_module(mod).I
        mcs = [x for x in I if x['t'] == 'mc']; ws = [x for x in I if x['t'] == 'write']
        key = '<table class="key"><tr><th>번호</th>%s</tr><tr><th>정답</th>%s</tr><tr><th>번호</th>%s</tr><tr><th>정답</th>%s</tr></table>' % (
            ''.join('<td>%d</td>' % (i + 1) for i in range(10)), ''.join('<td><b>%s</b></td>' % C[x['ans']] for x in mcs[:10]),
            ''.join('<td>%d</td>' % (i + 11) for i in range(10)), ''.join('<td><b>%s</b></td>' % C[x['ans']] for x in mcs[10:]))
        how = ('<div class="how"><b>해설 보는 법</b> · <b>이렇게 풀어요</b> = 정답을 찾는 길 · 선지마다 ✔(맞는 이유) / ✘(틀린 이유) · <b>기억할 것</b> = 시험장에서 떠올릴 한 줄(어휘 프린트 유의어·반의어 짝 포함)<br>'
               '틀린 문제는 <b>이렇게 풀어요</b>를 읽고 지문으로 돌아가 근거 문장에 밑줄을 쳐 보세요. 어휘 문제는 <b>기억할 것</b>의 유의어 짝을 소리 내어 두 번 읽어요.</div>')
        cards = ''.join(card_mc(k, x) for k, x in enumerate(mcs))
        wc = ''.join(card_w(w, x) for w, x in enumerate(ws))
        doc = ('<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body><h1>대진고2 기말 최종 예상 %d회 · 친절한 해설지</h1><div class="sub">선택형 20문항(75점) + 논술형 5문항(25점) · 정답 → 풀이 → 선지별 이유 → 기억할 것</div>' % n
               + key + how + '<h2>선택형</h2>' + cards + '<h2 class="pb">논술형</h2>' + wc + '</body></html>')
        hp = OUT + '해설%d.html' % n; open(hp, 'w', encoding='utf-8').write(doc)
        pg.goto('file://' + hp); pg.wait_for_timeout(1500)
        pg.pdf(path=OUT + '대진고2_기말_최종예상_%d회_친절한해설지.pdf' % n, prefer_css_page_size=True, print_background=True)
    b.close()
import pypdf
for n in (1, 2): print(n, len(pypdf.PdfReader(OUT + '대진고2_기말_최종예상_%d회_친절한해설지.pdf' % n).pages))
