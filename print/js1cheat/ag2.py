# 안곡고2 이번 시험 세계관 (2026 고2 9월 24·29·30·34·38·41~42 + 10월 23·24·31·33·37·41~42 + 2025 고3 6월 24·35·40·41~42
#  + 영어Ⅱ 추가지문 1~6 + 천재(조수경) 5과 본문) — 24칸. 9월 6지문·추가지문 1은 중산고2와 같은 지문 → 그 데이터 그대로 씀
import copy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data2 import C as C2
from flowen2 import FE as FE2
from gramw2 import G as G2
from topw2 import T as T2
sys.path.insert(0, '/home/claude/srcrepo/gen/sgw')
import c2 as APP2
U = 'h2-mock-2609-angok'
SRC_DAY = {}
X = []
def reuse(old, new):
    c = copy.deepcopy([x for x in C2 if x['no'] == old][0]); c['no'] = new
    X.append((c, FE2[old], G2[old], T2[old], APP2.A[old], APP2.R[old]))
def add(no, ty, ti, sm, en, flow, key, fe, gs, gv, t, a_s, a_g, a_v, r):
    assert len(fe) == len(flow), no
    X.append((dict(no=no, ty=ty, ti=ti, sum=sm, en=en, flow=flow, key=key), fe, {'s': gs, 'v': gv}, t, {'S': a_s, 'G': a_g, 'V': a_v}, r))
for n in ('24', '29', '30', '34', '38'): reuse(n, '9월 ' + n); SRC_DAY['9월 ' + n] = ['q' + n]
reuse('41·42', '9월 41·42'); SRC_DAY['9월 41·42'] = ['q41']

SRC_DAY['10월 23'] = ['e1']
add('10월 23', '주제', '문어는 팔로 생각하고 맛본다',
    ('문어의 뉴런은 모두 뇌에 있다', '뉴런 절반 이상이 <b>팔</b>에 → 팔이 스스로 움직이고 <b>만져서 맛본다</b>'),
    'An octopus doesn\'t think only with its brain — its arms act on their own and taste what they touch.',
    ['문어 뉴런 약 5억 개', '절반 이상이 중앙 뇌가 아닌 <b>팔</b>에 분포', '팔마다 신경망 → 복잡한 움직임·감각을 그 자리에서 처리', '뇌의 세세한 지시 불필요 → 팔 = 신경계의 유능한 연장', '빨판: 강한 그립 + 화학 신호 감지 → <b>만지는 것을 맛봄</b>'],
    'More than half are distributed throughout the arms rather than concentrated entirely in the central brain.',
    ['roughly five hundred million neurons', 'distributed throughout the arms rather than concentrated entirely in the central brain', 'controlling complex movements and responding to sensory input locally', 'many actions do not require detailed instructions from the brain itself', 'an octopus can effectively taste what it touches'],
    [('②', '<u>What</u> makes this system unusual <u>is</u> where many of those neurons are located.', '✕ That / are', '◯ <b>What</b>(~하는 것)이 주어 → 단수 <b>is</b>', '주제 도입 문장'),
     ('③', 'Each arm <u>contains</u> networks of nerve cells <u>capable of controlling</u> complex movements and responding to sensory input locally.', '✕ contain / capable to control', '◯ <b>Each + 단수</b> → contains · <b>capable of -ing</b>(뒤에서 꾸밈)', '팔이 스스로 움직이는 이유')],
    [('distribute', '기부하다(contribute)', '분포시키다(퍼뜨리다)'), ('locally', '지역 주민의', '(그 자리에서) 국소적으로'), ('sucker', '잘 속는 사람', '빨판')],
    {'kt': '실질적으로, 문어는 자신이 만지는 것을 사실상 맛볼 수 있다.', 'k': 'In practical terms, an octopus can effectively taste what it touches.',
     'p': ['An octopus\'s arms <b>think and taste</b> on their own. (팔이 스스로 생각하고 맛본다)'],
     'sy': [('distribute', 'disperse · spread', '분포시키다'), ('extension', 'expansion · appendage', '연장(된 부분)'), ('detect', 'sense · perceive', '감지하다')],
     'c': ['숫자: 뉴런 약 <b>5억</b> 개 · <b>절반 이상</b>이 팔에 — 대부분 뇌에 ✕', '빨판의 두 역할 = 강한 <b>그립</b> + <b>화학 신호 감지</b>(맛)']},
    [("Most of an octopus's neurons are in its central brain", '대부분 뇌 ✕ — 절반 이상이 팔'), ("Octopus arms need detailed orders from the brain", '뇌의 세세한 지시 필요 ✕'), ("Octopus suckers are used only for gripping", '그립만 ✕ — 화학 신호도 감지')],
    [('fill', [('What … is', 'What(~하는 것)이 주어 → 단수 is'), ('That … is', 'makes의 주어가 없어요 → What'), ('What … are', 'What절 주어는 단수'), ('Which … are', '주어 자리 명사절·수일치 모두 ✕')]),
     ('fill', [('contains … capable of controlling', 'Each + 단수 → contains · capable of -ing'), ('contain … capable of controlling', 'Each arm은 단수'), ('contains … capable to control', 'capable of -ing'), ('contains … capable of control', '전치사 of 뒤 동명사')])],
    [('More than half are <u>distributed</u> throughout the arms', [('spread out', '분포된(퍼져 있는)'), ('donated', '기부된 — contribute와 혼동'), ('gathered in one place', '한곳에 모인 — 반대'), ('destroyed', '파괴된')]),
     ('responding to sensory input <u>locally</u>', [('right where it happens, without the brain', '(그 자리에서) 국소적으로'), ('by local people', '지역 주민이 — 착각'), ('slowly', '천천히'), ('through the central brain', '중앙 뇌를 통해 — 반대')])],
    "An octopus's arms contain many neurons, so they act on their own and can taste what they touch")

SRC_DAY['10월 24'] = ['e2']
add('10월 24', '제목', '아리스토텔레스도 시대의 산물',
    ('위대한 사상가의 생각은 시대를 넘어 늘 옳다', '아리스토텔레스도 <b>자기 시대·특권층</b>의 시각 → 장점과 함께 <b>깊은 결함</b>'),
    'Even Aristotle was not timeless — his ideas reflect the privileged elite of his era.',
    ['일관되지만 오늘날엔 이상한 생각들', '노예제 정당화, 철학자 = 높은 특권', '관조 → 최고의 것을 누릴 자격? → 자기 이익 같음', '모든 사상가는 <b>자기 시대</b>의 사람 — 예외 없음', '번영 개념 = 특권 엘리트의 시각 → 잘한 점도 있지만 <b>깊은 결함</b>'],
    'It serves us to remember that every great thinker is of her own time and speaks to a particular audience, and certainly Aristotle is no exception.',
    ['some of Aristotle\'s ideas meet us today as strange', 'He had no difficulty justifying slavery', 'that assertion seems oddly self-serving', 'every great thinker is of her own time', 'it is also deeply flawed'],
    [('①', '<u>Consistent though he may be</u>, some of Aristotle\'s ideas <u>meet</u> us today as strange.', '✕ Though consistent he may be / meets', '◯ <b>형용사 + though + S + V</b>(양보) · 주어 some of ideas(복수) → meet', '고난도 어법'),
     ('②', 'He <u>had no difficulty justifying</u> slavery', '✕ to justify', '◯ <b>have difficulty (in) -ing</b>', '시대의 한계를 보여 주는 예')],
    [('self-serving', '셀프서비스', '자기 이익만 챙기는'), ('contemplation', '경쟁(competition)', '관조(깊은 사색)'), ('flawed', '바닥(floor)', '결함 있는')],
    {'kt': '그가 옳음과 선을 이해한 방식은 고대 그리스 사회의 특권 엘리트가 옳음과 선을 이해하던 방식의 지표로 보는 것이 가장 좋다.', 'k': 'How he understood right and good is best taken to be an indicator of how the privileged elite of ancient Greek society tended to understand right and good.',
     'p': ['Aristotle\'s ethics <b>reflect his privileged era</b>. (특권층 시대의 반영)'],
     'sy': [('justify', 'vindicate · defend', '정당화하다'), ('privilege', 'advantage · prerogative', '특권'), ('flawed', 'defective · imperfect', '결함 있는')],
     'c': ['제목 방향: 위대한 사상가도 <b>시대의 한계</b> ◯ / 틀렸으니 다 버려라 ✕(for all it does well — 잘한 점도 인정)', 'her own time: 사상가를 her로 받은 것 — 특정 여성을 가리키는 게 아님']},
    [("Aristotle's ideas are perfect for every era", '모든 시대에 완벽 ✕'), ("Aristotle opposed slavery and privilege", '노예제·특권 반대 ✕ — 정당화'), ("We should ignore everything Aristotle said", '전부 무시 ✕ — 잘한 점도 있음')],
    [('fill', [('Consistent though he may be … meet', '형용사 + though + S + V(양보) · 주어 some of ideas(복수)'), ('Though consistent he may be … meet', '양보 도치: 형용사가 though 앞'), ('Consistent though he may be … meets', '주어 some of Aristotle\'s ideas는 복수'), ('Consistent despite he may be … meet', 'despite 뒤에는 명사(구)')]),
     ('fill', [('had no difficulty justifying', 'have difficulty (in) -ing'), ('had no difficulty to justify', 'have difficulty 뒤에는 -ing'), ('had no difficulty justify', '-ing 형태'), ('had not difficulty justifying', '명사 앞 부정 = no')])],
    [('that assertion seems oddly <u>self-serving</u>', [('serving one\'s own interests', '자기 이익만 챙기는'), ('serving yourself in a restaurant', '셀프서비스 — 착각'), ('generous', '관대한 — 반대'), ('humble', '겸손한')]),
     ('it is also deeply <u>flawed</u>', [('having serious faults', '결함 있는'), ('lying on the floor', '바닥에 있는 — 착각'), ('perfect', '완벽한 — 반대'), ('famous', '유명한')])],
    "Even Aristotle reflected the privileged views of his time, so his ideas are deeply flawed")

