# 대진고2 이번 시험 세계관 (능률 오선영 3·4과 + 2026 고2 10월 학평 20~24·29~42) — 24칸
#  10월 23·24·31·33·37·41~42 = 안곡고2 10월, 35·38 = 안곡고2 추가지문 5·6과 같은 지문(원문 대조 일치) → ag2 데이터 그대로
import copy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ag2
U = 'h2-ne-oh-L3'
SRC_DAY = {}
X = []
def reuse(old, new):
    i = [k for k, x in enumerate(ag2.X) if x[0]['no'] == old][0]
    c = copy.deepcopy(ag2.X[i]); c[0]['no'] = new; X.append(c)
def add(no, ty, ti, sm, en, flow, key, fe, gs, gv, t, a_s, a_g, a_v, r):
    assert len(fe) == len(flow), no
    X.append((dict(no=no, ty=ty, ti=ti, sum=sm, en=en, flow=flow, key=key), fe, {'s': gs, 'v': gv}, t, {'S': a_s, 'G': a_g, 'V': a_v}, r))

SRC_DAY['3과 ❶❷❸'] = ['d1']
add('3과 ❶❷❸', '교과서', '집단 결정과 세 가지 투표 방식',
    ('집단 결정은 개인 선택처럼 간단하다', '의견이 엇갈리는 집단 결정 → <b>여러 투표 방식</b>을 비교해 보기로'),
    'Group decisions aren\'t as simple as personal ones — the council tried three voting methods.',
    ['개인 선택과 달리 집단 결정 = 다양한 의견 → 투표로 공정·효율', '그린빌 고 학생회: 기금 마련 3안(미술전·빵 바자회·자선 콘서트)', 'Akers 선생님: 익숙한 방식 말고 다른 방식을', 'FPTP · AV · 콩도르세 세 방식 → 결과가 다를까?', '20명이 선호 순서대로 기입(A·B·C, 예: CBA)'],
    'Voting is often used to make group decisions fairer and more efficient, and various voting methods have been developed over time.',
    ['Group decision-making is not as simple as our personal choices', 'an art show, a bake sale, and a charity concert', 'she encouraged them not to use the familiar voting method', 'the first-past-the-post (FPTP) method, the alternative vote (AV) method, and the Condorcet method', 'write down the options in order of preference'],
    [('①', 'Group decision-making is not <u>as</u> simple <u>as</u> our personal choices, <u>as</u> it involves numerous voices with differing opinions.', '✕ so ~ than', '◯ <b>as ~ as</b>(원급 비교) · 세 번째 as = <b>~ 때문에</b>', 'as의 두 가지 쓰임'),
     ('③', 'she encouraged them <u>not to use</u> the familiar voting method, but <u>to try</u> something different instead.', '✕ not using / trying', '◯ <b>encourage + O + not to V, but to V</b>', '다른 방식을 써 본 이유')],
    [('yield', '양보하다', '(결과를) 내다'), ('illustrate', '삽화를 그리다', '보여 주다(설명하다)'), ('in need', '필요 안에', '도움이 필요한(어려운)')],
    {'kt': '학생회 전체는 서로 다른 방식이 서로 다른 결과를 낼지 알아보고 싶어 했다.', 'k': 'The entire council was curious to find out if the different methods would yield different results.',
     'p': ['Different voting methods <b>may give different results</b>. (방식이 다르면 결과도 다를 수 있다)'],
     'sy': [('efficient', 'effective · productive', '효율적인'), ('conflicting', 'opposing · clashing', '상충하는'), ('yield', 'produce · generate', '(결과를) 내다')],
     'c': ['선택지 기호: A = <b>미술전</b> · B = <b>빵 바자회</b> · C = <b>자선 콘서트</b> / 학생회 <b>20명</b>', 'Akers 선생님 = 익숙한 방식을 <b>쓰지 말고</b> 다른 방식을 써 보라고 권함']},
    [("Group decisions are as simple as personal choices", '개인 선택만큼 간단 ✕'), ("The council used only one voting method", '한 가지 방식만 ✕ — 세 가지'), ("Ms. Akers told them to use the familiar method", '익숙한 방식을 쓰라 ✕ — 다른 방식을')],
    [('fill', [('as … as … as', 'as ~ as 원급 비교 · 세 번째 as = ~ 때문에'), ('so … than … as', '원급 비교의 짝은 as ~ as'), ('as … than … as', 'as의 짝은 as'), ('as … as … what', '이유를 나타내는 접속사 → as')]),
     ('fill', [('not to use … to try', 'encourage + O + not to V, but to V'), ('not using … to try', 'encourage + O + to V(부정은 not to V)'), ('not to use … trying', 'but 뒤도 to V로 병렬'), ("don't use … to try", 'encourage + O + to V')])],
    [('if the different methods would <u>yield</u> different results', [('to produce', '(결과를) 내다'), ('to give way to traffic', '양보하다 — 다른 뜻'), ('to vote', '투표하다'), ('to hide', '숨기다')]),
     ('The following story <u>illustrates</u> how these different voting methods work', [('shows or explains with an example', '보여 주다(설명하다)'), ('draws pictures for a book', '삽화를 그리다 — 다른 뜻'), ('hides', '숨기다'), ('changes', '바꾸다')])],
    "The student council decided to compare three voting methods for one group decision")

SRC_DAY['3과 ❹❺'] = ['d2']
add('3과 ❹❺', '교과서', '최다 득표제와 대체 투표제',
    ('가장 많은 표를 받으면 다수의 지지를 받은 것', 'FPTP는 <b>과반 없이도 승리</b> 가능, AV는 <b>2순위 표</b>가 결과를 뒤집기도'),
    'Winning the most votes isn\'t winning a majority — and second preferences can decide an AV vote.',
    ['FPTP: 1순위 최다 득표가 승리, 2·3순위 무시 → 정치 선거에 흔함', '결과: C(자선 콘서트) 8표 > B 7 > A 5 → C 승리', '약점: 과반 없이 승리 가능(8/20 = 40%)', 'AV: 1라운드 50% 초과 필요 → 최소 득표 A 탈락, 2순위로 재분배(B+4, C+1)', 'B 11 : C 9 → 빵 바자회 승리 / 약점: 2순위가 1순위보다 큰 영향'],
    'It is possible to win a vote without the support of the majority.',
    ['whichever gets the most first-preference votes wins', 'it received 8 first-preference votes, while option A received 5 and option B received 7', 'It is possible to win a vote without the support of the majority.', 'it needs to get more than 50% of the first-preference votes', 'allows second-preference votes to have a greater influence than first-preference votes'],
    [('①', 'Voters are given several options, and <u>whichever</u> gets the most first-preference votes <u>wins</u>.', '✕ which / win', '◯ <b>whichever</b> = 어느 것이든(주어 명사절) → 단수 <b>wins</b>', 'FPTP의 정의'),
     ('①', '<u>Neither</u> the second <u>nor</u> third preference <u>matters</u> at all, so they are ignored.', '✕ Either / or / matter', '◯ <b>neither A nor B</b> → B(단수)에 수일치 → matters', '짝 + 수일치')],
    [('majority', '전공(major)', '과반수(다수)'), ('redistribute', '다시 그리다', '재분배하다'), ('eliminate', '선거(election)', '탈락시키다(제거하다)')],
    {'kt': '그것은 때때로 2순위 표가 1순위 표보다 더 큰 영향력을 갖게 한다.', 'k': 'It sometimes allows second-preference votes to have a greater influence than first-preference votes.',
     'p': ['FPTP can win <b>without a majority</b>; AV lets <b>second choices</b> decide. (FPTP는 과반 없이, AV는 2순위가 결정)'],
     'sy': [('majority', 'most · bulk', '과반수'), ('eliminate', 'remove · exclude', '탈락시키다'), ('uncomplicated', 'simple · straightforward', '간단한')],
     'c': ['숫자: FPTP = C 8 · B 7 · A 5 → <b>C</b>(40%) / AV = A 탈락(B+4, C+1) → <b>B 11 : C 9</b>', 'FPTP에서 2·3순위는 <b>완전히 무시</b> / AV는 1라운드에 <b>50% 초과</b> 필요']},
    [("FPTP always picks the option most people support", 'FPTP는 늘 다수 지지 ✕ — 40%로 승리'), ("In the AV method, the charity concert won", 'AV에서 자선 콘서트 승리 ✕ — 빵 바자회'), ("The AV method ignores second preferences", 'AV는 2순위 무시 ✕ — 재분배')],
    [('fill', [('whichever … wins', 'whichever = 어느 것이든(주어 명사절) · 단수 wins'), ('whichever … win', 'whichever절이 주어 → 단수'), ('which … wins', '"~하는 것은 무엇이든" → whichever'), ('whichever … winning', '동사 자리예요')]),
     ('fill', [('Neither … nor … matters', 'neither A nor B → B(third preference, 단수)에 수일치'), ('Either … nor … matters', '짝: neither – nor'), ('Neither … or … matters', '짝: neither – nor'), ('Neither … nor … mattering', '동사 자리예요')])],
    [('without the support of the <u>majority</u>', [('more than half of the people', '과반수(다수)'), ('a main subject at college', '전공 — major와 혼동'), ('a few people', '소수 — 반대'), ('a leader', '지도자')]),
     ('the 5 council members\' votes were <u>redistributed</u>', [('shared out again in a new way', '재분배된'), ('drawn again', '다시 그려진'), ('thrown away', '버려진'), ('counted only once', '한 번만 세어진')])],
    "FPTP can choose a winner without a majority, while AV can let second preferences decide")

