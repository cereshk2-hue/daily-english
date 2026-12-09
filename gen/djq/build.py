# 12/9 대진고2 10월 모의고사 확인학습 대비 문제 (학습 프린트 print/djws 바탕) 25문항 × 4점 — 종이 + OMR (djq-1).  python3 build.py [emit] [pdf]
import sys, re, json, subprocess
sys.path.insert(0, '/home/claude/srcrepo/gen/jsw'); import paper as PP
C = PP.C
D = {d['id']: d for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/h2-ne-oh-L3.js');process.stdout.write(JSON.stringify(window.PKG.days))"]))}
def text(q): return ' '.join(r[1] for r in D[q]['passage'] if r[0] != '#')
def mark(t, reps):
    for a, b in reps: assert t.count(a) == 1, a; t = t.replace(a, b)
    return t
BX = lambda tag, a, b: '%s <span class="bx">%s / %s</span>' % (tag, a, b)
A = [2, 0, 3, 1, 4, 1, 3, 0, 4, 2, 0, 4, 1, 3, 2, 4, 2, 0, 3, 1, 3, 1, 4, 0, 2]
S = []
def Q(stem, opts, notes, core, point, g, cols=1, body=''):
    k = len(S); pos = A[k]; o, n = list(opts), list(notes); a, an = o.pop(0), n.pop(0); o.insert(pos, a); n.insert(pos, an)
    assert len(o) == 5 and len(set(o)) == 5
    S.append(dict(stem=stem, opts=o, ans=pos, core=core, notes=n, point=point, body=body, table=None, cols=cols, pts=4, g=g))
def G(nums, q, reps=()):
    return dict(head='[%s] 다음 글을 읽고 물음에 답하시오.' % nums, parts=[('', mark(text(q), reps))])
ABC = '윗글의 (A), (B), (C)의 각 네모 안에서 어법에 맞는 표현으로 가장 적절한 것은? (순서대로 (A) – (B) – (C))'
# [1~2] 21번
g = G('1~2', 'q21', [('the money lent has a cost that reflects', 'the money ' + BX('(A)', 'lent', 'lending') + ' has a cost ' + BX('(B)', 'that', 'what') + ' reflects'), ('— which by definition', '— ' + BX('(C)', 'which', 'that') + ' by definition')])
Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', ['대출 기간이 길수록 돈을 돌려받을 가능성이 높아진다.', '이자율은 상환받지 못할 위험을 반영한다.', '돈을 빌려주면 그 돈을 직접 쓰지 못하는 기회비용이 생긴다.', '이자는 빌린 사람에게는 비용, 빌려준 사람에게는 수입이다.', '돈의 가격은 시간의 가치를 감안한다.'],
  ['✔ 불일치 — The longer the term of the loan, the higher the chance you won’t be paid back', '일치 — the risk of you not being repaid', '일치 — the opportunity cost of not spending that money yourself', '일치 — a cost to the borrower and income to the lender', '일치 — This price factors in the value of time.'],
  '기간이 길수록 상환 못 받을 가능성 ↑ (더 먼 미래 = 알 수 없음)', '학습지 1번 (2) A longer loan term makes repayment more certain. → X', g)
Q(ABC, ['lent – that – which', 'lending – that – which', 'lent – what – which', 'lent – that – that', 'lending – what – that'],
  ['✔ 빌려‘준’ 돈(과거분사) · 선행사 a cost → that · 대시(—) 뒤 계속적 → which', '(A) money는 빌려지는 것 → lent', '(B) 선행사 a cost가 있으므로 what ✘', '(C) 계속적 용법에 that ✘', '(A)(B)(C) 모두 ✘'],
  'the money lent / a cost that reflects / — which by definition is unknowable', '학습지 2번 (1)(2)(4) 그대로', g, cols=1)
# [3~4] 23번
g = G('3~4', 'q23')
Q('윗글의 내용과 일치하는 것은?', ['The arms can respond to sensory input without detailed instructions from the brain.', "Most of an octopus's neurons are located in its central brain.", 'An octopus has about five billion neurons.', 'The suckers are used only for gripping surfaces.', 'Octopuses can taste things only after putting them in their mouths.'],
  ['✔ 일치 — responding to sensory input locally / do not require detailed instructions from the brain', '불일치 — More than half are distributed throughout the arms', '불일치 — roughly five hundred million(5억)', '불일치 — provide strong grip but also detect chemical signals', '불일치 — can effectively taste what it touches'],
  '팔이 뇌의 세세한 지시 없이 그 자리에서 감각에 반응', '학습지 1번 (2)(4) 함정: 뉴런 위치 · 빨판 역할', g)