SRC_DAY['10월 31'] = ['e3']
add('10월 31', '빈칸', '기본 설정은 결함이 아니라 핵심 기능',
    ('습관(기본 설정)은 고쳐야 할 결함', '자동화가 의식을 아껴 주는 <b>인간 설계의 핵심 기능</b>'),
    'Our default settings are not a flaw but the feature that makes a complex life affordable.',
    ['80년 = 약 2만 9천 일, 행동 대부분이 오래전 설정대로', '절망할 생각이 아님 → 공학의 승리', '모든 걸 의식적으로 결정하면 침대에서 못 나옴(느리고 비쌈)', '자동화가 선장을 자유롭게 → 꼭 필요한 문제에만', '기본값 = 결함 X → <b>핵심 기능</b>(복잡한 삶을 감당 가능하게)'],
    'It is arguably the central feature, the thing that makes a complex life affordable at all.',
    ['runs on settings laid down, most of them, decades earlier', 'This need not be a hopeless thought.', 'you would never make it out of bed', 'The automation is precisely what frees the captain', 'The default is not a flaw in the human design.'],
    [('③', 'If you <u>had to</u> consciously decide every footstep and every fork-grip and every word, you <u>would never make</u> it out of bed', '✕ have to / will never', '◯ <b>가정법 과거</b>: If + 과거, would + 원형', '자동화가 필요한 이유'),
     ('④', 'The automation is precisely <u>what</u> frees the captain to come up on deck for the few problems <u>that</u> actually require him.', '✕ that / what', '◯ <b>what</b> = ~하는 것(보어) · <b>that</b> ← problems(주격 관계대명사)', '선장 비유')],
    [('outcompete', '경쟁을 그만두다', '경쟁에서 이기다'), ('affordable', '값싼', '감당할 수 있는'), ('inspect', '기대하다(expect)', '점검하다')],
    {'kt': '기본값은 인간 설계의 결함이 아니다.', 'k': 'The default is not a flaw in the human design.',
     'p': ['Automatic habits are <b>a design strength</b>, not a weakness. (자동 습관 = 약점 아닌 강점)'],
     'sy': [('deliberate', 'conscious · intentional', '의도적인'), ('triumph', 'victory · achievement', '승리'), ('arguably', 'possibly · conceivably', '거의 틀림없이')],
     'c': ['빈칸 방향: 자동화(기본값) = <b>핵심 기능·공학의 승리</b> ◯ / 고쳐야 할 결함 ✕', '선장(captain) = <b>의식적인 마음</b> 비유 — 자동화 덕분에 꼭 필요한 문제에만 나섬']},
    [("Our habits are flaws that we must fix", '고쳐야 할 결함 ✕'), ("We should consciously decide every action", '모든 행동을 의식적으로 ✕ — 침대에서 못 나옴'), ("Most of our behavior is newly decided each day", '매일 새로 결정 ✕ — 오래전 설정')],
    [('fill', [('had to … would never make', '가정법 과거: If + 과거, would + 원형'), ('have to … would never make', 'if절도 과거형'), ('had to … will never make', '주절은 would'), ('had to … would never made', 'would 뒤 동사원형')]),
     ('fill', [('what … that', 'what = ~하는 것(보어) · that ← problems(주격)'), ('that … that', 'is 뒤 보어 명사절 → what'), ('what … what', '선행사 problems가 있으니 that'), ('which … what', '둘 다 ✕')])],
    [('would be <u>outcompeted</u> by a creature that didn\'t', [('beaten in competition', '경쟁에서 밀린'), ('competing outside', '밖에서 경쟁한 — 글자 착각'), ('helped', '도움받은'), ('copied', '모방된')]),
     ('makes a complex life <u>affordable</u> at all', [('possible to manage or sustain', '감당할 수 있는'), ('cheap to buy', '값싼 — 돈의 뜻만'), ('boring', '지루한'), ('dangerous', '위험한')])],
    "Automatic default settings free our conscious mind and make a complex life manageable")

SRC_DAY['10월 33'] = ['e4']
add('10월 33', '빈칸', '발달은 평생 계속된다(가소성)',
    ('발달은 어린 시절에 끝난다', '<b>가소성</b> — 발달은 <b>평생</b> 계속되는 유연한 과정'),
    'Development doesn\'t stop in childhood — plasticity means growth continues across the lifespan.',
    ['발달 = 고정된 단계 X → 계속·유연·진화하는 과정', '핵심 = <b>가소성</b>(경험·환경·생물학적 변화에 맞춰 바뀌는 능력)', '개인 = 수동적 수용자 X → 능동적 주체', '예전: 아동기에만 발달, 성인 = 안정, 노년 = 쇠퇴', '가소성 → <b>평생</b> 발달, 정도는 달라도 모든 단계에 변화 여지'],
    'The concept of plasticity challenges this rigid outlook by emphasizing that development continues across the entire lifespan.',
    ['an ongoing, flexible, and evolving process rather than a fixed sequence of stages', 'the concept of plasticity', 'not merely passive recipients of development but active agents', 'development was believed to occur mainly during childhood', 'development continues across the entire lifespan'],
    [('②', 'At the core of this perspective <u>lies</u> the concept of plasticity.', '✕ lie / lays', '◯ 장소 부사구 문두 → <b>도치</b>(동사 + 주어) · 주어 the concept(단수) → lies', '도치 어법'),
     ('③', 'It highlights that individuals are <u>not merely</u> passive recipients of development <u>but</u> active agents capable of growth throughout their lives.', '✕ 수동적 수용자일 뿐', '◯ <b>not merely A but B</b> = 단순히 A가 아니라 B', '능동적 주체')],
    [('plasticity', '플라스틱 제품', '가소성(변화·적응 능력)'), ('rigid', '부드러운', '경직된'), ('recipient', '요리법(recipe)', '받는 사람(수용자)')],
    {'kt': '변화의 정도는 단계마다 다를 수 있지만, 삶의 모든 단계는 적응과 변화의 여지를 준다.', 'k': 'Although the extent of change may vary at different stages, every phase of life allows room for adaptation and transformation.',
     'p': ['Humans can <b>keep growing at every age</b>. (어느 나이에나 계속 성장)'],
     'sy': [('plasticity', 'flexibility · malleability', '가소성'), ('rigid', 'inflexible · strict', '경직된'), ('transformation', 'change · metamorphosis', '변화')],
     'c': ['빈칸 방향: 발달은 <b>평생</b> 계속 ◯ / 아동기에 끝남 ✕(그건 예전 관점)', '노년 = 쇠퇴만이 아님 — <b>정도는 달라도</b> 모든 단계에 변화의 여지']},
    [("Development ends in childhood", '아동기에 끝 ✕'), ("Old age is only a period of decline", '노년 = 쇠퇴만 ✕'), ("People are passive receivers of development", '수동적 수용자 ✕ — 능동적 주체')],
    [('fill', [('lies', '장소 부사구 문두 → 도치 · 주어 the concept(단수)'), ('lie', '주어 the concept는 단수'), ('lying', '동사 자리예요'), ('lays', 'lay(놓다)는 타동사 — "있다"는 lie')]),
     ('mean', [('Individuals are active agents who can grow, not just passive receivers', 'not merely A but B = 단순히 A가 아니라 B'), ('Individuals are only passive receivers of development', '반대'), ('Individuals are neither passive nor active', '둘 다 부정 ✕'), ('Only children are active agents of growth', '아이만이 아니라 평생')])],
    [('the concept of <u>plasticity</u>', [('the ability to change and adapt', '가소성(변화·적응 능력)'), ('the use of plastic products', '플라스틱 사용 — 착각'), ('stability', '안정성 — 반대'), ('aging', '노화')]),
     ('challenges this <u>rigid</u> outlook', [('fixed and unable to change', '경직된'), ('flexible', '유연한 — 반대'), ('hopeful', '희망적인'), ('scientific', '과학적인')])],
    "Plasticity shows that human development continues throughout the entire lifespan")

