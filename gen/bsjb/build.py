# 11/30 발산중2 족보 OMR (문제는 종이 족보, 앱엔 답만 + 친절한 해설) → m2-visang-hwang-L7 맨 끝 /* BSJB-TESTS */ 블록
# 7.A Taste of the World(01)_비상(황종배) 최다오답 공략 20문항 — 정답: 족보 정답(6~10쪽) = 직접 푼 답 전부 일치. 해설은 내 말로
# 선생님: 해설지 PDF는 필요 없음, 아이들이 앱에서 보는 친절한 해설이면 됨
import json, re, sys
path = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/proj/data/m2-visang-hwang-L7.js'
C = '①②③④⑤'
SETS = []
SETS.append(('bsjb-7a', "7.A Taste of the World(01)_비상(황종배)", '최다오답 공략',
 {1: 2, 2: 5, 3: 4, 4: 1, 5: 4, 6: 1, 7: 1, 8: 3, 9: 1, 10: 2, 11: 2, 12: 1, 13: 5, 14: 3, 15: 4, 16: 5, 17: 2, 18: 2, 19: 1, 20: 1},
 {1: '빈칸', 2: '어법 설명', 3: '대화 요약', 4: '분위기', 5: '어법', 6: '답할 수 있는 질문', 7: '문맥 어휘', 8: '제목', 9: '빈칸 (A)(B)', 10: '대화 빈칸',
  11: '문장 삽입', 12: 'that 쓰임', 13: '대화 일치', 14: '무관한 문장', 15: '문장 전환', 16: '영영풀이', 17: '무관한 문장', 18: '어법 고치기', 19: '다의어 place', 20: '추론'},
 (7, 20),
 {1: ("전주 한옥마을은 너무 유명해서 ____ → so ~ that 뒤에는 '유명한 결과'가 와야 해요.",
      ["✘ 주민들이 조용한 도시로 이사 가고 싶어 한다 — 유명한 결과로 어색", "✔ 사계절 내내 많은 여행객이 찾아온다 (= 본문 many people visit there all year round)",
       "✘ 정부가 현대식 호텔을 지을 계획 — 한옥 체험 소개와 안 맞음", "✘ 방학에 전통 옷 만들기를 배운다 — 본문은 한복을 '입고' 사진 찍기", "✘ 건축가들이 매년 겨울 수리한다 — 근거 없음"],
      "so + 형용사 + that ~ : 너무 ~해서 …하다 (that 뒤 = 결과)"),
  2: ("ⓐ~ⓔ 설명 중 틀린 것 찾기.",
      ["✔ ⓐ to get = 앞의 명사 tradition을 꾸밈(형용사적 용법)", "✔ ⓑ than 뒤 making = 동명사", "✔ ⓒ about 뒤 spending = 동명사, spend time with ~와 시간을 보내다",
       "✔ ⓓ It(가주어) ~ to get(진주어)", "✘ ⓔ 의문문에서는 any가 맞아요. some으로 바꿀 필요 없음"],
      "긍정문 some / 부정문·의문문 any"),
  3: ("Lucy는 스페인 전통 쌀 '요리' 파에야를 만들고, 내일 친구들과 '나눠 먹을' 계획.",
      ["✘ pizza – sell", "✘ beverage(음료) – order", "✘ dessert(후식) – enjoy", "✔ dish(요리) – share(나누다)", "✘ ingredient(재료) – waste(낭비하다)"],
      "rice dish = 쌀 요리 / share it with ~ = ~와 나누다"),
  4: ("가족이 모여 김장을 하고 함께 시간을 보내는 이야기 → 따뜻한 분위기.",
      ["✔ 따뜻하고 다정한", "✘ 조용하고 우울한", "✘ 위험하고 무서운", "✘ 활기차고 경쟁적인 — 경쟁 이야기는 없음", "✘ 심각하고 긴장된"],
      "It is always good to get together. = 함께 모이는 건 늘 좋다"),
  5: ("다섯 문장의 어법을 확인해요.",
      ["✘ It is wise to ~ (be동사 뒤는 형용사, wisely ✘)", "✘ for + 목적격 → for him (his ✘)", "✘ that 뒤에 목적어 필요 → I cannot drink it",
       "✔ so interesting that I read it twice", "✘ polite(성격 형용사) → of her (for ✘)"],
      "성격 형용사(kind, polite, wise) → of + 사람 / so ~ that 뒤는 완전한 문장"),
  6: ("Susan은 친구들과 방금 김밥을 먹어서 핫도그는 나중에 먹겠다고 해요.",
      ["✔ 왜 나중에 먹으려 하나? → 방금 김밥을 먹어서", "✘ 친구들이 만든 간식 — 친구들과 김밥을 '먹음'", "✘ 냉장고 위치 — 안 나옴",
       "✘ 핫도그 개수 — 안 나옴", "✘ 아빠와 김밥을 먹은 사람 — 친구들과 먹음"],
      "Actually, I just had ~ = 사실 방금 ~를 먹었어(그래서 지금은 배불러)"),
  7: ("빵이 어깨를 덮을 만큼 '크고', 어깨에 올리면 '행운'을 가져온다고 믿어요.",
      ["ⓐ ✘ tiny(아주 작은) → big — 어깨를 덮으려면 커야 함", "ⓑ ✘ misfortune(불운) → good luck — 결혼식에 불운?",
       "ⓒ ✔ only from flour, salt, and water", "ⓓ ✔ 특별한 날엔 더 크게(bigger)", "ⓔ ✔ 모두 모여 돕는다(helps out)  ⇒ ⓐ, ⓑ = ①"],
      "so big that it covers her shoulder / brings good luck"),
  8: ("호커(노점상)들이 만든 호커 센터 — 다양한 음식, 낯선 사람과 친구가 됨 → 모두에게 열린 곳.",
      ["✘ 전통 아시아 음식 — 일부 내용", "✘ 인기 쇼핑센터 — 음식 센터", "✔ 호커 센터: 모두에게 열린 곳", "✘ 길거리 음식의 숨은 위험 — 반대 분위기",
       "✘ 중국 국수 요리법 — 음식 예시일 뿐"],
      "share the tables with strangers and end up becoming friends = 누구에게나 열려 있음"),
  9: ("(A) so ~ that(너무 ~해서) (B) It(가주어) ~ for + 사람 + to부정사(진주어).",
      ["✔ so – It", "✘ too ~ that ✘ (too ~ to) / This ✘", "✘ such + 부사 ✘ / That ✘", "✘ (B) that we search → 문장 구조가 깨짐", "✘ very ~ that ✘ / searching ✘"],
      "so + 형용사·부사 + that / 가주어는 It만"),
  10: ("빈칸 뒤 '베트남 문화 수업이 두 개 있어요' → 남자는 다른 나라 문화에 관심이 있어요.",
       ["✘ 외국에서 일자리 찾기", "✔ 우리나라 밖의 전통 탐구하기", "✘ 내 문화를 외국 학생에게 가르치기", "✘ 수입품 싸게 사기",
        "✘ 베트남 모자 만들기 — 아직 수업 소개 전이라 너무 구체적"],
       "I'm interested in -ing = ~에 관심이 있다 → 대답(Vietnamese culture classes)이 단서"),
  11: ("주어진 문장: 이 노점상들(These street vendors)이 호커 센터를 세웠다.",
       ["✘ ① 아직 노점상(hawkers)이 소개되기 전", "✔ ② Hawkers = 거리에서 음식 파는 사람 → These street vendors / 뒤 문장 These centers",
        "✘ ③ These centers가 이미 나온 뒤", "✘ ④ 친구들 이야기 중간", "✘ ⑤ 테이블 나누기 이야기 중간"],
       "These street vendors → 앞 문장 Hawkers(노점상) / 뒤 These centers → 주어진 문장의 hawker centers"),
  12: ("<보기> that = so ~ that의 that(결과를 나타내는 접속사).",
       ["✔ told me that ~ = 말한 내용(명사절 접속사) → 혼자 다름", "so delicious that ~ (결과)", "so scary that ~ (결과)", "so fast that ~ (결과)", "so loud that ~ (결과)"],
       "앞에 so + 형용사·부사가 있으면 결과의 that"),
  13: ("남자가 Steve Kim의 마술 쇼를 봄 → 여자도 본 적 있고 좋아함 → 둘 다 놀라워함.",
       ["✘ 남자가 연습 중 — 쇼를 '보는' 중", "✘ 여자는 본 적 없다 — 'Yes, I have.'", "✘ 별로 재미없다 — 'It is amazing.'",
        "✘ 손을 천천히 움직이는 가수 — 마술사, 손이 really fast", "✔ 두 사람 모두 놀라워함"],
       "Have you watched ~? → Yes, I have. = 본 적 있다"),
  14: ("빵을 함께 굽는 아제르바이잔 전통 이야기.",
       ["✔ (A) 빵 재료", "✔ (B) 매 끼니 먹고 특별한 날엔 크게", "✘ (C) 요즘 사람들은 빵보다 밥을 좋아한다 — 흐름과 무관", "✔ (D) 그래서 모두 모여 돕는다",
        "✔ (E) 함께 굽는 것이 공동체를 강하게 한다"],
       "무관한 문장 = 같은 단어(bread)를 쓰지만 이야기에서 벗어남"),
  15: ("눈이 너무 많이 와서 기차가 몇 시간 멈춰야 했다 = 폭설 때문에 기차가 멈췄다.",
       ["✘ too ~ to = 너무 ~해서 '멈출 수 없었다'(반대 뜻)", "✘ heavy(형용사) ✘ → heavily, 구조도 틀림", "✘ enough는 that과 짝이 아님",
        "✔ Because of the heavy snow, the trains were forced to stop ~", "✘ enough heavy ✘ → heavy enough"],
       "so ~ that(원인·결과) = because of + 명사(원인)"),
  16: ("영영풀이가 맞는지 하나씩.",
       ["✔ hungry = 음식이 필요한", "✔ anything = 어떤 것", "✔ wake up = 잠에서 깨다", "✔ bring = ~을 어떤 곳으로 가져오다",
        "✘ great(아주 좋은) ≠ '많은 사람이 좋아하는'(= popular)"],
       "popular = liked by many people / great = very good"),
  17: ("빵을 어깨에 올리는 결혼식 전통 이야기.",
       ["✔ ① 어깨 위의 것이 보이니?", "✘ ② 결혼식 날 전통 옷을 입는다 — 빵 이야기에서 벗어남", "✔ ③ 어깨를 덮을 만큼 크다", "✔ ④ 행운을 가져온다고 믿음",
        "✔ ⑤ 빵 재료"],
       "앞뒤 문장이 It(= flatbread)으로 이어지는지 확인"),
  18: ("significant(중요한)는 성격 형용사가 아니라 for + 사람.",
       ["✘ It is ~ to부정사 가주어 구문 맞음", "✔ of all young citizens → for all young citizens", "✘ participate in(~에 참여하다) in 필요",
        "✘ so that they can(~할 수 있도록) 맞음", "✘ 복수 citizens → their (its로 바꾸면 틀림)"],
       "important·significant·necessary → for + 사람 / kind·wise → of + 사람"),
  19: ("본문 place = 방문할 '장소, 곳'.",
       ["✔ 아름다운 장소", "✘ 주차할 '자리'", "✘ 1위(등수)", "✘ 원래 '자리(제자리)'", "✘ 자신의 '본분, 위치'"],
       "place: 장소 / 자리 / 순위 / 본분 — 문맥으로"),
  20: ("<보기> 중 글에서 추론할 수 있는 것만.",
       ["ⓐ ✔ 특별한 날 모두 모여 큰 빵을 굽는다", "ⓑ ✔ 함께 굽는 것이 공동체를 강하게 한다 = 이웃을 이어 줌", "ⓒ ✘ 혼자 구웠다 — 모두 모여 도움",
        "ⓓ ✘ 버리려고 올린다 — 행운을 위해", "⇒ ⓐ, ⓑ = ①"],
       "everyone ~ gets together and helps out ↔ all by herself(혼자)")}))
