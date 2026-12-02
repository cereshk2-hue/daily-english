# 12/2 중산중2 동아(윤정미) 본문·대화문 순서·삽입 '강화' DAY 3개 (선생님 요청) → m2-donga-yoon-L7 맨 끝 /* M2OX-DAYS */ (기존 DAY 번호 불변)
#  ox7 7과 본문 · ox8 8과 본문 · oxd 6·7과 대화문
#  ① 시험형 순서(주어진 글 + (A)(B)(C)(D), 조각마다 앞뒤 단서가 하나뿐인 것만) mc  ② 문장 삽입 — 본문은 oi7·oi8과 '창 위치'를 바꿔 정답 번호가 달라지게,
#     주어진 문장 앞·뒤 문장이 창 안에 꼭 들어가게(단서가 잘리지 않게). 대화문 삽입은 새로 (단서 = 질문↔대답·Then·Why?)
import sys, json, re, subprocess, itertools
SRC = open('/home/claude/srcrepo/gen/m2doi/gen.py', encoding='utf-8').read()
sys.argv = ['gen.py']
exec(SRC.split('# ───────── 시험 순서 문항')[0])      # S7, S8, body, I7, I8(DROP 뺀 것), C, D 사용
path = '/home/claude/proj/data/m2-donga-yoon-L7.js'
L = 'ABCD'
def kos(S, m): return {e: k for e, k in body(S, m)}
# ───────── 순서 mc ─────────
def order_item(given, chunks, perm, clue, lab=''):
    """given: [(en,ko)] / chunks: 정답 순서의 [[(en,ko)..]..] / perm: 조각 k에 붙일 글자 번호"""
    n = len(chunks); assert sorted(perm) == list(range(n)) and perm != list(range(n))
    shown = sorted(range(n), key=lambda k: perm[k])
    box = ('<span class="exam-box en">%s</span>' % ' '.join(e for e, _ in given) +
           ''.join('<span class="exam-box en"><b>(%s)</b> %s</span>' % (L[perm[k]], ' '.join(e for e, _ in chunks[k])) for k in shown))
    right = '-'.join('(%s)' % L[perm[k]] for k in range(n))
    others = ['-'.join('(%s)' % L[x] for x in p) for p in itertools.permutations(range(n))]
    others = [o for o in others if o != right]
    # 오답: 정답과 가까운 것(두 조각만 바뀐 것) 먼저
    def dist(o): return sum(a != b for a, b in zip(o.split('-'), right.split('-')))
    others.sort(key=lambda o: (dist(o), o))
    opts = [right] + others[:4]
    ex = '정답 ▶ %s\n이유 ▶ %s\n흐름 ▶ %s' % (right, clue, ' → '.join('%s %s' % ('(%s)' % L[perm[k]], ' '.join(ko for _, ko in chunks[k])) for k in range(n)))
    return {'q': '<b>주어진 글 다음에 이어질 순서로 가장 알맞은 것은?</b>%s%s' % ((' <span class="gl">(%s)</span>' % lab) if lab else '', box), 'opts': opts, 'sort': True, 'ex': ex}
def B(S, m, idx): b = body(S, m); return [b[i] for i in idx]
O7 = [('❶', [0], [[1, 2], [3, 4], [5, 6]], [2, 0, 1], "This festival(이 축제) = 첫 문장의 파야스 축제 → fallas(거대한 나무 조각상) 소개 + hundreds of them → Surprisingly 마지막 날 태워짐 · Burning them의 의미"),
      ('❷', [0], [[1], [2, 3], [4, 5]], [1, 2, 0], "a special festival(특별한 축제)을 먼저 말해야 They call it(그것을 ~라 부른다)의 it이 생겨요 → 날짜 → During the festival 장대 장식 · 해가 거의 지지 않아 밤새"),
      ('❶', [0, 1, 2], [[3], [4], [5, 6]], [1, 2, 0], "축제의 주인공 fallas(거대한 나무 조각상) 소개 → hundreds of them(them = fallas) → Surprisingly 마지막 날 태워짐 · Burning them(그것들을 태우는 것)의 의미"),
      ('❸', [0, 1, 2], [[3], [4], [5]], [1, 0, 2], "고인을 기억하는 게 중요하다고 믿음 → So(그래서) 제단·묘지 파티 → In some areas(일부 지역에서는) 해골 분장 퍼레이드"),
      ('❹', [0], [[1], [2], [3], [4, 5, 6]], [2, 0, 3, 1], "During this festival 겨울 스포츠 → also(또한) 순록 달리기 같은 특별 행사 → this race(이 경주) 참가자는 순록보다 빨리 달리려 함 → do so(그렇게)가 가능? Not really")]
