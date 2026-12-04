# 12/4 심학중1 천재(소영순) 학교 추가 프린트(단어 퀴즈 + 문장 연습, 5과·6과) → 데일리 DAY 2개 (m1-chunjae-so-L6 맨 끝, id sp5·sp6)
# 원본 스캔 work_src/m1sh/print1204.pdf (1~2쪽 6과, 3~4쪽 5과). 프린트 문항을 빠짐없이 그대로 + 정답은 교과서 대화문 표현으로 확인
# 단계: ① 단어 익히기(vocab) ② 첫 글자 힌트 철자 쓰기 ③ 보기에서 단어 고르기 ④ 알맞은 뜻 고르기 ⑤ 핵심 표현 빈칸 ⑥ 단어 순서 맞추기 ⑦ 우리말을 영어로
import json, re, subprocess
path = '/home/claude/proj/data/m1-chunjae-so-L6.js'
def V(*xs):   # 마침표·물음표 있는/없는 답 모두
    out = []
    for x in xs: out += [x, x.rstrip('.?!')] if x[-1] in '.?!' else [x, x + '.']
    return out
def BL(s, ans, pool, ex):
    others = [w for w in pool if w != ans][:3]
    assert '____' in s and len(others) == 3
    return {'s': s, 'opts': [ans] + others, 'ex': '정답 ▶ %s\n이유: %s' % (ans, ex)}
def MC(q, ans, opts, ex): return {'q': q, 'opts': [ans] + [o for o in opts if o != ans], 'ex': '정답 ▶ %s\n%s' % (ans, ex)}
L = {}
L['5'] = dict(
 id='sp5', rng='학교 추가 프린트 · 5과 단어 퀴즈 + 문장 연습 (걱정 묻기·위로)',
 story='심학중 추가 프린트 5과 — 단어 퀴즈 A~D(26문항) + 문장 연습 A~C(14문항)를 그대로 익혀요.',
 vocab=[('garden', '정원'), ('hospital', '병원'), ('worried', '걱정하는'), ('weather', '날씨'), ('camp', '캠프, 야영'), ('outside', '밖에서, 밖으로'), ('these days', '요즘'), ('learn', '배우다'),
        ('flower pot', '화분'), ('miss', '놓치다'), ('practice', '연습하다'), ('doll', '인형'), ('better', '더 잘, 더 나은'), ('upset', '속상한'), ('nervous', '긴장한'), ('pillow', '베개'),
        ('mistake', '실수'), ("What's the matter?", '무슨 일 있니?'), ('break - broke', '깨뜨리다 - 깨뜨렸다'), ('take away', '가져가다, 없애 주다')],
 spell=[('화분', 'f___ p___', 'flower pot', "I broke a flower pot in the garden."), ('놓치다', 'm___', 'miss', 'I missed the ball many times.'), ('연습하다', 'p___', 'practice', 'We practiced a lot.'),
        ('인형', 'd___', 'doll', 'worry dolls 걱정 인형'), ('더 잘, 더 나은', 'b___', 'better', "You'll do better this time. / I feel better now."), ('속상한', 'u___', 'upset', 'You look upset.'),
        ('긴장한', 'n___', 'nervous', "I'm too nervous about tomorrow's game."), ('베개', 'p___', 'pillow', 'keep her under my pillow')],
 pickpool=['matter', 'broke', 'mistakes', 'worried', 'practiced', 'take away'],
 pick=[("What's the ____?", 'matter', "What's the matter? = 무슨 일 있니? (걱정·상태 묻기)"), ('I ____ a flower pot in the garden.', 'broke', 'break의 과거 broke — 화분을 깼어요'),
       ('We all learn from our ____.', 'mistakes', '실수에서 배운다 — our 뒤 복수 mistakes'), ("I'm ____ about my dog.", 'worried', "I'm worried about ~ = ~이 걱정돼"),
       ('We ____ a lot for the game.', 'practiced', '경기를 위해 많이 연습했다 — 과거 practiced'), ('She will ____ my worries.', 'take away', '걱정 인형이 걱정을 가져가 줄 거예요 — will + 동사원형')],
 mean=[('nervous', '긴장한'), ('pillow', '베개'), ('mistake', '실수'), ('upset', '속상한')],
 keypool=['matter', 'worried', "Don't", 'Why', 'sorry', 'broke'],
 key=[("What's the ____?", 'matter', '무슨 일 있니? → 걱정·상태 묻기'), ("I'm ____ about my dog.", 'worried', '걱정 말하기 I\'m worried about ~'),
      ("____ worry. It's okay.", "Don't", '위로하기 Don\'t worry.'), ("____ don't you play with him outside?", 'Why', '제안하기 Why don\'t you ~? (~하는 게 어때?)'),
      ("I'm ____ to hear that.", 'sorry', "I'm sorry to hear that. = 안됐구나 (위로)"), ('I ____ a flower pot in the garden.', 'broke', 'break - broke (과거)')],
 scr=[('무슨 일 있니?', "What's the matter?"), ('나는 우리 개가 걱정돼.', "I'm worried about my dog."), ('나는 정원에서 화분을 깼어.', 'I broke a flower pot in the garden.'), ('나는 그와 축구를 할 거야.', "I'll play soccer with him.")],
 write=[('무슨 일이야?', 'matter', V("What's the matter?", 'What is the matter?'), "걱정·상태 묻기 = What's the matter?"),
        ('나는 내일 경기가 걱정돼.', 'worried, game', V("I'm worried about tomorrow's game.", "I am worried about tomorrow's game.", "I'm worried about the game tomorrow.", "I am worried about the game tomorrow."), "I'm worried about + 걱정거리"),
        ('걱정하지 마.', 'worry', V("Don't worry.", 'Do not worry.'), "위로 = Don't worry."),
        ('나는 정원에서 화분을 깨뜨렸어.', 'broke, flower pot', V('I broke a flower pot in the garden.', 'I broke the flower pot in the garden.'), 'break의 과거 broke · in the garden')])
