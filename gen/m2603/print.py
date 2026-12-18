# 12/17 예비고2 3월 학평 18~45 종이 해설지 (앱 없이 오답노트 숙제용) — p1~p4.py 그대로 사용
import sys, os, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import D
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
    from build import optline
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
.must{border:3px solid #dc2626;background:#fff7ed;border-radius:3mm;padding:3mm 4mm;margin:3mm 0 4mm}.mh{font-size:15pt;font-weight:900;color:#dc2626;margin-bottom:2mm}.mr{display:grid;grid-template-columns:22mm 1fr;align-items:center;gap:2mm;font-size:10.5pt;padding:1.5mm 0;border-top:1px dashed #fdba74}.mn{font-size:20pt;font-weight:900;color:#fff;background:#dc2626;border-radius:2mm;text-align:center;padding:1mm 0}
</style>'''
MUST = [('32', '<b>오답률 1위 74.7%</b> · 빈칸 [3점] 일상의 미학(듀이) — <b>not in A but in B</b> 구조: 감각 안이 아니라 \'모든 평범한 경험\' 속.'),
        ('33', '<b>2위 73.0%</b> · 빈칸 [3점] 도덕적 우월성 — 비교 대상도 <b>도덕적 행위자</b>여야, 같은 기준을 둘 다에 적용.'),
        ('34', '<b>3위 69.4%</b> · 빈칸 [3점] AI와 침묵 — 빈칸 뒤 <b>Yet</b>(소리 > 침묵 선호)과 반대 방향: 침묵 = 의미 있는 데이터.'),
        ('24', '<b>4위 66.3%</b> · 제목 [3점] 헤드폰 vs 스피커 — room = <b>Space</b>, signal path = <b>Route</b> 말 바꾸기 찾기.'),
        ('39', '<b>5위 65.9%</b> · 삽입 [3점] 압력과 물질 — <b>But … trivial</b>: 우리가 겪는 압력 → 행성 규모로 화제 전환.')]
import base64 as _b
IMG = '<img src="data:image/png;base64,%s" style="width:70mm;border:1px solid #ddd;border-radius:2mm">' % _b.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'top15.png'), 'rb').read()).decode()
MBOX = ('<div class="must"><div class="mh">★ 주말 숙제 · 오답률 TOP 5 — 다 맞았어도 꼭 분석</div>' + ''.join('<div class="mr"><span class="mn">%s</span><span>%s</span></div>' % m for m in MUST) + '</div>'
  '<div style="display:flex;gap:4mm;align-items:flex-start;margin-bottom:3mm">' + IMG + '<div style="font-size:10pt"><b>전국 오답률</b><br>2026학년도 고2 3월 모의고사 영어 오답률 상위 문항이에요(노란 배경 = 3점). 상위 5개(32·33·34·24·39)가 주말 숙제예요.<br><br>TOP 5 중 3개가 <b>빈칸</b> — 빈칸 앞뒤의 <b>but · Yet · not A but B</b>로 방향을 먼저 잡고, 각 쪽 ③ <b>막힌 문장</b>을 꼭 끊어 읽어 보세요.</div></div>')
cover = '''<section class="cover"><h1>예비고2 · 2026년 3월 고2 학력평가 18~45번 해설지</h1>
'''+MBOX+'''<p><b>숙제 순서</b> ① 틀린 번호(찍어서 맞힌 번호도)의 쪽을 펴서 단어 → 형광 본문 → 화살표 해설 → 선지별 이유 → 흐름 → 막힌 문장 순서로 읽기<br>② 해설지를 덮고 <b>독해 오답노트 뒷면</b>을 내 말로 채우기<br>③ 다음 날 · 3일 뒤 · 7일 뒤 안 보고 다시 풀기</p>
<p><b>정답</b> 18 ⑤ · 19 ① · 20 ⑤ · 21 ② · 22 ④ · 23 ② · 24 ② · 25 ④ · 26 ③ · 27 ③ · 28 ④ · 29 ④ · 30 ③ · 31 ① · 32 ⑤ · 33 ⑤ · 34 ④ · 35 ④ · 36 ⑤ · 37 ② · 38 ④ · 39 ③ · 40 ① · 41 ③ · 42 ⑤ · 43 ② · 44 ③ · 45 ③</p>
<p>표시 <mark class="c">단서</mark> <mark class="k">정답 근거</mark> · 막힌 문장의 <u class="s">주어</u><sub>S</sub> <u class="v">동사</u><sub class="v">V</sub> · 선지 이유 = 정답 / 반대 / 없는 말 / 일부만 / 너무 넓음</p></section>'''
doc = '<!DOCTYPE html><html><head><meta charset="utf-8">' + CSS + '</head><body>' + cover + ''.join(pages) + '</body></html>'
OUT = '/home/claude/out/m2603'; os.makedirs(OUT, exist_ok=True); hp = OUT + '/hs.html'; open(hp, 'w').write(doc)
from playwright.sync_api import sync_playwright
PDF = OUT + '/예비고2_2026_3월_고2학평_18-45_해설지.pdf'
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