Q('윗글의 내용을 한 문장으로 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', ['distributed – gather', 'centralized – gather', 'distributed – block', 'simple – ignore', 'centralized – hide'],
  ['✔ 뉴런이 팔에 분산(distributed) · 촉각으로 화학 정보를 모음(gather)', '(A) 중추 뇌 집중 ✘', '(B) 정보를 막는 ✘', '(A)(B) ✘', '(A)(B) ✘'],
  'More than half are distributed throughout the arms · gather chemical information through touch', '학습지 4번 요약: arms / chemical / touch', g,
  body='<div class="gv"><p>An octopus has a(n) &nbsp;(A)<span class="sb2"></span>&nbsp; nervous system: more than half of its neurons are in its arms, and its suckers allow it to &nbsp;(B)<span class="sb2"></span>&nbsp; chemical information through touch.</p></div>')
# [5~6] 24번
g = G('5~6', 'q24', [('Consistent though he may be', 'Consistent ' + BX('(A)', 'though', 'despite') + ' he may be'), ('were considered worthy to have', 'were considered ' + BX('(B)', 'worthy', 'worth') + ' to have'), ('is best taken to be', 'is best ' + BX('(C)', 'taken', 'taking') + ' to be')])
Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', ['아리스토텔레스는 노예 제도를 정당화하는 것을 어려워했다.', '아리스토텔레스 시대의 철학자들은 높은 특권과 영향력을 누렸다.', '철학자들은 사색을 이유로 삶의 좋은 것들을 누릴 자격이 있다고 여겨졌다.', '모든 위대한 사상가는 자기 시대에 속하고 특정한 청중에게 말한다.', '아리스토텔레스의 선 개념은 고대 그리스 특권층의 생각을 보여 준다.'],
  ['✔ 불일치 — He had no difficulty justifying slavery', '일치 — positions of high privilege and influence', '일치 — considered worthy to have all the best things', '일치 — every great thinker is of her own time and speaks to a particular audience', '일치 — an indicator of how the privileged elite … understand right and good'],
  'no difficulty justifying slavery = 노예 제도 정당화에 어려움이 없었다', '학습지 1번 (1) → X', g)
Q(ABC, ['though – worthy – taken', 'despite – worthy – taken', 'though – worth – taken', 'though – worthy – taking', 'despite – worth – taking'],
  ['✔ 형용사 + though + 주어 + 동사(양보) · worthy to부정사 · be taken to be(수동)', '(A) despite는 전치사 → 절 ✘', '(B) worth 뒤 to부정사 ✘', '(C) ‘받아들여지다’ 수동 → taken', '모두 ✘'],
  'Consistent though he may be / worthy to have / is best taken to be', '학습지 2번 (1)(2)(4)', g)
# [7~8] 30번
g = G('7~8', 'q30', [('was especially pronounced', 'was especially ' + BX('(A)', 'pronounced', 'pronouncing')), ('are therefore likely to fail', 'are therefore likely ' + BX('(B)', 'to fail', 'failing')), ('less inclined to believe', 'less inclined ' + BX('(C)', 'to believe', 'believing'))])
Q('윗글의 내용과 일치하는 것은?', ['People tend to trust nonverbal messages more than verbal ones.', 'The dominance of nonverbal signals disappears when messages conflict.', 'Verbal manipulation usually succeeds regardless of body language.', "A forced smile makes people more likely to believe someone's words.", 'The colleague in the example looked happy when talking about your workload.'],
  ['✔ 일치 — people trust nonverbal messages more than verbal ones', '불일치 — 충돌할 때 특히 두드러짐(especially pronounced)', '불일치 — 일치하지 않으면 실패할 가능성(likely to fail)', '불일치 — less inclined to believe', '불일치 — with a grumpy expression'],
  '언어·비언어가 충돌하면 비언어를 더 믿는다', '학습지 1번 (2)(4) 함정: 조종 성공 ✘ · 웃는 표정 ✘(grumpy)', g)
