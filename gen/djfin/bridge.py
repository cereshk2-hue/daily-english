# 12/1 대진고2 징검다리 DAY 2개 (h2-ne-oh-L3 맨 끝, id jg1·jg2) — 실전 모의고사 1~5회로 가기 전 단계
#  jg1 바뀐 교과서 본문 익히기: 시험지에 실제로 쓴 유의어 치환 → 원래 낱말 찾기 → 반의어 끼어든 문장 찾기(힌트 → 힌트 없음) → 미니 어휘 적절성 → 네모
#  jg2 서술형 쪼개기: 가정법 If 생략 도치 / not A but B / 어법 고쳐 쓰기 / 본문 단어 변형 / 첫 글자 요약어 — 시험 정답과 같은 문장은 쓰지 않음
import sys, json, re, random, html
sys.path.insert(0, '/home/claude/srcrepo/gen/djfin'); sys.path.insert(0, '/home/claude/srcrepo/generators')
import build
from vdays import ENT, split, sub2, pos, info, mask, E
rnd = random.Random(1201)
used = []
for n in build.REP:
    for idx, t, src, log in build.REP[n]:
        for l in log:
            if l[0] not in used: used.append(l[0])
EX = [e for e in ENT if e['w'] in used]
SX = [e for e in ENT if e['as_']]
def U(s): return '<u>%s</u>' % E(s)
# ── jg1 ──
st1 = []
its = []
for e in EX:
    u, o, a = split(e)
    others = [x for x in EX if x is not e and pos(x) != pos(e)]; rnd.shuffle(others)
    wrong = list(dict.fromkeys(split(x)[0] for x in others if split(x)[0] != u))[:3]
    its.append({'q': '<span class="en">%s</span><br><small>시험지에 이렇게 바뀌어 나와요. 밑줄 친 말이 교과서 본문에서 원래 무슨 낱말이었을까요?</small>' % E(sub2(e, '\x00')).replace('\x00', U(o)),
                'opts': [u] + wrong, 'ex': '정답 ▶ %s\n%s = %s (어휘 프린트 유의어) → 뜻은 그대로예요\n본문: %s' % (u, o, e['w'], e['sent'])})
st1.append({'type': 'mc', 'title': '① 바뀐 낱말 → 원래 낱말 찾기', 'guide': '실전 모의고사 교과서 지문에 실제로 쓴 바꿔 쓰기예요. 바뀐 낱말을 보고 원래 본문 낱말을 떠올려요. 이게 되면 바뀐 지문도 원래 본문처럼 읽혀요.', 'items': its})
# 반의어 끼어든 문장 찾기 (앞 5개는 힌트, 뒤는 힌트 없음)
tfi = []
SS = SX[:]; rnd.shuffle(SS)
for i, e in enumerate(SS[:12]):
    u, o, a = split(e); ok = i % 3 != 1
    s = sub2(e, o if ok else a)
    if i < 5: s += '  (힌트: 원래 낱말 %s)' % u
    tfi.append([s, ok, ('⭕ %s = %s → 문맥에 맞아요' % (o, e['w'])) if ok else ('✘ %s는 %s의 반의어 → %s(으)로 써야 해요' % (a, e['w'], o)), None, '본문: ' + e['sent']])
