# 12/10 20:30 저동고1 최종 문장 삽입 — 범위 24지문(능률 3·4과 6덩이 + 10월 학평 20~24·28~40) 지문마다 1문항
# 이미 쓴 주어진 문장(비밀노트·적중예상·교과서 시험)은 피함. 35번은 무관한 문장(4행) 뺀 원문, 28번은 안내문을 글로 바꿈
import json, re, sys, os, html, subprocess, random
def load(u): return {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.days))" % u]))}
D = load('h1-mock-2610-jeodong'); D.update({k: v for k, v in load('h1-ne-min-L3').items() if k in ('d1', 'd2', 'd3', 'l4a', 'l4b', 'l4c')})
def SS(did, rows):
    out = []
    for r in rows:
        t = D[did][r][1]
        out += [x for x in re.split(r'(?<=[.?!])\s+(?=[A-Z“"])', t)] if did == 'q33' and r == 5 else [t]
    return out
C = '①②③④⑤'
Q = []
def add(src, ss, given, clue, point, hard=False, start_min=0, first=False):
    assert ss.count(given) == 1, given; gi = ss.index(given); rest = ss[:gi] + ss[gi + 1:]; g = gi - 1
    assert g >= 0 or first
    al = {g - st for st in range(start_min, len(rest) - 4) if 0 <= g - st <= 4}
    if not al: al = {g - st for st in range(0, len(rest) - 4) if 0 <= g - st <= 4}
    if not al and len(rest) == 4: al = {g + 1}   # 짧은 글: ( ① )을 첫 문장 앞에 (first: 주어진 문장이 맨 앞 → ①)
    assert al, src
    Q.append(dict(src=src, rest=rest, given=given, g=g, allowed=al, clue=clue, point=point, hard=hard))
R = lambda a, b: list(range(a, b + 1))
add('3과 ❶❷', SS('d1', R(2, 8) + R(10, 19)), 'In fact, approximately forty percent of Korean folktales about animals include a tiger.', 'Korean folktales featuring tigers → In fact(실제로) 동물 민담의 40%에 호랑이', 'In fact는 바로 앞 말을 숫자로 뒷받침')
add('3과 ❸', SS('d2', R(1, 13)), "However, they were also scared of tigers because being injured or even killed by tigers was common in the past.", "respect(존경) → However, also scared(두려움) → foolish characters to be less scared", 'However + also = 앞과 반대되는 두 번째 감정 · 뒤의 less scared가 단서')
add('3과 ❹❺', SS('d3', [1, 2, 3, 5, 6, 7, 8, 9]), 'However, the history, stories, and cultural meaning of tigers still have a place among modern Korean people.', '야생 호랑이는 거의 없음 → However, 문화적 의미는 아직 남음 → Who can deny ~ symbol', 'However = 숫자는 줄었지만 의미는 남아 있다')
add('4과 ❷', SS('l4a', R(14, 29)), "However, less than ten percent of the world's plastic waste has been recycled so far.", 'Recycling can help → However, 10% 미만만 재활용 → Often, 버려지거나 태워짐', 'However로 재활용의 한계')
add('4과 ❸', SS('l4b', R(2, 12)), 'Moreover, it only moves the problem to another area and does not really solve it.', '파서 옮기기 = 비쌈 → Moreover(게다가) 문제를 옮길 뿐 → Fortunately, 버드나무', 'Moreover = 단점 하나 더 · Fortunately 앞')
add('4과 ❹', SS('l4c', R(2, 10)), 'If these algae are exposed to twenty hours of light and four hours of darkness each day, they eventually produce high-quality biofuel.', 'grow algae on old coffee grounds → these algae + 빛 → biofuel → The biofuel is renewable', 'these algae가 가리킬 algae가 바로 앞')
add('10월 20번', SS('q20', R(1, 8)), 'The rise of nation-states over the last few centuries has led people to add state citizenship to other identities, such as family, people group, or religion.', 'nation-states didn’t exist → 국민 국가의 등장 → 다른 정체성에 국가 시민권 추가 → these other identities 위에 세계 시민권', '뒤 문장의 these other identities가 가리키는 말이 given에 있음', hard=True)
add('10월 21번', SS('q21', R(1, 8)), 'They don’t like their job, so what do they do?', '거의 바꾸지 않음 → 그럼 뭘 하나?(질문) → 비슷한 자리 검색(답)', '질문 다음에 답이 와야 함')
add('10월 22번', SS('q22', R(1, 8)), 'These numbers and patterns aren’t really dictated by nature or any essential human characteristic, but are rather social creations that we internalize and come to accept as “normal.”', '9시~5시·주말·월말·65세 질문들 → These numbers and patterns = 사회적 창조물', 'These numbers and patterns가 가리킬 숫자 질문이 바로 앞 · 마지막 자리')
add('10월 23번', SS('q23', R(1, 7)), 'It can harm the company itself, but also third-parties, the economy in general, the general public, and even the rule of law could be affected.', 'several negative effects → It can harm ~ (구체적 피해) → 보호의 두 기능', 'several negative effects를 구체적으로 풀어 줌')
add('10월 24번', SS('q24', R(1, 6)), 'We romanticize a goal — falling in love with the idea of a change.', '긍정적 공상 → 때 이른 성취감 → We romanticize a goal → In the process(낭만화하는 과정에서) 어려움을 대충 넘김', '뒤 문장 In the process가 가리킬 과정(romanticize)이 바로 앞에 있어야 함', hard=True)
add('10월 28번 (안내문 → 글)', ['Do you have a memorable moment in your school life?', 'Illustrate it and enter the annual Calendar Design Contest!', 'The winning works will be featured in our 2027 school calendar.',
  'Each student can submit only one entry.', 'You may use artistic materials such as paint and pastels.', 'However, no digitally produced artworks will be accepted.', 'Your work will be judged on artistic skill, creativity, and concept.',
  'Twelve winners, one for each month, will receive a professional-grade art kit, and their artworks will be displayed on the school website.', 'Please submit your entry to any art teacher by November 20.'],
  'However, no digitally produced artworks will be accepted.', '사용할 수 있는 재료(paint, pastels) → However, 디지털 작품은 안 됨', 'However = 허용 → 금지로 전환')
