# 12/4 중산고2 2학기 2차(기말) 적중예상 1·2회 — 2학기 1차 정기시험(선생님 사진) 모양: 선택형 27(100점), 번호별 유형·배점 동일
# 범위: 2026 고2 9월 학평 19~24·26·27·29~42 + 미래엔(김성연) 4과 ❶~❽. 지문은 앱 원문 줄 그대로, 바꾼 곳만 S()(원문 조각 1회 assert)
# ★ 선생님: 잘하는 학생이 주제·제목·요지에서 "그 말이 본문에 그대로 안 나왔다"며 틀림 → 요지·주제·제목·함축 정답은 본문 표현을 바꿔 말한(paraphrase) 것,
#   오답에는 본문 단어를 그대로 쓴 '단어 일치 함정'을 넣고, 해설에 [본문 → 정답 바꿔 말하기]를 따로 보여 줌
import json, subprocess, re
def load(u):
    return {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.days))" % u]))}
MK, MR = load('h2-mock-2609-jungsan'), load('h2-mirae-kim-L4')
Q = {19: ('d1', 1, 14), 20: ('d1', 16, 20), 21: ('d2', 1, 9), 22: ('d2', 11, 18), 23: ('d3', 1, 8), 24: ('d3', 10, 16), 26: ('d4', 1, 8), 27: ('d4', 10, 22), 29: ('d5', 1, 7), 30: ('d5', 9, 15),
     31: ('d6', 1, 6), 32: ('d7', 1, 9), 33: ('d8', 1, 8), 34: ('d9', 1, 10), 35: ('d10', 1, 6), 36: ('d11', 1, 5), 37: ('d12', 1, 9), 38: ('d13', 1, 7), 39: ('d14', 1, 9), 40: ('d15', 1, 5), 41: ('d16', 1, 8)}
def ln(no, k):   # 9월 no번의 k번째 문장(1부터)
    d, a, b = Q[no]; assert a + k - 1 <= b; r = MK[d][a + k - 1]; assert r[0] != '#'; return r[1]
def mq(no, a=1, b=None):
    d, s, e = Q[no]; b = b or (e - s + 1); return ' '.join(ln(no, k) for k in range(a, b + 1))
def rl(did, k): r = MR[did][k]; assert r[0] != '#' and not re.match(r'^[❶-❿]$', r[1]) and not re.match(r'^\d\. What if', r[1]), r; return r[1]
def rq(did, a, b): return ' '.join(rl(did, k) for k in range(a, b + 1) if not re.match(r'^[❶-❿]$', MR[did][k][1]))
def S(text, *subs):
    for old, new in subs:
        assert text.count(old) == 1, (old, text.count(old)); text = text.replace(old, new)
    return text
C = '①②③④⑤'; CL = 'ⓐⓑⓒⓓⓔ'
N = lambda i, w: '%s <u>%s</u>' % (C[i], w)
M = lambda i, w: '%s <u>%s</u>' % (CL[i], w)
P = lambda *ps: ''.join('<p>%s</p>' % p for p in ps)
BL = '_' * 18   # 12/5 CSS에 기대지 않는 글자 밑줄(보관함·뷰어 어디서나 보이게)
def X(core, notes, point): return (core, notes, point)
def nums(parts):   # [문장, 문장, …] 앞에 ①~⑤ 붙일 위치는 (i, text) 튜플
    return P(' '.join(('%s %s' % (C[p[0]], p[1])) if isinstance(p, tuple) else p for p in parts))
def insbody(sent, parts): return '<div class="given">%s</div>' % sent + P(' '.join(('( %s )' % x) if x in C else x for x in parts))
def ordbody(given, ch): return '<div class="given">%s</div><div class="ord">%s</div>' % (given, ''.join('<p>(%s) %s</p>' % (k, v) for k, v in ch))
def sumbody(passage, summ): return P(passage) + '<p style="text-align:center">⬇</p><div class="given">%s</div>' % summ
AB = lambda pairs: ['%s ····· %s' % p for p in pairs]
PTS = [3.3, 3.4, 3.5, 3.4, 3.6, 3.4, 3.2, 3.7, 3.8, 4.2, 3.7, 3.9, 3.4, 4.1, 3.8, 3.7, 3.8, 3.7, 3.8, 3.6, 3.7, 3.7, 3.8, 3.7, 3.8, 4.0, 4.3]
STEM = {1: 'Ashwood Dunes Reforestation Event에 관한 다음 안내문의 내용과 일치하지 <u>않는</u> 것은?', 2: 'Frederick Law Olmsted에 관한 다음 글의 내용과 일치하는 것은?',
        3: '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', 4: '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?',
        5: '윗글의 내용으로 보아, 빈칸에 들어갈 말로 가장 적절한 것은?', 6: '윗글의 내용과 일치하지 <u>않는</u> 것은?', 7: '밑줄 친 ⓐ~ⓔ의 문맥상 의미가 올바르지 <u>않은</u> 것은?',
        8: '다음 글의 요지로 가장 적절한 것은?', 9: '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', 10: '밑줄 친 부분이 다음 글에서 의미하는 바로 가장 적절한 것은?',
        11: '밑줄 친 부분이 다음 글에서 의미하는 바로 가장 적절한 것은?', 12: '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', 13: '밑줄 친 ⓐ~ⓔ의 문맥상 의미로 적절하지 <u>않은</u> 것은?',
        14: '', 15: '', 16: '', 17: '', 18: '', 19: '', 20: '윗글의 밑줄 친 ⓐ~ⓔ 중, 어법상 <u>틀린</u> 것은?', 21: '윗글의 제목으로 가장 적절한 것은?', 22: '', 23: '', 24: '', 25: '', 26: '', 27: ''}
GRP = {5: '[5~6] 다음 글을 읽고 물음에 답하시오.', 14: '[14~16] 다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것을 고르시오.',
       17: '[17~19] 다음 글의 주제로 가장 적절한 것을 고르시오.', 20: '[20~21] 다음 글을 읽고 물음에 답하시오.', 22: '[22~23] 다음 글의 제목으로 가장 적절한 것을 고르시오.',
       24: '[24~27] 다음 글의 빈칸에 들어갈 말로 가장 적절한 것을 고르시오.'}
