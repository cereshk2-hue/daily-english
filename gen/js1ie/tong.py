# 12/6 중산고1 DAY 83 문장 삽입 통합본 (it1, /* JS1INS-DAYS */): 시험범위 24지문 × 1문제 — 이미 검증된 삽입(최종 ie1~7, YBM y1~3) 중 지문마다 하나
import json, re, subprocess, sys
SRC = '/home/claude/proj/data/h1-mock-2509.js'
src = open(SRC, encoding='utf-8').read()
src = re.sub(r'\n?/\* JS1INS-DAYS.*?/\* /JS1INS-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
open('/tmp/js1_base.js', 'w', encoding='utf-8').write(src)
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/tmp/js1_base.js');process.stdout.write(JSON.stringify(window.PKG.days))"]))
D = {d['id']: d for d in P}
secs = []   # (지문 이름, 원문 줄들)
for did in ['d1', 'd2', 'd3', 'd4', 'd5', 'q32', 'q33', 'q34', 'q35', 'q36', 'q37', 'q38', 'q39', 'q40', 'q41', 'y1', 'y2', 'y3']:
    cur = None
    for r in D[did]['passage']:
        if r[0] == '#': cur = [r[1].split('·')[0].strip(), []]; secs.append(cur); continue
        if cur is None: cur = [{'y1': 'YBM 3과 ❶❷', 'y2': 'YBM 3과 ❸', 'y3': 'YBM 3과 ❹❺'}.get(did, did), []]; secs.append(cur)
        if not re.fullmatch(r'\s*[❶-❿]\s*', r[1]): cur[1].append(r[1].strip())
def items_of(did):
    return [it for s in D[did]['steps'] if s['type'] == 'insert' for it in s['items']]
cand = {}
for did in ['ie1', 'ie2', 'ie3', 'ie4', 'ie5', 'ie6', 'ie7', 'y1', 'y2', 'y3']:
    for it in items_of(did):
        sec = [s for s in secs if all(l.strip() in s[1] for l in it['lines'])]
        assert len(sec) == 1, (did, it['lines'][0][:40], [s[0] for s in sec])
        cand.setdefault(sec[0][0], []).append(it)
order = [s[0] for s in secs]
# 정답 위치(given)가 고르게: 후보가 적은 지문부터, 지금까지 가장 적게 나온 위치를 고름
cnt = {}; pick = {}
for nm in sorted(cand, key=lambda n: len(set(i['given'] for i in cand[n]))):
    best = min(cand[nm], key=lambda i: (cnt.get(i['given'], 0), -len(i['lines'])))
    pick[nm] = best; cnt[best['given']] = cnt.get(best['given'], 0) + 1
items = [pick[n] for n in order if n in pick]
print(len(items), [n for n in order if n not in pick])
key = [it['given'] for it in items]; print('정답 분포', {k: key.count(k) for k in sorted(set(key))})
day = {'id': 'it1', 'name': 'DAY 83', 'range': '문장 삽입 통합 · 시험범위 24지문 한 문제씩', 'story': '', 'passage': [['#', '문장 삽입 통합본 — 9월 모고 18~41번 + YBM 3과 ❶~❺, 지문마다 한 문제']],
       'steps': [{'type': 'insert', 'title': '문장 삽입 통합본 (24지문)', 'guide': '지문마다 한 문제! 주어진 문장의 연결어·지시어(This, They, However, Then…)가 가리키는 말을 찾아 앞뒤를 확인해요. 시험 전 마지막 점검.', 'items': items}]}
if 'emit' in sys.argv:
    src += '/* JS1INS-DAYS: 12/6 DAY 83 문장 삽입 통합본 (gen/js1ie/tong.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG;P.days=P.days.filter(function(d){return d.id!=="it1";}).concat([%s]);})();\n/* /JS1INS-DAYS */\n' % json.dumps(day, ensure_ascii=False)
    open(SRC, 'w', encoding='utf-8').write(src); print('emit ok')