st1.append({'type': 'tf', 'title': '② 반의어가 끼어든 문장 찾기 (힌트 → 힌트 없음)', 'guide': '문맥에 맞으면 T, 반의어가 끼어들어 뜻이 거꾸로 되면 F. 앞 문제는 원래 낱말 힌트가 있고, 뒤로 갈수록 힌트 없이 풀어요.', 'items': tfi})
# 미니 어휘 적절성: 다섯 문장 중 반의어 1
mi = []
for k in range(6):
    L = 3 if k % 2 == 0 else 4
    bad = [e for e in SX if e['L'] == L]; good = [e for e in EX if e['L'] == L and e['w'] != 'toxic']
    b = bad[(k // 2) % len(bad) * 3 % len(bad)]
    g = [x for x in good if x is not b and x['sent'] != b['sent']]; rnd.shuffle(g)
    pick = []
    for x in g:
        if x['sent'] not in [p['sent'] for p in pick]: pick.append(x)
        if len(pick) == 4: break
    pos_b = k % 5
    rows = []
    for x in pick: u, o, a = split(x); rows.append((sub2(x, '\x00').replace('\x00', '<u>%s</u>' % o) + ('  (원래: %s)' % u if k < 3 else ''), x, False))
    u, o, a = split(b); rows.insert(pos_b, (sub2(b, '\x00').replace('\x00', '<u>%s</u>' % a) + ('  (원래: %s)' % u if k < 3 else ''), b, True))
    opts = [r[0] for r in rows]; ans = pos_b
    exl = []
    for i, (s, x, isbad) in enumerate(rows):
        uu, oo, aa = split(x)
        exl.append(('★ %s ← 정답 · %s의 반의어 → %s(이)어야 해요' % (aa, x['w'], oo)) if isbad else ('· %s = %s ✔' % (oo, x['w'])))
    mi.append({'q': '다음 중 밑줄 친 낱말의 쓰임이 문맥상 적절하지 <u>않은</u> 문장은?' + (' <small>(괄호 = 원래 낱말 힌트)</small>' if k < 3 else ' <small>(이제 힌트 없이!)</small>'),
               'opts': opts[:ans] + opts[ans + 1:], 'correct': opts[ans], 'ex': '핵심 ▶ 유의어 넷 + 반의어 하나 = 대진고 어휘 문제 구조\n' + '\n'.join(exl)})
# mc는 첫 보기가 정답 → 정답을 맨 앞에(앱이 섞음)
for m in mi: m['opts'] = [m.pop('correct')] + m['opts']
st1.append({'type': 'mc', 'title': '③ 미니 어휘 문제 (유의어 넷 + 반의어 하나)', 'guide': '시험 1~3번 어휘 문제의 작은 버전이에요. 다섯 문장 중 반의어가 끼어든 문장 하나를 골라요.', 'items': mi})
pk = []
for e in SS[12:22]:
    u, o, a = split(e)
    pk.append({'s': sub2(e, '{%s|%s}' % (o, a)), 'ex': '%s ⭕ (= %s) / %s ✘ (반의어)' % (o, e['w'], a)})
st1.append({'type': 'pick', 'title': '④ 네모 어휘 마무리', 'guide': '바뀐 본문 속 네모예요. 문맥에 맞는 낱말을 골라요.', 'items': pk})
D1 = {'id': 'jg1', 'name': '', 'range': '징검다리 ① 바뀐 교과서 본문 익히기', 'story': '실전 모의고사 전에 — 시험지는 교과서 본문을 어휘 프린트 유의어로 바꿔 내요. 바뀐 낱말을 원래 낱말로 되돌려 읽고, 반의어 함정을 찾는 연습을 한 단계씩 해요.',
      'passage': [['#', '징검다리 ① 바뀐 교과서 본문 익히기', '']] + [['', '%d과 %s → %s' % (e['L'], split(e)[0], split(e)[1]), e['v']['mean']] for e in EX], 'steps': st1}
# ── jg2 ──
def mc(q, right, wrong, ex): return {'q': q, 'opts': [right] + wrong, 'ex': ex}
G1 = [
 mc('If she had purchased a laptop with a high repairability score, repairing it would have been easier.<br><small>If를 생략하면?</small>', 'Had she purchased a laptop with a high repairability score, repairing it would have been easier.',
    ['Had not she purchased a laptop with a high repairability score, repairing it would have been easier.', 'Has she purchased a laptop with a high repairability score, repairing it would have been easier.', 'If had she purchased a laptop with a high repairability score, repairing it would have been easier.'],
    '핵심 ▶ If 주어 had p.p. → Had 주어 p.p. (If는 지우고 had를 주어 앞으로)\n포인트 ▶ If와 Had를 같이 쓰면 ✘'),
 mc('If the council had used only the FPTP method, the charity concert would have been chosen.<br><small>If를 생략하면?</small>', 'Had the council used only the FPTP method, the charity concert would have been chosen.',
    ['Had the council use only the FPTP method, the charity concert would have been chosen.', 'Did the council use only the FPTP method, the charity concert would have been chosen.', 'Had used the council only the FPTP method, the charity concert would have been chosen.'],
    '핵심 ▶ Had + 주어 + p.p.(used) — p.p.는 주어 뒤에 그대로'),
 mc('If there were no volunteer experts, Repair Cafés could not teach people how to fix things.<br><small>If를 생략하면?</small>', 'Were there no volunteer experts, Repair Cafés could not teach people how to fix things.',
    ['Was there no volunteer experts, Repair Cafés could not teach people how to fix things.', 'There were no volunteer experts, Repair Cafés could not teach people how to fix things.', 'Were no there volunteer experts, Repair Cafés could not teach people how to fix things.'],
    '핵심 ▶ If there were ~ → Were there ~ (가정법 과거 be동사는 were)'),
 mc('If more countries were to follow France\'s lead, far less e-waste would be generated.<br><small>If를 생략하면?</small>', 'Were more countries to follow France\'s lead, far less e-waste would be generated.',
    ['Were more countries follow France\'s lead, far less e-waste would be generated.', 'More countries were to follow France\'s lead, far less e-waste would be generated.', 'Were to more countries follow France\'s lead, far less e-waste would be generated.'],
    '핵심 ▶ If 주어 were to V → Were 주어 to V (to는 주어 뒤에 남아요)'),
 mc('If it had not been for Ms. Akers\'s advice, the council would have used the familiar method.<br><small>If를 생략하면?</small>', 'Had it not been for Ms. Akers\'s advice, the council would have used the familiar method.',
    ['Had not it been for Ms. Akers\'s advice, the council would have used the familiar method.', 'Were it not been for Ms. Akers\'s advice, the council would have used the familiar method.', 'Had it not be for Ms. Akers\'s advice, the council would have used the familiar method.'],
    '핵심 ▶ If it had not been for ~(~이 없었다면) → Had it not been for ~ · not은 주어 뒤\n포인트 ▶ 현재: Were it not for / 과거: Had it not been for'),
 mc('If the index should succeed, other countries will follow France.<br><small>If를 생략하면?</small>', 'Should the index succeed, other countries will follow France.',
    ['Should the index succeeds, other countries will follow France.', 'Should the index to succeed, other countries will follow France.', 'The index should succeed, other countries will follow France.'],
    '핵심 ▶ If 주어 should V → Should 주어 V(동사원형)'),
]
S1 = [{'ko': '그 학생회가 FPTP 방식만 썼더라면, 자선 콘서트가 선택되었을 것이다.', 'en': 'Had the council used only the FPTP method, the charity concert would have been chosen.'},
      {'ko': '자원봉사 전문가들이 없다면, 수리 카페는 사람들에게 고치는 법을 가르칠 수 없을 것이다.', 'en': 'Were there no volunteer experts, Repair Cafés could not teach people how to fix things.'},
      {'ko': '더 많은 나라들이 프랑스의 선례를 따른다면, 훨씬 적은 전자 쓰레기가 생길 것이다.', 'en': "Were more countries to follow France's lead, far less e-waste would be generated."},
      {'ko': 'Akers 선생님의 조언이 없었더라면, 학생회는 익숙한 방식을 썼을 것이다.', 'en': "Had it not been for Ms. Akers's advice, the council would have used the familiar method."},
      {'ko': 'Liz가 지속 가능한 세상에 살고 있다면, 그녀는 부품을 직접 교체할 수 있을 것이다.', 'en': 'Were Liz living in a sustainable world, she could replace the parts herself.'}]
G2 = [
 mc('Repair Cafés help people ________.<br><small>not A but B — 형태가 맞는 것은?</small>', 'not by selling new devices but by teaching them how to fix things',
    ['not by selling new devices but teaching them how to fix things', 'not selling new devices but by teaching them how to fix things', 'not by sell new devices but by teaching them how to fix things'],
    '핵심 ▶ not A but B는 A·B 형태를 똑같이: by -ing / by -ing'),
 mc('Under the FPTP method, the charity concert won ________.<br><small>not A but B — 형태가 맞는 것은?</small>', 'not because it had majority support but because it got the most first-preference votes',
    ['not because it had majority support but because of it got the most first-preference votes', 'not because of it had majority support but because it got the most first-preference votes', 'not because it had majority support but it got the most first-preference votes'],
    '핵심 ▶ because + 주어 + 동사 / because of + 명사 — 짝을 맞춰요'),
 mc('The right-to-repair movement focuses ________.<br><small>not A but B — 형태가 맞는 것은?</small>', "not on punishing companies but on protecting consumers' rights",
    ["not on punishing companies but protecting consumers' rights", "not punishing companies but on protecting consumers' rights", "not on punish companies but on protecting consumers' rights"],
    '핵심 ▶ focus on + 동명사 → not on -ing but on -ing'),
 mc('The index was designed ________.<br><small>not A but B — 형태가 맞는 것은?</small>', 'not to punish manufacturers but to encourage them to make products easier to repair',
    ['not to punish manufacturers but encouraging them to make products easier to repair', 'not punishing manufacturers but to encourage them to make products easier to repair', 'not to punish manufacturers but to encourage them make products easier to repair'],
    '핵심 ▶ to-V / to-V 짝 · encourage + 목적어 + to-V'),
]
S2 = [{'ko': '수리 카페는 새 기기를 파는 것이 아니라 고치는 방법을 가르쳐 줌으로써 사람들을 돕는다.', 'en': 'Repair Cafés help people not by selling new devices but by teaching them how to fix things.'},
      {'ko': '그 지수는 제조사를 처벌하기 위해서가 아니라 제품을 더 고치기 쉽게 만들도록 장려하기 위해 고안되었다.', 'en': 'The index was designed not to punish manufacturers but to encourage them to make products easier to repair.'},
      {'ko': 'Akers 선생님은 학생회가 익숙한 방식을 쓰지 말고 다른 것을 시도하기를 원했다.', 'en': 'Ms. Akers wanted the council not to use the familiar method but to try something different.'},
      {'ko': '그 운동은 회사를 처벌하는 것이 아니라 소비자의 권리를 지키는 것에 초점을 맞춘다.', 'en': "The movement focuses not on punishing companies but on protecting consumers' rights."}]
FX = [
 ('Liz accidentally dropped her laptop, seriously damaged it.', 'Liz accidentally dropped her laptop, seriously damaging it.', '분사구문(그리고 심하게 손상시켰다) → damaging'),
 ('The amount of e-waste produced each year are increasing at an alarming rate.', 'The amount of e-waste produced each year is increasing at an alarming rate.', '주어 The amount(단수) → is'),
 ('It was such a success that the idea soon spreads to neighboring countries.', 'It was such a success that the idea soon spread to neighboring countries.', '과거 이야기(was) → spread(과거)'),
 ('Each of the 20 council members were given a voting slip.', 'Each of the 20 council members was given a voting slip.', 'Each of + 복수명사 → 단수 동사 was'),
 ('Ms. Akers encouraged them not using the familiar voting method.', 'Ms. Akers encouraged them not to use the familiar voting method.', 'encourage + 목적어 + (not) to-V'),
 ('The index lets consumers to see how easily the product can be repaired.', 'The index lets consumers see how easily the product can be repaired.', '사역동사 let + 목적어 + 동사원형'),
 ('Repair Cafés enable individuals maintain their devices.', 'Repair Cafés enable individuals to maintain their devices.', 'enable + 목적어 + to-V'),
 ('These cafés encourage people to share their knowledge about the repair and maintain of electronics.', 'These cafés encourage people to share their knowledge about the repair and maintenance of electronics.', 'the repair and ___ of → 명사 maintenance'),
 ('The FPTP method is uncomplicated and easily to understand.', 'The FPTP method is uncomplicated and easy to understand.', 'be동사의 보어 → 형용사 easy (uncomplicated와 병렬)'),
 ('Option A, which received the fewest votes, were eliminated.', 'Option A, which received the fewest votes, was eliminated.', '주어 Option A(단수) → was (관계절에 속지 않기)'),
]
VF = [  # 본문 단어 변형 (논술형 4 연습)
 ('The index helps consumers make ___ decisions.', 'inform', 'informed', 'informed decisions(정보에 근거한 결정) — 동사 → 과거분사 형용사'),
 ('The ___ of a device is one element the index takes into account.', 'disassemble', 'disassembly', 'the ___ of → 명사 disassembly(분해) — 본문 the ease of disassembly'),
 ('The movement is promoting ___ that protects consumers.', 'legislate', 'legislation', '동사 promote의 목적어 → 명사 legislation(법안)'),
 ('The Condorcet method sometimes fails in the ___ of a winner.', 'select', 'selection', 'the ___ of → 명사 selection'),
 ('Some products are ___ designed to be difficult to repair.', 'intention', 'intentionally', '동사 designed를 꾸밈 → 부사 intentionally'),
 ('The FPTP method is easy to understand, but its ___ is that a winner may lack majority support.', 'weak', 'weakness', '소유격 its 뒤 → 명사 weakness'),
 ('Experts made a ___ that e-waste will double by 2030.', 'predict', 'prediction', '관사 a 뒤 → 명사 prediction'),
 ('Liz is ___ about whether to repair her laptop.', 'hesitate', 'hesitant', 'be동사 보어 → 형용사 hesitant(망설이는) — 어휘 프린트 cf) hesitant'),
]
FL = [  # 첫 글자 요약어 (논술형 3 연습)
 ('The FPTP method picks the option with the most first-preference votes, so a winner may lack the support of the ___.', 'majority', '본문: It is possible to win a vote without the support of the majority.'),
 ('In the AV method, the option with the fewest votes is ___, and its votes are redistributed.', 'eliminated', '본문: option A was eliminated ~ votes were redistributed'),
 ('The Condorcet method ___ the voters\' preferences between every pair of options.', 'compares', '주어 단수 → compares · 본문: involves comparing ~'),
 ('E-waste contains ___ materials such as lead.', 'toxic', '본문: Due to toxic materials ~ such as lead'),
 ('France\'s index lets consumers see how ___ a product is before buying it.', 'repairable', 'repairability(수리 가능성) → 형용사 repairable'),
 ('Repair Cafés are staffed by ___ experts who teach people how to fix things.', 'volunteer', '본문: staffed by volunteer experts'),
 ('No voting system is ___; each one has pros and cons.', 'flawless', '본문: No voting system is flawless'),
]
st2 = [
 {'type': 'mc', 'title': '① 가정법 If 생략 — 맞는 문장 고르기', 'guide': '논술형 1 준비 1단계. If를 지우면 동사(Had / Were / Should)가 주어 앞으로 와요. 맞게 바꾼 문장을 골라요.', 'items': G1},
 {'type': 'scramble', 'title': '② 가정법 If 생략 — 문장 만들기', 'guide': '논술형 1 준비 2단계. 우리말에 맞게 If 없이 도치된 문장을 완성해요.', 'items': S1},
 {'type': 'mc', 'title': '③ not A but B — 형태 짝 맞추기', 'guide': '논술형 5 준비 1단계. A와 B는 같은 형태(by -ing / by -ing, to-V / to-V)여야 해요.', 'items': G2},
 {'type': 'scramble', 'title': '④ not A but B — 문장 만들기', 'guide': '논술형 5 준비 2단계. 우리말에 맞게 not A but B 문장을 완성해요.', 'items': S2},
 {'type': 'fixs', 'title': '⑤ 어법 고쳐 쓰기 (문장마다 오류 1개)', 'guide': '논술형 2 준비. 문장마다 틀린 곳이 딱 하나 있어요. 고쳐서 문장 전체를 다시 써요.', 'items': [{'no': '%02d' % (i + 1), 's': a, 'a': [b], 'ex': c} for i, (a, b, c) in enumerate(FX)]},
 {'type': 'verb', 'title': '⑥ 본문 단어 형태 바꾸기', 'guide': '논술형 4 준비. 괄호 속 낱말을 빈칸 자리에 맞는 형태(명사·형용사·부사·분사)로 바꿔 써요.', 'free': True, 'ph': '알맞은 형태',
  'items': [{'s': '%s  (%s)' % (s, b), 'v': mask(a), 'mask': mask(a), 'a': [a], 'ex': '정답 ▶ %s\n%s' % (a, x)} for s, b, a, x in VF]},
 {'type': 'verb', 'title': '⑦ 첫 글자 요약어', 'guide': '논술형 3 준비. 첫 글자와 네모칸 수(= 글자 수)를 보고 요약문 빈칸을 채워요.', 'free': True, 'ph': '한 단어',
  'items': [{'s': s, 'v': mask(a), 'mask': mask(a), 'a': [a], 'ex': '정답 ▶ %s\n%s' % (a, x)} for s, a, x in FL]},
]
D2 = {'id': 'jg2', 'name': '', 'range': '징검다리 ② 서술형 쪼개기', 'story': '실전 모의고사 논술형 5문항을 작은 단계로 쪼갰어요 — 가정법 If 생략 · not A but B · 어법 고쳐 쓰기 · 단어 형태 바꾸기 · 첫 글자 요약어. 시험과 같은 문장은 아니고, 같은 형태를 익혀요.',
      'passage': [['#', '징검다리 ② 서술형 쪼개기', ''], ['', '논술형 1', '가정법 If 생략 도치: Had 주어 p.p. / Were 주어 ~ / Were 주어 to V / Should 주어 V'], ['', '논술형 2', '어법 고쳐 쓰기: 분사구문 · 수 일치 · to-V/원형 · 품사'],
                  ['', '논술형 3', '첫 글자 요약어: 첫 글자 + 글자 수'], ['', '논술형 4', '본문 단어 변형: 동사 → 명사·형용사·부사'], ['', '논술형 5', 'not A but B: A·B 같은 형태']], 'steps': st2}
DAYS = [D1, D2]
# 검사
for e in EX: assert split(e)[0] != split(e)[1]
for it in S1 + S2: assert len(it['en'].split()) >= 8
for s, b, a, x in VF: assert '___' in s
if __name__ == '__main__':
    print('jg1 바꿔쓰기', len(EX), '반의어T/F', len(tfi), '미니', len(mi), '네모', len(pk))
    if 'show' in sys.argv:
        for m in mi:
            print(re.sub('<[^>]+>', '', m['q'])); [print('   ', re.sub('<[^>]+>', '', o)) for o in m['opts']]
        for t in tfi: print('TF', t[1], t[0][:120])
if 'emit' in sys.argv:
    import subprocess
    from gencommon import write
    path = '/home/claude/proj/data/h2-ne-oh-L3.js'
    PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % path]))
    ids = [d['id'] for d in DAYS]
    PK['days'] = [d for d in PK['days'] if d['id'] not in ids] + DAYS
    for i, d in enumerate(PK['days']): d['name'] = 'DAY %d' % (i + 1)
    src = open(path, encoding='utf-8').read(); head = src[:src.index('window.PKG')]
    tail = src[src.index('/* WRAPUP-TESTS'):]
    if '징검다리' not in head: head = head.rstrip('\n') + '\n/* 12/1: 실전 모의고사 전 징검다리 DAY jg1·jg2 맨 끝 (gen/djfin/bridge.py) */\n'
    for k in ('tests', 'examTitle', 'examSub'): PK.pop(k, None)
    write(PK, path, head)
    open(path, 'a', encoding='utf-8').write(tail)
    print('emit', [d['name'] + ' ' + d['range'] for d in PK['days'][-2:]])
