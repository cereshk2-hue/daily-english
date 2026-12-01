# 저동고1 능률(민) 3과 — 2025 2학기 기말 다른 학교 기출을 새 선택지·새 표현으로 다시 만든 문항
from common import *
R = {}
GL = '다음 글을 읽고 물음에 답하시오.'

# ── 창원남산고: 빈칸 (A)(B) + 대화 내용 확인
R['t01'] = G(GL, P(
    'Children around the world learned a bit more about Korean culture when writer Tae Keller published her book <i>When You Trap a Tiger</i> in 2020. Its story starts with a girl who meets a tiger. Her grandmother knows the tiger as well. When her grandmother gets sick, the girl makes a deal with the tiger. Keller’s (A)__________ for her award-winning book was an old folktale that her halmoni (grandmother) used to tell her. It is called “The Sun and the Moon,” and it is about a brother, a sister, and a tiger. Keller wanted to revive the public’s interest in tigers by writing her own book.',
    'How is the tiger related to Korean culture? Long ago, tigers were so (B)__________ in Korea that people often called the country the “Land of Tigers.” It is estimated that tigers lived in Korea for at least 100,000 years. The first appearance of a tiger in Korean culture dates back to the rock art of the Bronze Age. It depicts people hunting various animals, including tigers.'), [
    M('창원남산고 · 3과', '윗글의 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', '',
      ['conflict ‥‥‥ common', 'inspiration ‥‥‥ scarce', 'inspiration ‥‥‥ plentiful', 'criticism ‥‥‥ plentiful', 'regret ‥‥‥ rare'], 2,
      '(A) 할머니가 들려준 옛 설화가 책을 쓰게 한 것 → 영감(inspiration). (B) 사람들이 나라를 ‘호랑이의 땅’이라 부를 만큼 → 호랑이가 많았다(plentiful = abundant).',
      ['conflict(갈등)는 (A)에 안 맞음', '(B) scarce(드문)는 ‘호랑이의 땅’과 반대', '영감 – 많은 ✔', 'criticism(비판)은 (A)에 안 맞음', 'regret(후회)·rare(드문) 둘 다 안 맞음'],
      'so + 형용사 + that ~ : 너무 ~해서 …하다. ‘호랑이의 땅’이라는 결과에서 거꾸로 (B)를 찾아요.'),
    M('창원남산고 · 3과', '윗글을 읽은 두 학생의 대화에서 밑줄 친 ⓐ~ⓔ 중 윗글의 내용과 <u>다른</u> 것은?',
      BOX('A: I just learned that Korea was once known as the “Land of Tigers.”<br>B: Right. ⓐ<u>There were so many tigers that the country got that name.</u><br>A: How long did tigers live there?<br>B: ⓑ<u>Only for about 10,000 years, according to experts.</u><br>A: Oh. And when did tigers first show up in Korean culture?<br>B: ⓒ<u>In rock art from the Bronze Age.</u> ⓓ<u>It shows people hunting animals, including tigers.</u><br>A: What about Tae Keller’s book?<br>B: ⓔ<u>She wanted to bring back people’s interest in tigers.</u>'),
      D5, 1,
      '본문: tigers lived in Korea for at least 100,000 years(적어도 10만 년). ⓑ의 ‘약 1만 년뿐’은 숫자가 틀려요.',
      ['호랑이가 많아서 ‘호랑이의 땅’ → 일치', '10만 년 이상 → 1만 년은 틀림 ✔', '청동기 암각화 → 일치', '사람들이 호랑이 등 여러 동물을 사냥하는 모습 → 일치', 'revive the public’s interest in tigers → 일치'],
      'at least 100,000 years처럼 숫자·기간이 나오면 내용 일치 문제에 그대로 나와요.')])

# ── 창원남산고: 어법 + 문장 삽입 (곶감 설화·쇠퇴와 부활)
R['t02'] = G(GL, P(
    'In one of the Korean folktales, a tiger hears a mother ' + U('ⓐ', 'tell') + ' her crying baby, “Don’t cry. Here’s a gotgam.” Because the baby stops ' + U('ⓑ', 'crying') + ', the tiger mistakenly thinks the gotgam is a very scary creature and runs away. It seems that people at the time had conflicting feelings about tigers. They had respect for tigers’ power and courage. However, they were also scared of tigers because being injured or even killed by tigers was common in the past. They may have made tigers into foolish characters in order to ' + U('ⓒ', 'being') + ' less scared of them.',
    'Tigers in Korea faced a decline in population due to hunting during the Joseon period. ( ① ) They nearly went extinct during the Japanese colonial era. ( ② ) With the disappearance of tigers in Korea, their use as a symbol of the nation faded away. ( ③ ) They were selected as the mascot for both Olympics hosted by Korea. ( ④ ) Hodori was the mascot for the Seoul Summer Olympics in 1988. It was a Siberian tiger, ' + U('ⓓ', 'which') + ' represents courage. ( ⑤ ) The PyeongChang Winter Olympics in 2018 created Soohorang, a white tiger, as its mascot. White tigers are ' + U('ⓔ', 'considered') + ' sacred guardians.'), [
    M('창원남산고 · 3과', '윗글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>어색한</u> 것은?', '', D5, 2,
      'in order to + 동사원형 → in order to be less scared. being(동명사)은 to부정사 자리에 올 수 없어요.',
      ['지각동사 hear + 목적어 + 동사원형 tell ✓', 'stop -ing(~하던 것을 멈추다) crying ✓', 'in order to 뒤엔 동사원형 be ✔', '계속적 용법 관계대명사 which(= and it) ✓', 'White tigers are considered(~로 여겨진다) 수동 ✓'],
      'in order to / so as to 뒤에는 항상 동사원형!'),
    M('창원남산고 · 3과', '윗글의 흐름으로 보아, 다음 문장이 들어가기에 가장 적절한 곳은?',
      BOX('However, their symbolism was revived in modern times.'), list(C), 2,
      '주어진 문장: 하지만(However) 현대에 그 상징성이 되살아났다. → 앞: 상징으로서의 쓰임이 희미해졌다(faded away) / 뒤: 올림픽 마스코트로 뽑혔다(부활의 예).',
      ['①: 사냥으로 감소 → 거의 멸종, 흐름이 자연스러움', '②: 아직 쇠퇴 이야기 중', '③: faded away ↔ revived 대조, 뒤에 마스코트 이야기 ✔', '④: 올림픽 마스코트 설명 중간', '⑤: 호돌이 → 수호랑 예시 사이'],
      'However는 ‘반대 내용’의 경계에 들어가요. 희미해짐(faded away) ↔ 되살아남(revived).')])

# ── 창원남산고: appear의 뜻 (새 문장으로)
R['t03'] = S(M('창원남산고 · 3과', '다음 (A), (B), (C)의 appear와 같은 뜻으로 쓰인 문장을 &lt;보기&gt;에서 있는 대로 골라 바르게 짝지은 것은?',
    BOX('(A) A full moon <u>appeared</u> above the hills.<br>(B) The test <u>appeared</u> to be easy at first.<br>(C) The singer will <u>appear</u> on a talk show tonight.') +
    BOX('&lt;보기&gt;<br>ⓐ My lost ring suddenly appeared under the bed.<br>ⓑ It appears that he forgot about the meeting.<br>ⓒ She appeared in three movies last year.<br>ⓓ The boy appeared nervous before his speech.<br>ⓔ A deer appeared from behind the trees.<br>ⓕ Famous chefs often appear on the cooking program.<br>ⓖ They appear to know each other well.<br>ⓗ Stars began to appear in the night sky.<br>ⓘ He has appeared in many musicals on Broadway.'),
    ['(A) ⓐ, ⓔ　(B) ⓑ, ⓓ, ⓖ, ⓗ　(C) ⓒ, ⓕ, ⓘ', '(A) ⓔ, ⓗ　(B) ⓐ, ⓑ, ⓓ, ⓖ　(C) ⓒ, ⓕ, ⓘ', '(A) ⓐ, ⓔ, ⓗ　(B) ⓑ, ⓖ　(C) ⓒ, ⓓ, ⓕ, ⓘ', '(A) ⓐ, ⓔ, ⓗ　(B) ⓑ, ⓓ, ⓖ　(C) ⓒ, ⓕ, ⓘ', '(A) ⓐ, ⓗ　(B) ⓑ, ⓓ, ⓔ　(C) ⓒ, ⓕ, ⓖ, ⓘ'], 3,
    '(A) 나타나다(보이기 시작하다) (B) ~처럼 보이다(appear to / appear + 형용사 / It appears that) (C) (영화·방송에) 출연하다.',
    ['ⓗ 별이 나타나다 = (A)인데 (B)에 넣음', 'ⓐ 반지가 나타나다 = (A)인데 (B)에 넣음', 'ⓓ appeared nervous = ~처럼 보이다 (B)', 'ⓐⓔⓗ 나타나다 / ⓑⓓⓖ ~처럼 보이다 / ⓒⓕⓘ 출연하다 ✔', 'ⓔ 사슴이 나타나다 = (A), ⓖ appear to = (B)'],
    'appear + to부정사·형용사 → ‘~처럼 보이다’, appear in/on + 영화·방송 → ‘출연하다’, 그 밖에 → ‘나타나다’.'))