END = {5: 6, 14: 16, 17: 19, 20: 21, 22: 23, 24: 27}
def mk(n, src, body, opts, ans, ex, en=True, pos=None):
    """pos가 있으면 opts[0](=정답)과 해설 notes[0]을 pos 자리로 옮김"""
    core, notes, point = ex
    if pos is not None:
        o, nt = list(opts[1:]), list(notes[1:]); o.insert(pos, opts[0]); nt.insert(pos, notes[0]); opts, notes, ans = o, nt, pos
    d = dict(n=n, src=src, body=body, opts=opts, ans=ans, en=en, ex=(core, notes, point), stem=STEM[n])
    if n in GRP: d['grp'] = GRP[n]
    return d
ORD4 = lambda lst: lst
EX, WR = {}, {1: [], 2: []}
# ═════════════════ 1회 ═════════════════
A = []
A.append(mk(1, '9월 27번', '<div class="given">' + ''.join('<p class="dl">%s</p>' % ln(27, k) for k in range(1, 14)) + '</div>', [
 '나무를 10그루 이상 심으면 재사용 물병을 받는다.', '참가자들은 토종 나무 묘목을 심는다.', '특별한 기술이 없어도 참여할 수 있다.', '참가비는 무료이다.', '행사 당일 현장 등록도 가능하다.'], 0,
 X("Plant 5 trees: Receive a reusable water bottle / Plant 10 or more trees: Receive a T-shirt", ["✘ 10그루 이상 = 티셔츠(물병은 5그루)", "✔ native tree seedlings", "✔ No special skills required", "✔ Participation Fee: Free", "✔ on-site sign-ups will be available"], "숫자와 보상 짝 바꿔치기"), en=False, pos=0))
A.append(mk(2, '9월 26번', P(mq(26)), [
 'He worked as a clerk, a sailor, and a farmer instead of attending college.', 'He studied at Yale College after recovering from sumac poisoning.', 'He designed Central Park alone without any partner.',
 'He served as a soldier on the battlefield during the Civil War.', 'His home was named a National Historic Site while he was still alive.'], 0,
 X("Instead of attending a college, he gained experience working as a clerk, a sailor, and a farmer.", ["✔", "✘ could not enter (시력 손상)", "✘ worked with Calvert Vaux", "✘ General Secretary of the Sanitary Commission", "✘ 1979 지정 · 1903 사망"], "with 누구 · 연도 순서"), pos=4))
A.append(mk(3, '9월 30번', P(S(mq(30), ('feel licensed', 'feel ' + N(0, 'licensed')), ('were harmful to', 'were ' + N(1, 'harmful') + ' to'), ('actions to compensate for', 'actions to ' + N(2, 'increase') + ' for'),
 ('as quickly and easily', 'as ' + N(3, 'quickly') + ' and easily'), ('are more likely to sign', 'are ' + N(4, 'more') + ' likely to sign'))), ['①', '②', '③', '④', '⑤'], 2,
 X("eco-guilt를 느낀 사람은 친환경 행동으로 죄책감을 '보상하고(compensate)' 균형을 회복하려 함", ["✔ 허락받은 듯 느끼다", "✔ 해로운", "✘ increase → compensate(만회하다)", "✔ 빨리 벗어나려 함", "✔ 증거를 본 뒤 더 서명"], "restore balance와 어울리는 말")))
A.append(mk(4, '9월 35번', nums([ln(35, 1), (0, ln(35, 2)), (1, ln(35, 3)), (2, ln(35, 4)), (3, 'Many people now prefer online games that let them create realistic digital characters of themselves.'), (4, ln(35, 5)), ln(35, 6)]),
 ['①', '②', '③', '④', '⑤'], 3,
 X("흐름 = 디지털 트윈(실물의 실시간 복제본)이 더 정밀해짐. ④ 온라인 게임 캐릭터 = 무관", ["✔ 새롭지 않음", "✔ However 실시간 데이터", "✔ 센서로 계속 업데이트", "✘ 게임 캐릭터 이야기", "✔ 실시간 정확한 복사본"], "같은 단어(digital)라도 주제가 다르면 무관")))
moon = P(rq('d2', 2, 13), rq('d2', 15, 22))
A.append(mk(5, '미래엔 4과 ❺❻', moon + '<div class="given">The Moon is far more than a changing shape in the night sky; without it, the Earth ' + BL + '.</div>', [
 'would have much shorter days and dangerously unstable seasons', 'would keep its 24-hour day but lose its ocean tides', 'would spin more slowly and stay tilted at 23.5 degrees',
 'would receive equal energy in both hemispheres all year', 'would become warmer in winter and cooler in summer'], 0,
 X("[바꿔 말하기] 하루 5시간마다 해가 뜸 → much shorter days / 기울기 0~85도, 여름 더 덥고 겨울 더 추움, 살 수 없게 됨 → dangerously unstable seasons", ["✔", "✘ 24시간이 아니게 됨", "✘ 자전이 느려지지 않음 · 기울기 고정 ✘", "✘ 한쪽 반구가 훨씬 많이 받음", "✘ 여름 더 덥고 겨울 더 추움"], "요약 빈칸 정답도 본문 말을 '묶어서 바꿔 말함'"), pos=1))
A.append(mk(6, '미래엔 4과 ❺❻', '', [
 '바다와 지구 사이의 마찰은 지구의 자전 속도를 높인다.', '줄리엣은 달이 모양을 바꾸듯 사랑이 변할까 봐 달에 맹세하지 말라고 했다.', '달의 중력은 지구의 바다를 오르내리게 한다.',
 '지구가 처음 생겼을 때 하루는 5시간이었다는 주장이 있다.', '달이 없으면 지구의 기울기가 0도에서 85도 사이로 크게 변할 수 있다.'], 0,
 X("This friction leads to a decrease in the rotation rate of the planet.", ["✘ 높인다 ✘ → 낮춘다(decrease)", "✔", "✔ rise and fall", "✔ According to some scientists", "✔ between 0 and 85 degrees"], "증가 ↔ 감소 바꿔치기"), en=False, pos=4))
