# 실전 3회 — 정답 ⑤①⑤③②④③⑤③④①②④②⑤①④①②③
from xcommon import *
KEY = '⑤①⑤③②④③⑤③④①②④②⑤①④①②③'
I = []
# ───────── [1~3] 3과 ❻❼ (콩도르세 · 결론) ─────────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "Finally, the student council counted the votes using the Condorcet method. This method involves comparing the voters' preferences between each possible pair of options. In this case, there were three pairs to consider: A vs. B, B vs. C, and A vs. C. Through this method, the student council discovered that its members preferred option A to option B by a count of 11 to 9. In other words, 11 people preferred A to B, voting either ABC, ACB, or CAB. Meanwhile, 9 people preferred B to A by voting BAC, BCA, or CBA. Interestingly, the voters preferred option B to option C by the same count of 11 to 9. They also preferred option A to option C by 11 to 9. As option A, the art show, was preferred to both of the other options, it would be considered the winner. The Condorcet method's ① " + U('drawback') + " is that, along with being ② " + U('intricate') + ", it sometimes fails to ③ " + U('choose') + " a winner. This is especially true in elections that ④ " + U('encompass') + " numerous options. It is possible that no option will be clearly preferred over the others.",
 "Instead of all methods pointing toward a single option and making the council's choice easier, the winner varied with each method. After a long, intense discussion with Ms. Akers, the student council members decided to choose the Condorcet method, as they liked the idea of directly comparing each option with the others. It is ⑤ " + U('obscure') + " that choosing an ideal voting method is a complex and challenging task. No voting system is flawless or clearly superior to another. Whichever we choose will have pros and cons. (…) Ultimately, understanding all of the possible voting methods and weighing their pros and cons allows us to ________________________.")))
I.append(M('3과 ❻❼', '위 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '', list(C), 4,
 "이상적인 투표 방식을 고르는 게 복잡하고 힘든 일이라는 건 '분명하다(obvious)' — 바로 뒤 '완벽한 방식은 없다'가 근거. obscure(불분명한)는 obvious의 반의어",
 ['drawback = weakness(약점) ✔', 'intricate = complex(복잡한) ✔', 'choose = select(선정하다) ✔', 'encompass = contain(포함하다) ✔', 'obscure ✘ → evident·apparent·clear여야 해요'],
 "obvious = evident, apparent, clear ↔ obscure, vague (3과 어휘 프린트 43번)"))
I.append(M('3과 ❻❼', '위 글의 내용과 일치하지 <u>않는</u> 것끼리 짝지은 것은?',
 BOX(P("ⓐ The Condorcet method compares voters' preferences between every possible pair of options.",
       "ⓑ Under the Condorcet method, the art show defeated each of the other options by the same margin.",
       "ⓒ The bake sale was preferred to the charity concert by a narrow margin.",
       "ⓓ The Condorcet method always produces a clear winner regardless of the number of options.",
       "ⓔ All three voting methods ended up pointing to the same winner.",
       "ⓕ The council adopted the Condorcet method because it liked the idea of comparing options directly.")),
 ['ⓓ, ⓔ', 'ⓑ, ⓓ', 'ⓐ, ⓔ', 'ⓒ, ⓕ', 'ⓑ, ⓒ'], 0,
 "ⓓ 선택지가 많으면 승자를 정하지 '못할' 수 있음(fails to select a winner) ⓔ 방식마다 승자가 '달랐음'(the winner varied with each method) → 틀린 것은 ⓓ, ⓔ",
 ['ⓓ·ⓔ 둘 다 틀린 내용', 'ⓑ는 맞는 내용(A는 B·C를 모두 11 대 9로 이김)', 'ⓐ는 맞는 내용', 'ⓒ·ⓕ 모두 맞는 내용(B가 C를 11 대 9)', 'ⓑ·ⓒ 모두 맞는 내용'],
 "숫자(11 대 9 세 번)와 always·all 같은 단정어 선지를 꼭 대조"))
I.append(M('3과 ❼', '위 글의 빈칸에 들어갈 말로 가장 적절한 것은?', '',
 ['choose the single most accurate voting method', 'avoid ranking our choices altogether', 'make group decisions without any conflict', 'prove that complex methods are superior', 'gain deeper insight into how decisions are made'], 4,
 "본문: ~ allows us to better understand the process of decision-making. (장단점을 따져 보면 의사 결정 과정을 더 잘 이해하게 됨)",
 ['✘ 완벽한(가장 정확한) 방식은 없다고 함', '✘ 일부 사람들의 의견일 뿐', '✘ 갈등 없는 결정 이야기 없음', '✘ 우월한 방식은 없다(no system is clearly superior)', '✔ gain insight into = better understand · how decisions are made = the process of decision-making'],
 "Ultimately 뒤 = 글쓴이의 결론 → 빈칸이 자주 뚫리는 자리"))
