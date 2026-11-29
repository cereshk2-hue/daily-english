# 11/29 중산중1 6과 본문 오류 고치기 (선생님 학습지 'Reading 연습 문제 2' 01~23, work_src/m1err/err6.pdf · 그림 PDF라 눈으로 옮김) → m1-donga-yoon-L6 맨 끝 DAY fx6
# step type 'fixs' (5과 fx5와 같은 방식): 1차 23문장 → 틀린 문장만 3번 더 → 정답·해설. 23문장 모두 틀린 곳 있음(○ 없음)
# 정답 = 교과서 본문(앱 d1·d2) 그대로 — assert로 확인. 줄임말(didn't ↔ did not 등)·이름표(Olivia:) 빼고 쓴 답도 정답
import json, re, subprocess, sys
sys.path.insert(0, '/home/claude/srcrepo/generators')
from gencommon import write
path = '/home/claude/proj/data/m1-donga-yoon-L6.js'
Q = [  # (학습지 문장, 정답, 해설)
 ("Every day, we produce lots for waste, and the Earth is getting sick and sick.", "Every day, we produce lots of waste, and the Earth is getting sicker and sicker.", "lots of(많은) / 비교급 and 비교급 = 점점 더 ~한 → sicker and sicker"),
 ("Do you want save the Earth?", "Do you want to save the Earth?", "want + to부정사 → want to save"),
 ("Then, to join the zero-waste challenge, and share your stories.", "Then, join the zero-waste challenge, and share your stories.", "명령문은 동사원형으로 시작 → join (and share와 나란히)"),
 ("Olivia: My birthday is last Saturday, and my family and I eat out.", "Olivia: My birthday was last Saturday, and my family and I ate out.", "last Saturday(지난 일) → 과거 was, ate out(eat - ate)"),
 ("There was lots of leftovers, but we brought it home.", "There were lots of leftovers, but we brought them home.", "leftovers(복수) → There were, 그것들 → them"),
 ("The next day, I made a nice lunch out them.", "The next day, I made a nice lunch out of them.", "out of = ~로(재료) — of 빠짐"),
 ("FYI, you can found great cooking ideas for leftovers in the Internet.", "FYI, you can find great cooking ideas for leftovers on the Internet.", "can + 동사원형 find / 인터넷에서 = on the Internet"),
 ("Domingo: My dog teared my bag.", "Domingo: My dog tore my bag.", "tear - tore - torn (불규칙)"),
 ("I wanted buying a new one, but I thinked again.", "I wanted to buy a new one, but I thought again.", "want + to부정사 / think - thought (불규칙)"),
 ("I learned that reuse is important of zero-waste living.", "I learned that reusing is important for zero-waste living.", "주어 자리 → 동명사 reusing / ~에 중요한 = important for"),
 ("But, I decided fixing it and reusing it.", "So, I decided to fix it and reuse it.", "앞 문장의 결과 → So(그래서) / decide + to부정사 → to fix ~ and (to) reuse"),
 ("I'm not very good at sew, and I don't think that the bag looks perfectly.", "I'm not very good at sewing, and I don't think that the bag looks perfect.", "전치사 at 뒤 → 동명사 sewing / look + 형용사 → looks perfect"),
 ("I guess when it's all right.", "I guess it's all right.", "guess 뒤 목적어절 → (that) it's all right. when(~할 때)은 뜻이 안 맞음"),
 ("Emma: I use often food delivery services, but today I wasn't.", "Emma: I often use food delivery services, but today I didn't.", "빈도부사 often은 일반동사 앞 / 앞 동사가 일반동사 use → didn't (use ~ 생략)"),
 ("Instead, I walked to my favorite restaurant with a reusable container and pick up the food.", "Instead, I walked to my favorite restaurant with a reusable container and picked up the food.", "walked와 나란히 과거 → picked up"),
 ("I heard if plastic goes never away completely.", "I heard that plastic never goes away completely.", "heard 뒤 '~라고' → 접속사 that / 빈도부사 never는 일반동사 앞 → never goes away"),
 ("I didn't use some single-use plastic today.", "I didn't use any single-use plastic today.", "부정문에서는 some 대신 any"),
 ("I felt well!", "I felt good!", "feel + 형용사 → felt good (well은 '잘'이라는 부사)"),
 ("Minsu: Yesterday, I took some plastic and glass bottles from a recycling machine near my house.", "Minsu: Yesterday, I took some plastic and glass bottles to a recycling machine near my house.", "병을 기계'로' 가져갔다 → take A to B (from은 '~에서')"),
 ("I put it into the machine one by one, and I got some points on return.", "I put them into the machine one by one, and I got some points in return.", "병들(복수) → them / 그 대가로 = in return"),
 ("What I can do with those points?", "What can I do with those points?", "의문문 어순: 의문사 + 조동사 + 주어 + 동사원형"),
 ("Well, I can used them like money.", "Well, I can use them like money.", "can + 동사원형 use"),
 ("Don't you think that cool?", "Don't you think that's cool?", "that 뒤에 동사가 없음 → that's(that is) cool"),
]
assert len(Q) == 23
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % path]))
D = {d['id']: d for d in PK['days']}
txt = ' '.join(l[1] for k in ('d1', 'd2') for l in D[k]['passage'] if l[0] != '#')
NAMES = ('Olivia: ', 'Domingo: ', 'Emma: ', 'Minsu: ')
def bare(a):
    for n in NAMES:
        if a.startswith(n): return a[len(n):]
    return a