# ── 천안불당고: 내용 불일치 (영어 선택지 새로)
R['t04'] = S(M('천안불당고 · 3과', '다음 글의 내용과 일치하지 <u>않는</u> 것은?',
    BOX(P('In the past, tigers were so abundant in Korea that the country was often referred to as the “Land of Tigers.” Tigers are believed to have lived in Korea for at least 100,000 years. The earliest depiction of a tiger in Korean culture can be traced back to Bronze Age rock art, where it is shown alongside other animals being hunted by people. Since then, tigers have appeared in numerous aspects of Korean culture, from legends to art and musical instruments. You may be familiar with Korean folktales featuring tigers, as around forty percent of animal-related folktales in Korea involve tigers.')),
    ['Korea got the name “Land of Tigers” because many tigers once lived there.', 'Tigers can be found only in Korean folktales, not in art or musical instruments.', 'Experts believe tigers lived in Korea for at least 100,000 years.', 'The oldest image of a tiger in Korean culture is found in Bronze Age rock art.', 'About two out of five Korean folktales about animals involve tigers.'], 1,
    'from legends to art and musical instruments: 전설부터 미술·악기까지 여러 분야에 등장 → ‘설화에만 나온다’는 {A}가 틀려요.',
    ['so abundant ~ that … “Land of Tigers” → 일치', '설화뿐 아니라 미술·악기에도 등장 → 불일치 ✔', 'at least 100,000 years → 일치', 'earliest depiction ~ Bronze Age rock art → 일치', 'forty percent = 다섯 중 둘 → 일치'],
    'only, never, all 같은 ‘극단적인 말’이 들어간 선지는 본문과 꼭 대조해 보세요.'))

# ── 천안불당고: 무관한 문장
R['t05'] = S(M('천안불당고 · 3과', '다음 글에서 전체 흐름과 관계<u>없는</u> 문장은?',
    BOX(P('During the Joseon period, the damage caused by tigers was so severe that a special unit was organized to hunt them. ⓐDue to hunting, tigers in Korea suffered a significant decline in numbers. ⓑBy the time of the Japanese colonial era, guns were used to hunt them instead of arrows and spears. ⓒWith the introduction of this new weapon, tigers nearly went extinct. ⓓMany people in Korea suffered greatly during the Japanese colonial era. ⓔAs tigers disappeared from the country, their role as a national symbol gradually faded.')),
    D5, 3,
    '글의 흐름: 호랑이 사냥 → 개체 수 감소 → 총의 도입 → 거의 멸종 → 상징성 약화. ⓓ ‘일제 강점기 사람들의 고통’은 호랑이 이야기에서 벗어나요.',
    ['사냥으로 개체 수 감소 → 흐름 ✓', '총으로 사냥 → 흐름 ✓', '새 무기로 거의 멸종 → 흐름 ✓', '사람들의 고통 → 호랑이와 무관 ✔', '호랑이가 사라지며 상징성 약화 → 흐름 ✓'],
    '무관한 문장은 ‘같은 시대·같은 낱말(Japanese colonial era)’을 써서 그럴듯하게 숨어 있어요. 주제(호랑이)를 놓치지 마세요.'))

# ── 천안불당고: 현대 속 호랑이 내용 일치
R['t06'] = S(M('천안불당고 · 3과', '다음 글의 내용과 일치하는 것은?',
    BOX(P('In modern times, the symbol of the tiger has become important again, especially because it was chosen as the mascot for both Olympics held in Korea. Hodori, a Siberian tiger, was the mascot for the Seoul Summer Olympics in 1988. It represented courage. In 2018, the PyeongChang Winter Olympics had Soohorang, a white tiger, as its mascot. White tigers are considered sacred protectors in Korean culture.',
          'Tigers are also mentioned in the popular K-pop song “Tiger is Coming.” One part of the song is based on a traditional Korean song called “Sugungga.” The song became very popular worldwide, and its video was watched millions of times online.',
          'Today, only a few wild tigers are believed to be living in North Korea. Still, the tiger’s history, stories, and cultural meaning are important to modern Koreans. In 2021, the National Folk Museum of Korea published a book that collects all the stories about tigers in Korea.')),
    ['Hodori, a white tiger, stood for courage at the 1988 Olympics.', '“Tiger is Coming” is a traditional song from the Joseon period.', 'Choosing tigers as Olympic mascots helped bring back their meaning as a Korean symbol.', 'Many wild tigers still live in North Korea today.', 'The museum’s 2021 book was about protecting endangered tigers.'], 2,
    '첫 문장: 두 올림픽의 마스코트로 뽑히면서 호랑이 상징이 다시 중요해졌다 → {A}.',
    ['호돌이는 시베리아 호랑이(백호는 수호랑)', 'K-pop 노래. 일부가 전통 노래 수궁가를 바탕으로 함', '마스코트 선정 → 상징성 부활 ✔', 'only a few(극소수)', '호랑이 이야기를 모두 모은 책'],
    '호돌이 = 시베리아 호랑이 = 용기 / 수호랑 = 백호 = 신성한 수호자. 짝을 바꿔 내는 함정이 많아요.'))

# ── 천안불당고: 어법상 옳은 것 (Keller)
R['t07'] = S(M('천안불당고 · 3과', '다음 글의 밑줄 친 부분 중, 어법상 옳은 것은?',
    BOX(P('Children around the world learned a bit more about Korean culture ' + U('ⓐ', 'which') + ' author Tae Keller published her book <i>When You Trap a Tiger</i> in 2020. Its story starts with a girl who ' + U('ⓑ', 'come') + ' across a tiger. Her grandmother knows the tiger as well. When her grandmother becomes ill, the girl ' + U('ⓒ', 'makes a dealing') + ' with the tiger. Keller’s inspiration for her award-winning book was an old folktale that her halmoni (grandmother) ' + U('ⓓ', 'used to told') + ' her. It is called “The Sun and the Moon,” and it is about a brother, a sister, and a tiger. Keller wanted ' + U('ⓔ', 'to restore') + ' the public’s interest in tigers by writing her own book.')),
    D5, 4,
    'want + to부정사 → wanted to restore ✓. 나머지는 모두 틀린 형태예요.',
    ['뒤에 완전한 문장, ‘~할 때’ → when', '선행사 a girl(단수) → comes', 'make a deal(거래하다) → deal', 'used to + 동사원형 → used to tell', 'wanted to restore ✔'],
    'used to + 동사원형(~하곤 했다) / be used to + -ing(~에 익숙하다)를 구별!'))

