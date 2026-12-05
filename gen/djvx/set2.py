# 대진고2 실전 기출 어휘변형 모의고사 2회
from xcommon import *
KEY = '②④①⑤③①④②⑤③④⑤①②⑤③②④①③'
I = []
STD = ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)']
# ───── [1~3] 3과 ❷❸ ─────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "The members of the Greenville High School student council had to choose a way to raise funds for children in need. Their three choices were an art show, a bake sale, and a charity concert, but opinions ① " + U('clashed') + ". They therefore decided to settle the matter by vote. When they turned to Ms. Akers, the council's advisor, for guidance, she urged them not to rely on the usual voting method but to try something new. After some research, the members agreed to experiment with three voting systems: the first-past-the-post (FPTP) method, the alternative vote (AV) method, and the Condorcet method. The whole council was eager to see whether the different methods would ② " + U('conceal') + " different outcomes.",
 "On voting day, each candidate event was assigned a letter: A ③ " + U('stood for') + " the art show, B ④ " + U('signified') + " the bake sale, and C represented the charity concert. Every one of the 20 members received a voting slip and was asked to list the options ⑤ " + U('in order of preference') + ". For instance, a member who ranked the charity concert first, the bake sale second, and the art show last would write CBA. Once everyone had voted, the slips were counted.")))
I.append(M('3과 ❷❸', '위 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '', list(C), 1,
 "방식마다 결과가 '다르게 나올지' 궁금했던 것 → yield(산출하다) = produce여야 해요. conceal(숨기다)은 문맥에 맞지 않아요.",
 ['clashed = conflicted(충돌했다) ✔', 'conceal ✘ → produce/yield', 'stood for = 나타냈다 ✔', 'signified = indicated ✔', 'in order of preference = 선호 순서대로 ✔'],
 "원문 conflicting opinions → opinions clashed · yield → produce (어휘 프린트: conflict = clash ↔ harmonize)"))
I.append(M('3과 ❷❸', '위 글의 내용과 일치하는 것은?', '',
 ['Ms. Akers advised the council to use the most familiar voting method.', 'The council members had already agreed on one event before the vote.',
  'Each council member was allowed to vote for only one of the three events.', 'A member who liked the bake sale best and the art show least would write BCA.',
  'The council planned to spend the money it raised on its own school events.'], 3,
 "B가 1순위, A가 꼴찌 → 가운데는 C → BCA",
 ['✘ 익숙한 방식이 아니라 새로운 것을 시도하라고 함', '✘ 의견이 충돌해서 투표로 정함', '✘ 세 개를 모두 순서대로 적음', '✔ B – C – A', '✘ 도움이 필요한 아이들을 위한 모금'],
 "선지 바꿔 말하기: familiar = usual · agreed ↔ clashed · ranked → liked best / least"))
I.append(M('3과 ❷❸', '위 글 다음에 이어질 내용으로 가장 적절한 것은?', '',
 ['the voting results and how the first of the three methods works', 'why the council decided to give up raising money', "Ms. Akers's personal choice among the three events",
  'how the art show was prepared by the volunteers', 'the life story of the person who created the Condorcet method'], 0,
 "투표용지를 다 셌다(the slips were counted) → 다음은 결과표와 첫 번째 방식(FPTP) 설명",
 ['✔ 실제로 이어지는 내용: 결과 → FPTP', '✘ 모금은 계속', '✘ 선생님은 조언자일 뿐', '✘ 미술 전시 준비 이야기 없음', '✘ 방식의 창시자 이야기 없음'],
 "글의 마지막 문장이 다음 내용을 예고해요"))
# ───── 4. 3과 ❺ 어휘 ─────
I.append(M('3과 ❺', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "Next, the council members analyzed the ballots using the AV method and soon recognized that the outcome would differ. Under the AV method, counting may ① " + U('potentially') + " extend over more than one round. To win in the first round, an option must secure more than half of the first-preference votes. Since the charity concert had ② " + U('garnered') + " only 40% of the total, a second round of counting was ③ " + U('necessary') + ". The art show had received the fewest first-preference votes — just five — so it was ④ " + U('eliminated') + ", and those five ballots were reassigned according to their second preferences: four went to the bake sale (ABC) and one to the charity concert (ACB). With 11 votes against 9, the bake sale emerged as the winner. Regrettably, the AV method is ⑤ " + U('flawless') + " as well, since it can let second-preference votes carry more weight than first-preference ones; in this case, the bake sale won mainly thanks to the second preferences it received.")),
 list(C), 4,
 "'2지망 표가 1지망보다 더 큰 힘을 가질 수 있다'는 약점 → AV 방식도 '완벽하지 않다'(flawed). flawless(흠 없는)는 반대예요.",
 ['potentially = possibly(잠재적으로) ✔', 'garnered = received(얻었다) ✔', 'necessary = required ✔', 'eliminated = removed(제거된) ✔', 'flawless ✘ → flawed / not perfect'],
 "Regrettably(유감스럽게도) + as well → 앞의 FPTP처럼 '약점이 있다'는 흐름"))
