# 12/18 고3 미니모의고사 2회 종이 해설지 (프린트만) — gen/m2603/print.py 틀 그대로
import sys, os, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import D, optline
C = '①②③④⑤'
E = lambda s: html.escape(s, quote=False)
def mk(s): return E(s).replace('[[clue|', '<mark class="c">').replace('[[key|', '<mark class="k">').replace(']]', '</mark>')
def sv(s): return re.sub(r'\[\[v\|(.+?)\]\]', r'<u class="v">\1</u><sub class="v">V</sub>', re.sub(r'\[\[s\|(.+?)\]\]', r'<u class="s">\1</u><sub>S</sub>', E(s)))
def ent(h): return h  # chain·why는 HTML 조각 그대로
pages = []
for p in D:
    marks = p.get('marks', {}); para = ''
    for i, (e, k) in enumerate(p['sents']):
        m = marks.get(i)
        if m:
            tag, phr, note = m; ee = e
            for ph, cls in phr: ee = ee.replace(ph, '[[%s|%s]]' % ('key' if cls == 'key' else 'clue', ph), 1)
            para += '<p>%s<span class="en">%s</span><span class="ko">%s</span></p>' % ('<b class="tg">%s</b>' % E(tag) if tag else '', mk(ee), E(note or k))
        else: para += '<p><span class="en">%s</span><span class="ko">%s</span></p>' % (E(e), E(k))
    ans = ' · '.join('%s번 %s' % (re.match(r'\d+', q['stem']).group(0), C[q['a']]) for q in p['qs'])
    voc = ''.join('<span><b>%s</b> %s</span>' % (E(w), E(m)) for w, m in p['vocab'])
    chain = ''.join(('<div class="ar">↓</div>' if i else '') + '<div class="cb %s"><b>%s</b> %s</div>' % ({'정답': 'ok', '함정': 'tr'}.get(k, ''), E(k), t) for i, (k, t) in enumerate(p['chain']))
    why = ''.join('<div class="wy%s"><span>%s</span><b>%s</b><span>%s</span></div>' % (' ok' if t.startswith('정답') and '아님' not in t else '', C[i], E(t), optline(p, i).replace('<br>', '<br>', 2) + x) for i, (t, x) in enumerate(p['why']))
    f = p['flow']; ce, cut, ck, cw = p['crux']
    pages.append('''<section><div class="in"><div class="hd"><h2>%s번 · %s</h2><span class="st">%s</span><span class="an">정답 %s</span></div>
<div class="voc"><b class="lb">① 모르는 단어</b>%s</div>
<div class="leg"><mark class="c">단서</mark> <mark class="k">정답 근거</mark></div><div class="para">%s</div>
<div class="two"><div><div class="sh">왜 이게 답일까 (단서 → 근거 → 정답)</div>%s</div>
<div><div class="sh">④ 정답은 왜 이것뿐일까</div>%s
<div class="sh">② 글의 흐름</div><div class="fl"><div><b>처음</b>%s</div><div><b>중간</b>%s</div><div><b>끝</b>%s</div><div class="yj"><b>한 줄 요지</b>%s</div></div></div></div>
<div class="cx"><div class="sh r">③ 막힌 문장 · 이 문장 해석 못 하면 못 풀어요</div><div class="en">%s</div><div class="cut">%s</div><div class="ko2">%s</div><div class="why">%s</div></div></div></section>''' % (
        p['no'], E(p['ty']), E(p['story']), ans, voc, para, chain, why, f[0], f[1], f[2], f[3], sv(ce), E(cut).replace(' / ', ' <i>/</i> '), E(ck), cw))