b19 = S(P(mq(19)), ('with long faces', M(0, 'with long faces')), ('sank into a chair', M(1, 'sank into a chair')), ('would make it', 'would ' + M(2, 'make it')),
        ('holding back my tears', M(3, 'holding back my tears')), ('play a joke on you', M(4, 'play a joke on') + ' you'))
A.append(mk(7, '9월 19번', b19, ['ⓐ: 시무룩한 얼굴로', 'ⓑ: 의자에 털썩 주저앉았다', 'ⓒ: 포기하다', 'ⓓ: 눈물을 참고 있었다', 'ⓔ: ~에게 장난을 치다'], 2,
 X("make it = 해내다(합격하다). 뒤의 We made it!(우리가 해냈어!)과 같은 뜻", ["✔", "✔", "✘ 포기하다 → 해내다", "✔", "✔"], "make it 성공하다 / play a joke on 놀리다"), en=False))
A.append(mk(8, '9월 20번', P(mq(20)), [
 'How useful feedback is depends on the reader\'s judgment, not on how close you are to them.', 'Show your story to your nearest and dearest before anyone else.', 'Any fellow writer will give you valuable feedback on your story.',
 'Joining a writers\' circle is the only way to improve your writing.', 'Feedback from people close to you is always useless.'], 0,
 X("[바꿔 말하기] choose readers for their critical insight, not their closeness to you → 피드백의 가치는 '독자의 판단력'이 정하지 '친밀함'이 아님 (critical insight → judgment, closeness → how close you are)",
   ["✔ 본문 단어(critical insight)가 없어도 같은 뜻", "✘ 함정: nearest and dearest 그대로 — 본문은 '괜찮지만 큰 도움은 아님'", "✘ 함정: Fellow writers 그대로 — don't imagine that any writer will do", "✘ 함정: writers' circle 그대로 — 예시일 뿐, only ✘", "✘ always ✘ — in most cases · that's fine"],
   "요지 = 필자가 '해야 한다(should, choose)'고 한 문장의 뜻. 단어가 겹치는 선지부터 의심"), pos=0))
A.append(mk(9, '9월 37번', ordbody(mq(37, 1, 2), [('A', mq(37, 6, 7)), ('B', ln(37, 3)), ('C', mq(37, 8, 9)), ('D', mq(37, 4, 5))]),
 ['(A) - (C) - (B) - (D)', '(B) - (A) - (D) - (C)', '(B) - (D) - (A) - (C)', '(C) - (A) - (D) - (B)', '(D) - (B) - (A) - (C)'], 2,
 X("They(children) → (B) 문화별 소통 방식(직접 ↔ 간접) → (D) 직접 표현의 단어 예 / By contrast 간접 → (A) 영어 대문자 I = 개인주의 → (C) 일본어엔 I에 해당하는 말이 없음", ["✘", "✘", "✔ (B)-(D)-(A)-(C)", "✘", "✘"], "the English I → There is no Japanese equivalent for the English I")))
A.append(mk(10, '9월 21번', P(S(mq(21), ('is more like an evergreen tree', '<u>is more like an evergreen tree</u>'))), [
 'keeps a basic structure but grows in unexpected directions as needs change', 'follows a fixed agenda from start to finish', 'lasts much longer than meetings in other cultures',
 'requires all members to stay in the room until it ends', 'focuses on a single priority decided the week before'], 0,
 X("[바꿔 말하기] agenda = trunk(줄기), discussion may branch off, other branches may sprout → 기본 틀은 있지만 예측 못 한 방향으로 뻗어 나감", ["✔", "✘ not in a linear manner", "✘ 함정: evergreen(늘 푸른) → '오래 간다'로 착각", "✘ 전화로 들락날락함", "✘ 지난주 우선순위가 지금은 아닐 수 있음"], "비유(tree)를 본문의 trunk·branch로 풀기"), pos=4))
A.append(mk(11, '9월 22번', P(S(mq(22), ('Eat your sandwich. Taste it. Let it go down. Then text.', '<u>Eat your sandwich. Taste it. Let it go down. Then text.</u>'))), [
 'Give each activity your full attention instead of mixing eating and messaging.', 'Avoid eating sandwiches when you are busy.', 'Reply to texts quickly so that you can enjoy your meal later.',
 'Write shorter texts to avoid misunderstandings.', 'Learn to eat and text skillfully at the same time.'], 0,
 X("[바꿔 말하기] 먹고(Taste) → 삼키고 → 그다음 문자 = 한 번에 한 가지에 집중", ["✔", "✘ 함정: sandwich 그대로 — 샌드위치를 먹지 말라는 게 아님", "✘ 순서 반대(먹고 나서 문자)", "✘ 함정: shorthand text — 결과일 뿐", "✘ 함정: skilled at doing both — 필자는 반대"], "명령문 4개의 순서 = 하나씩"), pos=1))
A.append(mk(12, '9월 38번', insbody(ln(38, 4), [ln(38, 1), '①', ln(38, 2), '②', ln(38, 3), '③', ln(38, 5), '④', ln(38, 6), '⑤', ln(38, 7)]), ['①', '②', '③', '④', '⑤'], 2,
 X("So = 앞 문장(밀도가 높을수록 기분·행동이 강해짐)의 예, But if they are dreading = 반대 경우", ["✘", "✘ 아직 '중립적·강화' 이야기 전", "✔ 강화 → 기대하던 공연이면 더 즐거움 → But 두려운 일이면 더 나쁨", "✘", "✘"], "So(예) ↔ But(반대 예) 짝")))
A.append(mk(13, '9월 31번', P(S(mq(31), ('is becoming unclear', M(0, 'is becoming unclear')), ('loosen from one another', M(1, 'loosen from one another')), ('always in flux', 'always ' + M(2, 'in flux')),
 ('to settle permanently anywhere', 'to ' + M(3, 'settle permanently') + ' anywhere'), ('quantum people', M(4, 'quantum people')))), [
 'ⓐ: is getting harder to define clearly', 'ⓑ: become less tightly connected to each other', 'ⓒ: constantly changing', 'ⓓ: move frequently from place to place', 'ⓔ: people whose location keeps shifting'], 3,
 X("settle permanently = 한곳에 영원히 정착하다 (move frequently는 반대)", ["✔", "✔", "✔", "✘ 정착 ↔ 자주 이동", "✔"], "settle = 자리 잡다")))