# ───── 5. 4과 ❹ 네모 ─────
I.append(M('4과 ❹', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "In January 2021, the French government passed a law (A) [ <b>requiring</b> / <b>exempting</b> ] every manufacturer to display a \"repairability index\" on five categories of electronic devices and electrical appliances: smartphones, laptops, washing machines, televisions, and lawn mowers. With a score from 0 to 10 and a color-coded system, the index shows consumers how easily a product can be repaired (B) [ <b>before</b> / <b>after</b> ] they buy it. It considers several factors, including the availability of repair information, how easy the product is to disassemble, and the cost of spare parts. A low score on a bright red label signals that repairs will be (C) [ <b>arduous</b> / <b>effortless</b> ], while a high score on a green label indicates that the product is easy to fix.")),
 ['exempting – before – arduous', 'requiring – after – effortless', 'requiring – before – arduous', 'exempting – after – arduous', 'requiring – before – effortless'], 2,
 "(A) 모든 제조사에 지수 표시를 '요구하는' 법 (B) 사기 '전에' 수리 용이성을 봄 (C) 낮은 점수·빨간 라벨 → 수리가 '힘든'(↔ 높은 점수는 쉬움)",
 ['✘ (A) exempt(면제하다)', '✘ (B)(C) 반대', '✔ requiring – before – arduous', '✘ (A)(B) 반대', '✘ (C) effortless — whereas 뒤 easy와 대조가 안 됨'],
 "whereas/while 대조: low – difficult(arduous) ↔ high – easy"))
# ───── 6. 4과 ❼ 요지 ─────
I.append(M('4과 ❼', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "Remember Liz, who dropped her laptop? Picture her living in a world where fixing broken devices and appliances is just an ordinary part of daily life. In such a world, she would not be stuck choosing between costly repairs and discarding her laptop for a new one. She could order the needed parts online and replace them on her own, or she could take the device to the closest Repair Café for advice on mending it. The repair would probably not be very difficult, since she would most likely have bought a laptop with a high repairability score. Indeed, this sustainable world is a future all of us can share if we strive for it together — and, more importantly, a future in which far less e-waste is produced, leaving our planet cleaner and healthier for all.")),
 ['수리가 일상이 된 세상을 함께 만들면 전자 쓰레기를 크게 줄일 수 있다.', '고장 난 노트북은 새것으로 바꾸는 것이 가장 경제적이다.', '리페어 카페는 전문 수리점보다 수리 품질이 뛰어나다.',
  '노트북을 살 때는 가격보다 성능을 먼저 따져야 한다.', '전자 기기 부품의 온라인 판매를 규제해야 한다.'], 0,
 "수리가 일상인 세상 → Liz의 선택지가 넓어짐 → 함께 노력하면 그런 미래 + 전자 쓰레기 감소",
 ['✔ strive for it together · far less e-waste', '✘ 새로 사는 것만이 답이 아님', '✘ 품질 비교 없음', '✘ 가격·성능 이야기 없음', '✘ 온라인으로 부품 주문은 좋은 예'],
 "글의 끝 Indeed ~ more importantly ~ 가 요지"))
# ───── 7. 3과 ❶ 삽입 ─────
I.append(M('3과 ❶', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX(
 "To make such decisions fairer and more efficient despite these differences, people often resort to voting, and a variety of voting methods have been devised over the years.") + BOX(P(
 "( ① ) Throughout our lives we make countless personal choices, from whom to eat lunch with to which career to seek. ( ② ) Yet there are many situations in which we have to decide as a group. ( ③ ) Group decision-making is far less straightforward than personal choice, because it involves numerous voices holding divergent opinions. ( ④ ) The following story shows how these different methods work. ( ⑤ )")),
 list(C), 3,
 "such decisions(집단 결정) · these differences(서로 다른 의견) → 의견이 갈린다는 문장 뒤 / these different methods(뒤 문장)의 '방식'을 주어진 문장이 처음 소개 → ④",
 ['✘ 가리킬 말이 없음', '✘ 아직 집단 결정이 안 나옴', '✘ these differences(의견 차이)가 아직 안 나옴', '✔', '✘ 이야기 소개 뒤는 어색'],
 "주어진 문장의 지시어(such, these)와 뒤 문장의 these methods 둘 다 맞는 곳"))