L['6'] = dict(
 id='sp6', rng='학교 추가 프린트 · 6과 단어 퀴즈 + 문장 연습 (관심·조언)',
 story='심학중 추가 프린트 6과 — 단어 퀴즈 A~D(26문항) + 문장 연습 A~C(14문항)를 그대로 익혀요.',
 vocab=[('eco-friendly', '친환경적인'), ('interested', '관심 있는'), ('interesting', '흥미로운'), ('upcycling', '업사이클링(재활용해 더 좋은 물건 만들기)'), ('website', '웹사이트'), ('idea', '생각, 아이디어'),
        ('wild', '야생의'), ('protect', '보호하다'), ('sign', '표지판'), ('speech', '연설'), ('desert', '사막'), ('trash', '쓰레기'), ('director', '감독'), ('touch', '만지다'), ('forest', '숲'), ('designer', '디자이너')],
 spell=[('표지판', 's___', 'sign', 'Look at the sign.'), ('연설', 's___', 'speech', 'Linda Han is giving a speech in the main hall.'), ('사막', 'd___', 'desert', 'wild animals in deserts'),
        ('쓰레기', 't___', 'trash', "Don't throw away trash in the forest."), ('감독', 'd___', 'director', 'You should learn from movie directors.'), ('만지다', 't___', 'touch', 'You should not touch them.'),
        ('숲', 'f___', 'forest', "I'm interested in forests."), ('디자이너', 'd___', 'designer', 'I want to become an app designer.')],
 pickpool=['interested', 'interesting', 'should', 'trash', 'protect', 'speech'],
 pick=[("I'm ____ in eco-friendly cars.", 'interested', "be interested in = ~에 관심이 있다 (사람의 감정 → interested)"), ('Your app is very ____.', 'interesting', '앱이 흥미로운 것 → interesting (사물)'),
       ('You ____ learn programming.', 'should', 'You should + 동사원형 = ~해야 해 (조언)'), ("Don't throw away ____ in the forest.", 'trash', '숲에 쓰레기를 버리지 마세요'),
       ('We should ____ trees and animals.', 'protect', 'should + 동사원형 protect(보호하다)'), ('The director is giving a ____ in the main hall.', 'speech', 'give a speech = 연설하다')],
 mean=[('sign', '표지판'), ('idea', '생각'), ('wild', '야생의'), ('desert', '사막')],
 keypool=['interested', "Let's", 'should', "Don't", 'want', 'about'],
 key=[("I'm ____ in upcycling.", 'interested', "관심 말하기 I'm interested in ~"), ('____ go see them.', "Let's", "Let's + 동사원형 = ~하자"),
      ('You ____ learn programming.', 'should', '조언하기 You should ~'), ('____ throw away trash in the forest.', "Don't", "Don't + 동사원형 = ~하지 마"),
      ('Do you ____ to protect trees?', 'want', 'Do you want to ~? = ~하고 싶니?'), ("What's it ____?", 'about', "What's it about? = 그건 무엇에 관한 거니?")],
 scr=[('나는 자연에 관심이 있어.', "I'm interested in nature."), ('너는 새로운 아이디어를 모아야 해.', 'You should collect new ideas.'), ('너는 그것들을 만지면 안 돼.', 'You should not touch them.'), ('그것은 무엇에 관한 거니?', "What's it about?")],
 write=[('나는 친환경 자동차에 관심이 있어.', 'interested, eco-friendly', V("I'm interested in eco-friendly cars.", 'I am interested in eco-friendly cars.'), "I'm interested in + 명사"),
        ('너는 프로그래밍을 배워야 해.', 'should, programming', V('You should learn programming.'), 'You should + 동사원형'),
        ('같이 가자.', 'Let\'s, together', V("Let's go together."), "Let's + 동사원형"),
        ('숲에 쓰레기를 버리지 마세요.', 'throw away, trash', V("Don't throw away trash in the forest.", "Don't throw trash away in the forest.", 'Do not throw away trash in the forest.', 'Do not throw trash away in the forest.'), "Don't + 동사원형 (금지)")])