O8 = [('❶', [3, 4], [[5, 6], [7], [8, 9, 10]], [1, 2, 0], "Sure, 데려다줄 수 있다 → Great, 지금(now) 데려가 줄 수 있나? → You're lucky(운이 좋다) 10분 뒤 출발 · 안내원 Travis · 지시를 따르라"),
      ('❷', [0, 1], [[2], [3, 4], [5, 6]], [2, 0, 1], "눈을 감음 → 발밑에서 기계가 움직임 → 몇 분 뒤 멈춤 · 막 도착했다 → 저 길(the path)이 보이나? it(= 길)을 벗어나지 마라"),
      ('❸', [0, 1, 2], [[3], [4, 5, 6], [7, 8]], [1, 2, 0], "Eckels: 정말 신나요 → Travis: 조심, 침착, 어리석은 행동(anything foolish)은 하지 마 → Eckels: 나는 바보(fool)가 아니에요 · 길을 걷기 시작"),
      ('❹', [0, 1], [[2, 3], [4], [5]], [2, 1, 0], "\"It ...\" 속삭이자 \"Sh!\" → \"It ... is huge\"(말을 이어 감) 무서워요 → \"Sh ... quiet!\" 화를 내며 조용히"),
      ('❹', [6, 7], [[8, 9], [10, 11], [12, 13]], [1, 0, 2], "돌아서서 뛰다 실수로 길을 벗어남 → Travis: 길을 벗어나지 마! → 티라노가 Travis 소리를 듣고 고개를 돌림 → 정적 · Then 갑자기 달려옴"),
      ('❺', [0], [[1, 2], [3, 4], [5, 6]], [2, 0, 1], "당신이 우리를 위험에 빠뜨렸다, 길을 벗어났다 → 미안하지만 아무것도 안 죽였다, 진흙뿐 → 말없이 쳐다보다가 마침내 집에 가자"),
      ('❻', [4, 5, 6], [[7], [8, 9], [10, 11], [12, 13, 14, 15]], [3, 0, 2, 1], "간판이 이상함 → 혼란스러움 → Then TV, 대통령이 Keith가 아님 → What's going on? 더 혼란(more confused) · 진흙을 봄 → 이럴 리가, 이 작은 것 때문에? 충격 · 죽은 나비")]
def lesson_orders(S, O, tag): return [order_item(B(S, m, g), [B(S, m, c) for c in cs], perm, clue, '%s %s' % (tag, m)) for m, g, cs, perm, clue in O]
# ───────── 본문 삽입: oi와 다른 창 위치 + 앞뒤 문장 보장 ─────────
CYC2 = [4, 1, 5, 3, 2, 5, 2, 4, 1, 3]
def ins2(S, Lst, old_cyc):
    out = []
    for k, (m, idx, clue) in enumerate(Lst):
        b = body(S, m); n = min(6, len(b)); last = idx == len(b) - 1
        oldp = None
        feas = [p for p in range(1, n) if idx - p >= 0 and idx - p + n <= len(b) and (last or p <= n - 2)]
        want = CYC2[k % len(CYC2)]
        p = min(feas, key=lambda q: (q == old_cyc[k], abs(q - want), q))
        s = idx - p; win = b[s:s + n]; assert win[p] == b[idx]
        pv, nx = win[p - 1], (win[p + 1] if p + 1 < n else None)
        ex = '정답 ▶ %s\n이유 ▶ %s\n앞 문장 ▶ %s (%s)' % (C[p - 1], clue, pv[0], pv[1]) + (('\n뒤 문장 ▶ %s (%s)' % (nx[0], nx[1])) if nx else '\n뒤 문장 ▶ 없음 (단락의 마지막)')
        out.append({'lines': [w[0] for w in win], 'given': p, 'ex': ex})
    return out
