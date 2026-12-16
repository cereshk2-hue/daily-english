# 12/16 대진고2 최종 예상 1회 (djvx4) — ① 학교 어휘 프린트 유의어·반의어를 모고 지문에 녹임 ② 모고는 원래와 다른 유형 + 선지 바꿔 말하기
# ③ 교과서 서술형 = 우리말 → 어휘 프린트 유의어로 바꾼 영작 ④ 어법 = 다른 모고 지문에 문법을 비틀어 넣음
from xcommon import *
KEY = '②④①⑤①③④②⑤④③①③⑤②⑤②④①③'
I = []
# ───── [1~3] 3과 ❸❹ ─────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "On voting day, every possible event was assigned a letter: A stood for the art show, B for the bake sale, and C for the charity concert. Each of the 20 council members received a slip of paper and was directed to list the options according to their (A) [ <b>inclination</b> / <b>dislike</b> ]. A member whose top choice was the charity concert, followed by the bake sale and then the art show, would therefore write CBA. Once everyone had cast a ballot, the slips were tallied.",
 "The FPTP method is the most straightforward of the three. Whichever option collects the most first-preference votes wins, while second and third preferences do not count at all and are simply (B) [ <b>disregarded</b> / <b>scrutinized</b> ]. Because the charity concert gained 8 first-preference votes, compared with 5 for the art show and 7 for the bake sale, the council promptly ascertained that it was the winner. Easy as it is to grasp, this method has a considerable drawback: an option can triumph without the backing of the (C) [ <b>majority</b> / <b>minority</b> ]. Only 8 of the 20 members, a mere 40% of the aggregate votes, had picked the concert first.")))
I.append(M('3과 ❸❹', '위 글의 (A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', '',
 ['dislike – disregarded – minority', 'inclination – disregarded – majority', 'inclination – scrutinized – majority', 'dislike – scrutinized – minority', 'inclination – disregarded – minority'], 1,
 "(A) 선호하는 순서대로(in order of preference) (B) 2·3순위는 아예 안 셈 → 무시됨 (C) 과반(majority)의 지지 없이도 이김",
 ['✘ (A)(C) 반대', '✔ inclination – disregarded – majority', '✘ (B) scrutinized(꼼꼼히 조사되는)는 not count와 반대', '✘ 셋 다 반대', '✘ (C) 8명이 40% → 과반이 아님'],
 "어휘 프린트: preference = inclination ↔ dislike · ignore = disregard · majority ↔ minority"))
I.append(M('3과 ❸❹', '위 글의 내용과 일치하지 <u>않는</u> 것은?', '',
 ['Each council member was asked to rank the three events on a slip of paper.', 'A ballot reading CBA meant that the art show was the member\'s last choice.',
  'Under the FPTP method, only first-preference votes decide the result.', 'The bake sale received more first-preference votes than the charity concert.',
  'The FPTP winner was not chosen first by most of the council members.'], 3,
 "1순위 표: 콘서트 8 · 베이크 세일 7 · 미술 전시 5 → 베이크 세일이 더 적음",
 ['✔ list the options according to their inclination', '✔ CBA = 콘서트-세일-전시 → 전시가 마지막', '✔ second and third preferences do not count', '✘ 7 < 8', '✔ 20명 중 8명(40%)만 1순위'],
 "숫자 비교 선지는 표를 다시 세기"))
I.append(M('3과 ❸❹', '위 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
 BOX("→ Although the FPTP method is (A) ________ to understand, it can (B) ________ an option that most voters did not rank first."),
 ['effortless – crown', 'demanding – crown', 'effortless – eliminate', 'intricate – reject', 'demanding – eliminate'], 0,
 "쉽고 단순함(straightforward, easy to grasp) → 이해하기 '쉬운' / 대부분이 1순위로 고르지 않은 선택지를 '우승시킬'(crown) 수 있음",
 ['✔ effortless = easy · crown = make a winner', '✘ (A) demanding(힘든) ↔ effortless', '✘ (B) eliminate — 오히려 이기게 함', '✘ (A) intricate = complex', '✘ 둘 다 반대'],
 "어휘 프린트: challenging = demanding ↔ effortless · complex = intricate ↔ straightforward"))