A.append(mk(14, '9월 40번', sumbody(mq(40), 'Recalling one\'s own good deeds tends to ___(A)___ future generosity, but this effect is ___(B)___ when people care about how their kindness looks to others.'),
 AB([('encourage', 'weakened'), ('discourage', 'strengthened'), ('encourage', 'doubled'), ('limit', 'weakened'), ('delay', 'maintained')]), 0,
 X("[바꿔 말하기] 좋은 일 목록 → 거의 두 배 기부 = (A) encourage / 남의 반응까지 쓴 사람은 significantly less = (B) weakened", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "appearances(겉모습) = how their kindness looks to others"), pos=0))
giant = P(rq('d1', 13, 16), rq('d1', 18, 22))
A.append(mk(15, '미래엔 4과 ❸❹', sumbody(rq('d1', 13, 16) + ' ' + rq('d1', 18, 22), 'If a human grew ten times taller, his weight and body heat would grow much ___(A)___ than the area of his feet and skin, making it ___(B)___ for him to survive.'),
 AB([('faster', 'impossible'), ('slower', 'difficult'), ('faster', 'easier'), ('more evenly', 'possible'), ('slower', 'impossible')]), 0,
 X("무게·열 = 부피에 비례(1,000배) vs 발·피부 = 면적(100배) → (A) faster, we would not be able to survive → (B) impossible", ["✔", "✘", "✘ (B)", "✘", "✘ (A)"], "1,000배 vs 100배"), pos=3))
A.append(mk(16, '9월 39번', sumbody(mq(39), 'Organizational exclusion, though often ___(A)___ by psychologists, can lower employees\' contribution and performance, so steps to ___(B)___ it are needed.'),
 AB([('overlooked', 'prevent'), ('studied', 'encourage'), ('overlooked', 'increase'), ('emphasized', 'prevent'), ('celebrated', 'ignore')]), 0,
 X("[바꿔 말하기] ignored by the organization psychologists → (A) overlooked / precautions need to be taken → (B) prevent", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "ignore = overlook, precaution = prevent"), pos=1))
A.append(mk(17, '9월 23번', P(mq(23)), [
 'how music keeps listeners engaged by building and resolving suspense', 'the comfortable rhythm of music as a source of satisfaction', 'the ambiguity of rhythm in the measureless prelude',
 'why unexpected chords should be avoided in composition', 'the history of the prelude as a musical form'], 0,
 X("[바꿔 말하기] process that creates tension → released → new tensions → building and resolving suspense / satisfaction and pleasure → keeps listeners engaged",
   ["✔ tension·release라는 단어가 없어도 같은 뜻", "✘ 함정: 첫 문장 그대로 — however로 뒤집힘", "✘ 함정: measureless prelude 그대로 — 예시 하나", "✘ 정반대(unexpected chords가 drama를 만듦)", "✘"], "however 뒤가 주제. 첫 문장·예시 단어에 끌리지 말기"), pos=4))
A.append(mk(18, '9월 29번', P(mq(29)), [
 "capitalism's dependence on continually finding new sources of low-cost resources and labor", 'the reasons why cash is used everywhere in a capitalist system', 'populist protests in the United States and the United Kingdom',
 'the effect of climate change on crop production', "ways to freeze workers' wages to prevent economic crises"], 0,
 X("[바꿔 말하기] islands of cash within oceans of cheap natures + Frontiers ~ new cheap things can be seized → 값싼 자원·노동을 계속 새로 찾아야 유지됨",
   ["✔ cheap natures → low-cost resources, frontiers → new sources", "✘ 함정: cash is everywhere — 본문은 'not ~ but'으로 부정", "✘ 함정: 예시 그대로", "✘ 함정: 원인 예시 하나", "✘ 함정: wages can be frozen — 결국 위기"], "not A but B / so important because ~ 가 주제"), pos=0))
A.append(mk(19, '9월 36번', P(mq(36)), [
 'animals\' capacity to pick places that will benefit them later rather than now', 'the reasons red spruce trees offer less food than white spruce trees', 'how songbirds build their nests in spruce forests',
 'the competition among birds for limited food in summer', 'survival to reproductive age as a measure of biological success'], 0,
 X("[바꿔 말하기] anticipate how a setting will serve their future needs / suit its future parenting needs better than its present ones → 지금보다 '나중에' 도움 될 곳을 고름",
   ["✔", "✘ 함정: red/white spruce 그대로 — 예시의 세부", "✘ 둥지 짓는 법 ✘", "✘ 경쟁 ✘", "✘ 함정: 첫 문장의 정의 그대로 — 주제 아님"], "예시(For example) 앞뒤의 일반 진술이 주제"), pos=2))
oxy = S(P(rq('d3', 2, 9), rq('d3', 11, 20)), ('making up 21 percent', M(0, 'making up') + ' 21 percent'), ('Undoubtedly, it is', M(1, 'Undoubtedly') + ', it is'), ('openings called spiracles', 'openings ' + M(2, 'called') + ' spiracles'),
         ('not as efficient as lungs', 'not as efficient ' + M(3, 'than') + ' lungs'), ('Considering that oxygen', M(4, 'Considering') + ' that oxygen'))
A.append(mk(20, '미래엔 4과 ❼❽', oxy, ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 3,
 X("as + 원급 + as → not as efficient as lungs", ["✔ 분사구문(making up)", "✔ 문장 전체 수식 부사", "✔ openings (which are) called", "✘ than → as", "✔ Considering that ~ = ~을 고려하면"], "as ~ as / 비교급 ~ than 짝")))
A.append(mk(21, '미래엔 4과 ❼❽', '', [
 'What a Richer Supply of Oxygen Might Mean for Bugs and Athletes', 'Oxygen: A Vital Gas Making Up 21 Percent of the Air', 'How Insects Breathe Without Lungs',
 'Dragonflies as Large as Eagles Are Already Among Us', 'Why Athletes Need Less Oxygen Than Insects'], 0,
 X("[바꿔 말하기] oxygen concentration were to double → richer supply of oxygen / insects could grow, athletes would set new records → Bugs and Athletes",
   ["✔ 단어(double, concentration)가 그대로 없어도 핵심 두 결과를 다 담음", "✘ 함정: 도입부 문장 그대로", "✘ 함정: spiracles 설명 — 세부", "✘ may become — 상상일 뿐, 이미 ✘", "✘"], "제목 = 글 전체(곤충 + 사람)를 덮는 것"), pos=4))
