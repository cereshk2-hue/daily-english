# 12/3 중산중1 5·6·7과 '본문 다시 보기' DAY 3개 (시험 직전 · 수업 2번 남음 → 집에서 15분씩)
# 원문판(print/m1wv l5b·l67 HTML)의 본문 노란·초록 칠 = 빈칸 채우기 / ★ 꼭 외울 문장 9개 = 통째로 쓰기 / 오럴 카드 C = 본문 질문 객관식
# → m1-donga-yoon-L6 맨 끝 /* M1WV-DAYS */. 'python3 days.py emit'
import sys, re, json, subprocess
from bs4 import BeautifulSoup
OUT = '/home/claude/out/m1wv/'
path = '/home/claude/proj/data/m1-donga-yoon-L6.js'
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % path]))
D = {d['id']: d['passage'] for d in P['days']}
BODY = {'5': ('L5a', 'L5b'), '6': ('d1', 'd2'), '7': ('d3', 'd4')}
TTL = {'5': 'Who Threw a Cake at the Monalisa?', '6': 'Zero-Waste Challenge', '7': "Let's Make a Movie!"}
def hint(ph): return ' '.join(w[0] + '_' * max(1, len(re.sub(r"[^A-Za-z']", '', w)) - 1) if re.match(r'[A-Za-z]', w) else w for w in ph.split())
Q = {
 '5': [("Where did someone throw a cake at the Monalisa?", ["In the Botero Museum in Bogota", "In Camila's Bakery", "In a museum in Spain", "In a park in Paris"], "Last Saturday, someone threw a cake at the Monalisa in the Botero Museum in Bogota, Colombia."),
       ("How many eyewitnesses were there?", ["Four", "Three", "Five", "Two"], "There were four eyewitnesses."),
       ("What fell off the old man's head?", ["His wig", "His hat", "A piece of cake", "His glasses"], "It was his wig."),
       ("Where was the cake box from?", ["Camila's Bakery", "The museum shop", "Diego's house", "A supermarket"], "The box was from Camila's Bakery."),
       ("Who threw the cake at the Monalisa?", ["Larry Johnson", "Andres Lozano", "Tim Baker", "Luca Ferez"], "173cm · 긴 갈색 머리 · 영어만 · 파란 눈 → Larry Johnson")],
 '6': [("What did Olivia make out of the leftovers?", ["A nice lunch", "A birthday cake", "A nice dinner", "A new bag"], "The next day, I made a nice lunch out of them."),
       ("Why did Domingo want to buy a new bag?", ["His dog tore his bag.", "He lost his bag.", "His bag was too small.", "He wanted a fashionable bag."], "My dog tore my bag."),
       ("What did Emma take to her favorite restaurant?", ["A reusable container", "A plastic bag", "Some glass bottles", "A delivery box"], "I walked to my favorite restaurant with a reusable container"),
       ("What did Minsu get in return?", ["Some points", "Some money", "New bottles", "A gift card"], "I got some points in return."),
       ("What can Minsu do with the points?", ["He can use them like money.", "He can give them to his friends.", "He can recycle them.", "He can change them into bottles."], "Well, I can use them like money.")],
 '7': [("What is the movie Happy Days about?", ["The friendship between Tom and his dog Max", "A trip to a beautiful beach", "A boy who wants to be a director", "A girl and her cat"], "It's a movie about the friendship between Tom and his dog Max."),
       ("What is Anna's job?", ["A location manager", "A film editor", "A Foley artist", "An animal wrangler"], "I'm a location manager, and my job is to find perfect places for shooting."),
       ("What is Peter going to use to capture their happy moments?", ["Drones", "Hand signals", "Rice and a plastic container", "A computer program"], "To capture their happy moments, I'm going to use drones."),
       ("Why does Jennifer use hand signals?", ["To calm Max", "To find places for shooting", "To create sound effects", "To change the order of scenes"], "So, I use hand signals to calm him."),
       ("How did Chris make the sound of waves?", ["With rice and a plastic container", "With real ocean waves", "With a computer program", "With water and a glass bottle"], "I made that sound with rice and a plastic container.")],
}
TEXT = {n: ' '.join(r[1] for pid in BODY[n] for r in D[pid]) for n in BODY}
DAYS = []
for n, f in (('5', 'l5b.html'), ('6', 'l6.html'), ('7', 'l7.html')):
    s = BeautifulSoup(open(OUT + f, encoding='utf-8').read(), 'html.parser')
    p2 = s.select('.page')[1]
    fill = []
    for ln in p2.select('.cols .ln'):
        if ln.find_parent(class_='must'): continue
        en_el = ln.select_one('.en'); ko = ln.select_one('.ko').get_text().strip(); en = en_el.get_text()
        assert en in TEXT[n], en
        for b in en_el.select('b.k, b.g, b.v'):
            ph = b.get_text()
            # 칠한 자리만 ___ (같은 말이 앞에 또 있으면 그 자리 기준)
            pre = ''.join(x.get_text() if hasattr(x, 'get_text') else str(x) for x in b.previous_siblings[::-1]) if False else None
            idx = sum(len(x.get_text() if hasattr(x, 'get_text') else str(x)) for x in reversed(list(b.previous_siblings)))
            assert en[idx:idx + len(ph)] == ph, (en, ph)
            fill.append({'s': en[:idx] + '___' + en[idx + len(ph):], 'v': ko + ' · ' + hint(ph), 'a': [ph],
                         'ex': '핵심 ▶ %s\n포인트 ▶ 원문판 노란·초록 칠 부분 — 첫 글자: %s' % (en, hint(ph))})
    must = []
    for li in p2.select('.box.must li'):
        en = li.select_one('.en').get_text(); ko = li.select_one('.ko'); tg = ko.select_one('.tg').get_text(); ko.select_one('.tg').decompose()
        assert en in TEXT[n], en
        must.append({'s': '___', 'v': ko.get_text().strip(), 'a': [en, en.rstrip('.!?')], 'ex': '핵심 ▶ %s\n포인트 ▶ %s' % (en, tg)})
    mc = []
    for q, opts, ev in Q[n]:
        assert len(set(opts)) == 4
        mc.append({'q': q, 'opts': opts, 'ex': '핵심 ▶ 정답: %s\n포인트 ▶ 본문: %s' % (opts[0], ev)})
    passage = [['#', '%s과 본문 · %s' % (n, TTL[n]), '']] + [[r[0], r[1], r[2]] for pid in BODY[n] for r in D[pid] if r[1] not in ('❶', '❷', '❸', '❹', '❺', '❻')]
    DAYS.append({'id': 'rv%s' % n, 'name': '', 'range': '%s과 본문 다시 보기 (시험 직전)' % n, 'story': '원문판·워크시트와 같은 문장 · 빈칸 → ★ 문장 통째로 → 본문 질문', 'passage': passage, 'steps': [
        {'type': 'verb', 'title': '본문 빈칸 채우기', 'ph': '빈칸에 들어갈 말', 'guide': '원문판에서 노란·초록으로 칠한 곳이에요. 우리말과 첫 글자 힌트를 보고 빈칸을 채워요. 대소문자는 안 봐요.', 'items': fill},
        {'type': 'verb', 'title': '★ 꼭 외울 문장 통째로 쓰기', 'ph': '문장 전체 쓰기', 'guide': '우리말만 보고 문장 전체를 영어로 써요. 마침표는 없어도 돼요. 틀린 문장은 오답 학습에서 맞힐 때까지 다시 나와요.', 'items': must},
        {'type': 'mc', 'title': '본문 내용 질문', 'guide': '본문 내용을 떠올리며 알맞은 답을 골라요.', 'items': mc}]})
    print(n, '빈칸', len(fill), '★', len(must), '질문', len(mc))
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* M1WV-DAYS.*?/\* /M1WV-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = [d['id'] for d in DAYS]
    src += ('/* M1WV-DAYS: 12/3 5·6·7과 본문 다시 보기 (gen/m1wv/days.py · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return %s.indexOf(d.id)<0}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1)});})();\n'
            '/* /M1WV-DAYS */\n') % (json.dumps(DAYS, ensure_ascii=False), json.dumps(ids))
    open(path, 'w', encoding='utf-8').write(src); print('emit')
