# 12/10 저동고1 서술형(논술형)만 6문항 — 학생이 자꾸 실수(어형·수일치·어순·관계사·비교급) → 10/15 논술 4종 모양, 보기는 정답 순서가 드러나지 않게 섞음
import json, re, sys, os, html, subprocess, random
sys.path.insert(0, '/home/claude/srcrepo/gen/jdfin')
from spec import J, S, P, BL
U = lambda w: '<u>%s</u>' % w
def BOX(order):   # order = 정답 순서의 덩이 → 이웃 덩이가 붙지 않게, 첫 덩이가 맨 앞에 오지 않게 섞기
    r = random.Random('|'.join(order)); nxt = {(order[i], order[i + 1]) for i in range(len(order) - 1)}
    for _ in range(9999):
        o = order[:]; r.shuffle(o)
        if o[0] != order[0] and not any((o[i], o[i + 1]) in nxt for i in range(len(o) - 1)):
            return '<div class="given" style="text-align:center">&lt;보 기&gt;<br>%s</div>' % ' / '.join(o)
    raise ValueError(order)
CD = lambda *xs: '<div class="cond">&lt;조건&gt; %s</div>' % ' '.join('◦ ' + x for x in xs)
SUMB = lambda s: '<div class="given"><p style="text-align:center">⇩</p><p class="dl">%s</p></div>' % s
W = []
W.append(dict(n='서술형 1', pts=15, src='3과 ❸ (교과서 · 우리말 → 영작)', stem='다음 글의 밑줄 친 우리말을 &lt;보기&gt;의 표현을 활용하여 &lt;조건&gt;에 맞게 영작하시오. [15점]',
  body=P(J('d2', 1, 8) + ' However, ' + U('현대에 들어 그것들의 상징성은 한국이 개최한 두 올림픽의 마스코트로 선정되면서 되살아났다') + '. ' + J('d2', 10, 13)) +
       BOX(['their symbolism', 'be', 'revive', 'in modern times', 'through', 'their selection', 'as the mascot', 'for both Olympics', 'host', 'by Korea']) + CD('&lt;보기&gt;의 표현을 모두 한 번씩 사용할 것', '필요한 경우 어형을 바꿀 것'),
  blanks=[('However,', ['their symbolism was revived in modern times through their selection as the mascot for both Olympics hosted by Korea',
                        'in modern times their symbolism was revived through their selection as the mascot for both Olympics hosted by Korea',
                        'their symbolism was revived through their selection as the mascot for both Olympics hosted by Korea in modern times'], 15)],
  model='However, their symbolism was revived in modern times through their selection as the mascot for both Olympics hosted by Korea.',
  ex=('상징성은 되살려지는 것(수동) + 올림픽은 한국에 의해 개최된(과거분사)', ['be → was (과거 · 주어 their symbolism 단수)', 'revive → revived (was + p.p. 수동)', 'host → hosted (Olympics를 뒤에서 꾸미는 과거분사 — hosting ✘)', 'in modern times는 문장 앞·뒤도 정답'], '자주 하는 실수: was revive / revived만 쓰기(be 빠뜨림) / hosting')))
W.append(dict(n='서술형 2', pts=15, src='4과 ❷ (교과서 · 우리말 → 영작)', stem='다음 글의 밑줄 친 우리말을 &lt;보기&gt;의 표현을 활용하여 &lt;조건&gt;에 맞게 영작하시오. [15점]',
  body=P(J('l4a', 14, 27) + ' ' + U('과학자들은 또한 박테리아가 플라스틱을 분해하는 과정의 속도를 높이고 싶어 한다') + '. ' + J('l4a', 29, 29)) +
       BOX(['scientists', 'also', 'want', 'speed up', 'the process', 'which', 'the bacteria', 'break down', 'plastic']) + CD('&lt;보기&gt;의 표현을 모두 한 번씩 사용할 것', '단어의 형태를 바꾸지 말 것', '보기에 없는 단어 2개를 추가할 것'),
  blanks=[('영어 문장 :', ['scientists also want to speed up the process by which the bacteria break down plastic'], 15)],
  model='Scientists also want to speed up the process by which the bacteria break down plastic.',
  ex=('want + to부정사 · 전치사 + 관계대명사(by which)', ['추가 단어 2개 = to · by', 'want to speed up (want speed up ✘)', 'the process by which ~ = ~하는 과정 (which만 쓰면 뒤 절이 완전해서 ✘)', 'the bacteria(복수) → break (breaks ✘)'], '자주 하는 실수: by 빠뜨리기 / breaks')))
