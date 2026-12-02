# 12/2 발산중2 외부지문 4 (Reading Material 4 · 레이디 제인 그레이) → m2-visang-hwang-L7 맨 끝 꼬리 블록 /* BSRM4-DAYS */
#  ex4  = 한 줄씩 완벽 학습 13단계 (ex3와 같은 구조)
#  ex4g = 어법·어휘 한 판 (24문장 전부 괄호, ex1~ex3g와 같은 gate)
#  hx4  = 고난도 (바꿔 쓴 T/F → 내용 다각도 → 빈칸 5곳 문장삽입, hx1~3과 같은 구조)
# 바꾼 문장이 원문과 같은지 전부 assert. 'python3 build.py emit' 으로 데이터 파일 맨 끝에 붙임
import sys, json, re
sys.path.insert(0, '/home/claude/srcrepo/gen/bsrm4')
from data import S, E, K, VOC, TITLE
path = '/home/claude/proj/data/m2-visang-hwang-L7.js'
FULL = ' '.join(E)
H4 = 'Reading Material 4'
fill = lambda s: re.sub(r'\{([^|}]*)\|[^}]*\}', r'\1', s)
def tfx(b, kor, ev, why):
    return '정답 %s\n문장 해석 ▶ %s\n본문 ▶ %s\n왜 %s일까? ▶ %s' % ('T ✔' if b else 'F ✘', kor, ev, 'T' if b else 'F', why)

