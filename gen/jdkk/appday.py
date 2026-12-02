# 12/02 선생님: "꿰뚫기는 앱에서 하는 문제로 (OMR이 아니라)"
#  → 내용 꿰뚫기 시험 5세트(jd-kk3·kk4·kkm1~3, 25문항씩)를 앱 DAY로: 문제·지문·선지를 앱에서 보고 바로 풀기
#  mc keep(시험지와 같은 ①~⑤ 순서, 정답 a) · 해설 = 핵심/선지별/포인트(mkex) · 파일 맨 끝 /* KKT-DAYS */ 블록(기존 DAY 번호 불변)
#  python3 appday.py [emit]
import sys, json, re
sys.argv = [sys.argv[0]] + [a for a in sys.argv[1:] if a != 'emit'] if 'emit' not in sys.argv else [sys.argv[0], 'emit']
EMIT = 'emit' in sys.argv; sys.argv = [sys.argv[0]]
exec(open('/home/claude/srcrepo/gen/jdkk/build.py', encoding='utf-8').read().split('# ───── 시험지 ─────')[0])
DID = {'jd-kk3': 'kkt3', 'jd-kk4': 'kkt4', 'jd-kkm1': 'kktm1', 'jd-kkm2': 'kktm2', 'jd-kkm3': 'kktm3'}
PAS = {'jd-kk3': D3['d1']['passage'] + D3['d2']['passage'] + D3['d3']['passage'], 'jd-kk4': D3['l4a']['passage'] + D3['l4b']['passage'] + D3['l4c']['passage']}
for tid, keys in (('jd-kkm1', [20, 21, 22, 23, 24, 29]), ('jd-kkm2', [30, 31, 32, 33, 34, 35]), ('jd-kkm3', [36, 37, 38, 39, 40])):
    PAS[tid] = sum((DM['q%d' % n]['passage'] for n in keys), [])
def mkday(tid, name, groups, flat):
    items = []; no = 0
    for lab, body, its in groups:
        for x in its:
            no += 1
            stem = x['stem'].replace('윗글', '다음 글')
            q = '<b>%d. %s</b> <span class="gl">(%s)</span>%s<span class="exam-box en">%s</span>' % (no, stem, lab, x['body'], body)
            it = {'q': q, 'opts': list(x['opts']), 'keep': True, 'a': x['ans'], 'ex': mkex(x) + '\n출처 ▶ ' + lab + ' · 내용 꿰뚫기'}
            m = re.match(r'^(\d+)번$', lab)
            if m: it['n'] = int(m.group(1))
            items.append(it)
    assert no == 25 and all(0 <= it['a'] < 5 and len(it['opts']) == 5 for it in items)
    return {'id': DID[tid], 'name': '', 'range': '내용 꿰뚫기 실전 · %s' % name, 'story': '내용 꿰뚫기 25문항 · 앱에서 바로 풀기 (%s)' % name, 'passage': PAS[tid],
            'steps': [{'type': 'mc', 'title': '내용 꿰뚫기 실전 문항', 'guide': '선택지는 본문을 헷갈리는 어휘·숨은 뜻(이런 뜻도 있었어?)으로 바꿔 쓴 문장이에요. 지문을 꼼꼼히 읽고 고른 뒤 해설(핵심·선지별·포인트)을 꼭 읽어요.', 'items': items}]}
NEW = {}
for tid, name, groups, flat, path in BUILT: NEW.setdefault(path, []).append(mkday(tid, name, groups, flat))
for path, days in NEW.items(): print(path.split('/')[-1], [(d['id'], d['range'], len(d['steps'][0]['items'])) for d in days])
if EMIT:
    for path, days in NEW.items():
        src = open(path, encoding='utf-8').read()
        src = re.sub(r'\n?/\* KKT-DAYS.*?/\* /KKT-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
        blk = ('/* KKT-DAYS: 12/2 내용 꿰뚫기 실전을 앱 DAY로 %s 맨 끝 (gen/jdkk/appday.py 로 만듦 · 손으로 고치지 말 것) */\n'
               '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return !/^kkt/.test(d.id)}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1)});})();\n'
               '/* /KKT-DAYS */\n') % (' '.join(d['id'] for d in days), json.dumps(days, ensure_ascii=False))
        open(path, 'w', encoding='utf-8').write(src + blk)
        print('emit', path.split('/')[-1])