# ───── 4. 3과 ❺ 어법 ─────
I.append(M('3과 ❺', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Next, the members scrutinized the ballots with the AV method and soon realized the outcome would differ. The AV method may involve more than one round of counting. For an option ① " + U('to win') + " in the first round, it must secure over half of the first-preference votes. Since the charity concert had captured only 40%, a second count was necessary. The art show, ② " + U('which') + " received the fewest first-preference votes, was eliminated, with only 5 members ③ " + U('having voted') + " for it, and their ballots were reallocated according to their second preferences. Four of those votes went to the bake sale and one to the concert, giving the bake sale 11 votes in total. Unfortunately, the AV method is not impeccable either: it sometimes lets second-preference votes ④ " + U('carry') + " more weight than first-preference ones, which is exactly what happened when the bake sale won largely thanks to the second-preference votes it ⑤ " + U('was received') + ".")),
 list(C), 4,
 "the second-preference votes (that) it received — 베이크 세일이 표를 '받은' 것 → 능동 received",
 ['✔ 의미상 주어 for an option + to win', '✔ 계속적 용법 which(주격)', '✔ with + 명사 + 완료 분사(투표한 상태)', '✔ let + O + 동사원형', '✘ was received → received'],
 "목적격 관계대명사 생략 문장 안의 동사 태(능동/수동) 함정"))
# ───── 5. 4과 ❷ 빈칸 ─────
I.append(M('4과 ❷', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "What precisely is e-waste? The term denotes electronic devices and electrical equipment that have been dumped. Because these products contain noxious substances such as lead, e-waste poses a grave peril to both health and the environment. Worse still, the volume of e-waste generated annually is rising at a disturbing pace. In 2021, 57.4 million metric tons were produced across the globe, a 37% jump from 2014, when such data first began to be gathered. Experts forecast that by 2030 the yearly amount will have doubled within a mere 16 years. Accordingly, measures are being taken to tackle the issue, and most of them aim at ________.")),
 ['rendering products simpler to fix', 'manufacturing devices that never need to be replaced', 'banning the sale of electronic devices that contain lead',
  'collecting data on e-waste more accurately', 'shipping discarded devices to developing countries'], 0,
 "본문: most of which are focused on making products easier to repair → 제품을 고치기 더 쉽게 만드는 것",
 ['✔ render = make · simpler to fix = easier to repair', '✘ 교체가 필요 없는 기기 — 언급 없음', '✘ 판매 금지 — 언급 없음', '✘ 데이터 수집은 배경', '✘ 언급 없음'],
 "어휘 프린트: toxic = noxious · hazard = peril · alarming = disturbing · predict = forecast · address = tackle · yield = render"))
# ───── 6. 4과 ❹ 문맥상 낱말 ─────
I.append(M('4과 ❹', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "In January 2021, France passed a ① " + U('regulation') + " that obliges every maker to put a \"repairability index\" on five types of electronic devices and electrical appliances: smartphones, laptops, washing machines, televisions, and lawn mowers. Employing a score that ② " + U('ranges') + " from 0 to 10 together with a color code, the index enables buyers to see at a ③ " + U('gaze') + " how easily a product can be fixed before buying it. The index ④ " + U('takes into consideration') + " several factors, such as the availability of repair manuals, the ease of dismantling, and the price of ⑤ " + U('extra') + " parts. A low score on a bright red label signals that repair will be hard, whereas a high score on a green label shows that the product is simple to fix.")),
 list(C), 2,
 "Information at a Glance — 한눈에(at a glance) 보게 해 주는 지수 → gaze(응시)는 반대",
 ['✔ bill = proposed law(법안) ≒ regulation', '✔ range(범위가 ~에 이르다)', '✘ glance(흘끗 봄) ↔ gaze at(응시하다)', '✔ take into account = take into consideration', '✔ spare = extra'],
 "어휘 프린트의 반의어(glance ↔ gaze at)를 하나 끼우는 대진고 단골 방식"))