CSS = '''<style>@page{size:A4;margin:9mm 10mm 10mm;@bottom-center{content:counter(page);font-size:8pt;color:#666}}*{box-sizing:border-box}
body{font-family:'Noto Sans CJK KR','Noto Sans KR',sans-serif;font-size:9.3pt;color:#111;line-height:1.45;margin:0}
section{page-break-after:always}h1{font-size:17pt;margin:0 0 2mm}.cover p{font-size:10.5pt}
.hd{display:flex;align-items:baseline;gap:3mm;border-bottom:2.5px solid #1e3a8a;padding-bottom:1mm;margin-bottom:2mm}.hd h2{font-size:14pt;margin:0}.st{color:#555}.an{margin-left:auto;font-weight:800;color:#c2410c;font-size:11pt}
.voc{font-size:8.6pt;line-height:1.55;margin-bottom:2mm}.voc span{display:inline-block;margin-right:3.2mm}.voc b{font-family:'Noto Serif',serif}.lb{color:#1e3a8a;margin-right:2mm;font-family:inherit!important}
.leg{font-size:8pt;color:#555;margin-bottom:1mm}mark{border-radius:2px;padding:0 1px}mark.c{background:#fef08a}mark.k{background:#fdba74}
.para p{margin:0 0 1.1mm}.para .en{font-family:'Noto Serif',serif;font-size:9.6pt}.para .ko{display:block;font-size:8.2pt;color:#555}.tg{display:inline-block;background:#1e3a8a;color:#fff;font-size:7.5pt;border-radius:2px;padding:0 1.2mm;margin-right:1mm}
.two{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:2mm}.sh{font-weight:800;color:#1e3a8a;margin:1.5mm 0 1mm;font-size:9.6pt}.sh.r{color:#b91c1c}
.cb{border:1.5px solid #1e3a8a;border-radius:2.5mm;padding:1.2mm 2mm;font-size:8.7pt}.cb b{color:#1e3a8a;margin-right:1mm}.cb.ok{border-color:#15803d;background:#f0fdf4}.cb.ok b{color:#15803d}.cb.tr{border-color:#b91c1c;background:#fef2f2}.cb.tr b{color:#b91c1c}.ar{text-align:center;color:#1e3a8a;line-height:1}
.cb .en,.wy .en{font-family:'Noto Serif',serif}.wy{display:grid;grid-template-columns:4mm 15mm 1fr;gap:1mm;font-size:8.6pt;border-bottom:1px solid #e5e7eb;padding:.8mm 0}.wy b{color:#b91c1c;font-size:8pt}.wy.ok b{color:#15803d}
.fl{border:1px solid #ccc;border-radius:2.5mm;padding:1.2mm 2mm;font-size:8.7pt}.fl div{display:grid;grid-template-columns:13mm 1fr}.fl b{color:#1e3a8a}.fl .yj{border-top:1px dashed #bbb;margin-top:1mm;padding-top:1mm;grid-template-columns:17mm 1fr}
.cx{border:2px dashed #b91c1c;border-radius:3mm;padding:1.6mm 3mm;margin-top:2.5mm}.cx .en{font-family:'Noto Serif',serif;font-size:10pt}.cut{color:#555;font-size:8.8pt;font-family:'Noto Serif',serif}.cut i{color:#c2410c;font-style:normal;font-weight:700}.ko2{font-size:9pt;margin:.6mm 0}.why{background:#eef2ff;border-radius:2mm;padding:1.2mm 2mm;font-size:8.7pt}
u.s{text-decoration:none;border-bottom:2px solid #2563eb}u.v{text-decoration:none;border-bottom:3px double #dc2626}sub{font-size:6.5pt;color:#2563eb;font-weight:800}sub.v{color:#dc2626}
.must{border:3px solid #dc2626;background:#fff7ed;border-radius:3mm;padding:3mm 4mm;margin:3mm 0 4mm}.mh{font-size:15pt;font-weight:900;color:#dc2626;margin-bottom:2mm}.mr{display:grid;grid-template-columns:22mm 1fr;align-items:center;gap:2mm;font-size:11pt;padding:1.5mm 0;border-top:1px dashed #fdba74}.mn{font-size:20pt;font-weight:900;color:#fff;background:#dc2626;border-radius:2mm;text-align:center;padding:1mm 0}
</style>'''
from data import D as _D
_C = '①②③④⑤'
KEYS = ' · '.join('%s %s' % (q['stem'].split('.')[0], _C[q['a']]) for p in _D for q in p['qs'])
MUST = [('33', '<b>오답률 1위 76.7%</b> · 빈칸 [3점] 배울 것은 문화마다 다르다 → 그런데 차이가 있으려면 사회 <b>안</b>은 규범에 순응해야. 앞부분(다양성)에 끌린 오답이 많았어요.'),
        ('34', '<b>2위 76.5%</b> · 빈칸 [3점] 구도 + <b>시간 속 반복 패턴</b> = 리듬. \'공간\'만 말하는 선지(분포·배열)를 거르는 게 핵심.'),
        ('42', '<b>3위 70.9%</b> · 장문 어휘 [3점] It가 이어 가는 같은 논리 안에서 (b) contradicts만 방향이 반대 → supports.')]