Q(ABC, ['pronounced – to fail – to believe', 'pronouncing – to fail – to believe', 'pronounced – failing – to believe', 'pronounced – to fail – believing', 'pronouncing – failing – believing'],
  ['✔ pronounced(두드러진, 형용사) · be likely to V · be inclined to V', '(A) ✘', '(B) be likely to + 동사원형', '(C) be inclined to + 동사원형', '모두 ✘'],
  'especially pronounced / likely to fail / inclined to believe', '학습지 2번 (1)(2)(4)', g)
# [9~10] 31번
g = G('9~10', 'q31', [('runs on settings laid down', BX('(A)', 'runs', 'run') + ' on settings laid down'), ('If you had to consciously decide', 'If you ' + BX('(B)', 'had', 'have') + ' to consciously decide'), ('It is arguably the central feature', 'It is ' + BX('(C)', 'arguably', 'arguable') + ' the central feature')])
Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', ['우리의 일상 행동 대부분은 매번 의식적인 결정을 거쳐 이루어진다.', '80년을 사는 사람은 약 2만 9천 일을 산다.', '숙고하는 정신은 삶 전체를 실시간으로 운영하기에는 너무 느리고 비용이 많이 든다.', '자동화 덕분에 의식적인 정신은 꼭 필요한 문제에 집중할 수 있다.', '글쓴이는 기본 설정을 인간 설계의 핵심적인 특징으로 본다.'],
  ['✔ 불일치 — runs on settings laid down decades earlier and rarely inspected since', '일치 — some twenty-nine thousand days', '일치 — far too slow and too costly', '일치 — frees the captain … for the few problems that actually require him', '일치 — arguably the central feature'],
  '행동 대부분은 오래전 정해진 자동 설정대로', '학습지 1번 (2)(4)', g)
Q(ABC, ['runs – had – arguably', 'run – had – arguably', 'runs – have – arguably', 'runs – had – arguable', 'run – have – arguable'],
  ['✔ the majority of the behaviour(단수) → runs · 주절 would → 가정법 과거 had · 보어 앞 부사 arguably', '(A) behaviour는 단수 → runs', '(B) would never make it → if + 과거', '(C) 명사구 앞에서 문장을 꾸미는 부사', '모두 ✘'],
  'majority of + 단수명사 → 단수 동사 / 가정법 과거 / arguably', '학습지 2번 (1)(2)(4)', g)
# [11~12] 32번
g = G('11~12', 'q32', [('the cultural ties that unite', 'the cultural ties ' + BX('(A)', 'that', 'what') + ' unite'), (', diminishing their role', ', ' + BX('(B)', 'diminishing', 'diminish') + ' their role'), ('that is immune to popular pressure', 'that is ' + BX('(C)', 'immune', 'immunity') + ' to popular pressure')])
Q('윗글의 내용과 일치하는 것은?', ['Courts are important for the harmonious functioning of collective life.', 'Mass culture strengthens institutions such as the family and the school.', 'The writer believes social networks are the best place to make justice.', 'Putting pressure on judicial decisions through social networks is harmless.', 'Justice should reflect popular pressure in a democratic state of law.'],
  ['✔ 일치 — important for the normal and harmonious functioning of collective life', '불일치 — weakens', '불일치 — Justice must not be done in the public square(= social networks)', '불일치 — which is harmful', '불일치 — immune to popular pressure'],
  '법정 = 집단생활의 조화로운 기능에 중요한 전통적 기관', '학습지 1번 (2)(4)', g)
Q(ABC, ['that – diminishing – immune', 'what – diminishing – immune', 'that – diminish – immune', 'that – diminishing – immunity', 'what – diminish – immunity'],
  ['✔ 선행사 ties → that · 콤마 뒤 분사구문 · be immune to(형용사)', '(A) 선행사 있음 → what ✘', '(B) 동사 weakens가 이미 있음 → 분사구문', '(C) is의 보어 → 형용사 immune', '모두 ✘'],
  'ties that unite / , diminishing their role / immune to', '학습지 2번 (1)(2)(4)', g)
# [13~14] 34번
g = G('13~14', 'q34')
Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', ['예전에는 대부분의 기관이 서로 긴밀하게 연결되어 외부 오류에 취약했다.', '소셜 미디어는 비즈니스, 정치, 친목을 변화시켰다.', '세계 금융 산업 때문에 우리는 먼 곳에서 일어난 오류에 취약해졌다.', '컴퓨팅 비용이 낮아지면서 정보의 디지털화가 크게 늘었다.', '상호 연결성은 작은 실패의 영향을 즉시 퍼뜨린다.'],
  ['✔ 불일치 — separate and thereby buffered from the effects of errors outside', '일치 — altered business, politics, and friendships', '일치 — vulnerable to human error taking place on the other side of the world', '일치 — continued to grow enormously as the cost of computing power has decreased', '일치 — interconnectedness instantly spreads the impact of small failures'],
  '예전 기관 = 분리(separate) → 외부 오류로부터 보호(buffered)', '학습지 1번 (2)(3) 함정', g)
