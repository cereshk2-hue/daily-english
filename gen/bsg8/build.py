# 12/3 발산중2 8과 학교 문법 학습지 (Lesson 8 Grammar Practice · not only A but also B) → m2-visang-hwang-L7 꼬리 블록 /* BSG8-DAYS */
# 원본: work_src/bsg8/sheet.pdf (A 표 보고 완성 4 + 보기 1 · B 어색한 곳 고쳐 쓰기 4 · C 우리말 영작 4) + 교과서 8과 본문 2문장
# 같은 15문장을 DAY 3개에 걸쳐 형태만 바꿔 반복: ① 고르며 익히기 → ② 빈칸 쓰기 → ③ 통째로 외우기
# 학생 손글씨에서 보인 약점: 과거시제(was·saw 대신 is·see) · but only · is 빠뜨림 → 함정으로 반복
# 'but smart'(also 생략)는 문법상 가능해서 틀린 문장으로 쓰지 않음
import sys, json, re
path = '/home/claude/proj/data/m2-visang-hwang-L7.js'
# (태그, 영어, 우리말, 동사·단어 힌트, 빈칸에 들어갈 부분)
S = [
 ('보기', "Mike visited not only the museum but also the art gallery.", "Mike는 박물관뿐만 아니라 미술관도 방문했다.", "visit(과거), the museum, the art gallery"),
 ('A1', "Mike ate not only bibimbap but also bulgogi.", "Mike는 비빔밥뿐만 아니라 불고기도 먹었다.", "eat(과거), bibimbap, bulgogi"),
 ('A2', "Mike played not only basketball but also baseball.", "Mike는 농구뿐만 아니라 야구도 했다.", "play(과거), basketball, baseball"),
 ('A3', "Mike read not only Harry Potter but also The Lord of the Rings.", "Mike는 '해리 포터'뿐만 아니라 '반지의 제왕'도 읽었다.", "read(과거), Harry Potter, The Lord of the Rings"),
 ('A4', "Mike watched not only Avengers but also Star Wars.", "Mike는 '어벤져스'뿐만 아니라 '스타워즈'도 보았다.", "watch(과거), Avengers, Star Wars"),
 ('B1', "My dog, Max, is not only fast but also smart.", "내 개 Max는 빠를 뿐만 아니라 똑똑하다.", "be(현재), fast, smart"),
 ('B2', "She bought not only books but also magazines.", "그녀는 책뿐만 아니라 잡지도 샀다.", "buy(과거), books, magazines"),
 ('B3', "This song is not only popular but also meaningful.", "이 노래는 인기 있을 뿐만 아니라 의미도 있다.", "be(현재), popular, meaningful"),
 ('B4', "They not only visited the museum but also took pictures.", "그들은 박물관을 방문했을 뿐만 아니라 사진도 찍었다.", "visit the museum, take pictures (둘 다 과거)"),
 ('C1', "The weather was not only cold but also windy.", "날씨가 추울 뿐만 아니라 바람도 많이 불었다.", "be(과거), cold, windy"),
 ('C2', "We saw not only stars but also the moon.", "우리는 별들뿐만 아니라 달도 보았다.", "see(과거), stars, the moon"),
 ('C3', "They ate not only cake but also ice cream.", "그들은 케이크뿐만 아니라 아이스크림도 먹었다.", "eat(과거), cake, ice cream"),
 ('C4', "The building is not only big but also clean.", "그 빌딩은 클 뿐만 아니라 깨끗하다.", "be(현재), big, clean"),
 ('교과서', "For this race, you need not only strength but also teamwork.", "이 경주를 위해서, 여러분은 힘뿐만 아니라 팀워크도 필요합니다.", "need, strength, teamwork"),
 ('교과서', "This wild journey is not only exciting but also meaningful.", "이 야생의 여정은 흥미진진할 뿐만 아니라 의미도 있다.", "be(현재), exciting, meaningful"),
]
E = [s[1] for s in S]
# 주어 = 'not only' 앞 (B4는 They), 빈칸 = 주어 뒤 ~ 마침표 앞
def split(e):
    if e.startswith('They not only'): return 'They', e[5:-1]
    i = e.index(' not only'); j = e.rfind(' ', 0, i)   # 동사 한 단어 앞에서 자름
    return e[:j], e[j + 1:-1]
