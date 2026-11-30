# 11/30 대진고2 3·4과 어휘 실전 중요도별 재학습 DAY (h2-ne-oh-L3 맨 끝, id vx*)
#  S급 = 반의어 함정 1순위(본문에 반의어를 넣으면 문맥이 확실히 틀어지는 낱말) · A급 = 본문에서 유의어로 바로 바꿔 쓰는 낱말 · B급 = 나머지(뜻·철자 확인)
#  근거: 1차 시험(10/2)에서 학교 어휘 프린트 유의어로 본문을 바꿔 쓰고, 반의어 하나를 끼워 '문맥상 적절하지 않은 것' / 네모 / 첫 글자 서술형으로 출제
import sys, json, re, random, html
sys.path.insert(0, '/home/claude/srcrepo/generators'); sys.path.insert(0, '/home/claude/srcrepo/gen/djfin')
from vocab import ALL, S as SRC
from swaps import SW
E = lambda s: html.escape(s, quote=False)
VV = {(v['L'], v['w']): v for v in ALL}
TXT = {3: [], 4: []}
for k in ['d1', 'd2', 'd3']: TXT[3] += [r[1] for r in SRC[k]['passage'] if len(r[1]) > 3]
for k in ['p1', 'p2', 'p3', 'p4']: TXT[4] += [r[1] for r in SRC[k]['passage'] if len(r[1]) > 3]
def rx(s): return re.compile(r'(?<![A-Za-z])' + re.escape(s) + r'(?![A-Za-z])')
ENT = []
for L, w, surf, sb, ss, ab, as_ in SW:
    sent = [s for s in TXT[L] if rx(surf).search(s)][0]
    assert len(rx(surf).findall(sent)) == 1, (w, sent)
    ENT.append(dict(L=L, w=w, surf=surf, sb=sb, ss=ss, ab=ab, as_=as_, sent=sent, v=VV[(L, w)]))
def sub(e, rep): return rx(e['surf']).sub(lambda m: rep, e['sent'], count=1)
POS = {'n': 'weakness method preference rate approach manufacturer element hazard material landfill transition maintenance life span perspective advocate',
       'adv': 'accidentally intentionally commonly potentially meanwhile ultimately',
       'adj': 'fair efficient uncomplicated significant complex obvious ideal challenging flawless accurate reasonable toxic alarming practical invaluable entire intense customized spare informed sustainable innovative neighboring differ conflict'}
def pos(e):
    for k, ws in POS.items():
        if e['w'] in ws.split() or (e['w'] == 'life span' and k == 'n'): return k
    return 'v'
def split(e):  # 밑줄 칠 본문 부분 u · 바꿀 말 o · 반의어 a (앞뒤 같은 말은 빼고)
    lead, c, tail = core(e); u = e['surf']; a = e['as_']
    if lead and u.startswith(lead): u = u[len(lead):]; a = a[len(lead):] if a and a.startswith(lead) else a; o = c
    else: o = lead + c if lead else c
    if tail and u.endswith(tail): u = u[:-len(tail)]
    else: o = o + tail
    if a and tail and a.endswith(tail): a = a[:-len(tail)]
    return u, o, a
def sub2(e, rep):
    u, o, a = split(e); return sub(e, e['surf'].replace(u, rep, 1))
# 첫 글자 칸: 유의어 표면형 중 '유의어 원형에서 온 부분'만 칸으로
PRE = ('more ', 'being ', 'an ', 'a ', 'order of ', 'had ', 'have it ', 'its ', 'several ', 'voting ', 'a more ')
def core(e):
    ss = e['ss']; lead = ''
    for p in sorted(PRE, key=len, reverse=True):
        if ss.startswith(p) and not e['sb'].startswith(p.strip()): lead, ss = p, ss[len(p):]; break
    tail = ''
    for t in (' the following', ' four things', ' parts', ' decisions', ' software', ' society'):
        if ss.endswith(t): ss, tail = ss[:-len(t)], t
    return lead, ss, tail
def mask(w): return ''.join(c if i == 0 else (' ' if c == ' ' else ('-' if c == '-' else '□')) for i, c in enumerate(w))
def U(s): return '<u>%s</u>' % E(s)
def info(v):
    s = '%s (%s)' % (v['w'], v['mean'])
    if v['syn']: s += '\n유의어 ▶ ' + ', '.join(v['syn'])
    if v['ant']: s += '\n반의어 ▶ ' + ', '.join(v['ant'])
    return s