# ───── 8. 10월 21 → 함축 ─────
I.append(M('10월 모고 21', '밑줄 친 <u>a bird in the hand is worth two in the bush</u>가 다음 글에서 의미하는 바로 가장 적절한 것은?', BOX(P(
 "To understand how borrowing and lending reshape one's view of the world, think about how interest rates affect our sense of time. Suppose you lend someone money at 10 percent annual interest for five years. That rate tells us the loan carries a cost reflecting both the danger that you will never get your money back and the opportunity cost of not using that money yourself. The longer the loan lasts, the greater the risk of not being repaid, since repayment lies further into a future that is, by its very nature, unknowable — and the longer you must wait before you can spend the money yourself. For lending to be worth it for the lender, money must therefore have a price: a cost to the borrower and income to the lender. This price incorporates the value of time. In other words, " + U('a bird in the hand is worth two in the bush') + ".")),
 ['borrowing money is always riskier than lending it', 'money available now is worth more than an uncertain sum later', 'it is wiser to spend money than to save it',
  'the longer a loan lasts, the less interest it should carry', 'lenders should share their profits with borrowers'], 1,
 "미래는 알 수 없고 기다려야 함 → 지금 가진 돈이 나중의 불확실한 돈보다 가치 있다 → 그래서 이자(시간의 값)",
 ['✘ 위험은 빌려주는 쪽 이야기', '✔ 손안의 새 한 마리 = 지금 확실한 돈', '✘ 쓰기 vs 저축 비교 아님', '✘ 길수록 위험↑ → 이자↑', '✘ 이익 나누기 아님'],
 "속담 함축 = 바로 앞 문장(This price incorporates the value of time)을 쉬운 말로"))
# ───── 9. 10월 22 → 주제 ─────
I.append(M('10월 모고 22', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "For content creators, social and environmental responsibility is becoming an ever more crucial ethical issue. With global awareness of social, environmental, and sustainability problems on the rise, creators are increasingly urged to think about the broader effects of what they produce, for example by dealing with climate change, social justice, and ethical consumerism. Since creators have a platform that can sway the views and actions of their followers, they are obliged to use it to bring about positive change. Endorsing environmentally friendly products or championing causes related to equality, for instance, can heighten awareness and generate real social impact. Ethical creators, then, care not only about marketing their goods or services but also about the values they stand for, making certain that their content reflects their social and environmental beliefs.")),
 ['how content creators can earn more by promoting products', 'the dangers of discussing politics on social media', 'why audiences ignore social issues in online content',
  'techniques for producing viral videos', 'the growing ethical duty of content creators toward society and the environment'], 4,
 "콘텐츠 제작자의 사회·환경적 책임이 점점 중요 → 영향력을 좋은 변화에 써야",
 ['✘ 돈 버는 법 아님', '✘ 정치 위험 이야기 없음', '✘ 관심은 커지는 중', '✘ 영상 기법 없음', '✔ growing ethical duty = ever more crucial ethical issue'],
 "원문 have a responsibility → are obliged to · influence → sway"))
# ───── 10. 10월 23 → 요약 ─────
I.append(M('10월 모고 23', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "An octopus has roughly half a billion neurons, according to research in cephalopod neurobiology, and what sets this nervous system apart is the distribution of those cells. Over half of them reside in the arms rather than being packed into the central brain. Each arm contains its own neural networks, which can direct intricate movements and respond to sensations locally, so many behaviors need no detailed orders from the brain. The arms thus act as remarkably capable extensions of the nervous system, interacting with the environment firsthand. The suckers along each arm not only grip firmly but also pick up chemical signals from whatever they contact, enabling the octopus to gather chemical information by touch — essentially, to taste what it touches.")) +
 BOX("→ With much of its nervous system (A) ________ in its arms, an octopus's arms can act with considerable (B) ________ and even sense chemicals through touch."),
 ['absent – autonomy', 'located – dependence', 'located – autonomy', 'absent – hesitation', 'suppressed – dependence'], 2,
 "뉴런 절반 이상이 팔에 '있음' → 뇌의 지시 없이 팔이 스스로 → '자율성'",
 ['✘ (A) absent(없는) 반대', '✘ (B) dependence(의존) 반대', '✔ located = reside · autonomy = 지시 없이 스스로', '✘ 둘 다 아님', '✘ 둘 다 아님'],
 "need no detailed orders from the brain → act with autonomy"))