# ───────── ex4 ─────────
P1 = [
 ("Although many people wish for this, it is not always {great|terrible}.", "Although(비록 ~이지만) → 앞 문장 '멋지지 않을까?'와 반대로 '항상 멋진(great) 것은 아니다'"),
 ("During Jane's lifetime, England was not {stable|unstable}.", "다음 문장: 가문들이 종교로 싸움 → 안정적이지(stable) 않았다"),
 ("The Catholic religion did not {allow|forbid} this.", "다음 문장 So Henry rejected → 이혼을 허락하지(allow) 않아서 가톨릭을 거부"),
 ("So Henry {rejected|accepted} the Catholic religion.", "다음 문장: 영국을 개신교 국가로 만듦 → 가톨릭을 거부했다(rejected)"),
 ("Edward was often {sick|healthy}, and he died at the age of fifteen.", "15살에 일찍 죽음 → 자주 아팠다(sick)"),
 ("In his will, he nominated Jane as his {successor|enemy}.", "다음 문장: 제인이 여왕으로 지명됨 → 후계자(successor)"),
 ("However, Mary had a lot of {support|anger} from powerful Catholic families.", "다음 문장: 대규모 군대를 일으킴 → 지지(support)"),
 ("Jane's supporters left her out of {fear|love}.", "메리의 대군 → 두려워서(out of fear) 떠남"),
 ("Jane was quickly {abandoned|supported} in nine days, and Mary was proclaimed queen.", "지지자들이 떠남 → 버림받았다(abandoned)"),
 ("At first, Mary did not want to {harm|help} Jane.", "At first(처음에는) ~ But … had no choice but to execute → 처음엔 해치고(harm) 싶지 않았다"),
 ("Mary had no choice but to {execute|forgive} Jane and her father.", "아버지가 맞서 싸움 → 처형할(execute) 수밖에 없었다 · 마지막 문장 '겨우 17살'"),
]
TF = [
 ("Lady Jane Grey was the queen of England for nine years.", False, "레이디 제인 그레이는 9년 동안 영국의 여왕이었다.", "a queen of England for only nine days", "9년(years)이 아니라 겨우 9일(days) → F. 숫자 함정!"),
 ("England was not stable during Jane's lifetime.", True, "제인이 살던 시대에 영국은 안정적이지 않았다.", "During Jane's lifetime, England was not stable.", "4번 문장 그대로 → T."),
 ("King Henry VIII was Jane's father.", False, "헨리 8세는 제인의 아버지였다.", "Jane's great uncle was King Henry VIII.", "아버지가 아니라 종조부(great uncle) → F."),
 ("The Catholic religion did not allow Henry to divorce his wife.", True, "가톨릭은 헨리가 아내와 이혼하는 것을 허락하지 않았다.", "The Catholic religion did not allow this.", "this = 헨리가 첫 번째 아내와 이혼하는 것 → T."),
 ("Henry made England a Catholic nation.", False, "헨리는 영국을 가톨릭 국가로 만들었다.", "He made England a Protestant nation.", "가톨릭(Catholic)이 아니라 개신교(Protestant) 국가 → F."),
 ("Edward VI died at the age of fifteen.", True, "에드워드 6세는 15살에 죽었다.", "he died at the age of fifteen", "13번 문장 → T. (제인은 17살)"),
 ("Mary was a Protestant.", False, "메리는 개신교도였다.", "Mary, his half-sister, was Catholic", "메리는 가톨릭(Catholic), 제인이 개신교도 → F."),
 ("Mary got a lot of support from powerful Catholic families.", True, "메리는 권력 있는 가톨릭 가문들로부터 많은 지지를 받았다.", "Mary had a lot of support from powerful Catholic families", "had support = got support → T."),
 ("Jane's supporters stayed with her until the end.", False, "제인의 지지자들은 끝까지 그녀 곁에 남았다.", "Jane's supporters left her out of fear.", "두려워서 그녀를 떠났다(left her) → F."),
 ("Jane was seventeen years old when she died.", True, "제인은 죽을 때 17살이었다.", "Jane was only seventeen years old.", "처형된 뒤 마지막 문장 '겨우 17살이었다' → T."),
]
MC1 = [
 {"n": H4, "box": [H4], "q": "글의 내용과 일치하지 <u>않는</u> 것은?",
  "opts": ["Mary planned to kill Jane from the very beginning.", "Henry VIII rejected the Catholic religion.", "Edward VI was raised Protestant.",
           "Mary was Edward's half-sister.", "Jane's father fought against Mary's army."],
  "ex": "핵심 ▶ At first, Mary did not want to harm Jane. → 처음부터 죽이려 한 게 아님\n포인트 ▶ At first(처음에는) = 나중에 생각이 바뀜 · from the very beginning(처음부터)과 반대",
  "per": [["메리는 처음부터 제인을 죽이려고 계획했다.", "At first, Mary did not want to harm Jane.", "불일치 → 처음엔 해치고 싶지 않았음"],
          ["헨리 8세는 가톨릭을 거부했다.", "So Henry rejected the Catholic religion.", "일치"],
          ["에드워드 6세는 개신교도로 길러졌다.", "Edward VI, was raised Protestant", "일치"],
          ["메리는 에드워드의 이복 누나였다.", "Mary, his half-sister", "일치 (his = Edward)"],
          ["제인의 아버지는 메리의 군대에 맞서 싸웠다.", "Jane's father fought against Queen Mary's army", "일치"]]},
 {"n": H4, "box": [H4], "q": "글의 내용으로 보아 빈칸에 들어갈 말로 알맞은 것은?<br><b>One reason Edward chose Jane as his successor was that ________________.</b>",
  "opts": ["Jane was a Protestant, while Mary was Catholic", "Jane was older than Mary", "Mary did not want to be queen", "Jane had a large army", "Mary was often sick"],
  "ex": "핵심 ▶ One reason for this was that Mary, his half-sister, was Catholic, while Jane was a Protestant.\n포인트 ▶ this = 에드워드가 제인을 후계자로 지명한 것 · nominated = chose",
  "per": [["제인은 개신교도였고 메리는 가톨릭 신자였다", "while Jane was a Protestant", "일치"],
          ["제인이 메리보다 나이가 많았다", "One reason for this was that", "본문에 없음"],
          ["메리가 여왕이 되기를 원하지 않았다", "She was able to raise a large army.", "본문에 없음 → 오히려 군대를 일으킴"],
          ["제인에게 대군이 있었다", "She was able to raise a large army.", "불일치 → 대군은 메리"],
          ["메리가 자주 아팠다", "Edward was often sick", "불일치 → 자주 아픈 건 에드워드"]]},
]
P2 = [
 ("Wouldn't it be great {to be|be} a queen or king?", "가주어 it – 진주어 to부정사 → to be"),
 ("{Although|Despite} many people wish for this, it is not always great.", "뒤에 주어 + 동사(many people wish) → 접속사 Although (Despite + 명사)"),
 ("Although many people {wish|wishes} for this, it is not always great.", "주어 many people(복수) → wish"),
 ("{During|While} Jane's lifetime, England was not stable.", "뒤에 명사(Jane's lifetime) → 전치사 During (while + 주어 + 동사)"),
 ("Powerful families {fought|fighted} one another over religion.", "fight – fought – fought"),
 ("Henry wanted {to divorce|divorcing} his first wife.", "want + to부정사"),
 ("Henry wanted to {divorce|divorce with} his first wife.", "divorce + 목적어 (divorce with ✘)"),
 ("He made England {a Protestant nation|to a Protestant nation}.", "5형식 make + 목적어 + 명사 보어 (to ✘)"),
 ("Henry's only son, Edward VI, {was raised|raised} Protestant.", "에드워드가 '길러진' 것 → 수동태 was raised"),
 ("Edward was often sick, and he {died|was died} at the age of fifteen.", "die는 자동사 → 수동태 ✘ → died"),
 ("One reason for this was {that|what} Mary, his half-sister, was Catholic, while Jane was a Protestant.", "뒤가 완전한 문장 → 보어 that절 (what ✘)"),
 ("Jane was named queen {instead of|instead} Mary.", "instead of + 명사: ~ 대신에"),
 ("She was able {to raise|raising} a large army.", "be able + to부정사"),
 ("She was able to {raise|rise} a large army.", "목적어 a large army → 타동사 raise (rise는 자동사 '오르다')"),
 ("Jane was quickly {abandoned|abandoning} in nine days, and Mary was proclaimed queen.", "제인이 '버림받은' 것 → 수동태 was abandoned"),
 ("Jane was quickly abandoned in nine days, and Mary {was proclaimed|proclaimed} queen.", "메리가 여왕으로 '선포된' 것 → 수동태 was proclaimed"),
 ("At first, Mary did not want {to harm|harming} Jane.", "want + to부정사"),
 ("Mary had no choice but {to execute|executing} Jane and her father.", "have no choice but + to부정사: ~할 수밖에 없다"),
]
VB = [
 ("Powerful families ___ one another over religion.", "fight", ["fought"], "fight – fought – fought"),
 ("Henry wanted ___ his first wife.", "divorce", ["to divorce"], "want + to부정사"),
 ("So Henry ___ the Catholic religion.", "reject", ["rejected"], "과거 이야기 → rejected"),
 ("He ___ England a Protestant nation.", "make", ["made"], "make – made – made"),
 ("Henry's only son, Edward VI, was ___ Protestant.", "raise", ["raised"], "was + 과거분사 (수동태)"),
 ("When Henry died, Edward ___ king.", "become", ["became"], "become – became – become"),
 ("Jane's supporters ___ her out of fear.", "leave", ["left"], "leave – left – left"),
 ("Jane was quickly ___ in nine days, and Mary was proclaimed queen.", "abandon", ["abandoned"], "was + 과거분사 (버림받았다)"),
 ("But Jane's father ___ against Queen Mary's army.", "fight", ["fought"], "fight against: ~에 맞서 싸우다"),
 ("Mary had no choice but ___ Jane and her father.", "execute", ["to execute"], "have no choice but + to부정사"),
]
ER = [
 ("[[Although]] many people [[wishes]] [[for]] this, it [[is]] not always great.", 1, "wish", "주어 many people(복수) → wish"),
 ("[[Henry]] [[wanted]] [[divorcing]] his [[first]] wife.", 2, "to divorce", "want + to부정사"),
 ("[[He]] [[made]] [[England]] [[to a Protestant nation]].", 3, "a Protestant nation", "5형식 make + 목적어 + 명사 보어"),
 ("One reason [[for]] this [[was]] [[what]] Mary, his half-sister, [[was]] Catholic, while Jane was a Protestant.", 2, "that", "뒤가 완전한 문장 → that"),
 ("[[Jane]] [[was named]] [[queen]] [[instead]] Mary.", 3, "instead of", "instead of + 명사"),
 ("She [[was]] [[able]] [[to rise]] a [[large]] army.", 2, "to raise", "목적어가 있으니 타동사 raise"),
 ("Mary [[had]] [[no]] [[choice]] but [[executing]] Jane and her father.", 3, "to execute", "have no choice but + to부정사"),
]
ORD = [E[6:10], E[11:15], E[16:20], E[20:24]]
FLOWO = ['이혼하고 싶음 → 가톨릭이 이것(이혼)을 허락 안 함 → 그래서(So) 가톨릭 거부 → 영국을 개신교 국가로',
         '헨리가 죽고 에드워드가 왕 → 자주 아프다 15살에 죽음 → 유언으로 제인을 후계자로 → 이것(지명)의 이유 = 메리는 가톨릭, 제인은 개신교',
         '하지만(However) 메리는 가톨릭 가문의 지지 → 대군을 일으킴 → 제인의 지지자들이 두려워 떠남 → 9일 만에 버림받고 메리가 여왕',
         '처음에(At first) 메리는 해칠 생각 없음 → 하지만(But) 제인의 아버지가 맞서 싸움 → 처형할 수밖에 없음 → 제인은 겨우 17살']