SRC_DAY['10월 37'] = ['e5']
add('10월 37', '순서', '재평가 = 감정을 뿌리부터 바꾸기',
    ('이혼 같은 일은 해석의 여지 없이 슬픔뿐', '<b>재평가</b>(다르게 해석) → 감정이 바뀌고, 쌓이면 <b>회복력</b>'),
    'Reappraisal doesn\'t deny pain; it reshapes emotions at their root and builds resilience.',
    ['재평가 = 감정 상황을 생각하는 방식 바꾸기 → 감정을 뿌리부터 바꿈', '예) 이혼: 여러 방식으로 해석 가능', '해석 ① 평생의 상실 → 강한 슬픔·분노', '해석 ② 아프지만 장기적으로 긍정적 → 슬픔↓ + 희망·힘·감사', '반복되면 심리적 건강 → <b>회복력</b>의 열쇠'],
    'Thereby, reappraisal might be a key to resilience.',
    ['changing the way one thinks about emotional situations', 'someone who is going through a divorce', 'The first construal may bring intense sadness and anger.', 'it might also bring some positive emotions, such as hope, strength, or gratitude', 'reappraisal might be a key to resilience'],
    [('②', 'This is often an adverse event, and <u>yet</u>, it can <u>be construed</u> in different ways.', '✕ so / construe', '◯ <b>yet</b> = 그런데도 · 일이 "해석되는" → <b>수동</b>(can be p.p.)', '해석의 여지 = 재평가의 출발'),
     ('⑤', 'When <u>repeated</u> over time, these short-term emotional consequences of reappraisal might accumulate to shape people\'s psychological health.', '✕ repeating', '◯ When (they are) repeated — <b>접속사 + p.p.</b>', '회복력으로 이어지는 연결')],
    [('construe', '건설하다(construct)', '해석하다'), ('adverse', '광고(advertise)', '불리한(부정적인)'), ('resilience', '저항(resistance)', '회복력')],
    {'kt': '이 예는 재평가가 어떻게 단기적인 감정 반응을 강력하게 바꿀 수 있는지를 보여 준다.', 'k': 'This example illustrates how reappraisal might powerfully transform short-term emotional responses.',
     'p': ['Seeing events differently <b>changes how we feel</b>. (다르게 보면 느낌이 바뀐다)'],
     'sy': [('adverse', 'unfavorable · detrimental', '불리한'), ('construe', 'interpret · read', '해석하다'), ('resilience', 'toughness · buoyancy', '회복력')],
     'c': ['순서 단서: 정의 → Take, for example(이혼) → One might / Alternatively(두 해석) → 감정 차이 → This example → 반복 → 회복력', '두 번째 해석에도 슬픔·분노는 <b>있음</b>(at lower levels) — 슬픔이 전혀 없다 ✕']},
    [("A divorce can only be seen as a terrible loss", '끔찍한 상실로만 ✕ — 다르게 해석 가능'), ("Reappraisal removes all negative emotions", '부정적 감정 완전 제거 ✕ — 더 낮은 수준'), ("Short-term emotions never affect long-term health", '장기 건강과 무관 ✕ — 쌓이면 영향')],
    [('fill', [('yet … be construed', 'yet = 그런데도 · 일이 "해석되는" 것 → 수동'), ('so … be construed', '불리한 일"인데도" → yet'), ('yet … construe', '사건이 해석하는 게 아니라 해석되는 것'), ('yet … be construing', '수동 = be + p.p.')]),
     ('fill', [('repeated', 'When (they are) repeated — 반복되는 것 → p.p.'), ('repeating', '결과가 "반복되는" 것 → 수동'), ('repeat', '접속사 뒤 분사(p.p.)'), ('to repeat', '접속사 when 뒤 분사')])],
    [('it can be <u>construed</u> in different ways', [('interpreted; understood', '해석된'), ('built', '건설된 — construct와 혼동'), ('ignored', '무시된'), ('forgotten', '잊힌')]),
     ('This is often an <u>adverse</u> event', [('harmful or unfavorable', '불리한'), ('advertised', '광고된 — 착각'), ('pleasant', '즐거운 — 반대'), ('ordinary', '평범한')])],
    "Reappraisal changes how we interpret events, transforming emotions and building resilience")

SRC_DAY['10월 41·42'] = ['e6']
add('10월 41·42', '장문', '지루함 = 사치이자 성장의 기회',
    ('지루함 = 쓸모없는 시간', '지루함은 <b>안전할 때만 누리는 사치</b> → <b>자기 성찰·성장</b>의 기회'),
    'Boredom is not wasted time but a luxury of safety — a chance for self-reflection.',
    ['지루함을 방치하면 우울·절망·짜증', '재미만 쫓으면 의존 → 부정적 감정', '"한가한 시간은 악마의 작업장" → 나쁜 생각·행동', '균형: 자기 개선·자기 이해·긍정적 성찰의 시간으로', '지루함 = 위험 없을 때만 누리는 <b>사치</b> → <b>성장의 기회</b>'],
    'Rather than viewing boredom as unproductive, it should be regarded as an opportunity for personal development and constructive contemplation.',
    ['boredom can give rise to harmful emotions', 'we become dependent on those activities', 'Idle time is the devil\'s workshop', 'a perfect time for self-improvement, self-identification, and positive reflection time', 'an opportunity for personal development and constructive contemplation'],
    [('①', 'boredom can give rise to harmful emotions such as depression, despair, and irritation <u>if not adequately addressed</u>.', '✕ if not adequately addressing', '◯ if (it is) not addressed — 지루함이 "다뤄지는" → <b>p.p.</b>', '문제 제기'),
     ('⑤', 'Rather than <u>viewing</u> boredom as unproductive, it should <u>be regarded</u> as an opportunity for personal development and constructive contemplation.', '✕ regard', '◯ <b>rather than + -ing</b> · 지루함이 "여겨지는" → <b>수동</b>(should be p.p.)', '결론 문장')],
    [('idle', '우상(idol)', '한가한(놀고 있는)'), ('paramount', '산(mountain)', '가장 중요한'), ('indulgence', '방종', '(누리는) 즐거움·사치')],
    {'kt': '지루함은 보통 안전하고 활동하지 않는 상황에서 나타나는 사치로 여겨질 수 있다.', 'k': 'Boredom can be perceived as a luxury that typically manifests in safe and inactive situations',
     'p': ['Boredom is <b>a luxury of safety</b> and a chance to reflect. (안전의 사치이자 성찰의 기회)'],
     'sy': [('idle', 'inactive · unoccupied', '한가한'), ('paramount', 'supreme · foremost', '가장 중요한'), ('contemplation', 'reflection · meditation', '사색')],
     'c': ['위험한 상황에서는 지루함이라는 사치가 <b>불가능</b>(unavailable) — 지루함 = 안전하다는 뜻', '"Idle time is the devil\'s workshop" = 한가한 시간의 <b>위험</b>을 말하는 속담 → 필자는 그 시간을 <b>성찰</b>로 바꾸자고 함']},
    [("Boredom is wasted time we should avoid", '피해야 할 낭비 ✕ — 성장의 기회'), ("We feel bored even in dangerous situations", '위험할 때도 지루 ✕ — 안전할 때만'), ("Searching for fun is the only way to be happy", '재미 추구가 유일한 길 ✕ — 의존·부정적 감정')],
    [('fill', [('if not adequately addressed', 'if (it is) not addressed — 지루함이 "다뤄지는" 것 → p.p.'), ('if not adequately addressing', '지루함이 다루는 게 아니라 다뤄지는 것'), ('if not adequate addressed', '분사를 꾸미는 말은 부사(adequately)'), ('unless not adequately addressed', 'unless 자체가 부정 — not 중복')]),
     ('fill', [('viewing … be regarded', 'rather than + -ing · 지루함이 "여겨지는" 것 → 수동'), ('to viewed … be regarded', '형태가 틀렸어요(rather than -ing)'), ('viewing … regard', '지루함이 "여겨지는" 것 → be regarded'), ('viewing … be regarding', '수동 = be + p.p.')])],
    [('it is <u>paramount</u> to utilize idle moments', [('most important', '가장 중요한'), ('like a mountain', '산 같은 — 착각'), ('impossible', '불가능한'), ('optional', '선택적인 — 반대')]),
     ('to utilize <u>idle</u> moments for profound self-reflection', [('not busy; free', '한가한'), ('famous, like a star', '우상 같은 — idol과 혼동'), ('dangerous', '위험한'), ('very short', '아주 짧은')])],
    "Boredom is a luxury of safety and should be used for self-reflection and growth")

