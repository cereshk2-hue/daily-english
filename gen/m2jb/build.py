# 11/27 중산중2 족보 OMR 답만 입력 (문제는 종이 족보, 앱엔 번호 + ①~⑤만) → m2-donga-yoon-L7 /* M2JB-TESTS */
# kind 'exam' → '실전기출' 탭, retry 1 (틀린 번호만 → 한 번 더 → 해설, 점수는 첫 제출)
# 정답: 족보 [정답](그림 속 원문자, pdf 6~8쪽을 그림으로 읽음) + 20문항 모두 직접 풀어 대조(일치). 해설은 짧게 내 말로
import json, re
path = '/home/claude/proj/data/m2-donga-yoon-L7.js'
C = '①②③④⑤'
SETS = [
 {'id': 'm2jb-7b', 'title': "족보 OMR · [최다오답 공략] 중2 영어 7.Let's Enjoy Festivals(02)_동아(윤정미) · 20문항", 'short': '최다오답 7과(02)', 'src': "족보닷컴 최다오답 공략 · 중2 영어 · 7.Let's Enjoy Festivals(02)_동아(윤정미)",
  'key': [
   ([1, 3], '대화 내용', '① 할머니 선물을 찾음 ③ 크지만 아주 가볍다고 함 (두 개 고르기)'),
   (5, '내용 이해', 'remember dead people = 세상을 떠난 가족·친구를 기억하기'),
   (1, '어법', '(A) call A B(5형식, as ✘) (B) hardly = 거의 ~않다 (C) can + 동사원형 enjoy'),
   (1, '가주어 it', 'To keep ~ is → It is important to keep ~ (형용사 important, to + 동사원형)'),
   (2, '대화 내용', '불꽃놀이는 저녁 7시 시작 — 아시아 나라는 중국·한국 둘뿐'),
   (4, '가목적어 it', '④만 that절 안의 가주어 it(it was worthwhile to ~), 나머지는 5형식 가목적어 it'),
   (4, '내용 이해', '이기고 지는 것보다 즐기는 것이 중요 → ④'),
   (3, '어법', 'ⓒ to remembering → to remember (to부정사)'),
   ([2, 4], '대화 추론', '② 월요일 시험 준비 ④ 도서관보다 집에서 공부가 좋다 (두 개 고르기)'),
   (4, '어법', '④ 여전히 틀림 — necessary는 for everyone, to 뒤 동사원형 follow'),
   (2, '대화 빈칸', '떡볶이가 더 좋은 이유 → 매운맛 음식을 가장 좋아한다'),
   (3, '내용 이해', '③ ✘ — fallas는 마지막 날 태워 없앰(계속 세워 두지 않음)'),
   (5, '말의 목적', '음식 축제에서 인도 셰프 Kumar의 요리 교실 소개'),
   (1, '빈칸', '순록보다 빨리 달리려 함 → 가능하냐고? 아니지만 상관없음'),
   (4, '내용 일치', '④ ✘ — 기둥 주변에서 전통 춤(민속 노래 ✘)'),
   (3, '어법', '(ㄷ) to drinking → to drink 가 올바른 수정'),
   (4, '대화 내용', '④ 세수를 몇 번 했는지는 나오지 않음'),
   (2, '5형식', 'call it the Midsummer festival = 목적어 + 목적격 보어 → ② named our new puppy Max'),
   (2, '어법', 'ⓒ to saving, ⓔ to finishing → 동사원형이어야 함 (2개)'),
   (4, '내용 일치', '④ ✘ — K-pop 공연 추가 요금은 나오지 않음')]},
 {'id': 'm2jb-8b', 'title': '족보 OMR · [최다오답 공략] 중2 영어 8.Time Travel(02)_동아(윤정미) · 20문항', 'short': '최다오답 8과(02)', 'src': '족보닷컴 최다오답 공략 · 중2 영어 · 8.Time Travel(02)_동아(윤정미)',
  'key': [
   (5, '-thing + 형용사', '⑤ heavy something → something heavy'),
   (5, '어법', "ⓔ didn't killed → didn't kill (did 뒤 동사원형)"),
   (2, '영작', 'Jinsu went to buy something warm for his sister to wear → of 필요 없음'),
   (5, '내용 이해', '10분 뒤 출발하는 기계가 있다고 함 → ⑤만 답할 수 있음'),
   (3, '현재완료', '가 버려서 지금 없음 = has gone to (결과)'),
   (4, '-thing + 형용사', 'ⓐT2 ⓑT0 ⓒF2(nothing special) ⓓT7 ⓔF6(something exciting) → 20276'),
   (5, '어법', 'ⓔ angrily → angry (명사 voice를 꾸미는 형용사)'),
   (1, '함축 의미', "'바보 아니에요' = 규칙을 지킬 수 있다고 자신함"),
   (3, '무관한 문장', '③ 타임머신이 SF에 자주 나온다는 일반 사실 → 흐름과 무관'),
   (4, '주제', '과거의 작은 실수(나비)가 바꾼 미래'),
   (5, '5형식', '⑤ kept everything organized = 목적어 + 목적격 보어, 나머지는 -thing/-one + 형용사(목적어)'),
   (2, '현재완료', '옳은 것 ㄱ·ㄹ 2개 — ㄴ seen, ㄷ eaten, ㅁ Have you'),
   (4, 'for/since', '④ five years(기간) → for, 나머지는 since'),
   (3, '배열', "I didn't find anything special in the box. → 네 번째 anything"),
   (1, '요약', '죽은 나비 때문에 미래가 바뀌어 충격(shocked) — future'),
   (4, '어법', '(A) since 2015 → has lived (B) anything warm (C) have never seen'),
   (4, '빈칸', 'have always wanted = 늘 ~하고 싶었다'),
   (3, '현재완료', 'just arrived = 완료 → ③ already finished'),
   (4, '내용 일치', 'ⓐ 100m 밖 T.rex ⓒ 겁에 질려 실수로 길을 벗어남 ⓔ 나가게 해 달라고 함'),
   (3, '영영풀이', 'returned(돌아왔다)의 풀이는 <보기>에 없음')]},
]
from ex78b import EX as E78, DOT as D78   # 11/30 친절한 해설
def exf(sid, n, why):
    if sid not in E78: return '풀이 ▶ ' + why
    core, notes, point = E78[sid][n]
    lab = ['· '] * 5 if n in D78[sid] else [c + ' ' for c in C]
    return '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point)