# ───── 11. 10월 24 → 어휘 ─────
I.append(M('10월 모고 24', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "Consistent as he may be, some of Aristotle's ideas strike us today as ① " + U('odd') + ". He justified slavery with ease, and philosophers of his age enjoyed great privilege and influence. Because they practiced contemplation aimed at the highest human good, philosophers were regarded as ② " + U('deserving') + " of life's finest things — a claim that seems curiously ③ " + U('self-serving') + ". It helps to remember that every great thinker belongs to her own time and speaks to a specific audience, and Aristotle is no exception. Human flourishing as he understood it would hardly be as ④ " + U('exclusive') + " as we would want it to be today. His notions of right and good are best seen as an indicator of how the privileged elite of ancient Greece understood those ideas. Thus, for all its strengths, his view is also profoundly ⑤ " + U('flawed') + ".")),
 list(C), 3,
 "노예제를 정당화한 시대의 관점 → 오늘날 우리가 바라는 만큼 '포용적이지'(inclusive) 않다. exclusive(배타적인)를 바라지는 않아요.",
 ['odd = strange ✔', 'deserving = worthy ✔', 'self-serving(자기 잇속만 차리는) ✔', 'exclusive ✘ → inclusive의 반의어', 'flawed = 결함 있는 ✔'],
 "would hardly be as ~ as we would want → 우리가 원하는 '좋은 가치'(inclusive)가 들어가야"))
# ───── 12. 10월 29 → 빈칸 ─────
I.append(M('10월 모고 29', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Think of survival as a race with a hurdle to be jumped every single year. Long ago, the first hurdles were set very high, and many people fell before they could clear even a few. In demographic terms, humans lived near a state of nature, and nature is ____________________: of the countless seeds a fig produces, hardly any become a fig tree, and almost a quarter of baboons born in the wild die within their first year, a rate typical of primates. Infant mortality among humans in pre-modern farming societies was similar to, and sometimes higher than, that of apes, and our hunter-gatherer ancestors were scarcely better off — a quarter died before their first birthday, and another quarter before they could reproduce, almost everywhere until the 1800s. Otherwise, the vast recent rise in human numbers would have happened far earlier.")),
 ['remarkably protective of the young', 'generous in providing food for all', 'slow to change over the centuries', 'kind to those who adapt quickly', 'enormously wasteful of life'], 4,
 "무화과 씨 대부분이 나무가 못 됨 · 개코원숭이 1/4이 첫해에 죽음 → 자연은 생명을 '엄청나게 낭비한다'",
 ['✘ 정반대', '✘ 먹이 이야기 없음', '✘ 변화 속도 아님', '✘ 적응 이야기 없음', '✔ 원문 extremely wasteful of life'],
 "콜론(:) 뒤 예시들(씨앗·개코원숭이·영아 사망)이 빈칸의 뜻을 보여 줘요"))
# ───── 13. 10월 31 → 요지 ─────
I.append(M('10월 모고 31', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "Living eighty years means living roughly 29,000 days, and most of the behavior crammed into them is governed by settings fixed decades before and seldom reviewed afterward. Yet this thought need not be discouraging; in one sense, it represents a feat of engineering. Were you forced to consciously plan every step, every fork-grip, and every word, you would never leave your bed. Deliberate thinking is much too sluggish and costly to run a whole life moment by moment, and any organism that tried would be outdone by one that did not. Automation is what frees the captain to come on deck only for the few issues that really demand his attention. Far from being a defect in human design, the default may well be its central feature — what makes a complex life manageable in the first place.")),
 ['자동화된 습관은 복잡한 삶을 감당할 수 있게 해 주는 핵심 장치다.', '오래된 습관은 의식적인 노력으로 하나씩 고쳐야 한다.', '중요한 결정일수록 직관보다 신중한 분석이 필요하다.',
  '인간의 의식은 모든 행동을 실시간으로 통제할 수 있다.', '기술의 자동화는 인간의 판단력을 약하게 만든다.'], 0,
 "기본값(자동화)은 결함이 아니라 핵심 기능 → 복잡한 삶을 감당하게 해 줌",
 ['✔ central feature · manageable', '✘ 고치라는 말 없음', '✘ 결정 방법 비교 아님', '✘ 의식은 너무 느리고 비쌈', '✘ 기계 자동화 이야기 아님'],
 "Far from being A, B — B가 필자의 주장"))