SRC_DAY['고3 24'] = ['e7']
add('고3 24', '제목', '음식, 생존을 넘어 미식으로',
    ('음식은 예나 지금이나 생존 수단일 뿐', '18세기 말부터 음식이 <b>생필품을 넘어</b> 식당·미식가 문화로'),
    'Food became more than a necessity — restaurants gave rise to food critics and foodies.',
    ['음식 = 생명에 필수 + 여러 주요 산업의 기반', '수천 년간 관심 = 생산·보존·유통·가격 등 실용', '18세기 말 변화: 생필품 그 이상', '식당 등장(프랑스 → 다른 나라): 선택·서비스·사교·분위기', '미식 비평가 계층 → 브리야사바랭 "무엇을 먹는지 말하면 누구인지"'],
    'Food became more than just a life necessity.',
    ['Food, as we all know, is essential for human life.', 'its production, preservation, distribution, pricing and other practical concerns', 'Food became more than just a life necessity.', 'Restaurants began to be developed, initially in France', 'what you eat, and I\'ll tell you who you are'],
    [('④', 'Restaurants began <u>to be developed</u>, initially in France ..., as a distinct institution <u>offering</u> people dining choices ...', '✕ to develop / offered', '◯ 식당이 "개발되는" → <b>to be p.p.</b> · offering = <b>현재분사</b>(뒤에서 꾸밈)', '변화의 중심'),
     ('⑤', 'The rise of restaurants eventually <u>led</u> to a class of diners <u>who prided themselves on</u> being critics of taste, food and cooking.', '✕ leaded / prided themselves of', '◯ lead – <b>led</b> · <b>pride oneself on</b> = ~을 자랑스러워하다', '미식가 계층의 등장')],
    [('culinary', '문화의(cultural)', '요리의'), ('parlance', '의회(parliament)', '말투(용어)'), ('preservation', '예약(reservation)', '보존')],
    {'kt': '식당의 등장은 결국 자신이 맛과 음식과 요리의 비평가라는 데 자부심을 가진 식사 계층으로 이어졌다.', 'k': 'The rise of restaurants eventually led to a class of diners who prided themselves on being critics of taste, food and cooking.',
     'p': ['Restaurants turned food into <b>a matter of taste and identity</b>. (음식 → 취향·정체성의 문제)'],
     'sy': [('essential', 'vital · indispensable', '필수적인'), ('distinct', 'separate · discrete', '별개의'), ('culinary', 'gastronomic · cooking-related', '요리의')],
     'c': ['시점: 수천 년간 실용 중심 → <b>18세기 말</b> 변화 → 식당은 <b>프랑스</b>에서 처음', 'foodie = 오늘날 말로 <b>미식가</b>(culinary philosopher) — 요리사 ✕']},
    [("Food has always been only a matter of survival", '늘 생존만 ✕ — 18세기 말 변화'), ("Restaurants first appeared in many countries at once", '여러 나라 동시 ✕ — 프랑스 먼저'), ("Brillat-Savarin was a famous chef", '유명 요리사 ✕ — 미식 철학자')],
    [('fill', [('to be developed … offering', '식당이 "개발되는" 것 → 수동 · offering(능동 분사 수식)'), ('to develop … offering', '식당이 개발되는 것 → to be developed'), ('to be developed … offered', 'institution이 "제공하는" 능동 → offering'), ('to be developing … offering', '수동 = be + p.p.')]),
     ('fill', [('led … who prided themselves on', 'lead의 과거 led · pride oneself on'), ('leaded … who prided themselves on', 'lead의 과거는 led'), ('led … who prided themselves of', 'pride oneself on'), ('led … which prided themselves on', '사람(diners) → who')])],
    [('the best known of the \'<u>culinary</u> philosophers\'', [('related to cooking and food', '요리의'), ('cultural', '문화의 — 착각'), ('religious', '종교의'), ('medical', '의학의')]),
     ('or, in today\'s <u>parlance</u>, a \'foodie\'', [('way of speaking; terms', '말투(용어)'), ('parliament', '의회 — 착각'), ('fashion', '유행'), ('law', '법')])],
    "Since the late 18th century, food has become more than a necessity, creating restaurants and foodies")

SRC_DAY['고3 35'] = ['e8']
add('고3 35', '무관', '녹고 있는 빙하',
    ('빙하는 해마다 일정하게 유지된다', '진짜 빙하 = <b>영구적</b>, 그러나 지금은 온난화로 <b>점점 빨리 녹는 중</b>'),
    'Glaciers should be permanent, but today most are melting faster and faster.',
    ['진짜 빙하 = 영구적이어야 함', '겨울 눈 축적 ≥ 여름 해빙(해마다 늘거나 줄 수는 있음)', '오늘날 대부분 녹는 중, 속도 가속', '알프스 기록·사진 / 위성: 안데스·히말라야 급감', '작은 산악 빙하 10~20년 안에 사라질 전망'],
    'Today, most glaciers around the world are melting because of the warming climate, and it appears that the rate of melting is accelerating.',
    ['A genuine glacier must be permanent.', 'sufficient fresh snow must accumulate during the cold months to offset melting', 'most glaciers around the world are melting', 'satellite images show that dramatic reduction of mountain glaciers has occurred', 'many small mountain glaciers will disappear completely within ten to twenty years'],
    [('⑤', 'It is estimated that many small mountain glaciers will disappear completely within ten to twenty years <u>unless</u> there is a sudden and unexpected change in the present warming trend.', '✕ if', '◯ <b>unless = ~하지 않는 한</b>', '전망 문장'),
     ('④', 'satellite images show that dramatic reduction of mountain glaciers <u>has occurred</u> in the Andes, the Himalayas, and elsewhere.', '✕ have occurred (glaciers 보고)', '◯ 주어 <b>reduction(단수)</b> → has occurred', '수일치 함정')],
    [('genuine', '천재(genius)', '진짜의'), ('offset', '출발점', '상쇄하다'), ('accelerate', '정확한(accurate)', '가속하다')],
    {'kt': '진짜 빙하는 영구적이어야 한다.', 'k': 'A genuine glacier must be permanent.',
     'p': ['Most glaciers are <b>shrinking faster and faster</b>. (점점 빨리 줄어든다)'],
     'sy': [('genuine', 'authentic · real', '진짜의'), ('accelerate', 'speed up · quicken', '가속하다'), ('extent', 'scope · range', '범위')],
     'c': ['숫자: <b>10~20년</b> 안에 작은 산악 빙하 소멸 전망 / 몇십 년 위성 사진', '해마다 늘거나 줄 <b>수 있음</b>(year-to-year) — 해마다 일정 ✕']},
    [("Glaciers stay exactly the same every year", '해마다 같음 ✕'), ("Glaciers are melting more slowly than before", '더 느리게 ✕ — 가속'), ("Small glaciers will last for centuries", '수 세기 유지 ✕ — 10~20년')],
    [('fill', [('unless', 'unless = ~하지 않는 한'), ('if', '뜻이 반대가 돼요(변화가 "없으면" 사라짐)'), ('without', 'without 뒤에는 명사(구)'), ('despite', 'despite 뒤에는 명사(구)')]),
     ('fill', [('has occurred', '주어 reduction(단수) · 현재완료'), ('have occurred', 'glaciers를 보고 착각 — 주어는 reduction'), ('has occurring', '완료 = has + p.p.'), ('has been occurred', 'occur는 자동사 → 수동 ✕')])],
    [('A <u>genuine</u> glacier must be permanent', [('real; true', '진짜의'), ('very smart', '아주 똑똑한 — genius와 혼동'), ('fake', '가짜의 — 반대'), ('huge', '거대한')]),
     ('to <u>offset</u> melting during the summer', [('to balance or cancel out', '상쇄하다'), ('to start', '시작하다'), ('to speed up', '가속하다'), ('to measure', '측정하다')])],
    "Glaciers should be permanent, but most are now melting at an accelerating rate")