# ───── 7. 3과 ❷ 순서 ─────
I.append(M('3과 ❷', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
 BOX("The Greenville High School student council had to work out how to raise funds for needy children. They had three alternatives: an art show, a bake sale, and a charity concert.") + BOX(P(
 "(A) Asked for guidance, Ms. Akers, the council's mentor, urged them to set aside the familiar voting method and experiment with something different instead.",
 "(B) Having done some research, the members opted for three voting systems — FPTP, AV, and Condorcet — and the whole council was eager to see whether each method would generate a different result.",
 "(C) Opinions, however, clashed, so the members decided to settle the matter by casting ballots.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 3,
 "세 선택지 → (C) 의견 충돌 → 투표로 결정 → (A) 조언 구함 → 다른 방법 시도 권유 → (B) 조사 후 세 가지 방식 선택",
 ['✘ (A) 조언은 투표 결정 뒤', '✘ (B) Having done some research는 조언 뒤', '✘ (B)가 먼저 올 수 없음', '✔ (C) – (A) – (B)', '✘ (B)의 세 방식 선택은 (A) 권유 뒤'],
 "어휘 프린트: conflict = clash · advisor = mentor · encourage = urge · yield = generate"))
# ───── 8. 10월 20 → 네모 어휘 ─────
I.append(M('10월 모고 20', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Life overflows with possibilities. If we, as gardeners do, provide a suitable setting and let children grow at their own pace, they will explore the world on their own, (A) [ <b>fostering</b> / <b>stifling</b> ] curiosity, creativity, and independence. Such children cherish life and dare to take on challenges. If, however, we act like carpenters and keep trying to shape children into our ideal image, they will gradually (B) [ <b>retain</b> / <b>forfeit</b> ] their autonomy and grow used to following instructions. As they mature, they soon lose their bearings, since they are accustomed to having things arranged for them. Our role, therefore, should be that of gardeners, who supply sunlight, rain, and fertile soil, not that of carpenters, who carve out a (C) [ <b>faultless</b> / <b>defective</b> ] piece according to their own will.")),
 ['stifling – retain – defective', 'fostering – forfeit – faultless', 'fostering – retain – faultless', 'stifling – forfeit – defective', 'fostering – forfeit – defective'], 1,
 "(A) 스스로 탐구하며 호기심 등을 '길러' (B) 자율성을 '잃고' (C) 목수가 원하는 '완벽한' 작품(원문 perfect)",
 ['✘ 셋 다 반대', '✔ fostering – forfeit – faultless', '✘ (B) retain(유지하다)은 lose와 반대', '✘ (A)(C) 반대', '✘ (C) defective(결함 있는) ↔ faultless'],
 "어휘 프린트: foster ↔ stifle · obtain ↔ forfeit · flawless = faultless ↔ defective"))
# ───── 9. 10월 21 → 제목 ─────
I.append(M('10월 모고 21', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "To grasp how borrowing and lending reshape the way people see the world, consider what an interest rate does to our sense of time. Suppose you lend money to someone at 10 percent a year for five years. That rate signifies that the money carries a cost reflecting both the risk that you may never be repaid and what you forgo by not spending it yourself. The more prolonged the loan, the likelier it is that you won't be paid back, since repayment lies further in an unknowable future, and the longer you must wait to spend the money. For lending to be worth the lender's while, therefore, money must have a price — a cost to the borrower and income to the lender — and that price incorporates the value of time. A bird in the hand, in other words, is worth two in the bush.")),
 ['Why Lenders Prefer Short-Term Loans to Long-Term Ones', 'How Borrowing Encourages People to Spend More Money', 'The Hidden Risks of Lending Money to Strangers',
  'Saving Money Today for a Brighter Tomorrow', 'Interest: The Price We Put on Waiting'], 4,
 "이자율 = 돌려받지 못할 위험 + 지금 못 쓰는 기회비용 → 시간의 가치에 매긴 가격",
 ['✘ 장단기 선호 비교 아님', '✘ 소비 증가 언급 없음', '✘ 낯선 사람 언급 없음 · 위험은 일부', '✘ 저축 권유 아님', '✔ interest = price on time(waiting)'],
 "어휘 프린트: indicate = signify · extend = prolong · contain = incorporate"))
# ───── 10. 10월 23 → 불일치 ─────
I.append(M('10월 모고 23', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', BOX(P(
 "Studies of cephalopod neurobiology indicate that an octopus has around five hundred million neurons. What renders this system unusual is where many of them are located. Over half are spread throughout the arms instead of being confined to the central brain. Each arm contains networks of nerve cells that can direct complex movements and respond to sensory input on the spot, so many actions do not call for detailed commands from the brain. The arms thus operate as highly capable extensions of the nervous system that deal with the surroundings directly. The suckers lining each arm play a crucial part in this. They provide a firm grip and also detect chemical signals on the surfaces they touch, which, marine biologists have demonstrated, allows the animal to collect chemical information through contact. In effect, an octopus can taste whatever it touches.")),
 ['More than half of an octopus\'s neurons are found outside its central brain.', 'An octopus\'s arms can respond to sensory information without waiting for the brain.',
  'The suckers on an octopus\'s arms serve to sense chemicals as well as to grip.', 'Every movement of an octopus is directed in detail by its central brain.',
  'Marine biologists have shown that octopuses gather chemical information by touch.'], 3,
 "많은 동작이 뇌의 세세한 명령 없이 팔에서 처리됨 → 대부분을 뇌가 세세히 지시 ✘",
 ['✔ over half are spread throughout the arms', '✔ respond to sensory input on the spot', '✔ firm grip + detect chemical signals', '✘ do not call for detailed commands from the brain', '✔ collect chemical information through contact'],
 "선지 바꿔 말하기: outside its central brain = not confined to · without waiting = on the spot"))
