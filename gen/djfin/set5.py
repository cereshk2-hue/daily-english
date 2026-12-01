# 실전 5회 — 정답 ⑤③②③①②③④⑤②①④①④⑤④③⑤②①
from xcommon import *
KEY = '⑤③②③①②③④⑤②①④①④⑤④③⑤②①'
I = []
# ───────── [1~3] 3과 ❶❷❸ ─────────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "We make many personal choices in our lives, from who to have lunch with to what career to pursue. However, there are many situations where we must make decisions as a group. Group decision-making is not as simple as our personal choices, as it involves numerous voices with ① " + U('diverging') + " opinions. Voting is often used to make group decisions fairer and more efficient, and various voting methods have been developed over time. The following story illustrates how these different voting methods work.",
 "The members of the Greenville High School student council needed to decide how to raise money for children in need. Their three options were an art show, a bake sale, and a charity concert, but there were ② " + U('clashing') + " opinions. So they decided to put it to a vote. When they asked for advice from Ms. Akers, the council's ③ " + U('mentor') + ", she encouraged them not to use the familiar voting method, but to try something different instead. After doing some research, the council members decided to try three different voting systems: the FPTP method, the AV method, and the Condorcet method. The entire council was curious to find out if the different methods would ④ " + U('generate') + " different results.",
 "On the day of the vote, each possible event was given a letter: “art show” was represented by the letter A, the letter B indicated “bake sale,” and C stood for “charity concert.” Each of the 20 council members was given a voting slip and ⑤ " + U('forbidden') + " to write down the options in order of preference. For example, if the charity concert was their first choice, followed by the bake sale and the art show, they would write CBA. After every member had voted, the voting slips were counted. The results were as follows:")))
I.append(M('3과 ❸', '위 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '', list(C), 4,
 "바로 뒤에 '예를 들어 ~이면 CBA라고 쓴다'가 나오므로 선호 순서대로 쓰라고 '지시받은(instructed)' 것. forbidden(금지된)은 반대",
 ['diverging = differing(서로 다른) ✔', 'clashing = conflicting(상충하는) ✔', 'mentor = advisor(고문, 조언자) ✔', 'generate = yield(결과를 내다) ✔', 'forbidden ✘ → directed·ordered·commanded여야 해요'],
 "instruct = direct, order, command, mandate (3과 어휘 프린트 19번) / forbid = prohibit (4과) — 과를 넘나드는 반대말 함정"))
I.append(M('3과 ❶❷❸', '위 글의 내용과 일치하지 <u>않는</u> 것끼리 짝지은 것은?',
 BOX(P("ⓐ Group decisions are more complicated than personal choices because many differing opinions are involved.",
       "ⓑ The student council needed to raise funds for children in need.",
       "ⓒ Ms. Akers recommended that the council stick to the familiar voting method.",
       "ⓓ The council members tried out three different voting systems.",
       "ⓔ Each option was assigned a letter on the day of the vote.",
       "ⓕ Each council member wrote down only his or her first choice.")),
 ['ⓐ, ⓒ', 'ⓑ, ⓕ', 'ⓒ, ⓕ', 'ⓓ, ⓔ', 'ⓒ, ⓓ'], 2,
 "ⓒ 익숙한 방식을 '쓰지 말고' 다른 것을 해 보라고 함 ⓕ 1지망만이 아니라 선택지를 '선호 순서대로 모두' 씀(CBA처럼) → 틀린 것은 ⓒ, ⓕ",
 ['ⓐ는 맞는 내용', 'ⓑ는 맞는 내용', 'ⓒ·ⓕ 둘 다 틀린 내용', 'ⓓ·ⓔ 모두 맞는 내용', 'ⓓ는 맞는 내용'],
 "stick to(고수하다) ↔ try something different / in order of preference = 순서대로 모두"))
I.append(M('3과 ❸', '위 글 다음에 이어질 내용으로 가장 적절한 것은?', '',
 ["the reasons Ms. Akers became the council's advisor", 'how the votes were counted under each of the three methods', 'the history of political elections around the world', 'how the art show was prepared and held', 'why personal choices are simpler than group decisions'], 1,
 "투표용지를 모두 집계 → The results were as follows:(결과는 다음과 같았다) → 세 가지 방식별 집계 결과가 이어짐",
 ['✘ 이미 지난 이야기와 무관', '✔ 세 방식(FPTP·AV·Condorcet)으로 집계한 결과', '✘ 배경 이야기 아님', '✘ 아직 승자도 정해지지 않음', '✘ 글의 맨 처음 이야기'],
 "글의 마지막 문장(as follows:)이 다음 내용을 예고"))