import base64 as _b
IMG = '<img src="data:image/png;base64,%s" style="width:150mm;border:1px solid #ddd;border-radius:2mm">' % _b.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grade.png'), 'rb').read()).decode()
cover = ('''<section class="cover"><div class="in"><h1>2027학년도 대학수학능력시험 영어 해설지 (짝수형 · 18~45번)</h1>
<p>짝수형 선지 순서 기준 · 한 지문 한 쪽 · 영어 선지는 해석까지</p>
<div class="must"><div class="mh">★ 오답률 TOP 3 — 다 맞았어도 꼭 분석</div>'''
 + ''.join('<div class="mr"><span class="mn">%s</span><span>%s</span></div>' % m for m in MUST) + '''</div>
<div style="display:flex;flex-direction:column;gap:1mm;align-items:center;margin-bottom:2mm">''' + IMG + '''<div style="font-size:9.5pt"><b>2027 수능 영어 등급 분포</b><br>1등급(90점 이상) 9.76% · 1~3등급 합계 57.88%.<br><br>오답률은 EBSi 응답 분석 기준(33·34·42). TOP 3가 모두 <b>3점</b> — 빈칸·장문 어휘에서 등급이 갈렸어요.</div></div>
<p><b>정답</b> ''' + KEYS + '''</p>
<p><b>오답 순서</b> ① 틀린 번호(찍어서 맞힌 번호도) 쪽을 펴서 <b>단어부터</b> 외우기 → ② 형광 본문을 해석과 함께 읽기 → ③ 화살표 해설 → ④ 선지별 이유(영어 선지는 해석까지) → ⑤ 막힌 문장 끊어 읽기 → ⑥ 해설지를 덮고 오답노트 쓰기 → ⑦ 다음 날 다시 풀기</p>
<p>표시 <mark class="c">단서</mark> <mark class="k">정답 근거</mark> · 막힌 문장의 <u class="s">주어</u><sub>S</sub> <u class="v">동사</u><sub class="v">V</sub> · 선지 이유 = 정답 / 반대 / 없는 말 / 일부만</p></div></section>''')
doc = '<!DOCTYPE html><html><head><meta charset="utf-8">' + CSS + '</head><body>' + cover + ''.join(pages) + '</body></html>'
OUT = '/home/claude/out/sn27'; os.makedirs(OUT, exist_ok=True); hp = OUT + '/hs.html'; open(hp, 'w').write(doc)
from playwright.sync_api import sync_playwright
PDF = OUT + '/2027수능_영어_짝수형_18-45_해설지.pdf'
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 718, 'height': 1000}); pg.goto('file://' + hp); pg.wait_for_timeout(1000)
    # 12/18 한 지문 = 한 쪽: 넘치는 지문만 zoom으로 줄이고 폭은 다시 꽉 채움 (A4 190mm 폭 → 718px, 278mm 높이 → 1050px)
    # 12/18 한 지문 = 한 쪽: 넘치면 내용(.in)을 비율 축소(transform)하고 폭은 다시 꽉 채움. 너무 작아지면(<0.72) 2쪽 허용
    print('fit', pg.evaluate('''() => { const H = 1030, out = []; document.querySelectorAll('section').forEach(s => {
      const inn = s.querySelector('.in'); if (!inn) return; let h = inn.scrollHeight; if (h <= H) return;
      let z = H / h; for (let k = 0; k < 6; k++) { inn.style.width = (100 / z) + '%'; h = inn.scrollHeight; z = Math.min(1, H / h); }
      const name = (s.querySelector('h2') || {}).textContent.slice(0, 6);
      if (z < 0.72) { inn.style.width = ''; out.push(name + ' 2쪽'); return; }
      inn.style.width = (100 / z) + '%'; inn.style.transform = 'scale(' + z + ')'; inn.style.transformOrigin = '0 0';
      s.style.height = H + 'px'; s.style.overflow = 'hidden'; out.push(name + ' ' + z.toFixed(2)); }); return out; }'''))
    pg.pdf(path=PDF, format='A4', prefer_css_page_size=True, print_background=True); b.close()
import pypdf; print('pages', len(pypdf.PdfReader(PDF).pages))
