# 12/01 저동고1 능률(민) 3·4과 기출 믹스 — 공통 도우미
import re
C = '①②③④⑤'
D5 = ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ']
A5 = ['(A)', '(B)', '(C)', '(D)', '(E)']
def U(m, s): return '%s<u>%s</u>' % (m, s)
def P(*ps): return ''.join('<p>%s</p>' % p for p in ps)
def BOX(s): return '<div class="sbox">%s</div>' % s
def M(src, stem, body, opts, ans, core, notes, point):
    assert len(opts) == 5 and len(set(opts)) == 5, (src, opts)
    assert len(notes) == 5, src
    return {'t': 'mc', 'src': src, 'stem': stem, 'body': body, 'opts': list(opts), 'ans': ans, 'core': core, 'notes': list(notes), 'point': point}
def mkex(x):
    core = x['core'].replace('{A}', C[x['ans']])
    return '핵심 ▶ ' + core + '\n' + '\n'.join((C[i] + (' ← 정답 · ' if i == x['ans'] else ' ') + x['notes'][i]) for i in range(5)) + '\n포인트 ▶ ' + x['point']
def vary(xs):
    """쉼표 생략·축약형을 정답으로 함께 받기"""
    out = []
    def add(s):
        s = re.sub(r'\s+', ' ', s).strip()
        if s and s not in out: out.append(s)
    for x in xs:
        add(x); add(x.replace(',', ''))
        for a, b in [("could not", "couldn't"), ("cannot", "can't"), ("do not", "don't"), ("did not", "didn't")]:
            if a in x: add(x.replace(a, b)); add(x.replace(a, b).replace(',', ''))
    return out
def W(src, stem, body, cond, blanks, model, ex):
    # blanks: (label, pts, [정답들])
    bl = [{'label': b[0], 'pts': b[1], 'ans': vary(b[2]), 'chk': []} for b in blanks]
    assert abs(sum(b['pts'] for b in bl) - 4) < 1e-9, src
    return {'t': 'write', 'src': src, 'stem': stem, 'body': body, 'cond': cond, 'blanks': bl, 'model': model, 'ex': ex}
def G(label, body, items): return {'t': 'group', 'label': label, 'body': body, 'items': items}
def S(item): return {'t': 'single', 'items': [item]}
