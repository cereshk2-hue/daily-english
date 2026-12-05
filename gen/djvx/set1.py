# 대진고2 실전 기출 어휘변형 모의고사 1회 — 지문 전부 시험지식으로 바꿔 씀(유의어·구조 변형), 선지도 바꿔 말하기
from xcommon import *
KEY = '⑤③①④②③⑤②①④②⑤③④①③⑤①②④'
I = []
# ───── [1~3] 4과 ❸ ─────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "A major reason why so many people throw away their broken devices is that fixing them is simply too troublesome. A device may be hard to take apart, for instance, or its maker may insist that it be taken to an authorized service center for repairs. Numerous firms ① " + U('forbid') + " their customers from taking damaged goods to independent repair shops. Moreover, certain products are ② " + U('deliberately') + " built so that they are hard to fix. Consumers frequently find themselves unable to obtain repair manuals or the components required to finish a repair.",
 "The right-to-repair movement seeks to tackle these issues by pushing for laws declaring that anyone who owns a product is entitled to repair it personally or to take it to a technician of their choosing. To safeguard consumer rights, the movement calls for four things. To begin with, companies must make product information ③ " + U('accessible') + " to everyone. Next, third parties, individuals included, should be able to ④ " + U('obtain') + " the parts and tools needed for repairs. In addition, blocking consumers from installing custom software on their own devices should be legally ⑤ " + U('permitted') + ". Lastly, manufacturers should design devices so that repairs are as simple as possible.",
 "Supporters of the movement argue that the amount of e-waste generated would drop dramatically if all these goals were achieved. Owing to their efforts, over 40 U.S. states have started drafting right-to-repair laws, and the movement is gaining momentum in Europe too, as an increasing number of countries join the cause.")))
I.append(M('4과 ❸', '위 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '', list(C), 4,
 "소비자 권리를 지키려는 운동이 '소프트웨어 설치를 막는 관행'을 법으로 허용하라고 할 리 없어요 → prohibited(금지되는)여야 해요.",
 ['forbid = do not allow(허락하지 않다) ✔', 'deliberately = intentionally(일부러) ✔', 'accessible = available(이용 가능한) ✔', 'obtain = acquire(얻다) ✔', 'permitted(허용되는) ✘ → prohibited의 반의어'],
 "원문 prohibit ↔ permit — 유의어 넷 사이에 반의어 하나 끼우기가 대진고 단골"))
I.append(M('4과 ❸', '위 글의 내용과 일치하지 <u>않는</u> 것끼리 짝지은 것은?',
 BOX(P("ⓐ Some manufacturers insist that their products be repaired only at authorized centers.",
       "ⓑ Certain products are made hard to fix by design rather than by accident.",
       "ⓒ The movement wants repair information to be shared only with licensed technicians.",
       "ⓓ The movement urges that people other than manufacturers be able to acquire repair parts and tools.",
       "ⓔ Supporters predict that the movement's success would substantially reduce e-waste.",
       "ⓕ Fewer than half of the U.S. states have shown interest in right-to-repair laws.")),
 ['ⓐ, ⓒ', 'ⓑ, ⓔ', 'ⓒ, ⓕ', 'ⓓ, ⓕ', 'ⓒ, ⓔ'], 2,
 "ⓒ 정보는 '모든 사람'에게 공개(accessible to everyone) — 자격 있는 기술자만 ✘ / ⓕ 40개 넘는 주(50개 중)가 법을 준비 중 — 절반 미만 ✘",
 ['ⓐ는 맞음(authorized service center)', 'ⓑ·ⓔ 모두 맞음', '✔ ⓒ·ⓕ 둘 다 틀림', 'ⓓ는 맞음(third parties, individuals included)', 'ⓔ는 맞음'],
 "선지가 통째로 바뀌어요: by design = deliberately · substantially reduce = drop dramatically · fewer than half ↔ over 40 states"))
I.append(M('4과 ❸', '위 글의 제목으로 가장 적절한 것은?', '',
 ['Reclaiming the Right to Fix What We Own', 'Why Official Service Centers Offer the Best Repairs', 'The Hidden Dangers of Installing Custom Software',
  'How Europe Invented the Right-to-Repair Movement', 'Designing Devices That Never Break Down'], 0,
 "고치기 어렵게 만드는 관행 → 내 물건을 직접(또는 원하는 곳에서) 고칠 권리를 법으로 → 수리할 권리 되찾기",
 ['✔ reclaim(되찾다) + the right to fix what we own', '✘ 공식 센터만 고집하는 게 문제', '✘ 소프트웨어 설치를 막는 게 문제', '✘ 유럽은 뒤따라 확산 중', '✘ 고장 안 나는 기기가 아니라 고치기 쉬운 기기'],
 "제목 = 문제(고치기 어려움) + 해결(수리할 권리)을 함께"))
