# 12/4 발산중2판(bswv/wv.py 원문판 HTML용) ← m1shwv/ws.py 복사 — 원본: m1wv/ws.py
# 12/3 중1 원문판 → 빈칸 채우기 워크시트 (선생님: 노란 하이라이트 부분을 아이들이 채워 넣게)
# l5b.py / l67.py 가 만든 원문판 HTML을 그대로 읽어서: 노란 칠(b.k·b.g) → 빈칸(낱말마다 첫 글자 + 밑줄), 정답이 보이는 콕·표현 한눈에 칸은 뺌
# 초록 칠도 빈칸(17:34 선생님). 빨간 밑줄·해석·인물 콕은 그대로(힌트). ★ 꼭 외울 문장은 3쪽에 따로(빈칸 + 통째로 써 보기 줄). 정답지 = 원문판 PDF. 사용: python3 ws.py 5 6 7
import sys, os, re, html
from bs4 import BeautifulSoup
OUT = '/home/claude/out/bswv/'
SRC = {'7': 'l7.html', '8': 'l8.html', 'ex': 'lex.html'}
def blank(word):
    m = re.match(r"^([A-Za-z])([A-Za-z'’\-]*)([^A-Za-z]*)$", word)
    if not m: return '<span class="bw" style="min-width:%.1fmm"></span>' % (2.4 * len(word) + 3)
    a, rest, tail = m.groups()
    n = len(a + rest)
    return '<span class="bw" style="min-width:%.1fmm"><i>%s</i></span>%s' % (2.3 * n + 2.5, a, html.escape(tail))
for no in sys.argv[1:] or ['7', '8']:
    s = BeautifulSoup(open(OUT + SRC[no], encoding='utf-8').read(), 'html.parser')
    n = 0
    for b in s.select('b.k, b.g, b.v'):
        words = b.get_text().split()
        b.replace_with(BeautifulSoup(' '.join(blank(w) for w in words), 'html.parser')); n += len(words)
    for k in s.select('.box .kok'):
        if k.find('span') and k.find('span').get_text() in ('콕', '함정'): k.decompose()
    for box in s.select('.box.sum'):
        if '대화문 주요 표현' in box.get_text(): box.decompose()
    for t in s.select('.top b'):
        t.string = re.sub(r' — .*$', '', t.get_text()) + ' — 빈칸 채우기 워크시트'
    for t in s.select('.top span'):
        t.string = t.get_text() + '   이름 ________'
    for g in s.select('.guide'):
        body = 'p2' in g.find_parent('div', class_='page').get('class', [])
        g.clear(); g.append(BeautifulSoup('<b>이렇게 풀어요</b> ① 본문을 읽으며 빈칸(첫 글자 힌트) 채우기 — 문법이 걸린 곳이에요 ② <b class="c">빨간 밑줄</b>·빨간 콕은 내용 힌트 ③ ★ 문장 빈칸까지 채우고 원문판으로 채점' if body else '<b>이렇게 풀어요</b> ① 대화를 소리 내어 읽으며 빈칸(첫 글자 힌트)을 채우기 ② 작은 해석을 보고 뜻에 맞게 ③ 다 쓰면 원문판으로 채점 → 틀린 표현은 3번 쓰기', 'html.parser'))
    must = s.select_one('.box.must')
    items = []
    for li in must.select('li'):
        en = li.select_one('.en').decode_contents(); ko = li.select_one('.ko'); tg = ko.select_one('.tg').get_text(); ko.select_one('.tg').decompose()
        items.append('<li><div class="mk">%s<!-- %s --></div><div class="en">%s</div><div class="wl"></div><div class="wl"></div></li>' % (ko.get_text().strip(), tg, en))
    must.decompose()
    if no == 'ex':   # 빈칸이 들어가면 줄이 높아져 2쪽(지문 3·4)이 넘침 → 지문 4를 새 쪽으로
        import copy
        pgs = s.select('.page'); p2_ = pgs[1]; np_ = copy.copy(p2_); p2_.insert_after(np_)
        c2, cn = p2_.select_one('.cols'), np_.select_one('.cols')
        kids2 = [k for k in c2.children if getattr(k, 'name', None)]; kidsn = [k for k in cn.children if getattr(k, 'name', None)]
        at = next(i for i, k in enumerate(kids2) if 'Reading Material 4' in k.get_text())
        for k in kids2[at:]: k.decompose()
        for k in kidsn[:at]: k.decompose()
    for pg_ in s.select('.page'):   # ★칸만 있던 쪽(외부지문)은 비었으니 뺌
        c_ = pg_.select_one('.cols')
        if c_ is not None and not c_.get_text(strip=True): pg_.decompose()
    sub = s.select('.top span')[0].get_text()
    CH = int(os.environ.get('CH', '7' if no == 'ex' else '6'))
    for i in range(0, len(items), CH):
        p3 = BeautifulSoup('<div class="page p3"><div class="top"><b>%s★ 꼭 외울 문장 — 빈칸 + 통째로 쓰기%s</b><span>%s</span></div>'
                       '<div class="guide"><b>이렇게 풀어요</b> ① 우리말을 보고 빈칸 채우기(첫 글자 힌트) ② 아래 두 줄에 문장 전체를 보지 않고 써 보기 ③ 원문판으로 채점</div><ol class="m3" start="%d">%s</ol></div>' % ('외부지문 ' if no == 'ex' else no + '과 ', ' (%d)' % (i // CH + 1) if len(items) > CH else '', sub, i + 1, ''.join(items[i:i + CH])), 'html.parser')
        s.body.append(p3)
    css = s.new_tag('style')
    css.string = ('.bw { display: inline-block; border-bottom: 1px solid #111; height: 1.15em; vertical-align: -0.15em; margin: 0 0.4mm; position: relative }'
                  ' .bw i { position: absolute; left: 0.4mm; bottom: 0; font-style: normal; font-size: 0.8em; color: #9ca3af; font-family: "Noto Sans KR", sans-serif }'
                  ' .en { line-height: 1.55 !important } .p2 .en { line-height: ' + os.environ.get('LH', '1.5') + ' !important }'
                  ' .m3 { margin: 1mm 0 0 6mm; font-size: 10pt } .m3 li { margin: 0 0 2.6mm; break-inside: avoid } .m3 .mk { font-size: 9pt; color: #374151; margin-bottom: 0.6mm } .m3 .en { font-size: 11.6pt !important; line-height: 1.6 !important }'
                  ' .m3 .wl { border-bottom: 0.8px solid #9ca3af; height: 6.6mm } .tg { color: #b45309; font-weight: 700; font-size: 8pt }')
    s.head.append(css)
    path = OUT + 'ws%s.html' % no
    open(path, 'w', encoding='utf-8').write(str(s))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={'width': 794, 'height': 1123})
        pg.goto('file://' + path); pg.wait_for_timeout(1500)
        over = pg.evaluate("[...document.querySelectorAll('.cols, .p3')].map(c=>{var r=c.getBoundingClientRect();var m=0;[...c.querySelectorAll('*')].forEach(e=>{var q=e.getBoundingClientRect();m=Math.max(m,q.right-r.right,q.bottom-r.bottom)});return Math.round(m)})")
        pdf = OUT + ('발산중2_외부지문1-4_빈칸채우기_워크시트.pdf' if no == 'ex' else '발산중2_%s과_빈칸채우기_워크시트.pdf' % no)
        pg.pdf(path=pdf, prefer_css_page_size=True, print_background=True); br.close()
    print(no, '빈칸 낱말', n, 'overflow', over)