OLD7 = [x['given'] for x in IT7]; OLD8 = [x['given'] for x in IT8]
N7 = ins2(S7, I7, OLD7); N8 = ins2(S8, I8, OLD8)
# 창이 1차와 똑같이 될 수밖에 없는 짧은 단락 문항은 빼서 중복 없이 (정답 번호가 바뀐 것만)
N7 = [x for x, o in zip(N7, OLD7) if x['given'] != o]; N8 = [x for x, o in zip(N8, OLD8) if x['given'] != o]
# ───────── 대화문 ─────────
KO = {}
for k in ('k6a', 'k6b', 'k7a', 'k7b'):
    for l in D[k]['passage']:
        if l[0] != '#': KO[l[1]] = l[2]
def T(e): assert e in KO, e; return (e, KO[e])
DO = [  # (꼬리표, 주어진 줄, 정답 순서 조각, perm, 단서)
 ('7과 대화 1', ["We can do face painting or play VR games. Which do you like more?"], [["I like face painting more. What about you?"], ["I want to play VR games. I don't want to wash my face again."], ["Playing VR games is OK, too. Let's go play VR games together."]], [2, 0, 1],
  "어느 것이 더 좋아? → 나는 페이스 페인팅. 너는(What about you)? → 나는 VR 게임, 세수하기 싫어 → VR 게임도 괜찮아, 같이 하자"),
 ('7과 대화 2', ["They have tteokbokki and gimbap here. Which of the two do you like better?"], [["I like tteokbokki much better. I like spicy food."], ["Then, let's order tteokbokki. It looks delicious."], ["OK. I'm so hungry!"]], [1, 2, 0],
  "둘 중 어느 것? → 떡볶이가 훨씬 좋아 → Then(그럼) 떡볶이를 주문하자 → OK 배고파"),
 ('7과 대화 3', ["Let's get a souvenir."], [["Which do you like better, the T-shirt or the cap?"], ["I like the T-shirt better."], ["Why?"], ["There is a nice picture of the festival on it."]], [3, 1, 0, 2],
  "기념품 사자 → 티셔츠와 모자 중 어느 것? → 티셔츠 → Why?(왜?) → 축제 그림이 있어서(it = 티셔츠)"),
 ('7과 대화 4', ["Look! There are lots of pretty flowers here."], [["Which do you like more, the red flowers or the yellow flowers?"], ["I like the yellow flowers more."], ["Why do you like them more?"], ["Well, yellow is my favorite color."]], [2, 3, 1, 0],
  "꽃이 많다 → 빨간 꽃과 노란 꽃 중? → 노란 꽃 → 왜 더 좋아(them = 노란 꽃)? → 노란색이 제일 좋아하는 색"),
 ('7과 대화 5', ["Hi, Jihan. What a surprise!", "Hey, Emma. Are you here to see the fireworks, too?"], [["Yes. I hear China, Italy, and the USA are participating this year."], ["Don't forget Korea."], ["Of course, Korea, too. So, the fireworks start at 7 p.m. Right?"], ["Yeah. Let's do something together until then."]], [1, 3, 0, 2],
  "참가국 중국·이탈리아·미국 → 한국을 잊지 마 → 물론 한국도, 7시 시작 맞지? → 응, 그때(then = 7시)까지 같이 뭔가 하자"),
 ('7과 Review', ["Let's go to the movies this weekend."], [["I'm sorry, but I can't. I have an exam on Monday."], ["So, you're going to be in the library all weekend?"], ["No. I'll be home. I like studying at home more than at the library."]], [1, 2, 0],
  "영화 보러 가자 → 못 가, 월요일 시험 → So(그럼) 주말 내내 도서관? → 아니, 집이 더 좋아"),
 ('7과 Review', ["I'm looking for a gift for my grandmother."], [["How about this bag?"], ["It's too big. I think it'll be heavy, too."], ["Not at all. It's big but very light. It's perfect for older women."], ["Really? Then, I'll take it."]], [2, 0, 3, 1],
  "할머니 선물 → 이 가방 어때요? → 너무 커요, 무겁겠죠 → 전혀요, 크지만 가벼워요 → 정말요? 그럼 살게요"),
 ('6과 대화 1', ["What kinds of books do you usually read?"], [["I usually read sci-fi novels."], ["Then, can you recommend a good sci-fi novel for me?"], ["How about The Time Machine? I think it's the best."]], [2, 0, 1],
  "어떤 종류의 책? → 공상 과학 소설 → Then(그럼) 하나 추천해 줄래? → The Time Machine 어때?"),
 ('6과 대화 2', ["What kinds of soft drinks do you usually have?"], [["I usually drink apple soda, but today, I want to try something else. Can you recommend some new soft drinks?"], ["Try a cherry soda. The cherry soda here is good."], ["OK. I'll give it a try, then."]], [1, 2, 0],
  "어떤 탄산음료? → 보통 사과 소다, 다른 것 추천해 줄래? → 체리 소다를 마셔 봐 → 그럼 한번 마셔 볼게(it = 체리 소다)"),
 ('6과 대화 3', ["What kinds of movies do you like?"], [["I like action movies. Spider-Man is my favorite."], ["Oh, I didn't see it."], ["You didn't? It's really fun. I strongly recommend it."]], [2, 1, 0],
  "어떤 영화? → 액션, 스파이더맨이 최고 → 나는 그거(it) 안 봤어 → 안 봤어(You didn't)? 강력 추천"),
 ('6과 대화 4', ["What kinds of magazines do you have?"], [["We have all kinds of magazines."], ["I'm really interested in science. Can you recommend a science magazine for me?"], ["Sure. You'll love this one, Teen's Science."]], [1, 2, 0],
  "어떤 잡지가 있니? → 모든 종류 → 과학 잡지 추천해 줄래? → Sure, 이거(Teen's Science) 좋아할 거야"),
 ('6과 대화 5', ["Liam, can you please help me? I need to find some books for my homework.", "What kinds of books are you looking for, Somi?"],
  [["I'm looking for books on famous people who helped others. I need to write an essay."], ["Who do you want to write about?"], ["I was thinking about Dr. Schweitzer, but can you recommend someone else for me?"], ["What about Audrey Hepburn?", "I know she was a famous actor, but what did she do to help others?", "She did a lot of volunteer work, especially for children."]], [3, 0, 2, 1],
  "남을 도운 유명인 책 → 누구에 대해 쓰고 싶어? → 슈바이처 생각 중, 다른 사람 추천해 줄래? → 오드리 헵번은? 무엇을 했는데? 아이들을 위한 자원봉사"),
 ('6과 Listen Up', ["Hello, everyone.", "The movie I'm going to introduce today is The Song of Love."], [["It's a movie about a pianist who loses his love for music."], ["He moves to a small town for a new start."], ["There, he begins teaching music to children and finds his love for music again."], ["This movie has great music and a touching story, so I strongly recommend it."]], [1, 3, 2, 0],
  "영화 소개 → 음악에 대한 사랑을 잃은 피아니스트 → 작은 마을로 이사 → There(그곳 = 작은 마을)에서 아이들에게 음악을 가르치며 사랑을 되찾음 → 그래서 강력 추천")]