for e in E:
    a, b = split(e); assert a + ' ' + b + '.' == e, e
EXTRA = ["Yesterday, the weather was not only cold but also windy.", "Last night, we saw not only stars but also the moon.", "Last week, Mike watched not only Avengers but also Star Wars."]
OK = set(E + EXTRA)
fill = lambda s: re.sub(r'\{([^|}]*)\|[^}]*\}', r'\1', s)
# 학생이 실제로 쓴 C 답 → 함정 근거
P = [
 ("Mike visited not only the museum {but also|and also} the art gallery.", "not only A <b>but also</b> B (and also ✘)"),
 ("Mike ate not only bibimbap {but also|but only} bulgogi.", "but <b>also</b> (but only ✘ · 학습지에서 실제로 나온 실수!)"),
 ("Mike played {not only|not also} basketball but also baseball.", "<b>not only</b> A but also B"),
 ("Mike {read|readed} not only Harry Potter but also The Lord of the Rings.", "read – read – read (과거형도 read, 발음만 [레드])"),
 ("Mike watched not only Avengers {but also|also} Star Wars.", "but 빠뜨리면 ✘ → not only A <b>but also</b> B"),
 ("My dog, Max, is not only fast but also {smart|smartly}.", "A와 B는 같은 품사: fast(형용사) – smart(형용사)"),
 ("{She bought|She is bought} not only books but also magazines.", "그녀가 '샀다' → 능동 과거 bought"),
 ("This song {is not only|not only} popular but also meaningful.", "형용사 앞에 동사 is가 꼭 필요 (학습지 B3)"),
 ("They not only visited the museum but also {took|taking} pictures.", "동사끼리 병렬: visited – took (과거끼리)"),
 ("The weather was not only cold but also {windy|wind}.", "형용사끼리: cold – windy (wind는 명사)"),
 ("We saw not only stars but {also|only} the moon.", "but <b>also</b> (but only ✘)"),
 ("They ate not only cake {but also|and} ice cream.", "not only A <b>but also</b> B (and ✘)"),
 ("The building is not only big but also {clean|cleanly}.", "형용사끼리: big – clean"),
 ("For this race, you need not only {strength|strong} but also teamwork.", "명사끼리: strength – teamwork (strong은 형용사)"),
 ("This wild journey is not only exciting but also {meaningful|meaning}.", "형용사끼리: exciting – meaningful"),
 ("Yesterday, the weather {was|is} not only cold but also windy.", "Yesterday(어제) → 과거 was (학습지 C1 '불었다'도 과거!)"),
 ("Last night, we {saw|see} not only stars but also the moon.", "Last night(어젯밤) → 과거 saw (학습지 C2 '보았다'도 과거!)"),
 ("Last week, Mike {watched|watches} not only Avengers but also Star Wars.", "Last week(지난주) → 과거 watched"),
]
for s, _ in P: assert fill(s) in OK, s
ER = [
 ("[[She]] [[bought]] not only [[books]] [[also]] magazines.", 3, "but also", "but이 빠짐 → not only A <b>but also</b> B (학습지 B2)"),
 ("This [[song]] [[not only]] [[popular]] but also [[meaningful]].", 1, "is not only", "형용사 앞에 동사 is가 없음 (학습지 B3)"),
 ("They [[not only]] [[visited]] the museum [[and also]] [[took]] pictures.", 2, "but also", "and also ✘ → but also (학습지 B4)"),
 ("We [[saw]] [[not only]] stars [[but only]] [[the moon]].", 2, "but also", "but only ✘ → but also"),
 ("My dog, Max, [[is]] [[not only]] [[fast]] but also [[smartly]].", 3, "smart", "fast(형용사)와 짝 → smart"),
 ("They [[not only]] [[visited]] the museum [[but also]] [[taking]] pictures.", 3, "took", "visited와 짝 → 과거 took"),
 ("Yesterday, [[the weather]] [[is]] not only [[cold]] but also [[windy]].", 1, "was", "Yesterday → 과거 was"),
 ("Mike [[readed]] [[not only]] Harry Potter [[but also]] The Lord of the [[Rings]].", 0, "read", "read의 과거형은 read"),
]
for s, w, fx, _ in ER:
    assert len(re.findall(r'\[\[(.*?)\]\]', s)) == 4, s
    c = [0]
    def rp(m):
        c[0] += 1; return fx if c[0] - 1 == w else m.group(1)
    assert re.sub(r'\[\[(.*?)\]\]', rp, s) in OK, s