# ───────── 4. 3과 ❹ 어법 ─────────
I.append(M('3과 ❹', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "The FPTP method is ① " + U('the simplest') + " of the three methods. Voters are given several options, and ② " + U('whichever') + " gets the most first-preference votes wins. Neither the second nor third preference ③ " + U('matter') + " at all, so they are ignored. This method is commonly ④ " + U('used') + " in political elections around the world. The student council quickly determined that the winner would be option C, the charity concert. This was because it received 8 first-preference votes, ⑤ " + U('while') + " option A received 5 and option B received 7.")),
 list(C), 2,
 "neither A nor B는 B(third preference, 단수)에 수 일치 → matter ✘ matters ⭕",
 ['✔ of the three(셋 중) → 최상급', '✔ 복합관계대명사 whichever(어느 것이든) — 주어 역할', '✘ matter → matters', '✔ 방법이 \'쓰이는\' 수동태', '✔ 대조의 접속사 while(반면에)'],
 "either A or B / neither A nor B / not only A but also B → 동사는 B에 맞춤"))
# ───────── 5. 4과 ❸ 어휘 ─────────
I.append(M('4과 ❸', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "To protect the rights of consumers, the right-to-repair movement demands four things. First, companies must make information about their products ① " + U('inaccessible') + " to everyone. Second, third parties, including individuals, should be able to ② " + U('secure') + " the parts and tools required to make repairs. Third, the practice of preventing consumers from installing ③ " + U('personalized') + " software on their own devices should be ④ " + U('banned') + " by law. Finally, it demands that manufacturers design devices in a way that makes repairs as easy as possible. ⑤ " + U('Proponents') + " of the movement say that if all these goals are accomplished, far less e-waste will be generated.")),
 list(C), 0,
 "소비자 권리 보호 운동이니까 제품 정보를 모두가 '이용할 수 있게(available)' 해야 해요. inaccessible(접근할 수 없는)은 반대",
 ['inaccessible ✘ → available·accessible이어야 해요', 'secure = obtain(얻다) ✔', 'personalized = customized(맞춤의) ✔', 'banned = prohibited(금지된) ✔', 'Proponents = Advocates(지지자) ✔'],
 "운동의 목적(소비자 권리 보호)과 반대되는 낱말 찾기 — 네 가지 요구는 모두 '수리를 쉽게' 하는 방향"))
# ───────── 6. 4과 ❺ 네모 ─────────
I.append(M('4과 ❺', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "The index was designed to have two positive effects. Firstly, it allows consumers to make (A) [ <b>informed</b> / <b>impulsive</b> ] decisions when purchasing new devices and appliances. Secondly, it encourages manufacturers to make their products easier to repair. As a result, with fewer electronic and electrical items ending up in its landfills, France can expect to make a (B) [ <b>transition</b> / <b>retreat</b> ] to a more sustainable society in the near future. (…) If the index is successful, we can anticipate seeing more countries around the world following France's (C) [ <b>innovative</b> / <b>outdated</b> ] lead.")),
 ['informed – retreat – innovative', 'informed – transition – innovative', 'impulsive – transition – outdated', 'impulsive – retreat – innovative', 'informed – transition – outdated'], 1,
 "(A) 수리 점수를 보고 '정보에 근거한' 결정 (B) 지속 가능한 사회로의 '전환' (C) 다른 나라들이 따라올 프랑스의 '혁신적인' 선례",
 ['✘ (B) retreat(후퇴) — 반대', '✔ informed – transition – innovative', '✘ (A)(C) 반대', '✘ (A)(B) 반대', '✘ (C) outdated(구식의) — 다른 나라들이 따라올 이유가 없음'],
 "informed = knowledgeable / transition = shift, change / innovative = ground-breaking, inventive (4과 어휘 프린트)"))
# ───────── 7. 4과 ❹ 순서 ─────────
I.append(M('4과 ❹', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', BOX(P(
 "In January 2021, the French government passed a bill that requires that every manufacturer include a “repairability index” on five categories of electronic devices and electrical appliances: smartphones, laptops, washing machines, televisions, and lawn mowers.")) + BOX(P(
 "(A) Based on these elements, a low number on a bright red label means that repairing the product will be difficult, whereas a high number on a green label indicates that the product is easy to repair.",
 "(B) Using a score ranging from 0 to 10, as well as a color-coded system, the index lets consumers see how easily the product can be repaired before they purchase it.",
 "(C) To calculate this score, the index takes into account several elements, including the availability of repair information, the ease of disassembly, and the price of spare parts.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 2,
 "지수 도입 → (B) 0~10점 점수 + 색깔 체계 → (C) To calculate this score(이 점수를 계산하려고) 여러 요소 고려 → (A) Based on these elements(이 요소들을 바탕으로) 빨강·초록 라벨의 의미",
 ['✘ (A)의 these elements가 가리킬 내용이 없음', '✘ (A)가 (C)보다 먼저 올 수 없음', '✔ (B) – (C) – (A)', '✘ (C)의 this score가 가리킬 점수가 아직 없음', '✘ (C)가 먼저 올 수 없음'],
 "지시어 this score / these elements가 가리키는 말이 바로 앞에 있어야 해요"))