W.append(dict(n='서술형 3', pts=15, src='10월 24번 (빈칸 영작)', stem='다음 글의 빈칸에 들어갈 말을 &lt;보기&gt;의 표현을 이용하여 &lt;조건&gt;에 맞게 완성하시오. [15점]',
  body=P(S(J('q24', 1, 6), ('positive fantasies about our future can lead us to put less effort into our goals', BL))) +
       BOX(['positive fantasies', 'about our future', 'can', 'lead', 'us', 'put', 'less effort', 'into our goals']) + CD('&lt;보기&gt;의 표현을 모두 한 번씩 사용할 것', '단어의 형태를 바꾸지 말 것', '보기에 없는 단어 1개를 추가할 것'),
  blanks=[('research even suggests that', ['positive fantasies about our future can lead us to put less effort into our goals'], 15)],
  model='positive fantasies about our future can lead us to put less effort into our goals',
  ex=('lead + 목적어 + to부정사', ['추가 단어 = to', 'lead us to put (lead us put ✘ · lead는 사역동사가 아님)', '주어 positive fantasies about our future → 조동사 can + 원형 lead', 'put A into B = A를 B에 쏟다'], '자주 하는 실수: to 빠뜨리기(make/let처럼 쓰기)')))
W.append(dict(n='서술형 4', pts=20, src='10월 38번 (바꿔 쓴 글 + (A)(B) 영작)', stem='다음 글을 읽고, 요약문의 (A), (B)를 &lt;보기&gt;의 표현을 이용하여 &lt;조건&gt;에 맞게 완성하시오. [총 20점, 각 10점]',
  body=P(J('q38', 1, 8)) + SUMB('In the 1977 study, (A) ______________________, and the researchers found that (B) ______________________.') +
       '<p class="dl">(A) ' + BOX(['only twenty', 'of the statements', 'be', 'repeat', 'each time']) + '</p><p class="dl">(B) ' + BOX(['the more', 'often', 'we hear', 'a statement', 'the more', 'true', 'it sounds']) + '</p>' +
       CD('(A)(B) 각각 &lt;보기&gt;의 표현을 모두 한 번씩 사용할 것', '(A)는 필요한 경우 어형을 바꿀 것, (B)는 형태를 바꾸지 말 것'),
  blanks=[('(A)', ['only twenty of the statements were repeated each time'], 10), ('(B)', ['the more often we hear a statement the more true it sounds'], 10)],
  model='(A) only twenty of the statements were repeated each time (B) the more often we hear a statement, the more true it sounds',
  ex=('(A) 진술이 반복된 것(수동 · 과거) (B) the 비교급 ~, the 비교급 …', ['(A) 주어 only twenty (of the statements) 복수 → were repeated (was ✘ · repeated만 ✘)', '(B) the more often + 주어 + 동사, the more true + 주어 + 동사', '(B) 어순: the more often we hear (we hear the more often ✘) · the more true it sounds (it sounds the more true ✘)'], '자주 하는 실수: was repeated / the 비교급 뒤 어순')))