# ───── 11. 10월 24 → 빈칸 ─────
I.append(M('10월 모고 24', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Consistent as he may be, some of Aristotle's ideas strike us today as odd. He saw no difficulty in justifying slavery, for instance, and in his age philosophers occupied positions of great privilege and influence. Because they devoted themselves to contemplating the highest human good, they were regarded as deserving all the finest things in life — a claim that seems curiously self-serving. It is worth remembering that ________, and Aristotle is clearly no exception. His notion of human flourishing would hardly be as inclusive as we would wish today; his idea of what is right and good is best taken as a sign of how the privileged elite of ancient Greece tended to view such matters. So, for all its strengths, it is also profoundly flawed.")),
 ['great thinkers usually reject the values of their own society', 'philosophers should be judged only by the logic of their arguments', 'even the greatest minds are products of their era and their audience',
  'ancient ideas remain impeccable guides for modern life', 'privilege tends to make thinkers more open to others'], 2,
 "노예제 정당화·특권층의 관점 → 위대한 사상가도 자기 시대와 청중에 묶여 있다(Aristotle도 예외 아님)",
 ['✘ 거부한 게 아니라 반영함', '✘ 논리만으로 판단 — 언급 없음', '✔ every great thinker is of her own time and speaks to a particular audience', '✘ flawed와 반대', '✘ inclusive하지 않았음'],
 "어휘 프린트: flawless = impeccable ↔ flawed"))
# ───── 12. 10월 33 → 어법(비틀기) ─────
I.append(M('10월 모고 33', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "These days, growing up is understood less as climbing a fixed ladder of stages and more as a process that keeps unfolding and bending. Central to this way of thinking ① " + U('lie') + " the notion of plasticity — our ability to alter, adjust, and rebuild how we think, feel, and act as experiences, surroundings, and our bodies change. In this light, people are no mere receivers of development but agents ② " + U('capable of') + " growing at any age. Older theories held development ③ " + U('to occur') + " chiefly in the early years, with adulthood ④ " + U('regarded') + " as a plateau and old age as a slide downhill. Plasticity overturns this rigid picture: change may be greater in some periods than in others, yet no period of life is closed to adaptation and ⑤ " + U('renewal') + ".")),
 list(C), 0,
 "부사구(Central to this way of thinking)가 문두로 나가 도치 → 동사 + 주어(the notion, 단수) → lies",
 ['✘ lie → lies (주어 the notion of plasticity 단수)', '✔ agents를 꾸미는 형용사구(who are capable of)', '✔ hold + O + to-v(~가 …한다고 여기다)', '✔ with + 명사 + p.p.(성인기가 여겨지는)', '✔ adaptation and renewal 병렬(명사)'],
 "장소 부사구 도치 → 뒤에 나오는 진짜 주어에 수일치"))
# ───── 13. 10월 30 → 요약 ─────
I.append(M('10월 모고 30', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "A study by Eva McMahan, a professor of speech communication, confirmed that nonverbal signals carry more weight than words. The effect was especially conspicuous when adults faced conflicting messages, that is, when what was said and what was shown did not correspond. Verbal attempts to manipulate someone are therefore apt to fail if the accompanying body language contradicts the spoken message, because people trust nonverbal cues over verbal ones. If someone says they enjoy your company while avoiding your eyes and forcing a smile, you are unlikely to believe them. Likewise, when a colleague with a sour expression claims to have been glad to take on your workload while you were sick, you probably won't take the claim at face value.")) +
 BOX("→ When what people say and how they behave (A) ________, listeners tend to rely on the (B) ________ signals rather than the words."),
 ['correspond – verbal', 'harmonize – nonverbal', 'diverge – nonverbal', 'match – verbal', 'diverge – verbal'], 2,
 "말과 몸짓이 '어긋날'(diverge = 충돌) 때 사람들은 '비언어적' 신호를 믿음",
 ['✘ (A) correspond(일치하다)는 반대 (B)도 반대', '✘ (A) harmonize(조화되다) ↔ conflict', '✔ diverge = differ, conflict · nonverbal', '✘ 둘 다 반대', '✘ (B) verbal'],
 "어휘 프린트: differ = diverge ↔ match, correspond · conflict ↔ harmonize · obvious = conspicuous"))