add('10월 29번', SS('q29', R(1, 10)), 'Nor does it even mean that they cannot die of biological causes.', 'This doesn’t mean they don’t die. → Nor(~도 아니다) → But 나이에 따라 죽을 확률이 늘지 않음', 'Nor는 부정문 바로 뒤', start_min=0)
add('10월 30번', SS('q30', R(1, 9)), 'They prefer to receive money from the government rather than pay the costs themselves.', 'The reason is obvious. → 이유 = 비용을 스스로 내기보다 돈을 받는 걸 선호', 'The reason is obvious 다음에 이유')
add('10월 31번', SS('q31', R(1, 8)), 'Because of that, we use markets and pricing to allocate those goods, services, and resources to where they might result in the highest benefit.', '희소성(충분하지 않음) → Because of that, 시장·가격으로 배분 → In Star Trek, however, 희소성 없음', 'Because of that = 희소성 · those goods가 가리킬 말이 앞에')
add('10월 32번', SS('q32', R(1, 11)), 'They might even have understood it completely.', 'attended to everything → even understood completely → But without outward signal', 'might ~ might even ~ But: 양보를 쌓은 뒤 But')
add('10월 33번', [D['q33'][r][1] for r in R(1, 5)], 'This intertwining of space, place, and experience challenges the idea of place as passive backdrop.', '공간·사건 분리 불가(나무와 땅의 예) → This intertwining(이 얽힘)이 앞 두 문장을 받음 → If place and space are central ~', 'This intertwining = 앞의 inseparable 두 문장 · 뒤 If ~ central로 이어짐')
add('10월 34번', SS('q34', R(1, 8)), 'They just took as a given that these things happened somehow.', 'Wallace·Darwin: 변이·유전 지식 거의 없음 → They just took as a given → Even at the finest level', 'They = Wallace and Darwin · these things = 변이·유전')
add('10월 35번', SS('q35', [1, 2, 3, 5, 6]), 'The recognition of burnout as an occupational phenomenon by the WHO in 2019 marked an important moment in the discourse on workplace mental health.', '나머지 문장이 모두 이것을 받음(This designation · It invites · It signaled · This reframing) → 맨 앞', '주어진 문장 = 글의 출발점(WHO의 인정) — 지시어가 하나도 없는 문장', first=True)
add('10월 36번', SS('q36', R(1, 8)), 'The same is true of sound.', 'Newton: 색은 뇌에서만 생김 → The same is true of sound → Thus 소리 인식은 고막에서', 'The same = 빛의 색 이야기 · Thus 앞')
add('10월 37번', SS('q37', R(1, 7)), 'In this case, it is impossible to see many of the remote collaborator’s communication cues at the same time as looking at the task space.', '화상 회의 예(얼굴은 한 화면, 문서는 다른 화면) → In this case, 동시에 못 봄 → So, artificial seam', 'In this case = 바로 앞 예시', hard=True)
add('10월 38번', SS('q38', R(1, 8)), 'The researchers then compared the ‘truth-ratings’ of the repeated versus non-repeated statements.', '20개만 반복 · 40개는 새 문장 → then 반복 vs 비반복 비교 → What they found was astonishing', 'repeated versus non-repeated가 앞 문장을 받음')
add('10월 39번', SS('q39', R(1, 8)), 'It increases by 1 bar for every 10 meters.', 'Water pressure increases proportionally with depth → It increases by 1 bar → 10미터에서 2 bar', 'It = water pressure · 숫자 계산 앞')
add('10월 40번', SS('q40', R(1, 6)), 'Instead of using coded whisper networks, these goldenrod broadcast the threat over loudspeaker, so to speak.', '위험한 곳: 모두가 알아듣는 신호 → Instead of whisper, loudspeaker(비유) → 처음 확인된 연구', 'these goldenrod = 위험한 지역의 미역취', hard=True, start_min=0)
assert len(Q) == 24
def assign(seed):
    rnd = random.Random(seed); n = len(Q)
    def bt(i, cur, cnt):
        if i == n: return cur if all(4 <= c <= 5 for c in cnt) else None
        cand = sorted(Q[i]['allowed']); rnd.shuffle(cand)
        for p in cand:
            if (cur and cur[-1] == p) or cnt[p] >= 5: continue
            cnt[p] += 1; r = bt(i + 1, cur + [p], cnt); cnt[p] -= 1
            if r: return r
    return bt(0, [], [0] * 5)