A.append(mk(22, '9월 24번', P(mq(24)), [
 'Training Young Minds to See Through Designed Distraction', 'How to Evaluate the Credibility of News Sources', 'Infinite Scrolling: The Best Design for Popular Apps',
 'Why Students Should Stop Using Their Phones', 'Algorithms: The Future of Classroom Teaching'], 0,
 X("[바꿔 말하기] attention literacy / recognize how ~ deliberately designed to distract → See Through Designed Distraction / students → Young Minds",
   ["✔", "✘ 함정: evaluate the credibility of sources 그대로 — '전통적으로' 하던 것", "✘ 함정: infinite scrolling 그대로 — 분석 대상", "✘ 폰을 끊으라는 게 아니라 비판적 사용자", "✘"], "traditionally(옛것) ↔ now(새것) → 새것이 주제"), pos=0))
A.append(mk(23, '9월 33번', P(mq(33)), [
 'Sorrow as a Path to Renewal and Action', 'An Act of Devotion Rooted in Love', 'Why We Should Avoid Sadness After a Loss', 'Personal Loss Versus Collective Loss', 'The Life of Psychotherapist Fran Weller'], 0,
 X("[바꿔 말하기] grief → Sorrow / repair life energy, self-transformation → Renewal / motivated to act → Action",
   ["✔ grief라는 단어가 없어도 같은 뜻", "✘ 함정: 인용구 그대로 — 일부", "✘ 정반대", "✘ 함정: personal·collective 그대로 — 범위만 말함", "✘"], "인용·예시보다 마지막 결론(sad and motivated)"), pos=1))
A.append(mk(24, '9월 34번', P(S(mq(34), ('the changes that accumulate over time but are not apparent day to day', BL))), [
 'slowly building effects that are hard to notice in daily life', 'the immediate convenience the technology offers', 'the cost of buying new devices', 'the obvious benefits for the cooks in the family', 'the special occasions that families enjoy'], 0,
 X("[바꿔 말하기] 전자레인지 → 당장의 편리함(obvious) 뒤로 '가족 저녁 식사가 사라짐'(long-term) → 서서히 쌓여 매일은 안 보이는 변화", ["✔", "✘ obvious 쪽", "✘", "✘ obvious 쪽", "✘"], "obvious ↔ subtle 대조"), pos=4))
A.append(mk(25, '9월 41번', P(S(mq(41), ('maintain critical engagement with the technologies we use', BL))), [
 'stay actively critical of the technologies we rely on', 'accept algorithmic recommendations as objective', 'design better algorithms for businesses', 'avoid all digital environments completely', 'follow the nudges that encourage healthier habits'], 0,
 X("[바꿔 말하기] seeking diverse perspectives, challenging recommendations, healthy skepticism → 기술을 비판적으로 대함", ["✔", "✘ seemingly objective — 의심하라", "✘", "✘ 완전히 피하라 ✘", "✘ 일부 이로운 경우"], "빈칸 뒤 It means / It involves가 풀어 줌"), pos=0))
A.append(mk(26, '미래엔 4과 ❶', P(S(rq('d1', 1, 5), ('creativity and imagination, anyone', BL + ', anyone'))), [
 'creativity and imagination', 'expensive laboratory equipment', 'years of physical experiments', 'accurate measurements of mass', 'data on air resistance'], 0,
 X("Galileo = 생각만으로(With only his thoughts) 증명 → 상상력", ["✔", "✘", "✘ thought experiment = imaginary", "✘", "✘"], "thought experiment = 상상 실험"), pos=3))
A.append(mk(27, '9월 32번', P(S(mq(32), ('a shared social understanding', BL))), [
 'a common sense of how their social world works', 'private bathrooms and larger rooms', 'enough space to store their clothes', 'the freedom to choose their own roommates', 'a clear prediction of their grades'], 0,
 X("[바꿔 말하기] meanings that are shared with other people / stable group → 주변 사람과 공유하는 사회적 이해", ["✔", "✘ 함정: 호텔의 장점 그대로", "✘ 라운지 문제(closet)", "✘", "✘"], "The uncertainty itself is the problem"), pos=1))
EX[1] = A
# ═════════════════ 2회 ═════════════════
B = []
B.append(mk(1, '9월 27번', '<div class="given">' + ''.join('<p class="dl">%s</p>' % ln(27, k) for k in range(1, 14)) + '</div>', [
 '온라인으로만 등록할 수 있다.', '매년 열리는 행사이다.', '오전 8시부터 11시까지 진행된다.', '모든 참가자는 기념 배지를 받는다.', '모자와 장갑을 가져와야 한다.'], 0,
 X("Online registration is encouraged, but on-site sign-ups will be available", ["✘ 현장 등록도 가능", "✔ annual", "✔ 8 a.m.-11 a.m.", "✔ commemorative badge", "✔ Bring a hat and gloves"], "encouraged(권장) ≠ only(만)"), en=False, pos=3))
B.append(mk(2, '9월 26번', P(mq(26)), [
 'A severe poisoning damaged his eyesight before he could enter college.', 'He was born in 1858.', 'His father disliked traveling to the countryside.',
 'He won the Central Park competition with the "Brookline Plan."', 'His sons stopped following his design philosophy after his death.'], 0,
 X("a severe sumac poisoning that damaged his eyesight", ["✔", "✘ 1822 (1858 = 공모전)", "✘ loved scenery", "✘ Greensward Plan", "✘ continued"], "연도·이름 바꿔치기"), pos=2))