# ───────── 4. 3과 ❶❷ 네모 ─────────
I.append(M('3과 ❶❷', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "We make many personal choices in our lives, from who to have lunch with to what career to pursue. However, there are many situations where we must make decisions as a group. Group decision-making is not as (A) [ <b>straightforward</b> / <b>intricate</b> ] as our personal choices, as it involves numerous voices with differing opinions. Voting is often used to make group decisions more (B) [ <b>impartial</b> / <b>biased</b> ] and more efficient, and various voting methods have been developed over time. (…) When they asked for advice from Ms. Akers, the council's advisor, she encouraged them not to use the (C) [ <b>familiar</b> / <b>unfamiliar</b> ] voting method, but to try something different instead.")),
 ['straightforward – biased – familiar', 'intricate – impartial – unfamiliar', 'straightforward – impartial – familiar', 'intricate – biased – familiar', 'straightforward – impartial – unfamiliar'], 2,
 "(A) 여러 의견이 엇갈려서 개인 선택만큼 '단순하지' 않음 (B) 투표는 결정을 더 '공정하게' (C) '익숙한' 방식 말고 다른 것을 시도",
 ['✘ (B) biased(편향된) — 공정과 반대', '✘ (A) intricate면 의미가 반대 · (C) unfamiliar면 뒤의 something different와 모순', '✔ simple = straightforward / fair = impartial / familiar', '✘ (A)(B) 반대', '✘ (C) unfamiliar — but to try something different와 모순'],
 "uncomplicated = simple, straightforward ↔ complicated, complex / fair = impartial, unbiased ↔ partial, biased"))
# ───────── 5. 4과 ❻ 어휘 ─────────
I.append(M('4과 ❻', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "When consumers are given the right tools and materials, along with some helpful advice, they can repair much of the damage that ① " + U('happens') + " to electronic products by themselves. That is why Repair Cafés were started. They are free meeting places where people can gather together and fix their broken devices. (…) Along with preventing damaged items from becoming e-waste, these cafés also encourage people to share their ② " + U('worthless') + " skills and knowledge about the repair and ③ " + U('upkeep') + " of electronics. They continue to grow in popularity, with more and more people signing up to volunteer. By providing spaces where people can learn, Repair Cafés enable individuals to maintain their devices and ④ " + U('prolong') + " their life spans. Furthermore, they ⑤ " + U('cultivate') + " a sustainable perspective that can have a huge positive impact on our future.")),
 list(C), 1,
 "사람들이 서로 나누도록 장려하는 건 '매우 귀중한(invaluable)' 기술과 지식. worthless(가치 없는)는 invaluable의 반의어",
 ['happen = occur(발생하다) ✔', 'worthless ✘ → priceless·extremely valuable이어야 해요', 'upkeep = maintenance(보수 관리) ✔', 'prolong = extend(연장하다) ✔', 'cultivate = foster(조성하다) ✔'],
 "invaluable ≠ 가치 없는! invaluable = priceless ↔ worthless, valueless — 철자 함정 + 반의어 함정 단골"))
# ───────── 6. 4과 ❸ 내용 불일치 ─────────
I.append(M('4과 ❸', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', BOX(P(
 "One reason many people dispose of their damaged devices is that they are too difficult to repair. For example, a device may be difficult to disassemble, or its manufacturer may require that it be brought to an official service center to be fixed. (…) The right-to-repair movement is trying to solve these problems by promoting legislation that states the following: If you own a product, you have the right to fix it yourself or bring it to a technician of your choice. (…) Third, the practice of preventing consumers from installing custom software on their own devices should be prohibited by law. (…) Thanks to their efforts, more than 40 states in the U.S. have begun working on right-to-repair legislation.")),
 ['기기 분해가 어려운 것은 사람들이 기기를 버리는 이유와 관련이 있다.', '일부 제조사는 공식 서비스 센터에서만 수리받도록 요구한다.', '수리할 권리 운동은 소유자가 직접 수리하거나 기술자를 고를 권리를 주장한다.', '수리할 권리 운동은 소비자의 맞춤형 소프트웨어 설치를 법으로 제한하자고 요구한다.', '미국의 40개가 넘는 주가 수리할 권리 법안 작업을 시작했다.'], 3,
 "운동이 법으로 금지하자는 것은 소비자가 맞춤형 소프트웨어를 설치하는 것을 '막는 관행'이에요. 설치 자체를 제한하자는 게 아님",
 ['✔ 일치: too difficult to repair → difficult to disassemble', '✔ 일치: require that it be brought to an official service center', '✔ 일치: fix it yourself or bring it to a technician of your choice', '✘ 불일치: preventing(막는 것)을 금지 → 설치를 허용하자는 것', '✔ 일치: more than 40 states'],
 "the practice of preventing A from -ing should be prohibited = A가 ~하는 걸 막는 관행을 금지 → 이중 부정 구조 조심"))