# ───── 14. 10월 32 → 제목 ─────
I.append(M('10월 모고 32', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "If mass culture is seen as something that loosens the cultural bonds tying people to their traditions, it also weakens society's intermediary institutions, such as the family or the school, reducing their role and encroaching on them. Courts, for instance, are traditional social institutions essential to the normal and harmonious functioning of collective life. Yet when people use social networks to pressure judicial decisions in certain mediated and politicized cases, the practice spreads and turns into a habitual part of culture — a harmful development. Justice must not be administered in the public square, which today has been transformed into a virtual space: social networks. In a democratic state governed by law, the proper place for judgment and justice is the court, and justice must be delivered in a manner immune to popular pressure.")),
 ['Social Networks: A New and Fairer Courtroom', 'Keep Justice in the Courts, Not on Social Media', 'How Mass Culture Strengthens Family Ties',
  'Why Judges Should Follow Public Opinion', 'The Rise of Virtual Schools in Democratic States'], 1,
 "소셜 미디어로 재판에 압력을 넣는 문화는 해롭다 → 정의는 법정에서, 여론 압력과 상관없이",
 ['✘ 필자는 반대', '✔', '✘ 대중문화는 가족 같은 기관을 약화', '✘ 여론에 흔들리면 안 됨(immune)', '✘ 학교는 예시일 뿐'],
 "must not ~ / the proper place is ~ = 필자의 주장"))
# ───── 15. 10월 33 → 빈칸 ─────
I.append(M('10월 모고 33', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Human development is now widely viewed as an ongoing, flexible, and evolving process, not a rigid sequence of stages. At the heart of this perspective is plasticity — the human capacity to change, adapt, and reorganize cognitive, emotional, and behavioral patterns in response to experience, environmental demands, and biological change. Plasticity emphasizes that individuals are not passive receivers of development but active agents capable of growing throughout life. Earlier views held that development happened mostly in childhood, with adulthood regarded as stable and old age as a time of decline. The idea of plasticity challenges this inflexible view by insisting that ____________________. Although the extent of change may vary from stage to stage, every period of life offers room for adaptation and transformation.")),
 ['development is largely completed by the end of childhood', 'old age is mainly a phase of decline', 'adults are too stable to learn new patterns',
  'biological factors alone determine how people develop', 'growth and change continue from birth to old age'], 4,
 "예전 관점(어린 시절에만 발달)에 도전 → 발달은 평생 계속된다",
 ['✘ 예전 관점', '✘ 예전 관점', '✘ 예전 관점(성인 = 안정)', '✘ 생물학만이 아님(경험·환경도)', '✔ 원문 development continues across the entire lifespan'],
 "challenges this view by ~ → 빈칸은 '예전 관점의 반대'"))
# ───── 16. 10월 35 → 순서 ─────
I.append(M('10월 모고 35', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
 BOX("Advances in science and medical technology have brought remarkable progress in treating and preventing infectious diseases.") + BOX(P(
 "(A) Vaccines produced in laboratories have since greatly eased the burden of bacterial and viral diseases, even wiping out poxvirus. For other diseases such as cholera and malaria, control and hygiene measures have reduced their impact.",
 "(B) One of the greatest breakthroughs in this battle was Alexander Fleming's discovery of penicillin in 1928, which later earned him the Nobel Prize.",
 "(C) Even earlier, around 1796, Edward Jenner had found that exposure to cowpox, a virus harmless to humans, protected people from deadly smallpox.")),
 STD, 2,
 "의학의 발전 → (B) 이 싸움(this battle)의 큰 돌파구 페니실린(1928) → (C) 그보다 더 앞서(Even earlier) 제너(1796) → (A) 그 이후(since) 실험실 백신",
 ['✘', '✘ (A)의 since는 제너 발견 뒤', '✔ (B) – (C) – (A)', '✘ (C)의 Even earlier는 앞에 기준 연도가 필요', '✘'],
 "Even earlier · since · this battle 같은 시간·지시 표현이 순서의 열쇠"))
# ───── 17. 10월 36 → 어법 모두 ─────
I.append(M('10월 모고 36', '다음 글의 밑줄 친 ⓐ~ⓔ 중, 어법상 <u>틀린</u> 것을 모두 고른 것은?', BOX(P(
 "A simple truth designers must accept to create more effective products is ⓐ " + U('that') + " we are not the user. We are much too close to what we build ⓑ " + U('seeing') + " it objectively and understand how users will interact with it. The best interfaces are those ⓒ " + U('that have been shaped') + " by observations of real users. An incredibly effective method is usability testing, which aims to uncover design problems, discover existing opportunities, and learn about users' behaviors and preferences by asking participants ⓓ " + U('engage') + " in realistic activities. Designers can use this technique to improve their work through subsequent revisions ⓔ " + U('based') + " on findings from representative users.")),
 ['ⓐ, ⓒ', 'ⓑ, ⓓ', 'ⓑ, ⓔ', 'ⓒ, ⓓ', 'ⓑ, ⓓ, ⓔ'], 1,
 "ⓑ too ~ to-V(너무 ~해서 …할 수 없다) → to see ⓓ ask + O + to-V → to engage",
 ['ⓐ 보어 명사절 that ✔, ⓒ 수동 현재완료 ✔', '✔ ⓑ·ⓓ 틀림', 'ⓔ based on ✔', 'ⓒ ✔', 'ⓔ ✔'],
 "too ~ to-V · ask/allow/encourage + O + to-V"))
