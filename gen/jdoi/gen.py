# 12/01 저동고1 능률(민병천) 3·4과 본문 '문장 순서 · 문장 삽입' 면밀 학습 DAY (gen/djoi/gen.py 방식)
#  DAY: od3·oi3·od4·oi4 맨 끝 (시험 없음 — 선생님 요청은 데일리 학습)
#  순서 = 2문장 조각, 덩이 = 단락(3과 ❶/❷/❸/❹❺, 4과 ❶/❷/❸/❹❺). 본문 한 줄도 안 빠짐(소제목은 ': '로 붙음)
#  삽입 = 단서(연결어·지시어·also·수치)가 분명해 다른 자리가 안 되는 문장만. 창 6줄(①~⑤)은 되도록 같은 단락 안
import sys, json, re, subprocess, html
sys.path.insert(0, '/home/claude/srcrepo/generators')
from gencommon import write
args = [a for a in sys.argv[1:] if a != 'emit']
path = args[0] if args else '/home/claude/proj/data/h1-ne-min-L3.js'
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % path]))
D = {d['id']: d for d in PK['days']}
MARK = re.compile(r'^[❶-❿]$')
HEAD = lambda x: not re.search(r'[.!?:]["”’]?$', x.strip())
C = '①②③④⑤'
def unit(k, marks=None):   # [(단락, en, ko)] 소제목 포함
    out, m = [], None
    for l in D[k]['passage']:
        if l[0] == '#': continue
        if MARK.match(l[1]): m = l[1]; continue
        if marks is None or m in marks: out.append((m, l[1], l[2]))
    return out
UK = {'a1': ('d1', '❶'), 'a2': ('d1', '❷'), 'a3': ('d2', '❸'), 'a45': ('d3', '❹❺'), 'b1': ('l4a', '❶'), 'b2': ('l4a', '❷'), 'b3': ('l4b', '❸'), 'b45': ('l4c', '❹❺')}
U = {k: unit(*v) for k, v in UK.items()}
U.update({k: unit(k) for k in ('d1', 'd2', 'd3', 'l4a', 'l4b', 'l4c')})
B = {k: [x for x in v if not HEAD(x[1])] for k, v in U.items()}   # 소제목 뺀 본문
# ───────── 순서 DAY ─────────
def pairs(s): return [s[i:i + 2] for i in range(0, len(s), 2)]
def join(p, i):
    a = p[0][i]
    for x, y in zip(p, p[1:]): a += (': ' if HEAD(x[1]) else ' ') + y[i]
    return a
def order_day(gid, rng, keys, names):
    items, passage, n = [], [], 0
    for gi, k in enumerate(keys):
        ps = pairs(U[k]); lines = [join(p, 1) for p in ps]; assert len(lines) >= 3 and len(set(lines)) == len(lines)
        items.append({'lines': lines}); n += len(U[k])
        passage.append(['#', '덩이 %d · 본문 %s' % (gi + 1, names[gi]), ''])
        passage += [['', join(p, 1), join(p, 2)] for p in ps]
    return {'id': gid, 'name': '', 'range': rng, 'story': rng + ' · 2줄씩 조각, 본문 %d덩이 (본문 %d줄 전부)' % (len(keys), n), 'passage': passage,
            'steps': [{'type': 'order', 'title': '문장 순서', 'tries': 3,
                       'guide': "본문을 %d덩이로 나눴어요. 덩이마다 우리말 조각을 내용 흐름대로, 다음에 영어 조각을 본문 순서대로 놓아요(한 조각 = 2문장). 연결어(However·So·Therefore)·지시어(this·these·it)·수치를 단서로 쓰세요. 모두 맞혀야 100점, 하나라도 틀리면 0점! 3번 안에 통과 못 하면 오답 학습을 하고 다시 도전해요." % len(keys),
                       'items': items}]}
