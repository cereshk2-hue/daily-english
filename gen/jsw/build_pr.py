# 12/8 학교 프린트 적중문제 — 중산중1(prt1-1) · 중산중2(prt2-1) · 심학중1(prt3-1), 25문항 × 4점, 정답 문장 = 학교 프린트 문장(prt.py 대조). python3 build_pr.py [emit] [pdf]
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import paper as PP, pr1, pr2, pr3
C = PP.C
SETS = [('m1-donga-yoon-L6', 'prt1-1', '중산중1', '중산중학교', '1', '동아(윤정미) 5·6·7과 · 학교 문법 프린트 No.14·9·3', pr1.S),
        ('m2-donga-yoon-L7', 'prt2-1', '중산중2', '중산중학교', '2', '동아(윤정미) 7·8과 · 학교 학습지 문법(가주어·call·현재완료·-thing)·대화 표현', pr2.S),
        ('m1-chunjae-so-L6', 'prt3-1', '심학중1', '심학중학교', '1', '천재(소영순) 4·5·6과 · 학교 문법 프린트 + 6과 문법확인 + 12/4 추가 프린트', pr3.S)]
for U, tid, sch, school, g, sub, S in SETS:
    k = [x['ans'] for x in S]
    assert len(S) == 25 and sum(x['pts'] for x in S) == 100 and not any(k[i] == k[i + 1] for i in range(24)), tid
    print(tid, ' '.join(C[a] for a in k), [k.count(j) for j in range(5)])
def test_of(U, tid, sch, school, g, sub, S):
    return {'id': tid, 'kind': 'exam', 'retry': 1, 'title': '학교 프린트 적중 · %s (%s) · 25문항' % (sch, sub), 'short': '학교 프린트 적중', 'school': '%s %s학년' % (school[:-2], g), 'minutes': 40,
            'note': '학교 프린트를 꼼꼼히 안 봤을까 봐 만든 시험이에요. 정답 문장은 학교 프린트에 있는 문장 그대로예요. 종이로 풀고 여기엔 답만 입력해요.',
            'pmKind': '학교 프린트', 'pmLabel': '학교 프린트 적중',
            'items': [{'n': i, 'src': '', 'stem': '%d번' % i, 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': PP.ex_of(x), 'ctx': '', 'pts': x['pts'], 'words': [], 'kos': []} for i, x in enumerate(S, 1)]}
def meta(U, tid, sch, school, g, sub, S):
    return dict(title='학교 프린트 적중 시험', sub='영어과 %s학년 · %s' % (g, sub), school=school, grade='%s학년' % g, info='○ 총 25문항 : 선택형 25문항 (각 4점 = 100점) &nbsp;○ 시간 40분 &nbsp;○ 정답 문장은 모두 학교 프린트 문장입니다.')
if 'emit' in sys.argv:
    for s in SETS: PP.emit('/home/claude/proj/data/%s.js' % s[0], 'PRT-TESTS', '12/8 학교 프린트 적중 (gen/jsw/build_pr.py)', [test_of(*s)])
    print('emit ok')
if 'pdf' in sys.argv:
    for s in SETS: PP.pdf(meta(*s), s[6], '/home/claude/out/jsw/%s_학교프린트적중' % s[2], '%s 학교 프린트 적중' % s[2])
    print('pdf ok')