W.append(dict(n='서술형 5', pts=15, src='10월 22번 (빈칸 영작)', stem='다음 글의 빈칸에 들어갈 말을 &lt;보기&gt;의 표현만을 사용하여 &lt;조건&gt;에 맞게 완성하시오. [15점]',
  body=P(S(J('q22', 1, 8), ('how we perceive and understand time is to a large degree shaped by tradition and cultural norms', BL))) +
       BOX(['how', 'we', 'perceive and understand', 'time', 'is', 'to a large degree', 'shaped', 'by tradition and cultural norms']) + CD('&lt;보기&gt;의 표현만을 모두 한 번씩 사용할 것', '단어의 형태를 바꾸지 말 것'),
  blanks=[('Instead,', ['how we perceive and understand time is to a large degree shaped by tradition and cultural norms', 'how we perceive and understand time is shaped to a large degree by tradition and cultural norms'], 15)],
  model='how we perceive and understand time is to a large degree shaped by tradition and cultural norms',
  ex=('간접의문문 주어(how + 주어 + 동사) + 단수 동사 is + 수동', ['how we perceive ~ time = 주어 덩어리 → 단수 취급 is', '간접의문문 어순: how we perceive (how do we perceive ✘)', 'to a large degree는 shaped 앞·뒤 모두 정답'], '자주 하는 실수: how do we / are')))
W.append(dict(n='서술형 6', pts=20, src='10월 34번 (마지막 문장 영작)', stem='다음 글의 밑줄 친 우리말을 &lt;보기&gt;의 표현을 이용하여 &lt;조건&gt;에 맞게 영작하시오. [20점]',
  body=P(J('q34', 1, 7) + ' The key point is that ' + U('우리는 다른 모든 수준에서 일어나고 있는 일을 완전히 설명하지 않고도 한 분석 수준에서 유용한 모델을 만들 수 있다') + '.') +
       BOX(['we', 'can', 'build', 'useful', 'at one level of analysis', 'without', 'a complete accounting', 'of', 'what', 'is happening', 'at all other levels']) +
       CD('&lt;보기&gt;의 표현을 모두 한 번씩 사용할 것', '단어의 형태를 바꾸지 말 것', "본문에서 '모델'을 뜻하는 1개의 단어를 찾아 알맞은 형태로 추가할 것"),
  blanks=[('The key point is that', ['we can build useful models at one level of analysis without a complete accounting of what is happening at all other levels'], 20)],
  model='we can build useful models at one level of analysis without a complete accounting of what is happening at all other levels',
  ex=('추가 단어 models(복수) · 전치사 of + what절', ["추가 단어 = models (model ✘ — '모델들' · 본문 all models)", 'without + 명사구 a complete accounting', 'of what is happening (that is happening ✘ — 전치사 뒤 · 주어가 빠진 절 → what)', "what's happening도 정답"], '자주 하는 실수: model(단수) / that')))
assert sum(w['pts'] for w in W) == 100
def items():
    its = []
    for w in W:
        bl = []
        for lab, ans, pt in w['blanks']:
            aa = []
            for x in ans: aa += [x, x + '.']
            bl.append(dict(label=lab, pts=pt, ans=aa, chk=[]))
        core, notes, point = w['ex']
        its.append({'kind': 'write', 'n': w['n'], 'src': w['src'], 'stem': w['stem'], 'body': w['body'], 'pts': w['pts'], 'ctx': '', 'blanks': bl, 'model': w['model'],
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join('· ' + x for x in notes), point)})
    return its
T = [{'id': 'jdsw-1', 'kind': 'exam', 'retry': 1, 'title': '서술형 집중 · 저동고 1학년 2학기 2차(기말) 논술형 실수 잡기 6문항 (어형·수일치·어순·관계사·비교급 · 10/15 논술 4종 모양) · 능률(민병천) 3·4과 + 2026 고1 10월 학평',
      'short': '서술형 실수 잡기 6문항', 'school': '저동고 1학년', 'minutes': 30, 'pmKind': '서술형 OMR', 'pmLabel': '서술형 실수 잡기 6문항',
      'note': '자꾸 실수하는 서술형만 6문항 모았어요(10/15 논술 4종 모양 · 보기는 섞여 있어요). 종이에 문장을 다 쓴 다음 여기에 그대로 옮겨 적어요. 대소문자·마침표는 채점에 상관없어요. 틀린 문항은 한 번 더 써 볼 수 있어요.', 'items': items()}]