# ── 별가람고: 삽입 + 내용 불일치(우리말)
R['t08'] = G(GL, P(
    'How is the tiger related to Korean culture? ( ① ) Long ago, tigers were so abundant in Korea that people often called the country the “Land of Tigers.” ( ② ) It is estimated that tigers lived in Korea for at least 100,000 years. ( ③ ) The first appearance of a tiger in Korean culture dates back to the rock art of the Bronze Age. ( ④ ) Not only in art and musical instruments but also in legends, tigers have appeared in many aspects of Korean culture since then. ( ⑤ )',
    'Over time, their population began to decline due to hunting during the Joseon period, and they nearly went extinct during the Japanese colonial era. With the disappearance of tigers in Korea, their use as a symbol of the nation faded away. However, their symbolism was revived in modern times through their selection as mascots for both Olympics hosted by Korea. Hodori was the mascot for the Seoul Summer Olympics in 1988. It was a Siberian tiger, representing courage. The PyeongChang Winter Olympics in 2018 introduced Soohorang as its mascot, a white tiger considered a sacred guardian.'), [
    M('별가람고 · 3과', '윗글의 흐름으로 보아, 다음 문장이 들어가기에 가장 적절한 곳은?', BOX('It depicts people hunting various animals, including tigers.'), list(C), 3,
      'It = 바로 앞의 the rock art of the Bronze Age. 암각화가 무엇을 그리는지 설명하는 문장이므로 암각화 문장 바로 뒤 ④.',
      ['앞에 It이 가리킬 대상이 없음', '앞 문장은 ‘호랑이의 땅’ 이야기', '앞 문장은 10만 년 이야기', 'It = the rock art → 암각화의 내용 ✔', '그 뒤로 여러 분야에 등장한 이야기가 이미 끝남'],
      '주어진 문장의 대명사(It)가 가리키는 말을 찾으면 자리가 보여요.'),
    M('별가람고 · 3과', '윗글의 내용과 일치하지 <u>않는</u> 것은?', '',
      ['과거 한국은 호랑이가 많아 ‘호랑이의 땅’이라고 불렸다.', '호랑이는 적어도 10만 년 동안 한국에 살았던 것으로 추정된다.', '조선 시대에는 사냥으로 호랑이의 수가 오히려 늘어났다.', '호돌이는 용기를 상징하는 시베리아 호랑이였다.', '수호랑은 신성한 수호자로 여겨지는 백호이다.'], 2,
      'their population began to decline due to hunting during the Joseon period: 조선 시대 사냥으로 수가 ‘줄기’ 시작했어요.',
      ['so abundant ~ “Land of Tigers” → 일치', 'at least 100,000 years → 일치', '감소(decline) → ‘늘어났다’는 불일치 ✔', 'Siberian tiger, representing courage → 일치', 'white tiger considered a sacred guardian → 일치'],
      'decline(감소) ↔ increase(증가). 방향을 뒤집는 함정!')])

# ── 별가람고: 낱말 쓰임
R['t09'] = S(M('별가람고 · 3과', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
    BOX(P('Tigers in Korean folktales are sometimes shown in a ' + U('ⓐ', 'positive') + ' light and sometimes as foolish creatures. For example, in one story, a man rescues a tiger, and in ' + U('ⓑ', 'gratitude') + ', the tiger helps him become wealthy. In another story, a tiger hears a mother tell her crying baby, “Don’t cry. Here’s a gotgam.” Because the baby stops crying, the tiger mistakenly thinks the gotgam is a ' + U('ⓒ', 'terrifying') + ' creature and runs away. It seems that people at the time had ' + U('ⓓ', 'mixed') + ' feelings about tigers. They had respect for tigers’ power and courage. However, they ' + U('ⓔ', 'admired') + ' tigers because being injured or even killed by them was common in the past. So they made tigers into foolish characters in order to be less scared of them.')),
    D5, 4,
    'However 뒤는 앞(존경)과 반대 내용. 다치거나 죽는 일이 흔했으니 → 무서워했다(feared / were scared of). admired(존경했다)는 앞 문장과 같은 말이라 어색해요.',
    ['좋게 그려짐 ↔ 어리석게 그려짐 ✓', '목숨을 구해 준 데 대한 감사 ✓', '곶감을 무서운 존재로 오해 ✓', '존경 + 두려움 = 복합적인 감정 ✓', 'However 뒤에 존경이 또 나옴 → feared ✔'],
    'However·But 바로 뒤 낱말은 앞 내용과 ‘반대’인지 꼭 확인!'))

# ── 별가람고: 순서 (작호도 — 새로 쓴 글)
R['t10'] = S(M('별가람고 · 3과', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
    BOX(P('K-pop has also borrowed tiger images. The song “Tiger Is Coming” gives a fresh twist to the pansori story “Sugungga,” and its video has been watched millions of times around the world.') +
        '<p>(A) Seen this way, jakhodo often shows the tiger as silly to make fun of those in power, while the magpie sits above it as if teasing it or giving it advice.</p>'
        '<p>(B) The song’s success shows that Korea keeps reinventing its cultural symbols, and the trend has spread to global media. In the animated film <i>K-Pop Demon Hunters</i>, a blue tiger and its magpie friend were based on jakhodo, a Korean folk painting of a tiger and a magpie.</p>'
        '<p>(C) Traditionally, Koreans believed that magpies brought good news and that tigers drove away evil and protected the home. For this reason, the painting was popular as a charm for good luck.</p>'
        '<p>(D) Some people also read the painting as satire* about ordinary people and the ruling class: the magpie stands for common people, and the tiger stands for the powerful.</p><p style="text-align:right;font-size:8pt">*satire: 풍자</p>'),
    ['(B) – (A) – (C) – (D)', '(C) – (B) – (D) – (A)', '(C) – (D) – (A) – (B)', '(D) – (B) – (A) – (C)', '(B) – (C) – (D) – (A)'], 4,
    '노래 이야기 → (B) 노래의 인기 + 작호도 처음 소개 → (C) 까치·호랑이의 전통적 의미(the painting) → (D) also: 또 다른 해석(풍자) → (A) Seen this way(이런 해석에 따라) 우스운 호랑이.',
    ['(A)의 Seen this way가 가리키는 해석이 앞에 없음', '(C)의 the painting이 무엇인지 아직 소개 안 됨', '(C)로 시작할 수 없음', '(D)의 also·the painting이 맨 앞에 올 수 없음', '(B) – (C) – (D) – (A) ✔'],
    'the painting, also, Seen this way 같은 ‘연결 고리’가 순서의 열쇠예요. 처음 소개하는 단락(jakhodo, a Korean folk painting)이 먼저!'))

# ── 수원칠보고: her가 가리키는 대상
R['t11'] = S(M('수원칠보고 · 3과', '다음 글의 밑줄 친 her가 가리키는 대상이 나머지 넷과 <u>다른</u> 것은?',
    BOX(P('Children around the world learned a bit more about Korean culture when writer Tae Keller published ' + U('ⓐ', 'her') + ' book <i>When You Trap a Tiger</i> in 2020. Its story starts with a girl who meets a tiger. Her grandmother knows the tiger as well. When ' + U('ⓑ', 'her') + ' grandmother gets sick, the girl makes a deal with the tiger. Keller’s inspiration for ' + U('ⓒ', 'her') + ' award-winning book was an old folktale that ' + U('ⓓ', 'her') + ' halmoni (grandmother) used to tell her. It is called “The Sun and the Moon,” and it is about a brother, a sister, and a tiger. Keller wanted to revive the public’s interest in tigers by writing ' + U('ⓔ', 'her') + ' own book.')),
    D5, 1,
    'ⓑ는 책 속 이야기의 소녀(a girl who meets a tiger)의 할머니 → her = 소녀. 나머지는 모두 작가 Keller.',
    ['Keller의 책', '소녀의 할머니 → 소녀 ✔', 'Keller의 수상작', 'Keller의 할머니(halmoni)', 'Keller 자신의 책'],
    '책 속 인물(소녀·할머니)과 실제 인물(Keller·Keller의 할머니)을 나눠서 읽어요.'))

