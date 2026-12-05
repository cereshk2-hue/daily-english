# 12/5 중산중1 대화문 프린트(60문항) — 선생님이 다른 창에서 만든 답지(answer_key.txt) → 앱 OMR(아이들 답 입력). 문제지는 아이들 손에 있음
import re, json, sys, subprocess
K = open('/home/claude/srcrepo/gen/m1dlgp/answer_key.txt', encoding='utf-8').read().split('\n')
C = '①②③④⑤'
ans = {}
for l in K[2:12]:
    c = l.split('\t')
    for i in range(0, len(c) - 1, 2):
        n, a = int(c[i]), c[i + 1].strip()
        ans[n] = a
assert sorted(ans) == list(range(1, 61))
exl = K[20:]
exl = [l for l in exl if l.strip()]
mcn = [n for n in range(1, 61) if ans[n] != '주관식']
# 해설 줄 = 객관식 문항 순서대로(맨 앞 기호가 정답). 55·57은 한 줄에 같이 있음("④, 57. ③")
EXP = {}; j = 0
for n in mcn:
    if n == 57: EXP[57] = EXP[55]; continue
    l = exl[j]; j += 1
    head = l.split(':')[0]
    if n == 55: assert head.startswith('④, 57. ③'), l
    else: assert head.replace(' ', '') == ans[n].replace(' ', ''), (n, head, ans[n])
    EXP[n] = l.split(':', 1)[1].strip()
assert j == len(exl), (j, len(exl))
SUB = {4: [('(A)', ['I am interested in playing games'], 0.5), ('(B)', ['I want to be a pro gamer'], 0.5)],
       28: [('', ['I want to be a chef'], 1)], 40: [('', ['I am interested in cooking', "I'm interested in cooking"], 1)],
       51: [('', ['What do you want to be in the future?'], 1)], 53: [('', ['I am interested in making airplanes'], 1)],
       54: [('', ['What do you want to be in the future?'], 1)]}
SEX = {4: "(A) I am interested in playing games. (6단어) / (B) I want to be a pro gamer. (7단어) — 축약형 금지라서 I'm이 아니라 I am",
       28: 'I want to be a chef.', 40: "I am interested in cooking. (I'm interested in cooking.도 정답)", 51: 'What do you want to be in the future?',
       53: 'I am interested in making airplanes. (interest→interested, make→making + I, am, in, airplanes 추가 = 6단어)', 54: 'What do you want to be in the future? (9단어)'}
items = []
for n in range(1, 61):
    if n in SUB:
        items.append({'kind': 'write', 'n': '서술형 %d' % n, 'src': '대화문 프린트', 'stem': '%d번 (서술형) — 답을 그대로 적어요.' % n, 'body': '', 'pts': sum(b[2] for b in SUB[n]),
                      'blanks': [{'label': lab, 'pts': p, 'ans': a, 'chk': []} for lab, a, p in SUB[n]], 'model': SEX[n], 'ex': '정답 ▶ ' + SEX[n]})
        continue
    a = ans[n]
    if ',' in a: av = [C.index(x.strip()) for x in a.split(',')]
    else: av = C.index(a)
    items.append({'n': n, 'src': '대화문 프린트', 'stem': '%d번' % n + (' (정답 2개 — 모두 고르기)' if isinstance(av, list) else ''), 'body': '', 'opts': list(C), 'en': False, 'ans': av,
                  'ex': '정답 ▶ %s\n%s' % (a, EXP[n]), 'ctx': '', 'pts': 1, 'words': [], 'kos': []})
T = [{'id': 'm1dlgp-1', 'kind': 'exam', 'retry': 1, 'short': '대화문 프린트', 'title': '족보 OMR · 중산중1 대화문 프린트 60문항 · 답 입력 (선생님 답지)', 'school': '중산중 1학년', 'minutes': 60,
      'pmKind': '대화문 OMR', 'pmLabel': '대화문 프린트 60문항',
      'note': '어제 받은 대화문 프린트(60문항)를 종이로 풀고, 여기엔 답만 입력해요. 59번은 정답이 2개라 둘 다 골라요. 서술형(4·28·40·51·53·54번)은 문장을 그대로 적어요(축약형 금지 조건이 있는 문제는 I am처럼 풀어 써요).',
      'items': items}]
print(len(items), sum(i['pts'] for i in items), ''.join(C[i['ans']] if isinstance(i.get('ans'), int) else ('M' if 'ans' in i else 'W') for i in items))
if 'emit' in sys.argv:
    path = '/home/claude/proj/data/m1-donga-yoon-L6.js'; src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* M1DLGP-TESTS.*?/\* /M1DLGP-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = ('/* M1DLGP-TESTS: 12/5 중산중1 대화문 프린트 60문항 답 입력 (gen/m1dlgp/build.py · 손으로 고치지 말 것) */\n'
           '(function(){var P=window.PKG,N=%s;P.tests=(P.tests||[]).filter(function(t){return t.id!=="m1dlgp-1";}).concat(N);})();\n/* /M1DLGP-TESTS */\n') % json.dumps(T, ensure_ascii=False)
    m = re.search(r'\n/\* JB-NAMES', src)
    src = src[:m.start()] + '\n' + blk.rstrip('\n') + src[m.start():] if m else src + blk
    open(path, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.tests.slice(-3).map(t=>t.id+' '+t.items.length).join(' | '))" % path]).decode())