# ① 고르며 익히기
def ex(tag, e, k, more=''):
    return '핵심 ▶ %s\n해석 ▶ %s\n포인트 ▶ not only A but also B (A뿐만 아니라 B도) · A와 B는 같은 모양%s' % (e, k, more)
SC = lambda: [{'ko': k + ' (%s)' % t, 'en': e} for t, e, k, _ in S]
psg = [['#', '8과 학교 문법 학습지 · not only A but also B', ''], ['', 'not only A but also B = B as well as A', 'A뿐만 아니라 B도 · A와 B는 같은 품사·같은 시제 · 시제는 우리말 끝(~했다/~이다)을 보고!']] + [['', e, k + ' (' + t + ')'] for t, e, k, _ in S]
D1 = {'id': 'sg8a', 'name': '', 'range': '8과 학교 문법 학습지 ① 고르며 익히기', 'story': 'not only A but also B · 학교 학습지 A·B·C 전부 + 교과서 2문장 (15문장, DAY 3개에서 반복)', 'passage': psg, 'steps': [
  {'type': 'pick', 'title': '알맞은 것 고르기', 'guide': '알맞은 것을 고르세요. 학습지에서 실제로 나온 실수(but only · is 빠뜨림 · 현재시제)가 함정이에요.', 'items': [{'s': s, 'ex': e} for s, e in P]},
  {'type': 'error', 'title': '틀린 곳 찾기', 'guide': '어법상 틀린 곳을 고르세요. 학습지 B번과 같은 유형이에요.', 'items': [{'s': s, 'w': w, 'fix': f, 'ex': e} for s, w, f, e in ER]},
  {'type': 'scramble', 'title': '15문장 배열', 'guide': '우리말에 맞게 단어를 눌러 문장을 완성하세요. not only → but also 순서를 입으로 말하면서!', 'items': SC()},
]}
# ② 빈칸 쓰기 (동사부터 not only ~ but also ~ 까지 직접)
VB = []
for t, e, k, h in S:
    a, b = split(e)
    alts = [b]
    if t == 'C1': alts.append('was not only cold but also very windy')
    VB.append({'s': a + ' ___.', 'v': k + ' · ' + h, 'a': alts + [x + '.' for x in alts], 'ex': ex(t, e, k, ' · 시제는 우리말 끝을 보고 정해요')})