# ───── 14. 10월 31 → 삽입 ─────
I.append(M('10월 모고 31', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
 BOX("Far from being a defect in human design, then, the default is arguably its central feature, the very thing that makes a complex life affordable.") + BOX(P(
 "An eighty-year life adds up to about twenty-nine thousand days, and the bulk of what we do on them is governed by habits fixed decades ago and seldom inspected again. ( ① ) There is no reason to find this gloomy. ( ② ) Viewed another way, it is a remarkable feat of design. ( ③ ) Were you forced to choose each step, each hold on your fork, and each word on purpose, you would still be lying in bed. ( ④ ) Conscious thinking is far too sluggish and expensive to steer an entire life moment by moment, and any animal attempting it would lose out to one that did not; it is automation that releases the captain to climb on deck only for the rare problems that truly need him. ( ⑤ )")),
 list(C), 4,
 "자동화가 의식을 정말 필요한 문제에만 쓰게 해 줌 → then(그러므로) 자동 설정은 결함이 아니라 핵심 기능 = 결론 → 맨 끝",
 ['✘ 앞에 아직 근거 없음', '✘ 우울할 필요 없다 → 바로 다음이 근거(triumph)', '✘ 예시 앞', '✘ 근거 중간', '✔ 근거 다 나온 뒤 then으로 결론'],
 "어휘 프린트: majority = bulk · rarely = seldom · examine = inspect · weakness = flaw/defect"))
# ───── 15. 10월 32 → 주제 ─────
I.append(M('10월 모고 32', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "If mass culture is viewed as a force that loosens the ties binding people to their traditions, it can be said to weaken society's intermediary institutions, such as the family and the school, shrinking their role and overlapping with them. Courts, for example, are traditional institutions vital to the normal, harmonious functioning of collective life. Yet when people turn to social networks to pressure judges in certain mediated, politicized cases, the practice spreads and becomes a habitual form of culture, which is harmful. Justice must not be dispensed in the public square, which nowadays has turned into the virtual space of social networks. In a democratic state governed by law, the proper place to judge is the court, and it must judge in a way that is immune to popular pressure.")),
 ['the role of social networks in making courts more transparent', 'the danger of mass culture undermining the independence of courts', 'the importance of family and school in passing on traditions',
  'the need for judges to reflect public opinion in their rulings', 'the benefits of digital technology for democratic participation'], 1,
 "대중문화 → 중간 기관 약화 → SNS로 판결 압박 = 해로움 → 법원은 대중 압력에서 자유로워야",
 ['✘ 투명성 언급 없음', '✔ undermine = weaken · independence = immune to popular pressure', '✘ 가족·학교는 예시', '✘ 반대 — 압력에서 자유로워야', '✘ 반대'],
 "선지 바꿔 말하기: undermining the independence = pressure on judicial decisions"))
# ───── 16. 10월 36 → 어법(비틀기) ─────
I.append(M('10월 모고 36', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "One plain fact that designers have to accept in order to build better products is ① " + U('that') + " they themselves are not the users. Being so near to their own creations, they can hardly judge them impartially or predict how people will actually handle them. The most successful interfaces are the ones ② " + U('molded') + " by watching genuine users at work. How, then, can designers sharpen their products? One powerful tool is usability testing, ③ " + U('whose') + " purpose is to expose design flaws, spot hidden opportunities, and learn about users' habits and preferences by having volunteers ④ " + U('carry out') + " true-to-life tasks. It shows how well a design will function once it ⑤ " + U('will be') + " in real users' hands, and designers can refine their work in later versions based on what typical users reveal.")),
 list(C), 4,
 "once(일단 ~하면)가 이끄는 시간 부사절 → 미래라도 현재시제 → is",
 ['✔ 보어 that절(완전한 절)', '✔ the ones (which are) molded — 인터페이스가 만들어지는(수동)', '✔ 소유격 관계대명사 whose + purpose', '✔ have + O + 동사원형(사역)', '✘ will be → is'],
 "시간·조건 부사절(when, once, if, until)의 미래 = 현재시제"))
