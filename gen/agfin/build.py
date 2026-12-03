# 12/3 안곡고2 모의고사 최종점검 대의파악 1~3회 → h2-mock-2609-angok tests (kind exam · retry 1 · screen: 화면에 지문·문제 표시)
# 22지문 × 3문항(items.py) → 지문 i의 j번째 문항은 (i+j)%3 회차 → 회차마다 22지문이 한 번씩, 유형은 섞여서
# 'python3 build.py emit' → 데이터 파일 맨 끝 /* AGFIN-TESTS */ 꼬리 블록 (P.examTitle·examSub도 여기서)
import sys, json, re, random, html
sys.path.insert(0, '/home/claude/srcrepo/gen/agfin')
from items import I
SRC = json.load(open('/home/claude/srcrepo/gen/aghi/src.json', encoding='utf-8'))
path = '/home/claude/proj/data/h2-mock-2609-angok.js'
ORDER = ['q24', 'q29', 'q30', 'q34', 'q38', 'q41'] + ['e%d' % i for i in range(1, 11)] + ['ax%d' % i for i in range(1, 7)]
LAB = {'q24': '9월 24번', 'q29': '9월 29번', 'q30': '9월 30번', 'q34': '9월 34번', 'q38': '9월 38번', 'q41': '9월 41~42번',
       'e1': '10월 23번', 'e2': '10월 24번', 'e3': '10월 31번', 'e4': '10월 33번', 'e5': '10월 37번', 'e6': '10월 41~42번',
       'e7': '고3 6월 24번', 'e8': '고3 6월 35번', 'e9': '고3 6월 40번', 'e10': '고3 6월 41~42번',
       'ax1': '추가지문 1', 'ax2': '추가지문 2', 'ax3': '추가지문 3', 'ax4': '추가지문 4', 'ax5': '추가지문 5', 'ax6': '추가지문 6'}
STEM = {'함축': '밑줄 친 부분이 다음 글에서 의미하는 바로 가장 적절한 것은?', '요약': '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
        '제목': '다음 글의 제목으로 가장 적절한 것은?', '요지': '다음 글의 요지로 가장 적절한 것은?', '주장': '다음 글에서 필자가 주장하는 바로 가장 적절한 것은?',
        '일치': '다음 글의 내용과 일치하는 것은?', '불일치': '다음 글의 내용과 일치하지 <u>않는</u> 것은?', '주제': '다음 글의 주제로 가장 적절한 것은?'}
PTS = {'함축': 5, '요약': 5}
CIRC = '①②③④⑤'
assert sorted(I) == sorted(ORDER) and all(len(I[d]) == 3 for d in ORDER)
def lines(did):
    L = [l for l in SRC[did]['passage'] if l[0] != '#' and l[1].strip()]
    if did.startswith('ax') and not re.search(r'[.!?"”’\']$', L[0][1]): L = L[1:]   # 추가지문 제목 줄 빼기(제목 정답 노출 방지)
    return L
def body(did, typ, extra):
    L = lines(did); txt = ' '.join(l[1] for l in L)
    h = html.escape(txt, quote=False)
    if typ == '함축':
        ph = html.escape(extra, quote=False); assert h.count(ph) == 1, (did, extra); h = h.replace(ph, '<u>' + ph + '</u>')
    out = '<div class="wbox"><p class="tag">[' + LAB[did] + ']</p><p class="en">' + h + '</p></div>'
    if typ == '요약': out += '<div class="wsum en">↓<br>' + extra.replace('<b>(A)</b>', '<b>(A)</b> ________').replace('<b>(B)</b>', '<b>(B)</b> ________') + '</div>'
    return out, txt, L
rng = random.Random(20261203)
SETS = [[], [], []]
for i, did in enumerate(ORDER):
    for j, it in enumerate(I[did]): SETS[(i + j) % 3].append((did, it))