# ───── 4. 3과 ❻ 어법 ─────
I.append(M('3과 ❻', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Lastly, the council tallied the ballots using the Condorcet method, which ① " + U('involves') + " comparing voters' preferences between every possible pair of options. Here, three pairs had to be considered: A vs. B, B vs. C, and A vs. C. The council found that A was favored over B by 11 votes to 9; that is, 11 members ranked A above B, ② " + U('whether') + " they voted ABC, ACB, or CAB. Curiously, B was favored over C by the identical margin, and A also defeated C by 11 to 9. Since the art show was preferred to ③ " + U('each of') + " the other two options, it would be declared the winner. Aside from being complicated, the Condorcet method sometimes fails ④ " + U('selecting') + " a winner, which is particularly likely in elections ⑤ " + U('that involve') + " many options, where no single option may stand out clearly from the rest.")),
 list(C), 3,
 "fail + to부정사(~하지 못하다) → selecting ✘ to select ⭕",
 ['✔ 선행사 the Condorcet method(단수) + involve -ing', '✔ whether A, B, or C(~이든) 양보', '✔ each of the + 복수명사', '✘ fail to select', '✔ 선행사 elections(복수) → involve'],
 "fail / manage / decide / refuse + to부정사 — 동명사로 바꿔 내는 게 단골 함정"))
# ───── 5. 3과 ❼ 네모 ─────
I.append(M('3과 ❼', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Rather than all the methods (A) [ <b>converging</b> / <b>diverging</b> ] on one option and simplifying the council's decision, each method produced a different winner. Following a lengthy, heated debate with Ms. Akers, the council opted for the Condorcet method because they appreciated the idea of comparing every option directly with the others. Clearly, selecting an optimal voting method is an intricate and (B) [ <b>demanding</b> / <b>effortless</b> ] undertaking. No voting system is impeccable, and whichever we adopt will come with advantages and disadvantages. Some believe it is best to keep the process (C) [ <b>simple</b> / <b>elaborate</b> ] by not ranking our choices at all, while others keep devising and testing new methods, claiming that more sophisticated systems yield more precise outcomes.")),
 ['diverging – demanding – simple', 'converging – demanding – simple', 'converging – effortless – elaborate', 'diverging – effortless – simple', 'converging – demanding – elaborate'], 1,
 "(A) 모든 방식이 한 선택지로 '모이는'(converge) 대신 결과가 제각각 (B) intricate와 나란히 '힘든' (C) 순위를 아예 안 매김 → 과정을 '단순하게'",
 ['✘ (A) diverge(갈라지다)면 Rather than과 맞지 않음', '✔ converging – demanding – simple', '✘ (B)(C) 반대', '✘ (A)(B) 반대', '✘ (C) elaborate(정교한)는 not ranking과 반대'],
 "원문 pointing toward a single option = converging on · challenging = demanding ↔ effortless (어휘 프린트)"))
# ───── 6. 3과 ❹ 요약 ─────
I.append(M('3과 ❹', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "The FPTP method is the most straightforward of the three. Voters are presented with several options, and the one with the greatest number of first-preference votes is the winner; second and third preferences carry no weight whatsoever and are simply disregarded. Widely adopted in political elections worldwide, this method allowed the council to quickly conclude that option C, the charity concert, had won with 8 first-preference votes, compared with 5 for A and 7 for B. Though simple and easy to grasp, FPTP has a considerable drawback: an option can win without majority support. That is exactly what happened here, as the charity concert was the first choice of only 8 of the 20 members — a mere 40% of all votes cast.")) +
 BOX("→ Although the FPTP method is (A) ________ to use, it can produce a winner that lacks the (B) ________ of most voters."),
 ['complicated – backing', 'convenient – opposition', 'convenient – backing', 'impractical – approval', 'complicated – disapproval'], 2,
 "간단하고 이해하기 쉬움 → 쓰기 '편리한' / 과반의 지지 없이도 이김 → 대부분의 '지지'가 없는 승자",
 ['✘ (A) complicated — straightforward와 반대', '✘ (B) opposition(반대)이 없다는 건 거꾸로', '✔ convenient = simple, easy · backing = support', '✘ (A) impractical', '✘ 둘 다 반대'],
 "support = backing (어휘 프린트) · majority support → backing of most voters"))