# ───── 18. 10월 37 → 삽입 ─────
I.append(M('10월 모고 37', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX(
 "The second interpretation might also produce sadness and anger, though perhaps less intensely.") + BOX(P(
 "Reappraisal — changing the way one thinks about emotional situations — may offer a particularly effective path to regulating emotions, since it transforms them at their source. ( ① ) Take someone going through a divorce, an often adverse event that can nonetheless be construed in different ways. ( ② ) One might view it as an overwhelming loss that will mark the family for life, or one might see it as painful but possibly leading to positive results in the long run, such as better relationships. ( ③ ) These different construals may lead to different emotions, and the first may bring intense sadness and anger. ( ④ ) More importantly, the second view might also give rise to positive feelings like hope, strength, or thankfulness. ( ⑤ ) Repeated over time, such short-term emotional effects of reappraisal may accumulate and shape psychological health, making reappraisal a key to resilience.")),
 list(C), 3,
 "첫째 해석(강한 슬픔·분노) 다음에 둘째 해석(덜 강한 슬픔·분노) → 뒤 문장(More importantly, the second view ~)이 둘째 해석의 긍정 감정 — also(…도)가 앞의 슬픔·분노를 받음",
 ['✘', '✘', '✘ 아직 첫째 해석의 감정이 안 나옴', '✔ the first ~ / The second ~ / More importantly, the second view ~', '✘'],
 "also·less intensely는 앞의 비교 대상(the first ~ intense)이 필요"))
# ───── 19. 10월 40 → 네모 ─────
I.append(M('10월 모고 40', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Dolphins' brains have evolved specialized areas devoted to echolocation, which allow them to process acoustic information more (A) [ <b>rapidly</b> / <b>slowly</b> ] and with less energy. Unlike many other mammals, dolphins possess a highly specialized auditory cortex, with distinct regions dedicated to different aspects of echolocation signals: some may analyze the timing of echoes, while others focus on their frequency or intensity. This specialization lets the dolphin's brain handle echo information (B) [ <b>simultaneously</b> / <b>sequentially</b> ] rather than one step at a time, much like a factory assembly line on which different workers carry out different tasks. By dividing the work among specialized areas, the brain processes information far more efficiently, which (C) [ <b>lightens</b> / <b>increases</b> ] the cognitive load of echolocation and allows dolphins to respond swiftly to changes in their surroundings.")),
 ['rapidly – simultaneously – lightens', 'slowly – simultaneously – increases', 'rapidly – sequentially – lightens', 'slowly – sequentially – lightens', 'rapidly – simultaneously – increases'], 0,
 "(A) 더 '빠르게', 적은 에너지로 (B) 한 단계씩이 아니라 '동시에' (C) 효율적 → 인지 부담을 '덜어 줌'",
 ['✔', '✘ (A)(C) 반대', '✘ (B) sequentially = one step at a time', '✘ (A)(B) 반대', '✘ (C) 부담이 늘면 빨리 반응 못 함'],
 "rather than one step at a time = not sequentially → simultaneously"))
# ───── [20, 논술형 1] 4과 ❸ ─────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "The right-to-repair movement aims to address these problems by advocating legislation stating that whoever owns a product has the right to repair it personally or to take it to a technician of their choosing. To protect consumers, the movement makes four demands. First, companies must make information about their products available to all. Second, third parties, individuals included, should be able to acquire the parts and tools needed for repairs. Third, the practice of stopping consumers from installing custom software on their own devices should be banned by law. Finally, manufacturers must design devices so that repairs are as easy as possible.",
 "Advocates of the movement maintain that ______________________________. Thanks to their efforts, more than 40 U.S. states have begun to work on right-to-repair laws, and the movement is gaining influence in Europe as well, with a growing number of countries joining the cause.")))