# ───── 17. 10월 34 → 순서 ─────
I.append(M('10월 모고 34', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
 BOX("Social media has transformed business, politics, and friendship, turning \"going viral\" into a household phrase. The global financial system now links every bank and countless households, leaving us exposed to human errors made on the far side of the world.") + BOX(P(
 "(A) Meanwhile, as computing power has grown cheaper, the digitization of vast amounts of information has expanded enormously, and smart systems that communicate on their own have engendered an endless variety of potential breakdowns.",
 "(B) As Columbia University professor Rita McGrath points out, years ago most institutions stood apart from one another and were therefore shielded from mistakes outside their walls. That is no longer true.",
 "(C) Such machine-to-machine interdependence is a breeding ground for complex failure: when things once kept separate collide, predicting what will happen next becomes far harder, as interconnection instantly spreads the impact of small failures.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 1,
 "전 세계가 연결됨 → (B) 예전엔 분리·보호, 이제는 아님 → (A) 디지털화·스마트 시스템이 고장 가능성 키움 → (C) 이런 상호 의존 = 복잡한 실패의 온상",
 ['✘ (A)의 Meanwhile는 (B) 뒤', '✔ (B) – (A) – (C)', '✘ (C)의 Such interdependence는 (A)의 설명 뒤', '✘ (C)가 먼저 올 수 없음', '✘ (C) 먼저 ✘'],
 "어휘 프린트: generate = engender · conflict = collide"))
# ───── 18. 10월 37 → 문맥상 낱말 ─────
I.append(M('10월 모고 37', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "Reappraisal — changing the way we think about emotional situations — may be an especially effective way to regulate emotions because it transforms them at their ① " + U('root') + ". Consider someone going through a divorce. Although it is usually a ② " + U('painful') + " event, it can be interpreted in different ways. One person might view it as an overwhelming loss that will scar the family forever; another might see it as hurtful yet capable of leading to positive outcomes, such as healthier relationships, in the long run. These different interpretations ③ " + U('engender') + " different emotions. The first may bring intense sadness and anger, whereas the second may bring sadness and anger at ④ " + U('fiercer') + " levels, along with hope, strength, or gratitude. Repeated over time, such short-term effects of reappraisal may ⑤ " + U('accumulate') + " and shape our psychological health, making reappraisal a key to resilience.")),
 list(C), 3,
 "두 번째 해석은 슬픔·분노를 '더 낮은(milder)' 수준으로 가져옴 → fiercer(더 격렬한) ✘",
 ['✔ 근원에서(at their root)', '✔ adverse = painful', '✔ generate = engender', '✘ fiercer → milder (원문 at lower levels)', '✔ 쌓이다'],
 "어휘 프린트: intense ↔ mild, moderate · generate = engender"))
# ───── 19. 10월 39 → 제목 ─────
I.append(M('10월 모고 39', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "Like all historians, social historians draw on a wide range of primary sources. Social history tends to focus on ordinary people rather than elites, yet in most places and periods non-elites had little access to education and so left few written records. Even when they did, those materials seldom made it into archives where they could be preserved and consulted. Because of such biases in the historical record, social historians must be highly inventive. Like other historians, they examine texts produced by officials, employers, and other elites, but instead of accepting them at face value, they read them \"against the grain.\" A social historian studying legal documents, for example, will look not only at the \"facts\" supplied by slaveowners but also at the silences, gaps, rumors, and other details that hint at the attitudes and actions of the enslaved.")),
 ['Reading Between the Lines: Recovering the Voices of the Ordinary', 'Why Archives Should Store Only Official Documents', 'How Elites Shaped the Education of Ordinary People',
  'The Decline of Social History in Modern Scholarship', 'Primary Sources: Always Reliable Evidence of the Past'], 0,
 "평범한 사람들은 기록이 적음 → 엘리트 문서를 결을 거슬러 읽어 침묵·틈에서 그들의 모습을 찾음",
 ['✔ read between the lines = read against the grain · voices of the ordinary', '✘ 언급 없음', '✘ 교육 접근이 부족했다는 배경일 뿐', '✘ 언급 없음', '✘ 편향(biases)이 있다고 함'],
 "어휘 프린트: innovative = inventive · examine = scrutinize"))
# ───── [20, 논술형 1] 4과 ❼ ─────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "Think back to Liz and her broken laptop. Suppose she belonged to a society in which fixing faulty gadgets and appliances was an everyday routine. ______________________________ or throwing the machine out and replacing it. She could simply buy the necessary components on the internet and install them by herself, or carry the laptop to a nearby Repair Café for tips on restoring it. The job would hardly be a struggle, since she would probably have chosen a model with a high repairability rating in the first place. Such an eco-friendly society is within everyone's reach if we strive for it together, and, above all, it would produce much less e-waste, leaving the planet cleaner and healthier for all.")))
I.append(M('4과 ❼', '위 글의 내용과 일치하지 <u>않는</u> 것은?', '',
 ['In the imagined world, fixing broken devices would be an ordinary part of life.', 'Liz could buy the parts she needs online and fix the laptop by herself.',
  'Liz would have to rely only on official service centers to repair her laptop.', 'A laptop with a high repairability score would make repairs less difficult.',
  'The writer believes such a world would greatly reduce the amount of e-waste.'], 2,
 "온라인으로 부품을 사서 직접 고치거나 리페어 카페에 갈 수 있음 → 공식 서비스 센터에만 의존 ✘",
 ['✔ an everyday routine', '✔ buy the components on the internet and install them by herself', '✘ 직접 수리·리페어 카페 등 선택지가 많아짐', '✔ high repairability rating', '✔ much less e-waste'],
 "선지 바꿔 말하기: by herself = on her own · reduce e-waste = generate far less e-waste"))