# ───── 7. 4과 ❶❷ 순서 ─────
I.append(M('4과 ❶❷', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
 BOX("While heading to a study group meeting, Liz accidentally dropped her laptop on the street and badly damaged it. It still powers on, but the screen is cracked and several keys no longer respond.") + BOX(P(
 "(A) So what exactly is e-waste? The term denotes discarded electronic devices and electrical appliances, which, because they contain toxic substances like lead, pose a serious threat to both health and the environment.",
 "(B) Throwing the laptop away and buying a new one may therefore seem more sensible. In fact, though, this may not be the wisest choice, for by discarding it, Liz would be adding to a grave problem: e-waste.",
 "(C) She could get it fixed, but she is reluctant to, since repairs are often costly and time-consuming. On top of that, the laptop is roughly five years old.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 4,
 "고장 → (C) 고칠 수 있지만 망설임(비싸고 오래 걸림, 5년 됨) → (B) 그래서(therefore) 새로 사는 게 나아 보이지만 e-waste 문제 → (A) 그럼 e-waste란?",
 ['✘ (A)의 e-waste는 (B)에서 처음 나와야', '✘ (B)의 therefore 근거(C)가 먼저', '✘ (C)는 (B) 앞', '✘ (A)가 (B)보다 먼저 올 수 없음', '✔ (C) – (B) – (A)'],
 "therefore·this·So what ~? 같은 연결 고리로 순서 잡기"))
# ───── 8. 10월 20 → 요지 ─────
I.append(M('10월 모고 20', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "Life brims with potential. When we, as gardeners do, offer a nurturing environment and allow children to develop at their own pace, they will explore the world of their own accord, cultivating curiosity, creativity, and self-reliance. Such children cherish life, are willing to take on challenges, and show initiative. If, however, we behave like carpenters, constantly attempting to mold children into the image we have in mind, they will progressively lose their autonomy and grow used to obeying others' directions. As they mature, these children soon become disoriented, having grown accustomed to having things arranged for them instead of choosing their own way. Our role as parents, then, should resemble that of gardeners, supplying sunlight, rain, and rich soil so that children can flourish naturally, rather than that of carpenters, who carve out a \"flawless\" product according to their own wishes. At its heart, education begins with understanding life and helping children discover their own \"map\" for navigating an intricate world.")),
 ['부모는 자녀가 따라야 할 분명한 목표와 계획을 세워 주어야 한다.', '부모는 자녀가 스스로 성장하고 길을 찾도록 환경을 마련해 주어야 한다.', '아이의 창의성은 엄격한 규칙 속에서 가장 잘 길러진다.',
  '아이는 어릴수록 어른의 지시를 따르는 법을 배워야 한다.', '교육은 사회가 원하는 인재를 길러 내는 데서 출발해야 한다.'], 1,
 "정원사(환경만 마련, 스스로 자라게) ↔ 목수(내가 원하는 모양으로 깎음) → 부모는 정원사여야",
 ['✘ 목수형 부모', '✔ supply sunlight, rain, rich soil · discover their own map', '✘ 엄격한 규칙 언급 없음', '✘ 지시 따르기는 부정적 결과', '✘ 사회가 원하는 인재 언급 없음'],
 "원문 provide a suitable environment → offer a nurturing environment · independence → self-reliance로 바뀜"))
# ───── 9. 10월 23 → 빈칸 ─────
I.append(M('10월 모고 23', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Studies of cephalopod neurobiology indicate that an octopus has around 500 million neurons. What is remarkable is not their number but their location: more than half are spread across the arms instead of being clustered in the central brain. Every arm houses networks of nerve cells that can govern complex movements and react to sensory input on the spot. Consequently, many actions ____________________. Rather, the arms serve as highly competent extensions of the nervous system that engage with the surroundings directly. The suckers lining each arm are central to this process: besides providing a firm grip, they detect chemical signals on the surfaces they touch. Marine biologists have demonstrated that this lets the animal collect chemical information through contact — in effect, an octopus can taste whatever it touches.")),
 ['proceed without step-by-step commands from the brain', 'depend entirely on signals sent from the central brain', 'are carried out only after the brain tastes the surface',
  'require all eight arms to move as a single unit', 'are slowed down by the large number of neurons'], 0,
 "뉴런 절반 이상이 팔에 → 팔이 그 자리에서(on the spot) 움직임 조절 → 뇌의 자세한 지시 없이 진행",
 ['✔ 원문 do not require detailed instructions from the brain', '✘ 정반대', '✘ 맛보는 건 팔(빨판)', '✘ 팔끼리 하나로 움직인다는 말 없음', '✘ 느려진다는 말 없음'],
 "Consequently(결과) 앞 = 원인(팔에 분산된 신경), 뒤 Rather = 빈칸과 반대되는 말이 아니라 덧붙임"))