# ───────── 8. 10월 20 → 네모 ─────────
I.append(M('10월 모고 20', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Life is full of possibilities. If we, like gardeners, provide a suitable environment and let children grow at their own pace, they will (A) [ <b>spontaneously</b> / <b>reluctantly</b> ] explore the world, developing curiosity, creativity, and independence. Such children love life, dare to challenge, and possess initiative. But if we, like carpenters, always try to “shape” children into our ideal image, they will gradually lose (B) [ <b>autonomy</b> / <b>dependence</b> ], becoming accustomed to following others’ instructions. Such children quickly lose their sense of direction as they grow, because they are used to being arranged for, rather than (C) [ <b>actively</b> / <b>passively</b> ] choosing their path.")),
 ['spontaneously – dependence – actively', 'reluctantly – autonomy – passively', 'reluctantly – dependence – actively', 'spontaneously – autonomy – actively', 'spontaneously – autonomy – passively'], 3,
 "(A) 알맞은 환경 + 자기 속도 → '자발적으로' 탐구 (B) 남의 지시를 따르는 데 익숙해짐 → '자율성'을 잃음 (C) 남이 정해 주는 것에 익숙(being arranged for) ↔ '능동적으로' 길을 고름",
 ['✘ (B) dependence(의존)를 잃는 게 아님', '✘ (A)(C) 반대', '✘ (A)(B) 반대', '✔ spontaneously – autonomy – actively', '✘ (C) rather than 뒤는 being arranged for의 반대 → actively'],
 "A rather than B 구조: being arranged for(수동) ↔ actively choosing(능동)"))
# ───────── 9. 10월 22 → 요약 ─────────
I.append(M('10월 모고 22', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Social and environmental responsibility has become an increasingly important ethical consideration for content creators. As global awareness of social, environmental, and sustainability issues grows, many content creators are being called upon to consider the broader impact of their work. (…) Content creators have a platform that can influence their audience’s attitudes and behaviors, and they have a responsibility to use that platform for positive change. (…) Ethical content creators not only focus on promoting their products or services but also consider the values and causes they support, ensuring that their content aligns with their social and environmental principles.")) +
 BOX("→ As awareness of social and environmental issues grows, content creators are expected to use their (A) ________ to promote positive change and to make sure their content (B) ________ their principles."),
 ['influence – contradicts', 'income – reflects', 'income – contradicts', 'privacy – reflects', 'influence – reflects'], 4,
 "제작자의 플랫폼은 사람들의 태도와 행동에 '영향'을 줌 → 그걸 긍정적 변화에 쓸 책임 + 콘텐츠가 원칙과 일치(aligns with)",
 ['✘ (B) contradicts(모순되다) — 반대', '✘ (A) 수입 이야기 없음', '✘ 둘 다 무관·반대', '✘ (A) 사생활 이야기 없음', '✔ influence(영향력) · reflects = aligns with'],
 "원래 요지(22번) 지문 → 요약. a platform that can influence ~ = 영향력"))
# ───────── 10. 10월 24 → 빈칸 ─────────
I.append(M('10월 모고 24', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Consistent though he may be, some of Aristotle's ideas meet us today as strange. He had no difficulty justifying slavery, for example, and in his era, philosophers enjoyed positions of high privilege and influence. Because of their practice of contemplation for the highest human good, philosophers were considered worthy to have all the best things in life. Somehow that assertion seems oddly self-serving. It serves us to remember that every great thinker is of her own time and speaks to a particular audience, and certainly Aristotle is no exception. Human flourishing as he understood it probably would not be nearly as inclusive as we would want it to be today. How he understood right and good is best taken to be an indicator of how ________________________ tended to understand right and good. As a result, for all it does well, it is also deeply flawed.")),
 ['ordinary people throughout history', 'the privileged few of his own society', 'modern philosophers', 'the slaves of ancient Greece', 'all great thinkers in every era'], 1,
 "모든 사상가는 자기 시대의 사람이고 특정 청중에게 말함 → 아리스토텔레스의 옳고 그름 = 고대 그리스 특권 엘리트층의 이해 방식",
 ['✘ 보통 사람이 아님', '✔ 원문: the privileged elite of ancient Greek society', '✘ 현대가 아니라 그의 시대', '✘ 노예제를 정당화한 쪽은 엘리트', '✘ 특정 시대·청중에 한정'],
 "every great thinker is of her own time(자기 시대에 속함)이 빈칸 단서"))