# ── 수원칠보고: 순서 + 불일치 + 요약 서술형 (같은 지문)
R['t12'] = G('주어진 글 (A)를 읽고 물음에 답하시오.', P(
    '(A) Some of you may have heard Korean folktales featuring tigers. In fact, approximately forty percent of Korean folktales about animals include a tiger. Tigers in Korean folktales are sometimes shown in a positive light and sometimes as foolish creatures. For example, in one story, a tiger helps a human become rich after the human saves the tiger’s life.') +
    '<p>(B) Tigers in Korea faced a decline in population due to hunting during the Joseon period and nearly went extinct during the Japanese colonial era. With the disappearance of tigers in Korea, their use as a symbol of the nation faded away. However, their symbolism was revived in modern times through their selection as the mascot for both Olympics hosted by Korea. Hodori was the mascot for the Seoul Summer Olympics in 1988. It was a Siberian tiger, which represents courage. The PyeongChang Winter Olympics in 2018 created Soohorang, a white tiger, as its mascot. White tigers are considered sacred guardians.</p>'
    '<p>(C) Tigers are also mentioned in the K-pop song “Tiger is Coming.” One verse of the song is a reinterpreted version of “Sugungga,” which is a traditional Korean song. The song drew worldwide attention, and its video was viewed millions of times online.</p>'
    '<p>(D) In another story, a tiger hears a mother tell her crying baby, “Don’t cry. Here’s a gotgam.” Because the baby stops crying, the tiger mistakenly thinks the gotgam is a very scary creature and runs away. It seems that people at the time had conflicting feelings about tigers. They had respect for tigers’ power and courage. However, they were also scared of tigers because being injured or even killed by tigers was common in the past. They may have made tigers into foolish characters in order to fear them less.</p>', [
    M('수원칠보고 · 3과', '주어진 글 (A)에 이어질 글의 순서로 가장 적절한 것은?', '',
      ['(B) – (D) – (C)', '(C) – (B) – (D)', '(C) – (D) – (B)', '(D) – (B) – (C)', '(D) – (C) – (B)'], 3,
      '(A) 한 이야기(For example, in one story) → (D) In another story(또 다른 이야기) → (B) 쇠퇴와 올림픽 마스코트로 부활 → (C) also: K-pop 노래에도.',
      ['(B)가 바로 오면 another story가 붕 뜸', '(C)의 also(~에도)가 맨 앞에 올 수 없음', '(C)로 시작할 수 없음', '(D) – (B) – (C) ✔', '(C)가 (B)보다 앞서면 시대 순서가 어긋남'],
      'one story → another story는 짝꿍 표현! also는 앞에 비슷한 예가 나온 뒤에 써요.'),
    M('수원칠보고 · 3과', '윗글의 내용과 일치하지 <u>않는</u> 것은?', '',
      ['수호랑은 용기를 상징하는 시베리아 호랑이를 본뜬 것이다.', '한국 동물 설화의 약 40%에 호랑이가 나온다.', '호랑이는 K-pop 노래에도 언급된다.', '조선 시대에 사냥으로 호랑이의 수가 줄었다.', '곶감을 무서운 존재로 오해한 호랑이 이야기가 있다.'], 0,
      '시베리아 호랑이(용기)는 1988 서울 올림픽의 호돌이. 수호랑은 백호(신성한 수호자).',
      ['수호랑 = 백호 → 불일치 ✔', 'approximately forty percent → 일치', '“Tiger is Coming” → 일치', 'decline due to hunting during the Joseon period → 일치', 'gotgam 이야기 → 일치'],
      '마스코트 짝: 호돌이(1988·시베리아·용기) / 수호랑(2018·백호·수호자).'),
    W('수원칠보고 · 3과', '윗글의 내용을 다음과 같이 요약할 때, 빈칸 (A)~(D)에 들어갈 알맞은 말을 윗글에서 찾아 각각 한 단어로 쓰시오.',
      BOX('Korean folktales show tigers in two ways: sometimes they are (A)__________ for their power and courage, and sometimes they are made into foolish characters to reduce people’s (B)__________ of them. After tigers became almost (C)__________ because of hunting, their symbolism came back through Olympic mascots. Tigers also appear in a K-pop song that (D)__________ a traditional Korean song.'),
      '1. 한 칸에 한 단어 &nbsp; 2. 필요하면 어법에 맞게 형태를 바꿀 것',
      [('(A)', 1, ['respected']), ('(B)', 1, ['fear', 'fears']), ('(C)', 1, ['extinct']), ('(D)', 1, ['reinterprets', 'reinterpreted'])],
      '(A) respected (B) fear (C) extinct (D) reinterprets',
      '핵심 ▶ 본문의 낱말을 찾아 자리에 맞게 바꿔요.\n(A) had respect for → 수동태 자리(are ___ for) → respected\n(B) to fear them less → reduce 뒤 명사 자리 → fear\n(C) nearly went extinct → almost extinct\n(D) a reinterpreted version of → 관계절 동사 → reinterprets (과거형 reinterpreted도 정답)\n포인트 ▶ 빈칸 앞뒤 품사(동사·명사·형용사)를 먼저 정하면 형태가 정해져요.')])

# ── 천안청수고: 어법(동사 수일치)
R['t13'] = S(M('천안청수고 · 3과', '다음 글의 밑줄 친 부분 중, 어법상 <u>어색한</u> 것은?',
    BOX(P('How is the tiger related to Korean culture? Long ago, tigers were so abundant in Korea ' + U('ⓐ', 'that') + ' people often called the country the “Land of Tigers.” It is estimated that tigers ' + U('ⓑ', 'lived') + ' in Korea for at least 100,000 years. The first appearance of a tiger in Korean culture ' + U('ⓒ', 'date') + ' back to the rock art of the Bronze Age. It depicts people ' + U('ⓓ', 'hunting') + ' various animals, including tigers. Since then, tigers ' + U('ⓔ', 'have appeared') + ' in many aspects of Korean culture, from legends to art and musical instruments.')),
    D5, 2,
    '주어는 The first appearance(단수). of a tiger in Korean culture는 꾸며 주는 말 → dates back.',
    ['so ~ that 구문 ✓', '과거의 일 → lived ✓', '단수 주어 appearance → dates ✔', 'depict + 목적어 + -ing(~하는 모습을 그리다) ✓', 'Since then + 현재완료 ✓'],
    '주어와 동사 사이에 전치사구가 끼면 ‘진짜 주어’를 찾으세요. date back to = ~로 거슬러 올라가다.'))

# ── 천안청수고: as well / used to 바꿔 쓰기
R['t14'] = S(M('천안청수고 · 3과', '다음 글의 밑줄 친 (A), (B)를 같은 의미로 바꿔 쓸 때 가장 적절한 것은?',
    BOX(P('Children around the world learned a bit more about Korean culture when writer Tae Keller published her book <i>When You Trap a Tiger</i> in 2020. Its story starts with a girl who meets a tiger. Her grandmother knows the tiger (A)<u>as well</u>. When her grandmother gets sick, the girl makes a deal with the tiger. Keller’s inspiration for her award-winning book was an old folktale that her halmoni (grandmother) (B)<u>used to</u> tell her.')),
    ['either ‥‥‥ would', 'well ‥‥‥ would', 'too ‥‥‥ was used to', 'too ‥‥‥ would', 'well ‥‥‥ got used to'], 3,
    '(A) as well = too(~도, 역시, 긍정문 끝) (B) used to + 동사원형(~하곤 했다) = would + 동사원형(과거의 반복된 행동).',
    ['either는 부정문 끝에 씀', 'well 혼자는 ‘잘’이라는 뜻', 'be used to + -ing = ~에 익숙하다', 'too – would ✔', 'get used to = ~에 익숙해지다'],
    '과거의 습관: used to = would(동작). 상태(있었다)는 used to만 가능해요.'))

# ── 천안청수고: 글의 목적
R['t15'] = S(M('천안청수고 · 3과', '다음 글의 목적으로 가장 적절한 것은?',
    BOX(P('Tigers are also mentioned in the K-pop song “Tiger is Coming.” One verse of the song is a reinterpreted version of “Sugungga,” which is a traditional Korean song. The song drew worldwide attention, and its video was viewed millions of times online. These days, only a few wild tigers have been reported to be living in North Korea. However, the history, stories, and cultural meaning of tigers still have a place among modern Korean people. Who can deny that the tiger is a symbol of Korea? In 2021, the National Folk Museum of Korea published a book that collects all the stories about tigers in Korea. How about looking for tigers around you now?')),
    ['to compare K-pop songs about different animals', 'to encourage readers to value tigers as a part of Korean culture', 'to explain why wild tigers disappeared from North Korea', 'to argue that more museums should collect folktales', 'to report on the growing number of wild tigers in Asia'], 1,
    '호랑이는 여전히 한국인에게 의미가 있고(still have a place), 한국의 상징이며, 주변의 호랑이를 찾아보라(How about ~?) → 호랑이의 문화적 가치를 느끼게 하려는 글.',
    ['다른 동물 노래 비교 없음', '호랑이를 문화의 일부로 소중히 → ✔', '사라진 이유 설명이 아님', '박물관이 더 모아야 한다는 주장 아님', '야생 호랑이는 극소수'],
    '글의 목적은 마지막의 권유(How about ~ing?)·질문에 잘 드러나요.'))