# ───── 10. 10월 24 → 주제 ─────
I.append(M('10월 모고 24', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "However consistent he may be, some of Aristotle's views strike us today as peculiar. He justified slavery without hesitation, and in his time philosophers occupied positions of great privilege and power. Because they devoted themselves to contemplating the highest human good, philosophers were deemed deserving of the finest things life could offer — a claim that sounds strangely convenient for the philosophers themselves. We would do well to recall that every great thinker belongs to a particular era and addresses a particular audience, and Aristotle is certainly no exception. His notion of human flourishing would likely fall far short of the inclusiveness we expect today. His understanding of right and good is best read as a reflection of how the privileged elite of ancient Greece tended to view right and good. Thus, whatever its merits, it is also seriously flawed.")),
 ["Aristotle's role in ending slavery in ancient Greece", 'why philosophy should be reserved for the privileged', "the timeless and universal value of Aristotle's ethics",
  "the historical limits of Aristotle's view of the good life", 'methods philosophers used to contemplate the highest good'], 3,
 "위대한 사상가도 자기 시대의 사람 → 아리스토텔레스의 선(善) 개념은 그리스 특권층의 관점 → 장점이 있어도 결함이 큼",
 ['✘ 노예제를 정당화했음', '✘ 필자는 그 주장을 비판(self-serving)', '✘ timeless and universal ↔ of her own time', '✔ historical limits = 시대의 한계', '✘ 명상 방법 이야기 없음'],
 "원문 self-serving → convenient for themselves · flawed → seriously flawed / 선지 timeless(시대 초월) 함정"))
# ───── 11. 10월 29 → 요약 ─────
I.append(M('10월 모고 29', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Survival can be pictured as a race in which a hurdle must be cleared each year. In the past, the earliest hurdles stood extremely high, and countless people stumbled before getting over the first few. Demographically, humanity lived close to a state of nature, and nature squanders life on a massive scale: out of a great many fig seeds, only a tiny fraction ever grows into a fig tree. Nearly a quarter of wild baboons die before turning one, which is typical of primates. In pre-modern farming societies, human infant mortality rates matched, and at times exceeded, those of apes. Our hunter-gatherer ancestors fared little better: a quarter of them never reached their first birthday, and another quarter died before they could reproduce, almost everywhere until the nineteenth century. Had things been different, the enormous recent surge in human population would have taken place much sooner.")) +
 BOX("→ For most of history, (A) ________ deaths were so common that the rapid (B) ________ of the human population was delayed until relatively recently."),
 ['late – expansion', 'early – expansion', 'early – decline', 'accidental – decline', 'late – stabilization'], 1,
 "첫 허들(첫돌·번식 전)에서 많이 죽음 → '이른' 죽음 / 그렇지 않았다면 인구 '급증'이 훨씬 일찍",
 ['✘ (A) late(늦은) 반대', '✔ early = 첫돌 전·번식 전 · expansion = surge', '✘ (B) decline(감소) 반대', '✘ 사고사 이야기 아님', '✘ 둘 다 아님'],
 "Had things been different(가정법 도치) → 현실: 인구 급증이 늦게 일어남"))
# ───── 12. 10월 30 → 어휘 ─────
I.append(M('10월 모고 30', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "A study by Eva McMahan, a professor of speech communication, ① " + U('verified') + " the dominance of nonverbal signals. This effect, however, was particularly ② " + U('marked') + " when adults faced mixed messages — that is, situations in which what is said and what is shown do not agree. Efforts to verbally manipulate someone are thus likely to ③ " + U('backfire') + " if the accompanying nonverbal behavior does not match the spoken words, since people place greater ④ " + U('faith') + " in nonverbal cues than in verbal ones. If someone says they love spending time with you while avoiding your gaze and forcing a smile, you will probably be less ⑤ " + U('reluctant') + " to believe them. Likewise, when a grumpy colleague claims to have been glad to cover your workload while you were ill, you may doubt that they enjoyed it.")),
 list(C), 4,
 "눈을 피하고 억지 미소 → 그 말을 덜 믿고 '싶어진다'(less inclined) — less reluctant(덜 꺼린다 = 더 믿는다)는 반대",
 ['verified = confirmed ✔', 'marked = pronounced(뚜렷한) ✔', 'backfire = fail(역효과가 나다) ✔', 'faith = trust ✔', 'reluctant ✘ → inclined(~하고 싶은)의 반대'],
 "less + 부정 의미 형용사는 함정: less reluctant = more willing"))