INS = [(E[6:10], 1, "'이혼하고 싶었다' 바로 뒤에 '가톨릭은 이것(this = 이혼)을 허락하지 않았다' → 그래서(So) 가톨릭을 거부."),
       (E[12:16], 1, "'유언으로 제인을 후계자로 지명' 바로 뒤에 'One reason for this(이것의 한 가지 이유)'가 와야 해요."),
       (E[19:23], 2, "'처음엔 해치고 싶지 않았다' ↔ But(하지만) 아버지가 맞서 싸움 → 그래서 처형할 수밖에 없었다.")]
ODD = [([E[3], E[4], "Many people in England enjoyed watching soccer games together.", E[5]], 2, "영국이 종교 갈등으로 불안정했다는 흐름과 관계없는 축구 이야기."),
       ([E[16], E[17], "Mary loved to read books in her free time.", E[18]], 2, "메리가 대군을 일으켜 제인의 지지자들이 떠나는 장면과 관계없다.")]
BL = [
 ("Henry wanted to ____ his first wife.", ["divorce", "visit", "help", "meet"], "다음 문장: 가톨릭이 이것을 허락하지 않음 → 이혼하다(divorce)"),
 ("Jane's supporters left her out of ____.", ["fear", "joy", "respect", "kindness"], "메리의 대군 → 두려움(fear) 때문에 떠남"),
 ("Mary had no choice but to ____ Jane and her father.", ["execute", "forgive", "thank", "praise"], "아버지가 맞서 싸움 + 마지막 문장 '겨우 17살' → 처형하다(execute)"),
]
GM = [
 {"q": "빈칸에 알맞은 것은?<br><b>Wouldn't it be great ______ a queen or king?</b>", "opts": ["to be", "be", "been", "is"], "ex": "가주어 it – 진주어 to부정사 → to be"},
 {"q": "능동태로 바르게 바꾼 것은?<br><b>Jane was named queen instead of Mary.</b>", "opts": ["They named Jane queen instead of Mary.", "They named queen Jane instead of Mary.", "They named Jane to queen instead of Mary.", "They were named Jane queen instead of Mary."],
  "ex": "name + 목적어(Jane) + 목적격보어(queen) → 수동태: Jane was named queen"},
 {"q": "밑줄 친 <u>will</u>의 뜻으로 알맞은 것은?<br><b>In his <u>will</u>, he nominated Jane as his successor.</b>", "opts": ["유언(장)", "~할 것이다", "~해 주겠니?", "~하고 싶다"], "ex": "In his will: 명사 '유언(장)' (조동사 will ✘)"},
 {"q": "밑줄 친 <u>while</u>의 뜻으로 알맞은 것은?<br><b>Mary was Catholic, <u>while</u> Jane was a Protestant.</b>", "opts": ["반면에", "~하는 동안", "~ 때문에", "~한 후에"], "ex": "가톨릭 ↔ 개신교 대조 → while = 반면에"},
 {"q": "같은 뜻이 되도록 빈칸에 알맞은 것은?<br><b>Mary had no choice but to execute Jane.<br>= Mary could not help ______ Jane.</b>", "opts": ["executing", "execute", "to execute", "executed"], "ex": "have no choice but to + 원형 = cannot help + -ing"},
 {"q": "어법상 <u>틀린</u> 문장은?", "opts": ["He made England to a Protestant nation.", "Henry's only son was raised Protestant.", "She was able to raise a large army.", "Jane's supporters left her out of fear.", "Mary was proclaimed queen."],
  "ex": "make + 목적어 + 명사 보어 → made England a Protestant nation (to ✘)"},
]
for s, _ in P1 + P2: assert fill(s) in E, s
for s, v, a, _ in VB: assert s.replace('___', a[0]) in E, s
for s, w, fx, _ in ER:
    assert len(re.findall(r'\[\[(.*?)\]\]', s)) == 4, s
    c = [0]
    def rp(m):
        c[0] += 1; return fx if c[0] - 1 == w else m.group(1)
    assert re.sub(r'\[\[(.*?)\]\]', rp, s) in E, s