# ── 청란여고: 빈칸(상징성 회복)
R['t16'] = S(M('청란여고 · 3과', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?',
    BOX(P('Tigers in Korea faced a decline in population due to hunting during the Joseon period and nearly went extinct during the Japanese colonial era. With the disappearance of tigers in Korea, their use as a symbol of the nation faded away. However, ____________________ modern times through their selection as the mascot for both Olympics hosted by Korea. Hodori was the mascot for the Seoul Summer Olympics in 1988. It was a Siberian tiger, which represents courage. The PyeongChang Winter Olympics in 2018 created Soohorang, a white tiger, as its mascot.')),
    ['their importance kept falling during', 'people lost interest in them in', 'their symbolism was brought back in', 'they stayed hidden from people in', 'they continued to vanish in'], 2,
    'However(반전) + 올림픽 마스코트로 뽑혔다 → 상징성이 다시 살아났다(brought back = revived).',
    ['쇠퇴가 계속 → However와 안 맞음', '관심을 잃음 → 마스코트와 반대', '상징성이 되살아남 ✔', '숨겨짐 → 근거 없음', '계속 사라짐 → However와 안 맞음'],
    'faded away(희미해짐) ↔ revived / brought back / reinstated(되살아남).'))

# ── 충현고: 낱말 쓰임 (바꿔 쓴 글)
R['t17'] = S(M('충현고 · 3과', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
    BOX(P('During the Joseon period, hunting caused a decline in the tiger population in Korea, and tigers nearly disappeared during the Japanese colonial era. As a result, the tiger’s symbolic status gradually ' + U('ⓐ', 'weakened') + '. However, the symbolic importance of tigers was brought back in recent times. Hodori, the mascot for the 1988 Seoul Summer Olympics, was a Siberian tiger symbolizing bravery, and Soohorang, the mascot for the 2018 PyeongChang Winter Olympics, was a white tiger. In Korean tradition, the white tiger is seen as a respected ' + U('ⓑ', 'protector') + '.',
          'The image of the tiger has continued to ' + U('ⓒ', 'inspire') + ' Korean culture beyond sports events. The K-pop song “Tiger is Coming” includes a verse that ' + U('ⓓ', 'reinterprets') + ' the traditional Korean song “Sugungga.” Although only a small number of wild tigers are reported to live in North Korea, the history, stories, and cultural meaning of tigers still hold an important place for modern Koreans, and tigers remain a(n) ' + U('ⓔ', 'doubtful') + ' symbol of Korea.')),
    D5, 4,
    '본문: Who can deny that the tiger is a symbol of Korea?(누가 부정하겠는가 = 분명한 상징). doubtful(의심스러운)은 반대 → undeniable(부정할 수 없는)이 알맞아요.',
    ['사라지면서 상징성이 약해짐 ✓', '백호 = 존경받는 수호자 ✓', '스포츠 밖의 문화에도 영감을 줌 ✓', '수궁가를 새롭게 해석 ✓', '여전히 중요한 자리 → ‘의심스러운’ 상징은 모순 ✔'],
    '앞에서 ‘여전히 중요하다’고 했는데 끝 낱말이 반대면 그곳이 답!'))

# ── 충현고: 관계대명사로 두 문장 잇기 (서술형)
R['t18'] = S(W('충현고 · 3과', '다음 두 문장을 &lt;조건&gt;에 맞게 한 문장으로 바꿔 쓰시오.',
    BOX('Lily remembers magical tigers. Her grandmother used to tell stories about those tigers.'),
    '1. 관계대명사를 써서 한 문장으로 &nbsp; 2. 전치사 about을 관계대명사 바로 앞에 둘 것 &nbsp; 3. Lily remembers로 시작',
    [('', 4, ['Lily remembers magical tigers about which her grandmother used to tell stories', 'Lily remembers magical tigers, about which her grandmother used to tell stories', 'Lily remembers the magical tigers about which her grandmother used to tell stories'])],
    'Lily remembers magical tigers about which her grandmother used to tell stories.',
    '핵심 ▶ those tigers = magical tigers → 관계대명사 which. 조건 2에 따라 전치사 about을 앞으로: about which.\n· about that은 쓸 수 없어요(전치사 + that ✗).\n· 전치사를 뒤에 남기는 Lily remembers magical tigers which her grandmother used to tell stories about.도 문법은 맞지만 이 문제의 조건(전치사를 관계대명사 앞에)에는 맞지 않아요.\n포인트 ▶ 전치사 + 관계대명사: 전치사 뒤엔 which/whom만! that·who는 안 돼요.'))

# ── 명일여고: 순서 (설화)
R['t19'] = S(M('명일여고 · 3과', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
    BOX(P('Some of you may have heard Korean folktales featuring tigers.') +
        '<p>(A) In another story, a tiger hears a mother tell her crying baby, “Don’t cry. Here’s a gotgam.” Because the baby stops crying, the tiger mistakenly thinks the gotgam is a very scary creature and runs away. It seems that people at the time had conflicting feelings about tigers. They had respect for tigers’ power and courage.</p>'
        '<p>(B) In fact, approximately forty percent of Korean folktales about animals include a tiger. Tigers in Korean folktales are sometimes shown in a positive light and sometimes as foolish creatures. For example, in one story, a tiger helps a human become rich after the human saves the tiger’s life.</p>'
        '<p>(C) However, they were also scared of tigers because being injured or even killed by tigers was common in the past. They may have made tigers into foolish characters in order to be less scared of them.</p>'),
    ['(A) – (C) – (B)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(B) – (A) – (C)', '(C) – (B) – (A)'], 3,
    '설화 이야기 시작 → (B) In fact 40% + one story → (A) another story + 존경 → (C) However 두려움.',
    ['(A)의 another story가 첫 이야기보다 먼저 나올 수 없음', '(C)의 they·However가 (A)의 존경 뒤에 와야 함', '(C)로 시작할 수 없음', '(B) – (A) – (C) ✔', '(C)로 시작할 수 없음'],
    'In fact(실제로)는 앞 문장을 구체적인 숫자로 받쳐 줘요. respect ↔ However scared 짝!'))

# ── 명일여고: 요약 빈칸 서술형 (단어 변형)
R['t20'] = S(W('명일여고 · 3과', '다음 글을 아래와 같이 요약할 때, 빈칸 (A)~(C)에 들어갈 알맞은 단어를 &lt;조건&gt;에 맞게 쓰시오.',
    BOX(P('Children around the world learned a bit more about Korean culture when writer Tae Keller published her book <i>When You Trap a Tiger</i> in 2020. Its story starts with a girl who meets a tiger. When her grandmother becomes sick, the girl makes a deal with the tiger. Keller’s inspiration for her award-winning book was an old folktale that her halmoni (grandmother) used to tell her. By turning this traditional story into a modern fantasy novel, Keller helped many young readers discover Korean folktales and made many people feel new curiosity about tigers.')) +
    BOX('In 2020, Tae Keller published <i>When You Trap a Tiger</i>, which was (A)__________ by a Korean folktale. The book became popular, (B)__________ many people take a new interest in tigers and (C)__________ many young readers to learn more about Korean folktales.'),
    '1. 한 칸에 한 단어 &nbsp; 2. 윗글에 쓰인 단어를 활용하되 필요하면 형태를 바꿀 것 &nbsp; 3. (A)~(C)에 서로 다른 단어를 쓸 것',
    [('(A)', 1.5, ['inspired']), ('(B)', 1.5, ['making']), ('(C)', 1, ['helping'])],
    '(A) inspired (B) making (C) helping',
    '핵심 ▶ (A) inspiration → 수동태 was ___ by → inspired(영감을 받은)\n(B) made many people feel → 사역동사 make + 목적어 + 동사원형(take), 분사구문이라 -ing → making\n(C) helped many young readers discover → help + 목적어 + to부정사(to learn), 분사구문 → helping\n포인트 ▶ make + O + 동사원형 / help + O + (to) 동사원형. 빈칸 뒤 목적어 다음 동사 모양을 보고 고르세요.'))