# ───── 13. 10월 31 → 제목 ─────
I.append(M('10월 모고 31', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "Someone who lives to eighty experiences about 29,000 days, and the vast bulk of the behavior filling those days runs on settings established decades earlier, most of which have rarely been examined since. This need not be a depressing idea; seen from one angle, it is an engineering triumph. If you had to deliberately choose every step, every grip of a fork, and every word, you would never get out of bed. The conscious mind is far too slow and too expensive to manage an entire life in real time, and any creature that attempted it would lose out to one that did not. Automation is exactly what releases the captain to come up on deck for the few problems that truly need him. Defaults are not a defect in human design; they are arguably its core feature, the very thing that makes a complex life affordable.")),
 ['Breaking Free from Bad Habits Through Willpower', 'Why the Conscious Mind Should Control Every Action', 'Autopilot: The Hidden Engine of an Efficient Life',
  "The Captain's Burden: Making Every Decision Alone", 'Old Habits as Design Flaws We Must Correct'], 2,
 "대부분의 행동은 오래전 정해진 기본값(자동)으로 돌아감 → 결함이 아니라 복잡한 삶을 가능하게 하는 핵심 기능",
 ['✘ 의지력으로 습관 깨기 아님', '✘ 의식은 너무 느리고 비쌈', '✔ autopilot = automation · hidden engine = core feature', '✘ 선장은 꼭 필요한 문제만 처리', '✘ not a defect'],
 "원문 not a flaw → not a defect / 선지 Design Flaws 함정"))
# ───── 14. 10월 33 → 삽입 ─────
I.append(M('10월 모고 33', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX(
 "Earlier theories, by contrast, assumed that development took place chiefly in childhood, after which adulthood brought stability and old age brought decline.") + BOX(P(
 "Human development is increasingly regarded as a continuous, adaptable, and evolving process rather than a fixed series of stages. ( ① ) Central to this view is the notion of plasticity. ( ② ) Plasticity denotes the human ability to change, adjust, and restructure cognitive, emotional, and behavioral patterns in response to life experiences, environmental pressures, and biological changes. ( ③ ) It underscores that people are not mere passive recipients of development but active agents capable of growth over the course of their lives. ( ④ ) The concept of plasticity calls this rigid outlook into question by stressing that development persists throughout the entire lifespan. ( ⑤ ) Although the degree of change may differ from one stage to another, every phase of life leaves room for adaptation and transformation.")),
 list(C), 3,
 "주어진 문장(예전 이론: 발달은 어린 시절에만) = 뒤 문장의 this rigid outlook(이 경직된 관점)이 가리키는 내용 → ④",
 ['✘', '✘', '✘', '✔ this rigid outlook 바로 앞', '✘'],
 "this + 명사(this rigid outlook)가 가리킬 말이 앞에 없으면 그 앞이 빈자리"))
# ───── 15. 10월 34 → 빈칸 ─────
I.append(M('10월 모고 34', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Social media has transformed business, politics, and friendships, turning \"going viral\" into an everyday expression. The global financial industry connects every bank and countless households in every nation, leaving us exposed to human errors made on the opposite side of the globe. As strategy professor Rita McGrath of Columbia University notes, most institutions used to be separate and were therefore shielded from the consequences of mistakes beyond their walls. That is no longer true. As computing power has become cheaper, the digitization of vast amounts of data has expanded tremendously, and smart systems that communicate on their own have created a limitless range of possible breakdowns. This interdependence is fertile ground for complex failure. In McGrath's words, when \"things that used to be kept separate bump up against each other,\" predicting what will happen next becomes much harder. In short, information technology generates new weaknesses because ____________________.")),
 ['interconnection instantly magnifies the effects of minor failures', 'institutions are now better protected from outside errors', 'computing power has become too expensive for most firms',
  'human errors have become far less common than before', 'social media separates people who used to be connected'], 0,
 "모든 게 연결(interdependence) → 작은 실수도 즉시 퍼져 복잡한 실패로",
 ['✔ 원문 interconnectedness instantly spreads the impact of small failures', '✘ 예전엔 분리돼 보호받았지만 이제 아님', '✘ 컴퓨팅 비용은 낮아짐', '✘ 실수가 줄었다는 말 없음', '✘ 연결이 문제'],
 "마지막 문장 빈칸 = 글 전체 요약(연결 → 취약성)"))
# ───── 16. 10월 35 → 어법 ─────
I.append(M('10월 모고 35', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Advances in science and medical technology have delivered tremendous progress in treating and preventing infectious diseases. Alexander Fleming's discovery of penicillin in 1928, for ① " + U('which') + " he was later awarded the Nobel Prize, ranks among the greatest breakthroughs in the fight against infectious diseases. Around 1796, Edward Jenner found that people ② " + U('exposed') + " to the cowpox virus, which is harmless to humans, were protected against the deadly smallpox virus. Vaccines developed in laboratories have greatly ③ " + U('contributing') + " to reducing the burden of bacterial and viral diseases and have even led to the eradication of poxvirus. For other infectious diseases such as cholera and malaria, control and hygiene measures have lessened their burden, ④ " + U('while') + " for still others, treatments have turned once-deadly viral diseases into chronic conditions ⑤ " + U('that can be managed') + ".")),
 list(C), 2,
 "have + p.p.(현재완료) → have greatly contributed ⭕ (contributing ✘)",
 ['✔ 전치사 for + 관계대명사 which(= for the discovery)', '✔ 사람들이 바이러스에 노출된(수동) → exposed', '✘ contributed', '✔ 대조 접속사 while', '✔ 선행사 conditions + 수동 can be managed'],
 "have/has 뒤 동사 모양 = p.p. · contribute to + 동명사(reducing)"))