for s, o, _ in BL: assert s.replace('____', o[0]) in E, s
for t in TF: assert t[3] in FULL, t[3]
for m in MC1:
    for p in m['per']: assert p[1] in FULL, p[1]
passage = [["#", "Reading Material 4 · 외부지문 (발산중 프린트)", ""], ["", "Lady Jane Grey, the Nine-Day Queen", TITLE]] + [["", s, k] for s, k in S]
D1 = {'id': 'ex4', 'name': '', 'range': '외부지문 4 · 한 줄씩 완벽 학습 (레이디 제인 그레이)', 'story': 'Reading Material 4 · 24문장 한 줄씩 꼼꼼하게 — 시험 완벽 대비',
      'passage': passage, 'steps': [
  {'type': 'vocab', 'title': '핵심어휘·숙어', 'quizN': 15, 'items': [list(v) for v in VOC]},
  {'type': 'pick', 'title': '어휘선택', 'guide': '문맥에 맞는 낱말을 고르세요.', 'items': [{'s': s, 'ex': e} for s, e in P1]},
  {'type': 'tf', 'title': 'T/F 내용 확인', 'guide': '본문 내용과 일치하면 T, 다르면 F를 고르세요. 숫자(9일·15살·17살) 함정 조심!', 'items': [[a, b, tfx(b, k, ev, why), None, ev] for a, b, k, ev, why in TF]},
  {'type': 'mc', 'title': '일치·불일치', 'guide': '선택지는 본문 표현을 조금 바꿔 썼어요. 해설의 근거 문장을 꼭 확인하세요.', 'items': MC1},
  {'type': 'pick', 'title': '어법선택', 'guide': '어법상 알맞은 것을 고르세요.', 'items': [{'s': s, 'ex': e} for s, e in P2]},
  {'type': 'verb', 'title': '동사변형', 'guide': '( ) 안의 동사를 알맞은 형태로 바꿔 쓰세요.', 'items': [{'s': s, 'v': v, 'a': a, 'ex': e} for s, v, a, e in VB]},
  {'type': 'error', 'title': '오류찾기', 'guide': '어법상 틀린 곳을 고르세요.', 'items': [{'s': s, 'w': w, 'fix': f, 'ex': e} for s, w, f, e in ER]},
  {'type': 'scramble', 'title': '본문 스크램블 (24문장 전부)', 'guide': '우리말에 맞게 단어를 눌러 문장을 완성하세요. 본문 한 줄씩 전부 나와요.', 'items': [{'ko': k, 'en': s} for s, k in S]},
  {'type': 'order', 'title': '문장순서', 'guide': '문장을 본문 순서대로 눌러서 배열하세요.', 'items': [{'lines': l, 'flow': [f]} for l, f in zip(ORD, FLOWO)]},
  {'type': 'insert', 'title': '문장삽입', 'guide': '주어진 문장이 들어가기에 가장 알맞은 곳을 고르세요.', 'items': [{'lines': l, 'given': g, 'ex': e} for l, g, e in INS]},
  {'type': 'odd', 'title': '어색한 문장', 'guide': '글의 흐름과 관계없는 문장을 고르세요.', 'items': [{'lines': l, 'odd': o, 'ex': e} for l, o, e in ODD]},
  {'type': 'blank', 'title': '빈칸추론', 'guide': '빈칸에 들어갈 말로 가장 알맞은 것을 고르세요.', 'items': [{'s': s, 'opts': o, 'ex': e} for s, o, e in BL]},
  {'type': 'mc', 'title': '핵심문법', 'guide': '알맞은 답을 고르세요.', 'items': GM},
]}
# ───────── ex4g 어법·어휘 한 판 ─────────
R4 = [
 ("Wouldn't it be great {to be|be} a queen or king?", "가주어 it – 진주어 to부정사 → to be"),
 ("{Although|Despite} many people wish for this, it is not always {great|terrible}.", "뒤에 주어 + 동사 → 접속사 Although / 반전: 항상 멋진(great) 것은 아니다"),
 ("Take the example of Lady Jane Grey, a queen of England for only nine {days|years}.", "20번 문장 in nine days → 9일(days)"),
 ("{During|While} Jane's lifetime, England was not {stable|unstable}.", "뒤에 명사 → 전치사 During / 가문들이 종교로 싸움 → 안정적이지(stable) 않았다"),
 ("Powerful families {fought|fighted} one another over religion.", "fight – fought – fought"),
 ("Jane's great uncle {was|were} King Henry VIII.", "주어 great uncle(단수) → was"),
 ("Henry wanted {to divorce|divorcing} his first wife.", "want + to부정사"),
 ("The Catholic religion did not {allow|forbid} this.", "So Henry rejected로 이어짐 → 허락하지(allow) 않았다"),
 ("So Henry {rejected|accepted} the Catholic religion.", "영국을 개신교 국가로 만듦 → 거부했다(rejected)"),
 ("He made England {a Protestant nation|to a Protestant nation}.", "5형식 make + 목적어 + 명사 보어"),
 ("Henry's only son, Edward VI, {was raised|raised} Protestant.", "'길러진' 것 → 수동태 was raised"),
 ("When Henry died, Edward {became|becomes} king.", "과거 이야기(died) → became"),
 ("Edward was often {sick|healthy}, and he {died|was died} at the age of fifteen.", "15살에 일찍 죽음 → 자주 아팠다(sick) / die는 자동사 → died"),
 ("In his will, he nominated Jane as his {successor|enemy}.", "제인이 여왕으로 지명됨 → 후계자(successor)"),
 ("One reason for this was {that|what} Mary, his half-sister, was Catholic, {while|because} Jane was a Protestant.", "뒤가 완전한 문장 → that / 가톨릭 ↔ 개신교 대조 → while(반면에)"),
 ("Jane was named queen {instead of|instead} Mary.", "instead of + 명사"),
 ("{However|Therefore}, Mary had a lot of support from powerful Catholic families.", "제인이 여왕 ↔ 메리의 강한 지지 → 역접 However"),
 ("She was able to {raise|rise} a large army.", "목적어 a large army → 타동사 raise"),
 ("Jane's supporters left her out of {fear|love}.", "메리의 대군 → 두려움(fear)"),
 ("Jane was quickly {abandoned|supported} in nine days, and Mary {was proclaimed|proclaimed} queen.", "지지자들이 떠남 → 버림받았다(abandoned) / 여왕으로 '선포된' 것 → was proclaimed"),
 ("At first, Mary did not want {to harm|harming} Jane.", "want + to부정사"),
 ("{But|So} Jane's father fought against Queen Mary's army.", "해치고 싶지 않았다 ↔ 맞서 싸움 → 역접 But"),
 ("Mary had no choice but {to execute|executing} Jane and her father.", "have no choice but + to부정사"),
 ("Jane was only seventeen years {old|older}.", "나이 = 숫자 + years old"),
]
parts, nb = [], 0
for i, (s, ex) in enumerate(R4):
    assert fill(s) == E[i], (fill(s), E[i])
    for m in re.findall(r'\{([^}]*)\}', s):
        o = m.split('|'); assert len(o) == 2 and o[0] != o[1]; nb += 1
    parts.append({'s': s, 'ko': K[i], 'ex': ex})
