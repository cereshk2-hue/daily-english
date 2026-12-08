# 12/8 중산중1·2 Wrap-up (종이 OMR 고난도 유형) 20문항 × 2회씩 — 종이 + OMR.  python3 build.py [emit] [pdf]
import sys, os, re
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import paper as PP, s11, s12, s21, s22
C = PP.C
SETS = [('m1-donga-yoon-L6', 'jsw1-1', '1회', '중산중1', s11.S, '5·6·7과'), ('m1-donga-yoon-L6', 'jsw1-2', '2회', '중산중1', s12.S, '5·6·7과'),
        ('m2-donga-yoon-L7', 'jsw2-1', '1회', '중산중2', s21.S, '6·7·8과 + 외부지문'), ('m2-donga-yoon-L7', 'jsw2-2', '2회', '중산중2', s22.S, '6·7·8과 + 외부지문')]
for U, tid, nm, sch, S, rng in SETS:
    k = [x['ans'] for x in S]
    assert len(S) == 20 and sum(x['pts'] for x in S) == 100 and not any(k[i] == k[i + 1] for i in range(19)), tid
    print(tid, ' '.join(C[a] for a in k), [k.count(j) for j in range(5)])
def test_of(U, tid, nm, sch, S, rng):
    return {'id': tid, 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · %s 기말 Wrap-up %s (종이 시험에서 많이 틀리는 유형 · %s) · 20문항' % (sch, nm, rng), 'short': 'Wrap-up %s (많이 틀리는 유형)' % nm,
            'school': sch.replace('중산중', '중산중 ') + '학년', 'minutes': 40,
            'note': '종이 시험지로 풀고 여기엔 답만 입력해요. 그동안 종이 시험(족보·실전)에서 특히 어려워한 유형 — 개수형·어법·문장 삽입·순서·요약·쓰임 구별·표현 짝 — 위주로 새로 만든 마무리 세트예요.',
            'items': [{'n': i, 'src': '', 'stem': '%d번' % i, 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': PP.ex_of(x), 'ctx': '', 'pts': x['pts'], 'words': [], 'kos': []} for i, x in enumerate(S, 1)]}
def meta(U, tid, nm, sch, S, rng):
    g = sch[-1]
    return dict(title='2학기 기말고사 대비 Wrap-up %s' % nm, sub='영어과 %s학년 · 동아(윤정미) %s · 많이 틀리는 유형' % (g, rng), school='중산중학교', grade='%s학년' % g,
                info='○ 총 20문항 : 선택형 20문항 (각 5점 = 100점) &nbsp;○ 시간 40분 &nbsp;○ OMR 답안지에 표기하시오.')
if 'emit' in sys.argv:
    for U in ('m1-donga-yoon-L6', 'm2-donga-yoon-L7'):
        PP.emit('/home/claude/proj/data/%s.js' % U, 'JSW-TESTS', '12/8 중산중 Wrap-up 많이 틀리는 유형 (gen/jsw/build.py)', [test_of(*s) for s in SETS if s[0] == U])
    print('emit ok')
OUT = '/home/claude/out/jsw'
if 'pdf' in sys.argv or 'html' in sys.argv:
    os.makedirs(OUT, exist_ok=True)
    for s in SETS:
        if 'pdf' in sys.argv: PP.pdf(meta(*s), s[4], '%s/%s_Wrap-up_%s' % (OUT, s[3], s[2]), '%s 기말 Wrap-up %s' % (s[3], s[2]))
        else:
            for keyp, tag in ((False, '시험지'), (True, '정답해설')): open('%s/%s_Wrap-up_%s_%s.html' % (OUT, s[3], s[2], tag), 'w', encoding='utf-8').write(PP.paper(meta(*s), s[4], keyp))
    print('out ok')