SRC_DAY['3과 ❻❼'] = ['d3']
add('3과 ❻❼', '교과서', '콩도르세 방식 · 완벽한 투표는 없다',
    ('완벽한 투표 방식이 하나 있다', '콩도르세 = <b>둘씩 비교</b> — 어떤 방식도 <b>완벽하지 않다</b> → 이해하면 더 나은 결정자'),
    'No voting method is flawless — understanding their pros and cons makes us better decision-makers.',
    ['콩도르세: 가능한 모든 쌍을 둘씩 비교(A–B, B–C, A–C)', 'A > B, B > C, A > C (모두 11 : 9) → A(미술전) 승리', '약점: 복잡 + 승자를 못 정할 때도(선택지가 많을수록)', '방식마다 승자가 다름 → 학생회는 콩도르세 선택', '완벽한 방식 X, 장단점 이해 → <b>더 나은 결정자</b>'],
    'No voting system is flawless or clearly superior to another.',
    ['comparing the voters\' preferences between each possible pair of options', 'it would be considered the winner', 'it sometimes fails to select a winner', 'the winner differed with each method', 'No voting system is flawless or clearly superior to another.'],
    [('②', '<u>As</u> option A, the art show, <u>was preferred</u> to both of the other options, it would be considered the winner.', '✕ Despite / preferred', '◯ <b>As</b> = ~ 때문에 · A가 "선호되는" → <b>수동</b>', '콩도르세의 승자'),
     ('⑤', 'All of these efforts are designed <u>not</u> to make decision-making difficult and inefficient, <u>but</u> to help us make better decisions as a society.', '✕ 결정을 어렵게 하려는 것', '◯ <b>not A but B</b> = A가 아니라 B', '여러 방식을 연구하는 이유')],
    [('flawless', '바닥(floor) 없는', '결점 없는(완벽한)'), ('superior', '감독자(supervisor)', '우월한(더 나은)'), ('weigh', '무게를 달다', '따져 보다(저울질하다)')],
    {'kt': '의사 결정을 더 잘 이해할 때, 우리 스스로 더 나은 의사 결정자가 될 가능성이 더 크다.', 'k': 'When we understand decision-making better, we are more likely to become better decision-makers ourselves.',
     'p': ['Every voting system has <b>pros and cons</b>. (모든 투표 방식에는 장단점이 있다)'],
     'sy': [('flawless', 'perfect · impeccable', '완벽한'), ('superior', 'better · preferable', '우월한'), ('intense', 'fierce · heated', '치열한')],
     'c': ['콩도르세 결과: A > B · B > C · A > C (<b>모두 11 : 9</b>) → <b>A 미술전</b> 승리', '세 방식의 승자: FPTP = <b>C</b> · AV = <b>B</b> · 콩도르세 = <b>A</b> (학생회는 콩도르세 선택)']},
    [("One voting method is clearly better than all others", '하나가 확실히 우월 ✕ — 완벽한 방식 없음'), ("All three methods chose the same winner", '세 방식 같은 승자 ✕ — 모두 달랐음'), ("The Condorcet method always selects a winner", '항상 승자를 정함 ✕ — 못 정할 때도')],
    [('fill', [('As … was preferred', 'As = ~ 때문에 · A가 "선호되는" 것 → 수동'), ('As … preferred', 'A가 선호하는 게 아니라 선호되는 것'), ('Despite … was preferred', 'despite 뒤에는 명사(구)'), ('As … was preferring', '수동 = be + p.p.')]),
     ('mean', [('The efforts aim to help us decide better, not to make deciding harder', 'not A but B = A가 아니라 B'), ('The efforts aim to make decision-making difficult', '반대'), ('The efforts aim to make decisions faster but less accurate', '본문과 무관'), ('The efforts have no clear purpose', '목적이 분명해요')])],
    [('No voting system is <u>flawless</u>', [('perfect; without any faults', '결점 없는(완벽한)'), ('without a floor', '바닥이 없는 — 착각'), ('useless', '쓸모없는'), ('popular', '인기 있는')]),
     ('understanding all of the possible voting methods and <u>weighing</u> their pros and cons', [('considering carefully', '따져 보기'), ('measuring how heavy something is', '무게 달기 — 글자 뜻'), ('ignoring', '무시하기 — 반대'), ('voting for', '투표하기')])],
    "No voting method is perfect, so understanding their pros and cons helps us decide better")

SRC_DAY['4과 ❶~❸'] = ['p1', 'p2']
add('4과 ❶~❸', '교과서', '전자 폐기물과 수리할 권리',
    ('고장 나면 새로 사는 게 합리적', '<b>전자 폐기물</b> 급증 → <b>수리할 권리</b> 운동: 고치기 쉽게'),
    'Buying new isn\'t the answer — e-waste is growing, so the right-to-repair movement makes fixing easier.',
    ['Liz: 노트북 파손 → 수리를 망설임 → 새로 사면 전자 폐기물', '전자 폐기물 = 버린 전자기기, 납 등 유독 물질 → 건강·환경 위험', '2021 5,740만 톤(2014 대비 37%↑), 2030엔 16년 만에 2배 예상', '버리는 이유: 분해 어려움·공식 센터만·설명서·부품을 못 구함', '수리할 권리: 정보 공개·부품 공급·맞춤 소프트웨어 허용·수리 쉬운 설계'],
    'If you own a product, you have the right to fix it yourself or bring it to a technician of your choice.',
    ['getting rid of the old one and purchasing a new one might seem like a more reasonable option', 'Due to toxic materials contained in these products, such as lead', 'a total of 57.4 million metric tons of e-waste was generated worldwide', 'One reason many people dispose of their damaged devices is that they are too difficult to repair.', 'make information about their products available to everyone'],
    [('②', 'efforts are being made to address this problem, most <u>of which</u> <u>are focused</u> on making products easier to repair.', '✕ of them / is focused', '◯ most <b>of which</b>(관계대명사) = 노력의 대부분 → 복수 <b>are</b> · 수동', '대응의 방향'),
     ('④', 'a device may be difficult to disassemble, or its manufacturer may require that it <u>be brought</u> to an official service center <u>to be fixed</u>.', '✕ is brought / to fix', '◯ <b>require that + (should) 원형</b> · 기기가 "고쳐지는" → <b>to be p.p.</b>', '수리가 어려운 이유')],
    [('discard', '카드(card)', '버리다'), ('hazard', '우연', '위험 요소'), ('disassemble', '모이다(assemble)', '분해하다')],
    {'kt': '전문가들은 2030년까지 매년 발생하는 전자 폐기물의 양이 불과 16년 만에 두 배가 될 것이라고 예측한다.', 'k': 'Experts predict that by 2030, the amount of e-waste generated annually will have doubled in just 16 years.',
     'p': ['Making devices <b>easier to repair</b> can cut e-waste. (수리하기 쉽게 → 전자 폐기물 감소)'],
     'sy': [('toxic', 'poisonous · harmful', '유독한'), ('dispose of', 'discard · throw away', '버리다'), ('legislation', 'law · statute', '법률')],
     'c': ['숫자: 2021 <b>5,740만 톤</b> · 2014 대비 <b>37%</b>↑ · 2030 → <b>16년 만에 2배</b>', '수리할 권리 <b>4가지</b>: 정보 공개 · 부품·도구 · 소프트웨어 허용 · 쉬운 설계']},
    [("Buying a new laptop is always the best choice", '새로 사는 게 늘 최선 ✕'), ("The amount of e-waste is decreasing", '전자 폐기물 감소 ✕ — 급증'), ("All companies let customers use any repair shop", '모든 회사가 허용 ✕ — 막는 곳이 많음')],
    [('fill', [('of which … are focused', 'most of which = 노력의 대부분(관계대명사) · 복수 → are'), ('of them … are focused', '접속사 없이 절이 둘 ✕ → of which'), ('of which … is focused', 'most of efforts(복수) → are'), ('of what … are focused', '선행사 efforts가 있어요')]),
     ('fill', [('be brought … to be fixed', 'require that + (should) 원형 · 기기가 "고쳐지는" → to be fixed'), ('is brought … to be fixed', '요구의 that절 → 동사원형'), ('be brought … to fix', '기기가 고치는 게 아니라 고쳐지는 것'), ('brings … to be fixed', '요구 that절 + 수동 → be brought')])],
    [('e-waste is a serious health and environmental <u>hazard</u>', [('a danger', '위험 요소'), ('a chance event', '우연 — 옛 뜻'), ('a benefit', '이득 — 반대'), ('a law', '법')]),
     ('a device may be difficult to <u>disassemble</u>', [('to take apart', '분해하다'), ('to put together', '조립하다 — assemble(반대)'), ('to turn on', '켜다'), ('to buy', '사다')])],
    "E-waste is rising fast, so the right-to-repair movement wants products to be easier to fix")

