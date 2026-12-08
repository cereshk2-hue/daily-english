# 12/8 중산중1·2 Wrap-up (종이 OMR 고난도 유형 위주) 공통 — 원문 대조·도우미
import re, json, subprocess
def _days(U): return json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.days))" % U]))
D1 = {d['id']: d for d in _days('m1-donga-yoon-L6')}; D2 = {d['id']: d for d in _days('m2-donga-yoon-L7')}; D3 = {d['id']: d for d in _days('m1-chunjae-so-L6')}
def lines(D, i): return [(r[0], r[1]) for r in D[i]['passage']]
SRC = re.sub(r'\s+', ' ', ' '.join(r[1] for D in (D1, D2, D3) for d in D.values() for r in (d.get('passage') or []) if isinstance(r, list) and len(r) > 1))
C = '①②③④⑤'
def chk(*ss):
    for s in ss:
        s = re.sub(r'[ⓐ-ⓔ] ', '', re.sub('<[^>]+>', '', s))
        for piece in re.split(r'\s*\(\s*[A-E①-⑤]\s*\)\s*', s):
            piece = piece.strip()
            if piece and piece not in SRC: raise SystemExit('NOT IN TEXT: ' + piece[:90])
def mark(text, reps):
    for a, b in reps:
        assert text.count(a) == 1, a
        text = text.replace(a, b)
    return text
U = lambda tag, w: '<u>%s %s</u>' % (tag, w)
BOX = lambda a, b: '<span class="bx">%s / %s</span>' % (a, b)
def Q(stem, opts, ans, core, notes, point, body='', table=None, cols=1, pts=5, g=None):
    assert len(opts) == 5 and len(set(opts)) == 5 and len(notes) == 5
    return dict(stem=stem, opts=opts, ans=ans, core=core, notes=notes, point=point, body=body, table=table, cols=cols, pts=pts, g=g)
def place(opts, notes, pos):
    o, n = list(opts), list(notes); a, an = o.pop(0), n.pop(0); o.insert(pos, a); n.insert(pos, an); return o, n, pos
def DLS(*pairs):
    chk(*[re.sub('^[①-⑤] ', '', l) for s, l in pairs if not s.startswith('!')]); return ''.join('<p class="dl"><b>%s</b> %s</p>' % (s.lstrip('!'), l) for s, l in pairs)
def DLG(D, i, start=None, stop=None):  # 데이터 대화 묶음 그대로 (#제목 기준)
    out, on = [], start is None
    for sp, tx in lines(D, i):
        if sp == '#':
            if start is not None: on = start in tx
            if stop and stop in tx: on = False
            continue
        if on: out.append('<p class="dl"><b>%s</b> %s</p>' % (sp, tx))
    return ''.join(out)
def P(*ss): chk(*ss); return ' '.join(ss)
CNT = lambda lo=1: ['%d개' % k for k in range(lo, lo + 5)]
SEQ = lambda ls: ''.join('<p class="dl">%s</p>' % l for l in ls)
GK = lambda *ls: '<div class="gk">%s</div>' % ''.join('<p>%s</p>' % l for l in ls)
GV = lambda *ls: '<div class="gv">%s</div>' % ''.join('<p>%s</p>' % l for l in ls)
