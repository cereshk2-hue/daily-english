# 11/30 안곡고2 모의고사 전체 '문장 순서 완벽 학습' DAY 16개 (대진고2 gen/djmock/order.py 방식)
# 지문 하나 = DAY 하나(om + 원래 DAY id), 한 문장 = 한 조각, 우리말 흐름 → 영어 순서. order 단계 tries 3(모두 맞혀야 100점, 3번 안에 못 하면 오답 학습)
# 범위: 9월 학평 24·29·30·34·38·41~42 / 10월 23·24·31·33·37·41~42 / 고3 6월 24·35·40·41~42 (기존 DAY 1~16 그대로)
import sys, json, subprocess
sys.path.insert(0, '/home/claude/srcrepo/generators')
from gencommon import write
path = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/proj/data/h2-mock-2609-angok.js'
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % path]))
SRC = [d for d in PK['days'] if d['id'][0] in 'qe' and not d['id'].startswith('om')]
assert len(SRC) == 16
TOPIC9 = {'q24': '주의력 문해력 교육', 'q29': '자본주의와 값싼 것들', 'q30': '친환경 구매 뒤의 도덕적 면허', 'q34': '매체가 가져오는 눈에 안 띄는 변화', 'q38': '밀도와 혼잡감의 구별', 'q41': '선택 설계(선택 구조)'}
days = []
for q in SRC:
    lines = [l[1] for l in q['passage'] if l[0] != '#']; assert len(lines) >= 5 and len(set(lines)) == len(lines), q['id']
    lab = ('9월 ' + q['range']) if q['id'].startswith('q') else q['range']
    topic = TOPIC9.get(q['id']) or q['story']
    days.append({'id': 'om' + q['id'], 'name': '', 'range': '모의고사 문장 순서 · %s' % lab,
                 'story': '모의고사 문장 순서 · %s · %s · 문장 %d개 전부 · 지문 하나를 순서대로 완성' % (lab, topic, len(lines)),
                 'passage': q['passage'],
                 'steps': [{'type': 'order', 'title': '모의고사 문장 순서', 'tries': 3,
                            'guide': "지문 하나를 한 판으로 완성해요(한 조각 = 한 문장, %d문장). 먼저 우리말 조각을 내용 흐름대로, 다음에 영어 조각을 본문 순서대로 놓아요. 연결어(However·Thus·For example)·지시어(this·such·it)·대명사가 단서예요. 모두 맞혀야 100점, 하나라도 틀리면 0점! 3번 안에 통과 못 하면 오답 학습을 하고 다시 도전해요." % len(lines),
                            'items': [{'lines': lines}]}]})
NEW = [d['id'] for d in days]
PK['days'] = [d for d in PK['days'] if d['id'] not in NEW] + days
for i, d in enumerate(PK['days']): d['name'] = 'DAY %d' % (i + 1)
src = open(path, encoding='utf-8').read(); head = src[:src.index('window.PKG')]
tail = src[src.index('/* WRAPUP-TESTS'):]
if '모고 문장 순서' not in head: head = head.rstrip('\n') + '\n/* 11/30: 모고 문장 순서 완벽 학습 DAY omq24~ome10 맨 끝 (gen/agorder/order.py) */\n'
PK.pop('tests', None)
write(PK, path, head)
open(path, 'a', encoding='utf-8').write(tail)
print([(d['name'], d['range'], len(d['steps'][0]['items'][0]['lines'])) for d in days])