SRC_DAY['4과 ❹❺'] = ['p3']
add('4과 ❹❺', '교과서', '프랑스의 수리 가능성 지수',
    ('지수는 프랑스 안에서만 영향을 준다', '<b>수리 쉬운 정도</b>를 점수·색으로 → 소비자 선택·제조사 변화 → <b>세계 확산</b>'),
    'The index isn\'t just a French label — it guides buyers, pushes makers, and may spread worldwide.',
    ['2021.1 프랑스: 5개 품목에 수리 가능성 지수 의무', '0~10점 + 색 → 사기 전에 수리 난이도 확인', '반영: 수리 정보·분해·부품 가격 / 빨강 낮음 = 어려움, 초록 높음 = 쉬움', '두 효과: 소비자의 정보에 근거한 선택 + 제조사가 수리 쉽게', '프랑스에 팔려면 표시 → <b>다른 나라도 따를</b> 것'],
    'The index was designed to have two positive effects.',
    ['five categories of electronic devices', 'see how easily the product can be repaired', 'the ease of disassembly, and the price of spare parts', 'it allows consumers to make informed decisions', 'more countries around the world following France\'s innovative lead'],
    [('①', 'a bill that requires that every manufacturer <u>include</u> a "repairability index" on five categories …', '✕ includes', '◯ <b>require that + (should) 동사원형</b>', '당위의 that절'),
     ('③', 'repairing the product will be difficult, <u>whereas</u> a high number on a green label <u>indicates</u> that the product is easy to repair.', '✕ because / indicate', '◯ <b>whereas = 반면에</b>(대조) · 주어 a high number(단수)', '색·점수 함정')],
    [('at a glance', '유리잔에서', '한눈에'), ('informed', '알려 준', '정보에 근거한'), ('spare', '여가', '여분의(예비의)')],
    {'kt': '그 지수가 성공한다면, 우리는 전 세계의 더 많은 나라가 프랑스의 혁신적인 선례를 따르는 것을 보게 될 것이라고 예상할 수 있다.', 'k': 'If the index is successful, we can anticipate seeing more countries around the world following France\'s innovative lead.',
     'p': ['The index helps <b>buyers choose and makers improve</b>. (구매자는 선택, 제조사는 개선)'],
     'sy': [('anticipate', 'expect · foresee', '예상하다'), ('innovative', 'groundbreaking · novel', '혁신적인'), ('transition', 'shift · changeover', '전환')],
     'c': ['색·점수: <b>빨강 + 낮은 점수</b> = 수리 어려움 / <b>초록 + 높은 점수</b> = 수리 쉬움 (반대로 바꾼 선지 주의)', '대상 <b>5개 품목</b>: 스마트폰·노트북·세탁기·TV·잔디깎이 / <b>2021년 1월</b>']},
    [("The index affects only companies based in France", '프랑스 회사만 ✕ — 프랑스에서 팔려는 모든 회사'), ("A red label means the product is easy to repair", '빨강 = 쉬움 ✕ — 어려움'), ("The index covers every kind of product", '모든 제품 ✕ — 5개 품목')],
    [('fill', [('include', 'require that + (should) 동사원형'), ('includes', '요구의 that절 → 동사원형'), ('included', '요구의 that절 → 동사원형'), ('including', 'that절에는 동사')]),
     ('fill', [('whereas … indicates', 'whereas = 반면에(대조) · 주어 a high number(단수)'), ('because … indicates', '빨강 ↔ 초록 대조 → whereas'), ('whereas … indicate', '주어 a high number는 단수'), ('whereas … indicating', '동사 자리예요')])],
    [('Information at a <u>Glance</u>', [('seen quickly, all at once', '한눈에'), ('in a drinking glass', '유리잔에 — 글자 착각'), ('after a long study', '오래 연구한 뒤 — 반대'), ('in secret', '몰래')]),
     ('it allows consumers to make <u>informed</u> decisions', [('based on good information', '정보에 근거한'), ('formal', '격식을 갖춘'), ('quick', '빠른'), ('random', '무작위의 — 반대')])],
    "France's repairability index helps consumers choose and pushes makers to design repairable products")

SRC_DAY['4과 ❻❼'] = ['p4']
add('4과 ❻❼', '교과서', '리페어 카페와 수리하는 세상',
    ('수리는 전문가만 할 수 있다', '<b>리페어 카페</b>에서 함께 고치며 기술 공유 → 수리가 일상인 <b>지속 가능한 미래</b>'),
    'Repair isn\'t only for experts — Repair Cafés help people fix things together for a sustainable future.',
    ['도구·재료·조언만 있으면 상당 부분 스스로 수리 가능', '리페어 카페 = 무료 모임 장소, 자원봉사 전문가가 조언·교육', '2009 암스테르담 첫 카페 → 30개국 이상', '폐기물 방지 + 기술·지식 공유 + 지속 가능한 관점', 'Liz라면: 직접 교체 or 카페 → 전자 폐기물이 훨씬 적은 미래'],
    'Along with preventing damaged items from becoming e-waste, these cafés also encourage people to share their invaluable skills and knowledge …',
    ['they can repair much of the damage ... by themselves', 'free meeting places where people can gather together and fix their broken devices', 'The first Repair Café was opened in the Netherlands in the city of Amsterdam in 2009.', 'share their invaluable skills and knowledge', 'people will generate far less e-waste'],
    [('③', 'It was <u>such</u> a success <u>that</u> the idea soon spread to neighboring countries.', '✕ so a success', '◯ <b>such + a + 명사 + that</b> = 너무 ~해서 …', '빠르게 퍼진 이유'),
     ('⑤', '<u>If</u> that <u>were</u> the case, her options <u>wouldn\'t be</u> limited to paying for expensive repairs or throwing away her laptop and buying a new one.', '✕ is / won\'t be', '◯ <b>가정법 과거</b>: If + were, would + 원형', 'Liz의 다른 선택지')],
    [('invaluable', '가치 없는(in-)', '매우 귀중한'), ('staff', '지팡이', '직원을 두다(운영하다)'), ('foster', '양부모', '기르다(촉진하다)')],
    {'kt': '사실, 이 지속 가능한 세상은 우리가 함께 노력한다면 모두가 누릴 수 있는 미래이다.', 'k': 'In fact, this sustainable world is a future we can all enjoy if we work toward it together.',
     'p': ['Fixing things together builds <b>a more sustainable world</b>. (함께 고치면 더 지속 가능한 세상)'],
     'sy': [('invaluable', 'priceless · precious', '매우 귀중한'), ('foster', 'promote · cultivate', '촉진하다'), ('maintenance', 'upkeep · care', '유지 관리')],
     'c': ['invaluable = <b>매우 귀중한</b> — 가치 없는 ✕ (in-이 붙어도 반대말이 아님)', '첫 카페 = <b>2009</b> 네덜란드 <b>암스테르담</b> → <b>30개국</b> 이상 / <b>무료</b>, 자원봉사 전문가']},
    [("Only professionals can repair electronic devices", '전문가만 수리 ✕'), ("Repair Cafés charge high fees for repairs", '비싼 수리비 ✕ — 무료'), ("The first Repair Café opened in Paris", '파리 ✕ — 암스테르담')],
    [('fill', [('such … that', 'such + a + 명사(success) + that'), ('so … that', 'so 뒤에는 형용사·부사 — 명사구 앞은 such'), ('such … what', '짝은 that'), ('too … that', 'too의 짝은 to')]),
     ('fill', [("If … were … wouldn't be", '가정법 과거: If + were, would + 원형'), ("If … is … wouldn't be", '현재 사실의 반대 → 과거형(were)'), ("If … were … won't be", '가정법 주절 → would'), ("If … were … wouldn't being", 'would 뒤 동사원형')])],
    [('share their <u>invaluable</u> skills and knowledge', [('extremely useful and precious', '매우 귀중한'), ('worthless', '가치 없는 — 착각(반대)'), ('cheap', '값싼'), ('secret', '비밀의')]),
     ('they <u>foster</u> a sustainable perspective', [('to encourage the development of', '촉진하다(기르다)'), ('to adopt a child', '입양해 기르다 — 다른 뜻'), ('to destroy', '없애다 — 반대'), ('to hide', '숨기다')])],
    "Repair Cafés let people fix devices together, building a sustainable future with less e-waste")