# ───────── 7. 4과 ❷ 어법 ─────────
I.append(M('4과 ❷', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "What exactly is e-waste? The term refers to discarded electronic devices and electrical appliances. Due to toxic materials ① " + U('contained') + " in these products, such as lead, e-waste is a serious health and environmental hazard. To make matters worse, the amount of e-waste produced each year ② " + U('is increasing') + " at an alarming rate. In 2021, a total of 57.4 million metric tons of e-waste was generated worldwide, ③ " + U('that') + " was a 37% increase from 2014, the year ④ " + U('when') + " data about e-waste was first collected. Experts predict that by 2030, the amount of e-waste generated annually ⑤ " + U('will have doubled') + " in just 16 years.")),
 list(C), 2,
 "콤마 뒤 계속적 용법에는 관계대명사 that을 쓸 수 없어요 → which",
 ['✔ 물질이 제품에 \'담긴\' → 과거분사 후치 수식', '✔ 주어 the amount(단수) → is increasing', '✘ , that ✘ → , which ⭕ (앞 절 내용을 받음)', '✔ 선행사 the year + 완전한 절 → 관계부사 when', '✔ by 2030(미래 시점까지) → 미래완료'],
 "계속적 용법(, which / , who) — that은 불가 · the amount of(단수) vs a number of(복수)"))
# ───────── 8. 10월 21 → 요약 ─────────
I.append(M('10월 모고 21', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "To see how borrowing and lending changes a person’s worldview, consider what the rate of interest does to people’s perception of time. Imagine you are lending to somebody at an interest rate of 10 percent per year for five years. This rate tells us that the money lent has a cost that reflects the risk of you not being repaid and the opportunity cost of not spending that money yourself. The longer the term of the loan, the higher the chance you won’t be paid back because it is further into the future — which by definition is unknowable — and the longer you will have to wait before spending the money yourself. In order to make this worthwhile for the lender, money has to have a price — a cost to the borrower and income to the lender. This price factors in the value of time.")) +
 BOX("→ An interest rate reflects the (A) ________ of time, rewarding lenders both for the risk of not being repaid and for (B) ________ the chance to spend the money themselves."),
 ['cost – seizing', 'speed – forgoing', 'value – seizing', 'speed – wasting', 'value – forgoing'], 4,
 "이자율 = 돌려받지 못할 위험 + 그 돈을 직접 쓰지 못하는 기회비용(the opportunity cost of not spending) → 시간의 '가치'를 반영, 쓸 기회를 '포기한' 대가",
 ['✘ (B) seize(잡다) — 쓰지 못하는 것과 반대', '✘ 속도 이야기 아님', '✘ (B) 반대', '✘ (A)(B) 모두 무관', '✔ This price factors in the value of time / forgo = 포기하다(= not spending)'],
 "opportunity cost(기회비용) = 다른 걸 하지 못해 포기한 가치"))
# ───────── 9. 10월 22 → 무관한 문장 ─────────
I.append(M('10월 모고 22', '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?', BOX(P(
 "Social and environmental responsibility has become an increasingly important ethical consideration for content creators. ① As global awareness of social, environmental, and sustainability issues grows, many content creators are being called upon to consider the broader impact of their work. ② This includes addressing topics such as climate change, social justice, and ethical consumerism in their content. ③ Many content creators earn most of their income from advertisements placed before their videos. ④ Content creators have a platform that can influence their audience’s attitudes and behaviors, and they have a responsibility to use that platform for positive change. ⑤ For example, promoting environmentally sustainable products or supporting causes related to equality and justice can help raise awareness and drive meaningful social impact.")),
 list(C), 2,
 "글 전체 = 콘텐츠 제작자의 사회적·환경적 책임. ③ 광고 수입 이야기는 책임과 관계없음",
 ['✔ 더 넓은 영향을 고려하라는 요구', '✔ This = 더 넓은 영향 고려 → 기후 변화·사회 정의 다루기', '✘ 수입원(광고) 이야기 → 흐름과 무관', '✔ 플랫폼 영향력 → 긍정적 변화에 쓸 책임', '✔ 책임 있는 활동의 예'],
 "원래 요지(22번) 지문 → 무관한 문장. 첫 문장 키워드(responsibility)와 연결되지 않는 문장 찾기"))
# ───────── 10. 10월 23 → 어휘 ─────────
I.append(M('10월 모고 23', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "Research on cephalopod neurobiology suggests that an octopus possesses roughly five hundred million neurons. What makes this system unusual is where many of those neurons are located. More than half are ① " + U('dispersed') + " throughout the arms rather than concentrated entirely in the central brain. Each arm contains networks of nerve cells ② " + U('capable') + " of controlling complex movements and responding to sensory input locally. This means that many actions do not ③ " + U('call for') + " detailed instructions from the brain itself. Instead, the arms function as highly capable extensions of the nervous system that interact with the environment ④ " + U('indirectly') + ". The suckers lining each arm play an important role in this process. These structures provide strong grip but also ⑤ " + U('detect') + " chemical signals on surfaces they contact.")),
 list(C), 3,
 "뇌의 자세한 지시 없이 팔이 스스로 반응 → 환경과 '직접(directly)' 상호작용. indirectly는 반대",
 ['✔ dispersed = distributed(퍼져 있는) — concentrated와 대조', '✔ capable of(~할 수 있는)', '✔ call for = require(필요로 하다) — 4과 어휘 프린트 demand = call for', '✘ indirectly → directly여야 해요', '✔ 화학 신호를 감지'],
 "rather than concentrated(집중되지 않고) · Instead(대신) 같은 대조 신호가 낱말 판단의 열쇠"))