POS = assign(7); assert POS
PTS = [5.0 if q['hard'] else 4.0 for q in Q]; assert sum(PTS) == 100, sum(PTS)
STEM = '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?'
EX = []
for q, p in zip(Q, POS):
    st = q['g'] - p; parts = ['( ① )'] if st == -1 else []
    for i, x in enumerate(q['rest']):
        parts.append(x)
        if st <= i <= st + 4: parts.append('( %s )' % C[i - st])
    body = '<div class="given">%s</div><p>%s</p>' % (q['given'], ' '.join(parts))
    before, after = (q['rest'][q['g']] if q['g'] >= 0 else '(글의 시작)'), (q['rest'][q['g'] + 1] if q['g'] + 1 < len(q['rest']) else '(글의 끝)')
    notes = ['✔ 정답' if i == p else '✘ 앞뒤가 이미 바로 이어짐' for i in range(5)]
    EX.append(dict(src=q['src'], body=body, ans=p, core=q['clue'], notes=notes, point=q['point'], before=before, after=after, hard=q['hard']))
print(''.join(C[e['ans']] for e in EX), [POS.count(j) for j in range(5)])
def tests():
    its = []
    for i, e in enumerate(EX):
        ex = '핵심 ▶ %s%s\n앞 문장: %s\n뒤 문장: %s\n%s\n포인트 ▶ %s' % ('[상] ' if e['hard'] else '', e['core'], e['before'], e['after'], '\n'.join(C[j] + ' ' + x for j, x in enumerate(e['notes'])), e['point'])
        its.append({'n': i + 1, 'src': e['src'], 'stem': '%s [%s점]' % (STEM, PTS[i]), 'body': '<div class="wbox">%s</div>' % e['body'], 'opts': list(C), 'en': True, 'ans': e['ans'], 'ex': ex, 'ctx': '', 'pts': PTS[i], 'words': [], 'kos': []})
    return [{'id': 'jdins-1', 'kind': 'exam', 'retry': 1, 'title': '최종 점검 · 저동고 1학년 2학기 2차(기말) 문장 삽입 24문항 (범위 지문마다 1문항 · 능률(민병천) 3·4과 본문 + 2026 고1 10월 학평 20~24·28~40)',
             'short': '최종 문장 삽입 24문항', 'school': '저동고 1학년', 'minutes': 50, 'pmKind': '삽입 OMR', 'pmLabel': '최종 문장 삽입 24문항',
             'note': '범위 24지문마다 문장 삽입 1문항씩이에요(앞서 푼 비밀노트·적중예상과 다른 문장). 종이로 풀고 여기엔 답만 입력해요. 틀린 번호만 한 번 더 풀 수 있고, 해설에 앞뒤 연결 고리를 적어 두었어요.', 'items': its}]
