# 11/27 중산중1 족보 OMR 답만 입력 (문제는 종이 족보, 앱엔 번호 + ①~⑤만) → m1-donga-yoon-L6 /* M1JB-TESTS */
# kind 'exam' → 앱의 '실전기출' 탭에 따로(다른 Wrap-up과 섞이지 않게)
# 정답: 족보 자체 [정답](그림 속 원문자, pdf 7·8쪽을 그림으로 읽음) + 문항마다 직접 풀어 대조. 해설은 짧게 내 말로(문제 원문 옮기지 않음)
import json, re, sys
sys.path.insert(0, '/home/claude/srcrepo/gen/m1jb')
path = '/home/claude/proj/data/m1-donga-yoon-L6.js'
C = '①②③④⑤'
SETS = [
 {'id': 'm1jb-5a', 'title': '족보 OMR · [영어문법 공략] 중1 영어 5.Think like Sherlock Holmes!(01)_동아(윤정미) · 25문항', 'short': '영어문법 5과(01)', 'src': '족보닷컴 영어문법 공략 · 중1 영어 · 5.Think like Sherlock Holmes!(01)_동아(윤정미)',
  'key': [   # (정답 번호(1~5, 여러 개면 리스트), 유형, 짧은 해설)
   (3, '영작', '말을 걸다 speak to의 과거 spoke to + 목적어 him + in Spanish'),
   (3, '영작', '과거 부정 didn’t + 동사원형 understand, 타동사라 바로 목적어 me'),
   (4, 'There is/are', '옳은 것 ⓐⓑⓒ — ⓓ last Sunday → Were, ⓔ two books → were'),
   (4, '비교급', 'Mike의 자전거가 더 빠르다 = 내 자전거가 더 느리다'),
   (4, 'There is/are', '바르게 고친 것 (가)(나)(마) — (다)는 과거·단수라 Was, (라)는 과거·복수라 were여야 함'),
   (4, 'There is/are', "'~가 있다'의 there: ⓐⓒⓔ — ⓑⓓ는 '그곳에(부사)'"),
   (3, 'There is/are', 'ⓒ pieces of cake(복수) → were'),
   (5, '종합', '틀린 것 (c) some cookies → are, (d) big → bigger, (e) the hottest → hotter'),
   (1, 'There is/are', '(A) pieces(복수)·과거 → were (B) was 뒤 단수 a wheelchair (C) next to'),
   (3, '비교급·최상급', '옳은 것 ⓐⓓⓔ 3개 — ⓑ the biggest, ⓒ more delicious'),
   (1, '최상급', '최상급 앞 the 필요 → the most expensive car'),
   (4, 'that 쓰임', "지시형용사 '그 ~': ⓐⓒⓔ — ⓑⓓ는 접속사"),
   (2, '비교급·최상급', '(A) in the class → the best (B) than → longer (C) than + 3음절 → more delicious'),
   (4, '비교급', 'difficult는 3음절 → more difficult'),
   (4, '-er 쓰임', '④만 ~하는 사람(명사 runner), 나머지는 비교급 -er'),
   (4, '배열', 'There is not much water in the desert. → 네 번째 much'),
   (3, 'There is/are', 'two windows(복수) → Are there'),
   (4, 'There is/are', '그림과 맞는 문장 ④(책상 위 컴퓨터)'),
   (2, 'There is/are', '옳은 것 ⓒⓓ 2개 — ⓐ water → is, ⓑ a cat → was, ⓔ yesterday → wasn’t'),
   (2, 'There is/are', 'any apples(복수) → Are'),
   (2, 'There is/are', '재현 ✘ — Is there ~?의 대답은 Yes, there is. / No, there isn’t.'),
   (2, 'so 쓰임', "② so = '매우'(부사), 나머지는 '그래서'(접속사)"),
   (2, '-ing 쓰임', 'ⓐ following(다음 것)·ⓒ painting(그림)은 명사, 나머지는 과거진행형'),
   ([3, 4], '비교 추론', '③ Yena가 셋 중 가장 작다 ④ 남동생은 나보다 일찍 오지 않았다 (두 개 고르기)'),
   (5, '종합', "지훈 ✘ — a little은 '조금, 약간'(조금 더 크다)")]},
 {'id': 'm1jb-6a', 'title': '족보 OMR · [영어문법 공략] 중1 영어 6.Good for the Earth, Good for Us(01)_동아(윤정미) · 25문항', 'short': '영어문법 6과(01)', 'src': '족보닷컴 영어문법 공략 · 중1 영어 · 6.Good for the Earth, Good for Us(01)_동아(윤정미)',
  'key': [
   (3, 'to부정사', '(가) forgot to turn off(끄는 것을 잊다) (나) and 뒤 동사원형 turn off'),
   (4, 'to부정사', '④ 보어(꿈은 ~하는 것), 나머지는 want·plan·hope·decide의 목적어'),
   (5, '접속사 that', "⑤ ✘ — 주어 자리 that은 생략할 수 없음"),
   (4, '종합', '틀린 것 4개: Play→To play/Playing, his friends (are) kind, To make ~ is, enjoys cooking'),
   (4, '종합', '④ 옳음(today I didn’t 뒤 use ~ 생략) — 나머지: is getting, join, were, goes'),
   (3, 'to부정사', '보어 자리 to부정사 → Our dream is to keep the environment.'),
   (4, 'to부정사', '④ want to be ✓ — decide/hope + to, enjoy + -ing, like to study'),
   (3, '접속사 that', "Ⓐ think 뒤 접속사 that = ③ feels that — 나머지 지시대명사·지시형용사·부사"),
   (2, '종합', '맞는 설명 ⓑⓓ 2개 — ⓐ·ⓒ to 쓰임 다름(ⓒ 전치사), ⓔ in return, ⓕ 생략된 건 접속사 that'),
   ([2, 5], '생략', '생략 불가: ② needs to의 to, ⑤ show A to B의 전치사 to (두 개)'),
   (3, '배열', 'He wants to join the challenge.'),
   (4, 'to부정사', '옳은 것 (1)(2)(3)(4) 4개 — (5) suggested going, (6) hopes'),
   (4, 'to부정사', '보어 자리 → to become'),
   (5, '배열', 'The Earth is getting sicker and sicker. → 4번째 getting'),
   (4, '종합', '④ ✘ — 대명사 those가 아니라 points를 꾸미는 that → those points'),
   (2, '종합', '설명이 옳은 사람 고르기 → ②'),
   (3, '종합', '(A) want to save (B) 명령문 join (C) can + 동사원형 find'),
   (2, 'to부정사·that', '같은 역할끼리: A–D(목적어) / B–F(보어) / C–E(주어)'),
   (3, '종합', '지수·리사 설명 옳음 — 제니(ⓐ to는 전치사 아님 등)·로제(like=~처럼, 전치사) 틀림'),
   (2, '배열', 'I believe that you can do it. → 3번째 that, 6번째 do'),
   (1, '어휘·어법', '① lots of는 셀 수 있는·없는 명사 모두 — waste(셀 수 없음) 앞 가능'),
   (2, 'that 쓰임', '접속사 that(ⓐⓑⓓ) / 지시대명사 that(ⓒⓔ)'),
   (1, '종합', '(A) 동명사 주어 → is (B) looks + 형용사 perfect (C) 과거 got (D) Don’t you'),
   (4, '접속사 that', '④ 옳음 — that절 주어는 단수 취급(means, was), The news is, Her wish is'),
   (2, '종합', '설명이 틀린 사람 → ②(유나 등) — that절 시제 was, 주어 자리 that 생략 불가')]},
 {'id': 'm1jb-7a', 'title': '족보 OMR · [영어문법 공략] 중1 영어 7.Find Your Dream(01)_동아(윤정미) · 25문항', 'short': '영어문법 7과(01)', 'src': '족보닷컴 영어문법 공략 · 중1 영어 · 7.Find Your Dream(01)_동아(윤정미)',
  'key': [
   (4, 'to부정사', '④ want to make ✓ — be동사 빠짐·likes flying/to fly·병렬 fly·try making'),
   (3, '영작', "I'm going to use drones to capture their happy moments. (목적 to)"),
   (2, 'to부정사 부사적', '옳은 것 ⓐⓒ 2개 — ⓑ to receive, ⓓ so as to keep, ⓔ to hear'),
   (2, 'to부정사 부사적', '틀린 것 ⓑⓓ — ⓑ to hear, ⓓ in order to avoid'),
   (1, 'to부정사 부사적', '목적의 to = ① to calm him — 나머지 감정 원인·명사적·형용사 수식'),
   (1, '배열', 'Amy did homework before she watched TV. → 5번째 she'),
   (5, 'to부정사 쓰임', '옳게 설명한 사람: 수빈·다현·지훈'),
   (5, 'when', 'The doorbell rang when we were having dinner.'),
   (2, '시간 부사절', '알맞게 영작한 것 ⓐⓔ 2개'),
   (4, '시간 부사절', '옳은 것끼리 ④ — 부사절은 미래도 현재형(arrive·see), when 뒤 주어+동사'),
   (4, 'when 쓰임', "④는 의문사 when(언제), 나머지는 접속사(~할 때)"),
   (3, 'when', '뒤에 주어+동사가 오는 ③에 접속사 when'),
   (1, '시간 접속사', '(A) After (B) play(현재형) (C) When'),
   (2, 'after·before', '순서가 같은 것: A와 C'),
   (3, 'to부정사 부사적', '목적의 to와 같은 것 3개'),
   (3, '영작', '③ ✘ — before → after (촬영이 끝난 후에)'),
   (2, 'when', '빈칸 뒤 주어+동사 → 접속사 when'),
   (4, '종합', '어법상 틀린 문장 개수 → ④'),
   (4, 'during', 'While I was walking home = during my walk home'),
   (4, '배열', 'To sleep well, Tim drinks tea at night. → 세 번째 drinks'),
   (5, '시간 부사절', 'when he studies(미래도 현재형) → ⑤'),
   (3, 'after 쓰임', '<보기> 접속사 after = ③ when 접속사(뒤에 주어+동사)'),
   (4, 'after', '공통으로 after(~한 후에)'),
   (2, 'to부정사 부사적', '공통 to(~하기 위해) → ② to / To'),
   (1, 'after 쓰임', "① after는 전치사(뒤에 명사), 나머지는 접속사")]},
 {'id': 'm1jb-7b', 'title': '족보 OMR · [최다오답 공략] 중1 영어 7.Find Your Dream(01)_동아(윤정미) · 20문항', 'short': '최다오답 7과(01)', 'src': '족보닷컴 최다오답 공략 · 중1 영어 · 7.Find Your Dream(01)_동아(윤정미)',
  'key': [
   ([2, 5], '대화 내용', '② Lucy는 조종에는 관심 없음 ⑤ 둘 다 비행기 관련이지만 방식이 다름 (두 개 고르기)'),
   (2, '대화 흐름', 'ⓑ 패션에 관심 있다면서 hate(싫어하다)는 어색 → love/like'),
   (2, '짝 대화', '② 수학에 관심 있냐는 물음에 마술사가 되고 싶다는 건 어색'),
   (4, '영영풀이', 'ⓓ games = 축구·야구처럼 팀이 하는 활동'),
   (3, '대화 배열', '(C) 뭐 만들어? → (B) 피자와 파스타 → (A) 맛있어 보여, 관심 있어? → (D) 응, 요리사가 꿈'),
   (3, '어휘 (-or)', 'sensor는 사람이 아니라 감지 장치 (actor·visitor·director·inventor = ~하는 사람)'),
   (2, 'to부정사 목적', '목적은 We cleaned the room to welcome guests. 하나 → 1개'),
   ([2, 5], '시간 부사절', '② When Jiho is a pilot ⑤ she feels great (두 개 고르기)'),
   ([3, 4], 'to부정사 영작', '③ in order to solve ④ smart to pass(판단의 근거) (두 개 고르기)'),
   ([1, 5], '시간 부사절', '① when the rain stops로 고쳐야 함 ⑤ hopes to visit로 고쳐야 함 (두 개 고르기)'),
   (3, '어법 개수', 'ⓐ Before we go ⓓ the tour ends ⓔ to learn and enjoy → 3개'),
   ([3, 5], '영작', '③ Because ~, I read a lot. ⑤ I read a lot of books because ~ (두 개 고르기)'),
   (4, 'to부정사 부사적', '(B) smart to finish (E) 돈을 모은 것이 unlucky는 어색 → (B), (E)'),
   (4, '답할 수 없는 질문', 'Q2·Q4·Q5·Q8은 글에 없음 → 4개'),
   (5, '어법', '⑤ doing their best to help (동사가 두 번 ✘)'),
   (2, '빈칸 어휘', 'charge는 in charge of로만 — (A) 자리에 charge 하나만은 못 씀'),
   (2, '시간 접속사 after', 'A, and then B = After A, B → After we fly this airplane, we can try making one.'),
   ([2, 4], '내용 불일치', '② Jim은 주연 배우가 아니라 감독 ④ 결말 이야기는 없음 (두 개 고르기)'),
   ([1, 4], '답할 수 없는 질문', '① Chris 일의 가장 힘든 점 ④ 스토리텔링이 왜 중요한지 — 글에 없음 (두 개 고르기)'),
   ([2, 5], '내용 일치', '② 오래 훈련하고 돌봄 ⑤ 드론으로 행복한 순간을 포착 (두 개 고르기)')]},
]
tests = []
for S in SETS:
    items = []
    for n, (a, typ, why) in enumerate(S['key'], 1):
        multi = isinstance(a, list); A = [x - 1 for x in a] if multi else a - 1
        mark = ''.join(C[x] for x in A) if multi else C[A]
        exs = '정답 ▶ %s\n풀이 ▶ %s' % (mark, why)
        if S['id'] == 'm1jb-7b':   # 11/28 친절한 해설 (ex7b.py)
            from ex7b import EX
            core, notes, point = EX[n]; lab = ['· '] * 5 if n in (7, 11, 13, 14) else [c + ' ' for c in C]
            exs = '정답 ▶ %s\n핵심 ▶ %s\n%s\n포인트 ▶ %s' % (mark, core, '\n'.join(l + x for l, x in zip(lab, notes)), point)
        items.append({'n': n, 'src': typ, 'stem': '%d번%s' % (n, ' (%d개 고르기)' % len(A) if multi else ''), 'body': '', 'opts': list(C), 'en': False, 'ans': A,
                      'ex': exs, 'ctx': '', 'pts': 100 // len(S['key']), 'words': [], 'kos': []})
    tests.append({'id': S['id'], 'kind': 'exam', 'retry': 1, 'title': S['title'], 'short': S['short'], 'school': '중산중 1학년', 'minutes': 40, 'note': '문제는 종이 족보(%s)로 풀고, 여기엔 답만 입력해요.' % S['src'], 'items': items})
# 11/29 족보 6과 시험에 꼭 나오는 문제(01) — 서술형 5칸 포함, 친절한 해설 (ex6b.py)
from ex6b import KEY as K6, TYP as T6, W as W6, EX as E6
it6 = []
for n in range(1, 26):
    core, notes, point = E6[n]
    if n in W6:
        it6.append({'kind': 'write', 'n': '서술형 %d' % n, 'src': T6[n], 'stem': '%d번 (서술형)' % n, 'body': '', 'pts': 4, 'ctx': '', 'blanks': W6[n]['blanks'], 'model': W6[n]['model'],
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join('· ' + x for x in notes), point)})
        continue
    a = K6[n]; multi = isinstance(a, list); A = [x - 1 for x in a] if multi else a - 1
    mark = ''.join(C[x] for x in A) if multi else C[A]
    lab = ['· '] * 5 if n in (10, 12, 13, 21, 23, 24) else [c + ' ' for c in C]
    it6.append({'n': n, 'src': T6[n], 'stem': '%d번%s' % (n, ' (2개 고르기)' if multi else ''), 'body': '', 'opts': list(C), 'en': False, 'ans': A,
                'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': 4, 'words': [], 'kos': []})
t6 = {'id': 'm1jb-6b', 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [꼭 나오는 문제] 중1 영어 6.Good for the Earth, Good for Us_동아(윤정미) · 25문항', 'short': '꼭 나오는 6과', 'school': '중산중 1학년', 'minutes': 45,
      'note': '문제는 종이 족보(족보닷컴 꼭 나오는 문제 · 중1 영어 · 6.Good for the Earth, Good for Us_동아(윤정미))로 풀고, 여기엔 답만 입력해요. 서술형 4·9·17·18·25번은 영어로 직접 써요.', 'items': it6}
tests.insert([t['id'] for t in tests].index('m1jb-6a') + 1, t6)
# 11/29 족보 6과 최다오답 공략(01) 20문항 — 친절한 해설 (ex6c.py)
from ex6c import KEY as K7, TYP as T7, EX as E7, DOT as D7
it7 = []
for n in range(1, 21):
    core, notes, point = E7[n]; a = K7[n]; multi = isinstance(a, list); A = [x - 1 for x in a] if multi else a - 1
    lab = ['· '] * 5 if n in D7 else [c + ' ' for c in C]
    it7.append({'n': n, 'src': T7[n], 'stem': '%d번%s' % (n, ' (모두 고르기 · %d개)' % len(A) if multi else ''), 'body': '', 'opts': list(C), 'en': False, 'ans': A,
                'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': 5, 'words': [], 'kos': []})
tests.insert([t['id'] for t in tests].index('m1jb-6b') + 1, {'id': 'm1jb-6c', 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [최다오답 공략] 중1 영어 6.Good for the Earth, Good for Us(01)_동아(윤정미) · 20문항', 'short': '최다오답 6과(01)', 'school': '중산중 1학년', 'minutes': 40,
    'note': '문제는 종이 족보(족보닷컴 최다오답 공략 · 중1 영어 · 6.Good for the Earth, Good for Us(01)_동아(윤정미))로 풀고, 여기엔 답만 입력해요.', 'items': it7})
# 12/1 족보 5과 [시험에 꼭 나오는 문제] (ex5d.py) · 7과 [대단원평가](03) (ex7d.py) — 서술형 포함, 친절한 해설
def _mk(mod, N):
    out = []
    for n in range(1, N + 1):
        core, notes, point = mod.EX[n]
        if n in mod.W:
            out.append({'kind': 'write', 'n': '서술형 %d' % n, 'src': mod.TYP[n], 'stem': '%d번 (서술형)' % n, 'body': '', 'pts': sum(b['pts'] for b in mod.W[n]['blanks']), 'ctx': '', 'blanks': mod.W[n]['blanks'], 'model': mod.W[n]['model'], **({'dir': mod.W[n]['dir']} if 'dir' in mod.W[n] else {}),
                        'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join('· ' + x for x in notes), point)})
            continue
        a = mod.KEY[n]; multi = isinstance(a, list); A = [x - 1 for x in a] if multi else a - 1
        lab = ['· '] * 5 if n in mod.DOT else [c + ' ' for c in C]
        assert len(notes) == 5, (mod.__name__, n)
        out.append({'n': n, 'src': mod.TYP[n], 'stem': '%d번%s' % (n, ' (%d개 고르기)' % len(A) if multi else ''), 'body': '', 'opts': list(C), 'en': False, 'ans': A,
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': getattr(mod, 'MCP', 4), 'words': [], 'kos': []})
    assert abs(sum(i['pts'] for i in out) - 100) < 1e-9, (mod.__name__, sum(i['pts'] for i in out))
    return out
import ex5d, ex7d
tests.insert([t['id'] for t in tests].index('m1jb-5a') + 1, {'id': 'm1jb-5d', 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [꼭 나오는 문제] 중1 영어 5.Think like Sherlock Holmes!_동아(윤정미) · 25문항', 'short': '꼭 나오는 5과', 'school': '중산중 1학년', 'minutes': 45,
    'note': '문제는 종이 족보(족보닷컴 꼭 나오는 문제 · 중1 영어 · 5.Think like Sherlock Holmes!_동아(윤정미))로 풀고, 여기엔 답만 입력해요. 서술형 6·8·12번은 영어로 직접 써요.', 'items': _mk(ex5d, 25)})
tests.insert([t['id'] for t in tests].index('m1jb-7b') + 1, {'id': 'm1jb-7d', 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [대단원평가] 중1 영어 7.Find Your Dream(03)_동아(윤정미) · 25문항', 'short': '대단원평가 7과(03)', 'school': '중산중 1학년', 'minutes': 45,
    'note': '문제는 종이 족보(족보닷컴 대단원평가 · 중1 영어 · 7.Find Your Dream(03)_동아(윤정미))로 풀고, 여기엔 답만 입력해요. 서술형 22~25번은 영어로 직접 써요.', 'items': _mk(ex7d, 25)})
import exyz   # 12/3 2학기 기말 예상문제(중산중 대비 30문항 · 5·6·7과) — 맨 끝
tests.append({'id': 'm1jb-yz', 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [학교별 족보] 중산중 대비 중1 2026년 2학기 기말고사 대비 (5·6·7과) · 30문항', 'short': '중산중 대비 기말', 'school': '중산중 1학년', 'minutes': 45,
    'note': '문제는 종이 족보(족보닷컴 학교별 족보 · 중산중 대비 · 중1 2026년 2학기 기말고사 대비 · 영어)로 풀고, 여기엔 답만 입력해요. 7·18·23번은 2개 골라요. 서술형 14·28·29·30번은 직접 써요(28번 순서는 D-B-A-C처럼 써도 돼요).', 'items': _mk(exyz, 30)})
import exyz2   # 12/4 예상문제 2회(중산중 대비 29문항 · 7·8과) — 1회 바로 뒤
tests.append({'id': 'm1jb-yz2', 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [학교별 족보] 중산중 대비 중1 2026년 2학기 기말고사 대비 2회 (7·8과) · 29문항', 'short': '중산중 대비 기말 2회', 'school': '중산중 1학년', 'minutes': 45,
    'note': '문제는 종이 족보(족보닷컴 학교별 족보 · 중산중 대비 · 중1 2026년 2학기 기말고사 대비 2회 · 영어)로 풀고, 여기엔 답만 입력해요. 6·8·10·20번은 2개 골라요. 서술형 3·7·13·15·29번은 직접 써요(15번은 이름을 쉼표로: 지현, 태호처럼).', 'items': _mk(exyz2, 29)})
import exyz3   # 12/5 예상문제 3회(중산중 대비 30문항 · 5·6·7과) — 2회 바로 뒤
tests.append({'id': 'm1jb-yz3', 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [학교별 족보] 중산중 대비 중1 2026년 2학기 기말고사 대비 3회 (5·6·7과) · 30문항', 'short': '중산중 대비 기말 3회', 'school': '중산중 1학년', 'minutes': 45,
    'note': '문제는 종이 족보(족보닷컴 학교별 족보 · 2026년 예상 중산중학교(경기 고양시 일산동구) 1-2 기말 영어 · 동아 윤정미 · Q 3회)로 풀고, 여기엔 답만 입력해요. 6번은 2개 골라요. 서술형 4·20·24·25·27·29·30번은 직접 써요(20번 (1)은 ⓑ but, (2)는 (B)-(C)-(A)-(D)처럼 / 30번은 ⓒ, ⓓ, ⓕ처럼).', 'items': _mk(exyz3, 30)})
src = open(path, encoding='utf-8').read()
ids = [t['id'] for t in tests]
_old = re.search(r'/\* M1JB-TESTS.*?/\* /M1JB-TESTS \*/\n?', src, flags=re.S)   # 11/28: 제자리에서 바꿈(실전기출 탭 순서 유지)
_pre, _post = (src[:_old.start()], src[_old.end():]) if _old else (src.rstrip('\n') + '\n', '')
src = _pre.rstrip('\n') + '\n/* M1JB-TESTS: 족보 OMR 답만 입력 (gen/m1jb/build.py 로 만듦 · 손으로 고치지 말 것) */\nwindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return %s.indexOf(t.id) < 0; }).concat(%s);\n/* /M1JB-TESTS */\n' % (json.dumps(ids), json.dumps(tests, ensure_ascii=False)) + _post
open(path, 'w', encoding='utf-8').write(src)
print([(t['id'], len(t['items']), ''.join('W' if 'ans' not in i else C[i['ans']] if not isinstance(i['ans'], list) else '[' + ''.join(C[x] for x in i['ans']) + ']' for i in t['items'])) for t in tests])