# ───── 17. 10월 37 → 네모 ─────
I.append(M('10월 모고 37', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Reappraisal — altering how one thinks about an emotional situation — may offer an especially effective route to regulating emotions, as it changes emotions at their (A) [ <b>root</b> / <b>surface</b> ]. Consider someone going through a divorce. Though often a(n) (B) [ <b>adverse</b> / <b>favorable</b> ] event, it can be interpreted in various ways. One person might regard it as a devastating loss that will scar the family forever; another might see it as painful yet potentially leading to positive outcomes in the long term, such as better relationships. The second interpretation might still bring sadness and anger, but perhaps at lower levels, along with some positive emotions such as hope and gratitude. Repeated over time, these short-term effects may (C) [ <b>accumulate</b> / <b>dissipate</b> ] and shape psychological health, making reappraisal a key to resilience.")),
 ['surface – adverse – accumulate', 'root – favorable – dissipate', 'surface – favorable – accumulate', 'root – adverse – dissipate', 'root – adverse – accumulate'], 4,
 "(A) 감정을 '뿌리'에서 바꿈 (B) 이혼은 '불리한(힘든)' 사건 (C) 반복되면 '쌓여서' 심리 건강을 만든다",
 ['✘ (A) surface(표면)', '✘ (B)(C) 반대', '✘ (A)(B) 반대', '✘ (C) dissipate(흩어지다)면 shape와 안 맞음', '✔ root – adverse – accumulate'],
 "Though often a(n) ~ event, it can be interpreted ~ : Though 뒤는 '부정적' 사건"))
# ───── 18. 10월 39 → 순서 ─────
I.append(M('10월 모고 39', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
 BOX("Like all historians, social historians rely on a wide range of primary sources, but their focus tends to be on ordinary people rather than elites.") + BOX(P(
 "(A) In most times and places, however, non-elites had little access to education and therefore left behind few written records. Even what they did produce rarely made its way into archives where it could be kept and studied.",
 "(B) Instead of accepting such texts at face value, however, they read them \"against the grain.\" A social historian studying legal documents, for instance, looks beyond the slaveowners' \"facts\" to the silences, rumors, and other details that hint at how the enslaved felt and acted.",
 "(C) Because of these gaps in the historical record, social historians must work with great creativity. Like other historians, they study texts written by officials, employers, and other elites.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 0,
 "보통 사람 연구 → (A) 그런데 보통 사람은 기록을 거의 안 남김 → (C) 이런 공백(these gaps) 때문에 엘리트 기록을 연구 → (B) 그런 기록(such texts)을 결을 거슬러 읽음",
 ['✔', '✘ such texts가 가리킬 말이 없음', '✘', '✘ these gaps가 가리킬 말이 없음', '✘'],
 "these gaps ← (A)의 기록 부족 · such texts ← (C)의 엘리트 문서"))
# ───── 19. 10월 41~42 → 무관한 문장 ─────
I.append(M('10월 모고 41~42', '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?', BOX(P(
 "It is vital to realize that boredom, if not properly dealt with, can lead to harmful emotions such as depression, despair, and irritation. ① When we believe happiness can only be found by seeking out entertaining activities, we become reliant on them, and negative thoughts creep in. ② Studies show that people who exercise regularly report higher levels of energy throughout the day. ③ The key is to regard such moments not as idle or wasted time but as a perfect chance for self-improvement and positive reflection. ④ Boredom, after all, is a luxury that arises only in safe and inactive settings; in dangerous circumstances, no one has the luxury of being bored. ⑤ It is therefore essential to use idle moments for deep self-reflection, treating boredom as an opportunity for personal growth rather than as something unproductive.")),
 list(C), 1,
 "지루함을 자기 성찰·성장의 기회로 → ② 운동과 에너지 이야기는 흐름 밖",
 ['✔ 재미만 좇으면 의존·부정적 생각(흐름 안)', '✘ 관계없는 문장', '✔ 지루한 시간 = 성찰 기회', '✔ 지루함 = 안전할 때의 사치', '✔ 결론'],
 "글의 핵심어(boredom·reflection)가 없는 문장을 찾기"))
# ───── [20, 논술형 1] 4과 ❻ ─────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "______________________________, they could fix much of the damage that occurs to their electronic products on their own. This is the very reason Repair Cafés came into being. They are free gathering spots where people can meet and mend their broken devices, staffed by volunteer experts who offer technical guidance and show visitors how to repair things. The first Repair Café opened in Amsterdam, the Netherlands, in 2009, and it proved so successful that the concept soon spread to neighboring countries. Before long, Repair Cafés could be found in more than 30 countries.",
 "Besides keeping damaged items from turning into e-waste, the cafés encourage people to pass on their valuable skills and knowledge about repairing and maintaining electronics. Their popularity continues to rise, with a growing number of people volunteering. By offering spaces for learning, Repair Cafés allow individuals to maintain their devices and prolong their lifespans, while fostering a sustainable mindset that could greatly benefit our future.")))