guide = "지문 전체를 한 번에 풀어요. 어법(문법)과 어휘(문맥에 맞는 낱말) 괄호를 모두 맞혀야 100점, 하나라도 틀리면 0점! 3번 안에 통과 못 하면 틀린 문장만 해설과 함께 연습하고 다시 도전해요."
D2 = {'id': 'ex4g', 'name': '', 'range': '외부지문 4 · 어법·어휘 한 판', 'story': 'Reading Material 4 · %s · 괄호 %d개, 모두 맞혀야 100점' % (TITLE, nb),
      'passage': [['#', 'Reading Material 4 · %s' % TITLE, '']] + [['', s, k] for s, k in S],
      'steps': [{'type': 'gate', 'title': '어법·어휘 한 판', 'guide': guide, 'items': [{'title': 'Reading Material 4 · %s (괄호 %d개)' % (TITLE, nb), 'parts': parts}]}]}
# ───────── hx4 고난도 ─────────
CNT = ['1개', '2개', '3개', '4개', '5개']
TFH = [
 ("Lady Jane Grey ruled England for less than two weeks.", True, "레이디 제인 그레이는 2주도 안 되는 기간 동안 영국을 다스렸다.", "a queen of England for only nine days", "9일 = 2주(14일)보다 짧음 → T."),
 ("There was no conflict over religion in England during Jane's life.", False, "제인이 살던 시대에 영국에는 종교 갈등이 없었다.", "Powerful families fought one another over religion.", "가문들이 종교를 두고 서로 싸웠어요 → F."),
 ("Henry left the Catholic religion because it would not let him end his marriage.", True, "헨리는 가톨릭이 결혼을 끝내지 못하게 해서 가톨릭을 떠났다.", "The Catholic religion did not allow this.", "this = 이혼(end his marriage) → 허락 안 함 → So rejected → T."),
 ("Edward was brought up as a Catholic.", False, "에드워드는 가톨릭 신자로 길러졌다.", "Edward VI, was raised Protestant", "was raised = was brought up · 가톨릭이 아니라 개신교 → F."),
 ("Edward was in good health for most of his life.", False, "에드워드는 생애 대부분 건강했다.", "Edward was often sick", "자주 아팠어요(often sick) → F."),
 ("Edward chose Jane partly because of her religion.", True, "에드워드는 부분적으로 제인의 종교 때문에 그녀를 골랐다.", "One reason for this was that", "한 가지 이유(One reason) = 제인은 개신교도 → partly(부분적으로) → T."),
 ("Mary had little support, so she could not gather an army.", False, "메리는 지지가 거의 없어서 군대를 모을 수 없었다.", "She was able to raise a large army.", "많은 지지(a lot of support) + 대군을 일으킴 → F."),
 ("Jane's supporters left her because they were afraid.", True, "제인의 지지자들은 두려워서 그녀를 떠났다.", "Jane's supporters left her out of fear.", "out of fear = because they were afraid → T."),
 ("Mary planned to kill Jane from the very beginning.", False, "메리는 처음부터 제인을 죽일 계획이었다.", "At first, Mary did not want to harm Jane.", "처음엔 해치고 싶지 않았어요 → F."),
 ("Jane's father did not take part in any fighting.", False, "제인의 아버지는 어떤 싸움에도 참여하지 않았다.", "Jane's father fought against Queen Mary's army", "메리 여왕의 군대에 맞서 싸웠어요 → F."),
]
MCH = [
 {"q": "글의 내용과 일치하지 <u>않는</u> 것은?", "opts": ["Edward became king after Mary was proclaimed queen.", "Henry wanted to end his first marriage.",
   "Edward named Jane as the next ruler in his will.", "Mary's support came from powerful Catholic families.", "Jane's father fought against Mary's army."],
  "ex": "핵심 ▶ 에드워드가 왕(12번) → 죽음(13번) → 제인 지명 → 메리가 여왕(20번). 순서가 거꾸로!\n포인트 ▶ 시간 순서 바꾸기 함정 · end his marriage = divorce · the next ruler = successor",
  "per": [["에드워드는 메리가 여왕으로 선포된 뒤 왕이 되었다.", ["When Henry died, Edward became king.", "Mary was proclaimed queen"], "불일치 → 에드워드가 먼저 왕"],
          ["헨리는 첫 번째 결혼을 끝내고 싶었다.", "Henry wanted to divorce his first wife.", "일치"],
          ["에드워드는 유언장에서 제인을 다음 통치자로 지명했다.", "In his will, he nominated Jane as his successor.", "일치"],
          ["메리의 지지는 권력 있는 가톨릭 가문들에서 왔다.", "support from powerful Catholic families", "일치"],
          ["제인의 아버지는 메리의 군대에 맞서 싸웠다.", "Jane's father fought against Queen Mary's army", "일치"]]},
 {"q": "글의 내용과 일치하는 것은?", "opts": ["제인은 메리 대신 여왕으로 지명되었지만 9일 만에 버림받았다.", "헨리 8세는 영국을 가톨릭 국가로 만들었다.",
   "에드워드 6세는 건강했지만 15살에 갑자기 죽었다.", "메리는 군대를 모으지 못해 제인에게 왕위를 넘겼다.", "제인의 지지자들은 끝까지 그녀 곁을 지켰다."],
  "ex": "핵심 ▶ Jane was named queen instead of Mary. + Jane was quickly abandoned in nine days\n포인트 ▶ 개신교 국가 · 자주 아픔 · 대군을 일으킴 · 두려워 떠남",
  "per": [["(정답)", ["Jane was named queen instead of Mary.", "Jane was quickly abandoned in nine days"], "일치"],
          ["", "He made England a Protestant nation.", "불일치 → 개신교 국가"],
          ["", "Edward was often sick", "불일치 → 자주 아팠음"],
          ["", "She was able to raise a large army.", "불일치 → 대군을 일으켜 여왕이 됨"],
          ["", "Jane's supporters left her out of fear.", "불일치 → 두려워 떠남"]]},
 {"q": "다음 중 글의 내용과 일치하는 것의 <b>개수</b>는?<br>ⓐ Henry VIII was Jane's great uncle.<br>ⓑ The Catholic religion allowed Henry's divorce.<br>ⓒ Edward was Henry's only son.<br>ⓓ Mary was a Protestant like Jane.<br>ⓔ Mary executed both Jane and her father.",
  "opts": CNT, "keep": True, "a": 2,
  "ex": "핵심 ▶ 일치: ⓐⓒⓔ → 3개\n선지별 ▶ ⓐ 6번 일치 · ⓑ 허락하지 않음(did not allow) · ⓒ only son 일치 · ⓓ 메리는 가톨릭 · ⓔ 처형할 수밖에 없었음(had no choice but to execute) 일치\n포인트 ▶ Mary = Catholic, Jane = Protestant",
  "ev": ["Jane's great uncle was King Henry VIII.", "The Catholic religion did not allow this.", "Henry's only son", "Mary, his half-sister, was Catholic", "execute Jane and her father"]},
 {"q": "글을 읽고 답할 수 <u>없는</u> 질문은?", "opts": ["What was the name of Henry's first wife?", "Why did Henry reject the Catholic religion?",
   "How old was Edward when he died?", "Why did Jane's supporters leave her?", "Who was proclaimed queen after Jane?"],
  "ex": "핵심 ▶ 헨리의 첫 번째 아내 이름은 나오지 않아요 (his first wife로만 나옴).\n포인트 ▶ 이혼 때문 · 15살 · 두려움 · 메리",
  "per": [["헨리의 첫 번째 아내 이름은?", "Henry wanted to divorce his first wife.", "답할 수 없음 → 이름 없음"],
          ["헨리는 왜 가톨릭을 거부했나?", "The Catholic religion did not allow this.", "이혼을 허락하지 않아서"],
          ["에드워드는 몇 살에 죽었나?", "he died at the age of fifteen", "15살"],
          ["제인의 지지자들은 왜 떠났나?", "left her out of fear", "두려움 때문에"],
          ["제인 다음에 누가 여왕으로 선포되었나?", "Mary was proclaimed queen", "메리"]]},
 {"q": "밑줄 친 <u>this</u>가 가리키는 것으로 알맞은 것은?<br><span class=\"en\">The Catholic religion did not allow <u>this</u>.</span>",
  "opts": ["헨리가 첫 번째 아내와 이혼하는 것", "헨리가 영국을 개신교 국가로 만드는 것", "가문들이 종교를 두고 싸우는 것", "에드워드가 왕이 되는 것", "제인이 여왕이 되는 것"],
  "ex": "핵심 ▶ 바로 앞 문장 Henry wanted to divorce his first wife. → this = 이혼\n포인트 ▶ this는 바로 앞 문장의 내용 (지칭 문제 단골)",
  "per": [["(정답)", "Henry wanted to divorce his first wife.", "앞 문장 = 이혼"], ["", "He made England a Protestant nation.", "그 뒤의 결과"],
          ["", "Powerful families fought one another over religion.", "this와 관계없음"], ["", "Edward became king", "나중 일"], ["", "Jane was named queen", "나중 일"]]},
 {"q": "다음 일들을 일어난 순서대로 바르게 배열한 것은?<br>(A) Henry rejected the Catholic religion.<br>(B) Edward became king.<br>(C) Jane was named queen.<br>(D) Mary raised a large army.<br>(E) Jane's father fought against Mary's army.",
  "opts": ["(A) – (B) – (C) – (D) – (E)", "(B) – (A) – (C) – (D) – (E)", "(A) – (C) – (B) – (D) – (E)", "(A) – (B) – (D) – (C) – (E)", "(A) – (B) – (C) – (E) – (D)"], "sort": True,
  "ex": "핵심 ▶ 가톨릭 거부(9) → 에드워드 즉위(12) → 제인 지명(16) → 메리의 대군(18) → 아버지가 맞서 싸움(22)\n포인트 ▶ Queen Mary's army = 메리가 여왕이 된 뒤의 일",
  "ev": ["So Henry rejected the Catholic religion.", "Edward became king", "Jane was named queen instead of Mary.", "She was able to raise a large army.", "But Jane's father fought against Queen Mary's army."]},
 {"q": "글의 내용을 요약할 때 빈칸 (A), (B)에 알맞은 것은?<br><span class=\"en\">Jane was chosen as queen partly because she was a <b>(A)</b>, but she was abandoned in nine days when her supporters left her out of <b>(B)</b>.</span>",
  "opts": ["(A) Protestant – (B) fear", "(A) Catholic – (B) fear", "(A) Protestant – (B) love", "(A) Catholic – (B) anger", "(A) king – (B) fear"],
  "ex": "핵심 ▶ (A) while Jane was a Protestant (B) left her out of fear\n포인트 ▶ 메리 = Catholic, 제인 = Protestant 헷갈리지 않기",
  "ev": ["while Jane was a Protestant", "Jane's supporters left her out of fear."]},
 {"q": "글의 주제로 가장 알맞은 것은?", "opts": ["왕이 되는 것이 항상 좋은 일만은 아님을 보여 주는 제인 그레이의 이야기", "영국이 개신교 국가가 된 뒤 얻은 좋은 점",
   "헨리 8세가 여러 번 결혼한 이유", "메리 여왕이 영국을 평화롭게 만든 방법", "가톨릭과 개신교의 차이점"],
  "ex": "핵심 ▶ it is not always great + Take the example of Lady Jane Grey → 주제문 + 예시\n포인트 ▶ 1~3번 도입이 주제, 4번부터는 예시(제인의 이야기)",
  "per": [["(정답)", ["it is not always great", "Take the example of Lady Jane Grey"], "주제문 + 예시"], ["", "He made England a Protestant nation.", "일부 내용 · 좋은 점은 없음"],
          ["", "Henry wanted to divorce his first wife.", "일부 내용 · 여러 번 결혼은 없음"], ["", "During Jane's lifetime, England was not stable.", "본문과 반대"], ["", "", "본문에 없음"]]},
]
IH = [
 (0, 2, "'Take the example of Lady Jane Grey' → 처음으로 제인이 등장. 뒤 문장 'During Jane's lifetime'에서 제인이 이미 소개돼 있어야 해요."),
 (4, 3, "this = 바로 앞 '첫 번째 아내와 이혼하고 싶었다'. 뒤 문장 So(그래서) 가톨릭을 거부 → 허락하지 않은 결과."),
 (10, 3, "'유언으로 제인을 후계자로 지명' → 뒤 문장 'One reason for this'의 this = 이 지명. 앞 문장은 에드워드가 15살에 죽음."),
 (14, 3, "She = 앞 문장의 Mary (많은 지지) → 대군을 일으킴 → 뒤 문장 지지자들이 두려워서(out of fear) 떠남."),
 (18, 3, "But(하지만) → 앞의 '처음엔 해치고 싶지 않았다'와 반대 상황. 뒤 문장 '처형할 수밖에 없었다'의 이유."),
 (18, 4, "had no choice but to execute Jane and her father → 앞 문장에서 아버지가 맞서 싸운 결과. 뒤 문장 '겨우 17살'은 처형된 제인의 나이."),
]
def insert_items(spec):
    out = []
    for st, g, ex in spec:
        L = E[st:st + 6]; assert len(L) == 6 and 1 <= g <= 5, (st, g)
        out.append({'lines': L, 'given': g, 'ex': '정답 ▶ %s번 자리\n단서 ▶ %s' % ('①②③④⑤'[g - 1], ex)})
    return out