# ───────── 11. 10월 29 → 빈칸 ─────────
I.append(M('10월 모고 29', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "You might think of survival as a race in which a hurdle has to be jumped every year. The early hurdles were once very high, and many people fell before clearing the first few. Demographically, humankind was living close to a state of nature, and nature is extremely ________________________. From only a very small number of figs will even one of many seeds become a fig tree. Almost a quarter of baboons born in the wild die before they are a year old, which is fairly typical for primates. Infant mortality rates for humans in pre-modern agricultural societies were similar to, and sometimes higher than, those of apes.")),
 ['careless with the lives it produces', 'protective of newborn creatures', 'generous in extending lifespans', 'fair to every species equally', 'slow to produce new life'], 0,
 "원문: nature is extremely wasteful of life. 뒤의 예 — 무화과 씨 수많은 것 중 하나만 나무가 됨, 개코원숭이 4분의 1이 첫 해에 죽음 → 생명을 '낭비'함",
 ['✔ careless with lives = wasteful of life', '✘ 새끼를 보호한다면 사망률이 높지 않음', '✘ 수명을 늘려 준다는 내용 없음', '✘ 공평함 이야기 없음', '✘ 씨는 많이 만들어 냄(many seeds)'],
 "빈칸 뒤 예시(figs, baboons)가 빈칸의 뜻을 보여 줘요"))
# ───────── 12. 10월 31 → 어법 ─────────
I.append(M('10월 모고 31', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "A person who lives eighty years lives some twenty-nine thousand days, and the overwhelming majority of the behaviour packed into them ① " + U('runs') + " on settings laid down, most of them, decades earlier and rarely inspected since. This need not ② " + U('to be') + " a hopeless thought. In one light it is a triumph of engineering. If you had to consciously decide every footstep and every fork-grip and every word, you ③ " + U('would never make') + " it out of bed; the deliberate mind is far too slow and too costly to run a whole life in real time, and any creature that tried would be outcompeted by a creature that ④ " + U("didn't") + ". The automation is precisely what frees the captain to come up on deck for the few problems that actually require him. The default is not a flaw in the human design. It is arguably the central feature, the thing that makes a complex life ⑤ " + U('affordable') + " at all.")),
 list(C), 1,
 "조동사 need not 뒤에는 동사원형 → to be ✘ be ⭕",
 ['✔ the majority of + 단수(behaviour) → runs', '✘ need not + 동사원형 (need not be)', '✔ 가정법 과거(If you had to ~, you would ~)', "✔ didn't = didn't try (대동사)", '✔ make + 목적어 + 형용사 보어'],
 "need가 조동사(need not V)일 때 vs 일반동사(don't need to V) 구분"))
# ───────── 13. 10월 32 → 제목 ─────────
I.append(M('10월 모고 32', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "If we understand mass culture as a weakening factor of the cultural ties that unite people to their traditions, mass culture weakens the intermediary institutions in society (e.g. the family or the school), diminishing their role and overlapping these institutions. For example, courts are traditional social institutions and important for the normal and harmonious functioning of collective life. However, when people turn to social networks to put pressure on judicial decisions in certain mediated and politicized processes, this practice is popularized and becomes a habitual form of culture, which is harmful. Justice must not be done in the public square, which today is converted into a virtual dimension, the social networks. In a democratic state of law, the appropriate place to judge and make justice is the court and in a way that is immune to popular pressure.")),
 ['Social Networks: A New Arena for Democratic Justice', 'How Mass Culture Strengthens Family Ties', 'The Long History of Traditional Courts', 'Justice Belongs in Courts, Not on Social Media', 'Why Judges Should Follow Public Opinion'], 3,
 "SNS로 판결에 압력을 넣는 건 해롭다 → 정의는 대중의 압력에서 자유로운 법정에서",
 ['✘ 필자는 SNS 재판을 반대', '✘ 대중문화는 가족 같은 기관을 약화시킴', '✘ 법정의 역사 아님', '✔ the appropriate place ~ is the court / must not be done in the public square(= social networks)', '✘ immune to popular pressure와 반대'],
 "원래 빈칸(32번) 지문 → 제목. must not / the appropriate place 같은 당위 표현이 주제문"))