# ───────── 삽입: (본문 DAY, 문장 첫머리, 단서) ─────────
I3 = [('d1', 'Its story starts with a girl', "Its = 앞 문장의 책 When You Trap a Tiger. 책 이야기가 어떻게 시작하는지 소개해요. 뒤 Her grandmother의 Her = 이 소녀."),
      ('d1', 'Her grandmother knows the tiger as well', "the tiger = 앞 문장에서 소녀가 만난 호랑이, as well(~도) → 소녀뿐 아니라 할머니도 그 호랑이를 안다."),
      ('d1', 'It is called "The Sun and the Moon,"', "It = 앞 문장의 an old folktale(할머니가 들려주던 옛 설화). 그 설화의 이름(해님 달님)을 알려 줘요."),
      ('d1', 'It depicts people hunting', "It = 앞 문장의 the rock art of the Bronze Age(청동기 암각화). 암각화가 무엇을 그렸는지 설명해요."),
      ('d1', 'Since then, tigers have appeared', "Since then(그때 이후로) = 청동기 암각화 시대 이후. 암각화 설명 뒤에 '그 뒤로 여러 분야에 등장'이 와요."),
      ('d1', 'In fact, approximately forty percent', "In fact(실제로) → 앞 문장 '호랑이 설화를 들어 봤을 것'을 숫자(40%)로 뒷받침해요."),
      ('d1', 'For example, in one story', "For example → 앞 문장 '긍정적으로도(positive light) 그려진다'의 예: 목숨을 구해 준 사람을 부자로 만든 호랑이."),
      ('d2', 'Because the baby stops crying', "the baby = 앞 문장 엄마가 달래던 우는 아기. 아기가 울음을 그쳐서 호랑이가 곶감을 무서운 존재로 오해해요."),
      ('d2', 'It seems that people at the time had conflicting', "두 이야기(좋은 호랑이·어리석은 호랑이) 뒤 → 사람들의 엇갈린 감정 정리. 뒤 They(= people) had respect ~ / However scared가 그 내용."),
      ('d2', 'However, they were also scared of tigers', "However + also → 앞 문장 '힘과 용기를 존경했다'와 반대되는 감정(두려움). 존경 뒤에 와야 해요."),
      ('d2', 'They may have made tigers into foolish', "in order to be less scared → 앞 문장 '호랑이를 무서워했다' 바로 뒤. 무서워서 어리석게 그렸을지도 몰라요."),
      ('d2', 'With the disappearance of tigers', "the disappearance(사라짐) = 앞 문장 '거의 멸종했다'. 사라지면서 국가 상징으로서의 쓰임이 희미해졌어요."),
      ('d2', 'However, their symbolism was revived', "However → 앞 문장 '상징성이 희미해졌다(faded away)'와 반대로 되살아남(revived). 뒤 호돌이·수호랑이 그 예."),
      ('d2', 'It was a Siberian tiger', "It = 앞 문장의 Hodori(1988 서울 올림픽 마스코트). 호돌이가 어떤 호랑이인지 설명해요."),
      ('d2', 'White tigers are considered sacred guardians', "White tigers → 앞 문장 Soohorang, a white tiger(백호). 백호가 상징하는 것을 덧붙여요."),
      ('d3', 'One verse of the song is', "the song = 앞 문장의 K-pop 노래 “Tiger is Coming.” 노래의 한 소절이 수궁가를 재해석했다는 설명."),
      ('d3', 'However, the history, stories, and cultural meaning', "However → 앞 문장 '야생 호랑이는 몇 마리 안 남았다'와 대비: 그래도 호랑이의 의미는 여전히 자리 잡고 있다.")]