SRC_DAY['20'] = ['q20']
add('20', '주장', '정원사 같은 부모',
    ('아이를 이상적인 모습으로 깎아 만들어야 한다', '부모는 <b>정원사</b>처럼 환경만 주고 <b>스스로의 속도</b>로 자라게 해야'),
    'Parents shouldn\'t carve children like carpenters — they should be gardeners who let them grow at their own pace.',
    ['삶은 가능성으로 가득', '정원사형: 알맞은 환경 + 자기 속도 → 호기심·창의성·독립성', '목수형: 이상형으로 "깎기" → 자율성 상실, 지시 따르기에 익숙', '그런 아이는 커서 방향 감각을 잃음', '부모 = 햇빛·비·비옥한 흙을 주는 정원사 → 스스로 "지도"를 찾게'],
    'As parents, our role should be that of gardeners, providing sunlight, rain, and fertile soil, allowing children to grow naturally at their own pace.',
    ['Life is full of possibilities.', 'let children grow at their own pace', 'always try to "shape" children into our ideal image', 'quickly lose their sense of direction as they grow', 'helping children find their own "map"'],
    [('②', 'If we, like gardeners, provide a suitable environment and let children <u>grow</u> at their own pace', '✕ to grow / growing', '◯ <b>사역동사 let + 목적어 + 동사원형</b>', '정원사형 부모'),
     ('④', 'because they are used to <u>being arranged</u> for, rather than actively <u>choosing</u> their path.', '✕ be arranged / chosen', '◯ <b>be used to + -ing</b>(~에 익숙) · 아이가 "정해지는" 수동 being p.p. · rather than 뒤 병렬 -ing', '방향 잃는 이유')],
    [('spontaneously', '자발적으로 — 억지로 ✕', '자발적으로(저절로)'), ('autonomy', '자동화', '자율성'), ('fertile', '불모의', '비옥한')],
    {'kt': '부모로서 우리의 역할은 정원사의 역할이어야 하는데, 햇빛과 비와 비옥한 흙을 제공하여 아이들이 자기 속도로 자연스럽게 자라게 하는 것이다.', 'k': 'As parents, our role should be that of gardeners, providing sunlight, rain, and fertile soil, allowing children to grow naturally at their own pace.',
     'p': ['Parents should <b>nurture, not shape</b>, their children. (깎지 말고 길러라)'],
     'sy': [('autonomy', 'independence · self-direction', '자율성'), ('initiative', 'drive · enterprise', '주도성'), ('carve', 'shape · sculpt', '깎아 만들다')],
     'c': ['정원사 ◯ ↔ 목수 ✕ — 비유 대상을 바꾼 선지 주의 (목수 = 이상형으로 "깎는" 부모)', 'that of gardeners: <b>that = the role</b> (대명사 반복 회피)']},
    [("Parents should shape children into an ideal image", '이상형으로 깎기 ✕ — 목수형'), ("Children need strict instructions to find direction", '엄격한 지시 ✕ — 오히려 방향 상실'), ("Gardening is a good hobby for families", '실제 원예 ✕ — 비유')],
    [('fill', [('grow', 'let + 목적어 + 동사원형'), ('to grow', 'let은 to 없이 원형'), ('growing', 'let + 목적어 + 원형'), ('grew', 'let 뒤 목적격보어는 원형')]),
     ('fill', [('being arranged … choosing', 'be used to + -ing · 수동 being p.p. · 병렬 -ing'), ('be arranged … choosing', 'be used to의 to는 전치사 → -ing'), ('being arranging … choosing', '아이가 "정해지는" 수동'), ('being arranged … chosen', 'rather than 뒤 능동 -ing 병렬')])],
    [('they will <u>spontaneously</u> explore the world', [('naturally, on their own', '자발적으로'), ('unwillingly', '마지못해 — 반대'), ('rarely', '드물게'), ('carefully', '조심스럽게')]),
     ('they will gradually lose <u>autonomy</u>', [('the ability to act independently', '자율성'), ('automation by machines', '자동화 — 착각'), ('friends', '친구'), ('health', '건강')])],
    "Parents should act like gardeners, letting children grow at their own pace instead of shaping them")

SRC_DAY['21'] = ['q21']
add('21', '함축', '이자와 시간의 가치',
    ('이자는 빌려준 사람의 욕심일 뿐', '이자 = <b>위험 + 기회비용</b>의 값 → 돈에 <b>시간의 가치</b>가 반영(손안의 새 한 마리)'),
    'Interest isn\'t just greed — it prices risk and waiting, so money now is worth more than money later.',
    ['차입·대출이 사람의 시간 인식을 바꿈', '예: 5년간 연 10% 이자로 빌려줌', '이자 = 못 돌려받을 위험 + 직접 못 쓰는 기회비용', '기간이 길수록 위험↑ · 기다림↑', '돈의 값에 시간의 가치 반영 = 손안의 새 한 마리가 숲속 두 마리보다'],
    'This price factors in the value of time.',
    ['consider what the rate of interest does to people\'s perception of time', 'at an interest rate of 10 percent per year for five years', 'the risk of you not being repaid and the opportunity cost', 'The longer the term of the loan, the higher the chance you won\'t be paid back', 'a bird in the hand is worth two in the bush'],
    [('③', 'the money lent has a cost that reflects the risk of you not <u>being repaid</u>', '✕ be repaid / been repaid', '◯ 전치사 of + <b>동명사</b> · you(의미상 주어)가 "돌려받는" 수동 → <b>being p.p.</b>', '이자의 정체'),
     ('④', '<u>The longer</u> the term of the loan, <u>the higher</u> the chance you won\'t be paid back', '✕ Longer … higher', '◯ <b>the 비교급 ~, the 비교급 …</b> = ~할수록 더 …하다', '기간과 위험')],
    [('perception', '수용(reception)', '인식'), ('opportunity cost', '기회 제공비', '기회비용(포기한 것의 가치)'), ('worthwhile', '쓸모없는', '할 가치가 있는')],
    {'kt': '대출 기간이 길수록, 정의상 알 수 없는 더 먼 미래의 일이기 때문에 돈을 돌려받지 못할 가능성은 더 높아진다.', 'k': 'The longer the term of the loan, the higher the chance you won\'t be paid back because it is further into the future',
     'p': ['Interest is the <b>price of waiting and risk</b>. (이자 = 기다림과 위험의 값)'],
     'sy': [('perception', 'view · understanding', '인식'), ('repay', 'pay back · refund', '갚다'), ('factor in', 'take into account · include', '고려에 넣다')],
     'c': ['"a bird in the hand ~" = <b>지금 가진 돈이 미래의 더 많은 돈보다 가치 있다</b> (현재 > 미래)', '이자 = 빌리는 사람에겐 <b>비용</b>, 빌려주는 사람에겐 <b>수입</b> — 바꾼 선지 주의']},
    [("Money loses its value only because of inflation", '물가 상승만 ✕ — 위험·기회비용'), ("Lending money for a long time is the safest choice", '장기 대출이 안전 ✕ — 위험↑'), ("Interest is a cost only to the lender", '빌려준 사람의 비용 ✕ — 빌리는 사람의 비용')],
    [('fill', [('being repaid', 'of + 동명사 · 돌려받는 수동 → being p.p.'), ('be repaid', '전치사 of 뒤 → 동명사'), ('been repaid', '전치사 of 뒤 → being'), ('being repay', '수동 → being + p.p.')]),
     ('fill', [('The longer … the higher', 'the 비교급, the 비교급'), ('Longer … the higher', '앞에도 the 필요'), ('The longer … higher', '뒤에도 the 필요'), ('The long … the high', '비교급(longer, higher) 필요')])],
    [('people\'s <u>perception</u> of time', [('the way something is understood', '인식'), ('a welcome party', '환영회 — reception 착각'), ('a measurement', '측정'), ('a payment', '지불')]),
     ('In order to make this <u>worthwhile</u> for the lender', [('worth the effort or cost', '할 가치가 있는'), ('useless', '쓸모없는 — 반대'), ('dangerous', '위험한'), ('free of charge', '무료의')])],
    "Interest puts a price on time because lending money involves risk and waiting")