B.append(mk(3, '9월 37번', P(S(mq(37), ('a manifestation of culture', 'a ' + N(0, 'manifestation') + ' of culture'), ('as competent communicators', 'as ' + N(1, 'competent') + ' communicators'), ('direct and explicit', 'direct and ' + N(2, 'explicit')),
 ('even ambiguous use', 'even ' + N(3, 'precise') + ' use'), ('no Japanese equivalent', 'no Japanese ' + N(4, 'equivalent')))), ['①', '②', '③', '④', '⑤'], 3,
 X("집단주의 = 상호 의존·조화 → implicit and even '모호한(ambiguous)' 표현(maybe, perhaps)", ["✔ 표현", "✔ 유능한", "✔ 명시적", "✘ precise → ambiguous", "✔ 같은 말"], "implicit과 같은 방향의 말")))
B.append(mk(4, '9월 39번', nums([mq(39, 1, 2), (0, ln(39, 3)), (1, 'Many companies now offer flexible working hours to attract talented young employees.'), (2, ln(39, 4)), (3, ln(39, 5)), (4, ln(39, 6)), mq(39, 7, 9)]),
 ['①', '②', '③', '④', '⑤'], 1,
 X("흐름 = 조직 내 배제에 대한 반응과 결과. ② 유연 근무로 인재 유치 = 무관", ["✔ 위협받은 욕구를 강화", "✘ 유연 근무 이야기", "✔ 긍정적 사회 행동", "✔ 배제 가능성 감소", "✔ However 적응 못 하면 배제 ↑"], "같은 배경(회사)이라도 주제(배제)가 다르면 무관")))
B.append(mk(5, '미래엔 4과 ❷~❹', P(rq('d1', 8, 11), rq('d1', 13, 16), rq('d1', 18, 22)) + '<div class="given">Because of the scale effect, a giant human would ' + BL + '.</div>', [
 'struggle both to support his own body and to cool himself down', 'release heat ten times faster than a normal person', 'need feet a thousand times larger just to stand',
 'grow no taller than the tallest man in recorded history', 'become much stronger as his body grows in volume'], 0,
 X("[바꿔 말하기] 발이 무게를 못 견딤 → support his own body / 열이 충분히 빠져나가지 못함 → cool himself down", ["✔", "✘ 열이 충분히 빠지지 않음", "✘ 숫자 함정(1,000)", "✘ 함정: 272 cm 그대로", "✘"], "두 문제(❸ 무게 · ❹ 열)를 다 담은 것"), pos=0))
B.append(mk(6, '미래엔 4과 ❷~❹', '', [
 '키가 10배가 되면 발 면적은 1,000배가 된다.', '기록상 가장 키가 큰 사람은 272cm였다.', '물체의 길이가 두 배가 되면 부피는 여덟 배가 된다.', '열은 피부 표면을 통해 계속 방출된다.', '키가 10배가 되면 피부 면적은 100배만 늘어난다.'], 0,
 X("the area of the feet ~ would only increase by a factor of 100", ["✘ 1,000배 = 무게 / 발 면적은 100배", "✔", "✔ 2x2x2", "✔", "✔ only increase a hundred times"], "부피(×1,000) ↔ 면적(×100)"), en=False, pos=4))
b19b = S(P(mq(19)), ('breathing heavily', M(0, 'breathing heavily')), ('shook her head', M(1, 'shook her head')), ('been flawless', 'been ' + M(2, 'flawless')),
         ('spread across', M(3, 'spread across')), ('was racing', 'was ' + M(4, 'racing')))
B.append(mk(7, '9월 19번', b19b, ['ⓐ: 숨을 헐떡이며', 'ⓑ: 고개를 저었다', 'ⓒ: 흠잡을 데 없는', 'ⓓ: 사라졌다', 'ⓔ: 마구 뛰고 있었다'], 3,
 X("a big smile spread across Immy's face = 얼굴에 큰 미소가 번졌다", ["✔", "✔", "✔", "✘ 사라졌다 → 번졌다", "✔"], "spread = 퍼지다·번지다"), en=False))
B.append(mk(8, '9월 34번', P(mq(34)), [
 'New technologies can quietly reshape our lives in ways their obvious benefits keep us from noticing.', 'The microwave oven revolutionized food preparation and freed cooks in the family.',
 'Families should sit down together to eat dinner every evening.', 'Meals that take a long time to prepare have become a luxury of the past.', 'We should not use a new technology until we know all of its effects.'], 0,
 X("[바꿔 말하기] we miss the changes that accumulate over time / short-term obvious implications made it easy to overlook the long-term → 눈에 띄는 이점 때문에 조용한 변화를 놓침",
   ["✔ 전자레인지라는 단어가 없어도 요지", "✘ 함정: revolutionized·liberating 그대로 — 예시의 obvious 쪽", "✘ 필자의 주장 ✘", "✘ 함정: 본문 문장 그대로 — 결과 세부", "✘ 지나친 일반화"], "예시(Take, for example)는 요지가 아님 → 첫 문장 일반 진술"), pos=1))
B.append(mk(9, '9월 36번', ordbody(ln(36, 1), [('A', ln(36, 4)), ('B', ln(36, 3)), ('C', ln(36, 5)), ('D', ln(36, 2))]),
 ['(B) - (A) - (D) - (C)', '(B) - (D) - (A) - (C)', '(D) - (A) - (B) - (C)', '(D) - (B) - (C) - (A)', '(D) - (B) - (A) - (C)'], 4,
 X("장소 고르는 능력 → (D) 미래 필요까지 예상 → (B) For example 휘파람새, 초여름엔 먹이 적은 red spruce → (A) Later, though 새끼 키울 땐 red spruce가 유리 → (C) Somehow 미래에 맞는 곳에 정착", ["✘", "✘", "✘", "✘", "✔ (D)-(B)-(A)-(C)"], "early in the summer → Later")))
B.append(mk(10, '9월 41번', P(S(mq(41), ('go against the predicted grain', '<u>go against the predicted grain</u>'))), [
 'differ from what the systems expect us to choose', 'follow the paths that algorithms recommend', 'avoid using technology in daily life', 'trust the objective outputs of algorithms', 'build our own recommendation systems'], 0,
 X("[바꿔 말하기] predicted(알고리즘이 예측한) grain(결·흐름)을 거스르다 → 시스템이 예상한 선택과 다르게 고르기", ["✔", "✘ 정반대", "✘ 기술을 버리라는 게 아님", "✘ seemingly objective — 의심", "✘"], "against the grain = 결을 거슬러"), pos=4))