SRC_DAY['고3 40'] = ['e9']
add('고3 40', '요약', '기술 실업의 이중 위협',
    ('기술 실업 = 소득 문제뿐', '일자리 붕괴는 <b>소득</b>뿐 아니라 <b>삶의 의미</b>까지 앗아 간다'),
    'Technological unemployment threatens not only income but also meaning in life.',
    ['일하는 삶의 악화 = 사회 질서를 크게 흔듦', '일 = 성장의 열매를 나누는 주된 방식(주 소득원)', '기술 실업 → 더 극단적인 불평등', '혼란은 경제만이 아님: 일 = 소득 + <b>의미</b>', '노동 시장 + <b>성취감</b>도 텅 빔 → 목적 상실'],
    'For many people, their work is both a source of income and of meaning.',
    ['deeply disturbing to the social order', 'the world of work is the main way that we share out the fruits of growth', 'encouraging an even more extreme version of inequality', 'Nor would the disturbance be only economic.', 'this sense of fulfilment ... might be hollowed out as well'],
    [('④', '<u>Nor would the disturbance be</u> only economic.', '✕ Nor the disturbance would be', '◯ <b>Nor + 조동사 + 주어 + 동사</b>(도치)', '전환점 — 경제만이 아니다'),
     ('③', 'Technological unemployment would weaken that longstanding arrangement, <u>encouraging</u> an even more extreme version of inequality <u>in which</u> some people receive more income than others', '✕ encouraged / which', '◯ <b>결과의 분사구문</b> · <b>전치사 + 관계대명사</b>(뒤가 완전)', '불평등 심화')],
    [('deterioration', '결정(determination)', '악화'), ('hollow out', '구멍을 뚫다', '속을 텅 비게 하다(무너뜨리다)'), ('fortunate', '재산(fortune)', '운이 좋은')],
    {'kt': '그 혼란은 경제적인 것만도 아닐 것이다.', 'k': 'Nor would the disturbance be only economic.',
     'p': ['Losing work means losing <b>both income and purpose</b>. (소득과 목적 둘 다 잃음)'],
     'sy': [('deterioration', 'decline · degeneration', '악화'), ('longstanding', 'long-established · enduring', '오래된'), ('fulfilment', 'satisfaction · contentment', '성취감')],
     'c': ['요약문 방향: 기술 실업 = <b>소득 불평등</b> + <b>의미 상실</b>(둘 다) — 경제 문제만 ✕', 'not only that ... but that ... as well: 위협이 <b>두 겹</b>']},
    [("Technological unemployment is only an economic problem", '경제 문제만 ✕ — 의미도'), ("Technology will reduce inequality", '불평등 감소 ✕ — 더 극단적'), ("Work gives people income but never meaning", '의미는 없음 ✕ — 소득과 의미')],
    [('fill', [('Nor would the disturbance be', 'Nor 문두 → 도치(조동사 + 주어 + 동사)'), ('Nor the disturbance would be', '도치해야 해요'), ('Nor would be the disturbance', '조동사 + 주어 + 동사 순서'), ('Or would the disturbance be', '부정을 잇는 말 → Nor')]),
     ('fill', [('encouraging … in which', '결과의 분사구문 · 전치사 + 관계대명사(뒤 완전)'), ('encouraged … in which', '접속사 없이 동사 ✕ → 분사'), ('encouraging … which', '뒤가 완전한 문장 → in which'), ('encouraging … in what', '선행사 inequality가 있어요')])],
    [('A serious <u>deterioration</u> in people\'s working lives', [('becoming worse', '악화'), ('determination', '결심 — 착각'), ('improvement', '개선 — 반대'), ('decoration', '장식')]),
     ('the labor market might be <u>hollowed out</u>', [('emptied of its important parts', '속이 텅 비게 된'), ('filled up', '가득 찬 — 반대'), ('made louder', '더 시끄러워진'), ('moved abroad', '해외로 옮겨진')])],
    "Technological unemployment would take away not only income but also meaning from work")

SRC_DAY['고3 41·42'] = ['e10']
add('고3 41·42', '장문', '기술의 이음매 없음(seamlessness)',
    ('기술을 늘 의식하며 쓰는 것이 목표', '이음매 없는 설계 = 기술을 <b>의식하지 못할 만큼 자연스럽게</b>'),
    'Seamless design aims not to make us notice technology but to make it disappear into everyday life.',
    ['기술 설계의 이음매 없음 = 일상에 매끄럽게 섞이기', '기술·인터페이스를 더 이상 의식하지 않는 경험', '옷의 이음매 비유: 안쪽에 숨겨 옷감이 아닌 "옷"을 입음', '인터페이스: 사용 편의 → 스트레스·짜증 X', 'VR(화면 안에 있는 듯) · 인간과 구별 안 되는 휴머노이드'],
    'Essentially, this aspiration aims towards experiences where people are no longer aware of the technology, the interface or the differences between human-technology and human-human interaction.',
    ['blend seamlessly into our everyday lives', 'people are no longer aware of the technology', 'we wear clothing rather than pieces of fabric', 'is not stressful or irritating', 'make humanoids indistinguishable from a human body'],
    [('③', 'we aspire to seamless aesthetics by <u>stitching</u> the seams closely, <u>pressing</u> them flat and <u>making</u> sure they are hidden on the inside', '✕ press / to make', '◯ <b>by + 동명사 3개 병렬</b>', '옷 이음매 비유'),
     ('④', 'Most of us would have had experiences of poor interface designs or apps in workplaces <u>that make</u> things more complicated and irritating', '✕ that makes / what make', '◯ that(← designs or apps 복수) <b>make</b> · 주격 관계대명사', '이음매 없는 설계를 바라는 이유')],
    [('seamless', '바다(sea) 없는', '이음매 없는(매끄러운)'), ('aspiration', '숨쉬기', '열망(지향)'), ('immerse', '즉시(immediate)', '몰입시키다')],
    {'kt': '본질적으로, 이 열망은 사람들이 더 이상 기술을 의식하지 않는 경험을 지향한다.', 'k': 'Essentially, this aspiration aims towards experiences where people are no longer aware of the technology',
     'p': ['Good tech design <b>hides itself</b> in daily life. (좋은 설계는 스스로를 숨긴다)'],
     'sy': [('aspiration', 'ambition · aim', '열망'), ('immerse', 'absorb · engross', '몰입시키다'), ('indistinguishable', 'identical · inseparable', '구별할 수 없는')],
     'c': ['옷의 이음매 = <b>숨겨진 기술</b> 비유: 이음매를 안쪽에 숨겨 "옷"을 입는다', '이음매 없음의 목적 = 편의·몰입 — 기술을 <b>더 눈에 띄게</b> ✕']},
    [("Good design makes users more aware of technology", '기술을 더 의식 ✕'), ("Seams in clothing should be shown on the outside", '이음매를 밖으로 ✕ — 안쪽에 숨김'), ("Humanoid robots are designed to look clearly like machines", '기계처럼 보이게 ✕ — 인간과 구별 안 되게')],
    [('fill', [('stitching … pressing … making', 'by + 동명사 3개 병렬'), ('stitching … press … making', '병렬은 같은 형태(-ing)'), ('stitch … pressing … making', '전치사 by 뒤 동명사'), ('stitching … pressing … to make', '병렬은 같은 형태(-ing)')]),
     ('fill', [('that make', '선행사 designs or apps(복수) · 주격 관계대명사'), ('that makes', '선행사가 복수예요'), ('what make', '선행사가 있으니 that'), ('that making', '관계절에는 동사')])],
    [('an aspiration towards <u>seamlessness</u>', [('being smooth with no visible joins', '이음매 없음(매끄러움)'), ('having no sea', '바다가 없음 — 착각'), ('being broken', '고장 남'), ('being visible', '눈에 띔 — 반대')]),
     ('The aim is to <u>immerse</u> the user experience', [('to deeply involve', '몰입시키다'), ('to do immediately', '즉시 하다 — 착각'), ('to interrupt', '방해하다 — 반대'), ('to measure', '측정하다')])],
    "Seamless design aims to make technology blend into life so smoothly that we stop noticing it")

reuse('22', '추가 1'); SRC_DAY['추가 1'] = ['ax1']

SRC_DAY['추가 2'] = ['ax2']
add('추가 2', '순서', '현대 생활이 없애 버린 신체 활동',
    ('현대의 편리함은 이득뿐', '활동을 생활에서 없앤 결과 <b>신체 비활동</b> → 만성 질환'),
    'Modern life engineered activity out of our lives — and inactivity now causes chronic disease.',
    ['진화적으로 생존에 높은 신체 활동 필요', '한 세기 전에도 일·이동·가사에 활동 필요', '현대 = 활동을 생활에서 없앰(육체노동↓, 걸을 필요 X, 가사 기계화)', '이득도 있지만 문제도 → 활동 부족 = 최소 17가지 건강 문제', 'Hardman: "신체 비활동 = 건강 잠재력의 낭비"'],
    'Our modern world has engineered such activity out of our lives.',
    ['high levels of physical activity were required for survival', 'Even one century ago, most people needed to be physically active', 'Our modern world has engineered such activity out of our lives.', 'linked to at least 17 unhealthy conditions', '"Physical inactivity is a waste of human potential for health and well-being."'],
    [('④', 'Lack of sufficient physical activity has now been linked to at least 17 unhealthy conditions, almost all <u>of which</u> are chronic diseases', '✕ of them / which', '◯ 수량 표현 + <b>of which</b>(앞 명사를 받으며 절을 이음)', '고난도 관계사 어법'),
     ('④', '<u>While</u> these changes have created many benefits for our longevity and quality of life, they have also created many problems.', '✕ During / Despite', '◯ <b>While + 절</b> = ~이긴 하지만', '순서 단서(이득 인정 → 문제)')],
    [('engineer ... out', '엔지니어로 일하다', '(계획적으로) 없애다'), ('chronic', '시간 순서의(chronological)', '만성의'), ('longevity', '긴 거리', '장수')],
    {'kt': '충분한 신체 활동의 부족은 이제 최소 17가지 건강하지 못한 상태와 연관되어 왔다.', 'k': 'Lack of sufficient physical activity has now been linked to at least 17 unhealthy conditions',
     'p': ['Convenience has made us <b>dangerously inactive</b>. (편리함이 위험할 만큼 덜 움직이게)'],
     'sy': [('sufficient', 'adequate · ample', '충분한'), ('mechanize', 'automate', '기계화하다'), ('chronic', 'persistent · long-term', '만성의')],
     'c': ['순서 단서: 과거(생존 = 활동) → 한 세기 전 → 현대(활동 제거) → While 이득 → 문제(17가지) → Hardman 인용', '변화의 <b>이득도 인정</b>(longevity·quality of life) — 이득이 없다 ✕']},
    [("Modern conveniences have only benefits", '이득뿐 ✕ — 문제도'), ("People a century ago rarely needed to move", '한 세기 전엔 덜 움직임 ✕ — 활동 필요'), ("Inactivity is linked to fewer than five health problems", '5가지 미만 ✕ — 최소 17가지')],
    [('fill', [('of which', '수량 표현(almost all) + of which: 앞 명사를 받으며 절을 이음'), ('of them', '접속사 없이 절이 둘 ✕ → of which'), ('of what', '선행사 conditions가 있어요'), ('which', 'almost all which ✕ → of which')]),
     ('fill', [('While', 'While + 절 = ~이긴 하지만'), ('During', 'During은 전치사 — 뒤에 절 ✕'), ('Despite', 'Despite는 전치사 — 뒤에 절 ✕'), ('Unless', '"~하지 않는 한" — 뜻이 맞지 않아요')])],
    [('Our modern world has <u>engineered</u> such activity out of our lives', [('removed by design', '(계획적으로) 없앴다'), ('worked as an engineer', '엔지니어로 일했다 — 글자 뜻'), ('increased', '늘렸다 — 반대'), ('recorded', '기록했다')]),
     ('almost all of which are <u>chronic</u> diseases', [('lasting a long time', '만성의'), ('in time order', '시간 순서의 — chronological와 혼동'), ('sudden', '갑작스러운 — 반대'), ('rare', '드문')])],
    "Modern life has removed physical activity, and inactivity now causes many chronic health problems")