SRC_DAY['22'] = ['q22']
add('22', '요지', '콘텐츠 제작자의 사회적 책임',
    ('제작자는 자기 상품 홍보만 잘하면 된다', '영향력 있는 플랫폼 → <b>사회·환경적 책임</b>을 지고 긍정적 변화에 써야'),
    'Content creators shouldn\'t just promote products — they must use their platform responsibly for positive change.',
    ['사회·환경적 책임 = 제작자의 중요한 윤리적 고려 사항', '세계적 인식↑ → 작업의 넓은 영향을 고려하도록 요구받음', '기후 변화·사회 정의·윤리적 소비 다루기', '청중의 태도·행동에 영향 → 긍정적 변화에 쓸 책임', '예: 지속 가능한 제품 홍보 → 인식 제고·사회적 영향'],
    'Content creators have a platform that can influence their audience\'s attitudes and behaviors, and they have a responsibility to use that platform for positive change.',
    ['has become an increasingly important ethical consideration', 'are being called upon to consider the broader impact of their work', 'climate change, social justice, and ethical consumerism', 'they have a responsibility to use that platform for positive change', 'promoting environmentally sustainable products'],
    [('②', 'many content creators <u>are being called upon</u> to consider the broader impact of their work.', '✕ are calling / is being called', '◯ <b>현재진행 수동</b>(be being p.p.) · 주어 creators(복수)', '요구받는 제작자'),
     ('⑥', 'Ethical content creators <u>not only</u> focus on promoting their products or services <u>but also</u> consider the values and causes they support, <u>ensuring</u> that', '✕ and also / ensure', '◯ <b>not only A but also B</b> · 결과 <b>분사구문 -ing</b>', '윤리적 제작자의 모습')],
    [('consideration', '배려 — 친절', '고려 사항'), ('cause', '원인', '대의(신념·운동)'), ('align with', '줄 서다', '~와 일치하다')],
    {'kt': '콘텐츠 제작자는 청중의 태도와 행동에 영향을 줄 수 있는 플랫폼을 가지고 있으며, 그 플랫폼을 긍정적 변화를 위해 사용할 책임이 있다.', 'k': 'Content creators have a platform that can influence their audience\'s attitudes and behaviors, and they have a responsibility to use that platform for positive change.',
     'p': ['With influence comes <b>responsibility for positive change</b>. (영향력엔 책임이 따른다)'],
     'sy': [('responsibility', 'duty · obligation', '책임'), ('promote', 'advertise · advocate', '홍보하다'), ('meaningful', 'significant · substantial', '의미 있는')],
     'c': ['요지 = 제작자는 <b>사회·환경적 책임</b>을 고려해야 — "상품 홍보 전략"은 ✕', 'causes = <b>대의</b>(평등·정의 같은 신념) — "원인"으로 읽지 말 것']},
    [("Content creators should focus only on selling their products", '상품 판매만 ✕'), ("Audiences are not influenced by content creators", '영향 없음 ✕ — 태도·행동에 영향'), ("Environmental issues are too difficult for creators to discuss", '다루기 어려움 ✕ — 다뤄야 함')],
    [('fill', [('are being called upon', '현재진행 수동 · 복수 주어'), ('are being call upon', '수동 → p.p.(called)'), ('is being called upon', '주어 creators는 복수'), ('are been called upon', '진행 수동 → are being')]),
     ('fill', [('not only … but also … ensuring', 'not only A but also B · 분사구문 -ing'), ('not only … and also … ensuring', '짝은 but also'), ('not … but also … ensuring', 'not only가 짝'), ('not only … but also … ensure', '콤마 뒤 접속사 없음 → 분사구문')])],
    [('an increasingly important ethical <u>consideration</u>', [('a factor to think about', '고려 사항'), ('kindness to others', '배려 — 다른 뜻'), ('a payment', '보수'), ('a rule', '규칙')]),
     ('ensuring that their content <u>aligns with</u> their social and environmental principles', [('matches; agrees with', '~와 일치하다'), ('stands in a line', '줄 서다 — 착각'), ('goes against', '어긋나다 — 반대'), ('competes with', '경쟁하다')])],
    "Content creators should take social and environmental responsibility and use their influence for positive change")

reuse('10월 23', '23'); SRC_DAY['23'] = ['q23']
reuse('10월 24', '24'); SRC_DAY['24'] = ['q24']

SRC_DAY['29'] = ['q29']
add('29', '어법', '생존의 허들과 유아 사망률',
    ('옛날에도 대부분 무사히 성인이 되었다', '과거엔 <b>초기 허들</b>이 매우 높아 많은 아이가 일찍 사망 → 19세기까지 계속'),
    'Survival used to be no easy race — early hurdles were so high that many died before reaching adulthood.',
    ['생존 = 매년 허들을 넘는 경주', '초기 허들이 매우 높아 많이 쓰러짐', '인류는 자연 상태에 가까웠고, 자연은 생명을 낭비', '개코원숭이 약 1/4이 1년 안에 사망 · 농경 사회 영아도 비슷', '수렵채집인 1/4 첫 돌 전, 1/4 번식 전 사망 → 아니었다면 인구 급증이 훨씬 일찍'],
    'The early hurdles were once very high, and many people fell before clearing the first few.',
    ['a race in which a hurdle has to be jumped every year', 'many people fell before clearing the first few', 'nature is extremely wasteful of life', 'Almost a quarter of baboons born in the wild die before they are a year old', 'the huge recent growth in human population would have occurred much earlier'],
    [('④', 'From only a very small number of figs <u>will</u> even one of many seeds <u>become</u> a fig tree.', '✕ will … becomes', '◯ <b>부정어(only) + 부사구 문두 → 도치</b>: 조동사 will + 주어 + 동사원형', '자연의 낭비'),
     ('⑧', '<u>Had it been</u> otherwise, the huge recent growth in human population <u>would have occurred</u> much earlier.', '✕ It had been / will have occurred', '◯ <b>If 생략 도치</b>(Had it been = If it had been) + <b>would have p.p.</b> = 가정법 과거완료', '결론')],
    [('demographically', '민주적으로', '인구통계학적으로'), ('mortality', '도덕성(morality)', '사망률'), ('reproduce', '재생산=복사', '번식하다')],
    {'kt': '만약 그렇지 않았다면, 최근의 엄청난 인구 증가는 훨씬 더 일찍 일어났을 것이다.', 'k': 'Had it been otherwise, the huge recent growth in human population would have occurred much earlier.',
     'p': ['High early death rates <b>kept population growth slow</b> for a long time. (높은 초기 사망률 → 오랫동안 느린 인구 증가)'],
     'sy': [('mortality', 'death rate · fatality', '사망률'), ('wasteful', 'extravagant · lavish', '낭비하는'), ('ancestor', 'forebear · predecessor', '조상')],
     'c': ['mortality(사망률) ↔ morality(도덕성) — 철자 함정', '숫자: 개코원숭이 <b>1/4</b> 1년 내 사망 · 수렵채집인 <b>1/4</b> 첫 돌 전 + <b>1/4</b> 번식 전 · <b>19세기</b>까지']},
    [("Most children in the past easily survived to adulthood", '쉽게 생존 ✕ — 초기 허들이 높음'), ("Nature carefully protects every young life", '자연이 보호 ✕ — 생명을 낭비'), ("Human population grew quickly in ancient times", '고대에 급증 ✕ — 최근에야 급증')],
    [('fill', [('will … become', '부정어구 도치: 조동사 + 주어 + 원형'), ('will … becomes', '조동사 will 뒤 → 원형'), ('will … becoming', '조동사 will 뒤 → 원형'), ('would … became', '조동사 뒤 → 원형')]),
     ('fill', [('Had it been … would have occurred', 'If 생략 도치 + would have p.p.'), ('It had been … would have occurred', '접속사 없이 절 두 개 ✕ → 도치 Had it been'), ('Has it been … would have occurred', '가정법 과거완료 → Had'), ('Had it been … will have occurred', '가정법 과거완료 주절 → would have p.p.')])],
    [('Infant <u>mortality</u> rates for humans', [('the number of deaths', '사망(률)'), ('moral values', '도덕성 — morality 착각'), ('birth', '출생 — 반대'), ('health care', '의료')]),
     ('didn\'t live long enough to <u>reproduce</u>', [('to have babies', '번식하다'), ('to copy a document', '복사하다 — 다른 뜻'), ('to work', '일하다'), ('to move away', '이주하다')])],
    "In the past, very high early death rates kept many humans from reaching adulthood")