for t in TFH: assert t[3] in FULL, t[3]
for m in MCH:
    m['n'] = H4; m['box'] = [H4]
    assert len(m['opts']) == 5 and len(set(m['opts'])) == 5, m['q']
    for p in m.get('per', []):
        for e in ([p[1]] if isinstance(p[1], str) else p[1]):
            if e: assert e in FULL, e
    for e in m.get('ev', []): assert e in FULL, e
    if 'per' in m:
        m['per'] = [[p[0] if p[0] not in ('', '(정답)') else re.sub('<[^>]+>', '', o), p[1], p[2]] for p, o in zip(m['per'], m['opts'])]
D3 = {'id': 'hx4', 'name': '', 'range': '외부지문 4 · 고난도 (내용 다각도·문장삽입)',
      'story': 'Reading Material 4 · %s · 바꿔 쓴 T/F → 다각도 내용 문제 → 빈칸 5곳 문장삽입' % TITLE, 'passage': [['#', H4, '']] + [['', s, k] for s, k in S], 'steps': [
    {'type': 'tf', 'title': 'T/F 고난도 (본문 안 보고)', 'guide': '본문 표현을 다른 말로 바꿔 썼어요. 본문을 떠올리며 T/F를 고르세요. 해설의 근거 문장을 꼭 확인해요.',
     'items': [[a, b, tfx(b, k, ev, why), None, ev] for a, b, k, ev, why in TFH]},
    {'type': 'mc', 'title': '내용 일치·불일치 다각도', 'guide': '불일치·일치·개수·답할 수 없는 질문·지칭·순서·요약·주제까지 — 진짜 시험처럼 여러 각도로 물어요. 본문은 문제 아래 상자에 있어요.', 'items': MCH},
    {'type': 'insert', 'title': '문장삽입 고난도 (빈칸 5곳)', 'guide': '주어진 문장이 들어갈 곳을 고르세요. 대명사(she, this)·연결어(So, However, But)·앞뒤 내용이 단서예요.', 'items': insert_items(IH)},
]}
DAYS = [D1, D2, D3]
print('괄호', nb, [(d['id'], [len(s['items']) for s in d['steps']]) for d in DAYS])
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* BSRM4-DAYS.*?/\* /BSRM4-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = [d['id'] for d in DAYS]
    src += ('/* BSRM4-DAYS: 12/2 외부지문 4 (레이디 제인 그레이) DAY %s 맨 끝 (gen/bsrm4/build.py 로 만듦 · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return %s.indexOf(d.id)<0}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1)});})();\n'
            '/* /BSRM4-DAYS */\n') % (' '.join(ids), json.dumps(DAYS, ensure_ascii=False), json.dumps(ids))
    open(path, 'w', encoding='utf-8').write(src); print('emit')
