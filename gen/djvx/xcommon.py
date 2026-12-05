# 대진고2 2학기 2차(기말) 실전 시험지 공통 — 1차(10/2) 형식: 선택형 20문항 75점 + 논술형 5문항 25점
# 범위: 능률(오선영) 영어Ⅱ 3·4과 본문 + 2026 10월 고2 학평 20~24·29~42 (26 제외)
import re, html
C = '①②③④⑤'
PTS = [3.6, 3.9, 3.8, 3.7, 3.7, 3.8, 3.6, 3.7, 3.6, 3.8, 3.9, 3.7, 3.6, 3.9, 3.8, 3.7, 3.9, 3.6, 3.8, 3.9]
WPTS = [5, 4, 5, 5, 6]
assert abs(sum(PTS) - 75) < 1e-9, sum(PTS)
def U(s): return '<u>%s</u>' % s
def P(*ps): return ''.join('<p>%s</p>' % p for p in ps)
def BOX(s): return '<div class="sbox">%s</div>' % s
def M(src, stem, body, opts, ans, core, notes, point):
    assert len(opts) == 5 and len(set(opts)) == 5, (src, opts)
    assert len(notes) == 5
    ex = '핵심 ▶ ' + core + '\n' + '\n'.join((C[i] + (' ← 정답 · ' if i == ans else ' ') + notes[i]) for i in range(5)) + '\n포인트 ▶ ' + point
    return {'t': 'mc', 'src': src, 'stem': stem, 'body': body, 'opts': opts, 'ans': ans, 'ex': ex}
def G(label, body): return {'t': 'group', 'label': label, 'body': body}
def W(src, stem, body, cond, blanks, model, ex):
    # blanks: (label, pts, [정답], [확인], review)
    bl = [{'label': b[0], 'pts': b[1], 'ans': list(b[2]), 'chk': list(b[3]), 'review': bool(b[4])} for b in blanks]
    return {'t': 'write', 'src': src, 'stem': stem, 'body': body, 'cond': cond, 'blanks': bl, 'model': model, 'ex': ex}
def first(w): return w[0] + '_' * (len(w) - 1)
def check(items, key):
    mcs = [x for x in items if x['t'] == 'mc']; ws = [x for x in items if x['t'] == 'write']
    assert len(mcs) == 20 and len(ws) == 5, (len(mcs), len(ws))
    got = ''.join(C[x['ans']] for x in mcs)
    assert got == key, (got, key)
    for i, w in enumerate(ws):
        s = sum(b['pts'] for b in w['blanks']); assert abs(s - WPTS[i]) < 1e-9, (i, s)
    for x in mcs:
        for o in x['opts']: assert o.count('<u>') == o.count('</u>')
        assert x['body'].count('<u>') == x['body'].count('</u>'), x['src']