rnd = random.Random(1130)
def vocab_step(es): return {'type': 'vocab', 'title': '단어장 (뜻 · 유의어 · 반의어)', 'quizN': len(es), 'items': [[e['v']['w'], e['v']['mean']] for e in es]}
def mc_step(es, pool):
    its = []
    for e in es:
        u, o_, a_ = split(e)
        others = [o for o in pool if o is not e and o['L'] == e['L'] and pos(o) != pos(e)]
        rnd.shuffle(others)
        wrong = ([a_] if a_ else []) + [split(o)[1] for o in others]
        wrong = list(dict.fromkeys(wrong))[:3]
        ex = '정답 ▶ %s\n이유: %s = %s (어휘 프린트 유의어)' % (o_, e['w'], e['sb'])
        if a_: ex += '\n함정 ▶ %s는 %s의 반의어 → 넣으면 문맥이 반대가 돼요' % (a_, e['w'])
        ex += '\n나머지 보기는 품사·뜻이 맞지 않아요'
        ex += '\n' + info(e['v'])
        its.append({'q': '<span class="en">%s</span><br><small>밑줄 친 말과 바꿔 쓸 수 있는 것은?</small>' % E(sub2(e, '\x00')).replace('\x00', U(u)),
                    'opts': [o_] + wrong, 'ex': ex})
    return {'type': 'mc', 'title': '본문 문장 · 바꿔 쓸 수 있는 말', 'guide': '교과서 본문 문장이에요. 밑줄 친 말 대신 쓸 수 있는 어휘 프린트 유의어를 고르세요.', 'items': its}
def pick_step(es):
    its = []
    for e in es:
        u, o, a = split(e)
        its.append({'s': sub2(e, '{%s|%s}' % (o, a)), 'ex': '%s ⭕ (= %s, 유의어) / %s ✘ (%s의 반의어 → 문맥과 반대)' % (o, e['w'], a, e['w'])})
    return {'type': 'pick', 'title': '네모 어휘 (유의어 vs 반의어)', 'guide': '본문을 유의어로 바꿔 쓴 문장이에요. 문맥에 맞는 낱말을 고르세요.', 'items': its}
TFP = [True, False, False, True, True, False, True, False, False, True]
def tf_step(es):
    its = []
    for i, e in enumerate(es):
        ok = TFP[i % len(TFP)]
        u, o, a = split(e)
        s = sub2(e, o if ok else a)
        ex = ('⭕ %s = %s (유의어) → 문맥에 맞아요' % (o, e['w'])) if ok else ('✘ %s는 %s의 반의어 → %s(으)로 써야 문맥에 맞아요' % (a, e['w'], o))
        its.append([s, ok, ex + '\n본문: ' + e['sent']])
    return {'type': 'tf', 'title': '문맥상 낱말이 알맞으면 T, 아니면 F', 'items': its}
def verb_step(es):
    its = []
    for e in es:
        lead, c, tail = core(e)
        blank = lead + '___' + tail
        s = sub(e, blank) + '  (본문: %s)' % e['surf']
        its.append({'s': s, 'v': mask(c), 'mask': mask(c), 'a': [c], 'ex': '정답 ▶ %s\n이유: %s = %s\n%s' % (c, e['w'], e['sb'], info(e['v']))})
    return {'type': 'verb', 'title': '첫 글자 보고 유의어 쓰기 (서술형 대비)', 'guide': '괄호 속 본문 낱말과 바꿔 쓸 수 있는 어휘 프린트 유의어를, 첫 글자와 네모칸 수에 맞게 쓰세요. 문맥에 맞는 형태(시제·복수 등)로!', 'free': True, 'ph': '유의어 쓰기', 'items': its}
def passage(es, title):
    rows = [['#', title, '']]
    for e in es:
        v = e['v']; r = v['mean']
        if v['syn']: r += ' | = ' + ', '.join(v['syn'])
        if v['ant']: r += ' | ↔ ' + ', '.join(v['ant'])
        rows.append(['', '%d과 %d. %s' % (v['L'], v['no'], v['w']), r])
    return rows
def day(id_, rng, story, es, kind):
    st = [vocab_step(es), mc_step(es, ENT)]
    if kind == 'S': st += [pick_step(es), tf_step(es)]
    st.append(verb_step(es))
    return {'id': id_, 'name': '', 'range': rng, 'story': story, 'passage': passage(es, rng), 'steps': st}
