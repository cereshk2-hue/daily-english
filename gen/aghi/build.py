# 12/2 안곡고2 고난도 대의파악·일치불일치 DAY 8개 (지문 2~3개 묶음) → h2-mock-2609-angok 맨 끝 /* AGHI-DAYS */ (SGW 블록 뒤, 기존 DAY 번호 불변)
# python3 build.py [emit]   · 검사: 지문당 4문항, 선지 5개 서로 다름, 정답(첫 선지) 1개, 해설 줄 수 = 선지 수
import json, re, sys
from items import P
SRC = json.load(open('/home/claude/srcrepo/gen/aghi/src.json'))
path = '/home/claude/proj/data/h2-mock-2609-angok.js'
LAB = {'q24': '9월 24번', 'q29': '9월 29번', 'q30': '9월 30번', 'q34': '9월 34번', 'q38': '9월 38번', 'q41': '9월 41~42번',
       'e1': '10월 23번', 'e2': '10월 24번', 'e3': '10월 31번', 'e4': '10월 33번', 'e5': '10월 37번', 'e6': '10월 41~42번',
       'e7': '고3 6월 24번', 'e8': '고3 6월 35번', 'e9': '고3 6월 40번', 'e10': '고3 6월 41~42번',
       'ax1': '추가지문 1', 'ax2': '추가지문 2', 'ax3': '추가지문 3', 'ax4': '추가지문 4', 'ax5': '추가지문 5', 'ax6': '추가지문 6'}
GROUPS = [['q24', 'q29', 'q30'], ['q34', 'q38', 'q41'], ['e1', 'e2', 'e3'], ['e4', 'e5', 'e6'], ['e7', 'e8'], ['e9', 'e10'], ['ax1', 'ax2', 'ax3'], ['ax4', 'ax5', 'ax6']]
STEM = {'주제': '다음 글의 주제로 가장 적절한 것은?', '제목': '다음 글의 제목으로 가장 적절한 것은?', '요지': '다음 글의 요지로 가장 적절한 것은?',
        '일치': '글의 내용과 일치하는 것은?', '불일치': '글의 내용과 일치하지 <u>않는</u> 것은?'}
def text(did):
    L = [l[1] for l in SRC[did]['passage'] if l[0] != '#' and l[1].strip()]
    if did.startswith('ax') and not re.search(r'[.!?"”’\']$', L[0]): L = L[1:]      # 추가지문 제목 줄은 빼기(제목·주제 정답 노출 방지)
    return ' '.join(L)
def H(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def item(did, typ, core, opts, point):
    assert typ in STEM and len(opts) == 5 and len({o for o, _ in opts}) == 5, (did, typ)
    assert opts[0][1].find('✔') >= 0 if typ != '불일치' else opts[0][1].find('✘') >= 0, (did, typ, '정답 해설 표시')
    for o, n in opts[1:]:
        assert ('✘' in n) if typ != '불일치' else ('✔' in n), (did, typ, o)
    q = '<b>[%s] %s</b><span class="exam-box en">%s</span>' % (LAB[did], STEM[typ], H(text(did)))
    ex = '핵심 ▶ %s\n선지별 ▶\n%s\n포인트 ▶ %s' % (core, '\n'.join('· %s%s → %s' % (o, ' ← 정답' if k == 0 else '', n) for k, (o, n) in enumerate(opts)), point)
    return {'q': q, 'opts': [o for o, _ in opts], 'ex': ex, 'n': LAB[did]}
DAYS = []
for gi, g in enumerate(GROUPS, 1):
    main, tf = [], []
    for did in g:
        assert len(P[did]) == 4 and [t for t, *_ in P[did]][2:] == ['일치', '불일치'], did
        for typ, core, opts, point in P[did]:
            (tf if typ in ('일치', '불일치') else main).append(item(did, typ, core, opts, point))
    rng = '고난도 대의·일치 %d · %s' % (gi, '·'.join(LAB[d] for d in g))
    DAYS.append({'id': 'aghi%d' % gi, 'name': '', 'range': rng, 'story': '%s · 대의 파악(주제·제목·요지) %d + 일치·불일치 %d · 선지 어휘 고난도' % ('·'.join(LAB[d] for d in g), len(main), len(tf)),
                 'passage': sum((SRC[d]['passage'] for d in g), []),
                 'steps': [{'type': 'mc', 'title': '대의 파악 · 고난도', 'guide': '주제·제목·요지를 고르세요. 선지는 어려운 어휘로 바꿔 쓴 영어예요. 본문 일부 단어만 맞는 선지는 함정! 틀리면 해설의 어휘를 꼭 확인해요.', 'items': main},
                           {'type': 'mc', 'title': '일치·불일치 · 고난도', 'guide': '선지는 본문을 고난도 어휘로 바꿔 쓴 문장이에요. 본문의 근거 문장을 찾아 하나씩 대조하세요.', 'items': tf}]})
n_all = sum(len(s['items']) for d in DAYS for s in d['steps'])
print(len(DAYS), 'DAY', n_all, '문항', [len(s['items']) for d in DAYS for s in d['steps']])
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* AGHI-DAYS.*?/\* /AGHI-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = [d['id'] for d in DAYS]
    src += ('/* AGHI-DAYS: 12/2 고난도 대의파악·일치불일치 DAY %s 맨 끝 (gen/aghi/build.py 로 만듦 · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return %s.indexOf(d.id)<0}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1)});})();\n'
            '/* /AGHI-DAYS */\n') % (' '.join(ids), json.dumps(DAYS, ensure_ascii=False), json.dumps(ids))
    open(path, 'w', encoding='utf-8').write(src); print('emit')