DORD = [order_item([T(e) for e in g], [[T(e) for e in c] for c in cs], perm, clue, tag) for tag, g, cs, perm, clue in DO]
DI = [  # (대화 줄들, 주어진 줄 위치, 단서)
 (["Let's get a souvenir.", "Which do you like better, the T-shirt or the cap?", "I like the T-shirt better.", "Why?", "There is a nice picture of the festival on it."], 3, "Why?(왜?) → 티셔츠가 더 좋다는 말 뒤, 이유(축제 그림) 앞이에요."),
 (["Look! There are lots of pretty flowers here.", "Which do you like more, the red flowers or the yellow flowers?", "I like the yellow flowers more.", "Why do you like them more?", "Well, yellow is my favorite color."], 3, "them = 노란 꽃 → 노란 꽃이 좋다는 대답 뒤, 이유(Well, yellow is ~) 앞."),
 (["Hi, Jihan. What a surprise!", "Hey, Emma. Are you here to see the fireworks, too?", "Yes. I hear China, Italy, and the USA are participating this year.", "Don't forget Korea.", "Of course, Korea, too. So, the fireworks start at 7 p.m. Right?", "Yeah. Let's do something together until then."], 3, "참가국에 한국이 빠짐 → 한국을 잊지 마 → Of course, Korea, too(물론 한국도)."),
 (["Don't forget Korea.", "Of course, Korea, too. So, the fireworks start at 7 p.m. Right?", "Yeah. Let's do something together until then.", "I guess we can ride bikes or go for a boat ride. Which do you like more?", "Going for a boat ride. I think it'll be more fun.", "Then, let's go for a boat ride."], 4, "Which do you like more?(자전거? 보트?)의 대답 → 보트 타기 → Then(그럼) 보트 타러 가자."),
 (["Let's go to the movies this weekend.", "I'm sorry, but I can't. I have an exam on Monday.", "So, you're going to be in the library all weekend?", "No. I'll be home. I like studying at home more than at the library."], 2, "시험이 있다 → So(그럼) 주말 내내 도서관? → No. I'll be home(집에 있을 거야)이 이 질문의 대답."),
 (["I'm looking for a gift for my grandmother.", "How about this bag?", "It's too big. I think it'll be heavy, too.", "Not at all. It's big but very light. It's perfect for older women.", "Really? Then, I'll take it."], 3, "Not at all(전혀요) → 앞의 '무거울 것 같다'에 대한 반박. 뒤 Really?(정말요?)가 이 말에 대한 반응."),
 (["Welcome to the ABC World Food Festival!", "Every year, we invite great chefs from around the world.", "This year, we invited Mr. Kumar, a world-famous Indian chef.", "Do you like Indian food?", "Then, don't miss his cooking class.", "You can also get his recipe book for free."], 4, "Do you like Indian food?(인도 음식 좋아하세요?) → Then(그렇다면) 그의 요리 수업을 놓치지 마세요 → also(또한) 요리책도 무료."),
 (["What kinds of soft drinks do you usually have?", "I usually drink apple soda, but today, I want to try something else. Can you recommend some new soft drinks?", "Try a cherry soda. The cherry soda here is good.", "OK. I'll give it a try, then."], 2, "Can you recommend ~?(추천해 줄래?)의 대답 = Try a cherry soda. 뒤 give it a try의 it이 체리 소다."),
 (["What kinds of magazines do you have?", "We have all kinds of magazines.", "I'm really interested in science. Can you recommend a science magazine for me?", "Sure. You'll love this one, Teen's Science."], 1, "What kinds of magazines do you have?의 대답 = 모든 종류가 있어요 → 그중 과학 잡지 추천을 부탁해요."),
 (["Who do you want to write about?", "I was thinking about Dr. Schweitzer, but can you recommend someone else for me?", "What about Audrey Hepburn?", "I know she was a famous actor, but what did she do to help others?", "She did a lot of volunteer work, especially for children."], 2, "다른 사람 추천해 줄래? → 오드리 헵번은 어때? → 뒤 she(그녀) = Audrey Hepburn."),
 (["The movie I'm going to introduce today is The Song of Love.", "It's a movie about a pianist who loses his love for music.", "He moves to a small town for a new start.", "There, he begins teaching music to children and finds his love for music again.", "This movie has great music and a touching story, so I strongly recommend it."], 3, "There(그곳에서) = 앞 문장의 a small town(작은 마을). 이사 → 그곳에서 음악을 가르침."),
]
def dins(lines, p, clue):
    for e in lines: T(e)
    pv = lines[p - 1]; nx = lines[p + 1] if p + 1 < len(lines) else None
    ex = '정답 ▶ %s\n이유 ▶ %s\n앞 줄 ▶ %s (%s)' % (C[p - 1], clue, pv, KO[pv]) + (('\n뒤 줄 ▶ %s (%s)' % (nx, KO[nx])) if nx else '\n뒤 줄 ▶ 없음 (대화의 마지막)')
    return {'lines': lines, 'given': p, 'ex': ex}