I.append(W('4과 ❼', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[만약 그렇다면, 그녀의 선택지는 값비싼 수리비를 내는 것에 국한되지 않을 것이다]'),
 '조건1. 위 우리말을 참고하여 정확하게 영작할 것.<br>조건2. [보기]의 단어를 모두 이용하되, 본문의 limit 대신 어휘 프린트의 유의어 confine을, expensive 대신 costly를 쓸 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법 과거를 쓰고, If를 생략한 문장으로 쓸 것. (Were로 시작)<br>[보기] that / case / option / confine / pay / costly / repair',
 [('', 5, ["Were that the case, her options wouldn't be confined to paying for costly repairs", 'Were that the case, her options would not be confined to paying for costly repairs'], [], True)],
 "Were that the case, her options wouldn't be confined to paying for costly repairs",
 "핵심 ▶ 본문: If that were the case, her options wouldn't be limited to paying for expensive repairs\n· If 생략 도치: If that were the case → Were that the case\n· limit = confine(어휘 프린트) → be confined to + 동명사 paying\n· option·repair 복수 → options, repairs\n포인트 ▶ 본문을 그대로 쓰면(limited·expensive) 틀려요 — 조건의 유의어로 바꾸기"))
# ───── 논술형 2. 10월 41 → 어법 4문장 고쳐 쓰기 ─────
I.append(W('10월 모고 41~42', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Left unattended, boredom can breed painful feelings like gloom, hopelessness, and annoyance. (A) " + U('If we think that fun is the only road to happiness, we come to rely on entertainment, and dark thoughts and feelings are arisen.') + " What matters is treating empty hours not as waste but as an ideal chance to grow and reflect. (B) " + U('Boredom vanishes whenever danger is near, for it is a pastime what we can enjoy only when we feel secure.') + " (C) " + U('It is a kind of luxury that tends to appear when life is calm and still, provided a moment to notice and understand our surroundings.') + " (D) " + U('Rarely we can enjoy such a luxury in perilous situations, so idle moments should be used for deep self-reflection.'))),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['If we think that fun is the only road to happiness, we come to rely on entertainment, and dark thoughts and feelings arise.'], [], True),
  ('(B)', 1, ['Boredom vanishes whenever danger is near, for it is a pastime that we can enjoy only when we feel secure.', 'Boredom vanishes whenever danger is near, for it is a pastime which we can enjoy only when we feel secure.'], [], True),
  ('(C)', 1, ['It is a kind of luxury that tends to appear when life is calm and still, providing a moment to notice and understand our surroundings.'], [], True),
  ('(D)', 1, ['Rarely can we enjoy such a luxury in perilous situations, so idle moments should be used for deep self-reflection.'], [], True)],
 '(A) are arisen → arise (B) what → that(which) (C) provided → providing (D) Rarely we can → Rarely can we',
 "핵심 ▶ (A) arise는 자동사 → 수동태 불가 → arise\n(B) 선행사 a pastime이 있음 → what ✘ → that/which\n(C) 지루함이 기회를 '제공하는' 능동 분사구문 → providing\n(D) 부정어 Rarely가 문두 → 조동사 + 주어 도치 → Rarely can we\n포인트 ▶ 모고 지문에 자동사 수동·what/that·분사·부정어 도치를 비틀어 넣음"))
# ───── 논술형 3. 10월 35 → 첫 글자 요약어 ─────
I.append(W('10월 모고 35', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Scientific advances and new technologies in medicine have brought enormous progress in treating and preventing infectious diseases. Alexander Fleming's discovery of penicillin in 1928, which later earned him the Nobel Prize, was among the greatest breakthroughs in the fight against such diseases. Around 1796, Edward Jenner found that people became immune to the lethal smallpox virus after being exposed to cowpox, which is innocuous to humans. Vaccines developed in laboratories have greatly lightened the burden of bacterial and viral diseases and have even led to the eradication of the smallpox virus. For other infectious diseases, such as cholera and malaria, control and hygiene measures have reduced their burden, while for others, treatments have turned once-deadly viral diseases into chronic but manageable conditions.")) +
 BOX("Medical science has (A) " + first('reduced') + " the threat of infectious diseases through (B) " + first('vaccines') + ", hygiene measures, and treatments, even achieving the complete (C) " + first('eradication') + " of one virus and turning some (D) " + first('lethal') + " diseases into (E) " + first('manageable') + " ones."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['reduced'], [], False), ('(B)', 1, ['vaccines'], [], False), ('(C)', 1, ['eradication'], [], False), ('(D)', 1, ['lethal'], [], False), ('(E)', 1, ['manageable'], [], False)],
 '(A) reduced (B) vaccines (C) eradication (D) lethal (E) manageable',
 "핵심 ▶ (A) have reduced their burden (B) vaccines developed in laboratories (복수) (C) eradication 박멸(명사) (D) once-deadly = lethal(어휘 프린트 toxic = lethal) (E) chronic but manageable\n포인트 ▶ 글자 수·품사·단복수까지"))