SRC_DAY['추가 3'] = ['ax3']
add('추가 3', '요지', '앉는 자리가 학습을 바꾼다',
    ('열정적인 사람은 어디 앉아도 똑같이 배운다', '<b>앉는 위치</b>가 참여와 기억을 바꾼다'),
    'Where you sit isn\'t a small matter — it changes how much you participate and remember.',
    ['앞줄 = 더 많이 배우고 기억(열의 + 지목 피하려 집중)', '가운데 = 다음으로 집중, 질문 가장 많음(안전 지대)', '옆·뒤 = 가장 덜 반응·집중', '실험: 이름표로 자리 지정 → 열정적인 사람을 옆·뒤로, 뒷줄 은둔자를 앞으로', '결과: 앞에 앉은 쪽 참여·기억↑ / 뒤로 보낸 쪽↓'],
    'We found that this strategy not only increased the participation and recall of the normally negative participants who sat up front, it also decreased the participation and recall of the usually positive participants who had been sent to the back.',
    ['people who sit in the front row learn and retain more', 'ask the most questions', 'The side areas and back are the least responsive and attentive.', 'we placed name cards on participants\' seats', 'increased the participation and recall ... decreased the participation and recall'],
    [('①', 'they show more attention to the speaker in order to avoid <u>being called on</u>.', '✕ calling on / to be called on', '◯ <b>avoid + -ing</b> · 지목"당하는" → <b>being p.p.</b>', '앞줄이 집중하는 이유'),
     ('⑤', 'it also decreased the participation and recall of the usually positive participants <u>who had been sent</u> to the back.', '✕ who had sent / which', '◯ 사람 선행사 → <b>who</b> · 보내"진" → <b>과거완료 수동</b>', '실험 결과(양방향)')],
    [('retain', '다시 얻다', '기억하다(간직하다)'), ('hermit', '영웅(hero)', '은둔자'), ('call on', '방문하다', '(수업에서) 지목하다')],
    {'kt': '연구에 따르면 앞줄에 앉는 사람들은 청중 가운데 다른 사람들보다 더 많이 배우고 기억한다.', 'k': 'Studies show that people who sit in the front row learn and retain more than others in the audience',
     'p': ['Your seat <b>affects your participation and memory</b>. (자리가 참여와 기억에 영향)'],
     'sy': [('retain', 'keep · remember', '기억하다'), ('attentive', 'alert · heedful', '주의 깊은'), ('enthusiastic', 'eager · keen', '열정적인')],
     'c': ['질문을 <b>가장 많이</b> 하는 곳 = <b>가운데</b>(안전 지대) — 앞줄 ✕', '실험 결과는 <b>양방향</b>: 앞으로 간 쪽↑ + 뒤로 간 쪽↓']},
    [("Enthusiastic people learn equally well anywhere", '어디서나 똑같이 ✕ — 뒤로 가면 줄어듦'), ("People in the back ask the most questions", '뒤가 질문 최다 ✕ — 가운데'), ("Seat position has no effect on recall", '기억과 무관 ✕')],
    [('fill', [('being called on', 'avoid + -ing · 지목"당하는" 것 → being p.p.'), ('calling on', '지목"당하는" 것 → 수동'), ('to be called on', 'avoid 뒤에는 -ing'), ('being calling on', '수동 = being + p.p.')]),
     ('fill', [('who had been sent', '사람 선행사 → who · 보내"진" 것 → 과거완료 수동'), ('who had sent', '참가자가 보낸 게 아니라 "보내진" 것'), ('which had been sent', '사람(participants) → who'), ('who had been sending', '수동 = been + p.p.')])],
    [('learn and <u>retain</u> more than others', [('to keep in memory', '기억하다'), ('to get back again', '다시 얻다 — 착각'), ('to forget', '잊다 — 반대'), ('to repeat', '반복하다')]),
     ('well-known back-row <u>hermits</u> sat in the front', [('people who like to stay alone and hidden', '은둔자(혼자 있는 사람)'), ('heroes', '영웅 — 착각'), ('teachers', '교사'), ('leaders', '리더')])],
    "Where you sit affects how much you participate and remember")

SRC_DAY['추가 4'] = ['ax4']
add('추가 4', '순서', '엇갈린 신호: 무엇을 보상할까',
    ('말로 가치를 밝히면 충분하다', '<b>보상 방식</b>이 말보다 강한 신호 → 한 측면만 보상하면 나머지는 무시된다'),
    'Words alone don\'t set values — what you reward sends the real message.',
    ['선택·행동 = 우리의 가치에 대한 메시지', '예) "고객 응대가 최우선"이라 말하는 콜센터 관리자', '그런데 받은 전화 수로 급여 → 속도 = 응대 질의 희생', '엇갈린 신호 → 직원 혼란 → "무엇을 보상할까?"', '성과는 다차원인데 보상은 측정 쉬운 하나만 → 나머지는 무시하라는 메시지'],
    'Simple "one-aspect" compensation sends a clear message to the workers: concentrate on what we\'re paying you for and ignore everything else.',
    ['Our choices and actions send messages to others about our values.', '"customer care is the most important thing for our company."', 'employees are paid by the number of calls they answer', 'Such mixed signals leave the employees confused', 'compensation is only given to one aspect of performance'],
    [('③', 'This incentive sends a very different signal about what the manager is looking for: it\'s about being fast, <u>which</u> comes at the expense of quality of care.', '✕ that / what', '◯ , which = 앞 내용(<b>계속적 용법</b>)', '속도 vs 질'),
     ('④', 'Such mixed signals <u>leave</u> the employees <u>confused</u> about the manager\'s values and expectations.', '✕ leaves / confusing', '◯ <b>leave + O + p.p.</b>(혼란스러운 상태로) · 주어 signals(복수)', '엇갈린 신호의 결과')],
    [('incentive', '사건(incident)', '유인책(보상)'), ('compensation', '칭찬(compliment)', '보수(보상)'), ('at the expense of', '~의 비용으로(돈)', '~을 희생하여')],
    {'kt': '…보상은 성과의 한 측면, 보통 측정하기 가장 쉬운 측면에만 주어진다.', 'k': '... compensation is only given to one aspect of performance, typically the one that is easiest to measure.',
     'p': ['People <b>follow the incentives</b>, not the slogans. (구호가 아닌 보상을 따른다)'],
     'sy': [('incentive', 'motivation · inducement', '유인책'), ('multidimensional', 'many-sided · complex', '다차원적인'), ('compensation', 'pay · remuneration', '보수')],
     'c': ['순서 단서: 일반론 → Consider(관리자의 말) → That\'s a signal → Now, imagine(급여 방식) → mixed signals → 질문 → 일반화', '보상받는 측면 = 보통 <b>측정하기 가장 쉬운</b> 것(전화 수)']},
    [("Stating values clearly is enough to guide employees", '말로 충분 ✕ — 보상이 더 강한 신호'), ("Paying by the number of calls improves quality of care", '전화 수 급여 → 질 향상 ✕ — 질 희생'), ("Compensation usually covers every aspect of performance", '모든 측면 보상 ✕ — 한 측면만')],
    [('fill', [('which', '앞 내용 전체를 받는 계속적 which'), ('that', '콤마 뒤에는 that ✕'), ('what', '앞 내용(선행사)이 있어요'), ('who', '사람이 아니에요')]),
     ('fill', [('leave … confused', 'leave + O + p.p.(혼란스러운 상태로) · 주어 signals(복수)'), ('leave … confusing', '직원이 "혼란을 느끼는" 상태 → confused'), ('leaves … confused', '주어 mixed signals는 복수'), ('leave … confuse', 'leave + O + 보어(분사·형용사)')])],
    [('the manager sets the <u>incentives</u>', [('rewards that motivate people', '유인책(보상)'), ('accidents', '사건 — incident와 혼동'), ('punishments', '처벌 — 반대'), ('schedules', '일정')]),
     ('<u>compensation</u> is only given to one aspect of performance', [('payment for work', '보수(보상)'), ('a compliment', '칭찬 — 착각'), ('a complaint', '불평'), ('a competition', '경쟁')])],
    "What you reward sends a stronger message than what you say about your values")