# ───────── 14. 10월 33 → 삽입 ─────────
I.append(M('10월 모고 33', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX(
 "In earlier views, development was believed to occur mainly during childhood, with adulthood seen as a period of stability and old age as a phase of decline.") + BOX(P(
 "Human development is now increasingly understood as an ongoing, flexible, and evolving process rather than a fixed sequence of stages. At the core of this perspective lies the concept of plasticity. ( ① ) Plasticity refers to the human capacity to change, adapt, and reorganize cognitive, emotional, and behavioural patterns in response to life experiences, environmental demands, and biological changes. It highlights that individuals are not merely passive recipients of development but active agents capable of growth throughout their lives. ( ② ) The concept of plasticity challenges this rigid outlook by emphasizing that development continues across the entire lifespan. ( ③ ) Although the extent of change may vary at different stages, every phase of life allows room for adaptation and transformation. ( ④ ) ( ⑤ )".replace(' ( ④ ) ( ⑤ )', ' ( ④ ) Development, in other words, never truly stops. ( ⑤ )'))),
 list(C), 1,
 "주어진 문장 = 예전의 '굳은' 관점(발달은 어린 시절에만) → 바로 뒤 this rigid outlook(이 경직된 관점)이 그걸 가리킴",
 ['✘ 가소성의 정의가 나오기 전', '✔ 평생 성장 → In earlier views(예전엔) → this rigid outlook을 가소성이 반박', '✘ this rigid outlook이 가리킬 대상이 이미 앞에 있어야 함', '✘ 결론부', '✘ 마무리 문장 뒤'],
 "지시어(this rigid outlook)의 가리키는 대상 = 주어진 문장"))
# ───────── 15. 10월 34 → 요지 ─────────
I.append(M('10월 모고 34', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "Social media has altered business, politics, and friendships, making going viral a household term. The global financial industry links every bank and countless households in every country, making us vulnerable to human error taking place on the other side of the world. As Columbia University strategy professor Rita McGrath explains, years ago most of our institutions were separate and thereby buffered from the effects of errors outside their walls. That is no longer the case. (…) The development of smart systems that communicate autonomously gave rise to an infinite variety of potential breakdowns. This interdependence is a breeding ground for complex failure. Information technology creates new vulnerabilities because interconnectedness instantly spreads the impact of small failures.")),
 ['소셜 미디어는 사람 사이의 우정을 약화시킨다.', '디지털화는 비용을 줄여 기업에 큰 이익이 된다.', '기관들은 외부의 실수로부터 스스로를 보호할 수 있다.', '금융 산업은 개인의 실수에 철저히 대비해야 한다.', '상호 연결성이 커지면서 작은 실패도 즉시 널리 퍼질 수 있다.'], 4,
 "예전엔 기관들이 분리되어 보호받았지만, 이제는 모든 것이 연결되어 작은 실패도 즉시 퍼짐(마지막 문장)",
 ['✘ 우정 약화 이야기 아님', '✘ 비용 감소는 배경일 뿐', '✘ 예전 이야기 — That is no longer the case', '✘ 금융은 예시일 뿐', '✔ interconnectedness instantly spreads the impact of small failures'],
 "원래 빈칸(34번) 지문 → 요지. 정답이 채워진 마지막 문장이 요지"))
# ───────── 16. 10월 35 → 네모 ─────────
I.append(M('10월 모고 35', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Scientific developments and technologies in medical practice have brought us (A) [ <b>enormous</b> / <b>negligible</b> ] progress in the treatment and prevention of infectious diseases. The discovery of penicillin in 1928 by Alexander Fleming, for which he later received the Nobel Prize, was one of the biggest breakthroughs in the battle against infectious diseases. Edward Jenner discovered around 1796 that humans were protected against the deadly smallpox virus after exposure to the cowpox virus, which is (B) [ <b>harmless</b> / <b>lethal</b> ] to humans. (…) For other infectious diseases (for example cholera and malaria), control and hygiene management measures have reduced their burden, while for others treatment therapies turned viral diseases that were deadly into chronic (C) [ <b>manageable</b> / <b>incurable</b> ] diseases.")),
 ['enormous – harmless – manageable', 'enormous – lethal – incurable', 'negligible – harmless – incurable', 'negligible – lethal – manageable', 'enormous – harmless – incurable'], 0,
 "(A) 가장 큰 돌파구들 → '엄청난' 진보 (B) 우두에 노출돼 천연두에서 보호받음 → 우두는 사람에게 '무해한' (C) 치명적이던 병을 '관리 가능한' 만성 질환으로",
 ['✔ enormous – harmless – manageable', '✘ lethal(치명적인) — 노출돼서 보호받으려면 무해해야 / incurable — 치료법의 진보와 반대', '✘ negligible(무시해도 될 정도의) 반대', '✘ (A)(B) 반대', '✘ (C) incurable 반대'],
 "toxic = lethal, hazardous ↔ harmless, innocuous (4과 어휘 프린트) — 모고 네모에도 그대로"))
# ───────── 17. 10월 37 → 빈칸 ─────────
I.append(M('10월 모고 37', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Reappraisal—changing the way one thinks about emotional situations—might present a particularly effective avenue to regulating emotions because it ________________________. Take, for example, someone who is going through a divorce. This is often an adverse event, and yet, it can be construed in different ways. One might view it as an overpowering loss that will mark one's family for life. Alternatively, one might see it as something that is painful but that might lead to positive outcomes in the long run, such as improved relationships. As a result of these different construals, one might feel different emotions. (…) This example illustrates how reappraisal might powerfully transform short-term emotional responses.")),
 ['suppresses emotions before they appear', 'replaces negative events with positive ones', 'helps people avoid adverse situations', 'changes emotions at their very source', 'makes people forget painful memories'], 3,
 "원문: because it transforms emotions at their root. 상황을 다르게 해석(construal)하면 느끼는 감정 자체가 달라짐",
 ['✘ 억누르는 게 아니라 해석을 바꿈', '✘ 사건 자체는 그대로(이혼은 여전히 일어남)', '✘ 피하는 게 아니라 다르게 봄', '✔ change at the source = transform at the root', '✘ 잊게 하는 게 아님'],
 "예시 마무리 문장(how reappraisal might powerfully transform ~ responses)이 빈칸 단서"))
