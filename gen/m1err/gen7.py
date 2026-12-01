# 12/1 중산중1 7과 본문 오류 고치기 (학습지 'Reading 연습 문제 2' 01~28, 업로드 PDF 그림으로 옮김) → m1-donga-yoon-L6 DAY fx7 (fx6 바로 뒤 = DAY 27, 뒤 DAY는 하나씩 밀림)
# 맞는 문장(○) 01·07·09·13·19·23·26. 정답 = 교과서 본문(앱 d3·d4) 그대로 — assert
import json, re, subprocess, sys
sys.path.insert(0, '/home/claude/srcrepo/generators')
from gencommon import write
path = '/home/claude/proj/data/m1-donga-yoon-L6.js'
Q = [
 ("Hi, I'm Jim Brown, the director of Happy Days.", None, "맞는 문장"),
 ("It's a movie about the friendship between Tom or his dog Max.", "It's a movie about the friendship between Tom and his dog Max.", "between A and B = A와 B 사이의 (or ✘)"),
 ("A lot of people are working hard to created this movie.", "A lot of people are working hard to create this movie.", "to부정사 = to + 동사원형 → to create"),
 ("Do you want meeting some of them?", "Do you want to meet some of them?", "want + to부정사 → want to meet"),
 ("I'm Anna, and I finded this beautiful beach.", "I'm Anna, and I found this beautiful beach.", "find - found (불규칙)"),
 ("I'm a location manager, and my job is to find perfect places for shoot.", "I'm a location manager, and my job is to find perfect places for shooting.", "전치사 for 뒤 → 명사(동명사) shooting(촬영)"),
 ("Of course, it is not easy, but I love my job.", None, "맞는 문장"),
 ("I like to travel and enjoys challenges.", "I like to travel and enjoy challenges.", "주어 I → enjoy (like와 나란히)"),
 ("I'm Peter, the director of photography for this movie.", None, "맞는 문장"),
 ("I'm in charge on all the cameras.", "I'm in charge of all the cameras.", "be in charge of = ~을 담당하다"),
 ("Today, Tom and Max is going to play together with a ball on the beach.", "Today, Tom and Max are going to play together with a ball on the beach.", "주어 Tom and Max(복수) → are going to"),
 ("For capture their happy moments, I'm going to using drones.", "To capture their happy moments, I'm going to use drones.", "~하기 위해 = To capture (목적의 to부정사) / be going to + 동사원형 → use"),
 ("I'm Jennifer.", None, "맞는 문장"),
 ("I trained and take care of Max for a long time.", "I trained and took care of Max for a long time.", "trained와 나란히 과거 → took care of"),
 ("Max is a great actor, but he sometimes gets too exciting when a lot of people is around.", "Max is a great actor, but he sometimes gets too excited when a lot of people are around.", "사람이 흥분한 상태 → excited / a lot of people(복수) → are"),
 ("So, I use hand signals for calm him.", "So, I use hand signals to calm him.", "~하기 위해 → to calm (목적의 to부정사)"),
 ("Who I am?", "Who am I?", "의문문 어순: 의문사 + be동사 + 주어"),
 ("I'm a animal wrangler.", "I'm an animal wrangler.", "모음 소리 앞 → an animal"),
 ("My name is Emma, and I'm a film editor.", None, "맞는 문장"),
 ("My work begin after the shooting is over.", "My work begins after the shooting is over.", "주어 My work(3인칭 단수) → begins"),
 ("To creating a better story, I can change the order of scenes or deleting some of them.", "To create a better story, I can change the order of scenes or delete some of them.", "목적의 to부정사 → To create / can 뒤 change와 나란히 → delete"),
 ("Storytelling skills is important for my job, but I read a lot.", "Storytelling skills are important for my job, so I read a lot.", "주어 skills(복수) → are / 중요해서 많이 읽는다(결과) → so"),
 ("I'm Chris, and I'm a Foley artist.", None, "맞는 문장"),
 ("I create sound effects in my studio when record on location is not easy.", "I create sound effects in my studio when recording on location is not easy.", "when 절의 주어 자리 → 동명사 recording(녹음하는 것)"),
 ("Listen careful.", "Listen carefully.", "동사 listen을 꾸밈 → 부사 carefully"),
 ("Do you hear the sound of waves?", None, "맞는 문장"),
 ("I made that sound of rice and a plastic container.", "I made that sound with rice and a plastic container.", "~을 가지고(도구·재료) → with"),
 ("Doesn't it sound really?", "Doesn't it sound real?", "sound + 형용사(~하게 들리다) → real"),
]
assert len(Q) == 28
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % path]))
D = {d['id']: d for d in PK['days']}
txt = ' '.join(l[1] for k in ('d3', 'd4') for l in D[k]['passage'] if l[0] != '#')
for s, a, ex in Q: assert (a or s) in txt, (a or s)
CON = [("It's", 'It is'), ("I'm", 'I am'), ("Doesn't it", 'Does it not')]
def variants(a):
    out = [a]
    for x, y in CON: out += [v.replace(x, y) for v in out if x in v]
    return list(dict.fromkeys(out))
src = open(path, encoding='utf-8').read()
cut = re.search(r'\n/\* [A-Z0-9]+-TESTS', src).start() + 1
head, tail = src[:cut], src[cut:]
head = head[:head.index('window.PKG')]
PK2 = json.loads(subprocess.check_output(['node', '-e', "global.window={};eval(require('fs').readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(window.PKG))"], input=src[:cut].encode()))
day = {'id': 'fx7', 'name': '', 'range': '7과 본문 오류 고치기 (Reading 연습 문제 2)', 'story': '28문장 · 틀린 부분을 모두 고쳐 쓰기 · 맞는 문장은 ○ · 틀린 문장만 3번 더',
       'passage': [['#', '7과 본문 · 오류 고치기 — 바른 본문은 다 풀고 나면 해설에 나와요', '']],
       'steps': [{'type': 'fixs', 'title': '7과 본문 오류 고치기', 'guide': '각 문장에서 어법이나 어휘의 쓰임이 틀린 부분을 모두 찾아 바르게 고쳐 쓰세요. 맞는 문장이면 ○를 누르세요.',
                  'items': [{'no': '%02d' % (i + 1), 's': s, 'a': None if a is None else variants(a), 'ex': ex} for i, (s, a, ex) in enumerate(Q)]}]}
days = [d for d in PK2['days'] if d['id'] != 'fx7']
k = [d['id'] for d in days].index('fx6') + 1
PK2['days'] = days[:k] + [day] + days[k:]
for i, d in enumerate(PK2['days']): d['name'] = 'DAY %d' % (i + 1)
if 'gen7.py' not in head: head = head.rstrip('\n') + '\n/* 12/1: 7과 본문 오류 고치기 DAY fx7 — fx6 바로 뒤 (gen/m1err/gen7.py) */\n'
write(PK2, path, head)
open(path, 'a', encoding='utf-8').write(tail)
print([(d['name'], d['id']) for d in PK2['days'][24:]])