B.append(mk(11, '9월 31번', P(S(mq(31), ('humans are becoming like particles in quantum physics', '<u>humans are becoming like particles in quantum physics</u>'))), [
 "people's whereabouts are constantly shifting and hard to pin down", 'humans are learning to understand complex scientific theories', 'people are becoming less important in a huge universe',
 'people are returning to a stable way of life', 'only wealthy people can travel freely around the world'], 0,
 X("[바꿔 말하기] velocity and location always in flux → 있는 곳이 늘 바뀌어 고정할 수 없음", ["✔", "✘ 함정: quantum physics를 '과학 이론'으로", "✘ particle(작은 입자) → '하찮다'로 착각", "✘ 정반대", "✘ 이주 노동자도 포함"], "바로 뒤 its velocity and location always in flux가 뜻풀이"), pos=0))
B.append(mk(12, '9월 30번', insbody(ln(30, 4), [ln(30, 1), '①', ln(30, 2), '②', ln(30, 3), '③', ln(30, 5), '④', ln(30, 6), '⑤', ln(30, 7)]), ['①', '②', '③', '④', '⑤'], 2,
 X("eco-guilt 생김 → (주어진 문장) 죄책감을 보상하고 균형 회복 → In their search for such a balance", ["✘", "✘", "✔", "✘", "✘"], "such a balance가 가리킬 말이 바로 앞에")))
b21 = S(P(mq(21)), ('will probably be circulated', 'will probably be ' + M(0, 'circulated')), ('serve as the trunk of the tree', M(1, 'serve as the trunk of the tree')), ('branch off in a new direction', M(2, 'branch off in a new direction')),
        ('branches may sprout', 'branches may ' + M(3, 'sprout')), ('to capitalize on', 'to ' + M(4, 'capitalize on')))
B.append(mk(13, '9월 21번', b21, ['ⓐ: shared among the participants', 'ⓑ: provide the basic framework', 'ⓒ: return to the original topic', 'ⓓ: appear', 'ⓔ: take advantage of'], 2,
 X("branch off in a new direction = 새로운 방향으로 갈라져 나가다", ["✔", "✔", "✘ 원래 주제로 돌아감 ✘", "✔", "✔"], "branch(가지) = 갈라져 나감")))
B.append(mk(14, '9월 38번', sumbody(mq(38), 'Rather than always causing stress, crowding tends to ___(A)___ people\'s existing feelings, so the ___(B)___ of a setting can make crowded spaces feel better or worse.'),
 AB([('amplify', 'atmosphere'), ('reduce', 'size'), ('amplify', 'location'), ('replace', 'atmosphere'), ('hide', 'cost')]), 0,
 X("[바꿔 말하기] moods and behaviors intensify → (A) amplify / 기대 vs 두려움, 공격적 집단 vs 공원 → (B) atmosphere", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "intensify = amplify"), pos=2))
B.append(mk(15, '9월 35번', sumbody(mq(35), 'Thanks to faster networks and ___(A)___ data, digital twins can now ___(B)___ the current state of valuable physical assets.'),
 AB([('real-time', 'mirror'), ('outdated', 'mirror'), ('real-time', 'replace'), ('limited', 'predict'), ('stored', 'destroy')]), 0,
 X("[바꿔 말하기] availability of real-time data → (A) real-time / a real-time accurate copy → (B) mirror", ["✔", "✘ (A)", "✘ (B) 대체 ✘ — 복사본", "✘", "✘"], "copy = mirror"), pos=1))
B.append(mk(16, '9월 33번', sumbody(mq(33), 'Rather than being merely painful, grieving our losses can ___(A)___ us and ___(B)___ us to make good from what was lost.'),
 AB([('renew', 'motivate'), ('weaken', 'forbid'), ('renew', 'discourage'), ('isolate', 'motivate'), ('distract', 'force')]), 0,
 X("[바꿔 말하기] repair life energy, self-transformation → (A) renew / very motivated to act → (B) motivate", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "슬픔 + 행동 동기"), pos=3))
B.append(mk(17, '9월 20번', P(mq(20)), [
 'the importance of choosing readers whose judgment truly helps your writing', 'the reason you should show your story to your nearest and dearest', 'the benefits of joining a writers\' circle or class',
 'the difficulty of being happy with your own story', 'the danger of ignoring feedback from fellow writers'], 0,
 X("[바꿔 말하기] choose readers for their critical insight → 판단력이 글에 도움 되는 독자 고르기", ["✔", "✘ 함정: nearest and dearest 그대로", "✘ 함정: writers' circle 그대로 — 예시", "✘ 함정: happy 그대로 — 도입", "✘ 함정: fellow writers — any writer ✘"], "단어가 겹치는 오답 4개, 뜻이 같은 정답 1개"), pos=4))
B.append(mk(18, '9월 24번', P(mq(24)), [
 'educating students to recognize how digital platforms are built to capture their focus', 'traditional ways to evaluate the credibility of sources', 'why apps use infinite scrolling instead of pages',
 'the role of librarians in choosing textbooks', 'the negative effects of homework on students\' attention'], 0,
 X("[바꿔 말하기] attention literacy / deliberately designed to distract → built to capture their focus", ["✔", "✘ 함정: 그대로 — traditionally(옛것)", "✘ 함정: 앱 분석 질문 그대로 — 활동 예", "✘", "✘ 숙제는 활동 배경"], "주제 = 새로 가르치는 것(now they also include)"), pos=0))
B.append(mk(19, '9월 40번', P(mq(40)), [
 'how recalling our past kindness promotes further giving, especially when it is sincere', 'the reason college students donate half of their earnings', 'the importance of describing how others responded to your kindness',
 'why adults prefer fair behavior to unfair behavior', 'the effect of remembering bad deeds on donations'], 0,
 X("[바꿔 말하기] perceiving ourselves as people who do good deeds motivates greater good / doing good for its own sake → sincere",
   ["✔", "✘ 함정: 숫자 세부(over half)", "✘ 함정: 정반대 — 그런 사람이 덜 기부", "✘ 함정: 첫 문장 일부 — 근거 전체가 아님", "✘ 비교 대상일 뿐"], "In other words 문장 = 결론"), pos=1))