# ── 인천연송고: 어법 + 답할 수 없는 질문 (같은 지문)
R['t21'] = G(GL, P('Children around the world ' + U('ⓐ', 'learned') + ' a bit more about Korean culture when writer Tae Keller published her book <i>When You Trap a Tiger</i> in 2020. ' + U('ⓑ', 'Its') + ' story starts with a girl who meets a tiger. Her grandmother knows the tiger as well. When her grandmother gets sick, the girl makes a deal with the tiger. Keller’s inspiration for her award-winning book was an old folktale ' + U('ⓒ', 'what') + ' her halmoni (grandmother) used to tell her. It is ' + U('ⓓ', 'called') + ' “The Sun and the Moon,” and it is about a brother, a sister, and a tiger. Keller wanted to revive the public’s interest in tigers by ' + U('ⓔ', 'writing') + ' her own book.'), [
    M('인천연송고 · 3과', '윗글의 밑줄 친 ⓐ~ⓔ 중, 어법상 <u>어색한</u> 것은?', '', D5, 2,
      '선행사 an old folktale이 있으므로 관계대명사 that/which. what은 선행사를 품은 관계대명사라 앞에 명사가 있으면 못 써요.',
      ['과거의 일 → learned ✓', '책(the book)의 → Its ✓', '선행사가 있으니 what ✗ → that ✔', '“해님 달님”이라고 불린다(수동) ✓', '전치사 by + 동명사 ✓'],
      '명사 + what ✗ / 명사 + that·which ✓'),
    M('인천연송고 · 3과', '윗글을 읽고 답할 수 <u>없는</u> 질문은?', '',
      ['When was Keller’s book published?', 'Who makes a deal with the tiger in Keller’s story?', 'Who used to tell Keller the old folktale?', 'What happens to the brother and sister at the end of “The Sun and the Moon”?', 'Why did Keller write her own book?'], 3,
      '“해님 달님”은 오누이와 호랑이에 관한 이야기라고만 나와요. 결말에 무슨 일이 있는지는 글에 없어요.',
      ['in 2020', 'the girl', 'her halmoni(할머니)', '결말 내용은 글에 없음 ✔', 'to revive the public’s interest in tigers'],
      '‘무엇에 관한 이야기인지’와 ‘무슨 일이 일어나는지’는 달라요.')])

# ── 인천연송고: 어법 (so ~ that)
R['t22'] = S(M('인천연송고 · 3과', '다음 글의 밑줄 친 부분 중, 어법상 <u>어색한</u> 것은?',
    BOX(P('How is the tiger related to Korean culture? Long ago, tigers were ' + U('ⓐ', 'such') + ' abundant in Korea that people often called the country the “Land of Tigers.” It is estimated that tigers lived in Korea for at least 100,000 years. The first appearance of a tiger in Korean culture dates back to the rock art of the Bronze Age. It depicts people ' + U('ⓑ', 'hunting') + ' various animals, including tigers. Since then, tigers ' + U('ⓒ', 'have appeared') + ' in many aspects of Korean culture. In fact, approximately forty percent of Korean folktales about animals ' + U('ⓓ', 'include') + ' a tiger. For example, in one story, a tiger helps a human ' + U('ⓔ', 'to become') + ' rich after the human saves the tiger’s life.')),
    D5, 0,
    '형용사 abundant 하나만 있으므로 so + 형용사 + that. such는 such + (a/an) + 형용사 + 명사 + that.',
    ['such abundant ✗ → so abundant ✔', 'depict + O + -ing ✓', 'Since then + 현재완료 ✓', '주어 folktales(복수) → include ✓', 'help + O + (to) 동사원형 → to become도 가능 ✓'],
    'so + 형/부 + that / such + (a) 형 + 명 + that. help 뒤엔 동사원형·to부정사 둘 다 OK!'))

# ── 인천연송고: 내용 일치 (영어)
R['t23'] = S(M('인천연송고 · 3과', '다음 글의 내용과 일치하는 것은?',
    BOX(P('In another story, a tiger hears a mother tell her crying baby, “Don’t cry. Here’s a gotgam.” Because the baby stops crying, the tiger mistakenly thinks the gotgam is a very scary creature and runs away. It seems that people at the time had conflicting feelings about tigers. They had respect for tigers’ power and courage. However, they were also scared of tigers because being injured or even killed by tigers was common in the past. They may have made tigers into foolish characters in order to be less scared of them. Tigers in Korea faced a decline in population due to hunting during the Joseon period and nearly went extinct during the Japanese colonial era.')),
    ['The tiger in the story knew that a gotgam was just food.', 'People in the past felt only respect for tigers.', 'Tiger attacks on people were rare in the past.', 'People may have made tigers look foolish to feel less afraid of them.', 'Tigers increased in number during the Japanese colonial era.'], 3,
    'They may have made tigers into foolish characters in order to be less scared of them → {A}.',
    ['곶감을 무서운 존재로 오해함', '존경 + 두려움(conflicting feelings)', '다치거나 죽는 일이 흔했음(common)', '덜 무서워하려고 어리석게 그림 ✔', '거의 멸종(nearly went extinct)'],
    'may have p.p. = ~했을지도 모른다(과거에 대한 추측).'))

# ── 인천해송고: 어법 개수 + 알맞은 반응 (같은 지문)
R['t24'] = G(GL, P('Children around the world learned a bit more about Korean culture ' + U('ⓐ', 'when writer Tae Keller’s book <i>When You Trap a Tiger</i> was published') + ' in 2020. Its story starts with a girl who meets a tiger. When her grandmother gets sick, the girl makes a deal with the tiger. ' + U('ⓑ', 'Keller’s inspiration for one of her award-winning books') + ' was an old folktale that ' + U('ⓒ', 'her halmoni (grandmother) used to telling her') + '. It is called “The Sun and the Moon,” and it is about a brother, a sister, and a tiger. ' + U('ⓓ', 'Keller wanted the public’s interest in tigers revived') + ' through her own book.',
    'How is the tiger related to Korean culture? Long ago, ' + U('ⓔ', 'tigers were in such abundance that the country called the “Land of Tigers.”') + ' It is estimated that tigers lived in Korea for at least 100,000 years. The first appearance of a tiger in Korean culture dates back to the rock art of the Bronze Age, ' + U('ⓕ', 'in which people hunting various animals, including tigers, were depicted') + '. Since then, ' + U('ⓖ', 'tigers have long been present in many aspects of Korean culture') + '.'), [
    M('인천해송고 · 3과', '윗글의 밑줄 친 ⓐ~ⓖ 중, 어법상 <u>어색한</u> 것의 개수는?', '', ['2개', '3개', '4개', '5개', '6개'], 0,
      '틀린 것은 ⓒ, ⓔ 두 개. ⓒ used to telling → used to tell / ⓔ 나라가 ‘불린’ 것 → the country was called.',
      ['ⓒ, ⓔ 2개 ✔', 'ⓐ는 책이 출판된(was published) 수동 ✓', 'ⓑ one of + 복수명사 ✓', 'ⓓ want + O + p.p.(관심이 되살려지기를) ✓', 'ⓕ 전치사 + which(그 암각화 안에서), 주어 people … 동사 were depicted ✓ / ⓖ 현재완료 ✓'],
      'call A B(A를 B라고 부르다)의 수동태: A is called B.'),
    M('인천해송고 · 3과', '윗글을 읽고 보인 반응으로 가장 적절한 것은?', '',
      ['Keller seems to have written the book to teach Korean geography.', 'Now I see that folktales have little to do with modern novels.', 'I didn’t know tigers disappeared from Korea before the Bronze Age.', 'It’s meaningful that Keller turned an old folktale into a new story.', 'People in the past must have tried to remove every trace of tigers.'], 3,
      'Keller는 할머니가 들려준 옛 설화에서 영감을 얻어 새 책을 썼어요 → 전통 설화를 현대 이야기로 이었다는 반응이 알맞아요.',
      ['지리 교육 이야기는 없음', '설화가 현대 소설의 영감이 됨 → 반대', '청동기 암각화에 호랑이가 등장 → 반대', '옛 설화 → 새 이야기 ✔', '오히려 문화 곳곳에 호랑이가 남음'],
      '‘반응’ 문제도 결국 내용 일치! 본문 근거가 있는 선지를 고르세요.')])