# ───────── 11. 10월 30 → 어법 모두 ─────────
I.append(M('10월 모고 30', '다음 글의 밑줄 친 ⓐ~ⓔ 중, 어법상 <u>틀린</u> 것을 모두 고른 것은?', BOX(P(
 "A study by Eva McMahan, professor of speech communication, confirmed the dominance of nonverbal signals. The phenomenon, however, was especially ⓐ " + U('pronounced') + " when adults found themselves in situations with conflicting messages (i.e., situations in ⓑ " + U('that') + " the contents of the verbal and nonverbal messages differ). Attempts to manipulate another person verbally ⓒ " + U('are') + " therefore likely to fail if the accompanying nonverbal communication ⓓ " + U('do not match') + " the spoken message. This is because people trust nonverbal messages more than verbal ones. When somebody tells you that they enjoy spending time with you, but you notice how they are looking away and are forcing a smile, you are probably less ⓔ " + U('inclined') + " to believe their words.")),
 ['ⓑ, ⓓ', 'ⓐ, ⓒ', 'ⓒ, ⓔ', 'ⓑ, ⓒ, ⓓ', 'ⓐ, ⓓ, ⓔ'], 0,
 "ⓑ 전치사 in 뒤에는 관계대명사 that을 쓸 수 없음 → in which ⓓ 주어 the accompanying nonverbal communication(단수) → does not match",
 ['✔ ⓑ in that → in which · ⓓ do → does', 'ⓐ·ⓒ는 맞음', 'ⓒ·ⓔ는 맞음', 'ⓒ는 맞음(주어 Attempts 복수)', 'ⓐ·ⓔ는 맞음'],
 "전치사 + which(⭕) / 전치사 + that(✘) · to manipulate ~ verbally는 Attempts를 꾸미는 말 → 동사는 are"))
# ───────── 12. 10월 31 → 제목 ─────────
I.append(M('10월 모고 31', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "A person who lives eighty years lives some twenty-nine thousand days, and the overwhelming majority of the behaviour packed into them runs on settings laid down, most of them, decades earlier and rarely inspected since. This need not be a hopeless thought. In one light it is a triumph of engineering. If you had to consciously decide every footstep and every fork-grip and every word, you would never make it out of bed; the deliberate mind is far too slow and too costly to run a whole life in real time. The automation is precisely what frees the captain to come up on deck for the few problems that actually require him. The default is not a flaw in the human design. It is arguably the central feature, the thing that makes a complex life affordable at all.")),
 ['The Hidden Dangers of Automatic Habits', 'Why We Should Inspect Every Decision We Make', 'Engineering Machines That Think Like Humans', 'Autopilot: The Feature That Makes Life Affordable', 'Breaking Free from the Default Settings of Life'], 3,
 "자동화된 기본 설정은 결함이 아니라 복잡한 삶을 감당하게 해 주는 핵심 기능",
 ['✘ 필자는 위험이 아니라 장점으로 봄', '✘ 모든 걸 의식적으로 결정하면 침대에서 나오지도 못함', '✘ 기계 이야기 아님(비유)', '✔ Autopilot = automation · makes life affordable', '✘ 벗어나자는 주장 아님'],
 "원래 빈칸(31번) 지문 → 제목. 마지막 문장(the thing that makes a complex life affordable)을 담은 선지"))
# ───────── 13. 10월 32 → 어법 ─────────
I.append(M('10월 모고 32', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "If we understand mass culture as a weakening factor of the cultural ties that ① " + U('unites') + " people to their traditions, mass culture weakens the intermediary institutions in society (e.g. the family or the school), ② " + U('diminishing') + " their role and overlapping these institutions. For example, courts are traditional social institutions and ③ " + U('important') + " for the normal and harmonious functioning of collective life. However, when people turn to social networks to put pressure on judicial decisions in certain mediated and politicized processes, this practice is popularized and ④ " + U('becomes') + " a habitual form of culture, which is harmful. Justice must not ⑤ " + U('be done') + " in the public square, which today is converted into a virtual dimension, the social networks.")),
 list(C), 0,
 "관계대명사 that의 선행사 the cultural ties(복수) → unites ✘ unite ⭕",
 ['✘ unites → unite (선행사 ties 복수)', '✔ 분사구문(그리고 역할을 줄인다)', '✔ are의 보어로 형용사 important (and로 병렬)', '✔ is popularized and becomes — 주어 this practice(단수)', '✔ 정의가 \'행해지는\' 수동 must not be done'],
 "주격 관계대명사 뒤 동사 = 선행사에 수 일치 (of 뒤 culture에 속지 않기)"))
# ───────── 14. 10월 34 → 무관한 문장 ─────────
I.append(M('10월 모고 34', '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?', BOX(P(
 "Social media has altered business, politics, and friendships, making going viral a household term. ① The global financial industry links every bank and countless households in every country, making us vulnerable to human error taking place on the other side of the world. ② As Columbia University strategy professor Rita McGrath explains, years ago most of our institutions were separate and thereby buffered from the effects of errors outside their walls. ③ That is no longer the case: the digitization of massive amounts of information has continued to grow enormously as the cost of computing power has decreased. ④ Many people still prefer reading printed newspapers to browsing the news online. ⑤ The development of smart systems that communicate autonomously gave rise to an infinite variety of potential breakdowns. This interdependence is a breeding ground for complex failure.")),
 list(C), 3,
 "글 전체 = 모든 것이 연결되면서 작은 실패가 퍼지는 취약성. ④ 종이 신문 선호는 연결·실패와 관계없음",
 ['✔ 연결 → 먼 곳의 실수에 취약', '✔ 예전엔 분리 → 보호받음', '✔ 이제는 아님(디지털화)', '✘ 신문 읽기 취향 → 흐름과 무관', '✔ 자율 소통 시스템 → This interdependence'],
 "원래 빈칸(34번) 지문 → 무관한 문장. 무관한 문장은 소재(news)는 비슷해도 주제(상호 연결·실패)와 무관"))