DINS = [dins(*x) for x in DI]
G_ORD = "주어진 글 다음 (A)(B)(C)(D)를 이어지는 순서대로! 대명사(it·them·there)·연결어(So·Then·also)·질문 ↔ 대답이 단서예요. 틀리면 해설의 '흐름'을 꼭 읽어요."
G_INS = "주어진 문장이 들어갈 곳을 고르세요. 1차(문장 삽입 DAY)와 창 위치가 달라서 정답 번호도 달라요 — 번호가 아니라 앞뒤 단서로 풀어요!"
def PS(*ks): return sum((D[k]['passage'] for k in ks), [])
def day(gid, rng, story, orders, ins, ig, ps):
    return {'id': gid, 'name': '', 'range': rng, 'story': story, 'passage': ps,
            'steps': [{'type': 'mc', 'title': '순서 강화', 'guide': G_ORD, 'items': orders}, {'type': 'insert', 'title': '삽입 강화', 'guide': ig, 'items': ins}]}
NEW = [day('ox7', '7과 본문 · 순서·삽입 강화', '7과 본문 · 시험형 순서 %d + 삽입 %d (1차와 다른 자리)' % (len(O7), len(N7)), lesson_orders(S7, O7, '7과'), N7, G_INS, PS('d1', 'd2')),
       day('ox8', '8과 본문 · 순서·삽입 강화', '8과 본문 · 시험형 순서 %d + 삽입 %d (1차와 다른 자리)' % (len(O8), len(N8)), lesson_orders(S8, O8, '8과'), N8, G_INS, PS('d3', 'd4')),
       day('oxd', '6·7과 대화문 · 순서·삽입 강화', '6·7과 대화문 · 대화 순서 %d + 대화 삽입 %d' % (len(DORD), len(DINS)), DORD, DINS,
           "빠진 한 줄이 들어갈 곳을 고르세요. 질문 바로 뒤에 대답, Then·So 앞에는 그 이유가 와요.", PS('k6a', 'k6b', 'k7a', 'k7b'))]