I.append(M('4과 ❻', '위 글의 내용과 일치하지 <u>않는</u> 것은?', '',
 ['Repair Cafés provide places where people can repair their broken devices free of charge.', 'The experts working at Repair Cafés offer their help without being paid.',
  'The idea of Repair Cafés quickly spread beyond the Netherlands after its first success.', 'Repair Cafés were first launched in a country next to the Netherlands before reaching Amsterdam.',
  'Repair Cafés help devices last longer by teaching people how to maintain them.'], 3,
 "첫 리페어 카페는 2009년 네덜란드 암스테르담 → 그 뒤 이웃 나라로 퍼짐",
 ['✔ free gathering spots', '✔ volunteer experts(자원봉사)', '✔ soon spread to neighboring countries', '✘ 순서 거꾸로', '✔ maintain devices, prolong lifespans'],
 "선지 바꿔 말하기: free of charge = free · without being paid = volunteer · last longer = prolong lifespans"))
I.append(W('4과 ❻', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[만약 소비자들에게 알맞은 도구와 재료가 주어진다면]'),
 '조건1. 위 우리말을 참고하여 정확하게 영작할 것.<br>조건2. [보기]의 단어를 모두 이용할 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법을 사용하고, If를 생략한 문장으로 쓸 것. (Should로 시작)<br>[보기] consumer / give / right / tool / material',
 [('', 5, ['Should consumers be given the right tools and materials', 'Should consumers be given the right materials and tools'], [], True)],
 'Should consumers be given the right tools and materials',
 "핵심 ▶ 본문: When consumers are given the right tools and materials, they can repair ~\n· 가정법 미래 If + 주어 + should + 동사원형 → If 생략: Should + 주어 + 동사원형\n· 소비자들이 '받는' 것 → 수동 be given · consumer·tool·material은 복수형\n포인트 ▶ Should 도치 = If ~ should(혹시라도 ~한다면)"))
# ───── 논술형 2. 10월 36 → 어법 4문장 고쳐 쓰기 ─────
I.append(W('10월 모고 36', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "A basic truth that designers have to accept if they want to make more effective products is that we are not the user. (A) " + U('We are far too close to what we create to see it objectively and to understand how users will interacting with it.') + " The best user interfaces are the ones shaped by observing real users and their interactions. So how can designers make their work more effective? (B) " + U('One remarkably effective way is through usability testing, the goal of which are to uncover design problems and discover existing opportunities.') + " It also helps designers learn more about users' behaviors and preferences by asking participants to engage in realistic tasks. (C) " + U('This technique is useful for understanding how well a design will perform once it will be in the hands of real users.') + " (D) " + U('Designers can use this method to improve their work through later revisions basing on the findings from representative users.'))),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['We are far too close to what we create to see it objectively and to understand how users will interact with it.'], [], True),
  ('(B)', 1, ['One remarkably effective way is through usability testing, the goal of which is to uncover design problems and discover existing opportunities.'], [], True),
  ('(C)', 1, ['This technique is useful for understanding how well a design will perform once it is in the hands of real users.'], [], True),
  ('(D)', 1, ['Designers can use this method to improve their work through later revisions based on the findings from representative users.'], [], True)],
 '(A) interacting → interact (B) are → is (C) will be → is (D) basing → based',
 "핵심 ▶ (A) will + 동사원형 → interact\n(B) 주어 the goal(단수) → is (of which에 속지 말기)\n(C) 시간 부사절(once)은 미래도 현재 → is\n(D) 결과가 '근거를 둔' 수동 → based on\n포인트 ▶ 문장마다 오류는 딱 하나"))