# ───────── 15. 10월 36 → 빈칸 ─────────
I.append(M('10월 모고 36', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "A simple truth that designers must embrace in order to create more effective products and experiences is the fact that we are not the user. We’re much too close to what we build to objectively see it and understand how users will interact with it. The best user interfaces are those that have been shaped by ________________________. So how can designers shape their work to be more effective? An incredibly effective way is with usability testing. The goal of this method is to uncover problems in a design, discover existing opportunities, and learn more about the behaviors and preferences of users by asking participants to engage in realistic activities.")),
 ['the personal tastes of experienced designers', 'the latest technological trends', 'the opinions of company executives', "the designers' own experiences with the product", 'watching how actual users interact with them'], 4,
 "원문: observations of real users and their interactions with them. 디자이너는 사용자가 아니므로 '실제 사용자 관찰'로 다듬어야",
 ['✘ 디자이너는 너무 가까워서 객관적으로 못 봄', '✘ 유행 이야기 없음', '✘ 경영진 이야기 없음', '✘ we are not the user와 모순', '✔ watching actual users = observations of real users'],
 "글의 출발점(we are not the user)과 모순되는 선지를 먼저 지우기"))
# ───────── 16. 10월 37 → 요지 ─────────
I.append(M('10월 모고 37', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "Reappraisal—changing the way one thinks about emotional situations—might present a particularly effective avenue to regulating emotions because it transforms emotions at their root. Take, for example, someone who is going through a divorce. (…) One might view it as an overpowering loss that will mark one's family for life. Alternatively, one might see it as something that is painful but that might lead to positive outcomes in the long run, such as improved relationships. As a result of these different construals, one might feel different emotions. (…) When repeated over time, these short-term emotional consequences of reappraisal might accumulate to shape people's psychological health. Thereby, reappraisal might be a key to resilience.")),
 ['이혼은 가족에게 평생 지워지지 않는 상처를 남긴다.', '부정적인 감정은 드러내지 않고 억누르는 것이 바람직하다.', '긍정적인 감정만이 정신 건강에 도움이 된다.', '상황을 다르게 해석하는 재평가는 감정을 바꾸고 회복탄력성을 높일 수 있다.', '감정은 단기적인 영향만 미칠 뿐 오래 남지 않는다.'], 3,
 "재평가 = 감정을 뿌리부터 바꾸는 효과적인 방법 → 반복되면 정신 건강을 형성하고 회복탄력성의 열쇠가 됨",
 ['✘ 해석 중 하나일 뿐', '✘ 억누르기가 아니라 다르게 생각하기', '✘ 슬픔·분노도 함께 올 수 있음', '✔ reappraisal → transform emotions → key to resilience', '✘ 반복되면 쌓여서(accumulate) 오래 영향'],
 "원래 순서(37번) 지문 → 요지. 첫 문장(정의·주장) + 마지막 문장(결론)"))
# ───────── 17. 10월 38 → 어휘 ─────────
I.append(M('10월 모고 38', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "When we say that water is “clean,” we don’t just mean that it looks like a glass of water. Water quality is about following a certain set of criteria, or “benchmarks.” These guidelines inform us ① " + U('precisely') + " how much physical, chemical, or biological stuff can be in the water. These rules ② " + U('ensure') + " the water is safe for anything we want to do with it, whether that’s drinking it at home, watering crops on a farm, or running it through a huge industrial boiler. We can’t utilize the same “one size fits all” rule for everyone because we use water for so many ③ " + U('similar') + " things. For instance, the water that cools down a huge power plant generator doesn’t need to be as ④ " + U('clean') + " as the water you drink from the kitchen tap. This is why groups set ⑤ " + U('different') + " “safety limits” for the water dependent on how it will be utilized.")),
 list(C), 2,
 "하나의 규칙을 모두에게 쓸 수 없는 이유 = 물을 '다양한(diverse)' 용도로 쓰기 때문. similar(비슷한)는 반대",
 ['✔ precisely = exactly (3과 어휘 프린트 accurate = precise, exact)', '✔ 안전을 보장', '✘ similar → diverse·various여야 해요', '✔ 발전소 물은 식수만큼 깨끗할 필요 없음', '✔ 용도에 따라 다른 안전 기준'],
 "원래 삽입(38번) 지문 → 어휘. because 뒤 이유가 앞 내용(one size fits all 불가)과 맞는지 확인"))