SRC_DAY['추가 5'] = ['ax5']
add('추가 5', '무관', '감염병을 이겨 온 의학',
    ('감염병은 여전히 손쓸 수 없다', '페니실린·백신·위생 관리·치료로 <b>감염병 치료·예방이 크게 발전</b>'),
    'Medicine has not been helpless — penicillin, vaccines, and hygiene have greatly reduced infectious disease.',
    ['과학·기술 → 감염병 치료·예방의 엄청난 진보', '1928 플레밍 페니실린 → 노벨상, 가장 큰 돌파구', '1796년경 제너: 우두 노출 → 천연두 보호', '백신 → 세균·바이러스 질환 부담↓, 천연두 바이러스 근절', '콜레라·말라리아: 위생 관리 / 치명적 바이러스 질환 → 관리 가능한 만성 질환'],
    'Scientific developments and technologies in medical practice have brought us enormous progress in the treatment and prevention of infectious diseases.',
    ['enormous progress in the treatment and prevention of infectious diseases', 'The discovery of penicillin in 1928 by Alexander Fleming', 'after exposure to the cowpox virus', 'have even led to the elimination of poxvirus', 'turned viral diseases that were deadly into chronic manageable diseases'],
    [('②', 'The discovery of penicillin in 1928 by Alexander Fleming, <u>for which</u> he later received the Nobel Prize, <u>was</u> one of the biggest breakthroughs ...', '✕ which / were', '◯ prize for ~ → <b>for which</b> · 주어 <b>The discovery</b> → was', '긴 주어 구조'),
     ('⑤', 'treatment therapies <u>turned</u> viral diseases <u>that were deadly</u> into chronic manageable diseases.', '✕ turning / that was', '◯ <b>turn A into B</b> · 선행사 복수 → were', '치명적 → 관리 가능')],
    [('burden', '가방', '부담(질병 부담)'), ('elimination', '선거(election)', '제거(근절)'), ('breakthrough', '휴식(break)', '돌파구(획기적 발견)')],
    {'kt': '실험실에서 개발된 백신은 … 심지어 천연두 바이러스의 근절로까지 이어졌다.', 'k': 'Vaccines developed in laboratories ... have even led to the elimination of poxvirus.',
     'p': ['Medicine has <b>dramatically reduced</b> the threat of infections. (감염의 위협을 크게 줄였다)'],
     'sy': [('breakthrough', 'advance · discovery', '돌파구'), ('elimination', 'eradication · removal', '근절'), ('manageable', 'controllable · treatable', '관리 가능한')],
     'c': ['연도: 페니실린 <b>1928</b>(플레밍, 노벨상) · 제너 <b>1796</b>년경 · 우두는 사람에게 <b>무해</b>', '치명적 바이러스 질환 → 완치 ✕ → <b>관리 가능한 만성 질환</b>으로']},
    [("Infectious diseases still cannot be treated at all", '전혀 치료 불가 ✕'), ("Edward Jenner discovered penicillin", '제너가 페니실린 ✕ — 플레밍'), ("The cowpox virus is deadly to humans", '우두가 치명적 ✕ — 무해')],
    [('fill', [('for which … was', 'received the prize for ~ → for which · 주어 The discovery(단수)'), ('which … was', '전치사 for가 빠졌어요'), ('for which … were', '주어는 The discovery(단수)'), ('for that … was', '전치사 + that ✕')]),
     ('fill', [('turned … that were deadly', 'turn A into B · 선행사 diseases(복수)'), ('turned … that was deadly', '선행사 viral diseases는 복수'), ('turning … that were deadly', '동사 자리예요(therapies의 동사)'), ('turned … what were deadly', '선행사가 있으니 that')])],
    [('the reduction of the <u>burden</u> of bacterial and viral diseases', [('a heavy load; serious harm', '부담'), ('a bag', '가방'), ('a cure', '치료법 — 반대'), ('a cause', '원인')]),
     ('one of the biggest <u>breakthroughs</u>', [('important discoveries', '돌파구(획기적 발견)'), ('short rests', '짧은 휴식 — break 착각'), ('failures', '실패 — 반대'), ('accidents', '사고')])],
    "Medical science has made great progress in treating and preventing infectious diseases")

SRC_DAY['추가 6'] = ['ax6']
add('추가 6', '삽입', '용도마다 다른 물 안전 기준',
    ('깨끗한 물 = 보기에 투명한 물, 기준은 하나', '수질 = <b>기준(benchmark)</b> 충족, 용도마다 <b>다른 안전 기준</b>'),
    'Clean water isn\'t about looks or one rule — safety limits differ by how the water is used.',
    ['"깨끗한 물" = 보기에 물 같다는 뜻 X', '수질 = 일정한 기준(benchmark) 충족', '물리·화학·생물 물질의 허용량 안내', '용도(마시기·농사·산업 보일러)에 맞게 안전 보장', '용도가 다양 → 하나의 규칙 X → 냉각수는 수돗물만큼 깨끗할 필요 X → <b>다른 안전 기준</b>'],
    'This is why groups set different "safety limits" for the water dependent on how it will be utilized.',
    ['we don\'t just mean that it looks like a glass of water', 'following a certain set of criteria, or "benchmarks."', 'how much physical, chemical, or biological stuff can be in the water', 'drinking it at home, watering crops on a farm', 'set different "safety limits" for the water dependent on how it will be utilized'],
    [('④', 'These rules ensure the water is safe for anything we want to do with it, <u>whether</u> that\'s drinking it at home, watering crops on a farm, <u>or</u> running it through a huge industrial boiler.', '✕ if ... or / whether ... and', '◯ <b>whether A, B, or C</b> = A든 B든 C든', '용도의 다양함'),
     ('⑤', 'the water that cools down a huge power plant generator <u>doesn\'t</u> need to be <u>as</u> clean <u>as</u> the water you drink from the kitchen tap.', '✕ don\'t / than', '◯ 주어 <b>the water(단수)</b> · <b>not as ~ as</b>', '삽입 근거 예시')],
    [('benchmark', '벤치(의자)', '기준점'), ('utilize', '공과금(utility)', '이용하다'), ('one size fits all', '한 가지 크기', '하나로 모두에 맞추는(획일적인)')],
    {'kt': '우리는 물을 매우 다양한 일에 쓰기 때문에 모두에게 똑같은 \'하나로 다 맞추는\' 규칙을 쓸 수 없다.', 'k': 'We can\'t utilize the same "one size fits all" rule for everyone because we use water for so many diverse things.',
     'p': ['Water standards <b>depend on the purpose</b>. (기준은 용도에 따라)'],
     'sy': [('criterion', 'standard · benchmark', '기준'), ('diverse', 'varied · assorted', '다양한'), ('ensure', 'guarantee · secure', '보장하다')],
     'c': ['삽입 단서: For instance(발전기 냉각수 vs 수돗물) → <b>This is why</b>(다른 안전 기준)', '발전기 냉각수 = 마시는 물<b>만큼 깨끗할 필요 없음</b> — 더 깨끗해야 ✕']},
    [("Clean water simply means water that looks clear", '투명해 보이면 깨끗 ✕ — 기준 충족'), ("One safety rule fits every use of water", '하나의 규칙 ✕ — 용도마다 다름'), ("Cooling water must be cleaner than drinking water", '냉각수가 더 깨끗해야 ✕ — 그럴 필요 없음')],
    [('fill', [('whether … or', 'whether A, B, or C = A든 B든 C든'), ('if … or', '양보의 "~이든"은 whether'), ('whether … and', 'whether의 짝은 or'), ('either … nor', '짝이 맞지 않아요(either – or)')]),
     ('fill', [('doesn\'t … as … as', '주어 the water(단수) · not as ~ as'), ('don\'t … as … as', '주어 the water는 단수'), ('doesn\'t … as … than', 'as의 짝은 as'), ('doesn\'t … more … as', '원급 비교 as ~ as')])],
    [('a certain set of criteria, or "<u>benchmarks</u>."', [('standards used for comparison', '기준'), ('long seats', '벤치 — 착각'), ('marks on a map', '지도 표시'), ('warnings', '경고')]),
     ('dependent on how it will be <u>utilized</u>', [('used', '이용되는'), ('paid as a bill', '공과금으로 내는 — utility 착각'), ('wasted', '낭비되는'), ('cleaned', '정화되는')])],
    "Water quality standards differ depending on how the water will be used")