DAYS = []
for k in ('5', '6'):
    c = L[k]
    assert len(c['spell']) == 8 and len(c['pick']) == 6 and len(c['mean']) == 4 and len(c['key']) == 6 and len(c['scr']) == 4 and len(c['write']) == 4
    allko = [v[1] for v in c['vocab']]
    for w, m in c['mean']: assert (w, m) in [(a, b.split(',')[0]) for a, b in c['vocab']] or m in allko or any(m in b for _, b in c['vocab']), (w, m)
    meanopts = [m for _, m in c['mean']]
    steps = [
     {'type': 'vocab', 'title': '① 단어 익히기', 'quizN': len(c['vocab']), 'items': [[a, b] for a, b in c['vocab']]},
     {'type': 'verb', 'title': '② 첫 글자 힌트로 쓰기', 'guide': '단어 퀴즈 B — 우리말 뜻과 첫 글자를 보고 영어 단어를 쓰세요.', 'ph': '영어 단어',
      'items': [{'s': '%s → ___' % ko, 'v': hint, 'a': [en], 'ex': '정답 ▶ %s\n대화문: %s' % (en, ctx)} for ko, hint, en, ctx in c['spell']]},
     {'type': 'blank', 'title': '③ 보기에서 단어 고르기', 'guide': '단어 퀴즈 C — 빈칸에 알맞은 단어를 고르세요.', 'items': [BL(s, a, c['pickpool'], ex) for s, a, ex in c['pick']]},
     {'type': 'mc', 'title': '④ 알맞은 뜻 고르기', 'guide': '단어 퀴즈 D — 단어의 뜻을 고르세요.',
      'items': [MC('<b>%s</b>의 뜻은?' % w, m, meanopts, '이유: %s = %s' % (w, m)) for w, m in c['mean']]},
     {'type': 'blank', 'title': '⑤ 핵심 표현 빈칸', 'guide': '문장 연습 A — 대화문 핵심 표현을 완성하세요.', 'items': [BL(s, a, c['keypool'], ex) for s, a, ex in c['key']]},
     {'type': 'scramble', 'title': '⑥ 단어 순서 맞추기', 'guide': '문장 연습 B — 우리말에 맞게 단어를 눌러 문장을 완성하세요.', 'items': [{'ko': ko, 'en': en} for ko, en in c['scr']]},
     {'type': 'verb', 'title': '⑦ 우리말을 영어로', 'guide': '문장 연습 C — 우리말을 보고 영어 문장 전체를 쓰세요. (괄호 속 단어 힌트)', 'ph': '영어 문장',
      'items': [{'s': '%s ___' % ko, 'v': hint, 'a': a, 'ex': '정답 ▶ %s\n포인트: %s' % (a[0], ex)} for ko, hint, a, ex in c['write']]}]
    for s in steps:
        if s['type'] == 'verb':
            for it in s['items']: assert it['s'].count('___') == 1
        if s['type'] == 'mc':
            for it in s['items']: assert len(it['opts']) == 4 and len(set(it['opts'])) == 4
    DAYS.append({'id': c['id'], 'name': '', 'range': c['rng'], 'story': c['story'],
                 'passage': [['#', c['rng'], '']] + [['', a, b] for a, b in c['vocab']] + [['', en, ko] for ko, en in c['scr']] + [['', a[0], ko] for ko, _, a, _ in c['write']],
                 'steps': steps})
src = open(path, encoding='utf-8').read()
src = re.sub(r'\n?/\* M1SPR-DAYS.*?/\* /M1SPR-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
src += ('/* M1SPR-DAYS: 12/4 학교 추가 프린트 5과·6과 단어 퀴즈 + 문장 연습 (gen/m1spr/gen.py · 손으로 고치지 말 것) */\n'
        '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return ["sp5","sp6"].indexOf(d.id)<0;}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1);});})();\n'
        '/* /M1SPR-DAYS */\n') % json.dumps(DAYS, ensure_ascii=False)
open(path, 'w', encoding='utf-8').write(src)
out = subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.days.slice(-3).map(d=>d.name+' '+d.id+' '+d.steps.map(s=>s.items.length).join('/')).join('\\n'))" % path]).decode()
print(out)