moon2 = S(moon, ('warns Romeo not to swear', 'warns Romeo not ' + M(0, 'swearing')), ('plays a crucial role in', M(1, 'plays') + ' a crucial role in'), ('resulting in a change', M(2, 'resulting') + ' in a change'),
          ('the Earth is tilted on', 'the Earth ' + M(3, 'is tilted') + ' on'), ('potentially making summers', 'potentially ' + M(4, 'making') + ' summers'))
B.append(mk(20, '미래엔 4과 ❺❻', moon2, ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 0,
 X("warn + 목적어 + not to V → not to swear", ["✘ swearing → to swear", "✔ 주어 the Moon 단수", "✔ 분사구문(결과)", "✔ 수동(기울어져 있다)", "✔ make + O + 형용사(분사구문)"], "warn / tell / ask + O + (not) to V")))
B.append(mk(21, '미래엔 4과 ❺❻', '', [
 'Our Silent Partner: How the Moon Keeps Earth Livable', 'Swear Not by the Moon: A Line from Romeo and Juliet', 'Why the Moon Changes Its Shape Every Night',
 'How to Measure the Earth\'s 23.5-Degree Tilt', 'A Five-Hour Day: Life on the Early Earth'], 0,
 X("[바꿔 말하기] crucial role in regulating the length of the day, seasons and weather / would become uninhabitable → Keeps Earth Livable",
   ["✔ uninhabitable의 반대 = livable", "✘ 함정: 도입부 인용 그대로", "✘ 함정: changes its shape — 도입", "✘ 숫자 세부", "✘ 함정: 세부 하나"], "도입(인용)이 아니라 '달이 없으면'의 결과 전체"), pos=4))
B.append(mk(22, '9월 23번', P(mq(23)), [
 'Building Up and Letting Go: How Music Keeps Us Hooked', 'A Comfortable Rhythm Is All Music Needs', 'The Measureless Prelude: A Lost Musical Form', 'Predictable Rhythms Make the Best Music', 'Why Chords and Modulations Confuse Listeners'], 0,
 X("[바꿔 말하기] creates tension → Building Up / released → Letting Go / satisfaction and pleasure → Keeps Us Hooked",
   ["✔", "✘ 함정: 첫 문장 단어 — however로 뒤집힘", "✘ 함정: measureless prelude — 예시", "✘ unexpected chords가 drama", "✘"], "제목도 비유로 바꿔 말함"), pos=2))
B.append(mk(23, '9월 29번', P(mq(29)), [
 'Running on the Cheap: Why Capitalism Keeps Seeking New Frontiers', 'Cash Everywhere: The True Nature of Capitalism', 'How Workers Finally Win Higher Wages',
 'Populist Protests in the US and the UK', 'Climate Change and the Future of Farming'], 0,
 X("[바꿔 말하기] cheap natures → Running on the Cheap / Frontiers are so important → Keeps Seeking New Frontiers",
   ["✔", "✘ 함정: cash is everywhere — not으로 부정", "✘ 임금 동결 이야기", "✘ 함정: 예시 그대로", "✘ 함정: 원인 예시 하나"], "not A but B의 B + 마지막 문장"), pos=0))
B.append(mk(24, '9월 32번', P(S(mq(32), ('that are shared with other people', 'that are ' + BL))), [
 'held in common with those around them', 'kept private from their neighbors', 'based only on their personal tastes', 'different from those of their friends', 'focused on material comforts'], 0,
 X("[바꿔 말하기] shared with other people → held in common with those around them / 근거: shared social understanding, stable group", ["✔", "✘ 정반대", "✘", "✘", "✘ 호텔의 물질적 장점은 문제 해결 ✘"], "빈칸 근거는 마지막 문장(shared social understanding)"), pos=4))
oxy2 = P(S(rq('d3', 2, 9), ('it could have unexpected consequences', 'it could have ' + BL)), rq('d3', 11, 20))
B.append(mk(25, '미래엔 4과 ❼❽', oxy2, [
 'results that no one would easily predict', 'no influence on living things', 'only positive effects on every creature', 'effects that are limited to humans', 'the same effects as a drop in oxygen'], 0,
 X("[바꿔 말하기] unexpected consequences → results no one would easily predict / 근거: 곤충 거대화 → 먹이 사슬 교란", ["✔", "✘", "✘ While ~ seem beneficial과 대조", "✘ especially for insects", "✘"], "While A, B 대조"), pos=3))
B.append(mk(26, '미래엔 4과 ❶', P(S(rq('d1', 1, 5), ('fall at the same speed', 'fall at ' + BL))), [
 'the same speed', 'speeds that depend on their weight', 'twice the speed of lighter objects', 'a slower speed than in real life', 'different times depending on their shape'], 0,
 X("질량이 달라도 같은 높이에서 떨어뜨리면 공기 저항이 없을 때 같은 속도", ["✔", "✘ 정반대(통념)", "✘", "✘", "✘"], "with different masses ↔ same"), pos=0))
B.append(mk(27, '9월 22번', P(S(mq(22), ('diverted from the physical content', 'diverted from ' + BL))), [
 'the physical content', 'the virtual world', 'the latest updates', 'our social contacts', 'the digital screen'], 0,
 X("가상의 내용(virtual content)을 소화하느라 힘이 '물리적 내용(음식)'에서 빠져나감", ["✔ 뒤에 , our food(동격)", "✘ 소화하려는 쪽", "✘", "✘", "✘"], "virtual ↔ physical 대조, 동격 our food"), pos=1))
EX[2] = B
from collections import Counter
for k in (1, 2):
    assert len(EX[k]) == 27 and round(sum(PTS), 1) == 100.0
    for i, it in enumerate(EX[k]):
        assert it['n'] == i + 1 and len(it['opts']) == 5 and len(it['ex'][1]) == 5, (k, it['n'])
        if not it['stem']: it['stem'] = {14: '', 17: '', 22: '', 24: ''}.get(i + 1, '')
    print(k, '회', ''.join(C[i['ans']] for i in EX[k]), dict(sorted(Counter(C[i['ans']] for i in EX[k]).items())))