I4 = [('l4a', 'Plastic, in particular', "in particular(특히) → 앞 문장 '쓰레기가 점점 더 많이 생긴다' 중에서 특히 플라스틱을 꼽아요."),
      ('l4a', 'Achieving these goals seems difficult', "these goals = 앞의 두 질문(플라스틱에서 환경 보호·기후 변화 막기). 질문 두 개 뒤에 와요."),
      ('l4a', 'Nature, however, may have provided', "however → 앞 문장 '목표를 이루기 어려워 보인다'와 반대로 자연이 해결책을 줬을지도. these problems = 앞의 환경 문제들."),
      ('l4a', 'That means the items are used just once', "That means → 앞 문장 single-use products(일회용 제품)의 뜻을 풀어 줘요: 한 번 쓰고 버린다."),
      ('l4a', "However, less than ten percent of the world's plastic", "However → 앞 문장 '재활용이 매립지 플라스틱을 줄이는 데 도움이 된다'와 반대로 실제 재활용은 10% 미만."),
      ('l4a', 'Furthermore, between 8 and 14 million', "Furthermore(게다가) → 앞 문장 '버려지거나 태워진다'에 더 나쁜 사실(바다로 가는 플라스틱)을 보태요."),
      ('l4a', 'This puts many marine species in danger', "This = 앞 문장 '해마다 800만~1400만 톤의 플라스틱이 바다로'. 그래서 해양 생물(marine species)이 위험해요."),
      ('l4a', 'Special bacteria live inside them', "them = 앞 문장의 mealworms(딱정벌레의 애벌레). 뒤 These bacteria가 이 문장의 Special bacteria를 받아요."),
      ('l4a', 'These bacteria can break down plastic', "These bacteria = 앞 문장의 Special bacteria. 뒤 This means(밀웜이 플라스틱을 먹는다)가 이 문장을 받아요."),
      ('l4a', 'They also want to speed up', "also → 앞 문장 '박테리아를 밀웜 밖에서 배양할 방법'에 이어 과학자들이 원하는 또 한 가지(분해 속도 높이기)."),
      ('l4b', 'Moreover, it only moves the problem', "Moreover(게다가) → 앞 문장 '파서 옮기는 과정은 비싸다'에 단점을 하나 더: 문제를 옮길 뿐이다. it = 그 과정."),
      ('l4b', 'Fortunately, there is an eco-friendly', "Fortunately → 앞의 단점들(비싸고 해결도 안 됨) 뒤에 좋은 해결책(버드나무 심기)을 꺼내요. 뒤 These amazing trees가 버드나무."),
      ('l4b', 'As a result, they naturally extract', "As a result → 앞 문장 '뿌리가 넓고 잘 발달했다'의 결과로 해로운 물질을 뽑아내요. they = 버드나무."),
      ('l4b', 'Therefore, this promising area', "Therefore → 앞 문장 '어떤 종이 다른 종보다 더 잘 흡수한다'를 근거로, 가장 효과적인 나무를 찾도록 더 연구해야 한다."),
      ('l4c', 'The coffee-making process, however', "however → 앞 문장 '세계 인구 30~40%가 커피를 마신다' 뒤에 문제점(커피 찌꺼기)을 꺼내요."),
      ('l4c', 'There, they can create a harmful', "There = 앞 문장의 landfills(매립지), they = used coffee grounds. 매립지에서 온실가스를 만들어요."),
      ('l4c', 'However, we can reduce greenhouse gas', "However → 앞 문장 '모두가 커피를 끊게 할 방법은 없다'와 대비: 그래도 바이오 연료로 바꿔 배출을 줄일 수 있다."),
      ('l4c', 'If these algae are exposed', "these algae = 앞 문장 '커피 찌꺼기에서 키운 조류'. 그 조류가 연료를 만드는 조건(빛 20시간·어둠 4시간)."),
      ('l4c', 'In return, we need to look', "In return(그 보답으로) → 앞 문장 '자연이 우리에게 한 번 더 기회를 줬다'에 대한 보답으로 환경을 지킬 방법을 더 찾아야 해요."),
      ('l4c', 'If we do, the future', "If we do = 앞 문장 '더 많은 방법을 찾는다면'. 그러면 지구의 미래가 밝을 수 있다. 글의 마지막.")]