Q('윗글의 내용을 한 문장으로 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', ['separate – spread', 'separate – disappear', 'connected – spread', 'similar – stop', 'connected – disappear'],
  ['✔ 예전엔 분리(separate) → 이제 연결되어 작은 실패가 퍼짐(spread)', '(B) 사라지는 ✘', '(A) 예전부터 연결 ✘', '(A)(B) ✘', '(A)(B) ✘'],
  'used to be kept separate · instantly spreads the impact of small failures', '학습지 4번: separate / technology / spread', g,
  body='<div class="gv"><p>As formerly &nbsp;(A)<span class="sb2"></span>&nbsp; systems have become digitally connected, the effects of small failures can &nbsp;(B)<span class="sb2"></span>&nbsp; quickly, making complex failures harder to predict.</p></div>')
# [15~16] 37번
g = G('15~16', 'q37', [('changing the way one thinks about', 'changing the way one ' + BX('(A)', 'thinks', 'thinking') + ' about'), ('an overpowering loss that will mark', 'an overpowering loss ' + BX('(B)', 'that', 'what') + ' will mark'), ('might accumulate to shape', 'might accumulate ' + BX('(C)', 'to shape', 'shaping'))])
Q('윗글의 내용과 일치하는 것은?', ['The same event can lead to different emotions depending on how it is construed.', 'Reappraisal changes only the situation, not the way one thinks about it.', 'The second construal of divorce brings no sadness or anger at all.', 'Divorce is always viewed as an overpowering loss.', 'Short-term emotional responses have nothing to do with psychological health.'],
  ['✔ 일치 — As a result of these different construals, one might feel different emotions.', '불일치 — 생각하는 방식을 바꾸는 것', '불일치 — also bring sadness and anger but perhaps at lower levels', '불일치 — can be construed in different ways', '불일치 — accumulate to shape people’s psychological health'],
  '해석(construal)이 다르면 감정도 다르다', '학습지 1번 (2)(4)', g)
Q(ABC, ['thinks – that – to shape', 'thinking – that – to shape', 'thinks – what – to shape', 'thinks – that – shaping', 'thinking – what – shaping'],
  ['✔ the way (that) + 주어 + 동사 · 선행사 loss → that · 결과의 to부정사', '(A) one(주어) 뒤 동사 자리', '(B) 선행사 있음 → what ✘', '(C) 쌓여서 결국 ~을 형성 → to shape', '모두 ✘'],
  'the way one thinks / a loss that will mark / accumulate to shape', '학습지 2번 (1)(3)(4)', g)
# [17~18] 39번
g = G('17~18', 'q39')
Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', ['사회사학자들은 엘리트가 만든 자료를 액면 그대로 받아들인다.', '사회사는 엘리트보다 평범한 사람들을 강조하는 경우가 많다.', '엘리트가 아닌 사람들은 교육을 받을 기회가 부족했다.', '평범한 사람들이 남긴 자료는 기록 보관소에 보존되는 경우가 드물었다.', '사회사학자들은 법적 문서 속 침묵이나 소문에서도 단서를 찾는다.'],
  ['✔ 불일치 — rather than simply take such sources at face value, they read them “against the grain”', '일치 — emphasizes ordinary people rather than elites', '일치 — lacked access to education', '일치 — rarely ended up in archives', '일치 — examine the silences, interruptions, rumors'],
  '결을 거슬러 읽기 = 액면 그대로 받아들이지 않기', '학습지 1번 (4) → X', g)
Q('윗글의 내용을 한 문장으로 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', ['biased – against', 'biased – along', 'balanced – against', 'balanced – along', 'useless – against'],
  ['✔ 기록이 엘리트 쪽으로 편향(biased) → 결을 거슬러(against the grain) 읽음', '(B) along the grain = 결대로 ✘', '(A) 균형 잡힌 기록 ✘', '(A)(B) ✘', '(A) 쓸모없다면 분석하지 않음 ✘'],
  'Because of such biases in the historical record … read them against the grain', '학습지 4번: ordinary / biases / grain', g,
  body='<div class="gv"><p>Because historical records are &nbsp;(A)<span class="sb2"></span>&nbsp; toward elites, social historians read elite-produced sources &nbsp;(B)<span class="sb2"></span>&nbsp; the grain to find hints about ordinary people.</p></div>')