I.append(M('4과 ❸', '위 글의 내용과 일치하지 <u>않는</u> 것은?', '',
 ['The movement seeks laws allowing owners to choose who repairs their products.', 'The movement demands that repair information be made available to everyone.',
  'The movement wants only manufacturers to be able to obtain repair parts.', 'The movement calls for a legal ban on blocking the installation of custom software.',
  'Support for right-to-repair laws is spreading beyond the United States.'], 2,
 "부품과 도구는 개인을 포함한 '제3자'도 구할 수 있어야 한다는 것이 요구 사항",
 ['✔ a technician of their choosing', '✔ available to all', '✘ only manufacturers ↔ third parties', '✔ banned by law', '✔ Europe as well'],
 "only가 들어간 선지는 본문과 꼭 대조"))
I.append(W('4과 ❸', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[만약 이 모든 목표가 달성된다면, 훨씬 더 적은 전자 쓰레기가 만들어질 것이다]'),
 '조건1. 위 우리말을 참고하여 정확하게 영작할 것.<br>조건2. [보기]의 단어를 모두 이용할 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법을 사용하고, If를 생략한 문장으로 쓸 것. (were ~ to 사용)<br>[보기] all / these / goal / accomplish / far / less / e-waste / generate',
 [('', 5, ['were all these goals to be accomplished, far less e-waste would be generated', 'were all of these goals to be accomplished, far less e-waste would be generated'], [], True)],
 'were all these goals to be accomplished, far less e-waste would be generated',
 "핵심 ▶ 본문: if all these goals are accomplished, far less e-waste will be generated\n· 가정법 미래 If + 주어 + were to + 동사원형 → If 생략: were + 주어 + to + 동사원형\n· 목표가 '달성되는' 수동 → were all these goals to be accomplished\n· 주절: would + be + p.p.(전자 쓰레기가 '만들어지는') → far less e-waste would be generated\n포인트 ▶ far less + 셀 수 없는 명사(e-waste)"))
# ───── 논술형 2. 10월 41~42 → 어법 4문장 고쳐 쓰기 ─────
I.append(W('10월 모고 41~42', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Boredom, if not properly handled, can trigger harmful emotions such as depression, despair, and irritation. (A) " + U('When we believe that the only path to happiness is searching for fun activities, we become dependent on them, and negative thoughts and feelings arises.') + " The saying \"Idle time is the devil's workshop\" suggests that people with too much free time may fill it with troubling thoughts and behavior. (B) " + U('The answer is to see such time not as idle or wasted but as an ideal opportunity for self-improvement and positive reflection, which we should make the most.') + " Boredom cannot exist in the face of danger; it is a luxury found only in safe zones. (C) " + U('Boredom can be perceived as a luxury that typically appear in safe and inactive situations, giving us a chance to appreciate our surroundings.') + " (D) " + U('Rather than viewing boredom as unproductive, we should regard it as an opportunity for personal development and constructive contemplate.'))),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['When we believe that the only path to happiness is searching for fun activities, we become dependent on them, and negative thoughts and feelings arise.'], [], True),
  ('(B)', 1, ['The answer is to see such time not as idle or wasted but as an ideal opportunity for self-improvement and positive reflection, which we should make the most of.'], [], True),
  ('(C)', 1, ['Boredom can be perceived as a luxury that typically appears in safe and inactive situations, giving us a chance to appreciate our surroundings.'], [], True),
  ('(D)', 1, ['Rather than viewing boredom as unproductive, we should regard it as an opportunity for personal development and constructive contemplation.'], [], True)],
 '(A) arises → arise (B) make the most → make the most of (C) appear → appears (D) contemplate → contemplation',
 "핵심 ▶ (A) 주어 negative thoughts and feelings(복수) → arise\n(B) make the most of + 목적어 → 관계대명사 which가 목적어이므로 of가 남아야 함\n(C) 선행사 a luxury(단수) → appears\n(D) and로 personal development와 나란히 → 명사 contemplation\n포인트 ▶ 관계사절 끝에 남는 전치사 · 병렬은 같은 품사"))