# ───────── 18. 10월 40 → 주제 ─────────
I.append(M('10월 모고 40', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "Dolphins’ brains have evolved specialized areas dedicated to echolocation, allowing them to process acoustic information more quickly and with less energy. One key adaptation is the structure of the dolphin’s auditory pathway. (…) Unlike many other mammals, dolphins have a highly specialized auditory cortex with distinct areas dedicated to processing different aspects of echolocation signals. Some areas may be responsible for analyzing the timing of echoes, while others focus on the frequency content or the intensity of the sound. This specialization allows the dolphin’s brain to process echo information in parallel, rather than sequentially. (…) This parallel processing reduces the cognitive load associated with echolocation, allowing dolphins to react quickly to changes in their environment.")),
 ['how dolphins communicate with each other through sound', 'the evolution of hearing in all mammals', 'why dolphins rely more on vision than on sound', 'the energy cost of echolocation in marine animals', 'how specialized brain areas let dolphins process echoes in parallel'], 4,
 "돌고래의 청각 피질에는 반향의 여러 측면을 따로 맡는 특화 영역 → 병렬 처리 → 빠르고 효율적",
 ['✘ 서로 소통하는 이야기 아님(반향 위치 측정)', '✘ 다른 포유류와 다르다는 비교만', '✘ 청각(소리) 이야기', '✘ 에너지는 세부', '✔ specialized areas + in parallel'],
 "원래 요약문(40번) 지문 → 주제. 반복되는 핵심어(specialized, parallel)"))
# ───────── 19. 10월 41~42 → 내용 불일치 ─────────
I.append(M('10월 모고 41~42', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', BOX(P(
 "It is crucial to recognize that boredom can give rise to harmful emotions such as depression, despair, and irritation if not adequately addressed. When we believe that the only way to be happy is by searching for fun activities, then we become dependent on those activities, and negative thoughts and emotions arise. (…) The balance is to not see it as idle time, wasted time, or boredom but rather as a perfect time for self-improvement, self-identification, and positive reflection time. (…) Boredom doesn't exist in the presence of danger, as it is only an indulgence pastime in a safe zone. Boredom can be perceived as a luxury that typically manifests in safe and inactive situations, providing an occasion to appreciate and comprehend the environment.")),
 ['Boredom that is not properly dealt with can lead to depression and irritation.', 'Constantly searching for fun activities is the best cure for boredom.', 'The writer suggests seeing idle time as a chance for self-improvement.', 'According to the writer, boredom is absent in dangerous situations.', "Boredom can offer a chance to appreciate and understand one's surroundings."], 1,
 "재미있는 활동만 찾으면 그 활동에 의존하게 되고 부정적인 생각과 감정이 생겨요.",
 ['✔ 일치: if not adequately addressed → harmful emotions (deal with = address)', '✘ 불일치: 오히려 의존과 부정적 감정을 낳음', '✔ 일치: a perfect time for self-improvement', "✔ 일치: doesn't exist in the presence of danger", '✔ 일치: an occasion to appreciate and comprehend the environment'],
 "원래 장문(41~42) 지문 → 내용 일치. address = deal with (4과 어휘 프린트)"))
# ───────── [20, 논술형 1] 4과 ❶❷ ─────────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "On her way to a study group meeting, Liz accidentally dropped her laptop on the street, seriously damaging it. Although it still turns on, the screen is cracked, and some keys are not working. She can have it repaired, but she is hesitating to do so. Sometimes repairs are expensive, and they often take a long time. Besides, the laptop is about five years old. In this case, getting rid of the old one and purchasing a new one might seem like a more reasonable option. In reality, however, it may not be the best thing to do. ____________________________ a serious problem: e-waste.",
 "What exactly is e-waste? The term refers to discarded electronic devices and electrical appliances. Due to toxic materials contained in these products, such as lead, e-waste is a serious health and environmental hazard. To make matters worse, the amount of e-waste produced each year is increasing at an alarming rate.")))
I.append(M('4과 ❶❷', '위 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
 BOX("→ Throwing away an old, damaged device may seem (A) ________, but it adds to e-waste, a rapidly growing (B) ________ to health and the environment."),
 ['sensible – threat', 'sensible – benefit', 'wasteful – threat', 'costly – solution', 'wasteful – benefit'], 0,
 "새것을 사는 게 '더 합리적인(reasonable)' 선택처럼 보이지만, 실제로는 전자 쓰레기 = 건강과 환경의 심각한 '위험(hazard)'을 늘림",
 ['✔ sensible = reasonable · threat = hazard (4과 어휘 프린트 유의어)', '✘ (B) benefit(이익) — 반대', '✘ (A) wasteful — 오히려 합리적으로 보인다고 함', '✘ 둘 다 무관', '✘ 둘 다 반대'],
 "reasonable = fair, practical, sensible / hazard = danger, risk, threat, peril"))