SRC_DAY['30'] = ['q30']
add('30', '어휘', '말보다 믿는 비언어 신호',
    ('사람들은 말의 내용을 더 믿는다', '말과 몸짓이 <b>충돌</b>하면 사람들은 <b>비언어 신호</b>를 더 믿는다'),
    'People don\'t trust words most — when words and body language conflict, they believe the nonverbal signals.',
    ['McMahan 연구: 비언어 신호의 우세 확인', '특히 메시지가 충돌할 때(말 ≠ 몸짓) 두드러짐', '비언어가 말과 안 맞으면 말로 조종하려는 시도는 실패', '이유: 사람들은 비언어를 더 신뢰', '예: 시선 피하며 억지 미소 / 퉁명한 표정으로 "기꺼이 맡았다"'],
    'This is because people trust nonverbal messages more than verbal ones.',
    ['confirmed the dominance of nonverbal signals', 'situations with conflicting messages', 'likely to fail if the accompanying nonverbal communication does not match the spoken message', 'people trust nonverbal messages more than verbal ones', 'your colleague tells you with a grumpy expression'],
    [('③', 'Attempts to manipulate another person verbally <u>are</u> therefore likely to fail if the accompanying nonverbal communication <u>does not match</u> the spoken message.', '✕ is / do not match', '◯ 주어 <b>Attempts</b>(복수) → are · 주어 communication(단수) → does', '조종 실패'),
     ('⑥', 'You might not believe that they enjoyed <u>replacing</u> you while you were gone.', '✕ to replace', '◯ <b>enjoy + 동명사</b>(-ing)', '동료의 속마음')],
    [('pronounced', '발음된', '두드러진'), ('manipulate', '수리하다', '(교묘히) 조종하다'), ('grumpy', '활기찬', '퉁명스러운(언짢은)')],
    {'kt': '이것은 사람들이 언어적 메시지보다 비언어적 메시지를 더 신뢰하기 때문이다.', 'k': 'This is because people trust nonverbal messages more than verbal ones.',
     'p': ['When words and body language clash, <b>the body wins</b>. (말과 몸짓이 다르면 몸짓을 믿는다)'],
     'sy': [('dominance', 'superiority · predominance', '우세'), ('conflicting', 'contradictory · clashing', '상충하는'), ('inclined', 'likely · disposed', '~하는 경향이 있는')],
     'c': ['어휘 문제 포인트: 충돌 상황에서 비언어 우세가 <b>두드러졌다(pronounced)</b> · 사람들은 말을 <b>덜(less)</b> 믿는다', 'ones = <b>messages</b> (verbal ones = verbal messages)']},
    [("People trust spoken words more than body language", '말을 더 믿음 ✕ — 반대'), ("Nonverbal signals matter only when people agree", '일치할 때만 ✕ — 충돌할 때 두드러짐'), ("A forced smile makes words more believable", '억지 미소 → 더 믿음 ✕ — 덜 믿음')],
    [('fill', [('are … does not match', 'Attempts(복수) → are · communication(단수) → does'), ('is … does not match', '주어는 Attempts(복수)'), ('are … do not match', 'communication은 단수'), ('are … not matching', 'if절에 동사 필요 → does not match')]),
     ('fill', [('replacing', 'enjoy + -ing'), ('to replace', 'enjoy는 동명사만 목적어'), ('replace', 'enjoy 뒤 → -ing'), ('replaced', 'enjoy 뒤 → -ing')])],
    [('The phenomenon, however, was especially <u>pronounced</u>', [('very noticeable', '두드러진'), ('spoken aloud', '발음된 — 다른 뜻'), ('hidden', '숨겨진 — 반대'), ('rare', '드문')]),
     ('Attempts to <u>manipulate</u> another person verbally', [('to control someone unfairly', '조종하다'), ('to repair', '수리하다'), ('to praise', '칭찬하다'), ('to ignore', '무시하다')])],
    "When verbal and nonverbal messages conflict, people trust the nonverbal ones more")

reuse('10월 31', '31'); SRC_DAY['31'] = ['q31']

SRC_DAY['32'] = ['q32']
add('32', '빈칸', '정의는 법정에서',
    ('여론의 압력으로 재판하는 게 민주적이다', '대중문화·SNS 압력은 해롭다 → 정의는 <b>법정</b>에서, <b>여론에 휘둘리지 않게</b>'),
    'Justice isn\'t for the public square of social media — it belongs in courts, immune to popular pressure.',
    ['대중문화 = 전통과 이어 주는 문화적 유대를 약화', '→ 가족·학교 같은 중간 기관의 역할 축소', '법원 = 공동체의 정상적·조화로운 기능에 중요한 전통 기관', 'SNS로 판결에 압력 → 습관적 문화가 됨 = 해로움', '정의는 공공 광장(SNS)이 아닌 법정에서, 여론의 압력과 무관하게'],
    'In a democratic state of law, the appropriate place to judge and make justice is the court and in a way that is immune to popular pressure.',
    ['a weakening factor of the cultural ties that unite people to their traditions', 'weakens the intermediary institutions in society', 'courts are traditional social institutions', 'people turn to social networks to put pressure on judicial decisions', 'Justice must not be done in the public square'],
    [('③', 'this practice is popularized and becomes a habitual form of culture, <u>which</u> is harmful.', '✕ that / it', '◯ <b>콤마 + which</b> = 계속적 용법(앞 내용 전체) · that은 콤마 뒤 ✕', '왜 해로운가'),
     ('⑤', 'the appropriate place to judge and make justice <u>is</u> the court', '✕ are', '◯ 주어 <b>the place</b>(단수) → is · to judge and make는 수식어', '정답 문장')],
    [('intermediary', '중급의', '중간(매개)의'), ('judicial', '공정한', '사법의(재판의)'), ('immune', '면역 — 병만', '영향받지 않는')],
    {'kt': '민주적인 법치 국가에서 재판하고 정의를 실현할 적절한 장소는 법정이며, 그것도 대중의 압력에 영향받지 않는 방식이어야 한다.', 'k': 'In a democratic state of law, the appropriate place to judge and make justice is the court and in a way that is immune to popular pressure.',
     'p': ['Courts, <b>not social media crowds</b>, should decide justice. (정의는 SNS 군중이 아닌 법정이)'],
     'sy': [('diminish', 'reduce · lessen', '줄이다'), ('harmonious', 'peaceful · cooperative', '조화로운'), ('immune', 'resistant · unaffected', '영향받지 않는')],
     'c': ['public square = 오늘날의 <b>SNS(가상 공간)</b> — 실제 광장 아님', '대중문화가 <b>약화</b>시키는 것 = 전통과의 유대 · 중간 기관(가족·학교) — 강화 ✕']},
    [("Social media pressure helps courts make fair decisions", 'SNS 압력이 공정 ✕ — 해로움'), ("Mass culture strengthens families and schools", '강화 ✕ — 약화'), ("Justice should be decided by popular vote", '여론 투표 ✕ — 법정에서')],
    [('fill', [('which', '콤마 + which(앞 절 전체)'), ('that', 'that은 계속적 용법(콤마 뒤) ✕'), ('what', '선행사(앞 절)가 있음 → which'), ('it', '접속사 없이 절 두 개 ✕')]),
     ('fill', [('is', '주어 the place(단수) → is'), ('are', '주어 place는 단수'), ('being', '문장의 동사 필요'), ('to be', '문장의 동사 필요')])],
    [('weakens the <u>intermediary</u> institutions in society', [('in between, connecting two sides', '중간(매개)의'), ('intermediate level', '중급의 — 착각'), ('international', '국제적인'), ('final', '최종의')]),
     ('in a way that is <u>immune</u> to popular pressure', [('not affected by', '영향받지 않는'), ('open to', '열려 있는 — 반대'), ('sensitive to', '민감한 — 반대'), ('famous for', '유명한')])],
    "Justice should be done in courts free from social media pressure, not in the public square")

reuse('10월 33', '33'); SRC_DAY['33'] = ['q33']