path = '/home/claude/proj/data/h1-mock-2610-jeodong.js'
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* JDSW-TESTS.*?/\* /JDSW-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = ('/* JDSW-TESTS: 12/10 저동고1 서술형 실수 잡기 6문항 (gen/jdsw/build.py · 손으로 고치지 말 것) */\n'
           '(function(){var P=window.PKG,N=%s;P.tests=(P.tests||[]).filter(function(t){return ["jdsw-1"].indexOf(t.id)<0;}).concat(N);})();\n/* /JDSW-TESTS */\n') % json.dumps(T, ensure_ascii=False)
    m = re.search(r'\n/\* JB-NAMES', src)
    src = src[:m.start()] + '\n' + blk.rstrip('\n') + src[m.start():] if m else src + blk
    open(path, 'w', encoding='utf-8').write(src)
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    CSS = open('/home/claude/srcrepo/gen/agfin2/build.py', encoding='utf-8').read().split("CSS = '''")[1].split("'''")[0]
    FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif+KR:wght@400;700&family=Noto+Serif:ital,wght@0,400;0,700;1,700&display=swap" rel="stylesheet">'
    E = lambda s: html.escape(s, quote=False)
    qs = ''
    for w in W:
        lines = ''.join('<div>%s <div class="ln"></div><div class="ln"></div></div>' % E(lab) for lab, *_ in w['blanks'])
        qs += '<div class="q"><div class="stem"><b>【%s】</b> %s</div><div class="pas">%s</div><div class="wr">%s</div></div>' % (w['n'], w['stem'], w['body'], lines)
    head = ('<div class="hd"><div class="s">2026학년도 저동고등학교 2학기 2차 정기시험 대비 · 서술형 실수 잡기</div><div class="r"><span>( 1 )학년</span><span class="t">공통영어2</span><span>능률(민) 3·4과 + 10월 학평</span></div></div>'
            '<div class="ins">◦ 논술형 6문항 · 100점 ◦ 보기는 섞여 있어요. 조건(어형 변화 · 단어 추가)을 먼저 동그라미 치고 쓰세요. ◦ 다 쓰면 앱 실전기출 → 서술형 실수 잡기 6문항에 그대로 옮겨 적으세요.</div>')
    doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + '<style>' + CSS.replace('<style>', '').replace('</style>', '') + '.wr .ln{height:8mm}</style></head><body>' + head + '<div class="cols">' + qs + '</div></body></html>'
    ex = ''
    for w in W:
        core, notes, point = w['ex']
        ex += '<div class="ai"><span class="h">%s 모범 답안</span> <small>[%s · %s점]</small><br><b>%s</b><br><span class="k">핵심 ▶</span> %s<br>%s<br><span class="p">포인트 ▶</span> %s</div>' % (w['n'], E(w['src']), w['pts'], E(w['model']), E(core), '<br>'.join('· ' + E(x) for x in notes), E(point))
    adoc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + '<style>' + CSS.replace('<style>', '').replace('</style>', '') + '.ai{font-size:9.6pt}</style></head><body><div class="akey"><div class="hd"><div class="s">저동고1 서술형 실수 잡기 6문항 · 정답 및 해설</div></div></div>' + ex + '</body></html>'
    OUT = '/home/claude/out/jdsw/'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for name, d in (('저동고1_서술형_실수잡기_6문항_시험지.pdf', doc), ('저동고1_서술형_실수잡기_6문항_정답해설.pdf', adoc)):
            hp = OUT + name.replace('.pdf', '.html'); open(hp, 'w', encoding='utf-8').write(d)
            pg.goto('file://' + hp); pg.wait_for_timeout(1500); pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True)
        b.close()
    print('pdf')
print(len(T[0]['items']), sum(i['pts'] for i in T[0]['items']))