T = tests()
path = '/home/claude/proj/data/h1-mock-2610-jeodong.js'
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* JDINS-TESTS.*?/\* /JDINS-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = ('/* JDINS-TESTS: 12/10 저동고1 최종 문장 삽입 24문항 (gen/jdins/build.py · 손으로 고치지 말 것) */\n'
           '(function(){var P=window.PKG,N=%s;P.tests=(P.tests||[]).filter(function(t){return ["jdins-1"].indexOf(t.id)<0;}).concat(N);})();\n/* /JDINS-TESTS */\n') % json.dumps(T, ensure_ascii=False)
    m = re.search(r'\n/\* JB-NAMES', src)
    src = src[:m.start()] + '\n' + blk.rstrip('\n') + src[m.start():] if m else src + blk
    open(path, 'w', encoding='utf-8').write(src)
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    CSS = open('/home/claude/srcrepo/gen/agfin2/build.py', encoding='utf-8').read().split("CSS = '''")[1].split("'''")[0].replace('<style>', '').replace('</style>', '')
    FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif+KR:wght@400;700&family=Noto+Serif:ital,wght@0,400;0,700;1,700&display=swap" rel="stylesheet">'
    E = lambda s: html.escape(s, quote=False)
    wrap = lambda s: re.sub(r'([①②③④⑤])', r'<span class="cn">\1</span>', s)
    qs = ''.join('<div class="q"><div class="stem"><b class="n">%d.</b> %s [%s점] <small style="color:#666">%s</small></div><div class="pas">%s</div><div class="op opn" style="margin-left:2mm;text-indent:0">%s</div></div>' % (i + 1, STEM, PTS[i], E(e['src']), e['body'], ' '.join(C)) for i, e in enumerate(EX))
    head = ('<div class="hd"><div class="s">2026학년도 저동고등학교 2학기 2차 정기시험 대비 · 최종 문장 삽입</div><div class="r"><span>( 1 )학년</span><span class="t">공통영어2</span><span>능률(민) 3·4과 + 10월 학평 20~24·28~40</span></div></div>'
            '<div class="ins">◦ 범위 24지문마다 1문항 · 100점 ◦ 주어진 문장의 연결어(However · Moreover · In fact · Nor)와 지시어(this · these · they · it)부터 동그라미 치고 푸세요. ◦ 다 풀면 앱 실전기출 → 최종 문장 삽입 24문항에 답을 입력하세요.</div>')
    doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + '<style>' + CSS + '</style></head><body>' + head + '<div class="cols">' + wrap(qs) + '</div></body></html>'
    t1 = '<table><tr><th>번호</th>' + ''.join('<td>%d</td>' % n for n in range(1, 13)) + '</tr><tr><th>정답</th>' + ''.join('<td><b>%s</b></td>' % C[EX[n - 1]['ans']] for n in range(1, 13)) + '</tr></table>'
    t2 = '<table><tr><th>번호</th>' + ''.join('<td>%d</td>' % n for n in range(13, 25)) + '</tr><tr><th>정답</th>' + ''.join('<td><b>%s</b></td>' % C[EX[n - 1]['ans']] for n in range(13, 25)) + '</tr></table>'
    ex = ''.join('<div class="ai"><span class="h">%d. 정답 %s</span> <small>[%s · %s점]</small><br><span class="k">핵심 ▶</span> %s%s<br>앞 문장: <i>%s</i><br>뒤 문장: <i>%s</i><br><span class="p">포인트 ▶</span> %s</div>' % (
        i + 1, C[e['ans']], E(e['src']), PTS[i], '[상] ' if e['hard'] else '', E(e['core']), E(e['before']), E(e['after']), E(e['point'])) for i, e in enumerate(EX))
    adoc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + '<style>' + CSS + '</style></head><body><div class="akey"><div class="hd"><div class="s">저동고1 최종 문장 삽입 24문항 · 정답 및 해설</div></div>' + t1 + t2 + '</div><div class="cols">' + ex + '</div></body></html>'
    OUT = '/home/claude/out/jdins/'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for name, d in (('저동고1_최종_문장삽입_24문항_시험지.pdf', doc), ('저동고1_최종_문장삽입_24문항_정답해설.pdf', adoc)):
            hp = OUT + name.replace('.pdf', '.html'); open(hp, 'w', encoding='utf-8').write(d)
            pg.goto('file://' + hp); pg.wait_for_timeout(1500); pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True)
        b.close()
    print('pdf')