# ── 인천해송고: 낱말 쓰임
R['t25'] = S(M('인천해송고 · 3과', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
    BOX(P('Tiger populations in Korea ' + U('ⓐ', 'dropped') + ' as people hunted them throughout the Joseon era, and they nearly vanished during the Japanese colonial era. With the ' + U('ⓑ', 'appearance') + ' of tigers in Korea, their use as a symbol of the nation weakened. However, their symbolism was ' + U('ⓒ', 'restored') + ' in modern times through their selection as the mascot for both Olympics hosted by Korea. Tigers were also mentioned in the K-pop song “Tiger is Coming.” One verse of the song drew ' + U('ⓓ', 'inspiration') + ' from a traditional Korean song, “Sugungga.” The song went ' + U('ⓔ', 'viral') + ', earning millions of views worldwide.')),
    D5, 1,
    '호랑이가 거의 사라졌으니 상징성이 약해진 것 → appearance(등장)가 아니라 disappearance(사라짐).',
    ['사냥으로 감소 ✓', '등장 → 사라짐(disappearance)이어야 ✔', 'However 뒤 회복 ✓', '수궁가에서 영감을 얻음 ✓', '수백만 조회 → 크게 퍼짐 ✓'],
    '접두사 dis- 하나로 뜻이 반대가 돼요: appearance ↔ disappearance.'))

# ── 인천해송고: 주제 + 서술형(과거 추측) (같은 지문)
R['t26'] = G(GL, P('Roughly forty percent of Korean folktales about animals feature a tiger. Tigers in Korean folktales are sometimes shown in a positive light and sometimes as foolish creatures. For example, in one story, a tiger helps a human become rich after the human saves the tiger’s life. In another story, a tiger hears a mother say to her crying baby, “Don’t cry. Here’s a gotgam.” When the baby stops crying, the tiger wrongly believes that the gotgam must be a very scary creature, so it runs away. This shows that people ________________________. They admired tigers for their strength and bravery, but they were also afraid of them because tiger attacks were common long ago. People made tigers look foolish in stories to feel less scared of them. Through these stories, people could express both their fear and admiration for tigers in a humorous way.'), [
    M('인천해송고 · 3과', '윗글의 주제로 가장 적절한 것은?', '',
      ['the tiger’s rise as a symbol of modern Korea', 'the power of stories to help children grow', 'the effects of mixed emotions on health', 'two sides of how people saw tigers and the role of folktales', 'the hidden sadness of Koreans in tiger stories'], 3,
      '사람들은 호랑이를 존경하면서도 두려워했고(두 가지 시선), 설화로 그 감정을 유머 있게 표현했다(설화의 역할) → {A}.',
      ['현대 상징 이야기는 없음', '아이들 성장 이야기 아님', '건강 이야기 아님', '존경과 두려움 + 설화의 기능 ✔', '슬픔 이야기 아님'],
      'admired ~ but afraid → ‘두 가지(dual)’ 시선이 주제의 핵심.'),
    W('인천해송고 · 3과', '윗글의 빈칸에 들어갈 말을 &lt;조건&gt;에 맞게 영어로 쓰시오.', BOX('This shows that people ________________________.'),
      '1. &lt;보기&gt;의 단어를 모두 쓰고, 필요하면 형태를 바꾸거나 단어를 더할 것 &nbsp; 2. 과거에 대한 추측(~했을지도 모른다)을 조동사로 나타낼 것 &nbsp; 3. 7단어로 쓸 것<br>&lt;보기&gt; tigers / conflict / feelings / have / about',
      [('', 4, ['may have had conflicting feelings about tigers', 'might have had conflicting feelings about tigers', 'could have had conflicting feelings about tigers'])],
      'may(might) have had conflicting feelings about tigers',
      '핵심 ▶ 과거 추측 = may/might + have + p.p. → may have had. conflict → conflicting(상충하는) 형용사로 feelings 꾸밈.\n· 바로 뒤 문장(존경했지만 두려워하기도 했다)이 conflicting feelings의 근거예요.\n· may/might/could have had 모두 정답. must have had는 ‘틀림없이 ~했다(강한 확신)’라 조건 2와 맞지 않아요.\n포인트 ▶ have + p.p.: had(가지다의 과거분사)를 빠뜨리지 마세요.')])

# ── 충북여고: 주제 / 요지
R['t27'] = S(M('충북여고 · 3과', '다음 글의 주제로 가장 적절한 것은?',
    BOX(P('Some of you may have heard Korean folktales featuring tigers. In fact, approximately forty percent of Korean folktales about animals include a tiger. Tigers in Korean folktales are sometimes shown in a positive light and sometimes as foolish creatures. For example, in one story, a tiger helps a human become rich after the human saves the tiger’s life. In another story, a tiger hears a mother tell her crying baby, “Don’t cry. Here’s a gotgam.” Because the baby stops crying, the tiger mistakenly thinks the gotgam is a very scary creature and runs away. It seems that people at the time had conflicting feelings about tigers. They had respect for tigers’ power and courage. However, they were also scared of tigers because being injured or even killed by tigers was common in the past. They may have made tigers into foolish characters in order to be less scared of them.')),
    ['why the number of tigers fell in Korea', 'the two different images of tigers in Korean folktales', 'the lessons Korean folktales teach children', 'how tigers became a symbol of the Olympics', 'the most popular animal in Asian folktales'], 1,
    '설화 속 호랑이는 좋게도(은혜 갚는 호랑이), 어리석게도(곶감에 놀란 호랑이) 그려지며, 그 까닭은 존경과 두려움이 섞인 감정 → 두 가지 모습.',
    ['개체 수 감소는 이 글에 없음', '설화 속 호랑이의 두 모습 ✔', '교훈 이야기 아님', '올림픽 이야기 없음', '아시아 전체 비교 없음'],
    'sometimes A and sometimes B → ‘두 가지(dual)’가 주제어.'))

R['t28'] = S(M('충북여고 · 3과', '다음 글의 요지로 가장 적절한 것은?',
    BOX(P('Tigers in Korea faced a decline in population due to hunting during the Joseon period and nearly went extinct during the Japanese colonial era. With the disappearance of tigers in Korea, their use as a symbol of the nation faded away. However, their symbolism was revived in modern times through their selection as the mascot for both Olympics hosted by Korea. Hodori was the mascot for the Seoul Summer Olympics in 1988. It was a Siberian tiger, which represents courage. The PyeongChang Winter Olympics in 2018 created Soohorang, a white tiger, as its mascot. White tigers are considered sacred guardians.')),
    ['멸종 위기 동물을 올림픽 마스코트로 정해 보호해야 한다.', '백호는 시베리아 호랑이보다 상징적 의미가 더 크다.', '올림픽 마스코트는 언제나 그 나라의 동물로 정해진다.', '사라져 가던 호랑이의 국가 상징성이 올림픽 마스코트를 통해 되살아났다.', '조선 시대의 호랑이 사냥은 나라를 지키기 위한 것이었다.'], 3,
    '흐름: 사냥으로 감소 → 상징성 약화 → However 올림픽 마스코트로 상징성 부활. However 뒤가 요지.',
    ['보호 주장은 없음', '둘의 크기 비교 없음', '‘언제나’는 근거 없음', '상징성 부활 ✔', '사냥 이유는 나오지 않음'],
    '요지는 However 뒤 문장에 담겨 있는 경우가 많아요.'))