# ───────── 18. 10월 39 → 주제 ─────────
I.append(M('10월 모고 39', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "Like all historians, social historians draw from a variety of primary sources. Social history often emphasizes ordinary people rather than elites. Yet, in most places and times, non-elites lacked access to education and, thus, did not produce substantial amounts of documentation. (…) Because of such biases in the historical record, social historians have to be very creative in their work. Like other historians, social historians analyze textual sources produced by government officials, employers, and other elites. Yet rather than simply take such sources at face value, they read them “against the grain.” So, for example, a social historian will read legal documents not only for the “facts” provided by slaveowners; she will also examine the silences, interruptions, rumors, and other details that offer hints about the enslaved peoples’ attitudes and actions.")),
 ['how social historians creatively uncover the lives of ordinary people', 'why elites produced more documents than ordinary people', 'the role of archives in preserving legal documents', 'the reliability of records kept by governments', 'the educational background of non-elites in history'], 0,
 "기록을 남기지 못한 보통 사람을 연구하려고, 사회사학자는 엘리트의 기록을 '결을 거슬러' 창의적으로 읽는다",
 ['✔ creatively(= very creative) + uncover the lives of ordinary people', '✘ 배경 설명(세부)일 뿐', '✘ 기록 보관소는 세부', '✘ 신뢰성이 주제 아님', '✘ 교육 이야기는 이유 설명일 뿐'],
 "원래 삽입(39번) 지문 → 주제. Because of such biases ~ 뒤가 핵심"))
# ───────── 19. 10월 41~42 → 순서 ─────────
I.append(M('10월 모고 41~42', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', BOX(P(
 "It is crucial to recognize that boredom can give rise to harmful emotions such as depression, despair, and irritation if not adequately addressed.")) + BOX(P(
 "(A) The balance is to not see it as idle time, wasted time, or boredom but rather as a perfect time for self-improvement, self-identification, and positive reflection time. Reflecting, just how lucky are we to be bored?",
 "(B) When we believe that the only way to be happy is by searching for fun activities, then we become dependent on those activities, and negative thoughts and emotions arise. It is suggested that 'Idle time is the devil's workshop' implies that those with too much time on their hands may fill that time with troubling thoughts and behavior.",
 "(C) Boredom doesn't exist in the presence of danger, as it is only an indulgence pastime in a safe zone. In hazardous circumstances, the luxury of boredom is unavailable.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 1,
 "지루함의 위험 → (B) 재미만 찾으면 부정적 감정, 한가한 시간은 악마의 작업장 → (A) 균형: 자기 계발의 시간으로 보기, 지루할 수 있다니 얼마나 행운인가? → (C) 그 이유: 위험할 땐 지루함이 없다(안전할 때만 누리는 사치)",
 ['✘ (A)의 The balance는 앞의 부정적 내용(B) 뒤에', '✔ (B) – (A) – (C)', '✘ (C)는 (A)의 질문(how lucky ~?)에 대한 답', '✘ (C)가 먼저면 주어진 글과 연결 안 됨', '✘ (C)가 먼저 올 수 없음'],
 "질문(how lucky are we to be bored?) → 답(Boredom doesn't exist in danger)의 짝으로 순서 고정"))
# ───────── [20, 논술형 1] 4과 ❹❺ ─────────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "In January 2021, the French government passed a bill that requires that every manufacturer include a “repairability index” on five categories of electronic devices and electrical appliances: smartphones, laptops, washing machines, televisions, and lawn mowers. (가) ____________________________ include such an index on their products. Using a score ranging from 0 to 10, as well as a color-coded system, the index lets consumers see how easily the product can be repaired before they purchase it. (…) The impact of the index, however, is likely to spread far beyond France. We live in a global economy, and any company that wants to sell its appliances on the French market will need to (나) ________________________. If the index is successful, we can anticipate seeing more countries around the world following France's innovative lead.")))
I.append(M('4과 ❺', '위 글의 빈칸 (나)에 들어갈 말로 가장 적절한 것은?', '',
 ['lower its prices below those of French companies', 'open its own repair cafés in France', 'display the repairability score on its products', 'manufacture all of its products inside France', 'stop selling its products in other countries'], 2,
 "원문: label its products according to the repairability index. 프랑스에서 팔려면 외국 회사도 지수를 표시해야 → 영향이 프랑스 밖으로 퍼짐",
 ['✘ 가격 이야기 없음', '✘ 수리 카페는 다른 단락', '✔ display the score = label according to the index', '✘ 생산 장소 무관', '✘ 반대(다른 나라들도 따라올 것)'],
 "label(라벨을 붙이다) = tag, mark — 빈칸 선지는 본문 표현을 바꿔 씀"))
