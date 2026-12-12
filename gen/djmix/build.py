# 12/12 대진고2 끝판왕 실전 섞기 1~3 (bossdjmix1~3, 끝판왕 탭) — 세트마다 10월 고2 학평 18지문 섞음 + [상] 2 = 20문항 · 5점
import json, re, sys, os, html, random
from data import X
S = json.load(open('src.json'))['P']
C = '①②③④⑤'; NO = {'q41': '41~42번'}
num = lambda pid: NO.get(pid, pid[1:] + '번')
PIDS = ['q20', 'q21', 'q22', 'q23', 'q24', 'q29', 'q30', 'q31', 'q32', 'q33', 'q34', 'q35', 'q36', 'q37', 'q38', 'q39', 'q40', 'q41']
EXTRA = {1: [('q41', 3), ('q31', 3)], 2: [('q24', 3), ('q34', 3)], 3: [('q21', 3), ('q39', 3)]}
def sent_of(pid, key):
    ss = re.split(r'(?<=[.?!”])\s+(?=[A-Z“‘"])', ' '.join(S[pid]))
    hit = [s for s in ss if key in s]; assert hit, (pid, key); return hit[0]
def setlist(k):   # 같은 지문 [상] 문항은 그 지문 바로 다음 번호로(실전 장문처럼 한 지문 두 문항)
    L = [(p, k - 1) for p in PIDS]
    random.Random(100 + k).shuffle(L)
    for pid, j in EXTRA[k]:
        i = [x[0] for x in L].index(pid); L.insert(i + 1, (pid, j))
    return L
def assign(n, seed):
    r = random.Random(seed)
    def bt(i, cur, cnt):
        if i == n: return cur
        c = list(range(5)); r.shuffle(c)
        for p in c:
            if (cur and cur[-1] == p) or cnt[p] >= 4: continue
            cnt[p] += 1; x = bt(i + 1, cur + [p], cnt); cnt[p] -= 1
            if x: return x
    return bt(0, [], [0] * 5)
TESTS, PDFS = [], {}
for k in (1, 2, 3):
    L = setlist(k); POS = assign(20, 7 * k); items = []
    for n, ((pid, j), pos) in enumerate(zip(L, POS), 1):
        d = X[pid][j]; assert d['hard'] == (j == 3)
        cA, cB, (a0, a1), (b0, b1) = d['cA'], d['cB'], d['wA'], d['wB']
        wrong = [(cA, b0), (a0, cB), (a0, b1), (a1, b0)]
        random.Random(pid + str(j)).shuffle(wrong)
        pairs = wrong[:pos] + [(cA, cB)] + wrong[pos:]
        assert len({(p[0][0], p[1][0]) for p in pairs}) == 5
        opts = ['%s / %s' % (p[0][0], p[1][0]) for p in pairs]
        okos = ['%s / %s' % (p[0][1], p[1][1]) for p in pairs]
        words = []
        for w in [cA, cB, a0, a1, b0, b1]:
            if w[0] not in [x[0] for x in words]: words.append(list(w))
        full = d['s'].replace('(A)', '%s(%s)' % cA).replace('(B)', '%s(%s)' % cB)
        traps = []
        for w, lab in ((a0, 'A'), (a1, 'A'), (b0, 'B'), (b1, 'B')):
            ns = ''.join(C[i] for i, p in enumerate(pairs) if w in p)
            if ns: traps.append('%s %s(%s) — (%s) 자리에 안 맞아요' % (ns, w[0], w[1], lab))
        ex = '요약문 ▶ %s\n해석 ▶ %s\n근거 ▶ %s\n함정 ▶ (A) %s = %s · (B) %s = %s. %s\n난이도 ▶ %s · 5점' % (full, d['ko'], sent_of(pid, d['key']), cA[0], cA[1], cB[0], cB[1], ' / '.join(traps), '상' if d['hard'] else '중상')
        blank = '<span class="wblank"></span>'
        body = '<div class="wsum">%s</div><div class="wcols">선택지 순서: (A) / (B)</div>' % d['s'].replace('(A)', '(A) ' + blank).replace('(B)', '(B) ' + blank)
        second = n > 1 and L[n - 2][0] == pid
        items.append({'n': n, 'src': num(pid), 'pair': second, 'stem': ('윗글의 내용을 다른 각도에서 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은? <span class="pt">[5점]</span>' if second else '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은? <span class="pt">[5점]</span>'),
                      'body': body, 'opts': opts, 'en': True, 'ans': pos, 'ex': ex, 'ctx': '<div class="wbox"><p>%s</p></div>' % html.escape(' '.join(S[pid]), quote=False), 'pts': 5, 'okos': okos, 'words': words})
    TESTS.append({'id': 'bossdjmix%d' % k, 'kind': 'boss', 'retry': 1, 'title': '요약문 끝판왕 실전 섞기 %d · 10월 모고 18지문 섞음' % k, 'short': '끝판왕 실전 섞기 %d' % k,
                  'school': '대진고 2학년 · 실전 섞기 요약문 20', 'minutes': 50, 'items': items})
    PDFS[k] = (L, items)
    print(k, ''.join(C[p] for p in POS), [POS.count(i) for i in range(5)], ' '.join(num(p) for p, _ in L))
