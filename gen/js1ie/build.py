# 12/5 중산고1 9월 모고 삽입·어법 최종 완성 (선생님: 아이들이 정말 못해, 난이도 올려도 좋아) → h1-mock-2509 DAY 73~79 (/* JS1IE-DAYS */ 맨 끝)
# 지문마다 새 삽입(기존 삽입 '주어진 문장'과 안 겹침, 위치가 하나로만 정해지는 문장만) + 새 어법(기존 오류찾기와 다른 문장, 표시 3~4개 중 1개 틀림)
# 모든 문장은 앱 원문 줄 그대로 · 어법은 원문 조각 1회 assert 후 한 곳만 바꿈
import json, subprocess, re, sys
SRC = '/home/claude/proj/data/h1-mock-2509.js'
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days.filter(d=>/^(d[1-5]|q3[2-9]|q4[01])$/.test(d.id))))" % SRC]))
DAY = {d['id']: d for d in PK}
NUM = {18: ('d1', 1, 11), 19: ('d1', 13, 22), 20: ('d1', 24, 30), 21: ('d2', 1, 11), 22: ('d2', 13, 24), 23: ('d3', 1, 5), 24: ('d3', 7, 14), 26: ('d4', 1, 8), 29: ('d4', 10, 18),
       30: ('d5', 1, 7), 31: ('d5', 9, 16), 32: ('q32', 1, 8), 33: ('q33', 1, 7), 34: ('q34', 1, 8), 35: ('q35', 1, 6), 36: ('q36', 1, 10), 37: ('q37', 1, 12), 38: ('q38', 1, 8),
       39: ('q39', 1, 8), 40: ('q40', 1, 9), 41: ('q41', 1, 14)}
def L(no, k):
    d, a, b = NUM[no]; assert a <= k <= b, (no, k); r = DAY[d]['passage'][k]; assert r[0] != '#'; return r[1]