# B급: 문장 치환 없음 → 뜻·철자·유의어 보고 표제어
def bday(id_, rng, story, vs):
    st = [{'type': 'vocab', 'title': '단어장 (뜻 익히기)', 'quizN': len(vs), 'items': [[v['w'], v['mean']] for v in vs]},
          {'type': 'verb', 'title': '뜻 보고 철자 쓰기', 'guide': '우리말 뜻을 보고, 앞글자와 네모칸 수에 맞게 단어를 쓰세요.', 'free': True, 'ph': '단어 쓰기',
           'items': [{'s': '%s → ___' % v['mean'], 'v': mask(v['w']), 'mask': mask(v['w']), 'a': [v['w']], 'ex': '정답 ▶ ' + info(v)} for v in vs]}]
    sv = [v for v in vs if v['syn']]
    st.append({'type': 'verb', 'title': '유의어 보고 표제어 쓰기', 'guide': '유의어(=)를 보고 어휘 프린트 표제어를 쓰세요.', 'free': True, 'ph': '단어 쓰기',
               'items': [{'s': '= %s → ___' % ', '.join(v['syn']), 'v': mask(v['w']), 'mask': mask(v['w']), 'a': [v['w']], 'ex': '정답 ▶ ' + info(v)} for v in sv]})
    return {'id': id_, 'name': '', 'range': rng, 'story': story, 'passage': [['#', rng, '']] + [['', '%d과 %d. %s' % (v['L'], v['no'], v['w']), v['mean'] + (' | = ' + ', '.join(v['syn']) if v['syn'] else '') + (' | ↔ ' + ', '.join(v['ant']) if v['ant'] else '')] for v in vs], 'steps': st}
def half(L): n = (len(L) + 1) // 2; return L[:n], L[n:]
S3 = [e for e in ENT if e['L'] == 3 and e['as_']]; S4 = [e for e in ENT if e['L'] == 4 and e['as_']]
A3 = [e for e in ENT if e['L'] == 3 and not e['as_']]; A4 = [e for e in ENT if e['L'] == 4 and not e['as_']]
done = {(e['L'], e['w']) for e in ENT}; BV = [v for v in ALL if (v['L'], v['w']) not in done]
SS = 'S급 · 반의어 함정 1순위 — 시험에서 본문을 유의어로 바꿔 쓰고, 반의어를 하나 끼워 "문맥상 적절하지 않은 것"·네모로 내는 낱말'
AS = 'A급 · 유의어 치환 2순위 — 본문 낱말이 어휘 프린트 유의어로 바뀌어 나오고, 첫 글자 서술형으로도 나오는 낱말'
DAYS = []
for i, part in enumerate(half(S3)): DAYS.append(day('vxs3%d' % (i + 1), '어휘 실전 S급 · 3과 %s' % '①②'[i], SS, part, 'S'))
for i, part in enumerate(half(S4)): DAYS.append(day('vxs4%d' % (i + 1), '어휘 실전 S급 · 4과 %s' % '①②'[i], SS, part, 'S'))
for i, part in enumerate(half(A3)): DAYS.append(day('vxa3%d' % (i + 1), '어휘 실전 A급 · 3과 %s' % '①②'[i], AS, part, 'A'))
A4p = [A4[:10], A4[10:20], A4[20:]]
for i, part in enumerate(A4p): DAYS.append(day('vxa4%d' % (i + 1), '어휘 실전 A급 · 4과 %s' % '①②③'[i], AS, part, 'A'))
DAYS.append(bday('vxb', '어휘 실전 B급 · 3·4과', 'B급 · 기본 확인 — 뜻·철자·유의어만 확실히 (용어·고유한 표현이라 본문 치환은 드물어요)', BV))
if __name__ == '__main__':
    for d in DAYS: print(d['id'], d['range'], len(d['passage']) - 1, [s['type'] for s in d['steps']])
    if 'show' in sys.argv:
        for d in DAYS:
            for s in d['steps']:
                if s['type'] == 'mc':
                    for it in s['items']: print(re.sub('<[^>]+>', '', it['q'].split('<br>')[0])[:90], '||', it['opts'])
                if s['type'] == 'verb' and d['id'] != 'vxb':
                    for it in s['items']: print('  V', it['s'][:110], '=>', it['a'], it['mask'])

if 'emit' in sys.argv:
    import subprocess
    from gencommon import write
    path = '/home/claude/proj/data/h2-ne-oh-L3.js'
    PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % path]))
    NEW = [d['id'] for d in DAYS]
    PK['days'] = [d for d in PK['days'] if d['id'] not in NEW] + DAYS
    for i, d in enumerate(PK['days']): d['name'] = 'DAY %d' % (i + 1)
    src = open(path, encoding='utf-8').read(); head = src[:src.index('window.PKG')]
    tail = src[src.index('/* WRAPUP-TESTS'):]
    if '어휘 실전 중요도' not in head: head = head.rstrip('\n') + '\n/* 11/30: 3·4과 어휘 실전 중요도별(S·A·B) 재학습 DAY vx* 맨 끝 (gen/djfin/vdays.py) */\n'
    PK.pop('tests', None)
    write(PK, path, head)
    open(path, 'a', encoding='utf-8').write(tail)
    print('emit', len(PK['days']), [d['name'] + ' ' + d['range'] for d in PK['days'][-len(DAYS):]])