for s, a, ex in Q: assert bare(a) in txt, a
CON = [("didn't", 'did not'), ("don't", 'do not'), ("Don't you", 'Do you not'), ("I'm", 'I am'), ("it's", 'it is'), ("that's", 'that is')]
def variants(a):
    out = [a]
    if bare(a) != a: out.append(bare(a))
    for x, y in CON:
        out += [v.replace(x, y) for v in out if x in v]
    return list(dict.fromkeys(out))
ALT = {13: ["I guess that it's all right."], 16: ['I heard plastic never goes away completely.'], 12: ["I'm not very good at sewing, and I don't think the bag looks perfect."], 23: ['Don\'t you think that is cool?']}   # that 생략/추가해도 정답
src = open(path, encoding='utf-8').read()
cut = re.search(r'\n/\* [A-Z0-9]+-TESTS', src).start() + 1
head, tail = src[:cut], src[cut:]
head = head[:head.index('window.PKG')]
PK2 = json.loads(subprocess.check_output(['node', '-e', "global.window={};eval(require('fs').readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(window.PKG))"], input=src[:cut].encode()))
day = {'id': 'fx6', 'name': '', 'range': '6과 본문 오류 고치기 (Reading 연습 문제 2)', 'story': '23문장 · 틀린 부분을 모두 고쳐 쓰기 · 틀린 문장만 3번 더',
       'passage': [['#', '6과 본문 · 오류 고치기 — 바른 본문은 다 풀고 나면 해설에 나와요', '']],
       'steps': [{'type': 'fixs', 'title': '6과 본문 오류 고치기', 'guide': '각 문장에서 어법이나 어휘의 쓰임이 틀린 부분을 모두 찾아 바르게 고쳐 쓰세요. 맞는 문장이면 ○를 누르세요.',
                  'items': [{'no': '%02d' % (i + 1), 's': s, 'a': list(dict.fromkeys(variants(a) + [w for x in ALT.get(i + 1, []) for w in variants(x)])), 'ex': ex} for i, (s, a, ex) in enumerate(Q)]}]}
PK2['days'] = [d for d in PK2['days'] if d['id'] != 'fx6'] + [day]
for i, d in enumerate(PK2['days']): d['name'] = 'DAY %d' % (i + 1)
if 'gen6.py' not in head: head = head.rstrip('\n') + '\n/* 11/29: 6과 본문 오류 고치기 DAY fx6 (gen/m1err/gen6.py, step type fixs) */\n'
write(PK2, path, head)
open(path, 'a', encoding='utf-8').write(tail)
print(len(PK2['days']), PK2['days'][-1]['name'], [len(i['a']) for i in day['steps'][0]['items']])