# [19~20] 40번
g = G('19~20', 'q40', [('specialized areas dedicated to echolocation', 'specialized areas ' + BX('(A)', 'dedicated', 'dedicating') + ' to echolocation'), ('are rapidly transmitted to', 'are rapidly ' + BX('(B)', 'transmitted', 'transmitting') + ' to'), ('This parallel processing reduces', 'This parallel processing ' + BX('(C)', 'reduces', 'reduce'))])
Q('윗글의 내용과 일치하는 것은?', ["Different areas of the dolphin's auditory cortex focus on different features of echoes.", 'Dolphins process echo information sequentially, like most mammals.', "Dolphins' auditory cortex is less specialized than that of other mammals.", 'The assembly line example shows that one worker should do every task.', 'Parallel processing makes dolphins react more slowly to changes.'],
  ['✔ 일치 — timing / frequency content / intensity를 구역별로', '불일치 — in parallel, rather than sequentially', '불일치 — unlike many other mammals, highly specialized', '불일치 — different workers are responsible for different tasks', '불일치 — react quickly'],
  '구역마다 반사파의 다른 측면(타이밍·주파수·강도) 처리', '학습지 1번 (2)(4)', g)
Q(ABC, ['dedicated – transmitted – reduces', 'dedicating – transmitted – reduces', 'dedicated – transmitting – reduces', 'dedicated – transmitted – reduce', 'dedicating – transmitting – reduce'],
  ['✔ 구역이 ~에 바쳐진(과거분사) · 신호가 전달‘되는’ 수동 · 주어 This parallel processing(단수)', '(A) 수동 의미 → dedicated', '(B) be + p.p. 수동', '(C) 단수 주어 → reduces', '모두 ✘'],
  'areas dedicated to / are transmitted to / processing reduces', '학습지 2번 (1)(2)(4)', g)
# [21~22] 41~42번
g = G('21~22', 'q41')
Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', ['행복해지려면 재미있는 활동을 계속 찾는 것이 유일한 방법이다.', '지루함을 제대로 다루지 않으면 우울, 절망, 짜증이 생길 수 있다.', '지루함은 위험이 있는 곳에서는 존재하지 않는다.', '지루함은 안전하고 활동이 없는 상황에서 나타나는 사치로 볼 수 있다.', '한가한 순간은 깊은 자기 성찰에 활용해야 한다.'],
  ['✔ 불일치 — 그렇게 믿으면 활동에 의존하게 되어 부정적 감정이 생김', '일치 — give rise to harmful emotions such as depression, despair, and irritation', '일치 — doesn’t exist in the presence of danger', '일치 — a luxury that typically manifests in safe and inactive situations', '일치 — utilize idle moments for profound self-reflection'],
  '‘재미있는 활동만이 행복의 길’이라는 믿음을 비판', '학습지 1번 (2)(4)', g)
Q('윗글의 제목으로 가장 적절한 것은?', ['Boredom: A Luxury to Use for Self-Reflection', 'Why Fun Activities Are the Key to Happiness', 'Boredom Is Most Common in Dangerous Situations', 'How to Avoid Idle Time at All Costs', "The Devil's Workshop: Stories of Lazy People"],
  ['✔ 지루함 = 안전할 때의 사치 → 자기 성찰·계발의 기회', '글쓴이가 비판하는 믿음', '반대 — 위험 속에서는 존재하지 않음', '반대 — 한가한 시간을 활용하라', '속담만 인용, 주제 아님'],
  'Boredom can be perceived as a luxury … utilize idle moments for profound self-reflection', '학습지 4번: luxury / development / reflection', g)
# [23~25] 문장 전환
g0 = dict(head='', parts=[])
def TR(src, cond, opts, notes, core, point):
    Q('다음 문장을 &lt;조건&gt;에 맞게 바꾼 것으로 가장 알맞은 것은?', opts, notes, core, point, g0, body='<div class="gv"><p>%s</p><p>&lt;조건&gt; %s</p></div>' % (src, cond))