SRC_DAY['34'] = ['q34']
add('34', '빈칸', '상호 연결과 복잡한 실패',
    ('연결될수록 시스템은 안전해진다', '<b>상호 의존</b>이 커져 작은 실패가 즉시 퍼짐 → <b>복잡한 실패</b>의 온상'),
    'Connection doesn\'t mean safety — interdependence lets small failures spread instantly into complex failure.',
    ['SNS·금융 산업이 모두를 연결 → 지구 반대편 실수에도 취약', '예전엔 기관들이 분리되어 바깥 오류로부터 완충', '이제 그렇지 않음: 정보 디지털화↑, 자율 통신 시스템 → 무한한 고장 가능성', '상호 의존 = 복잡한 실패의 온상', '분리되던 것이 부딪히면 예측 어려움 → 연결성이 작은 실패를 즉시 확산'],
    'This interdependence is a breeding ground for complex failure.',
    ['making us vulnerable to human error taking place on the other side of the world', 'most of our institutions were separate and thereby buffered', 'That is no longer the case.', 'gave rise to an infinite variety of potential breakdowns', 'interconnectedness instantly spreads the impact of small failures'],
    [('②', 'The global financial industry links every bank and countless households in every country, making us <u>vulnerable</u> to human error <u>taking place</u> on the other side of the world.', '✕ vulnerably / taken place', '◯ make + 목적어 + <b>형용사</b> 보어 · error가 "일어나는" 능동 → <b>-ing</b>(take place는 자동사)', '연결의 대가'),
     ('③', 'years ago most of our institutions <u>were</u> separate and thereby <u>buffered</u> from the effects of errors outside their walls.', '✕ was / buffering', '◯ <b>most of + 복수명사</b> → were · 기관이 "보호받은" 수동 <b>p.p.</b>', '예전의 모습')],
    [('household', '가사 노동', '가구(가정)'), ('buffer', '뷔페', '완충하다(보호하다)'), ('breeding ground', '번식장 — 동물만', '온상(생겨나기 좋은 곳)')],
    {'kt': '정보 기술은 새로운 취약점을 만드는데, 상호 연결성이 작은 실패의 영향을 즉시 퍼뜨리기 때문이다.', 'k': 'Information technology creates new vulnerabilities because interconnectedness instantly spreads the impact of small failures.',
     'p': ['The more <b>connected</b> systems are, the faster <b>small errors spread</b>. (연결될수록 작은 오류가 빨리 퍼진다)'],
     'sy': [('vulnerable', 'exposed · susceptible', '취약한'), ('interdependence', 'interconnection · mutual reliance', '상호 의존'), ('breakdown', 'failure · malfunction', '고장')],
     'c': ['예전 = <b>분리·완충</b> / 지금 = <b>연결·취약</b> — 시점을 바꾼 선지 주의', '빈칸 핵심어: interdependence = <b>breeding ground for complex failure</b>']},
    [("Connecting systems makes them safer from errors", '연결 → 안전 ✕ — 취약'), ("Institutions today are more separate than in the past", '지금 더 분리 ✕ — 예전이 분리'), ("Small failures stay small in a digital world", '작게 머묾 ✕ — 즉시 확산')],
    [('fill', [('vulnerable … taking place', 'make + 목적어 + 형용사 · 자동사 take place → -ing'), ('vulnerably … taking place', '보어 자리 → 형용사'), ('vulnerable … taken place', 'take place는 자동사 → 수동 불가'), ('vulnerable … takes place', '이미 동사 links가 있음 → 분사')]),
     ('fill', [('were … buffered', 'most of institutions(복수) · 보호받은 수동'), ('was … buffered', 'most of + 복수명사 → were'), ('were … buffering', '기관이 "보호받은" 수동'), ('were … buffer', 'were 뒤 → p.p.')])],
    [('separate and thereby <u>buffered</u> from the effects of errors', [('protected from harm', '보호된(완충된)'), ('served as a meal', '뷔페 — 착각'), ('exposed', '노출된 — 반대'), ('connected', '연결된 — 반대')]),
     ('This interdependence is a <u>breeding ground</u> for complex failure', [('a place where something develops easily', '온상'), ('a farm for animals', '사육장 — 직역'), ('a solution', '해결책'), ('a wall against', '방어벽 — 반대')])],
    "Growing interdependence makes complex failure likely because small errors spread instantly")

reuse('추가 5', '35'); SRC_DAY['35'] = ['q35']

SRC_DAY['36'] = ['q36']
add('36', '순서', '디자이너는 사용자가 아니다',
    ('디자이너가 제품을 가장 잘 이해한다', '디자이너는 <b>너무 가까워</b> 객관적으로 못 봄 → <b>사용성 테스트</b>로 실제 사용자를 관찰'),
    'Designers aren\'t the user — they need usability testing with real users to see their work objectively.',
    ['진리: 디자이너는 사용자가 아니다', '만든 것에 너무 가까워 객관적으로 못 봄', '최고의 UI = 실제 사용자 관찰로 만들어진 것', '방법: 사용성 테스트 → 문제 발견·기회 발견·행동·선호 파악', '대표 사용자의 결과로 이후 수정에 반영'],
    'A simple truth that designers must embrace in order to create more effective products and experiences is the fact that we are not the user.',
    ['is the fact that we are not the user', 'We\'re much too close to what we build to objectively see it', 'shaped by observations of real users', 'An incredibly effective way is with usability testing.', 'through subsequent revisions based on the findings from representative users'],
    [('①', 'A simple truth that designers must embrace in order to create more effective products and experiences is the fact <u>that</u> we are not the user.', '✕ which / what', '◯ <b>동격의 that</b>: the fact = that 이하(완전한 절)', '핵심 진리'),
     ('②', 'We\'re much <u>too</u> close to what we build <u>to objectively see</u> it', '✕ so … to', '◯ <b>too ~ to …</b> = 너무 ~해서 …할 수 없다', '왜 사용자가 아닌가')],
    [('embrace', '포옹하다만', '받아들이다'), ('usability', '재사용성', '사용 편의성'), ('subsequent', '이전의', '그다음의')],
    {'kt': '우리는 우리가 만드는 것에 너무 가까이 있어서 그것을 객관적으로 보고 사용자가 그것과 어떻게 상호작용할지 이해할 수 없다.', 'k': 'We\'re much too close to what we build to objectively see it and understand how users will interact with it.',
     'p': ['Designers must <b>watch real users</b>, not trust their own view. (자기 눈 말고 실제 사용자를 관찰하라)'],
     'sy': [('embrace', 'accept · adopt', '받아들이다'), ('objectively', 'impartially · neutrally', '객관적으로'), ('uncover', 'reveal · discover', '밝혀내다')],
     'c': ['too ~ to = <b>너무 ~해서 …할 수 없다</b> (부정 의미 놓치지 말 것)', '사용성 테스트 목표 3가지: <b>문제 발견 · 기회 발견 · 행동·선호 파악</b>']},
    [("Designers understand their products better than anyone", '디자이너가 가장 잘 앎 ✕ — 너무 가까워 못 봄'), ("Usability testing is a waste of time for designers", '시간 낭비 ✕ — 매우 효과적'), ("Users should design products by themselves", '사용자가 직접 디자인 ✕ — 관찰해 반영')],
    [('fill', [('that', '동격 that + 완전한 절'), ('which', '뒤가 완전한 절 → 동격 that'), ('what', '선행사 the fact가 있음'), ('when', 'the fact와 동격 → that')]),
     ('fill', [('too … to objectively see', 'too ~ to …'), ('so … to objectively see', 'so의 짝은 that'), ('too … objectively seeing', 'too의 짝은 to부정사'), ('too … that objectively see', 'too의 짝은 to')])],
    [('A simple truth that designers must <u>embrace</u>', [('to accept willingly', '받아들이다'), ('to hug only', '껴안다 — 한 가지 뜻만'), ('to reject', '거부하다 — 반대'), ('to forget', '잊다')]),
     ('through <u>subsequent</u> revisions', [('coming after', '그다음의'), ('earlier', '이전의 — 반대'), ('secret', '비밀의'), ('expensive', '비싼')])],
    "Designers are not the user, so they should improve their designs through usability testing with real users")

reuse('10월 37', '37'); SRC_DAY['37'] = ['q37']
reuse('추가 6', '38'); SRC_DAY['38'] = ['q38']

