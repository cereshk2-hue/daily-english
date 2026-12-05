# 12/4 안곡고1 2학기 2차(기말) 적중예상 1·2회 — 2학기 1차 정기시험(선생님 사진) 모양: 선택형 30(100점), 번호별 유형·배점 동일
# 범위: 동아(이병민) 3·4과 본문 + 2026 고1 9월 30·33~42 + 10월 21~24·29~32 (= h1-donga-lee-L3). 지문은 앱 원문 줄 그대로, 바꾼 곳만 S()(원문 조각 1회 assert)
# 중산고2와 같은 원칙: 제목·요지·함축·요약 정답은 본문 바꿔 말하기, 오답에 본문 단어 그대로 쓴 함정, 해설에 [바꿔 말하기]
import json, subprocess, re
AD = {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/h1-donga-lee-L3.js');process.stdout.write(JSON.stringify(window.PKG.days))"]))}
def L(i, k):
    r = AD[i][k]; assert r[0] != '#' and not re.match(r'^[❶-❿]$', r[1]), (i, k); return r[1]
def T(i, a, b, skip=()): return ' '.join(L(i, k) for k in range(a, b + 1) if k not in skip)
def S(text, *subs):
    for old, new in subs:
        assert text.count(old) == 1, (old, text.count(old)); text = text.replace(old, new)
    return text
C = '①②③④⑤'; CL = '(a)', '(b)', '(c)', '(d)', '(e)'
N = lambda i, w: '%s <u>%s</u>' % (C[i], w)
M = lambda i, w: '%s <u>%s</u>' % (CL[i], w)
BXW = lambda a, b: '<span class="bx">%s / %s</span>' % (a, b)
P = lambda *ps: ''.join('<p>%s</p>' % p for p in ps)
BL = '_' * 18   # 12/5 CSS에 기대지 않는 글자 밑줄(보관함·뷰어 어디서나 보이게)
def X(core, notes, point): return (core, notes, point)
def nums(parts): return P(' '.join(('%s %s' % (C[p[0]], p[1])) if isinstance(p, tuple) else p for p in parts))
def insbody(sent, parts): return '<div class="given">%s</div>' % sent + P(' '.join(('( %s )' % x) if x in C else x for x in parts))
def ordbody(given, ch): return '<div class="given">%s</div><div class="ord">%s</div>' % (given, ''.join('<p>(%s) %s</p>' % (k, v) for k, v in ch))
def sumbody(passage, summ): return '<div class="given">%s</div><p style="text-align:center">⬇</p><div class="given">%s</div>' % (P(passage), summ)
AB = lambda pairs: ['%s ····· %s' % p for p in pairs]
ORD = ['(A) - (C) - (B)', '(B) - (A) - (C)', '(B) - (C) - (A)', '(C) - (A) - (B)', '(C) - (B) - (A)']
PAIR = ['(a), (c)', '(a), (d)', '(b), (d)', '(c), (e)', '(d), (e)']
PTS = [2.9, 2.8, 3.0, 3.1, 2.9, 3.2, 3.7, 3.8, 3.6, 3.4, 2.7, 3.2, 3.3, 3.5, 2.8, 3.5, 3.6, 3.8, 3.7, 3.9, 3.4, 3.6, 3.7, 3.3, 3.9, 3.0, 3.5, 3.1, 2.7, 3.4]
TY = {1: '제목', 2: '빈칸', 3: '어법', 4: '제목', 5: '제목', 6: '빈칸', 7: '요지', 8: '어법옳은', 9: '빈칸', 10: '무관', 11: '순서', 12: '무관', 13: '제목', 14: '네모', 15: '제목', 16: '낱말abc',
      17: '빈칸', 18: '요약', 19: '빈칸', 20: '함축', 21: '낱말', 22: '어법', 23: '요약', 24: '삽입', 25: '요약', 26: '빈칸', 27: '순서', 28: '빈칸', 29: '삽입', 30: '빈칸'}
STEMS = {'제목': '다음 글의 제목으로 가장 적절한 것은?', '빈칸': '다음 빈칸에 들어갈 말로 가장 적절한 것은?', '어법': '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?',
         '요지': '윗글의 요지로 가장 적절한 것은?', '어법옳은': '윗글의 밑줄 친 (a)~(e) 중에서 어법상 옳은 것만을 고른 것은?', '무관': '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?',
         '순서': '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', '네모': '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?',
         '낱말abc': '윗글의 밑줄 친 (a)~(e) 중에서 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '요약': '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
         '함축': '밑줄 친 부분이 다음 글에서 의미하는 바로 가장 적절한 것은?', '낱말': '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
         '삽입': '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?'}
def stem(n):
    s = STEMS[TY[n]]
    if n in (5, 15): s = '윗글의 제목으로 가장 적절한 것은?'
    if n == 6: s = '윗글의 빈칸에 들어갈 말로 가장 적절한 것은?'
    return s
GRP = {5: '[5~6] 다음 글을 읽고 물음에 답하시오.', 7: '[7~8] 다음 글을 읽고 물음에 답하시오.', 15: '[15~16] 다음 글을 읽고 물음에 답하시오.'}
def mk(n, src, body, opts, ans, ex, en=True, pos=None):
    core, notes, point = ex
    if pos is not None:
        o, nt = list(opts[1:]), list(notes[1:]); o.insert(pos, opts[0]); nt.insert(pos, notes[0]); opts, notes, ans = o, nt, pos
    d = dict(n=n, src=src, body=body, opts=opts, ans=ans, en=en, ex=(core, notes, point), stem=stem(n))
    if n in GRP: d['grp'] = GRP[n]
    return d
EX, WR = {}, {1: [], 2: []}
d2p = T('d2', 2, 17)
d3p = T('d3', 2, 15)
e1a = T('e1', 2, 8)
e1b = T('e1', 11, 23)
e3p = T('e3', 2, 7) + ' ' + T('e3', 9, 15)
d4p = ''.join('<p class="dl">%s%s</p>' % (('<b>%s:</b> ' % AD['d4'][k][0]) if AD['d4'][k][0] else '', L('d4', k)) for k in range(2, 12))
# ═════════════════ 1회 ═════════════════
A = []
A.append(mk(1, '10월 24번', P(T('o24', 1, 6)), [
 'When Dreaming Replaces Doing: The Trap of Goal Fantasies', 'Positive Thinking: The Fastest Route to Success', 'How to Set Goals That Fit Your Daily Routine',
 'Falling in Love: The Science of Romantic Feelings', 'Why Complex New Behaviors Are Easy to Build'], 0,
 X("[바꿔 말하기] positive fantasies → less effort / a necessity to act is not induced → 꿈꾸기가 실행을 대신해 버림(Dreaming Replaces Doing)", ["✔", "✘ 정반대", "✘ 목표 세우는 법 ✘", "✘ 함정: fall in love 그대로 — 비유", "✘ 함정: complex new behavior — 어렵다고 함"], "fantasy·romanticize = 실행 없이 즐김"), pos=4))
A.append(mk(2, '9월 34번', P(S(T('q34', 1, 7), ('we cannot fully explain its complexities', BL))), [
 'its workings lie beyond our full understanding', 'running is a simple and natural activity', 'supercomputers can easily copy our movements', 'our injuries come from conscious mistakes', 'we must study running before we try it'], 0,
 X("[바꿔 말하기] cannot fully explain its complexities → lie beyond our full understanding / 근거: running knowledge is buried so deeply", ["✔", "✘ 쉬워 보일 뿐", "✘ 슈퍼컴퓨터도 못 함", "✘", "✘"], "Because ~ buried deeply → 그래서 다 설명 못 함"), pos=0))
A.append(mk(3, '4과 본문 ❸', P(S(T('e2', 2, 14), ('appears to be just', 'appears ' + N(0, 'to be') + ' just'), ('person was discovered', 'person ' + N(1, 'discovered')), ('himself that was hidden', 'himself ' + N(2, 'that') + ' was hidden'),
 ('Being a poor artist', N(3, 'Being') + ' a poor artist'), ('will be revealed', N(4, 'will be revealed')))), ['①', '②', '③', '④', '⑤'], 1,
 X("사람이 '발견된' 것 → 수동 was discovered", ["✔ appear to be ~", "✘ discovered → was discovered", "✔ It was ~ that 강조", "✔ 분사구문(이유)", "✔ 그림이 '공개될' 것 → 수동"], "주어가 행동을 '당하면' be p.p.")))
A.append(mk(4, '9월 37번', P(T('q37', 1, 11)), [
 'Watching the Skies: How Our Picture of the Universe Took Shape', 'Copernicus: The Inventor of the Telescope', 'The Four Largest Moons of Jupiter',
 'Why the Sun Travels Around Earth', 'Ancient Star Maps of the Maya'], 0,
 X("[바꿔 말하기] looked out into space and tried to understand the universe → advanced our knowledge of how the universe works → 우주에 대한 그림이 만들어진 과정", ["✔", "✘ 망원경은 17세기, 코페르니쿠스는 눈으로", "✘ 함정: 세부 그대로", "✘ 함정: 틀린 옛 생각 그대로", "✘ 함정: 예시 하나"], "제목 = 첫 문장 ~ 마지막 문장 전체 흐름"), pos=2))
A.append(mk(5, '3과 본문 ❷', P(S(d2p, ("They allow us to spend less time searching and more time enjoying what we're interested in.", 'They allow us to ' + BL + '.'))), [
 'How Algorithms Make Online Life Easier and More Connected', 'Algorithms Spread Fake News Rapidly', "Why Close Friends' Posts Appear at the Top by Chance",
 'Sorting Through Irrelevant Information by Yourself', 'The Dangers of Meeting New People Online'], 0,
 X("[바꿔 말하기] easier to find the information / stay connected to our loved ones and meet new people → Easier and More Connected", ["✔", "✘ 함정: 단점(❹ 댓글) 내용", "✘ 함정: by chance — doesn't happen by chance", "✘ 알고리즘이 대신 해 줌", "✘ 장점으로 소개"], "PROS 두 가지(정보 찾기 + 연결)를 다 담은 것"), pos=4))
A.append(mk(6, '3과 본문 ❷', '', [
 "spend less time searching and more time enjoying what we're interested in", 'search through more irrelevant information', 'remember every brand on the market', 'spend more time looking for what we want', 'avoid buying anything online'], 0,
 X("바로 앞: 알고리즘이 없으면 찾기가 더 어려움 → 그러니 찾는 시간 ↓ 즐기는 시간 ↑", ["✔", "✘ 알고리즘이 대신 걸러 줌", "✘", "✘ 정반대", "✘"], "If algorithms did not exist ~ harder → 반대로 덕분에 쉬움"), pos=0))
sl = S(T('q41', 1, 11), ('have dominated our channels', M(0, 'have dominated') + ' our channels'), ('conforming to the strict', M(1, 'conformed') + ' to the strict'), ('completely broke that barrier', 'completely ' + M(2, 'broken') + ' that barrier'),
       ('meaning that nobody', M(3, 'meaning') + ' that nobody'), ('barriers that once limited', 'barriers ' + M(4, 'what') + ' once limited'))
A.append(mk(7, '9월 41~42번', P(sl), [
 'The internet has freed slang from traditional gatekeepers, letting it spread faster and more widely.', 'Standard English should remain the only correct version of the language.',
 'TV presenters and journalists are now encouraged to use slang freely.', 'Memes have become more important than words in online communication.', 'Content creators should follow the strict rules of print media.'], 0,
 X("[바꿔 말하기] Social media completely broke that barrier / nobody's left to enforce the old rules → 문지기(gatekeepers)에게서 풀려남 / spread quicker → faster and more widely",
   ["✔ gatekeeper라는 말이 없어도 rule makers와 같은 뜻", "✘ 함정: Standard English·correct 그대로 — 옛 규칙", "✘ 함정: TV presenters — 그들은 못 썼음", "✘ 함정: memes — 마지막 세부", "✘ 정반대"], "첫 문장(바뀌었다) + 근거들 → 요지"), pos=2))
A.append(mk(8, '9월 41~42번', '', PAIR, 1,
 X("(a) 주어 norms(복수) → have dominated ✔ / (d) 분사구문 meaning ✔", ["(a) ✔", "(b) ✘ conformed → conforming(분사구문)", "(c) ✘ broken → broke(과거 동사)", "(d) ✔", "(e) ✘ what → that(선행사 barriers)"], "선행사 있으면 what ✘ / 동사 자리에 p.p. ✘")))
A.append(mk(9, '10월 31번', P(S(T('o31', 1, 8), ('allow many dimensions of our own society to be similarly highly abundant', BL))), [
 'make much of our own society similarly plentiful', 'increase scarcity across the economy', 'replace all markets with fixed prices', 'keep resources limited to a few people', 'make classical economics more relevant than ever'], 0,
 X("[바꿔 말하기] similarly highly abundant → similarly plentiful / Star Trek = scarcity 거의 없음", ["✔", "✘ 정반대", "✘", "✘", "✘ 고전 경제학 = 희소성 전제"], "In Star Trek, however ~ 와 같은 방향"), pos=3))
A.append(mk(10, '9월 39번', nums([T('q39', 1, 2), (0, L('q39', 3)), (1, L('q39', 4)), (2, L('q39', 5)), (3, 'Some species of ants can carry objects up to fifty times their own body weight.'), (4, L('q39', 6)), T('q39', 7, 8)]),
 ['①', '②', '③', '④', '⑤'], 3,
 X("흐름 = 잎꾼개미의 농사(잎 → 비료 → 곰팡이 재배 → 먹음). ④ 개미의 힘 = 무관", ["✔", "✔", "✔", "✘ 무게 드는 힘", "✔"], "같은 소재(개미)라도 주제(농사)가 다르면 무관")))
A.append(mk(11, '4과 본문 ❹❺', ordbody(T('e3', 2, 4), [('A', T('e3', 12, 15)), ('B', T('e3', 5, 7)), ('C', T('e3', 9, 11))]), ORD, 2,
 X("복원됨 → (B) 원래 더 컸다, 1715년에 잘림 → (C) However 이제 원래대로, AI 학습 → (A) Once ~ learned, 빠진 부분 재구성", ["✘", "✘", "✔ (B)-(C)-(A)", "✘", "✘"], "However art lovers can now ~ → Once the AI program learned")))
A.append(mk(12, '9월 35번', nums([L('q35', 1), (0, L('q35', 2)), (1, L('q35', 3)), (2, 'Dogs were first domesticated from wolves tens of thousands of years ago.'), (3, L('q35', 4)), (4, L('q35', 5))]),
 ['①', '②', '③', '④', '⑤'], 2,
 X("흐름 = 주인이 원하는 것보다 개에게 필요한 것(목욕 자주 ✘). ③ 개의 기원 = 무관", ["✔", "✔", "✘ 늑대에서 길들여진 역사", "✔", "✔"], "목욕 이야기 사이의 '역사'")))
A.append(mk(13, '9월 33번', P(T('q33', 1, 8)), [
 'Beyond Copying: Why Imitation Alone Cannot Define Art', 'The Lost Paintings of Ancient Greek Artists', 'How Weather Destroyed Ancient Greek Pottery',
 "Jackson Pollock's Skill in Copying Objects", 'Realism: The Highest Goal of Every Artist'], 0,
 X("[바꿔 말하기] mimesis — simple copying — does not sufficiently define art → Imitation Alone Cannot Define Art", ["✔", "✘ 함정: 그리스 그림이 없다는 세부", "✘ 함정: weather 세부", "✘ 정반대(일부러 안 베낌)", "✘ 그리스인의 생각일 뿐"], "This definition ~ has a problem, though → 반박이 주제"), pos=0))
A.append(mk(14, '9월 30번', P(S(T('q30', 1, 11), ('make it look inviting', 'make it look (A) ' + BXW('inviting', 'threatening')), ('the gains far outweigh the hazards', 'the gains far (B) ' + BXW('outweigh', 'fall short of') + ' the hazards'),
 ('by chopping up a natural', 'by (C) ' + BXW('chopping up', 'smoothing out') + ' a natural'))),
 ['inviting ····· outweigh ····· chopping up', 'inviting ····· fall short of ····· smoothing out', 'threatening ····· outweigh ····· smoothing out', 'threatening ····· fall short of ····· chopping up', 'inviting ····· outweigh ····· smoothing out'], 0,
 X("(A) 짧은 문단 = 읽고 싶게(inviting) ↔ 긴 덩어리는 읽기를 막음 (B) Don't worry → 이득이 위험보다 큼(outweigh) (C) 독자를 더 힘들게 → 생각의 흐름을 잘게 자름(chopping up)", ["✔", "✘ (B)(C)", "✘", "✘", "✘ (C)"], "whereas · Don't worry · harder 단서"), pos=4))
d3m = S(d3p, ('they prevent us from', 'they ' + M(0, 'prevent') + ' us from'), ('remains narrow', 'remains ' + M(1, 'broad')), ('especially dangerous', 'especially ' + M(2, 'dangerous')),
        ('a continuous stream', 'a ' + M(3, 'continuous') + ' stream'), ('have a harmful effect', 'have a ' + M(4, 'harmful') + ' effect'))
A.append(mk(15, '3과 본문 ❸', P(d3m), [
 'The Dark Side of Personalized Feeds: Narrow Views and Endless Scrolling', 'How to Discover Different Points of View Online', 'Controversial Topics in Today\'s Society',
 'Why Social Media Makes Studying Easier', 'Likes and Dislikes: Measuring Popularity'], 0,
 X("[바꿔 말하기] information bias → Narrow Views / social media addiction, hours and hours online → Endless Scrolling", ["✔ CONS 두 가지를 다 담음", "✘ 함정: different point of view — 오히려 못 찾게 함", "✘ 함정: controversial topics — 세부", "✘ 정반대(공부에 해로움)", "✘ 함정: likes, dislikes — 예시"], "단점 두 가지(편향 + 중독)"), pos=2))
A.append(mk(16, '3과 본문 ❸', '', ['(a)', '(b)', '(c)', '(d)', '(e)'], 1,
 X("다른 관점을 못 보면 지식의 범위는 '좁게(narrow)' 남음", ["(a) ✔ 막다", "(b) ✘ broad → narrow", "(c) ✔ 위험한", "(d) ✔ 끊임없는", "(e) ✔ 해로운"], "opinions don't change와 같은 방향")))
A.append(mk(17, '10월 32번', P(S(T('o32', 1, 11), ('has to demonstrate that they listened', 'has to ' + BL))), [
 'show some sign that they were listening', 'solve every problem immediately', 'agree with everything they said', 'repeat their own concerns', 'stay completely silent'], 0,
 X("[바꿔 말하기] demonstrate that they listened → show some sign that they were listening / 근거: without some sort of outward signal", ["✔", "✘", "✘", "✘", "✘ 반응 없음 = 문제"], "This last part is key → 뒤 예시가 근거"), pos=3))
A.append(mk(18, '9월 40번', sumbody(T('q40', 1, 9), 'Self-esteem works as a ___(A)___ system that alerts us when our sense of ___(B)___ with others is at risk.'),
 AB([('warning', 'belonging'), ('reward', 'competition'), ('warning', 'conflict'), ('memory', 'belonging'), ('defense', 'independence')]), 0,
 X("[바꿔 말하기] monitoring mechanism, sends an alarm → (A) warning / inclusion status, accepted or pushed out → (B) belonging", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "alarm = warning, inclusion = belonging"), pos=1))
A.append(mk(19, '4과 본문 ❷', P(S(e1b, ('made revisions to his paintings over and over again', BL))), [
 'kept reworking his paintings again and again', 'finished each painting in a single attempt', 'never added animals to his portraits', 'honored his patron with every painting', 'painted only portraits of women'], 0,
 X("[바꿔 말하기] made revisions over and over again → kept reworking again and again / 근거: 층 3개(여자만 → 회색 담비 → 큰 흰 담비), Art is never finished", ["✔", "✘ 정반대", "✘ 담비를 더함", "✘ might have — 추측일 뿐", "✘"], "Whatever the reason, this shows ~ = 결론"), pos=4))
A.append(mk(20, '10월 21번', P(S(T('o21', 1, 8), ("If you keep playing the same game, you’ll win the same prizes.", "<u>If you keep playing the same game, you’ll win the same prizes.</u>"))), [
 'Repeating the same approach will only bring the same disappointing results.', 'Changing jobs within the same field always leads to success.', 'Competing against others is the key to winning rewards.',
 'Patience will eventually bring you a better career.', 'You should refresh job boards more often.'], 0,
 X("[바꿔 말하기] same game → same approach / same prizes → same disappointing results (just as disenchanted as before)", ["✔", "✘ 정반대 — 비슷한 직함 찾기 = 비판 대상", "✘ 함정: game·prizes를 진짜 경쟁으로", "✘ someday 믿음 = 비판 대상", "✘ 함정: refresh button 그대로"], "비유 = 바로 앞 '방식을 완전히 바꿔라'의 이유"), pos=0))
A.append(mk(21, '10월 30번', P(S(T('o30', 1, 9), ('by switching away', 'by ' + N(0, 'switching away')), ('profits can be higher', 'profits can be ' + N(1, 'higher')), ('The power plants prefer', 'The power plants ' + N(2, 'prefer')),
 ('matched by the contraction', 'matched by the ' + N(3, 'expansion')), ('from increased taxation', 'from ' + N(4, 'increased') + ' taxation'))), ['①', '②', '③', '④', '⑤'], 3,
 X("한쪽(전기 회사)의 '확장'은 다른 사람들의 '축소(contraction)'와 짝", ["✔ 석탄에서 벗어나", "✔ 이익 ↑", "✔ 보조금을 선호", "✘ expansion → contraction", "✔ 세금 ↑"], "따옴표 “expansion” ↔ 반대말")))
A.append(mk(22, '10월 29번', P(S(T('o29', 1, 10), ('they are often called', 'they are often ' + N(0, 'called')), ('Nor does it even mean', N(1, 'Nor does it') + ' even mean'), ('does not increase with age', N(2, 'does not increase') + ' with age'),
 ('makes them more similar', N(3, 'make') + ' them more similar'), ('which are mammals', N(4, 'which') + ' are mammals'))), ['①', '②', '③', '④', '⑤'], 3,
 X("주어 their property(단수) → makes", ["✔ be called + 보어(수동)", "✔ Nor + 조동사 + 주어(도치)", "✔ 주어 likelihood 단수", "✘ make → makes", "✔ 계속적 용법 which"], "of / to 뒤 명사에 속지 말고 진짜 주어 찾기")))
A.append(mk(23, '10월 23번', sumbody(T('o23', 1, 7), 'Protecting those who ___(A)___ wrongdoing at work benefits both the individual and the ___(B)___.'),
 AB([('expose', 'public'), ('commit', 'company'), ('expose', 'criminals'), ('ignore', 'public'), ('hide', 'economy')]), 0,
 X("[바꿔 말하기] informants ~ put an end to it / assist in reducing unlawful behaviour → (A) expose / protecting the public good → (B) public", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "two main functions = 개인 + 공익"), pos=2))
A.append(mk(24, '9월 38번', insbody(L('q38', 6), [L('q38', 1), '①', L('q38', 2), '②', L('q38', 3), '③', L('q38', 4), '④', L('q38', 5), '⑤', L('q38', 7)]), ['①', '②', '③', '④', '⑤'], 4,
 X("this system = 단위를 몸의 일부로 정한 방식 → 공동체가 커지면 부족함이 드러남 → 거래 다툼 예", ["✘", "✘", "✘", "✘", "✔"], "this system이 가리킬 말 + though(대조)")))
A.append(mk(25, '3과 본문 ❶', sumbody(T('d1', 2, 11), 'By using our past activity to ___(A)___ what we see, social media algorithms can both ___(B)___ and harm us.'),
 AB([('select', 'benefit'), ('delete', 'benefit'), ('select', 'ignore'), ('randomize', 'protect'), ('hide', 'confuse')]), 0,
 X("[바꿔 말하기] decide which content is shown, based on our previous activity → (A) select / double-edged sword, both benefits and problems → (B) benefit", ["✔", "✘ (A)", "✘ (B)", "✘ not random", "✘"], "양날의 검 = 이익 + 문제"), pos=3))
A.append(mk(26, '4과 Link to Art History', P(S(T('e4', 2, 6), ('dust and varnish gathered on the painting and made it look darker', BL))), [
 'dust and varnish had darkened its surface over time', 'the varnish was removed in the 18th century', 'it revealed a hidden night scene', 'its colors became much brighter', 'the canvas was cut into pieces'], 0,
 X("[바꿔 말하기] dust and varnish gathered ~ made it look darker → had darkened its surface", ["✔", "✘ 1940년대에 제거", "✘ 낮 장면", "✘ 정반대", "✘ 다른 이야기(1715년 잘림)"], "바로 뒤 mistakenly believe ~ night scene"), pos=4))
A.append(mk(27, '9월 36번', ordbody(T('q36', 1, 2), [('A', T('q36', 3, 6)), ('B', T('q36', 9, 10)), ('C', T('q36', 7, 8))]), ORD, 0,
 X("스도쿠 예 → (A) 숫자 값은 상관없고 패턴이 중요 → (C) 아일랜드 신문 '수학 없음' 광고 → (B) 미술관 광고에 빗대기, 스도쿠 하면 수학 함", ["✔ (A)-(C)-(B)", "✘", "✘", "✘", "✘"], "the statement ~ → Could you imagine the slogan ~ (비유 짝)")))
A.append(mk(28, '10월 22번', P(S(T('o22', 1, 8), ('shaped by tradition and cultural norms', BL))), [
 'a product of shared social customs', 'fixed by the laws of nature', 'determined by each person\'s mood', 'measured by accurate clocks', 'unrelated to our daily routines'], 0,
 X("[바꿔 말하기] shaped by tradition and cultural norms → a product of shared social customs / 근거: social creations", ["✔", "✘ not dictated by nature", "✘ 개인 심리만 아님", "✘", "✘ 9시~5시 = 일상"], "not A nor B. Instead C"), pos=0))
A.append(mk(29, '4과 본문 ❶', insbody(L('e1', 4), [L('e1', 2), '①', L('e1', 3), '②', L('e1', 5), '③', L('e1', 6), '④', L('e1', 7), '⑤', L('e1', 8)]), ['①', '②', '③', '④', '⑤'], 1,
 X("This = 겉보기보다 더 있다는 뜻 → 예술에도 적용 → 색·모양으로 감상", ["✘", "✔", "✘", "✘", "✘"], "This가 가리킬 말(표현의 뜻) 바로 뒤")))
A.append(mk(30, '3과 본문 ❹', '<div class="given">' + S(d4p, ('by exposing us to fresh and different perspectives', 'by ' + BL)) + '</div>', [
 'letting us meet a variety of new viewpoints', 'showing us only the content we already like', 'sharing fake news more rapidly', 'helping us find our favorite directors', 'relying on social media for everything'], 0,
 X("[바꿔 말하기] exposing us to fresh and different perspectives → meet a variety of new viewpoints / 근거: seek out different sources", ["✔", "✘ 정반대(편향 원인)", "✘ xoxoxo2013의 걱정", "✘ adorable_jj의 장점", "✘ bad idea라고 함"], "prevent ~ information bias = 다양한 관점"), pos=1))
EX[1] = A
# ═════════════════ 2회 ═════════════════
B = []
B.append(mk(1, '9월 41~42번', P(T('q41', 1, 11)), [
 "Slang Unleashed: How the Internet Took Language Out of the Gatekeepers' Hands", 'The Rules of Standard English', 'Why TV Presenters Avoid Slang', 'Function and Side-Eye: Two New Words', 'Geographic Barriers to Online Memes'], 0,
 X("[바꿔 말하기] rule makers in charge → Gatekeepers / Social media broke that barrier → Unleashed", ["✔", "✘ 함정: Standard English — 옛 규칙", "✘ 함정: TV presenters — 세부", "✘ 함정: 예시 단어 그대로", "✘ 함정: geographically — 오히려 더 강하게 연결"], "fundamentally changed because of the internet"), pos=0))
B.append(mk(2, '9월 33번', P(S(T('q33', 1, 8), ('does not sufficiently define art', BL))), [
 'falls short as a complete definition of art', 'is the only true definition of art', "explains Pollock's paintings perfectly", 'was lost due to time and weather', 'applies only to sculpture and pottery'], 0,
 X("[바꿔 말하기] does not sufficiently define art → falls short as a complete definition / 근거: This definition ~ has a problem", ["✔", "✘ 정반대", "✘ 폴록은 베끼지 않음", "✘ 그림이 사라진 것", "✘"], "thus demonstrating ~ = 결론"), pos=4))
B.append(mk(3, '4과 본문 ❹❺', P(S(e3p, ('that measures 3.795', N(0, 'that measures') + ' 3.795'), ('It was damaged with a knife', 'It ' + N(1, 'damaged') + ' with a knife'), ('painting was much larger', 'painting ' + N(2, 'was') + ' much larger'),
 ('was trained to learn', 'was trained ' + N(3, 'to learn')), ('which were hung', N(4, 'which') + ' were hung'))), ['①', '②', '③', '④', '⑤'], 1,
 X("그림이 칼로 '훼손된' 것 → 수동 was damaged", ["✔ 주격 관계대명사 + 단수", "✘ damaged → was damaged", "✔ 과거", "✔ be trained to V", "✔ 계속적 용법"], "주어가 당하면 be p.p.")))
B.append(mk(4, '10월 22번', P(T('o22', 1, 8)), [
 'Clocks of Culture: Why Our Sense of Time Is Socially Made', 'The Natural Rhythm of a Ticking Clock', 'Why Retirement Should Start at Sixty-Five', 'Paying Bills at the End of the Month', 'Individual Experience as the Key to Time'], 0,
 X("[바꿔 말하기] shaped by tradition and cultural norms / social creations → Socially Made", ["✔", "✘ 함정: clock ticking — 부정된 생각", "✘ 함정: 예시 질문", "✘ 함정: 예시 질문", "✘ 부정됨"], "질문 예시 4개 = 근거, 제목 아님"), pos=3))
d3b = S(d3p, ('This means they prevent us from discovering information that offers a different point of view.', 'This means they ' + BL + '.'))
B.append(mk(5, '3과 본문 ❸', P(d3b), [
 'When Algorithms Shrink Our World and Steal Our Time', 'Algorithms Help Us Meet New People', 'Controversial Topics Online', 'The Joy of Endless Scrolling', 'How to Write Interesting Posts'], 0,
 X("[바꿔 말하기] range of knowledge remains narrow → Shrink Our World / hours and hours online → Steal Our Time", ["✔", "✘ 장점(❷)", "✘ 함정: 세부", "✘ 중독은 문제", "✘"], "CONS 두 가지"), pos=1))
B.append(mk(6, '3과 본문 ❸', '', [
 'keep us from finding views different from our own', 'introduce us to many opposing opinions', 'delete our search history automatically', 'make our range of knowledge wider', 'stop us from liking articles'], 0,
 X("[바꿔 말하기] prevent us from discovering information that offers a different point of view / 근거: 좋아한 것과 비슷한 것만 보여 줌", ["✔", "✘ 정반대", "✘", "✘ narrow", "✘"], "앞: similar content → 뒤: information bias"), pos=4))
o24m = S(T('o24', 1, 6), ('is disconnected from', M(0, 'is disconnected') + ' from'), ('pushing out of mind', M(1, 'pushed') + ' out of mind'), ('can lead us to put', 'can lead us ' + M(2, 'putting')),
         ('falling in love with the idea of a change', M(3, 'falling') + ' in love with the idea of a change'), ('why our fantasy is not yet', 'why ' + M(4, 'is our fantasy') + ' not yet'))
B.append(mk(7, '10월 24번', P(o24m), [
 'Imagining a goal as already achieved can weaken the effort needed to reach it.', 'Positive fantasies about the future give us a true sense of accomplishment.',
 'We should fall in love with the idea of a change.', 'Complex new behaviors are easy to add to our lives.', 'Goals are always disconnected from reality.'], 0,
 X("[바꿔 말하기] false and premature sense of accomplishment → already achieved / put less effort → weaken the effort",
   ["✔", "✘ 함정: sense of accomplishment 그대로 — false(거짓)", "✘ 함정: fall in love 그대로 — 비판", "✘ 함정: complex new behavior — 어렵다", "✘ always ✘ (sometimes)"], "부정어(false·less·not induced)를 지운 선지가 함정"), pos=0))
B.append(mk(8, '10월 24번', '', ['(a), (b)', '(b), (c)', '(a), (d)', '(c), (e)', '(d), (e)'], 2,
 X("(a) 수동 is disconnected ✔ / (d) 동격 분사구 falling ✔", ["(a) ✔", "(b) ✘ pushed → pushing(분사구문)", "(c) ✘ putting → to put(lead + O + to V)", "(d) ✔", "(e) ✘ is our fantasy → our fantasy is(간접의문문)"], "lead + O + to V / 간접의문문 어순")))
B.append(mk(9, '9월 37번', P(S(T('q37', 1, 11), ('advanced our knowledge of how the universe works', BL))), [
 'steadily deepened our understanding of the universe', 'proved that the Sun travels around Earth', 'made observation by eye completely unnecessary', 'stopped people from studying the stars', 'were rejected by later astronomers'], 0,
 X("[바꿔 말하기] advanced our knowledge → deepened our understanding", ["✔", "✘ 반대로 지구가 돎", "✘", "✘", "✘ built on Copernicus’ work"], "마지막 문장 = 흐름 정리"), pos=3))
B.append(mk(10, '10월 32번', nums([T('o32', 1, 2), (0, L('o32', 3)), (1, L('o32', 4)), (2, L('o32', 5)), (3, 'Customer service centers are usually busiest on Monday mornings.'), (4, L('o32', 6)), T('o32', 7, 11)]),
 ['①', '②', '③', '④', '⑤'], 3,
 X("흐름 = '들어 줬다'고 느끼는 세 조건. ④ 고객센터 붐비는 시간 = 무관", ["✔", "✔ First", "✔ Second", "✘", "✔ third"], "First·Second·third 사이에 끼어든 문장")))
B.append(mk(11, '9월 39번', ordbody(T('q39', 1, 2), [('A', T('q39', 3, 4)), ('B', T('q39', 7, 8)), ('C', T('q39', 5, 6))]), ORD, 0,
 X("농부 → (A) 잎을 가져오지만 먹지 않음 → (C) Instead 작은 일개미가 비료로 곰팡이 재배 → (B) 이 전략으로 거대한 둥지, 농업 문명", ["✔ (A)-(C)-(B)", "✘", "✘", "✘", "✘"], "don't eat → Instead")))
B.append(mk(12, '4과 본문 ❸', nums([T('e2', 2, 6), (0, L('e2', 7)), (1, L('e2', 8)), (2, 'Scotland is also famous for its beautiful castles and highland scenery.'), (3, L('e2', 9)), (4, L('e2', 10)), T('e2', 11, 14)]),
 ['①', '②', '③', '④', '⑤'], 2,
 X("흐름 = X선으로 숨은 자화상 발견 → 가난해서 캔버스 재사용. ③ 스코틀랜드 성·경치 = 무관", ["✔", "✔", "✘", "✔", "✔"], "고유명사(Scotland)에 끌린 문장")))
B.append(mk(13, '9월 35번', P(T('q35', 1, 5)), [
 'Care Based on Their Needs, Not Our Preferences', "How to Remove the 'Doggy' Smell for Good", 'Waterless Shampoo: A Must for Every Dog', 'Why Dogs With Thick Coats Need Daily Baths', 'Choosing the Right Vet for Your Pet'], 0,
 X("[바꿔 말하기] what they actually need rather than what do I want → Their Needs, Not Our Preferences", ["✔", "✘ 함정: doggy smell 그대로 — 주인의 바람", "✘ 함정: waterless shampoo — 대안 예", "✘ 정반대(6~8주)", "✘"], "첫 문장 기준(criterion) = 주제, 목욕은 예"), pos=2))
B.append(mk(14, '10월 30번', P(S(T('o30', 1, 9), ('that pollute less', 'that pollute (A) ' + BXW('less', 'more')), ('prefer to receive money', 'prefer to (B) ' + BXW('receive', 'refuse') + ' money'), ('the subsidy distorts the economy', 'the subsidy (C) ' + BXW('distorts', 'stabilizes') + ' the economy'))),
 ['less ····· receive ····· distorts', 'less ····· refuse ····· stabilizes', 'more ····· receive ····· stabilizes', 'more ····· refuse ····· distorts', 'less ····· receive ····· stabilizes'], 0,
 X("(A) 석탄에서 벗어나 오염 ↓ (B) 비용을 직접 내기보다 돈을 받길 원함 (C) 전체 비용을 안 짐 → 경제를 왜곡", ["✔", "✘ (B)(C)", "✘", "✘", "✘ (C)"], "rather than pay the costs · not facing the full costs"), pos=4))
d2m = S(d2p, ('it easier for us', 'it ' + M(0, 'easier') + ' for us'), ('lot of irrelevant information', 'lot of ' + M(1, 'irrelevant') + ' information'), ('we would have a harder time', 'we would have an ' + M(2, 'easier') + ' time'),
        ('happen by chance', 'happen by ' + M(3, 'chance')), ('have similar ideas', 'have ' + M(4, 'similar') + ' ideas'))
B.append(mk(15, '3과 본문 ❷', P(d2m), [
 'Smart Sorting: How Algorithms Save Time and Bring People Together', 'Algorithms Promote Information Bias', 'Why Posts Appear at the Top by Chance', 'Buying Items Online Without Brands', 'Living Without Algorithms'], 0,
 X("[바꿔 말하기] sort through information, spend less time searching → Smart Sorting, Save Time / stay connected, meet new people → Bring People Together", ["✔", "✘ 단점(❸)", "✘ 함정: by chance — 부정됨", "✘", "✘"], "PROS 두 가지"), pos=0))
B.append(mk(16, '3과 본문 ❷', '', ['(a)', '(b)', '(c)', '(d)', '(e)'], 2,
 X("알고리즘이 없으면 찾기가 '더 어려움(harder)'", ["(a) ✔", "(b) ✔ 관련 없는", "(c) ✘ easier → harder", "(d) ✔ 우연히가 아님", "(e) ✔ 비슷한"], "If ~ did not exist → 장점이 사라짐")))
B.append(mk(17, '9월 40번', P(S(T('q40', 1, 9), ('minimizing rejection and enhancing acceptance', BL))), [
 'lowering the risk of being left out and raising our chances of being included', 'increasing our independence from others', 'ignoring other people\'s reactions', 'competing with others for limited resources', 'hiding our true feelings from others'], 0,
 X("[바꿔 말하기] minimizing rejection → lowering the risk of being left out / enhancing acceptance → raising our chances of being included", ["✔", "✘", "✘ 반응을 살핌", "✘", "✘"], "accepted or pushed out 질문과 연결"), pos=1))
B.append(mk(18, '9월 34번', sumbody(T('q34', 1, 7), 'Although running seems ___(A)___, it relies on knowledge so deeply ___(B)___ in our bodies that we cannot fully explain it.'),
 AB([('simple', 'embedded'), ('difficult', 'embedded'), ('simple', 'absent'), ('conscious', 'hidden'), ('dangerous', 'recorded')]), 0,
 X("[바꿔 말하기] running seems very easy → (A) simple / buried so deeply within muscle fibres, cells and our DNA → (B) embedded", ["✔", "✘ (A)", "✘ (B)", "✘ not all conscious", "✘"], "buried = embedded"), pos=3))
B.append(mk(19, '9월 36번', P(S(T('q36', 1, 10), ('It’s the pattern that matters.', 'It’s ' + BL + ' that matters.'))), [
 'the way the symbols are arranged', 'the numerical value of each digit', 'the speed of solving the puzzle', 'the number of clues given', 'the newspaper that prints it'], 0,
 X("[바꿔 말하기] the pattern → the way the symbols are arranged / 근거: 숫자 값은 상관없음, 글자·모양도 됨", ["✔", "✘ irrelevant라고 함", "✘", "✘", "✘"], "첫 문장: not numbers, but patterns"), pos=4))
B.append(mk(20, '9월 30번', P(S(T('q30', 1, 11), ('a reader can go for miles without relief', '<u>a reader can go for miles without relief</u>'))), [
 'readers face long stretches of text with no breaks to rest their eyes', 'readers travel long distances to buy the magazine', 'the articles are too short to be useful', 'readers enjoy reading without ever stopping', 'the writers never repeat their points'], 0,
 X("[바꿔 말하기] go for miles(아주 길게) without relief(쉼 없이) → 문단 나눔 없이 긴 글이 이어짐 / 앞: frequent paragraphing을 두려워함", ["✔", "✘ 함정: miles를 진짜 거리로", "✘ 정반대", "✘ relief 없음 = 힘듦", "✘"], "비유 = 바로 앞 '문단을 자주 안 나눔'"), pos=2))
B.append(mk(21, '9월 38번', P(S(T('q38', 1, 7), ('degree of consistency', 'degree of ' + N(0, 'consistency')), ('this can be difficult to share', 'this can be ' + N(1, 'easy') + ' to share'), ('to bridge differences', 'to ' + N(2, 'bridge') + ' differences'),
 ('need reliable definitions', 'need ' + N(3, 'reliable') + ' definitions'), ('would become evident', 'would become ' + N(4, 'evident')))), ['①', '②', '③', '④', '⑤'], 1,
 X("주관적 측정은 쓸모 있지만(but) 개인 경험에 기반해 공유하기 '어려움(difficult)'", ["✔ 일관성", "✘ easy → difficult", "✔ 차이를 잇다", "✔ 믿을 만한", "✔ 분명해지다"], "but 앞뒤 대조")))
B.append(mk(22, '3과 본문 ❶', P(S(T('d1', 2, 11), ('by presenting us', 'by ' + N(0, 'presenting') + ' us'), ('which content is shown to us', 'which content ' + N(1, 'shows') + ' to us'), ('They are based on', 'They ' + N(2, 'are based') + ' on'),
 ('which then decides', N(3, 'which') + ' then decides'), ('that can bring both', 'that can ' + N(4, 'bring') + ' both'))), ['①', '②', '③', '④', '⑤'], 1,
 X("콘텐츠가 '보여지는' 것 → 수동 is shown", ["✔ by + 동명사", "✘ shows → is shown", "✔ be based on", "✔ 계속적 용법", "✔ 조동사 + 동사원형"], "주어가 당하면 be p.p.")))
B.append(mk(23, '10월 21번', sumbody(T('o21', 1, 8), 'Instead of hoping that ___(A)___ will fix their careers, unsatisfied professionals need to ___(B)___ their approach.'),
 AB([('luck', 'transform'), ('effort', 'keep'), ('luck', 'repeat'), ('training', 'transform'), ('money', 'hide')]), 0,
 X("[바꿔 말하기] someday things will miraculously change, sprinkle a bit of magic → (A) luck / completely switch up your approach → (B) transform", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "magic·miraculously = luck"), pos=0))
B.append(mk(24, '10월 31번', insbody(L('o31', 4), [L('o31', 1), '①', L('o31', 2), '②', L('o31', 3), '③', L('o31', 5), '④', L('o31', 6), '⑤', L('o31', 7), L('o31', 8)]), ['①', '②', '③', '④', '⑤'], 2,
 X("고전 경제학 = 희소성 → 시장·가격 → (however) 스타트렉엔 희소성 없음 → Technology has allowed ~", ["✘", "✘", "✔", "✘", "✘"], "however = 앞 내용(희소성)과 대조")))
B.append(mk(25, '4과 본문 ❷', sumbody(e1b, 'Scientific analysis of the painting\'s ___(A)___ showed that even Da Vinci ___(B)___ his work several times before completing it.'),
 AB([('layers', 'revised'), ('colors', 'sold'), ('layers', 'copied'), ('frame', 'revised'), ('owner', 'destroyed')]), 0,
 X("[바꿔 말하기] different layers, like those of an onion → (A) layers / made revisions over and over again → (B) revised", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "revision = revise"), pos=1))
B.append(mk(26, '10월 29번', P(S(T('o29', 1, 10), ('how relevant those findings will be to human aging', BL))), [
 'whether those discoveries will apply to people', 'why hydra live in water', 'how jellyfish die of biological causes', 'that trees are similar to us', 'when rats became mammals'], 0,
 X("[바꿔 말하기] how relevant those findings will be to human aging → whether those discoveries will apply to people / 근거: difficult to translate into humans", ["✔", "✘", "✘ 함정: biological causes", "✘ 함정: trees — 히드라가 나무와 비슷", "✘"], "Although ~ fascinating, 불확실"), pos=3))
B.append(mk(27, '10월 23번', ordbody(L('o23', 1), [('A', T('o23', 4, 5)), ('B', T('o23', 6, 7)), ('C', T('o23', 2, 3))]), ORD, 3,
 X("불법 행위 증가 → (C) 용감한 제보자 덕에 드러남, 제보자 보호에 관심 → (A) 신고 못 하면 생기는 피해 → (B) 보호의 두 기능", ["✘", "✘", "✘", "✔ (C)-(A)-(B)", "✘"], "Such misconduct → Hence → If ~ → Protecting")))
B.append(mk(28, '4과 Link to Art History', P(S(T('e4', 2, 6), ('but the name remained', 'but ' + BL))), [
 'people kept calling it by the old title', 'the painting became dark again', 'it was renamed The Day Watch', 'the painting was trimmed', 'the night scene disappeared'], 0,
 X("[바꿔 말하기] the name remained → kept calling it by the old title / 그래서 지금도 The Night Watch", ["✔", "✘", "✘", "✘ 다른 이야기(1715년)", "✘ 원래 낮 장면"], "widely known as The Night Watch(첫 문장)"), pos=4))
B.append(mk(29, '4과 본문 ❶', insbody(L('e1', 7), [L('e1', 2), '①', L('e1', 3), '②', L('e1', 4), '③', L('e1', 5), '④', L('e1', 6), '⑤', L('e1', 8)]), ['①', '②', '③', '④', '⑤'], 4,
 X("however 눈앞의 그림에 더 있음 → 과학이 맨눈 너머를 보는 열쇠 → 그림으로 눈과 마음을 열어 줌", ["✘", "✘", "✘", "✘", "✔"], "something more → seeing beyond what the naked eye can see")))
B.append(mk(30, '3과 본문 ❹', '<div class="given">' + S(d4p, ('It feels like algorithms know me better than I know myself!', 'It feels like ' + BL + '!')) + '</div>', [
 'algorithms understand my tastes even better than I do', 'algorithms are hiding my favorite songs', 'I have to search for everything by myself', 'my friends choose movies for me', 'fake news is everywhere'], 0,
 X("[바꿔 말하기] know me better than I know myself → understand my tastes even better than I do / 근거: 취향에 맞는 노래·영화, 좋아하는 감독 발견", ["✔", "✘", "✘ 알고리즘이 찾아 줌", "✘", "✘ 다른 사람 댓글"], "adorable_jj = 장점 쪽"), pos=0))
EX[2] = B
from collections import Counter
for k in (1, 2):
    assert len(EX[k]) == 30 and round(sum(PTS), 1) == 100.0
    for i, it in enumerate(EX[k]): assert it['n'] == i + 1 and len(it['opts']) == 5 and len(it['ex'][1]) == 5, (k, it['n'])
    print(k, '회', ''.join(C[i['ans']] for i in EX[k]), dict(sorted(Counter(C[i['ans']] for i in EX[k]).items())))