# ───── 논술형 4. 10월 40 → 요약 빈칸(본문 단어 변형) ─────
I.append(W('10월 모고 40', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Dolphins' brains have evolved specialized regions devoted to echolocation, enabling them to process acoustic information faster and with less energy. A key adaptation lies in the auditory pathway: signals from the ears travel rapidly to the auditory cortex, the brain region in charge of sound. Unlike many other mammals, however, dolphins have a highly specialized auditory cortex with separate areas for different aspects of echolocation signals. Some may analyze the timing of echoes, while others concentrate on their frequency or intensity. Such specialization lets the brain handle echo information in parallel rather than one piece after another. Think of a factory assembly line on which different workers take charge of different tasks. By dividing the work among specialized areas, the brain processes information far more quickly and efficiently, which lightens the cognitive load of echolocation and allows dolphins to react swiftly to changes around them.")) +
 BOX("Because separate areas of a dolphin's auditory cortex are (A) ________ in different features of echoes, the brain can process them in (B) ________ rather than sequentially; this (C) ________ of labor (D) ________ the cognitive load, enabling dolphins to respond (E) ________ to their environment."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것(품사·시제·단복수 변형 포함). (※칸당 한 단어)',
 [('(A)', 1, ['specialized'], [], False), ('(B)', 1, ['parallel'], [], False), ('(C)', 1, ['division'], [], False), ('(D)', 1, ['lightens', 'reduces'], [], False), ('(E)', 1, ['swiftly', 'quickly', 'rapidly'], [], False)],
 '(A) specialized (B) parallel (C) division (D) lightens (E) swiftly',
 "핵심 ▶ (A) specialized in ~(~에 특화된) (B) in parallel(동시에, 병렬로) ↔ sequentially (C) dividing → 명사 division (division of labor 분업) (D) lightens(3인칭 단수 · 본문 lightens / reduces) (E) react swiftly → respond swiftly\n포인트 ▶ dividing → division · react → respond는 요약문이 바꿔 줌"))
# ───── 논술형 5. 3과 ❼ → 배열 영작(어휘 변형) ─────
I.append(W('3과 ❼', '다음 글을 읽고, 밑줄 친 우리말에 맞게 아래 조건에 따라 영작하시오.', BOX(P(
 "No voting system is impeccable or plainly superior to the others, and whichever we adopt will come with advantages and drawbacks. Some people believe it is best to keep the process simple by not ranking our choices at all, while others keep devising and testing new methods, arguing that more intricate systems yield more precise results. <u>이 모든 노력은 의사 결정을 복잡하고 낭비적으로 만들기 위해서가 아니라, 우리가 사회로서 더 나은 결정을 내리도록 돕기 위해 고안된 것이다.</u>")),
 '조건1. 아래 [보기]에 주어진 단어를 모두 한 번씩만 사용할 것.<br>조건2. 문맥과 어법에 맞게 [보기]의 단어 중 4개의 형태를 반드시 변형할 것.<br>조건3. 단어 3개(be동사 1개, to 2개)를 추가할 것.<br>[보기] all of these efforts / design / not / make / decision-making / complicated and wasteful / but / help / we / make / good / decision / as a society',
 [('', 6, ['All of these efforts are designed not to make decision-making complicated and wasteful, but to help us make better decisions as a society', 'All of these efforts are designed not to make decision-making complicated and wasteful but to help us make better decisions as a society'], [], True)],
 'All of these efforts are designed not to make decision-making complicated and wasteful, but to help us make better decisions as a society',
 "핵심 ▶ 본문: All of these efforts are designed not to make decision-making difficult and inefficient, but to help us make better decisions as a society.\n· 어휘 변형: difficult → complicated(complex = complicated) · inefficient = wasteful(efficient ↔ wasteful)\n· 변형 4개: design → designed · we → us · good → better · decision → decisions / 추가: are, to, to\n· not A but B(to부정사끼리 병렬) · make + O + 형용사 · help + O + 원형\n포인트 ▶ [기출 논술 5형] not A but B 배열"))
check(I, KEY)