C = '①②③④⑤⑥⑦⑧⑨⑩'
# ── 삽입: (번호, 시작줄, 끝줄, 주어진 문장 줄, 근거)
INS = [
 (18, 2, 8, 5, "This(이것) = 5시에 닫아 공부를 못 하는 상황 → 바로 앞 '5시 마감' 문장 뒤"),
 (18, 2, 8, 7, "This change = 7시까지 연장 요청 → 요청 문장(Therefore, I'd like to ask) 바로 뒤"),
 (18, 2, 8, 3, "안부 인사 → 자기소개·용건(As student council president) → 현재 상황 순서"),
 (19, 13, 22, 17, "Finally, the telephone rang → 바로 뒤 Dad answered(전화를 받음). 앞은 초조하게 기다림"),
 (19, 13, 22, 21, "아빠가 전화를 막 내려놓음 → 결과를 알려 줌(he announced) → 기쁨"),
 (19, 13, 22, 14, "시계를 봄 → 10:00 → That meant(10시라는 것은) 곧 전화가 온다는 뜻"),
 (20, 24, 30, 26, "수업 전 10분이 사라짐 → It's no wonder(당연히) 학생들이 늦음 → 첫 10분을 쓰거나 낭비"),
 (20, 24, 30, 25, "첫 몇 분의 힘을 놓침 → Often(흔히) 10분 넘게 사라짐 → 그러니 늦는 게 당연"),
 (21, 1, 11, 2, "When you breathe, for example → 바로 뒤 The remaining atoms(나머지 원자)가 받음"),
 (21, 1, 11, 6, "같은 원자 풀을 공유 → 원자가 사람에서 사람으로 순환(숨·땀) → 거대한 규모로 재활용"),
 (21, 1, 11, 9, "원자의 기원(우주의 기원) → 시간의 첫 순간부터 존재한 원자 → 너는 현재의 관리자"),
 (22, 13, 24, 14, "These activities(이 활동들) = 앞 문장의 digging·planting·watering·harvesting → 그 앞에 와야 함"),
 (22, 13, 24, 19, "Besides physical health(신체 건강 말고도) → 정신 건강 이야기 시작점(Tending to plants ~ calming)"),
 (23, 1, 5, 3, "Some of these(이것들 중 일부) = Other instruments(신호를 바꾸는 도구) → 바로 앞"),
 (24, 7, 14, 10, "After all(어쨌든) 독립적 이유 → Since the law prescribes(법이 정하므로)가 그 이유"),
 (24, 7, 14, 12, "법 때문에 모든 의학 발전이 동물 실험과 상관 → Consequently(결과적으로) 상관은 법적 필요의 결과 → Moreover"),
 (24, 7, 14, 8, "반대자 주장 → 옹호자 주장(Defenders ~ claimed) → Opponents reject this inference(이 추론)"),
 (26, 7 - 6, 8, 6, "The following year(그다음 해) = 1970년 앨범 다음 해 → 앨범 문장 바로 뒤"),
 (26, 1, 8, 3, "They're known as \"whale songs\"의 They = 혹등고래가 내는 소리 → 1967년 발견 문장 뒤"),
 (26, 1, 8, 2, "1935 출생 → 하버드·1961 박사 → 1967 발견 (연도 순서)"),
 (29, 10, 18, 13, "Naturally(당연히) 예민한 종은 가두기 어려움 → If put into an enclosure, they(그들) panic"),
 (29, 10, 18, 16, "가젤 = 가장 많이 사냥된 종 → 길들일 기회가 가장 많았다 → But 한 종도 길들여지지 않음"),
 (29, 10, 18, 11, "Some species ~ / Other species ~ 짝 → Some이 먼저"),
 (30, 1, 7, 3, "가진 게 적으면 나눔 → Certain nomadic tribes(예) → If you happen upon them(그들 = 유목 부족)"),
 (30, 1, 7, 5, "집과 음식을 내줌 → It's not just because(그건 ~때문만은 아님) 생존이 나눔에 달림 → Ironically"),
 (30, 1, 7, 2, "자원이 많으면 복잡해짐 → When we have less(적을 때) 나눔 → 유목 부족 예"),
 (31, 9, 16, 13, "back up after bad news and back down after good → 첫사랑의 행복도 이별의 절망도 사라짐 → This tendency"),
 (31, 9, 16, 14, "This tendency(이 경향) → 아이들과 장난감 → And for the first few minutes(처음 몇 분은 행복함)"),
 (32, 1, 8, 3, "This natural chemical(이 천연 화학물질) = adenosine → 깨어 있을수록 쌓임 → 잘 때 분해"),
 (32, 1, 8, 5, "쌓임 → 잘 때 분해 → Thus(그러므로) 이 분자가 잃은 잠을 기록"),
 (33, 1, 7, 4, "여섯 자리면 정밀해 보임 → However(하지만) 다음 자리가 불확실하면 뉴욕~시카고보다 큰 오차"),
 (33, 1, 7, 6, "용도에 따라 다름 → If I care only about(해 뜨는 분만) 괜찮음 → If I want ~, however(위성은) 더 정확히"),
 (33, 1, 7, 2, "불확실성의 의미는 상대적 → Take, for example(예) 지구~태양 거리 → This seems relatively precise"),
 (34, 1, 8, 3, "This transformation(이 변화) = 교통·농업·산업 기반 구축 → For instance(콘크리트·철강)가 그 예"),
 (34, 1, 8, 6, "콘크리트·태양광 모두 화석 연료 필요 → Thus(그러므로) 더 밀어붙일수록 더 빨리 씀 → This is not only expensive"),
 (34, 1, 8, 2, "역사상 가장 큰 변화 프로젝트 → In addition to(~뿐 아니라) 교통·농업·산업도 → This transformation"),
 (35, 1, 6, 4, "신화·문학 → 1950년 튜링 → A few years later(몇 년 뒤) 매카시"),
 (35, 1, 6, 2, "인간은 지능 기계를 꿈꿈 → 고대 그리스 신화 → Likewise(마찬가지로) 문학도"),
 (36, 1, 10, 4, "비가 온 뒤에만 나옴 → Then, it gets to work(그다음 일을 시작) → 물을 비축"),
 (36, 1, 10, 9, "1년을 물 없이 버팀 → And because its bladder is so important → 겁에 질리면 방광을 비움"),
 (36, 1, 10, 3, "90% 움직이지 않음 → In fact(사실) 비 온 뒤에만 나옴 → Then, it gets to work"),
 (37, 1, 12, 4, "What happens?(어떻게 되나?) → You gradually slow down(점점 느려짐) → How could you slow down more suddenly?"),
 (37, 1, 12, 6, "How could you slow down more suddenly?(질문) → By putting the brakes on(답)"),
 (37, 1, 12, 9, "브레이크 마찰 → Even without the brakes on(브레이크 없이도) 다른 마찰 → One of these(그중 하나)"),
 (38, 1, 8, 5, "Linear editing was like ~ typewriter → If a mistake was made ~ retyped(과거 시제 짝) → Nonlinear, on the other hand"),
 (38, 1, 8, 7, "선형 = 타자기(다시 쳐야 함) → Nonlinear editing, on the other hand(반면) 워드 → If a mistake is made(현재)"),
 (38, 1, 8, 2, "비선형 = 아무 장면에나 바로 접근 → 특수 효과도 가능 → Another highlight(또 다른 장점)"),
 (39, 1, 8, 3, "의도·동기도 중요 → 좋은 행동을 의도해야 함 → 의도 없이 우연히 해를 막은 사람은 아님"),
 (39, 1, 8, 7, "But actual consequences are important → 늘 막으려 하지만 못 막는 사람은 아님 → Of such a person(그런 사람)"),
 (39, 1, 8, 4, "의도해야 함 → 의도와 달리 우연히 해를 막은 사람 → this kind of situation(이런 상황)은 코미디 영화에서만"),
 (40, 1, 9, 3, "기능적 관계·우선순위 → For example(망치) 쓰기 좋은 각도 → One would probably not visualize a hammer ~ from the top"),
 (40, 1, 9, 5, "망치 예 → The functional relationship ~ creates visual expectations(정리) → The camera(대조)"),
 (40, 1, 9, 8, "카메라는 공평하게 기록 → 사진이 놀라운 이유(해석하지 않음) → And because of their flatness(또 다른 이유)"),
 (41, 1, 14, 2, "최악의 네 단어 → The four words usually draw out a negative response → Examples of better questions"),
 (41, 1, 14, 8, "고객이 곤경에 처한 것처럼 → This almost always puts the customer on the defense → No, thank you"),
 (41, 1, 14, 12, "압박감 → 판매 없음 → The approach has to promote a comfortable environment → Furthermore, 둘러보게"),
 (41, 1, 14, 5, "점원이 신경 안 쓴다고 느낌 → This line(이 말) = 지나치게 쓰인 판에 박힌 말 → In fact, 몸서리"),
]
INS = [(n, (1 if a < 1 else a), b, g, why) for n, a, b, g, why in INS]
# ── 어법: (번호, [줄], [(문맥, 원래, 보여 줄 것)...], 틀린 표시 번호, 이유)
ERR = [
 (18, [5], [('those preparing for', 'preparing', 'preparing'), ('projects that demand', 'that', 'what'), ('that demand a', 'demand', 'demand'), ('and resourceful environment', 'resourceful', 'resourceful')], 1, "선행사 academic projects + 주격 관계대명사 → that (what ✘ — what은 선행사를 품음)"),
 (18, [7], [('would greatly benefit', 'greatly', 'greatly'), ('greatly benefit students', 'benefit', 'benefit'), ('by providing', 'providing', 'provide'), ('time to focus', 'to focus', 'to focus')], 2, "전치사 by + 동명사 → providing"),
 (18, [8], [('will consider this', 'consider', 'consider'), ('toward improving', 'improving', 'improve'), ('better supporting', 'supporting', 'supporting')], 1, "toward(전치사) + 동명사 → improving / and better supporting과 병렬"),
 (19, [15], [('That meant', 'meant', 'meant'), ('would call very', 'call', 'called'), ('with the results', 'results', 'results')], 1, "조동사 would + 동사원형 → call"),
 (19, [22], [('excitement, knowing', 'knowing', 'known'), ('whatever happened', 'happened', 'happened'), ('could be involved', 'be involved', 'be involved')], 0, "분사구문의 주어 = I(내가 알면서) → 능동 knowing"),
 (19, [18, 19], [('I was coming round', 'was coming', 'was coming'), ('heard him say', 'say', 'say'), ('let her know', 'know', 'to know')], 2, "사역동사 let + 목적어 + 동사원형 → know / 지각동사 hear + O + 동사원형 say ✔"),
 (20, [25], [('if there are many', 'are', 'is'), ('can disappear before', 'disappear', 'disappear'), ('before class starts', 'starts', 'starts')], 0, "there + be + 주어(many pressing demands, 복수) → are"),
 (20, [27], [('minutes to get your', 'to get', 'to get'), ('choose to waste', 'to waste', 'wasting'), ('a great start', 'great', 'great')], 1, "choose + to부정사 → to waste"),
 (20, [30], [('you should establish', 'establish', 'establish'), ('to develop your class', 'to develop', 'to develop'), ('an effective start', 'effective', 'effectively')], 2, "명사 start 수식 → 형용사 effective (an effectively start ✘)"),
 (21, [5], [('pool because atoms', 'because', 'because of'), ('forever travel around', 'travel', 'travel'), ('and among us', 'among', 'among')], 0, "뒤에 절(atoms forever travel ~) → 접속사 because (because of + 명사)"),
 (21, [9], [('There are atoms', 'are', 'is'), ('body that have existed', 'that', 'that'), ('have existed since', 'have existed', 'have existed'), ('time, recycling throughout', 'recycling', 'recycling')], 0, "There + be + atoms(복수) → are"),
 (21, [2], [('When you breathe', 'breathe', 'breathe'), ('atoms that you inhale', 'that', 'what'), ('are exhaled in', 'are exhaled', 'are exhaled')], 1, "선행사 the atoms + 목적격 관계대명사 → that (what ✘)"),
 (22, [16], [('might not realize it', 'realize', 'realize'), ('can burn many', 'burn', 'burning'), ('or turning compost', 'turning', 'turning')], 1, "조동사 can + 동사원형 → burn"),
 (22, [18], [('fit, making it', 'making', 'made'), ('making it accessible', 'accessible', 'accessible'), ('way to stay active', 'to stay', 'to stay')], 0, "분사구문(결과) → making it accessible (made ✘ — 동사 두 개가 접속사 없이 이어짐)"),
 (22, [24], [('from watching your', 'watching', 'watching'), ('can also boost', 'boost', 'boosts'), ('grow and thrive', 'thrive', 'thrive')], 1, "조동사 can + 동사원형 → boost"),
 (23, [1], [('humans have taken', 'have taken', 'have taken'), ('tools that translate', 'translate', 'translates'), ('phenomena that we', 'that', 'that')], 1, "선행사 tools(복수) → translate"),
 (23, [4], [('Some of these take', 'take', 'take'), ('form of expanding', 'expanding', 'expanding'), ('images based on', 'based', 'based'), ('sounds that are normally', 'are', 'is')], 3, "선행사 sounds(복수) → are"),
 (24, [8], [('research have claimed', 'have claimed', 'have claimed'), ('since there is a', 'is', 'is'), ('the former caused', 'caused', 'causing')], 2, "that절 안 주어 the former의 동사 자리 → caused (causing ✘ — 동사 없음)"),
 (24, [12], [('discovery is the result', 'is', 'is'), ('experimentation led to', 'led', 'leading')], 1, "that절(evidence that ~)에도 동사 필요 → led"),
 (24, [14], [('discoveries played a', 'played', 'played'), ('a more substantial role', 'substantial', 'substantially'), ('researchers have led', 'have led', 'have led'), ('us to believe', 'to believe', 'to believe')], 1, "명사 role 수식 → 형용사 substantial"),
 (26, [6], [('he founded Ocean', 'founded', 'founded'), ('methods to study', 'to study', 'to study'), ('without harming them', 'harming', 'harm')], 2, "전치사 without + 동명사 → harming"),
 (26, [3, 4], [('he discovered that', 'discovered', 'discovered'), ('whales make long', 'make', 'makes'), ("They're known as", 'known', 'known')], 1, "that절 주어 humpback whales(복수) → make"),
 (26, [2], [('He studied biology', 'studied', 'studied'), ('eventually earned his', 'earned', 'earning'), ('University in 1961', 'in', 'in')], 1, "and로 studied와 병렬 → earned (earning ✘ — 동사 자리)"),
 (29, [14], [('If put into', 'put', 'put'), ('likely to panic', 'to panic', 'to panic'), ('or hit themselves', 'hit', 'hitting'), ('hit themselves repeatedly', 'themselves', 'themselves')], 2, "either die ~ or hit ~ 병렬 → hit (are likely to 뒤 동사원형)"),
 (29, [16], [('There is no mammal', 'is', 'is'), ('species that the first', 'that', 'that'), ('area had more', 'had', 'had'), ('domesticate than gazelles', 'than', 'as')], 3, "비교급 more ~ → than (as ✘)"),
 (29, [11], [('and programmed for', 'programmed', 'programming'), ('for instant flight', 'instant', 'instant'), ('they perceive a threat', 'perceive', 'perceive')], 0, "nervous, fast와 나란히 be동사 are의 보어 → programmed(프로그램된, 수동)"),
 (30, [1], [('a species born in', 'born', 'born'), ('resources were limited', 'were', 'were'), ('cooperate is complicated', 'is', 'are')], 2, "주어 our natural tendency(단수) → is"),
 (30, [5], [('because they are nice', 'are', 'are'), ('survival depends on', 'depends', 'depend'), ('they know that they', 'that', 'that')], 1, "주어 their survival(단수) → depends"),
 (30, [7], [('more, combined with', 'combined', 'combined'), ('folk," starts to create', 'starts', 'start')], 1, "주어 Our desire(단수) → starts (combined with ~는 삽입구)"),
 (31, [12], [('There will be highs', 'be', 'are'), ('water seeking its', 'seeking', 'seeking'), ('we are pulled toward', 'are pulled', 'are pulled')], 0, "will + 동사원형 → There will be"),
 (31, [13], [('first love fades', 'fades', 'fades'), ('and so does the despair', 'does', 'is')], 1, "앞 동사 fades(일반동사) → so does + 주어 (so is ✘)"),
 (31, [15, 16], [('lives, they are.', 'are', 'are'), ('like adults — adapt', 'adapt', 'adapts')], 1, "주어 the kids(복수) → adapt (— like adults —는 삽입)"),
 (31, [9], [('Whether we feel', 'Whether', 'Whether'), ('discontent, is not', 'is', 'is'), ('not determined merely', 'determined', 'determining')], 2, "Whether절이 '결정되는' 것 → 수동 is determined"),
 (32, [3], [('chemical builds up', 'builds up', 'builds up'), ('time awake increases', 'increases', 'increase')], 1, "as절 주어 time awake(단수) → increases"),
 (32, [6], [('might explain why', 'explain', 'explain'), ('you build up a', 'build', 'build'), ('sleep debt that you', 'that', 'that'), ('by sleeping longer', 'sleeping', 'sleep')], 3, "전치사 by + 동명사 → sleeping"),
 (32, [4], [('While you sleep', 'sleep', 'sleep'), ('body breaks down', 'breaks', 'break')], 1, "주어 your body(단수) → breaks"),
 (33, [4], [('next digit is uncertain', 'is', 'is'), ('uncertainty in knowing', 'knowing', 'knowing'), ('distance is larger than', 'is', 'are')], 2, "주어 the uncertainty(단수) → is (in knowing ~ distance는 수식어)"),
 (33, [7], [('I want to send', 'to send', 'to send'), ('need to know', 'to know', 'knowing'), ('more accurately', 'accurately', 'accurately')], 1, "need + to부정사 → to know"),
 (33, [2], [('Take, for example', 'Take', 'Take'), ('as measured at', 'measured', 'measuring')], 1, "거리가 '측정된' 것 → as measured (수동)"),
 (34, [8], [('infrastructure is seldom', 'is', 'are'), ('seldom counted in', 'counted', 'counted'), ('which tend to', 'tend', 'tend')], 0, "주어 the cost(단수) → is (of building ~ infrastructure는 수식어)"),
 (34, [2], [('In addition to solar', 'to', 'to'), ('have to build an', 'build', 'building'), ('industrial processes', 'processes', 'processes')], 1, "have to + 동사원형 → build"),
 (35, [5], [('McCarthy coined', 'coined', 'coined'), ('replacing the previously', 'replacing', 'replaced'), ('previously used expression', 'used', 'used')], 1, "분사구문(동시 상황) → replacing (replaced ✘ — 접속사 없이 동사 둘)"),
 (35, [3], [('history has dreamed', 'has dreamed', 'have dreamed'), ('dreamed of creating', 'creating', 'creating'), ('and thinking machines', 'thinking', 'thinking')], 0, "주어 literature(단수, 셀 수 없음) → has dreamed"),
 (36, [5], [('by eating plants', 'eating', 'eating'), ('and digging holes', 'digging', 'dig'), ('holes to collect', 'to collect', 'to collect')], 1, "by eating ~ and digging 병렬 → digging"),
 (36, [9], [('is so important', 'so', 'so'), ('not to stop and help', 'not to stop', 'not to stop'), ('stop and help the', 'help', 'helping')], 2, "not to stop and (to) help 병렬 → help"),
 (36, [8], [('Incredibly, a desert', 'Incredibly', 'Incredibly'), ('without taking in', 'taking', 'take')], 1, "전치사 without + 동명사 → taking"),
 (37, [11], [('resistance, which you', 'which', 'which'), ('feel, pushing you', 'pushing', 'pushed'), ('bicycle move forwards', 'move', 'move')], 1, "분사구문(공기 저항이 미는 것, 능동) → pushing"),
 (37, [12], [('When you apply', 'apply', 'apply'), ('could be generating', 'be generating', 'be generated'), ('axles rubbing on', 'rubbing', 'rubbing')], 1, "무엇이 마찰을 '만들어 내는지'(능동, 목적어 friction) → be generating"),
 (37, [5], [('slow down more suddenly', 'more', 'more'), ('more suddenly, in', 'suddenly', 'sudden')], 1, "동사 slow down 수식 → 부사 suddenly"),
 (38, [1], [('systems that allow random', 'allow', 'allows'), ('without having to', 'having', 'having'), ('reverse to find it', 'to find', 'to find')], 0, "선행사 nonlinear computer-based systems(복수) → allow"),
 (38, [2], [('can create a range', 'create', 'creating'), ('such as slow', 'such as', 'such as')], 0, "조동사 can + 동사원형 → create"),
 (38, [8], [('mistake is made', 'is made', 'is made'), ('is easily deleted', 'deleted', 'deleting'), ('can be added easily', 'be added', 'be added')], 1, "실수가 '지워지는' 것 → 수동 is deleted (and fixed와 병렬)"),
 (39, [2], [('In judging a person', 'judging', 'judging'), ('motives are relevant', 'are', 'is')], 1, "not only A but also B → B(her intentions and motives, 복수)에 수 일치 → are"),
 (39, [7], [('who always tries', 'tries', 'try'), ('never does, is not', 'is', 'is'), ('generally thought of', 'thought', 'thought')], 0, "선행사 A person(단수) → tries"),
 (39, [8], [('it may be said', 'be said', 'be said'), ('some results are necessary', 'are', 'is'), ('she is regarded', 'is regarded', 'is regarded')], 1, "주어 some results(복수) → are"),
 (40, [5], [('objects creates visual', 'creates', 'create'), ('that interfere with', 'interfere', 'interfere'), ('ability to see', 'to see', 'to see')], 0, "주어 The functional relationship(단수) → creates (we have with objects는 수식)"),
 (40, [3], [('when visualizing a hammer', 'visualizing', 'visualized'), ('we tend to', 'tend', 'tend')], 0, "when + 분사: 우리가 '떠올리는' 것(능동, 목적어 a hammer) → visualizing"),
 (40, [9], [('because of their flatness', 'of', 'of'), ('photographs often contain', 'contain', 'contain'), ('areas that appear', 'appear', 'appears')], 2, "선행사 areas(복수) → appear"),
 (41, [4], [('salesperson approached you', 'approached', 'approached'), ('you would feel the', 'feel', 'felt')], 1, "조동사 would + 동사원형 → feel"),
 (41, [11], [('If customers feel', 'feel', 'feel'), ('pressured or cornered', 'cornered', 'cornering')], 1, "고객이 '궁지에 몰린' 것 → 수동 cornered (pressured와 병렬)"),
 (41, [14], [('In situations where customers', 'where', 'which'), ('should give customers', 'give', 'give'), ('keep themselves accessible', 'accessible', 'accessible')], 0, "뒤가 완전한 절(customers really do want ~) → 관계부사 where (which ✘)"),
 (41, [12], [('has to promote', 'promote', 'promote'), ('environment that makes', 'makes', 'make')], 1, "선행사 a comfortable environment(단수) → makes"),
]
def ins_item(n, a, b, g, why):
    d, s0, e0 = NUM[n]; assert s0 <= a < g <= b <= e0, (n, a, g, b)
    a2 = max(a, g - 3); b2 = min(b, a2 + 6); a = max(a, min(a2, b2 - 6)); b = b2   # 한 문제 7줄 이내(자리 6개 이하)
    assert a < g <= b
    lines = [L(n, k) for k in range(a, b + 1)]; gi = g - a
    return {'lines': lines, 'given': gi, 'ex': '정답 ▶ %s\n근거 ▶ %s\n주어진 문장: %s' % (C[gi - 1], why, lines[gi])}