I.append(W('4과 ❶', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[만약 Liz가 노트북을 쓰레기통에 버린다면, 그녀는 심각한 문제의 원인이 되는 셈일 것이다.]'),
 '조건1. 빈칸에 들어갈 말을 위 우리말을 참고하여 정확하게 영작할 것. (빈칸 뒤 a serious problem: e-waste는 쓰지 말 것)<br>조건2. [보기]의 단어를 모두 이용할 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법(were to)을 사용하고, If를 생략한 표현으로 작성할 것.<br>조건5. 14개 단어로 작성할 것.<br>[보기] be / Liz / throw / her laptop / in the trash / she / would / contribute / to',
 [('', 5, ['Were Liz to throw her laptop in the trash, she would be contributing to'], [], True)],
 'Were Liz to throw her laptop in the trash, she would be contributing to',
 "핵심 ▶ 본문: If Liz throws her laptop in the trash, she will be contributing to a serious problem: e-waste.\n· 가정법 미래 If Liz were to throw ~ → If 생략 → Were Liz to throw ~\n· 주절: she would be contributing to(~의 원인이 되고 있을 것이다) — 진행형 그대로\n· 단어 수: Were(1) Liz(2) to(3) throw(4) her(5) laptop(6) in(7) the(8) trash(9) she(10) would(11) be(12) contributing(13) to(14)\n채점 ▶ 정확해야 5점 · 표기만 다르면 선생님 확인\n포인트 ▶ If 주어 were to V → Were 주어 to V / If 주어 should V → Should 주어 V"))
# ───────── 논술형 2. 10월 39 → 어법 4문장 고쳐 쓰기 ─────────
I.append(W('10월 모고 39', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Like all historians, social historians draw from a variety of primary sources. (A) " + U('Social history often emphasize ordinary people rather than elites.') + " Yet, in most places and times, non-elites lacked access to education and, thus, did not produce substantial amounts of documentation. (B) " + U('Even when they did produce documentation, these materials rarely ended up in archives which they could be preserved and made available to researchers.') + " (C) " + U('Because such biases in the historical record, social historians have to be very creative in their work.') + " (…) (D) " + U('So, for example, a social historian will read legal documents not only for the “facts” providing by slaveowners.'))),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['Social history often emphasizes ordinary people rather than elites.'], [], True),
  ('(B)', 1, ['Even when they did produce documentation, these materials rarely ended up in archives where they could be preserved and made available to researchers.', 'Even when they did produce documentation, these materials rarely ended up in archives in which they could be preserved and made available to researchers.'], [], True),
  ('(C)', 1, ['Because of such biases in the historical record, social historians have to be very creative in their work.'], [], True),
  ('(D)', 1, ['So, for example, a social historian will read legal documents not only for the “facts” provided by slaveowners.', 'So, for example, a social historian will read legal documents not only for the "facts" provided by slaveowners.'], [], True)],
 '(A) emphasize → emphasizes (B) which → where (또는 in which) (C) Because → Because of (D) providing → provided',
 "핵심 ▶ (A) 주어 Social history(단수) → emphasizes ⭕\n(B) 뒤가 완전한 절(they could be preserved ~) + 장소 선행사 archives → 관계부사 where (= in which) ⭕\n(C) 뒤에 명사구(such biases ~)만 있음 → 전치사 Because of ⭕\n(D) 사실이 노예 소유주에 의해 '제공된' → 과거분사 provided ⭕\n채점 ▶ 문장마다 1점 · (B)는 where·in which 둘 다 정답\n포인트 ▶ 관계대명사(불완전한 절) vs 관계부사(완전한 절) / because(절) vs because of(명사)"))
# ───────── 논술형 3. 10월 21 → 첫 글자 요약어 ─────────
I.append(W('10월 모고 21', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "To see how borrowing and lending changes a person’s worldview, consider what the rate of interest does to people’s perception of time. Imagine you are lending to somebody at an interest rate of 10 percent per year for five years. This rate tells us that the money lent has a cost that reflects the risk of you not being repaid and the opportunity cost of not spending that money yourself. The longer the term of the loan, the higher the chance you won’t be paid back because it is further into the future — which by definition is unknowable — and the longer you will have to wait before spending the money yourself. In order to make this worthwhile for the lender, money has to have a price — a cost to the borrower and income to the lender. This price factors in the value of time.")) +
 BOX("An interest rate (A) " + first('reflects') + " both the risk that the lender may not be (B) " + first('repaid') + " and the (C) " + first('opportunity') + " cost of not spending the money. Since a (D) " + first('longer') + " loan stretches further into the unknowable (E) " + first('future') + ", it carries a higher risk."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['reflects'], [], False), ('(B)', 1, ['repaid'], [], False), ('(C)', 1, ['opportunity'], [], False), ('(D)', 1, ['longer'], [], False), ('(E)', 1, ['future'], [], False)],
 '(A) reflects (B) repaid (C) opportunity (D) longer (E) future',
 "핵심 ▶ (A) a cost that reflects the risk ~ (주어 An interest rate 단수 → reflects) (B) the risk of you not being repaid → may not be repaid (C) the opportunity cost of not spending (D) The longer the term of the loan, the higher the chance ~ (E) further into the future — which by definition is unknowable\n채점 ▶ 칸마다 1점, 철자가 틀리면 0점\n포인트 ▶ 원래 함축(21번) 지문 → 첫 글자 요약어. 비교급(longer) 형태 주의"))