I.append(W('4과 ❹', '위 글의 빈칸 (가)에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[프랑스 정부가 그 법안을 통과시키지 않았더라면, 제조사들은 그러한 지수를 제품에 표시할 필요가 없었을 것이다.]'),
 '조건1. 빈칸 (가)에 들어갈 말을 위 우리말을 참고하여 정확하게 영작할 것. (빈칸 뒤 include ~는 쓰지 말 것)<br>조건2. [보기]의 단어를 모두 이용할 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법을 사용하고, If를 생략한 표현으로 작성할 것.<br>조건5. 14개 단어로 작성할 것. (축약형 쓰지 말 것)<br>[보기] the French government / not / pass / the legislation / manufacturers / would / not / have / to',
 [('', 5, ['Had the French government not passed the legislation, manufacturers would not have had to'], [], True)],
 'Had the French government not passed the legislation, manufacturers would not have had to',
 "핵심 ▶ 과거 사실의 반대 → 가정법 과거완료 If the French government had not passed the legislation(= the bill, 어휘 프린트 legislation), manufacturers would not have had to ~\n· If 생략 → Had + 주어 + not + p.p.: Had the French government not passed the legislation\n· 주절: would not have p.p. + have to의 과거분사 had to → would not have had to\n· 단어 수: Had(1) the(2) French(3) government(4) not(5) passed(6) the(7) legislation(8) manufacturers(9) would(10) not(11) have(12) had(13) to(14)\n채점 ▶ 정확해야 5점 · 표기만 다르면 선생님 확인\n포인트 ▶ Had not 주어 p.p. ✘ / Had 주어 not p.p. ⭕ (not은 주어 뒤)"))
# ───────── 논술형 2. 10월 40 → 어법 4문장 고쳐 쓰기 ─────────
I.append(W('10월 모고 40', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "(A) " + U('Dolphins’ brains have evolved specialized areas dedicating to echolocation, allowing them to process acoustic information more quickly and with less energy.') + " One key adaptation is the structure of the dolphin’s auditory pathway. (B) " + U('The signals from the ears is rapidly transmitted to the auditory cortex, the brain region responsible for processing sound.') + " However, unlike many other mammals, dolphins have a highly specialized auditory cortex with distinct areas dedicated to processing different aspects of echolocation signals. (C) " + U('Some areas may be responsible for analyze the timing of echoes, while others focus on the frequency content or the intensity of the sound.') + " (…) (D) " + U('This parallel processing reduces the cognitive load associated with echolocation, allowing dolphins react quickly to changes in their environment.'))),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['Dolphins’ brains have evolved specialized areas dedicated to echolocation, allowing them to process acoustic information more quickly and with less energy.', "Dolphins' brains have evolved specialized areas dedicated to echolocation, allowing them to process acoustic information more quickly and with less energy."], [], True),
  ('(B)', 1, ['The signals from the ears are rapidly transmitted to the auditory cortex, the brain region responsible for processing sound.'], [], True),
  ('(C)', 1, ['Some areas may be responsible for analyzing the timing of echoes, while others focus on the frequency content or the intensity of the sound.'], [], True),
  ('(D)', 1, ['This parallel processing reduces the cognitive load associated with echolocation, allowing dolphins to react quickly to changes in their environment.'], [], True)],
 '(A) dedicating → dedicated (B) is → are (C) analyze → analyzing (D) react → to react',
 "핵심 ▶ (A) 영역이 반향 위치 측정에 '바쳐진' → 과거분사 dedicated (to + 명사) ⭕\n(B) 주어 The signals(복수) → are ⭕ (from the ears에 속지 않기)\n(C) 전치사 for 뒤 → 동명사 analyzing ⭕\n(D) allow + 목적어 + to부정사 → to react ⭕\n채점 ▶ 문장마다 1점 · 표기만 다르면 선생님 확인\n포인트 ▶ be dedicated to + 명사/-ing · allow/enable/cause + O + to-V"))
# ───────── 논술형 3. 10월 24 → 첫 글자 요약어 ─────────
I.append(W('10월 모고 24', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Consistent though he may be, some of Aristotle's ideas meet us today as strange. He had no difficulty justifying slavery, for example, and in his era, philosophers enjoyed positions of high privilege and influence. Because of their practice of contemplation for the highest human good, philosophers were considered worthy to have all the best things in life. Somehow that assertion seems oddly self-serving. It serves us to remember that every great thinker is of her own time and speaks to a particular audience, and certainly Aristotle is no exception. Human flourishing as he understood it probably would not be nearly as inclusive as we would want it to be today. How he understood right and good is best taken to be an indicator of how the privileged elite of ancient Greek society tended to understand right and good. As a result, for all it does well, it is also deeply flawed.")) +
 BOX("Although Aristotle's thought is (A) " + first('consistent') + ", some of his ideas, such as his (B) " + first('justification') + " of slavery, seem strange today. Like every thinker, he (C) " + first('reflected') + " the views of his own era, so his idea of human flourishing was far less (D) " + first('inclusive') + " than we would want, making his ethics deeply (E) " + first('flawed') + "."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['consistent'], [], False), ('(B)', 1, ['justification'], [], False), ('(C)', 1, ['reflected'], [], False), ('(D)', 1, ['inclusive'], [], False), ('(E)', 1, ['flawed'], [], False)],
 '(A) consistent (B) justification (C) reflected (D) inclusive (E) flawed',
 "핵심 ▶ (A) Consistent though he may be (B) justifying slavery → 소유격 his 뒤 명사 justification (C) 모든 사상가는 자기 시대의 사람 → 그 시대의 관점을 반영했다(과거) reflected (D) not nearly as inclusive as we would want → far less inclusive (E) deeply flawed\n채점 ▶ 칸마다 1점, 철자가 틀리면 0점\n포인트 ▶ 동사 → 명사(justify → justification) · flawed ↔ flawless (3과 어휘 프린트)"))