CYC = [2, 4, 1, 5, 3, 3, 1, 4, 2, 5]
def ins_items(L, tag, wants=None):
    out = []
    for k, (u, pre, clue) in enumerate(L):
        b = B[u]; idx = [i for i, x in enumerate(b) if x[1].startswith(pre)]; assert len(idx) == 1, pre; idx = idx[0]
        assert idx >= 1, pre
        m = b[idx][0]; lo = min(i for i, x in enumerate(b) if x[0] == m); hi = max(i for i, x in enumerate(b) if x[0] == m) + 1
        want = wants[k] if wants else CYC[k % len(CYC)]
        feas = [p for p in range(1, 6) if idx - p >= 0 and idx - p + 6 <= len(b)]
        inpar = [p for p in feas if idx - p >= lo and idx - p + 6 <= hi]
        p = min(inpar or feas, key=lambda q: (abs(q - want), q)); s = idx - p; win = b[s:s + 6]; assert win[p] == b[idx]
        pv, nx = win[p - 1], (win[p + 1] if p + 1 < 6 else None)
        ex = '정답 ▶ %s\n이유 ▶ %s\n앞 문장 ▶ %s (%s)' % (C[p - 1], clue, pv[1], pv[2])
        ex += ('\n뒤 문장 ▶ %s (%s)' % (nx[1], nx[2])) if nx else '\n뒤 문장 ▶ (창의 마지막)'
        out.append({'lines': [w[1] for w in win], 'given': p, 'ex': ex, 'm': m, 'u': u, 'ko': b[idx][2], 'tag': tag, 'pre': pre, 'cross': not inpar})
    return out
IT3 = ins_items(I3, '3과'); IT4 = ins_items(I4, '4과')
def ins_day(gid, rng, its, keys):
    return {'id': gid, 'name': '', 'range': rng, 'story': rng + ' · 단서가 분명한 문장 %d개 · 6줄 안에서 ①~⑤' % len(its),
            'passage': sum((D[k]['passage'] for k in keys), []),
            'steps': [{'type': 'insert', 'title': '문장 삽입', 'guide': "주어진 문장이 들어갈 곳을 고르세요. 연결어(However·Moreover·As a result·Therefore·In fact)·지시어(It·This·These·There·them)·also·숫자가 단서예요. 틀리면 해설의 앞뒤 문장을 꼭 읽어요.",
                       'items': [{'lines': x['lines'], 'given': x['given'], 'ex': x['ex']} for x in its]}]}
print('삽입 DAY', len(IT3), len(IT4), '· 창 걸침', [x['pre'][:24] for x in IT3 + IT4 if x['cross']], '· 정답', ''.join(C[x['given'] - 1] for x in IT3), ''.join(C[x['given'] - 1] for x in IT4))
if 'emit' in sys.argv:
    od3 = order_day('od3', '3과 본문 · 문장 순서', ['a1', 'a2', 'a3', 'a45'], ['❶', '❷', '❸', '❹❺'])
    od4 = order_day('od4', '4과 본문 · 문장 순서', ['b1', 'b2', 'b3', 'b45'], ['❶', '❷', '❸', '❹❺'])
    oi3 = ins_day('oi3', '3과 본문 · 문장 삽입', IT3, ['d1', 'd2', 'd3']); oi4 = ins_day('oi4', '4과 본문 · 문장 삽입', IT4, ['l4a', 'l4b', 'l4c'])
    NEW = ('od3', 'oi3', 'od4', 'oi4')
    PK['days'] = [d for d in PK['days'] if d['id'] not in NEW] + [od3, oi3, od4, oi4]
    for i, d in enumerate(PK['days']): d['name'] = 'DAY %d' % (i + 1)
    src = open(path, encoding='utf-8').read(); head = src[:src.index('window.PKG')]
    tail = src[src.index('/* WRAPUP-TESTS'):]
    if '순서·삽입' not in head: head = head.rstrip('\n') + '\n/* 12/1: 3·4과 본문 순서·삽입 면밀 학습 DAY od3·oi3·od4·oi4 맨 끝 (gen/jdoi/gen.py) */\n'
    PK.pop('tests', None)
    write(PK, path, head)
    open(path, 'a', encoding='utf-8').write(tail)
    print([d['name'] + ' ' + d['range'] for d in PK['days']][-4:], [len(it['lines']) for it in od3['steps'][0]['items']], [len(it['lines']) for it in od4['steps'][0]['items']])