for d in NEW:
    for it in d['steps'][0]['items']: assert len(set(it['opts'])) == 5
    for it in d['steps'][1]['items']: assert 1 <= it['given'] < len(it['lines'])
if __name__ == '__main__':
    print([(d['id'], len(d['steps'][0]['items']), len(d['steps'][1]['items'])) for d in NEW])
    pass  # print('7과 삽입 1차→강화 정답', [(a, b['given']) for a, b in zip(OLD7, N7)])
    pass  # print('8과 삽입 1차→강화 정답', [(a, b['given']) for a, b in zip(OLD8, N8)])
    if 'emit' in sys.argv[1:] or 'emit' in sys.orig_argv:
        src = open(path, encoding='utf-8').read()
        src = re.sub(r'\n?/\* M2OX-DAYS.*?/\* /M2OX-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
        blk = ('/* M2OX-DAYS: 12/2 본문·대화문 순서·삽입 강화 DAY ox7·ox8·oxd 맨 끝 (gen/m2doi/plus.py 로 만듦 · 손으로 고치지 말 것) */\n'
               '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return ["ox7","ox8","oxd"].indexOf(d.id)<0}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1)});})();\n'
               '/* /M2OX-DAYS */\n') % json.dumps(NEW, ensure_ascii=False)
        open(path, 'w', encoding='utf-8').write(src + blk); print('emit')