# ───────── 논술형 4. 10월 33 → 요약문 빈칸(본문 단어 변형) ─────────
I.append(W('10월 모고 33', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Human development is now increasingly understood as an ongoing, flexible, and evolving process rather than a fixed sequence of stages. At the core of this perspective lies the concept of plasticity. Plasticity refers to the human capacity to change, adapt, and reorganize cognitive, emotional, and behavioural patterns in response to life experiences, environmental demands, and biological changes. It highlights that individuals are not merely passive recipients of development but active agents capable of growth throughout their lives. In earlier views, development was believed to occur mainly during childhood, with adulthood seen as a period of stability and old age as a phase of decline. The concept of plasticity challenges this rigid outlook by emphasizing that development continues across the entire lifespan.")) +
 BOX("Unlike earlier views, which regarded childhood as the main period of development and old age as a phase of (A) ________, the concept of plasticity (B) ________ that development continues across the (C) ________ lifespan. Individuals are seen not as passive (D) ________ of development but as active agents (E) ________ of growth."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것. (※칸당 한 단어)',
 [('(A)', 1, ['decline'], [], False), ('(B)', 1, ['emphasizes', 'highlights'], ['emphasises'], False), ('(C)', 1, ['entire'], [], False), ('(D)', 1, ['recipients'], [], False), ('(E)', 1, ['capable'], [], False)],
 '(A) decline (B) emphasizes (또는 highlights) (C) entire (D) recipients (E) capable',
 "핵심 ▶ (A) old age as a phase of decline (B) by emphasizing that ~ → 주어 the concept(단수) + 현재 → emphasizes (It highlights that ~ 도 근거 → highlights 정답) (C) across the entire lifespan (D) passive recipients of development (복수) (E) active agents capable of growth\n채점 ▶ 칸마다 1점 · (B)는 emphasizes·highlights 둘 다 정답\n포인트 ▶ 동명사(emphasizing) → 3인칭 단수 동사(emphasizes)로 바꾸기"))
# ───────── 논술형 5. 3과 ❻ → 배열 영작 ─────────
I.append(W('3과 ❻', '다음 글을 읽고, 콩도르세 방식이 승자를 정하는 방법을 요약한 아래 문장의 빈칸을 조건에 맞게 완성하시오.', BOX(P(
 "Finally, the student council counted the votes using the Condorcet method. This method involves comparing the voters' preferences between each possible pair of options. In this case, there were three pairs to consider: A vs. B, B vs. C, and A vs. C. Through this method, the student council discovered that its members preferred option A to option B by a count of 11 to 9. (…) As option A, the art show, was preferred to both of the other options, it would be considered the winner.")) +
 BOX("Unlike the FPTP technique, the Condorcet technique determines the winner ______________________________________."),
 '조건1. 아래 [보기]에 주어진 단어 및 어구들을 모두 한 번씩만 사용할 것. (단어 추가 불가)<br>조건2. 문맥과 어법에 맞게 [보기]에 주어진 단어 중 3개의 형태를 반드시 변형할 것.<br>조건3. 변형 시 to부정사는 사용하지 말 것.<br>조건4. not A but B 구문을 활용할 것.<br>조건5. 답안 작성 시 요약문 전체를 쓰지 말고, 빈칸에 들어갈 내용만 기재할 것.<br>[보기] not / but / by / by / count / first-preference vote / compare / voters\' preferences / between / each pair of options',
 [('', 6, ["not by counting first-preference votes but by comparing voters' preferences between each pair of options"], ["not by counting first-preference votes but by comparing voters’ preferences between each pair of options"], True)],
 "not by counting first-preference votes but by comparing voters' preferences between each pair of options",
 "핵심 ▶ 본문: This method involves comparing the voters' preferences between each possible pair of options.\n· FPTP = 1지망 표를 세어 가장 많은 것이 승리 ↔ 콩도르세 = 모든 짝을 비교\n· not A but B: not by -ing / but by -ing\n· 변형 3개: count → counting, vote → votes(복수), compare → comparing\n채점 ▶ 빈칸 전체가 맞아야 6점 · 표기만 다르면 선생님 확인\n포인트 ▶ by + 동명사(~함으로써) · not A but B는 같은 형태로"))
check(I, KEY)