tests = []
for si, S in enumerate(SETS):
    assert [d for d, _ in S] == ORDER
    # 정답 자리: 각 자리 4~5번, 같은 자리 3연속 금지
    while True:
        pos = [k % 5 for k in range(22)]; rng.shuffle(pos)
        if all(not (pos[k] == pos[k + 1] == pos[k + 2]) for k in range(20)): break
    items = []
    for n, ((did, (typ, extra, opts, core, point, words)), ap) in enumerate(zip(S, pos), 1):
        assert len(opts) == 5 and len({o[0] for o in opts}) == 5, (did, typ)
        b, txt, L = body(did, typ, extra)
        if typ == '요약':
            for o in opts: assert re.fullmatch(r'\(A\) [\w-]+ … \(B\) [\w-]+', o[0]), o[0]
        rest = opts[1:]; rng.shuffle(rest); ordd = rest[:ap] + [opts[0]] + rest[ap:]
        en = typ not in ('요지', '주장')
        ex = '핵심 ▶ ' + core + '\n선지별 ▶\n' + '\n'.join(CIRC[k] + ' ' + o[2] for k, o in enumerate(ordd)) + '\n포인트 ▶ ' + point
        items.append({'n': n, 'src': LAB[did], 'stem': STEM[typ] + ' [%d점]' % PTS.get(typ, 4), 'body': b, 'opts': [o[0] for o in ordd], 'en': en, 'ans': ap,
                      'ex': ex, 'ctx': '', 'pts': PTS.get(typ, 4), 'words': [list(w) for w in words], 'kos': [[l[1], l[2]] for l in L],
                      'okos': [o[1] or '' for o in ordd] if en else []})
    over = sum(x['pts'] for x in items) - 100          # 회차 합계 100점: 뒤쪽 5점 문항부터 4점으로
    for x in reversed(items):
        if over <= 0: break
        if x['pts'] == 5: x['pts'] = 4; x['stem'] = x['stem'].replace('[5점]', '[4점]'); over -= 1
    assert over == 0
    cnt = {}
    for d, it in S: cnt[it[0]] = cnt.get(it[0], 0) + 1
    tot = sum(x['pts'] for x in items)
    tests.append({'id': 'agfin-%d' % (si + 1), 'kind': 'exam', 'retry': 1, 'screen': True,
                  'title': '모의고사 최종점검 대의파악 %d회 · 22지문 22문항' % (si + 1), 'short': '최종점검 %d회' % (si + 1), 'school': '안곡고 2학년', 'minutes': 40,
                  'note': '시험 범위 22지문(9월 6 · 10월 6 · 고3 6월 4 · 추가지문 6)이 한 문항씩 나와요. 유형: ' + ' · '.join('%s %d' % kv for kv in cnt.items()) + '. 화면에서 지문을 읽고 답을 골라요.',
                  'items': items})
    print(tests[-1]['id'], cnt, '배점', tot, '정답 자리', [sum(1 for x in items if x['ans'] == k) for k in range(5)])
SUB = '시험 범위 22지문 전체를 대의 파악(함축·요약·제목·요지·주장·일치/불일치)으로 최종 점검해요. 어휘를 어렵게 바꿔 쓴 선지라 근거 문장을 꼭 찾아야 해요. <b>지문과 문제는 화면</b>에 나와요. 제출하면 <b>틀린 번호만</b> 알려 주고, 한 번 더 풀어 본 뒤 해설이 열려요. <b>처음 제출한 점수</b>가 선생님께 전달돼요.'
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* AGFIN-TESTS.*?/\* /AGFIN-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = [t['id'] for t in tests]
    src += ('/* AGFIN-TESTS: 12/3 모의고사 최종점검 대의파악 1~3회 (gen/agfin/build.py 로 만듦 · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.examTitle="모의고사 최종점검";P.examSub=%s;P.tests=(P.tests||[]).filter(function(t){return %s.indexOf(t.id)<0}).concat(N);})();\n'
            '/* /AGFIN-TESTS */\n') % (json.dumps(tests, ensure_ascii=False), json.dumps(SUB, ensure_ascii=False), json.dumps(ids))
    open(path, 'w', encoding='utf-8').write(src); print('emit')