AW = [  # B as well as A 로 바꿔 쓰기 (A·B 순서가 바뀜)
 ("Mike ate ___.", "Mike ate not only bibimbap but also bulgogi.", "bulgogi as well as bibimbap"),
 ("Mike played ___.", "Mike played not only basketball but also baseball.", "baseball as well as basketball"),
 ("She bought ___.", "She bought not only books but also magazines.", "magazines as well as books"),
 ("They ate ___.", "They ate not only cake but also ice cream.", "ice cream as well as cake"),
 ("My dog, Max, is ___.", "My dog, Max, is not only fast but also smart.", "smart as well as fast"),
 ("For this race, you need ___.", "For this race, you need not only strength but also teamwork.", "teamwork as well as strength"),
]
for s, src, a in AW: assert src in E and src.startswith(s.split(' ___')[0] + ' not only'), s
D2 = {'id': 'sg8b', 'name': '', 'range': '8과 학교 문법 학습지 ② 빈칸 쓰기', 'story': '같은 15문장을 이번엔 직접 써요 · 동사 시제부터 not only ~ but also ~ 까지', 'passage': psg, 'steps': [
  {'type': 'verb', 'title': '빈칸 쓰기 (15문장)', 'ph': '동사부터 끝까지 쓰기', 'guide': '우리말과 단어를 보고 빈칸을 채우세요. 동사 시제(~했다 → 과거)부터 써야 해요. 마침표는 안 써도 돼요.', 'items': VB},
  {'type': 'verb', 'title': 'B as well as A로 바꿔 쓰기', 'ph': 'B as well as A', 'guide': 'not only A but also B = B as well as A. A와 B의 순서가 바뀌는 것 조심!',
   'items': [{'s': s, 'v': '= ' + src[len(s.split(' ___')[0]) + 1:-1] + ' → B as well as A', 'a': [a, a + '.'], 'ex': '핵심 ▶ %s\n= %s\n포인트 ▶ not only A but also B = B as well as A (뒤에 있던 B가 앞으로)' % (src, s.replace('___', a))} for s, src, a in AW]},
  {'type': 'error', 'title': '틀린 곳 찾기 (한 번 더)', 'guide': '①에서 풀었던 틀린 문장들이 다시 나와요. 이번엔 바로 찾아봐요!', 'items': [{'s': s, 'w': w, 'fix': f, 'ex': e} for s, w, f, e in ER]},
]}
# ③ 통째로 외우기
WS = []
for t, e, k, h in S:
    alts = [e]
    if t == 'C1': alts += ["The weather was not only cold but also very windy.", "It was not only cold but also windy.", "It was not only cold but also very windy."]
    if t == 'B1': alts += ["My dog Max is not only fast but also smart."]
    WS.append({'s': '___', 'v': k + ' · ' + re.sub(r'\s*\((과거|현재|둘 다 과거)\)', '', h), 'a': [x for a in alts for x in (a, a[:-1])], 'ex': ex(t, e, k, ' · 시제·but also·같은 품사 3가지 확인')})
D3 = {'id': 'sg8c', 'name': '', 'range': '8과 학교 문법 학습지 ③ 통째로 외우기', 'story': '15문장을 우리말만 보고 처음부터 끝까지 영작 · 틀린 문장은 오답 학습에서 맞힐 때까지 다시 나와요', 'passage': psg, 'steps': [
  {'type': 'verb', 'title': '통째로 영작 (15문장)', 'ph': '문장 전체 쓰기', 'guide': '우리말과 단어를 보고 문장 전체를 쓰세요. 이번엔 시제 힌트가 없어요 — 우리말 끝(~했다/~이다)을 보고 정해요. 대문자·마침표는 안 봐요. 시제 · but also · 같은 품사, 세 가지를 꼭 확인!', 'items': WS},
  {'type': 'scramble', 'title': '마지막 배열 확인', 'guide': '마지막으로 한 번 더! 소리 내어 읽으면서 배열하세요.', 'items': SC()},
]}
DAYS = [D1, D2, D3]
print([(d['id'], [len(s['items']) for s in d['steps']]) for d in DAYS])
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* BSG8-DAYS.*?/\* /BSG8-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = [d['id'] for d in DAYS]
    src += ('/* BSG8-DAYS: 12/3 8과 학교 문법 학습지 (not only A but also B) DAY %s 맨 끝 (gen/bsg8/build.py 로 만듦 · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return %s.indexOf(d.id)<0}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1)});})();\n'
            '/* /BSG8-DAYS */\n') % (' '.join(ids), json.dumps(DAYS, ensure_ascii=False), json.dumps(ids))
    open(path, 'w', encoding='utf-8').write(src); print('emit')