# ── 천안여고: 내용 불일치 + 같은 의미의 conflicting (같은 지문)
R['t29'] = G(GL, P('Some of you may have heard Korean folktales featuring tigers. In fact, approximately forty percent of Korean folktales about animals include a tiger. Tigers in Korean folktales are sometimes shown in a positive light and sometimes as foolish creatures. For example, in one story, a tiger helps a human become rich after the human saves the tiger’s life. In another story, a tiger hears a mother tell her crying baby, “Don’t cry. Here’s a gotgam.” Because the baby stops crying, the tiger mistakenly thinks the gotgam is a very scary creature and runs away. It seems that people at the time had (A)__________ feelings about tigers. They had respect for tigers’ power and courage. However, they were also scared of tigers because being injured or even killed by tigers was common in the past. They may have made tigers into foolish characters in order to be less scared of them.'), [
    M('천안여고 · 3과', '윗글의 내용과 일치하지 <u>않는</u> 것은?', '',
      ['Tigers appear in about 40% of Korean folktales about animals.', 'In one story, a tiger makes a person rich to repay a kindness.', 'The tiger ran away because the baby kept crying.', 'People respected the power and courage of tigers.', 'People probably made tigers silly to ease their fear.'], 2,
      'Because the baby stops crying: 아기가 울음을 ‘그쳐서’ 호랑이가 곶감을 무서운 존재로 오해하고 도망쳤어요.',
      ['approximately forty percent → 일치', '목숨을 구해 준 사람을 부자로 → 일치', '아기가 울음을 그침 → 불일치 ✔', 'respect for tigers’ power and courage → 일치', 'in order to be less scared → 일치'],
      'stop -ing(~하던 것을 멈추다): stops crying = 울음을 그친다.'),
    M('천안여고 · 3과', '윗글의 빈칸 (A)에 들어갈 단어가 같은 의미로 쓰일 수 있는 문장은?', '',
      ['The two reports gave __________ results, so no one knew which was right.', 'Learning a new language is always a __________ task.', 'She is a young artist with a __________ future.', 'The road signs in this town are __________ for tourists.', 'The view from the mountaintop was __________.'], 0,
      '(A) conflicting(서로 상충하는): 존경 + 두려움. {A} 두 보고서의 결과가 서로 엇갈려 누가 맞는지 모른다 → conflicting results.',
      ['서로 엇갈리는 결과 → conflicting ✔', 'challenging(어려운)이 어울림', 'promising(유망한)이 어울림', 'confusing(헷갈리는)이 어울림', 'breathtaking(숨막히게 멋진)이 어울림'],
      'conflicting = 서로 충돌하는, 상반되는 (conflicting feelings / opinions / results).')])

# ── 천안여고: 어법(옳은 것만) + 주제 (같은 지문)
R['t30'] = G(GL, P('Tigers in Korea faced a decline in population due to hunting during the Joseon period and ' + U('ⓐ', 'near') + ' went extinct during the Japanese colonial era. With the disappearance of tigers in Korea, their use as a symbol of the nation ' + U('ⓑ', 'fade') + ' away. However, their symbolism was revived in modern times through their selection as the mascot for both Olympics hosted by Korea. Hodori was the mascot for the Seoul Summer Olympics in 1988. It was a Siberian tiger, which ' + U('ⓒ', 'represents') + ' courage. Tigers are also mentioned in the K-pop song “Tiger is Coming.” One verse of the song is a ' + U('ⓓ', 'reinterpreting') + ' version of “Sugungga,” which is a traditional Korean song. The song drew worldwide attention, and its video ' + U('ⓔ', 'viewed') + ' millions of times online. These days, only a few wild tigers ' + U('ⓕ', 'have been reported') + ' to be living in North Korea. However, the history, stories, and cultural meaning of tigers still ' + U('ⓖ', 'has') + ' a place among modern Korean people.'), [
    M('천안여고 · 3과', '윗글의 밑줄 친 ⓐ~ⓖ 중, 어법상 옳은 것만을 있는 대로 고른 것은?', '',
      ['ⓒ, ⓕ', 'ⓔ, ⓖ', 'ⓐ, ⓓ, ⓔ', 'ⓑ, ⓒ, ⓖ', 'ⓐ, ⓑ, ⓕ'], 0,
      '옳은 것: ⓒ represents(선행사 a Siberian tiger 단수), ⓕ have been reported(호랑이들이 보고된, 현재완료 수동).',
      ['ⓒ, ⓕ ✔', 'ⓔ video가 ‘시청된’ → was viewed / ⓖ 주어 history, stories, and meaning(복수) → have', 'ⓐ 동사 went 꾸밈 → nearly(거의) / ⓓ ‘재해석된’ 버전 → reinterpreted', 'ⓑ 과거 시제 → faded', 'ⓐ, ⓑ 모두 틀림'],
      'near(가까운) / nearly(거의). A, B, and C가 주어면 복수 동사!'),
    M('천안여고 · 3과', '윗글의 주제로 가장 적절한 것은?', '',
      ['the global popularity of K-pop music', 'the way tigers were hunted in the Joseon period', 'the return of the tiger as a Korean symbol in modern times', 'the differences between Siberian and white tigers', 'efforts to protect wild tigers in North Korea'], 2,
      '감소로 희미해진 호랑이의 상징성이 올림픽 마스코트·K-pop 등 현대에 다시 살아났다 → {A}.',
      ['K-pop은 예시 중 하나', '사냥 방법은 나오지 않음', '현대에 되살아난 상징 ✔', '두 호랑이 비교 아님', '보호 노력 이야기 없음'],
      '예시(마스코트, K-pop)를 하나로 묶는 큰 말이 주제예요.')])

# ── 천안여고: 대화 (3과 의사소통)
R['t31'] = S(M('천안여고 · 3과', '다음 대화의 빈칸 (A)~(D)에 들어갈 말을 &lt;보기&gt;에서 골라 순서대로 바르게 배열한 것은?',
    BOX('B: Heeju, you’re back from Germany! How was the exchange program?<br>G: It was great! I learned a lot about German culture.<br>B: (A)__________<br>G: One day, I threw a birthday party for my friend. I thought she’d be happy, but she looked a bit upset.<br>B: (B)__________<br>G: Well, I had the party one day before her real birthday. I found out that’s bad luck in Germany!<br>B: (C)__________ The culture must be really different there!<br>G: Not completely. Germans also take off their shoes when they go into someone’s house!<br>B: (D)__________ I guess there are both similarities and differences.') +
    BOX('&lt;보기&gt;<br>ⓐ Oh, did you get the date wrong?<br>ⓑ Like what?<br>ⓒ I’m surprised that they do that too!<br>ⓓ That must have been embarrassing.'),
    ['ⓐ – ⓑ – ⓓ – ⓒ', 'ⓑ – ⓒ – ⓐ – ⓓ', 'ⓒ – ⓑ – ⓓ – ⓐ', 'ⓐ – ⓒ – ⓑ – ⓓ', 'ⓑ – ⓐ – ⓓ – ⓒ'], 4,
    '(A) 많이 배웠다 → 예를 들면?(Like what?) (B) 친구가 언짢아함 → 날짜를 착각했니? (C) 나쁜 징조라는 걸 알았다 → 당황스러웠겠다 (D) 독일도 신발을 벗는다 → 그것도 같다니 놀랍다.',
    ['(A)에 날짜 착각은 이름', '(B)에 놀랍다는 어색', '(A)에 놀랍다는 어색', '(B)에 놀랍다는 어색', 'ⓑ – ⓐ – ⓓ – ⓒ ✔'],
    'I’m surprised that ~(놀라움 표현) / That must have been ~(과거에 대한 강한 추측).'))

# ── 청원여고: 첫 글자 서술형
R['t32'] = S(W('청원여고 · 3과', '다음 글의 밑줄 친 부분을 근거로, 빈칸에 들어갈 알맞은 말을 주어진 철자로 시작하여 쓰시오.',
    BOX(P('In another story, a tiger hears a mother tell her crying baby, “Don’t cry. Here’s a gotgam.” Because the baby stops crying, the tiger mistakenly thinks the gotgam is a very scary creature and runs away. It seems that people at the time had c__________ f__________ about tigers. <u>They had respect for tigers’ power and courage. However, they were also scared of tigers</u> because being injured or even killed by tigers was common in the past. They may have made tigers into foolish characters in order to be less scared of them.')),
    '1. 두 단어를 쓸 것(c____ f____) &nbsp; 2. 교과서 본문에 쓰인 표현으로 쓸 것',
    [('', 4, ['conflicting feelings', 'conflicting feeling', 'conflicted feelings', 'contradictory feelings', 'contrasting feelings', 'complex feelings', 'complicated feelings'])],
    'conflicting feelings',
    '핵심 ▶ 존경(respect) + 두려움(scared) = 서로 부딪히는 감정 → conflicting feelings(상충되는 감정).\n· 형태: conflict(갈등)의 형용사 conflicting + 복수명사 feelings.\n· 교과서 표현은 conflicting feelings. 뜻이 같은 contradictory / contrasting / complex / complicated feelings도 정답으로 받아요.\n포인트 ▶ 시험에서는 교과서 표현 conflicting feelings로 쓰는 게 가장 안전해요.'))
