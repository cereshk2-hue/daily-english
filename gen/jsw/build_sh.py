# 12/8 심학중1 족보 바탕 기말 예상 1·2회 (천재 소영순 4·5·6과) 20문항 × 5점 — 종이 + OMR.  python3 build_sh.py [emit] [pdf]
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import paper as PP, s31, s32
C = PP.C
SETS = [('m1sjw-1', '1회', s31.S), ('m1sjw-2', '2회', s32.S)]
for tid, nm, S in SETS:
    k = [x['ans'] for x in S]
    assert len(S) == 20 and sum(x['pts'] for x in S) == 100 and not any(k[i] == k[i + 1] for i in range(19)), tid
    print(tid, ' '.join(C[a] for a in k), [k.count(j) for j in range(5)])
def test_of(tid, nm, S):
    return {'id': tid, 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · 심학중1 기말 예상 %s (족보 유형 바탕 · 천재(소영순) 4·5·6과) · 20문항' % nm, 'short': '기말 예상 %s (족보 바탕)' % nm,
            'school': '심학중 1학년', 'minutes': 40, 'note': '종이 시험지로 풀고 여기엔 답만 입력해요. 그동안 푼 족보(최다오답·최상위·학교별 예상)에 나온 유형으로 새로 만든 예상문제예요.',
            'items': [{'n': i, 'src': '', 'stem': '%d번' % i, 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': PP.ex_of(x), 'ctx': '', 'pts': x['pts'], 'words': [], 'kos': []} for i, x in enumerate(S, 1)]}
M = lambda nm: dict(title='2학기 기말고사 예상문제 %s' % nm, sub='영어과 1학년 · 천재(소영순) 4·5·6과 · 족보 유형 바탕', school='심학중학교', grade='1학년', info='○ 총 20문항 : 선택형 20문항 (각 5점 = 100점) &nbsp;○ 시간 40분 &nbsp;○ OMR 답안지에 표기하시오.')
if 'emit' in sys.argv:
    PP.emit('/home/claude/proj/data/m1-chunjae-so-L6.js', 'M1SJW-TESTS', '12/8 심학중1 족보 바탕 기말 예상 1·2회 (gen/jsw/build_sh.py)', [test_of(*s) for s in SETS]); print('emit ok')
OUT = '/home/claude/out/jsw'
if 'pdf' in sys.argv:
    for tid, nm, S in SETS: PP.pdf(M(nm), S, '%s/심학중1_기말예상_%s' % (OUT, nm), '심학중1 기말 예상 %s' % nm)
    print('pdf ok')
