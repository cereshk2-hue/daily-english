# 12/02 '이번 시험 세계관' STEP 1·2 확인 학습 → 데일리 학습 DAY (4지문씩)
#  STEP 1 내용 세계관: 한 줄 요약(영어 선지) + 흐름 단계의 본문 표현
#  STEP 2 문법·어휘 세계관: 꼭 알아야 할 문장(빈칸 고르기 / 뜻) + 헷갈리는 어휘(이 글에서의 뜻)
#  선지 = 영어, 해설 = 친절한 한글(핵심 / 선지별 / 포인트). mc 는 첫 선지가 정답(앱이 섞음)
#  python3 build.py [emit] [dump]
import sys, json, re, subprocess, importlib, hashlib
sys.path.insert(0, '/home/claude/srcrepo/print/js1cheat'); sys.path.insert(0, '/home/claude/srcrepo/gen/sgw'); sys.path.insert(0, '/home/claude/srcrepo/generators')
from gencommon import write
CIR = '①②③④⑤⑥⑦⑧'
def load(p): return json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % p]))
def plain(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()
def nrm(s): return re.sub(r'\s+', ' ', plain(s).replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')).lower()

def sections(days):   # '#' 머리 → 지문 줄 묶음
    out = {}
    for d in days:
        cur = None
        for l in d['passage']:
            if l[0] == '#':
                cur = l[1]; out[cur] = [l]
            elif cur: out[cur].append(l)
    return out

SCH = {
 'js1': dict(data='data', fe='flowen1', gw='gramw1', a='c1', unit='/home/claude/proj/data/h1-mock-2509.js', name='중산고1', pre='sgw',
             tb='9월 모고 + YBM 3과'),
 'ag1': dict(mod='ag1', unit='/home/claude/proj/data/h1-donga-lee-L3.js', name='안곡고1', pre='sgw'),
 'ag2': dict(mod='ag2', unit='/home/claude/proj/data/h2-mock-2609-angok.js', name='안곡고2', pre='sgw'),
 'jd1': dict(mod='jd1', unit='/home/claude/proj/data/h1-mock-2610-jeodong.js', name='저동고1', pre='sgw'),
 'dj2': dict(mod='dj2', unit='/home/claude/proj/data/h2-ne-oh-L3.js', name='대진고2', pre='sgw'),
 'js2': dict(data='data2', fe='flowen2', gw='gramw2', a='c2', unit='/home/claude/proj/data/h2-mock-2609-jungsan.js', name='중산고2', pre='sgw',
             tb='9월 모고 + 미래엔 4과', extra='/home/claude/proj/data/h2-mirae-kim-L4.js'),
}

def passage_for(no, SEC, DAYS, EXTRA):
    if no.startswith('3과') or no.startswith('4과'):
        src = {'3과 ❶❷': ('y1', DAYS), '3과 ❸': ('y2', DAYS), '3과 ❹❺': ('y3', DAYS), '4과 ❶~❹': ('d1', EXTRA), '4과 ❺❻': ('d2', EXTRA), '4과 ❼❽': ('d3', EXTRA)}[no]
        d = [x for x in src[1] if x['id'] == src[0]][0]
        lab = '본문 ' + no
        return lab, [['#', lab, '']] + [l for l in d['passage'] if l[0] != '#']
    key = '41~42' if no == '41·42' else no
    hit = [k for k in SEC if k.startswith(key + '번 · ') and '실제' not in k and '종합' not in k]
    assert hit, no
    lines = SEC[hit[0]]
    return key, lines

def wrow(o, w): return ('· %s → %s' if '✕' in w else '· %s ✕ %s') % (o, w)
def ex_fmt(core, rows, point):
    return '핵심 ▶ ' + core + '\n선지별 ▶\n' + '\n'.join(rows) + '\n포인트 ▶ ' + point

def build(key):
    S = SCH[key]
    if S.get('mod'):
        M = importlib.import_module(S['mod']); C, FE, G, A, R = M.C, M.FE, M.G, M.A, M.R
    else:
        M = None
        C = importlib.import_module(S['data']).C
        FE = importlib.import_module(S['fe']).FE
        G = importlib.import_module(S['gw']).G
        AM = importlib.import_module(S['a']); A = AM.A; R = AM.R
    PK = load(S['unit']); DAYS = PK['days']; EXTRA = load(S['extra'])['days'] if S.get('extra') else []
    UNITS = {}
    base = [d for d in DAYS if not d['id'].startswith(S['pre'])]
    SEC = sections(base)
    newdays = []
    for gi in range(0, len(C), 4):
        grp = C[gi:gi + 4]
        passage = []; st1 = []; st2 = []; labs = []
        for c in grp:
            no = c['no']; a = A[no]; g = G[no]; fe = FE[no]
            if M:   # 안곡: SRC_DAY = [day id | '단원:day id'] → 머리를 '<no>번 · 유형'(교과서는 '본문 <no>')으로 통일
                lines = []
                for spec in M.SRC_DAY[no]:
                    if ':' in spec:
                        un, di = spec.split(':')
                        if un not in UNITS: UNITS[un] = load('/home/claude/proj/data/%s.js' % un)['days']
                        dd = UNITS[un]
                    else: dd, di = DAYS, spec
                    d = [x for x in dd if x['id'] == di][0]
                    lines += [l for l in d['passage'] if l[0] != '#']
                n = ('본문 ' + no) if c['ty'] == '교과서' else no
                lines = [['#', n if c['ty'] == '교과서' else '%s번 · %s' % (no, c['ty']), '']] + lines
                if c['ty'] == '교과서': n = no
            else:
                n, lines = passage_for(no, SEC, DAYS, EXTRA)
            passage += lines; labs.append(no)
            ptxt = nrm(' '.join(l[1] for l in lines if l[0] != '#'))
            tag = '[%s] ' % (no + ('번' if no[0].isdigit() else ''))
            # ── STEP 1-a 한 줄 요약
            assert len(a['S']) == 3
            dot = lambda x: x.rstrip('.')
            right = dot(R[no]); so = [(dot(o), w) for o, w in a['S']]
            assert len(set([right] + [o for o, _ in so])) == 4
            rows = ['· %s ← 정답 · ◯ %s' % (right, plain(c['sum'][1]))] + [wrow(o, w) for o, w in so]
            st1.append({'q': tag + '이 글의 <b>한 줄 요약</b>으로 알맞은 것은?', 'opts': [right] + [o for o, w in so], 'n': n,
                        'ex': ex_fmt('✕ %s 아니고, ◯ %s' % (plain(c['sum'][0]), plain(c['sum'][1])), rows, '세계관 STEP 1 노란 칸 영어 한 줄: ' + plain(c['en']))})
            # ── STEP 1-b 흐름 단계의 본문 표현 (단계 하나, 지문마다 다르게)
            k = int(hashlib.md5(no.encode()).hexdigest(), 16) % len(fe)
            others = [j for j in range(len(fe)) if j != k]
            if len(others) < 3:   # 단계가 3개뿐인 지문: 같은 DAY 다른 지문 표현으로 채움
                pool = [(FE[x['no']][0], x['no']) for x in grp if x['no'] != no]
                extra_opts = pool[:3 - len(others)]
            else: extra_opts = []
            others = others[:3] if len(others) >= 3 else others
            opts = [fe[k]] + [fe[j] for j in others] + [o for o, _ in extra_opts]
            assert len(set(opts)) == 4, (no, opts)
            rows = ['· "%s" ← 정답 · 흐름 %s' % (fe[k], CIR[k])] + ['· "%s" ✕ 흐름 %s(%s)' % (fe[j], CIR[j], plain(c['flow'][j])) for j in others] + ['· "%s" ✕ 다른 지문(%s)' % (o, x) for o, x in extra_opts]
            st1.append({'q': tag + '흐름 <b>%s</b> 「%s」에 해당하는 본문 표현은?' % (CIR[k], plain(c['flow'][k])), 'opts': opts, 'n': n,
                        'ex': ex_fmt('흐름 %s = %s' % (CIR[k], plain(c['flow'][k])), rows, '흐름 전체: ' + ' → '.join('%s %s' % (CIR[j], plain(x)) for j, x in enumerate(c['flow'])))})
            # ── STEP 2-a 꼭 알아야 할 문장
            for (fl, sent, x, o, why), (ty, ops) in zip(g['s'], a['G']):
                assert len(ops) == 4 and len(set(p for p, _ in ops)) == 4, (no, ops)
                us = re.findall(r'<u>(.*?)</u>', sent)
                if ty == 'fill':
                    assert ops[0][0] == ' … '.join(us), (no, ops[0][0], us)
                    lab = iter('ABCDE')
                    body = re.sub(r'<u>.*?</u>', lambda m: '<b>( %s )</b>' % next(lab), sent)
                    q = '<span class="en">%s</span><br>%s빈칸에 들어갈 말로 알맞은 것은? (흐름%s)' % (body, tag, fl) + (' — (A) … (B) 차례' if len(us) > 1 else '')
                else:
                    q = '<span class="en">%s</span><br>%s밑줄 친 부분의 뜻(역할)으로 알맞은 것은? (흐름%s)' % (sent, tag, fl)
                rows = ['· %s ← 정답 · %s' % (ops[0][0], ops[0][1])] + [wrow(p, w) for p, w in ops[1:]]
                st2.append({'q': q, 'opts': [p for p, _ in ops], 'n': n, 'ex': ex_fmt(plain(o).lstrip('◯ ').strip(), rows, '왜 중요? ' + why)})
            # ── STEP 2-b 헷갈리는 어휘
            for (word, wx, wo), (snip, ops) in zip(g['v'][:2], a['V']):
                assert len(ops) == 4 and len(set(p for p, _ in ops)) == 4, (no, ops)
                assert snip.count('<u>') >= 1
                for part in re.split(r'\.\.\.', nrm(snip)):
                    part = part.strip(' ."')
                    assert not part or part in ptxt, (no, part)
                rows = ['· %s ← 정답 · %s' % ops[0]] + [wrow(p, w) for p, w in ops[1:]]
                st2.append({'q': '<span class="en">%s</span><br>%s밑줄 친 낱말(어구)이 <b>이 글에서</b> 쓰인 뜻은?' % (snip, tag), 'opts': [p for p, _ in ops], 'n': n,
                            'ex': ex_fmt('%s = 이 글에서 「%s」' % (word, plain(wo)), rows, '흔한 뜻 「%s」에 속지 말기! (STEP 2 세계관 어휘 칸)' % plain(wx))})
        rng = '·'.join(x for x in labs)
        did = '%s%d' % (S['pre'], gi // 4 + 1)
        newdays.append({'id': did, 'name': '', 'range': '세계관 %d · %s' % (gi // 4 + 1, rng.replace('3과 ', '3과').replace('4과 ', '4과')),
                        'story': '이번 시험 세계관 STEP 1·2 확인 · %s · 한 줄 요약·흐름 %d + 문장·어휘 %d' % (rng, len(st1), len(st2)), 'passage': passage,
                        'steps': [{'type': 'mc', 'title': 'STEP 1 내용 세계관', 'guide': '세계관 STEP 1(내용)을 공부한 뒤 풀어요. 한 줄 요약은 "A 아니고 B", 흐름은 단계마다 본문 영어 표현과 짝지어요. 선지는 영어, 해설은 꼭 읽기!', 'items': st1},
                                  {'type': 'mc', 'title': 'STEP 2 문법·어휘 세계관', 'guide': '세계관 STEP 2(문법·어휘)의 꼭 알아야 할 문장과 헷갈리는 어휘예요. 빈칸 자리의 문법, 이 글에서의 뜻을 골라요. 해설의 "왜 중요?"까지 읽기!', 'items': st2}]})
    return S, PK, newdays

def emit(S, newdays):
    # 기존 DAY 번호가 바뀌지 않게 파일 맨 끝 블록에서 days 에 붙인다 (SGW-DAYS 블록만 갈아 끼움)
    path = S['unit']; src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* SGW-DAYS.*?/\* /SGW-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = ('/* SGW-DAYS: 12/2 이번 시험 세계관 STEP 1·2 확인 DAY %s 맨 끝 (gen/sgw/build.py 로 만듦 · 손으로 고치지 말 것) */\n'
           '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return !/^sgw\\d+$/.test(d.id)}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1)});})();\n'
           '/* /SGW-DAYS */\n') % (' '.join(d['id'] for d in newdays), json.dumps(newdays, ensure_ascii=False))
    open(path, 'w', encoding='utf-8').write(src + blk)
    print('emit', path.split('/')[-1], [d['id'] for d in newdays])

if __name__ == '__main__':
    for key in [k for k in ('js1', 'js2', 'ag1', 'ag2', 'jd1', 'dj2') if k in sys.argv] or ['js1']:
        S, PK, nd = build(key)
        print(key, [(d['id'], d['range'], len(d['steps'][0]['items']), len(d['steps'][1]['items'])) for d in nd])
        if 'dump' in sys.argv:
            with open('/home/claude/work/sgw_%s.txt' % key, 'w') as f:
                for d in nd:
                    f.write('\n##### %s %s\n' % (d['id'], d['range']))
                    for st in d['steps']:
                        f.write('--- %s\n' % st['title'])
                        for it in st['items']: f.write('Q: %s\n  O: %s\n  EX: %s\n' % (plain(it['q'].replace('<br>', ' / ')), ' | '.join(it['opts']), it['ex'].replace('\n', ' ⏎ ')))
        if 'emit' in sys.argv: emit(S, nd)