path = '/home/claude/proj/data/h2-ne-oh-L3.js'
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* DJMIX-TESTS.*?/\* /DJMIX-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = ('/* DJMIX-TESTS: 12/12 대진고2 요약문 끝판왕 실전 섞기 1~3 (gen/djmix/build.py · 손으로 고치지 말 것) */\n'
           '(function(){var P=window.PKG,N=%s;P.tests=(P.tests||[]).filter(function(t){return ["bossdjmix1","bossdjmix2","bossdjmix3"].indexOf(t.id)<0;}).concat(N);})();\n/* /DJMIX-TESTS */\n') % json.dumps(TESTS, ensure_ascii=False)
    m = re.search(r'\n/\* JB-NAMES', src)
    src = src[:m.start()] + '\n' + blk.rstrip('\n') + src[m.start():] if m else src + blk
    open(path, 'w', encoding='utf-8').write(src)
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    CSS = open('/home/claude/srcrepo/gen/agfin2/build.py', encoding='utf-8').read().split("CSS = '''")[1].split("'''")[0].replace('<style>', '').replace('</style>', '')
    CSS += '.wsum{border:1px solid #333;padding:1.5mm 2mm;margin:1mm 0;font-family:"Noto Serif",serif}.wblank{display:inline-block;width:16mm;border-bottom:1px solid #000}.wcols{font-size:8pt;color:#555}'
    FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif+KR:wght@400;700&family=Noto+Serif:ital,wght@0,400;0,700;1,700&display=swap" rel="stylesheet">'
    E = lambda s: html.escape(s, quote=False)
    OUT = '/home/claude/out/djmix/'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, (L, items) in PDFS.items():
            qs = ''
            for it in items:
                o = ''.join('<div class="fo"><b>%s</b><span>%s</span></div>' % (C[i], E(x)) for i, x in enumerate(it['opts']))
                st = re.sub(r'<span class="pt">\[5점\]</span>', '[5점]', it['stem'])
                qs += '<div class="q"><div class="stem"><b class="n">%d.</b> %s <small style="color:#666">%s</small></div><div class="pas">%s</div>%s%s</div>' % (it['n'], st, it['src'], '' if it['pair'] else it['ctx'], it['body'].replace('<div class="wcols">선택지 순서: (A) / (B)</div>', '<div class="wcols">(A) ······ (B)</div>'), o)
            qs = re.sub(r'([①②③④⑤])', r'<span class="cn">\1</span>', qs)
            head = '<div class="hd"><div class="s">대진고2 요약문 끝판왕 · 실전 섞기 %d</div><div class="r"><span>( 2 )학년</span><span class="t">영어</span><span>2026 고2 10월 학평 18지문</span></div></div><div class="ins">◦ 20문항 · 100점 ◦ 지문이 번호 순서와 상관없이 섞여 나와요. 요약문의 (A)(B) 자리에 들어갈 뜻부터 우리말로 정하고 선지를 보세요. ◦ 다 풀면 앱 끝판왕 탭 → 실전 섞기 %d에 답을 입력하세요.</div>' % (k, k)
            doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + '<style>' + CSS + '</style></head><body>' + head + '<div class="cols">' + qs + '</div></body></html>'
            t1 = '<table><tr><th>번호</th>' + ''.join('<td>%d</td>' % n for n in range(1, 11)) + '</tr><tr><th>정답</th>' + ''.join('<td><b>%s</b></td>' % C[items[n - 1]['ans']] for n in range(1, 11)) + '</tr></table>'
            t2 = '<table><tr><th>번호</th>' + ''.join('<td>%d</td>' % n for n in range(11, 21)) + '</tr><tr><th>정답</th>' + ''.join('<td><b>%s</b></td>' % C[items[n - 1]['ans']] for n in range(11, 21)) + '</tr></table>'
            ex = ''.join('<div class="ai"><span class="h">%d. 정답 %s</span> <small>[%s]</small><br>%s</div>' % (it['n'], C[it['ans']], it['src'], '<br>'.join(E(l) for l in it['ex'].split('\n'))) for it in items)
            adoc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + '<style>' + CSS + '</style></head><body><div class="akey"><div class="hd"><div class="s">대진고2 요약문 끝판왕 실전 섞기 %d · 정답 및 해설</div></div>' % k + t1 + t2 + '</div><div class="cols">' + ex + '</div></body></html>'
            for name, dd in (('대진고2_끝판왕_실전섞기%d_시험지.pdf' % k, doc), ('대진고2_끝판왕_실전섞기%d_정답해설.pdf' % k, adoc)):
                hp = OUT + name.replace('.pdf', '.html'); open(hp, 'w', encoding='utf-8').write(dd)
                pg.goto('file://' + hp); pg.wait_for_timeout(1200); pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True)
        b.close()
    print('pdf')