# ───────── 논술형 4. 10월 36 → 요약문 빈칸(본문 단어 변형) ─────────
I.append(W('10월 모고 36', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "A simple truth that designers must embrace in order to create more effective products and experiences is the fact that we are not the user. We’re much too close to what we build to objectively see it and understand how users will interact with it. The best user interfaces are those that have been shaped by observations of real users and their interactions with them. So how can designers shape their work to be more effective? An incredibly effective way is with usability testing. The goal of this method is to uncover problems in a design, discover existing opportunities, and learn more about the behaviors and preferences of users by asking participants to engage in realistic activities. This technique is effective for understanding how well a design will perform once it is in the hands of real users.")) +
 BOX("Because designers are too (A) ________ to their own products to see them objectively, they should (B) ________ the fact that they are not the user and rely on (C) ________ of real users. Usability testing, in which participants (D) ________ in realistic activities, helps designers (E) ________ problems in their designs."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것. (※칸당 한 단어)',
 [('(A)', 1, ['close'], [], False), ('(B)', 1, ['embrace'], [], False), ('(C)', 1, ['observations'], [], False), ('(D)', 1, ['engage'], [], False), ('(E)', 1, ['uncover', 'discover'], [], False)],
 '(A) close (B) embrace (C) observations (D) engage (E) uncover (또는 discover)',
 "핵심 ▶ (A) We're much too close to what we build (B) A simple truth that designers must embrace (C) shaped by observations of real users (복수) (D) asking participants to engage in realistic activities → 주어 participants(복수) + engage (E) to uncover problems in a design → help + 목적어 + 동사원형 uncover (discover도 정답)\n채점 ▶ 칸마다 1점\n포인트 ▶ too + 형용사 + to-V(너무 ~해서 …할 수 없다) · help O (to) V"))
# ───────── 논술형 5. 3과 ❺ → 배열 영작 ─────────
I.append(W('3과 ❺', '다음 글을 읽고, AV 방식의 결과를 요약한 아래 문장의 빈칸을 조건에 맞게 완성하시오.', BOX(P(
 "Therefore, option A was eliminated, and the 5 council members' votes were redistributed based on their second preferences. As a result, 4 votes for option B (ABC) and 1 for option C (ACB) were added to the total. This meant that option B had 11 total votes, while option C had only 9. As a result, the bake sale would be the winner. Unfortunately, the AV method is not perfect either. It sometimes allows second-preference votes to have a greater influence than first-preference votes. In this case, the bake sale won, but this was mainly due to the second-preference votes it received.")) +
 BOX("In the AV technique, the bake sale's victory ______________________________________."),
 '조건1. 아래 [보기]에 주어진 단어 및 어구들을 모두 한 번씩만 사용할 것. (단어 추가 불가)<br>조건2. 문맥과 어법에 맞게 [보기]에 주어진 단어 중 4개의 형태를 반드시 변형할 것.<br>조건3. 변형 시 to부정사는 사용하지 말 것.<br>조건4. not A but B 구문과 attribute A to B 구문을 활용할 것.<br>조건5. 답안 작성 시 요약문 전체를 쓰지 말고, 빈칸에 들어갈 내용만 기재할 것.<br>[보기] can / be / attribute / not / but / to / to / its / first-preference vote / mainly / the second-preference vote / it / secure',
 [('', 6, ['can be attributed not to its first-preference votes but mainly to the second-preference votes it secured'], [], True)],
 'can be attributed not to its first-preference votes but mainly to the second-preference votes it secured',
 "핵심 ▶ 본문: the bake sale won, but this was mainly due to the second-preference votes it received.\n· attribute A to B(A를 B 탓[덕]으로 돌리다) → 수동태 A can be attributed to B\n· not A but B: not to its first-preference votes / but mainly to the second-preference votes\n· 변형 4개: attribute → attributed, vote → votes(2번), secure → secured(얻다, 어휘 프린트 obtain = secure)\n· the second-preference votes (that) it secured — 목적격 관계대명사 생략\n채점 ▶ 빈칸 전체가 맞아야 6점 · 표기만 다르면 선생님 확인\n포인트 ▶ 1차 시험 논술형 5와 같은 조건(not A but B + attribute A to B, to부정사 금지)"))
check(I, KEY)
