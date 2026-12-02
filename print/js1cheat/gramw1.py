# 중산고1 STEP 2 문법·어휘 세계관
# s: (흐름 번호, 꼭 알아야 할 문장(원문, <u>포인트</u>), ✕ 헷갈리는 것, ◯ 정답·문법, 왜 중요?)
# v: (단어, ✕ 흔한 뜻, ◯ 이 글에서)
G = {
'18': {'s': [
  ('②', 'At present, the library closes at 5 p.m., <u>which</u> many students feel <u>limits</u> their ability to fully use its resources ...',
   '✕ limit (students에 맞춤)', '◯ limits — 주어는 which(앞 내용 전체=단수), many students feel은 <b>삽입절</b>', '삽입절 뒤 동사 수일치 = 어법 단골'),
  ('④', 'Therefore, I\'d like to <u>ask you to extend</u> the library\'s operating hours to 7 p.m.',
   '✕ ask you extend / extending', '◯ <b>ask + O + to V</b> (5형식, 목적격보어 to부정사)', 'Therefore 뒤 = 글의 목적 문장 · 서술형 영작 1순위')],
 'v': [('demand', '요구하다(사람이)', '(일이 환경을) 필요로 하다'), ('resourceful', '수완 좋은', '자료가 풍부한(environment)')]},
'19': {'s': [
  ('②', 'I felt shaky all over, <u>chewing</u> my thumbnail and <u>jiggling</u> my feet.',
   '✕ chewed ... and jiggle', '◯ chewing · jiggling — <b>동시동작 분사구문</b>, and로 병렬', '처음 심경 = 초조(nervous)의 근거'),
  ('⑤', 'I got a little rush of excitement, <u>knowing</u> I was in — that <u>whatever</u> happened I could be involved ...',
   '✕ knew / known', '◯ knowing = as I knew (<b>분사구문</b>, 능동) · whatever = no matter what (<b>복합관계사</b>, 양보)', '나중 심경 = 설렘(excited)의 근거')],
 'v': [('glance', '응시하다', '흘끗 보다(glance at)'), ('be in', '안에 있다', '(오디션에) 붙다·뽑히다'), ('part', '부분', '배역')]},
'20': {'s': [
  ('②', '<u>It\'s no wonder that</u> students are late for class; they have <u>little</u> reason to be on time.',
   '✕ little = 조금 있는', '◯ <b>It\'s no wonder that ~</b> = ~은 당연하다 · little = 거의 없는(부정)', '교사의 낭비(원인) → 지각(결과) 연결'),
  ('④', 'The first minutes <u>set</u> the tone for the rest of the class.',
   '✕ sets', '◯ set — 주어 The first minutes = <b>복수</b> (현재시제)', '필자의 주장 핵심 문장')],
 'v': [('overlook', '내려다보다', '간과하다'), ('pressing', '누르는', '긴급한'), ('tone', '음색', '분위기')]},
'21': {'s': [
  ('②', 'only some of the atoms that you inhale <u>are exhaled</u> in your next breath.',
   '✕ is (inhale 가까워서)', '◯ are — 주어 <b>some of + 복수명사</b> → 복수 · 원자는 내쉬어지는 것 → <b>수동태</b>', '수일치 + 수동태 동시에 출제 가능'),
  ('③', 'You don\'t "own" the atoms <u>that make up</u> your body; you borrow them.',
   '✕ 원자는 내 것', '◯ own ✕ → borrow ◯ (A 아니고 B) · that = <b>주격 관계대명사</b>, make ← atoms(복수)', '밑줄 caretaker(잠시 맡은 관리인)의 근거')],
 'v': [('present', '선물', '현재의'), ('caretaker', '주인', '(잠시) 맡아 관리하는 사람'), ('means', '의미하다', '수단(by various means)')]},
'22': {'s': [
  ('③', 'It\'s a low-impact way to stay active and fit, <u>making</u> it <u>accessible</u> for people of all ages ...',
   '✕ makes / accessibly', '◯ making = <b>분사구문(결과)</b> · make + O + <b>형용사</b> (5형식 목적격보어)', '목적격보어 형용사 vs 부사 = 어법 단골'),
  ('④', '<u>Besides</u> physical health, gardening has profound mental health benefits.',
   '✕ Besides = ~ 말고는(except)', '◯ Besides = <b>~ 외에도</b>(추가) → 몸 + 마음 둘 다', '요지(몸·마음 모두 좋다)로 넘어가는 전환점')],
 'v': [('tend (to)', '~하는 경향이 있다', '돌보다(Tending to plants)'), ('turn', '돌다', '(퇴비를) 뒤집다'), ('induce', '추론하다', '불러일으키다')]},
'23': {'s': [
  ('②', 'telescopes can bring into clear view <u>that which</u> is <u>too</u> far away for our eyes <u>to</u> perceive on their own',
   '✕ that = 지시어 / 접속사', '◯ <b>that which = what</b>(~하는 것) · 긴 목적어가 뒤로 · <b>too ~ to</b> = 너무 ~해서 못', '구조를 못 보면 해석이 무너지는 문장'),
  ('④', 'some instruments measure properties <u>for which</u> we have no sensory capacity at all',
   '✕ which we have no ... capacity', '◯ <b>전치사 + 관계대명사</b> (capacity for ~) → 뒤는 완전한 문장', '전치사+관계사 = 어법 단골')],
 'v': [('perceive', '받다', '지각하다·감지하다'), ('amplify', '확대 해석하다', '(신호를) 증폭하다'), ('audible', '오디오의', '들을 수 있는')]},
'24': {'s': [
  ('①', 'argue that <u>not only is modern medicine</u> not the only cause ..., many medical advances ... were not the result of animal experimentation.',
   '✕ not only modern medicine is', '◯ not only is modern medicine — <b>부정어 문두 → 도치</b>(동사 + 주어)', '도치 = 어법 단골 · 반대론의 첫 주장'),
  ('④', 'Since the law prescribes that all new drugs ... <u>be tried</u> on animals before they are used in humans',
   '✕ are tried / is tried', '◯ (should) be tried — <b>요구·규정 동사(prescribe) + that절 → 동사원형</b>', '상관관계 = 법 때문(제목·주제의 근거)')],
 'v': [('the former / the latter', '전자 = 뒤', 'former = 앞(동물 실험) · latter = 뒤(의학 발전)'), ('correlation', '인과관계', '상관관계(≠ causation)'), ('prescribe', '처방하다', '(법이) 규정하다')]},
'26': {'s': [
  ('③', 'he released an album ..., <u>which</u> became a surprise hit and helped <u>start</u> the global "Save the Whales" movement.',
   '✕ , that', '◯ , which — 콤마 뒤 <b>계속적 용법</b>(that ✕) · help + (to) V → 원형 start 가능', '계속적 용법 that 금지 = 어법 단골'),
  ('④', '<u>The following year</u>, he founded Ocean Alliance to protect whales ..., and he used new, safe methods to study whales <u>without harming</u> them.',
   '✕ The following year = 1970', '◯ 그다음 해 = <b>1971</b> · without + <b>동명사</b>(-ing)', '연도 계산 = 내용 불일치 함정')],
 'v': [('found', 'find의 과거', '설립하다(founded)'), ('release', '풀어주다', '(앨범을) 발매하다'), ('ban', '금지하다(동사만)', '금지(명사: the global ban on ~)')]},
'29': {'s': [
  ('③', 'If <u>put</u> into an enclosure, they are likely to panic, and either die of shock or hit <u>themselves</u> repeatedly ...',
   '✕ putting / them', '◯ If (they are) put — <b>접속사 + p.p. 분사구문</b>(수동) · 주어 = 목적어 → <b>재귀대명사</b>', '29번 어법 포인트 유형 그대로'),
  ('④', 'There is <u>no</u> mammal species that the first settled peoples of that area had <u>more</u> opportunity to domesticate <u>than</u> gazelles.',
   '✕ 가젤은 기회가 적었다', '◯ <b>부정어 + 비교급 = 최상급</b> → 가젤이 기회가 가장 많았다', '"그런데도 가축화 X"라는 대비가 주제')],
 'v': [('game', '게임', '사냥감'), ('flight', '비행', '도주'), ('stand one\'s ground', '땅에 서다', '물러서지 않다')]},
'30': {'s': [
  ('⑤', 'Ironically, <u>the more</u> we have, <u>the bigger</u> our fences, ... and <u>the less</u> we want to share.',
   '✕ the most / more bigger', '◯ <b>the 비교급 ~, the 비교급</b> = ~할수록 더 ~', '주제문(많이 가질수록 덜 나눈다)'),
  ('④', 'they are happy to share because <u>it</u> is in their interest <u>to do so</u>.',
   '✕ it = 부족(tribes)', '◯ it = <b>가주어</b>, to do so(= to share) = 진주어', '유목민이 나누는 이유 = 생존')],
 'v': [('happen upon', '일어나다', '우연히 만나다'), ('for (접속사)', '~를 위해', '왜냐하면(for they know ~)'), ('folk', '민속', '사람들(common folk)')]},
'31': {'s': [
  ('①', '<u>Whether</u> we feel happy or sad, content or discontent, <u>is</u> not determined merely by each individual successive moment ...',
   '✕ are (happy or sad를 보고)', '◯ is — <b>Whether절 주어 = 단수</b> · not merely = 단지 ~만은 아니다', '명사절 주어 수일치 = 어법 단골'),
  ('⑤', 'The euphoria of first love fades, and <u>so does</u> the despair of a break-up.',
   '✕ so the despair does / so is', '◯ <b>so + 대동사(does) + 주어</b> = ~도 그렇다 (fades → does)', '좋은 일·나쁜 일 모두 baseline 복귀 = 빈칸 근거')],
 'v': [('content', '내용', '만족한(content or discontent)'), ('default', '채무 불이행', '기본(값)의'), ('level', '단계', '수평(water seeking its own level)')]},
'32': {'s': [
  ('⑤', 'you can\'t become accustomed to <u>getting</u> less sleep than your body needs.',
   '✕ get (to부정사로 착각)', '◯ getting — <b>be/become accustomed to + -ing</b> (to = 전치사)', '빈칸 정답 근거 + 어법 단골'),
  ('④', '... might explain <u>why</u>, after several nights of ..., <u>you build up</u> a sleep debt <u>that</u> you must make up by sleeping longer than normal.',
   '✕ why do you build up', '◯ <b>간접의문문 = 의문사 + 주어 + 동사</b> · that = 목적격 관계대명사(make up의 목적어)', '수면 빚 = 핵심 개념 문장')],
 'v': [('put off', '끄다', '미루다'), ('make up', '화장하다', '보충하다'), ('catch up with', '따라잡다', '(나쁜 결과가) 결국 닥치다')]},
'33': {'s': [
  ('④', 'that means the uncertainty in knowing the precise Earth-sun distance <u>is</u> larger than the distance between New York and Chicago!',
   '✕ are / distance 보고 헷갈림', '◯ is — 주어 = <b>the uncertainty</b> (in knowing ~ 는 수식어)', '수식어가 긴 주어의 수일치 = 어법 단골'),
  ('⑤', '<u>Whether or not</u> the quoted number is "precise" therefore <u>depends</u> on what I\'m intending to do with it.',
   '✕ depend', '◯ depends — <b>Whether절 주어 = 단수</b> · quoted = 제시된(p.p.)', '빈칸 정답(불확실성은 상대적)의 근거')],
 'v': [('appreciate', '감사하다', '제대로 이해하다'), ('significant digits', '중요한 숫자', '유효숫자'), ('quote', '인용하다', '(수치를) 제시하다')]},
'34': {'s': [
  ('③', 'Thus, <u>the harder</u> we push towards a renewable energy system, <u>the faster</u> we have to use fossil energy for the construction process.',
   '✕ the hardest / the most fast', '◯ <b>the 비교급 ~, the 비교급</b> = ~할수록 더 ~', '빈칸 정답(역설)의 근거'),
  ('②', 'Production of solar panels <u>requires</u> scarce and expensive minerals <u>which must be excavated</u>',
   '✕ require (panels 보고)', '◯ requires — 주어 = <b>Production</b>(단수) · 광물은 채굴되는 것 → <b>수동태</b>', '수일치 + 수동태')],
 'v': [('undermine', '밑에서 받치다', '약화시키다'), ('seldom', '가끔', '거의 ~않는'), ('transition', '번역', '전환')]},
'35': {'s': [
  ('①', 'Humans for centuries <u>have dreamed</u> of machines <u>that could become</u> intelligent and make human-like decisions.',
   '✕ dreamed (과거시제)', '◯ have dreamed — <b>for + 기간 → 현재완료</b> · that = 주격 관계대명사', '시제 어법 · 글 전체의 출발점'),
  ('④', 'Alan Turing asked <u>whether</u> machines could think and reason like humans and then <u>developed</u> the Turing test ...',
   '✕ asked that / developing', '◯ whether = <b>~인지</b>(명사절) · asked ... and <b>developed</b> (동사 병렬)', 'AI 역사 흐름: 신화 → 문학 → 튜링 → 매카시')],
 'v': [('coin', '동전', '(새 말을) 만들다(coined)'), ('automaton', '자동차', '자동인형'), ('endow', '기부하다', '(능력을) 부여하다(endowed with)')]},
'36': {'s': [
  ('④', 'the tortoise\'s bladder acts as a holding tank, <u>allowing</u> it <u>to reabsorb</u> water back into its body.',
   '✕ allows it reabsorb', '◯ allowing = <b>분사구문(결과)</b> · <b>allow + O + to V</b>', 'But 뒤 핵심 = 정교한 방광(순서의 열쇠)'),
  ('⑥', 'Tortoises become <u>so</u> terrified when people pick them up <u>that</u> they empty their bladders, <u>losing</u> their precious water reserves.',
   '✕ terrifying / very ~ that', '◯ <b>so + 형용사 + that</b> = 너무 ~해서 … · 사람이 겁먹은 → <b>terrified</b>(p.p.)', '들어 올리지 말라는 이유(마지막 문단)')],
 'v': [('surface', '표면', '(동사) 밖으로 나오다'), ('stock up on', '주식', '비축하다'), ('reserve', '예약', '비축(량)')]},
'37': {'s': [
  ('③', 'Because the brakes change your movement, ..., they <u>must be exerting</u> a force on the bicycle and you',
   '✕ must = ~해야 한다', '◯ must = <b>~임에 틀림없다(추측)</b> + 진행형', '움직임이 바뀜 → 힘이 있다는 결론'),
  ('③', 'This is the force <u>called</u> friction, <u>which tends</u> to slow down moving things by acting in the direction opposite to movement',
   '✕ calling / which tend', '◯ called = <b>과거분사</b>(~라 불리는) · which(= friction) → <b>tends</b>', '마찰력의 정의 문장')],
 'v': [('level', '수준', '평평한(level road)'), ('grip', '손잡이', '꽉 잡다(동사)'), ('generate', '세대', '발생시키다')]},
'38': {'s': [
  ('①', 'nonlinear computer-based systems <u>that allow</u> random access to any video shot or scene <u>without having to</u> fast forward ...',
   '✕ allows', '◯ allow — 선행사 <b>systems</b>(복수) · <b>without having to V</b> = ~할 필요 없이', '비선형 편집의 정의'),
  ('④', 'If a mistake was made or new information needed to be added the whole piece <u>had to be retyped</u>.',
   '✕ had to retype', '◯ had to be retyped — 글 전체는 다시 쳐지는 것 → <b>수동태</b>', '선형 = 타자기 비유(삽입 위치 근거)')],
 'v': [('shot', '총 쏘기', '(영상의) 장면'), ('highlight', '형광펜', '장점·백미'), ('random access', '아무렇게나 접근', '원하는 곳에 바로 접근')]},
'39': {'s': [
  ('②', 'In judging a person <u>not only</u> her actions <u>but also</u> her intentions and motives <u>are</u> relevant.',
   '✕ is', '◯ are — <b>not only A but also B → B에 수일치</b> (intentions and motives)', '수일치 어법 단골 · 의도도 중요하다'),
  ('④', 'it is worth <u>mentioning</u> to avoid the false impression <u>that it is</u> the actual consequences of a person\'s actions <u>that</u> count ...',
   '✕ worth to mention', '◯ <b>be worth -ing</b> · impression that(<b>동격</b>) · <b>it is ~ that 강조구문</b>', '바로 뒤 "But actual consequences are important." 삽입 근거')],
 'v': [('count', '세다', '중요하다(count toward)'), ('mean well', '의미가 좋다', '선의로 하다'), ('slapstick', '막대기', '몸 개그(코미디)')]},
'40': {'s': [
  ('③', 'The functional relationship we have with objects <u>creates</u> visual expectations <u>that interfere</u> with our ability to see "like a camera."',
   '✕ create (objects 보고)', '◯ creates — 주어 = <b>relationship</b> (we have ~ 앞 관계대명사 생략) · interfere ← expectations', '요약문 핵심(기대가 보는 것을 방해)'),
  ('⑤', 'photographs are often <u>surprising</u> because they don\'t interpret confusing details <u>but</u> simply serve them up to us ...',
   '✕ surprised', '◯ surprising — 사진이 놀라움을 <b>주는</b> → 현재분사 · <b>not A but B</b>', '감정분사 = 어법 단골 · 카메라의 공정함')],
 'v': [('profile', '프로필', '옆모습'), ('impartially', '부분적으로', '공정하게'), ('indifference', '차이 없음', '무관심')]},
'41·42': {'s': [
  ('①', '"May I help you?" are the worst four words ... because they don\'t <u>encourage</u> the customer <u>to talk</u> and <u>put</u> them on the defensive.',
   '✕ encourage ... talk / putting', '◯ <b>encourage + O + to V</b> · don\'t encourage ... and <b>put</b> (동사 병렬)', '제목·주제 = 최악의 네 단어'),
  ('④', 'The approach has to promote a comfortable environment <u>that makes</u> customers <u>feel</u> there is no rush.',
   '✕ make / to feel', '◯ makes(← environment) · <b>사역동사 make + O + 동사원형</b>', '해결책 = 압박 없는 분위기')],
 'v': [('utter', '완전한', '(말을) 하다(동사)'), ('rote', '경로', '판에 박힌·기계적인'), ('stop cold', '차갑게 멈추다', '딱 끊어 버리다')]},
'3과 ❶❷': {'s': [
  ('③', 'her father moved the family 200 kilometers away <u>so that</u> she <u>could</u> enter high school.',
   '✕ so = 그래서', '◯ <b>so that + S + can/could</b> = ~하기 위해서(목적)', '아버지의 희생 = 이야기 전개 포인트'),
  ('③', 'By her junior year, she <u>had taken</u> all the math courses the college could offer.',
   '✕ has taken / took', '◯ <b>By + 과거 시점 → 과거완료</b> · courses (that) — 목적격 관계대명사 생략', '시제 어법 · 영재성 근거')],
 'v': [('make', '만들다', '(좋은 ~이) 되다(make a good mathematician)'), ('segregated', '분해된', '(인종) 분리된'), ('honors', '명예', '우등(with highest honors)')]},
'3과 ❸': {'s': [
  ('①', '<u>It was not until</u> 1953 <u>that</u> Katherine found a job at a NASA field center in Virginia.',
   '✕ 1953년까지 일하지 않았다', '◯ <b>It was not until A that B</b> = A가 되어서야 비로소 B', '서술형·해석 단골 구문'),
  ('④', 'The <u>embarrassed</u> male workers <u>had no choice but to let</u> her in.',
   '✕ embarrassing / letting', '◯ 사람이 당황한 → <b>embarrassed</b> · <b>have no choice but to V</b> = ~할 수밖에 없다', '질문으로 차별 관행을 깬 장면')],
 'v': [('computer', '전자 컴퓨터', '계산하는 사람'), ('manually', '남자처럼', '손으로'), ('credit', '신용', '(공로) 인정')]},
'3과 ❹❺': {'s': [
  ('①', 'Glenn, <u>who was concerned about</u> its accuracy, asked Katherine Johnson <u>to double-check</u> the machine\'s figures by hand.',
   '✕ concerning / double-check(원형)', '◯ , who = <b>계속적 용법</b> · be concerned about = 걱정하다 · <b>ask + O + to V</b>', '컴퓨터보다 믿은 손 계산'),
  ('④', 'she dedicated the rest of her life to <u>championing</u> access to STEM education for Black girls.',
   '✕ champion', '◯ <b>dedicate A to -ing</b> (to = 전치사)', '은퇴 후의 공헌 · 어법 단골')],
 'v': [('figure', '인물', '수치'), ('champion', '챔피언', '옹호하다(동사)'), ('orbit', '궤도(명사)만', '궤도를 돌다(동사: orbit the Earth)')]},
}
