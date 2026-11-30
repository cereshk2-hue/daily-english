# 11/30 안곡고2 모의고사 번호별 문장 삽입 DAY 16개 (h2-mock-2609-angok 맨 끝, om* 순서 DAY 다음)
# 지문마다 단서(연결어·지시어·대명사·대조)가 분명해 답이 한 곳으로만 정해지는 문장만 골라 2~3문항. 6문장 창, 빈칸 5곳
# 해설은 짧게: 단서 단어 → 가리키는 말 (선생님: 장황하지 않게 핵심어휘 화살표로)
import sys, json, subprocess
sys.path.insert(0, '/home/claude/srcrepo/generators')
from gencommon import write
path = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/proj/data/h2-mock-2609-angok.js'
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % path]))
# id: [(창 시작, 주어진 문장 번호(지문 안 0부터), 해설)]
INS = {
 'q24': [(0, 1, "This means → 앞 문장의 새 용어 attention literacy 풀이\n뒤 문장 Classes in media literacy → 수업 이야기로 이어짐"),
         (1, 3, "A student might be tasked with tracking ~ → 앞 문장 observing one's own patterns of distraction의 예\n뒤 문장 Another lesson → 앞에 첫 번째 수업(이 문장)이 있어야 함"),
         (1, 5, "Why do notifications ~? → 앞 문장 Why does an app ~?에 이어지는 두 번째 질문\n뒤 문장 these = 이 질문들(디자인 선택)")],
 'q29': [(0, 1, "cash nexus is expensive → 앞 문장 islands of cash exchange(현금 교환의 섬)\n뒤 문장들 = 점점 비싸지는 예(임금·노동·에너지·기후)"),
         (1, 6, "these processes → 앞의 '값싼 것이 비싸지는' 예 전부(노동·에너지·기후)\n→ 그래서 새 값싼 것을 빼앗을 Frontiers가 중요 = 마무리")],
 'q30': [(0, 1, "Moral licensing has also ~ → 앞 문장 licensed(친환경 구매 뒤 부정행위) = 도덕적 면허의 첫 사례\nalso → 두 번째 맥락 소개"),
         (1, 3, "People who experience eco-guilt → 앞 문장에서 eco-guilt 처음 등장\nrestore balance → 뒤 문장 such a balance")],
 'q34': [(0, 2, "Take, for example, the microwave oven → 앞 문장 new medium or technology의 예\n뒤 문장 It was introduced → It = microwave oven"),
         (2, 4, "Traditionally(예전에는 오후 내내 요리) ↔ 뒤 문장 Now(이제는 빨리)"),
         (4, 6, "But ~ overlook the long-term implications → 앞 문장 liberating(좋은 점)과 대조\n뒤 문장 As time went on, fewer families ~ = 장기적 결과")],
 'q38': [(0, 2, "However, ~ neutral rather than negative → 앞 문장 crowding의 부정적 효과(stress, anxiety)와 대조\n뒤 문장 So if ~ enhances their enjoyment = 중립(강화) 관점의 예"),
         (1, 4, "But if they are dreading ~ worse → 앞 문장 looking forward ~ enhances(좋은 경우)와 대조"),
         (1, 6, "Conversely, positive social spaces → 앞 문장 aggressive group ~ violent(나쁜 쪽 강화)의 반대")],
 'q41': [(0, 1, "Algorithms are ~ architects → 앞 문장 choice architecture\n뒤 문장 they(= algorithms) nudge us"),
         (1, 3, "While nudges can be used ~ manipulation → 앞 문장 nudge us towards particular paths\n뒤 문장 The question then = 조작 위험 다음의 질문"),
         (2, 4, "The question then becomes: how ~ protect human agency? → 앞 문장 manipulation(위험)\n뒤 문장 It requires ~ = 그 질문에 대한 답")],
 'e1': [(0, 2, "More than half are distributed throughout the arms → 앞 문장 where many of those neurons are located(어디에?)의 답"),
        (3, 4, "This means ~ do not require instructions from the brain → 앞 문장 arms control movements locally\n뒤 문장 Instead → 뇌 대신 팔이 직접"),
        (4, 7, "These structures = 앞 문장 The suckers\n뒤 문장 this allows ~ chemical information → detect chemical signals")],
 'e2': [(0, 1, "He had no difficulty justifying slavery, for example → 앞 문장 some of Aristotle's ideas ~ strange의 예"),
        (0, 3, "that assertion seems oddly self-serving → 앞 문장 philosophers were considered worthy to have all the best things(철학자 자신에게 유리한 주장)"),
        (2, 4, "every great thinker is of her own time ~ Aristotle is no exception → 앞의 이상한 주장들의 이유\n뒤 문장 as he understood it → he = Aristotle")],
 'e3': [(0, 1, "This need not be a hopeless thought → 앞 문장(삶 대부분이 오래된 설정으로 돌아감)\n뒤 문장 In one light it is a triumph → 희망적으로 보기"),
        (1, 6, "It is arguably the central feature → 앞 문장 The default is not a flaw\n(결함이 아니라 → 핵심 기능)")],
 'e4': [(0, 2, "Plasticity refers to ~ → 앞 문장 the concept of plasticity(용어 등장 → 정의)"),
        (1, 5, "challenges this rigid outlook → 앞 문장 earlier views(어린 시절에만 발달, 노년은 쇠퇴)")],
 'e5': [(1, 3, "One might view it as an overpowering loss → 앞 문장 construed in different ways의 첫 번째 해석\n뒤 문장 Alternatively → 두 번째 해석"),
        (4, 7, "The second construal ~ at lower levels → 앞 문장 The first construal(강한 슬픔·분노)\n뒤 문장 Crucially, it might also → it = second construal"),
        (6, 10, "these short-term emotional consequences ~ accumulate → 앞 문장 short-term emotional responses\n뒤 문장 Thereby → 그 결과 resilience")],
 'e6': [(0, 3, "The balance is to not see it as idle time → 앞 문장 'Idle time is the devil's workshop'\n(idle time을 다르게 보기)")],
 'e7': [(0, 3, "But ~ this began to change → 앞 문장 For millennia, the focus was on production ~ practical concerns"),
        (2, 4, "Food became more than just a life necessity → 앞 문장 this began to change(무엇이 바뀌었나)\n뒤 문장 Restaurants began → 변화의 구체적 모습"),
        (3, 6, "The rise of restaurants → 앞 문장 Restaurants began to be developed\n뒤 문장 Brillat-Savarin, a 'foodie' → a class of diners의 대표")],
 'e8': [(0, 1, "this implies → 앞 문장 must be permanent(영구적이어야 한다는 것의 뜻)"),
        (0, 3, "This has been documented ~ the Alps → 앞 문장 glaciers are melting ~ rate is accelerating")],
 'e9': [(0, 1, "Indeed, few consequences ~ as dangerous → 앞 문장 deeply disturbing to the social order(강조하며 덧붙임)"),
        (1, 4, "Nor would the disturbance be only economic → 앞 문장 income(경제적 문제)\n뒤 문장 a source of income and of meaning → 경제 + 의미"),
        (1, 6, "with that in mind, the threat is even broader → 앞 문장 work is a source of income and of meaning")],
 'e10': [(0, 1, "Essentially, this aspiration → 앞 문장 an aspiration towards seamlessness"),
         (3, 4, "For example, in interface design → 앞 문장 ease of use and convenience의 예"),
         (3, 7, "The aim is to immerse the user experience ~ inside the screen → 앞 문장 virtual reality technologies")],
}
C5 = '①②③④⑤'
SRC = [d for d in PK['days'] if d['id'][0] in 'qe' and not d['id'].startswith(('om', 'oi'))]
assert len(SRC) == 16 and set(INS) == {d['id'] for d in SRC}
days, tot = [], 0
for q in SRC:
    L = [l[1] for l in q['passage'] if l[0] != '#']; items = []
    for st, gi, ex in INS[q['id']]:
        win = L[st:st + 6]; g = gi - st
        assert len(win) == 6 and 1 <= g <= 5, (q['id'], st, gi)
        items.append({'lines': win, 'given': g, 'ex': '정답 ▶ %s번 자리\n단서 ▶ %s' % (C5[g - 1], ex)})
    tot += len(items)
    lab = ('9월 ' + q['range']) if q['id'].startswith('q') else q['range']
    days.append({'id': 'oi' + q['id'], 'name': '', 'range': '모의고사 문장 삽입 · %s' % lab,
                 'story': '모의고사 문장 삽입 · %s · %d문항 · 단서(연결어·지시어·대명사)로 자리 찾기' % (lab, len(items)), 'passage': q['passage'],
                 'steps': [{'type': 'insert', 'title': '모의고사 문장 삽입 (%d)' % len(items),
                            'guide': '주어진 문장이 들어가기에 가장 알맞은 곳을 고르세요(빈칸 5곳 중 한 곳). 주어진 문장의 연결어·지시어(this, these, such)·대명사가 무엇을 가리키는지 찾으면 자리가 보여요.',
                            'items': items}]})
NEW = [d['id'] for d in days]
PK['days'] = [d for d in PK['days'] if d['id'] not in NEW] + days
for i, d in enumerate(PK['days']): d['name'] = 'DAY %d' % (i + 1)
src = open(path, encoding='utf-8').read(); head = src[:src.index('window.PKG')]
tail = src[src.index('/* WRAPUP-TESTS'):]
if 'agorder/insert.py' not in head: head = head.rstrip('\n') + '\n/* 11/30: 모고 번호별 문장 삽입 DAY oiq24~oie10 맨 끝 (gen/agorder/insert.py) */\n'
PK.pop('tests', None)
write(PK, path, head)
open(path, 'a', encoding='utf-8').write(tail)
print(tot, [(d['name'], d['range'], len(d['steps'][0]['items'])) for d in days][:3], PK['days'][-1]['name'])
