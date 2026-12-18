# 12/17 예비고2 · 2026 3월 고2 학평 18~45 → proj/data/h2-mock-2603.js
# 지문 데이터: p1.py ~ p4.py 의 D 리스트(dict). 18번은 손으로 쓴 샘플을 같은 형식으로 옮김(p1.py).
import json, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
C = '①②③④⑤'
D = []
for m in ('p1', 'p2', 'p3', 'p4'):
    try: D += __import__(m).D
    except ModuleNotFoundError: pass
def js(x): return json.dumps(x, ensure_ascii=False)
from optko import OK
def optline(p, i):  # 12/18 영어 선지 + 해석을 이유 앞에
    k = OK.get(p['no'])
    if not k: return ''
    return '<span class="en"><b>%s</b></span><br><span style="color:#2563eb">%s</span><br>' % (p['qs'][0]['opts'][i], k[i])
def stp(s):
    s = dict(s); t = s.pop('type'); return "{ type: '%s', " % t + js(s)[1:]  # 보드 단계 수 세기(build.py 정규식)용
def day(p):
    no = p['no']; sents = p['sents']
    passage = [['#', '%s번 · %s' % (no, p['ty']), '']] + [['', e, k] for e, k in sents]
    vocab = {'type': 'vocab', 'title': '번호별 어휘 테스트', 'quizN': min(12, len(p['vocab'])), 'items': [[w, m, int(no.split('~')[0])] for w, m in p['vocab']]}
    body = p.get('qbody') or ' '.join(e for e, _ in sents)
    qs = []
    for q in p['qs']:
        qs.append({'q': q['stem'] + '<br><span class="en">' + q.get('body', body) + '</span>' if q.get('show', True) else q['stem'], 'opts': [C[i] + ' ' + o for i, o in enumerate(q['opts'])], 'keep': True, 'a': q['a'], 'ex': q['ex']})
    solve = {'type': 'mc', 'title': '지문 풀기', 'guide': '프린트로 푼 문항을 한 번 더 풀어 봐요. 답을 고르면 바로 해설이 나와요.', 'items': qs}
    marks = p.get('marks', {})
    para = []
    for i, (e, k) in enumerate(sents):
        m = marks.get(i)
        if m:
            tag, phrases, note = m; ee = e
            for ph, cls in phrases:
                assert ph in ee, (no, ph); ee = ee.replace(ph, '[[%s|%s]]' % (cls, ph), 1)
            para.append({'tag': tag, 'en': ee, 'ko': note or k})
        else: para.append({'en': e, 'ko': k})
    note = {'title': '%s번 해설' % no, 'para': para, 'chain': [{'k': k, 't': t} for k, t in p['chain']],
            'opts': [{'n': C[i], 'tag': t, 't': optline(p, i) + x} for i, (t, x) in enumerate(p['why'])], 'flow': p['flow']}
    ce, cut, ck, cw = p['crux']; plain = re.sub(r'\[\[[sv]\|(.+?)\]\]', r'\1', ce)
    assert any(plain == e for e, _ in sents) or plain in body, (no, 'crux not in passage', plain)
    note['crux'] = {'en': ce, 'cut': cut, 'ko': ck, 'why': cw}
    exp = {'type': 'note', 'title': '해설 · 왜 이게 답일까', 'guide': '형광 문장을 읽고, 화살표를 따라 단서 → 근거 → 정답으로 내려가요. 다 읽고 오답노트 뒷면을 채워요.', 'items': [note]}
    order = {'type': 'order', 'title': '흐름 순서 맞추기', 'guide': '한국말 카드를 글의 흐름대로 눌러요.', 'items': [{'ko': True, 'lines': p['order']}]}
    chk = {'type': 'mc', 'title': '이해 확인', 'guide': '같은 지문을 제대로 이해했는지 확인해요.', 'items': p['check']}
    for c in p['check']: assert len(set(c['opts'])) == len(c['opts']), (no, c['q'])
    rng = '%s번' % no
    return "  { id: 'm%s', name: 'DAY %s', range: '%s', story: %s, passage: %s,\n    steps: [%s] }" % (
        no.replace('~', '_'), no.split('~')[0], rng, js('%s %s · %s' % (no, p['ty'], p['story'])), js(passage), ',\n    '.join(stp(s) for s in (vocab, solve, exp, order, chk)))
HEAD = """/* 12/17 예비고2 학습방 · 2026년 3월 고2 전국연합학력평가 18~45번 (한 지문 = 하루, 41~42·43~45는 묶음)
   선생님: 모의고사는 프린트로 이미 풂 → 틀린 번호 DAY로 오답노트(뒷면 양식) 쓰기 전 준비 학습
   1) 번호별 어휘 테스트 2) 지문 풀기 3) 해설(형광 · 단서→근거→정답 화살표 말풍선 · 정답은 왜 이것뿐일까 · 처음/중간/끝 · 막힌 문장 S/V) 4) 한국말 흐름 순서 5) 이해 확인 5문항
   생성: gen/m2603/build.py (p1~p4.py) — 손으로 고치지 말 것 */
window.PKG = {
  id: 'h2-mock-2603',
  school: '고2 모의고사(2026년 3월 학평·예비고2)',
  unit: '18~45번',
  pick: true,
  title: 'March 2026 Mock Test',
  titleKo: '예비고2 · 2026년 3월 고2 학력평가 (틀린 번호 숙제)',
  exam: '모의고사',
  prose: true,
  teacherPhone: '',
  days: [
"""
out = HEAD + ',\n'.join(day(p) for p in D) + '\n  ]\n};\n'
open('/home/claude/proj/data/h2-mock-2603.js', 'w', encoding='utf-8').write(out)
print('days', len(D), [p['no'] for p in D], 'key', ''.join(C[q['a']] for p in D for q in p['qs']))