TR('As the term of the loan gets longer, the chance that the lender will not be repaid gets higher.', '「The + 비교급 ~, the + 비교급 …」 구문을 사용할 것',
   ['The longer the term of the loan, the higher the chance that the lender will not be repaid.', 'The long the term of the loan, the high the chance that the lender will not be repaid.', 'The longer the term of the loan, higher the chance that the lender will not be repaid.', 'Longer the term of the loan gets, the higher the chance that the lender will not be repaid.', 'The longer the term of the loan, the more high the chance that the lender will not be repaid.'],
   ['✔ The + 비교급, the + 비교급', '원급 ✘', '뒤 the 빠짐', '앞 the 빠짐', 'more high ✘ → higher'], 'The longer …, the higher …', '21번 학습지 3번 (1)')
TR('Although Aristotle may be consistent, some of his ideas seem strange to us today.', '「형용사 + though + 주어 + 동사」의 양보 구문으로 시작할 것',
   ['Consistent though Aristotle may be, some of his ideas seem strange to us today.', 'Though consistent Aristotle may be, some of his ideas seem strange to us today.', 'Consistent despite Aristotle may be, some of his ideas seem strange to us today.', 'Consistently though Aristotle may be, some of his ideas seem strange to us today.', 'Consistent though may Aristotle be, some of his ideas seem strange to us today.'],
   ['✔ 형용사 + though + 주어 + 동사', '형용사가 though 앞으로 와야 함', 'despite는 전치사 → 절 ✘', '보어 자리 → 형용사', '주어 + 동사 어순'], 'Consistent though he may be', '24번 학습지 3번 (1)')
TR('The deliberate mind is too slow and costly to run a whole life in real time.', '「so + 형용사 + that + 주어 + cannot」 구문으로 바꿀 것',
   ['The deliberate mind is so slow and costly that it cannot run a whole life in real time.', 'The deliberate mind is so slow and costly that it can run a whole life in real time.', 'The deliberate mind is so slow and costly that cannot run a whole life in real time.', 'The deliberate mind is such slow and costly that it cannot run a whole life in real time.', 'The deliberate mind is so slow and costly to run a whole life in real time.'],
   ['✔ too ~ to = so ~ that … cannot', '부정 빠짐 → 뜻 반대', '주어 it 빠짐', 'such + 명사 / so + 형용사', 'so ~ to ✘'], 'too ~ to V = so ~ that 주어 cannot V', '31번 학습지 3번 (1)')
k = [x['ans'] for x in S]
assert len(S) == 25 and sum(x['pts'] for x in S) == 100 and not any(k[i] == k[i + 1] for i in range(24)) and k == A
print('djq-1', ' '.join(C[a] for a in k), [k.count(j) for j in range(5)])
TEST = {'id': 'djq-1', 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · 대진고2 10월 모의고사 확인학습 대비 문제 (학습 프린트 바탕 · 21~42번 11지문) · 25문항', 'short': '확인학습 대비 문제',
        'school': '대진고 2학년', 'minutes': 50, 'note': '종이 시험지로 풀고 여기엔 답만 입력해요. 학교 확인학습 학습지(21·23·24·30·31·32·34·37·39·40·41~42번)의 내용 확인·어법·문장 전환·요약 포인트로 만든 문제예요.',
        'items': [{'n': i, 'src': '', 'stem': '%d번' % i, 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': PP.ex_of(x), 'ctx': '', 'pts': 4, 'words': [], 'kos': []} for i, x in enumerate(S, 1)]}
M = dict(title='10월 모의고사 확인학습 대비 문제', sub='영어과 2학년 · 학교 학습지 21~42번 11지문 · 학습 프린트 바탕', school='대진고등학교', grade='2학년', info='○ 총 25문항 : 선택형 25문항 (각 4점 = 100점) &nbsp;○ 시간 50분 &nbsp;○ OMR 답안지에 표기하시오.')
if 'emit' in sys.argv:
    PP.emit('/home/claude/proj/data/h2-ne-oh-L3.js', 'DJQ-TESTS', '12/9 대진고2 확인학습 대비 문제 (gen/djq/build.py)', [TEST]); print('emit ok')
if 'pdf' in sys.argv:
    import os; os.makedirs('/home/claude/out/djq', exist_ok=True)
    PP.pdf(M, S, '/home/claude/out/djq/대진고2_확인학습_대비문제', '대진고2 확인학습 대비 문제'); print('pdf ok')