# ───── 논술형 3. 10월 30 → 첫 글자 요약어 ─────
I.append(W('10월 모고 30', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Research by Eva McMahan, a professor of speech communication, confirmed that nonverbal signals dominate. This was especially evident when adults encountered conflicting messages, in which the content of verbal and nonverbal messages differed. Thus, trying to manipulate someone with words is likely to fail when the accompanying body language does not match what is said, because people trust nonverbal messages more than verbal ones. If someone claims to enjoy your company while looking away and forcing a smile, you will probably be less inclined to believe them. Similarly, a colleague who tells you with a grumpy face that they were happy to cover your work while you were sick is unlikely to convince you.")) +
 BOX("When verbal and nonverbal messages (A) " + first('conflict') + ", people tend to (B) " + first('trust') + " the nonverbal ones, so words that are not (C) " + first('accompanied') + " by matching body language rarely (D) " + first('convince') + " the listener, which shows the (E) " + first('dominance') + " of nonverbal signals."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['conflict', 'contrast'], [], False), ('(B)', 1, ['trust'], [], False), ('(C)', 1, ['accompanied'], [], False), ('(D)', 1, ['convince'], [], False), ('(E)', 1, ['dominance'], [], False)],
 '(A) conflict (contrast도 정답) (B) trust (C) accompanied (D) convince (E) dominance',
 "핵심 ▶ (A) conflicting messages → 동사 conflict (주어 messages 복수) (B) people trust nonverbal messages more (C) accompanying body language → 수동 accompanied by (D) unlikely to convince → rarely convince (E) the dominance of nonverbal signals\n포인트 ▶ 품사·태 바꾸기: conflicting → conflict, accompanying → accompanied"))
# ───── 논술형 4. 10월 39 → 요약 빈칸(본문 단어 변형) ─────
I.append(W('10월 모고 39', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Social historians, like all historians, use many kinds of primary sources, yet they tend to emphasize ordinary people over elites. In most eras and places, however, non-elites had no access to education and so produced little documentation, and even what they did produce seldom reached archives where it could be preserved and made available to researchers. Because of these biases in the record, social historians must be highly creative. They analyze texts written by officials, employers, and other elites, but instead of taking such sources at face value, they read them \"against the grain.\" When examining legal documents, for example, a social historian looks not only at the \"facts\" supplied by slaveowners but also at the silences, interruptions, and rumors that offer clues about the attitudes and actions of the enslaved.")) +
 BOX("Because non-elites rarely (A) ________ written records, social historians need (B) ________ and read elite texts critically, (C) ________ the silences and rumors that (D) ________ clues about how the enslaved felt and (E) ________."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것(품사·시제·단복수 변형 포함). (※칸당 한 단어)',
 [('(A)', 1, ['produced', 'produce'], [], False), ('(B)', 1, ['creativity'], [], False), ('(C)', 1, ['examining', 'analyzing'], [], False), ('(D)', 1, ['offer'], [], False), ('(E)', 1, ['acted'], [], False)],
 '(A) produced (produce) (B) creativity (C) examining (analyzing) (D) offer (E) acted',
 "핵심 ▶ (A) produced little documentation → 과거 produced (B) creative → 명사 creativity (need + 명사) (C) 분사구문 examining (D) 선행사 the silences and rumors(복수) → offer (E) actions → felt와 나란히 과거 동사 acted\n포인트 ▶ 형용사 → 명사, 명사 → 동사로 바꾸는 변형"))
# ───── 논술형 5. 3과 ❼ → 배열 영작 ─────
I.append(W('3과 ❼', '다음 글을 읽고, 필자의 결론을 정리한 아래 문장의 빈칸을 조건에 맞게 완성하시오.', BOX(P(
 "Clearly, choosing an optimal voting method is a complex and demanding task, for no voting system is impeccable or evidently better than the others. Some prefer to keep things simple by not ranking choices at all, while others keep creating new methods in the belief that more elaborate systems produce more precise results. All of these efforts, however, share one aim: helping us make better decisions as a society.")) +
 BOX('The writer concludes that ______________________________, which in turn helps us become better decision-makers.'),
 '조건1. 아래 [보기]에 주어진 단어 및 어구들을 모두 한 번씩만 사용할 것. (단어 추가 불가)<br>조건2. 문맥과 어법에 맞게 [보기]에 주어진 단어 중 4개의 형태를 반드시 변형할 것.<br>[보기] understand / all of the possible / voting method / and / weigh / their pros and cons / allow / us / to / better / understand / decision-making',
 [('', 6, ['understanding all of the possible voting methods and weighing their pros and cons allows us to better understand decision-making'], [], True)],
 'understanding all of the possible voting methods and weighing their pros and cons allows us to better understand decision-making',
 "핵심 ▶ 본문(교과서): Ultimately, understanding all of the possible voting methods and weighing their pros and cons allows us to better understand the process of decision-making.\n· 주어 = 동명사구 두 개(understanding ~ and weighing ~)지만 '하나의 행위'로 보아 단수 allows (교과서 문장 그대로)\n· allow + O + to-V · voting method → 복수 methods\n· 변형 4개: understanding, methods, weighing, allows\n포인트 ▶ 동명사 주어 + allow + O + to-V"))
check(I, KEY)