tests = []
for sid, ttl, series, key, typ, dot, exd in SETS:
    its = []
    for n in range(1, 21):
        core, notes, point = exd[n]; lab = ['· '] * 5 if n in dot else [c + ' ' for c in C]
        its.append({'n': n, 'src': typ[n], 'stem': '%d번' % n, 'body': '', 'opts': list(C), 'en': False, 'ans': key[n] - 1,
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': 5, 'words': [], 'kos': []})
    tests.append({'id': sid, 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [%s] 중2 영어 %s · 20문항' % (series, ttl), 'short': '%s 7과(01)' % series.split()[0], 'school': '발산중 2학년', 'minutes': 40,
                  'note': '문제는 종이 족보(족보닷컴 %s · 중2 영어 · %s)로 풀고, 여기엔 답만 입력해요.' % (series, ttl), 'items': its})
# 12/2 최상위 공략 7과(01)·8과(01) 15문항(7점×10 + 6점×5) — ex78s.py
from ex78s import SET as S78S
for sid, (ttl, key, typ, dot, exd, six) in S78S.items():
    its = []
    for n in range(1, 16):
        core, notes, point = exd[n]; lab = ['· '] * 5 if n in dot else [c + ' ' for c in C]
        assert len(notes) == 5
        its.append({'n': n, 'src': typ[n], 'stem': '%d번' % n, 'body': '', 'opts': list(C), 'en': False, 'ans': key[n] - 1,
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': 6 if n in six else 7, 'words': [], 'kos': []})
    assert sum(i['pts'] for i in its) == 100
    lno = ttl.split('.')[0]
    tests.append({'id': sid, 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [최상위 공략] 중2 영어 %s · 15문항' % ttl, 'short': '최상위 %s과(01)' % lno, 'school': '발산중 2학년', 'minutes': 30,
                  'note': '문제는 종이 족보(족보닷컴 최상위 공략 · 중2 영어 · %s)로 풀고, 여기엔 답만 입력해요.' % ttl, 'items': its})
# 12/2 학교별 족보 '발산중 대비' 2학기 기말 29문항 (서술형 4·19·26) — exyz.py
from exyz import KEY as KZ, TYP as TZ, W as WZ, EX as EZ, DOT as DZ
itz = []
for n in range(1, 30):
    core, notes, point = EZ[n]
    if n in WZ:
        itz.append({'kind': 'write', 'n': '서술형 %d' % n, 'src': TZ[n], 'stem': '%d번 (서술형)' % n, 'body': '', 'pts': WZ[n]['pts'], 'ctx': '', 'blanks': WZ[n]['blanks'], 'model': WZ[n]['model'],
                    'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join('· ' + x for x in notes if x), point), 'words': [], 'kos': []})
        continue
    lab = ['· '] * 5 if n in DZ else [c + ' ' for c in C]
    itz.append({'n': n, 'src': TZ[n], 'stem': '%d번' % n, 'body': '', 'opts': list(C), 'en': False, 'ans': KZ[n] - 1,
                'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, notes)), point), 'ctx': '', 'pts': 3, 'words': [], 'kos': []})
assert sum(i['pts'] for i in itz) == 100 and all(sum(b['pts'] for b in i['blanks']) == i['pts'] for i in itz if 'blanks' in i)
tests.append({'id': 'bsjb-yz', 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · [학교별 족보] 발산중 대비 중2 2026년 2학기 기말고사 대비 (7·8과) · 29문항', 'short': '발산중 대비 기말', 'school': '발산중 2학년', 'minutes': 45,
              'note': '문제는 종이 족보(족보닷컴 학교별 족보 · 발산중 대비 · 중2 2026년 2학기 기말고사 대비 · 영어)로 풀고, 여기엔 답만 입력해요. 서술형 4·19·26번은 직접 써요.', 'items': itz})
src = open(path, encoding='utf-8').read()
src = re.sub(r'/\* BSJB-TESTS.*?/\* /BSJB-TESTS \*/\n?', '', src, flags=re.S)
ids = [t['id'] for t in tests]
src = src.rstrip('\n') + '\n/* BSJB-TESTS: 족보 OMR 답만 입력 (gen/bsjb/build.py 로 만듦 · 손으로 고치지 말 것) */\nwindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return %s.indexOf(t.id) < 0; }).concat(%s);\n/* /BSJB-TESTS */\n' % (json.dumps(ids), json.dumps(tests, ensure_ascii=False))
open(path, 'w', encoding='utf-8').write(src)
print([(t['id'], ''.join('W' if 'ans' not in i else C[i['ans']] for i in t['items'])) for t in tests])