def err_item(n, ks, marks, w, why):
    s = ' '.join(L(n, k) for k in ks)
    pos = []
    for ctx, orig, shown in marks:
        assert s.count(ctx) == 1, (n, ctx, s.count(ctx))
        mm = [m.start() for m in re.finditer(r'(?<![A-Za-z])' + re.escape(orig) + r'(?![A-Za-z])', ctx)]; assert len(mm) == 1, (n, ctx, orig)
        p = s.index(ctx) + mm[0]; pos.append((p, p + len(orig), shown, orig))
    order = sorted(range(len(marks)), key=lambda i: pos[i][0]); marks = [marks[i] for i in order]; w = order.index(w); pos = [pos[i][:3] for i in order]   # 문장 순서대로 ①②③
    for (p1, e1, _), (p2, _, _) in zip(pos, pos[1:]): assert e1 <= p2, (n, '겹침')
    for p, e, shown in reversed(pos): s = s[:p] + '[[' + shown + ']]' + s[e:]
    wrong = [i for i, (_, o, sh) in enumerate(marks) if o != sh]; assert wrong == [w], (n, wrong, w)
    rest = ' '.join('%s %s ✔' % (C[i], sh) for i, (_, o, sh) in enumerate(marks) if i != w)
    return {'s': s, 'w': w, 'fix': marks[w][1], 'ex': '틀린 곳 ▶ %s %s → %s\n이유: %s\n나머지 ▶ %s' % (C[w], marks[w][2], marks[w][1], why, rest)}