tests = []
for S in SETS:
    items = []
    for n, (a, typ, why) in enumerate(S['key'], 1):
        multi = isinstance(a, list); A = [x - 1 for x in a] if multi else a - 1
        mark = ''.join(C[x] for x in A) if multi else C[A]
        items.append({'n': n, 'src': typ, 'stem': '%d번%s' % (n, ' (%d개 고르기)' % len(A) if multi else ''), 'body': '', 'opts': list(C), 'en': False, 'ans': A,
                      'ex': exf(S['id'], n, why), 'ctx': '', 'pts': 5, 'words': [], 'kos': []})
    assert len(items) == 20
    tests.append({'id': S['id'], 'kind': 'exam', 'retry': 1, 'title': S['title'], 'short': S['short'], 'school': '중산중 2학년', 'minutes': 40, 'note': '문제는 종이 족보(%s)로 풀고, 여기엔 답만 입력해요.' % S['src'], 'items': items})
# 11/30 최다오답 공략 7과(03)·8과(03) — 친절한 해설 (ex78c.py), 8과(02) 바로 뒤
from ex78c import SET as S78C
for sid, (ttl, key, typ, dot, exd) in S78C.items():
    its = []
    for n in range(1, 21):
        core, notes, point = exd[n]; lab = ['· '] * 5 if n in dot else [c + ' ' for c in C]
        its.append({'n': n, 'src': typ[n], 'stem': '%d번' % n, 'body': '', 'opts': list(C), 'en': False, 'ans': key[n] - 1,
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': 5, 'words': [], 'kos': []})
    lno = ttl.split('.')[0]
    tests.append({'id': sid, 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [최다오답 공략] 중2 영어 %s · 20문항' % ttl, 'short': '최다오답 %s과(03)' % lno, 'school': '중산중 2학년', 'minutes': 40,
                  'note': '문제는 종이 족보(족보닷컴 최다오답 공략 · 중2 영어 · %s)로 풀고, 여기엔 답만 입력해요.' % ttl, 'items': its})
# 11/30 2학기 기말 예상문제(중산중 대비 29문항) — 서술형 4문항 포함, 친절한 해설 (exyz.py)
from exyz import KEY as KZ, TYP as TZ, W as WZ, EX as EZ, DOT as DZ
itz = []
for n in range(1, 30):
    core, notes, point = EZ[n]
    if n in WZ:
        itz.append({'kind': 'write', 'n': '서술형 %d' % n, 'src': TZ[n], 'stem': '%d번 (서술형)' % n, 'body': '', 'pts': WZ[n]['pts'], 'ctx': '', 'blanks': WZ[n]['blanks'], 'model': WZ[n]['model'],
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join('· ' + x for x in notes), point)})
        continue
    lab = ['· '] * 5 if n in DZ else [c + ' ' for c in C]
    itz.append({'n': n, 'src': TZ[n], 'stem': '%d번' % n, 'body': '', 'opts': list(C), 'en': False, 'ans': KZ[n] - 1,
                'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': 3, 'words': [], 'kos': []})
assert sum(i['pts'] for i in itz) == 100 and all(sum(b['pts'] for b in i['blanks']) == i['pts'] for i in itz if 'blanks' in i)
tests.append({'id': 'm2jb-yz', 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [학교별 족보] 중산중 대비 중2 2026년 2학기 기말고사 대비 (7·8과) · 29문항', 'short': '중산중 대비 기말', 'school': '중산중 2학년', 'minutes': 45,
              'note': '문제는 종이 족보(족보닷컴 학교별 족보 · 중산중 대비 · 중2 2026년 2학기 기말고사 대비 · 영어)로 풀고, 여기엔 답만 입력해요. 서술형 2·14·23·27번은 직접 써요(우리말 해석은 정해 둔 답과 다르면 선생님이 확인).', 'items': itz})
# 12/2 최상위 공략 7과(01)·8과(01) — 15문항(7점×10 + 6점×5), 친절한 해설 (ex78a.py), 맨 끝
from ex78a import SET as S78A
for sid, (ttl, key, typ, dot, exd, six) in S78A.items():
    its = []
    for n in range(1, 16):
        core, notes, point = exd[n]; lab = ['· '] * 5 if n in dot else [c + ' ' for c in C]
        assert len(notes) == 5
        its.append({'n': n, 'src': typ[n], 'stem': '%d번' % n, 'body': '', 'opts': list(C), 'en': False, 'ans': key[n] - 1,
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': 6 if n in six else 7, 'words': [], 'kos': []})
    assert sum(i['pts'] for i in its) == 100
    lno = ttl.split('.')[0]
    tests.append({'id': sid, 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [최상위 공략] 중2 영어 %s · 15문항' % ttl, 'short': '최상위 %s과(01)' % lno, 'school': '중산중 2학년', 'minutes': 30,
                  'note': '문제는 종이 족보(족보닷컴 최상위 공략 · 중2 영어 · %s)로 풀고, 여기엔 답만 입력해요.' % ttl, 'items': its})
# 12/3 학교 프린트 단원평가 7과·8과 확인문제 (exdp.py) — 25문항(선택 17×4 + 서술 8×4), 맨 끝
from exdp import SET as SDP
for sid, S in SDP.items():
    its = []
    for n in range(1, 26):
        core, notes, point = S['EX'][n]
        if n in S['W']:
            bl = [{'label': lab, 'pts': pt, 'ans': ans, 'chk': [], **({'review': True} if rv else {})} for lab, ans, rv, pt in S['W'][n]]
            its.append({'kind': 'write', 'n': '서술형 %d' % n, 'src': S['typ'][n], 'stem': '%d번 (서술형)' % n, 'body': '', 'pts': sum(b['pts'] for b in bl), 'ctx': '', 'blanks': bl, 'model': S['model'][n],
                        'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join('· ' + x for x in notes), point)})
            continue
        assert len(notes) == 5, (sid, n)
        its.append({'n': n, 'src': S['typ'][n], 'stem': '%d번' % n, 'body': '', 'opts': list(C), 'en': False, 'ans': S['key'][n] - 1,
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(c + ' ' + x for c, x in zip(C, notes)), point), 'ctx': '', 'pts': 4, 'words': [], 'kos': []})
    assert len(its) == 25 and sum(i['pts'] for i in its) == 100 and len(S['key']) + len(S['W']) == 25
    ws = ' · '.join(str(n) for n in sorted(S['W']))
    tests.append({'id': sid, 'kind': 'exam', 'retry': 1, 'title': '학교 프린트 확인문제 · 단원평가 %s · 25문항' % S['ttl'], 'short': '학교 단원평가 %s' % S['ttl'].split(' ')[0], 'school': '중산중 2학년', 'minutes': 40, 'pmKind': '학교 프린트', 'pmLabel': '단원평가 %s' % S['ttl'],
                  'note': '문제는 학교 학습노트의 단원평가 %s 쪽(종이)으로 다시 풀고, 여기엔 답만 입력해요. 서술형 %s번은 직접 써요. 틀린 번호만 알려 주고, 한 번 더 푼 뒤 해설이 열려요.' % (S['ttl'].split(' ')[0], ws), 'items': its})
# 12/4 최상위 공략 7과(02)·8과(02) — 15문항(7점×10 + 6점×5), 친절한 해설 (ex78d.py), 7과 6번은 정답 3개
from ex78d import SET as S78D
for sid, (ttl, key, typ, dot, exd, six) in S78D.items():
    its = []
    for n in range(1, 16):
        core, notes, point = exd[n]; lab = ['· '] * 5 if n in dot else [c + ' ' for c in C]
        assert len(notes) == 5
        multi = isinstance(key[n], list); A = [x - 1 for x in key[n]] if multi else key[n] - 1
        its.append({'n': n, 'src': typ[n], 'stem': '%d번%s' % (n, ' (%d개 고르기)' % len(A) if multi else ''), 'body': '', 'opts': list(C), 'en': False, 'ans': A,
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': 6 if n in six else 7, 'words': [], 'kos': []})
    assert sum(i['pts'] for i in its) == 100
    lno = ttl.split('.')[0]
    tests.append({'id': sid, 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [최상위 공략] 중2 영어 %s · 15문항' % ttl, 'short': '최상위 %s과(02)' % lno, 'school': '중산중 2학년', 'minutes': 30,
                  'note': '문제는 종이 족보(족보닷컴 최상위 공략 · 중2 영어 · %s)로 풀고, 여기엔 답만 입력해요.' % ttl, 'items': its})
src = open(path, encoding='utf-8').read()
src = re.sub(r'/\* M2JB-TESTS.*?/\* /M2JB-TESTS \*/\n?', '', src, flags=re.S)
ids = [t['id'] for t in tests]
src = src.rstrip('\n') + '\n/* M2JB-TESTS: 족보 OMR 답만 입력 (gen/m2jb/build.py 로 만듦 · 손으로 고치지 말 것) */\nwindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return %s.indexOf(t.id) < 0; }).concat(%s);\n/* /M2JB-TESTS */\n' % (json.dumps(ids), json.dumps(tests, ensure_ascii=False))
open(path, 'w', encoding='utf-8').write(src)
print([(t['id'], len(t['items']), ''.join('W' if 'ans' not in i else C[i['ans']] if not isinstance(i['ans'], list) else '[' + ''.join(C[x] for x in i['ans']) + ']' for i in t['items'])) for t in tests])