SRC_DAY['39'] = ['q39']
add('39', '삽입', '결을 거슬러 읽는 사회사가',
    ('사회사가는 엘리트 기록을 그대로 믿는다', '평범한 사람의 기록이 부족 → 엘리트 문서를 <b>결을 거슬러</b> 읽어 침묵·소문 속 단서를 찾음'),
    'Social historians don\'t take elite sources at face value — they read them against the grain for hints about ordinary people.',
    ['사회사가도 다양한 1차 자료 사용', '사회사 = 엘리트보다 평범한 사람 중심', '비엘리트는 교육 부족 → 기록이 적고, 남겨도 보관소에 잘 안 남음', '기록의 편향 → 매우 창의적이어야 함', '엘리트 문서를 결을 거슬러 읽기: 침묵·끊김·소문에서 노예의 태도·행동 단서'],
    'Yet rather than simply take such sources at face value, they read them "against the grain".',
    ['draw from a variety of primary sources', 'Social history often emphasizes ordinary people rather than elites.', 'these materials rarely ended up in archives', 'social historians have to be very creative in their work', 'examine the silences, interruptions, rumors, and other details'],
    [('④', 'these materials rarely ended up in archives <u>where</u> they could be preserved and made available to researchers.', '✕ which / there', '◯ 선행사 archives(장소) + <b>완전한 절</b> → 관계부사 <b>where</b>', '기록이 사라진 이유'),
     ('④', 'Even when they <u>did produce</u> documentation, these materials rarely ended up in archives', '✕ "did = 과거에 했다"만', '◯ <b>강조의 do</b>: did + 동사원형 = "실제로 정말" 만들었을 때조차', '앞 문장과 대조')],
    [('elite', '엘리베이터', '엘리트(상류층)'), ('archive', '아치(건축)', '기록 보관소'), ('at face value', '얼굴 값', '액면 그대로')],
    {'kt': '하지만 그들은 그러한 자료를 단순히 액면 그대로 받아들이기보다는 "결을 거슬러" 읽는다.', 'k': 'Yet rather than simply take such sources at face value, they read them "against the grain".',
     'p': ['Historians look for <b>what elite records leave out</b>. (엘리트 기록이 빠뜨린 것을 찾는다)'],
     'sy': [('emphasize', 'stress · highlight', '강조하다'), ('substantial', 'considerable · significant', '상당한'), ('preserve', 'conserve · keep', '보존하다')],
     'c': ['against the grain = <b>쓴 사람 의도와 반대로</b> 읽기 (침묵·소문까지 단서로)', '삽입 단서: Yet(그러나) / Even when they did(강조) — 앞 문장 "기록을 안 남겼다"와 이어짐']},
    [("Social historians accept elite records exactly as written", '그대로 믿음 ✕ — 결을 거슬러 읽음'), ("Ordinary people left many written records", '많은 기록 ✕ — 기록 부족'), ("Social history focuses mainly on kings and leaders", '왕·지도자 ✕ — 평범한 사람')],
    [('fill', [('where', '장소 선행사 + 완전한 절 → where'), ('which', '뒤가 완전한 절 → 관계부사'), ('what', '선행사 archives가 있음'), ('there', '접속사 역할 필요')]),
     ('mean', [('Even when they really did produce documentation', '강조의 do = 실제로, 정말'), ('Even when they did not produce documentation', '부정 ✕ — 반대'), ('Even when they asked others to produce it', '사역 ✕'), ('Even when they will produce documentation', '시제 ✕ — 과거')])],
    [('rather than simply take such sources <u>at face value</u>', [('as true without questioning', '액면 그대로'), ('based on someone\'s looks', '외모로 — 직역 착각'), ('at a low price', '싼값에'), ('with doubt', '의심하며 — 반대')]),
     ('did not produce <u>substantial</u> amounts of documentation', [('large; considerable', '상당한'), ('tiny', '아주 적은 — 반대'), ('fake', '가짜의'), ('secret', '비밀의')])],
    "Because ordinary people left few records, social historians read elite sources against the grain")

SRC_DAY['40'] = ['q40']
add('40', '요약', '돌고래의 병렬 처리 뇌',
    ('돌고래 뇌는 소리 정보를 하나씩 차례로 처리한다', '<b>특화된 영역</b>들이 나눠 맡아 <b>병렬</b>로 처리 → 더 빠르고 효율적'),
    'Dolphin brains don\'t process echoes one by one — specialized areas work in parallel, making it fast and efficient.',
    ['돌고래 뇌: 반향정위 전용 특화 영역 → 더 빠르고 적은 에너지', '핵심 적응: 청각 경로 → 신호가 청각 피질로 빠르게 전달', '다른 포유류와 달리 영역별로 다른 측면 담당', '타이밍 / 주파수 / 세기 분담 → 순차가 아닌 병렬 처리', '조립 라인 비유: 일 분담 → 훨씬 빠르고 효율적'],
    'This specialization allows the dolphin\'s brain to process echo information in parallel, rather than sequentially.',
    ['evolved specialized areas dedicated to echolocation', 'One key adaptation is the structure of the dolphin\'s auditory pathway.', 'unlike many other mammals, dolphins have a highly specialized auditory cortex', 'process echo information in parallel, rather than sequentially', 'By dividing the work among specialized areas'],
    [('①', 'Dolphins\' brains have evolved specialized areas dedicated to echolocation, <u>allowing</u> them <u>to process</u> acoustic information more quickly', '✕ allowing … process', '◯ 결과 <b>분사구문 -ing</b> · <b>allow + 목적어 + to부정사</b>', '특화의 효과'),
     ('⑤', 'Some areas may be responsible for analyzing the timing of echoes, <u>while</u> others <u>focus</u> on the frequency content', '✕ during / focuses', '◯ <b>while(반면에) + 절</b> · others(복수) → focus', '분업의 모습')],
    [('acoustic', '음향 — 시각 ✕', '소리(음향)의'), ('sequentially', '동시에', '순차적으로'), ('dedicated to', '헌신적인 사람', '~ 전용의')],
    {'kt': '이러한 특화는 돌고래의 뇌가 반향 정보를 순차적으로가 아니라 병렬로 처리할 수 있게 해 준다.', 'k': 'This specialization allows the dolphin\'s brain to process echo information in parallel, rather than sequentially.',
     'p': ['Like an assembly line, <b>division of labor</b> makes the dolphin brain fast. (조립 라인처럼 분업 → 빠름)'],
     'sy': [('specialized', 'dedicated · specific', '특화된'), ('transmit', 'send · convey', '전달하다'), ('efficiently', 'productively · economically', '효율적으로')],
     'c': ['요약문 핵심: <b>specialized</b>(특화) + <b>parallel</b>(병렬) ↔ sequential(순차) — 반대로 바꾼 선지 주의', 'unlike many other mammals = 돌고래만의 특징 (다른 포유류와 같다 ✕)']},
    [("Dolphins process echoes one step at a time", '하나씩 순차 ✕ — 병렬'), ("Dolphin brains use more energy for sound", '에너지 더 씀 ✕ — 적게 씀'), ("All mammals have the same auditory cortex as dolphins", '모든 포유류 동일 ✕ — 돌고래만 특화')],
    [('fill', [('allowing … to process', '분사구문 + allow 목적어 to부정사'), ('allowing … process', 'allow + 목적어 + to부정사'), ('allowing … processing', 'allow + 목적어 + to부정사'), ('allow … to process', '콤마 뒤 접속사 없음 → 분사구문')]),
     ('fill', [('while … focus', 'while + 절 · others(복수)'), ('while … focuses', 'others는 복수'), ('during … focus', 'during 뒤엔 명사(절 ✕)'), ('while … focusing', '절의 동사 필요')])],
    [('to process <u>acoustic</u> information more quickly', [('related to sound', '소리의'), ('related to sight', '시각의 — 착각'), ('chemical', '화학의'), ('emotional', '감정의')]),
     ('in parallel, rather than <u>sequentially</u>', [('one after another', '순차적으로'), ('at the same time', '동시에 — 반대(parallel)'), ('randomly', '무작위로'), ('slowly', '천천히')])],
    "Dolphin brains process echoes quickly by dividing the work among specialized areas in parallel")

reuse('10월 41·42', '41·42'); SRC_DAY['41·42'] = ['q41']

C = [x[0] for x in X]; FE = {x[0]['no']: x[1] for x in X}; G = {x[0]['no']: x[2] for x in X}; T = {x[0]['no']: x[3] for x in X}
A = {x[0]['no']: x[4] for x in X}; R = {x[0]['no']: x[5] for x in X}
SCHOOL = '대진고2'; SRCLINE = '능률(오선영) 3·4과 본문 + 2026 고2 10월 학평 20~24·29~42번'; TAG = '능률34과_10월모고'
SUB1 = '① 3·4과 본문 · 10월 모고 20~24번'; SUB2 = '② 10월 모고 29~42번'