# ───── 논술형 3. 10월 22 → 첫 글자 요약어 ─────
I.append(W('10월 모고 22', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Social and environmental responsibility has emerged as an increasingly significant ethical concern for content creators. As people worldwide become more aware of social, environmental, and sustainability issues, more and more creators are expected to reflect on the wider consequences of their work, which includes tackling subjects like climate change, social justice, and ethical consumerism. Because creators possess a platform capable of shaping their audience's attitudes and behaviors, they bear a duty to use it for positive change. Promoting eco-friendly products or backing causes tied to equality and justice, for instance, can raise awareness and produce meaningful social impact. Ethical creators therefore do not merely advertise their products or services; they also weigh the values and causes they endorse, making sure their content is consistent with their social and environmental principles.")) +
 BOX("Since content creators can (A) " + first('influence') + " their audience, they have a (B) " + first('responsibility') + " to use their platform for positive change, keeping their content (C) " + first('consistent') + " with their social and environmental (D) " + first('principles') + " rather than merely (E) " + first('promoting') + " their products."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['influence'], [], False), ('(B)', 1, ['responsibility'], [], False), ('(C)', 1, ['consistent'], [], False), ('(D)', 1, ['principles'], [], False), ('(E)', 1, ['promoting'], [], False)],
 '(A) influence (B) responsibility (C) consistent (D) principles (E) promoting',
 "핵심 ▶ (A) shaping their audience's attitudes = influence (B) bear a duty = have a responsibility (C) consistent with ~와 일치하는 (D) principles 원칙(복수) (E) merely advertise = merely promoting (rather than + -ing)\n포인트 ▶ 글자 수(밑줄)와 품사·단복수까지 맞추기"))
# ───── 논술형 4. 10월 38 → 요약 빈칸(본문 단어 변형) ─────
I.append(W('10월 모고 38', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Calling water \"clean\" means more than saying it looks like an ordinary glass of water. Water quality depends on meeting a specific set of criteria, known as \"benchmarks,\" which tell us precisely how much physical, chemical, or biological material may be present. These standards guarantee that water is safe for whatever we intend to do with it — drinking it at home, irrigating crops, or running it through a massive industrial boiler. Because we use water for so many different purposes, a single \"one size fits all\" standard simply cannot work. The water that cools a giant power plant generator, for example, need not be as pure as the water you drink from your kitchen tap. That is why organizations establish different \"safety limits\" depending on how the water will be used.")) +
 BOX("Water is judged clean when it meets set (A) ________, but since one standard cannot fit every purpose, safety limits (B) ________ depending on the water's intended (C) ________; cooling water, for instance, need not be as (D) ________ as tap water, as long as it is (E) ________ for its purpose."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것(품사·시제·단복수 변형 포함). (※칸당 한 단어)',
 [('(A)', 1, ['benchmarks', 'criteria', 'standards'], [], False), ('(B)', 1, ['differ'], [], False), ('(C)', 1, ['use'], [], False), ('(D)', 1, ['pure', 'clean'], [], False), ('(E)', 1, ['safe'], [], False)],
 '(A) benchmarks (criteria / standards) (B) differ (C) use (D) pure (clean) (E) safe',
 "핵심 ▶ (A) a set of criteria / benchmarks / standards (복수) (B) different → 동사 differ (주어 safety limits 복수) (C) how the water will be used → 명사 use (D) need not be as pure as ~ (E) safe for ~\n포인트 ▶ 품사 바꾸기: different → differ · used → use"))
# ───── 논술형 5. 4과 ❺ → 배열 영작 ─────
I.append(W('4과 ❺', '다음 글을 읽고, 수리 가능성 지수의 효과를 요약한 아래 문장의 빈칸을 조건에 맞게 완성하시오.', BOX(P(
 "The index was created with two beneficial effects in mind. First, it helps buyers make well-grounded choices when shopping for new devices and appliances. Second, it motivates manufacturers to make their products easier to fix. Consequently, as fewer electronic and electrical goods end up in landfills, France can look forward to becoming a more sustainable society before long.")) +
 BOX('The repairability index not only ______________________________ but also pushes manufacturers to design more repairable products.'),
 '조건1. 아래 [보기]에 주어진 단어를 모두 한 번씩만 사용할 것. (단어 추가 불가)<br>조건2. 문맥과 어법에 맞게 [보기]에 주어진 단어 중 6개의 형태를 반드시 변형할 것.<br>[보기] enable / consumer / to / make / inform / decision / when / purchase / new / device',
 [('', 6, ['enables consumers to make informed decisions when purchasing new devices'], [], True)],
 'enables consumers to make informed decisions when purchasing new devices',
 "핵심 ▶ 본문(교과서): it allows consumers to make informed decisions when purchasing new devices\n· not only A but also B — B(pushes)에 맞춰 A도 3인칭 단수 enables\n· enable + O + to V · inform → informed(정보에 근거한) · decision·consumer·device 복수 · when + -ing(purchasing)\n· 변형 6개: enables, consumers, informed, decisions, purchasing, devices\n포인트 ▶ not only A but also B 병렬"))
check(I, KEY)