# 기존 삽입 '주어진 문장'·오류찾기 문장과 겹침 검사
old_given = {it['lines'][it['given']] for d in PK for s in d['steps'] if s.get('type') == 'insert' for it in s['items']}
old_err = [re.sub(r'\[\[|\]\]', '', it['s']) for d in PK for s in d['steps'] if s.get('type') == 'error' for it in s['items']]
I = [(n, ins_item(n, a, b, g, why)) for n, a, b, g, why in INS]
for n, it in I: assert it['lines'][it['given']] not in old_given, (n, it['lines'][it['given']][:40])
E = [(e[0], err_item(*e)) for e in ERR]
for n, it in E:
    plain = re.sub(r'\[\[|\]\]', '', it['s'])
    for o in old_err: assert not (plain[:60] == o[:60]), (n, plain[:50])
GROUPS = [(18, 19, 20), (21, 22, 23), (24, 26, 29), (30, 31, 32), (33, 34, 35), (36, 37, 38), (39, 40, 41)]
days = []
for gi, grp in enumerate(GROUPS, 1):
    pas = []
    for n in grp:
        d, a, b = NUM[n]; rows = DAY[d]['passage']
        head = [r for r in rows[:a] if r[0] == '#'][-1]
        pas += [head] + [r for r in rows[a:b + 1]]
    ii = [it for n, it in I if n in grp]; ee = [it for n, it in E if n in grp]
    rng = '·'.join(str(n) if n != 41 else '41~42' for n in grp)
    days.append({'id': 'ie%d' % gi, 'name': '', 'range': '삽입·어법 최종 %d · %s' % (gi, rng),
                 'story': '삽입·어법 최종 완성 %d · %s번 · 새 삽입 %d + 어법 %d (기존과 안 겹침, 난이도 상)' % (gi, rng, len(ii), len(ee)), 'passage': pas,
                 'steps': [{'type': 'insert', 'title': '문장 삽입 최종', 'guide': '주어진 문장이 들어갈 곳을 고르세요. 앞뒤 연결어·지시어(This, These, Then, However…)가 가리키는 말을 꼭 찾아요. 해설의 근거까지 읽기!', 'items': ii},
                           {'type': 'error', 'title': '어법 최종', 'guide': '표시된 곳 중 어법상 틀린 곳 하나를 고르세요. 주어-동사 수 일치, 동사 자리 vs 준동사, 관계사, 병렬을 확인해요.', 'items': ee}]})
print(len(I), len(E), [(d['id'], len(d['steps'][0]['items']), len(d['steps'][1]['items'])) for d in days])
from collections import Counter
print('삽입 정답', dict(sorted(Counter(it['given'] for _, it in I).items())), '어법 정답', dict(sorted(Counter(it['w'] for _, it in E).items())))
if 'emit' in sys.argv:
    src = open(SRC, encoding='utf-8').read()
    src = re.sub(r'\n?/\* JS1IE-DAYS.*?/\* /JS1IE-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = json.dumps([d['id'] for d in days])
    src += ('/* JS1IE-DAYS: 12/5 9월 모고 삽입·어법 최종 완성 DAY ie1~ie7 맨 끝 (gen/js1ie/build.py · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return %s.indexOf(d.id)<0;}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1);});})();\n/* /JS1IE-DAYS */\n') % (json.dumps(days, ensure_ascii=False), ids)
    open(SRC, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.days.slice(-8).map(d=>d.name+' '+d.id).join(' | '))" % SRC]).decode())