SRC_DAY['5과 ❶~❹'] = ['h2-chunjae-cho-L5:d1', 'h2-chunjae-cho-L5:d2']
add('5과 ❶~❹', '교과서', '7000그루 참나무 프로젝트의 시작',
    ('보이스 혼자 나무를 심은 개인 작품', '전쟁·환경 피해의 카셀에 <b>시민 참여</b>로 7000그루 — 반대에도 굽히지 않음'),
    'Not one artist planting alone — Beuys invited citizens to plant 7,000 oaks despite opposition.',
    ['참나무 + 현무암 기둥 → 보이스의 7000그루 구상', '2차 대전 폭격 → 산업화·도시화 → 환경 피해', '1982 전시: 전쟁의 파괴 에너지를 건설로', '참나무(성장) + 현무암(불변) = 공존 / <b>시민 참여</b>', '반대(세금 낭비) → 설득 "누구나 변화를 만들 수 있다"'],
    'Beuys believed that community participation was essential to the project\'s success.',
    ['came up with the idea to plant 7,000 oak trees throughout the city', 'Kassel was the heart of German military production', 'turn destructive energy for waging wars into a constructive one', 'community participation was essential to the project\'s success', 'everyone had the ability to make a difference'],
    [('②', 'This resulted in the entire city <u>being bombed</u> to the ground and destroyed.', '✕ bombing / to be bombed', '◯ <b>result in + (의미상 주어) + being p.p.</b> — 도시가 "폭격당한" 것', '전쟁의 피해'),
     ('④', 'He <u>urged</u> everyone <u>to plant</u> their own oak tree and <u>to place</u> one of the basalt columns next to it.', '✕ urged ... planting', '◯ <b>urge + O + to V</b> · to place 병렬', '시민 참여 요청')],
    [('basalt', '소금(salt)', '현무암'), ('coexist', '협력하다(cooperate)', '공존하다'), ('controversy', '대화(conversation)', '논란')],
    {'kt': '보이스는 공동체의 참여가 프로젝트의 성공에 필수적이라고 믿었다.', 'k': 'Beuys believed that community participation was essential to the project\'s success.',
     'p': ['Beuys made art <b>a community effort</b> for nature. (자연을 위한 공동체 작업)'],
     'sy': [('prominent', 'eminent · renowned', '저명한'), ('advocate', 'champion · promote', '옹호하다'), ('opposition', 'resistance · objection', '반대')],
     'c': ['상징: 참나무 = <b>계속 자라는 자연</b> / 현무암 기둥 = <b>변하지 않는 인공물</b> (반대로 바꾼 선지 주의)', '첫 나무 1그루 + 기둥 → 나머지 기둥 <b>6,999개</b>를 미술관 앞 광장에 쌓음']},
    [("Beuys planted all 7,000 trees by himself", '혼자 다 심음 ✕ — 시민 참여'), ("Everyone in Kassel supported the project from the start", '처음부터 모두 지지 ✕ — 논란·반대'), ("The basalt column stood for nature's growth", '현무암 = 자연의 성장 ✕ — 변치 않는 인공물')],
    [('fill', [('being bombed', 'result in + -ing · 도시가 "폭격당한" 것 → being p.p.'), ('bombing', '도시가 폭격당한 것 → 수동'), ('to be bombed', 'result in 뒤에는 (동)명사'), ('been bombed', '전치사 뒤 동명사(being)')]),
     ('fill', [('urged … to plant … to place', 'urge + O + to V · to place 병렬'), ('urged … planting … to place', 'urge + O + to V'), ('urged … to plant … placing', '병렬은 같은 형태(to V)'), ('urged … plant … place', 'urge + O + to V')])],
    [('each paired with a <u>basalt</u> column', [('a dark volcanic rock', '현무암'), ('salt', '소금 — 착각'), ('wood', '나무'), ('metal', '금속')]),
     ('man-made buildings and nature could <u>coexist</u> in harmony', [('to exist together', '공존하다'), ('to cooperate in business', '사업에서 협력하다'), ('to fight', '싸우다 — 반대'), ('to disappear', '사라지다')])],
    "Beuys started the 7000 Oaks project and invited citizens to plant trees despite opposition")

SRC_DAY['5과 ❺~❽'] = ['h2-chunjae-cho-L5:d3', 'h2-chunjae-cho-L5:d4']
add('5과 ❺~❽', '교과서', '함께 만든 숲, 함께 만든 기적',
    ('한 사람의 힘으로 이룬 일', '<b>공동체의 참여</b>가 숲과 공동체 정신을 — 태안에서도 시민의 힘이 기적'),
    'Not one person\'s achievement — community participation planted trees, spirit, and even a miracle in Taean.',
    ['참여 확산 + 심은 뒤 돌봄 → 공동체 의식', '1986 약 5,500그루 → 1987 아들이 마지막 나무', '나무 + <b>공동체 정신</b>을 심은 공동 작업', '태안 2007 유조선 기름 유출', '자원봉사자 인간 띠 → 회복 = <b>함께하면 기적</b>'],
    '... it became a collaborative work by the whole community, planting not only trees, but also community spirit.',
    ['an increasing number of Kassel residents changed their minds', 'his son, Wenzel Beuys, planted the final tree in 1987', 'planting not only trees, but also community spirit', 'resulting in a massive oil spill of about 12,000 kl', 'triumph against disaster is possible when people unite for a greater purpose'],
    [('②', 'By 1986, approximately 5,500 trees <u>had been planted</u>.', '✕ have been planted / had planted', '◯ <b>By + 과거 시점 → 과거완료</b> · 나무가 "심어진" → <b>수동</b>', '숫자 + 시제'),
     ('②', 'The project <u>would not have been realized</u> without the active participation of the Kassel residents.', '✕ would not be realized', '◯ <b>without(~가 없었다면) + 가정법 과거완료</b>', '핵심 메시지')],
    [('legacy', '합법적(legal)', '유산'), ('rally', '시위', '결집하다(모이다)'), ('bear fruit', '열매를 나르다', '결실을 맺다')],
    {'kt': '그 프로젝트는 카셀 주민들의 적극적인 참여가 없었다면 실현되지 못했을 것이다.', 'k': 'The project would not have been realized without the active participation of the Kassel residents.',
     'p': ['Together, ordinary people <b>achieve the impossible</b>. (함께하면 불가능도 가능)'],
     'sy': [('collaborative', 'cooperative · joint', '공동의'), ('persistent', 'tireless · relentless', '끈질긴'), ('contamination', 'pollution · toxicity', '오염')],
     'c': ['숫자: 1986 약 <b>5,500</b>그루 · <b>1987</b> 아들이 마지막 나무 / 태안 <b>2007</b> · 약 12,000kl', '마지막 나무 = 보이스 ✕ → <b>아들 Wenzel</b>(보이스는 완성 전 사망)']},
    [("Beuys planted the final tree himself in 1987", '보이스가 마지막 나무 ✕ — 아들'), ("The project ended once the trees were planted", '심으면 끝 ✕ — 돌봄 계속'), ("The Taean cleanup was done by machines alone", '기계만 ✕ — 자원봉사자 인간 띠')],
    [('fill', [('had been planted', 'By + 과거 시점 → 과거완료 · 나무가 "심어진" 것 → 수동'), ('have been planted', '과거 기준(1986) → 과거완료'), ('had planted', '나무가 심은 게 아니라 심어진 것'), ('had been planting', '수동 = been + p.p.')]),
     ('fill', [('would not have been realized', 'without(~가 없었다면) + 가정법 과거완료'), ('would not be realized', '과거 사실의 반대 → would have p.p.'), ('will not have been realized', '가정법 → would'), ('would not have realized', '프로젝트가 "실현되는" 것 → 수동')])],
    [('As a <u>legacy</u> of his will', [('something left behind for later generations', '유산'), ('legal', '합법적인 — 착각'), ('a debt', '빚'), ('a mistake', '실수')]),
     ('Volunteers from all over the country <u>rallied</u> together', [('came together for a shared purpose', '결집했다(모였다)'), ('raced in cars', '자동차 경주를 했다'), ('argued', '다퉜다'), ('left', '떠났다')])],
    "Community participation completed the 7000 Oaks and also overcame the Taean disaster")

C = [x[0] for x in X]; FE = {x[0]['no']: x[1] for x in X}; G = {x[0]['no']: x[2] for x in X}; T = {x[0]['no']: x[3] for x in X}
A = {x[0]['no']: x[4] for x in X}; R = {x[0]['no']: x[5] for x in X}
SCHOOL = '안곡고2'; SRCLINE = '고2 9·10월 학평 + 고3 6월 모평 + 영어Ⅱ 추가지문 + 천재(조) 5과'; TAG = '9·10월모고_고3_6월_추가지문_천재5과'
SUB1 = '① 9월 모고 · 10월 모고'; SUB2 = '② 고3 6월 · 추가지문 · 5과'
