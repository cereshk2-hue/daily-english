# 12/8 심학중1(천재 손) 시험 직전 '꼭 보고 갈' 통합 프린트 — 4·5·6과 대화 · 본문 · 문법 · 틀린 문장→바른 문장
from lastlib import *
P = []
P.append(top('심학중1 시험 직전 꼭 보고 갈 프린트 ① 대화문', '4과 권유 · 5과 걱정·위로 · 6과 관심·조언') +
 '<h2>4과 — 음식 권하기 (Would you like ~?)</h2>' + lines(
  ("Would you like some ice cream?", '아이스크림 먹을래?', '대답 Yes, please. → <b>딸기</b>(초콜릿 ✘)'),
  ("Yes, I'll have a kebab.", '케밥 먹을게요', 'I\'ll have ~ = 주문 · 음료는 <b>오렌지 주스</b>(Sure.)'),
  ("I ate rice noodle soup. It had a lot of vegetables and meat.", '쌀국수 — 채소·고기 많음', 'Jane 베트남 여행 — 즐거웠음(It was great)'),
  ("It was good. I went to a baking class on Saturday.", '토요일에 베이킹 수업', 'Jason — <b>토요일</b> · 애플파이 + 초콜릿 쿠키 · 가져와서 권함'),
  ("Today is a traditional Korean holiday, Dano.", '오늘은 단오', 'Clip 지수 — <b>아빠</b>와 수리취떡 · <b>수레바퀴 무늬</b>'),
 ) + '<h2>5과 — 걱정 · 위로 (What\'s the matter? / I\'m worried about ~)</h2>' + lines(
  ("I broke a flower pot in the garden. I'm sorry, Dad.", '화분을 깼어요', '아빠는 화내지 ✘ — Don\'t worry. 같이 청소'),
  ("I'm worried about my dog. He isn't eating a lot these days.", '강아지가 잘 안 먹어 걱정', 'Isaac → I\'m sorry to hear that. · <b>동물 병원</b>'),
  ("Why don't you play with him outside? That can help.", '밖에서 같이 놀아 봐', '남동생 게임 많이 함 → <b>주말에 축구</b>'),
  ("I'm too nervous about tomorrow's basketball game, Eric.", '내일 농구 경기가 너무 긴장돼', 'Bomin — 지난 경기에 공을 많이 놓침 · We all learn from our mistakes.'),
  ("I tell her about my worries and keep her under my pillow.", '걱정을 말하고 베개 밑에', 'Clip 마리아(<b>과테말라</b>) worry doll · 걱정 = 다음 주 캠프 날 <b>날씨</b>'),
 ) + '<h2>6과 — 관심 · 조언 (I\'m interested in ~ / You should ~)</h2>' + lines(
  ("Oh, I'm interested in eco-friendly cars.", '친환경 자동차에 관심 있어', 'Me, too. · Let\'s go see them.'),
  ("Yes, I made them with old jeans and shirts.", '헌 청바지·셔츠로 만듦', '가방 산 것 ✘ · 업사이클링 → 웹사이트'),
  ("You should collect new ideas and learn programming.", '아이디어 모으고 프로그래밍 배워', '앱 디자이너 — What should I do?'),
  ("I'm interested in making movies about nature.", '자연에 관한 영화 만들기에 관심', 'Amy → 영화감독 <b>Linda Han</b> 강연(main hall) · 영화 = <b>사막</b>의 야생 동물'),
  ("I'm interested in forests, so I became a forest ranger.", '숲에 관심 있어서 산림 감시원', 'Clip Jake — 만지지 말 것 · 쓰레기 버리지 말 것'),
 ))
P.append(top("심학중1 시험 직전 꼭 보고 갈 프린트 ② 4과 본문 William's Food Diary", '담양 · 통영 · 제주도 — 날짜 · 장소 · 음식 짝') +
 '<h2>4과 본문 — 세 곳 · 네 음식</h2>' + table(['날짜·장소', '음식', '이 문장은 꼭!', '시험 포인트'], [
  ('7/25<br>담양', '대통밥 · 떡갈비', ("We went to Damyang and visited Jungnogwon, a famous bamboo garden.", "We enjoyed walking in the garden.", "Daetongbap is rice in a bamboo bowl.", "Tteokgalbi, a Korean beef dish, was soft and sweet.", "The dishes really went well together."), '죽녹원 = <b>대나무 정원</b> · 대통밥 = 대나무 그릇의 밥(독특한 대나무 향) · 떡갈비 = <b>소고기</b>, 부드럽고 달콤'),
  ('7/30<br>통영', '충무김밥', ("We visited Tongyeong and went up the mountain by cable car.", "Seeing the blue ocean and the green islands was fantastic!", "There was only rice inside the seaweed.", "Kimchi and spicy squid were on the side.", "Chungmu is an old name for Tongyeong."), '<b>케이블카</b>로 산 · 김 안엔 <b>밥만</b> · 김치·매운 <b>오징어</b>는 옆에 · 충무 = 통영의 <b>옛 이름</b>'),
  ('', '충무김밥 역사', ("Long ago, fishermen in this town started to eat chungmugimbap because it did not go bad quickly.",), '<b>어부들</b> · 이유 = <b>빨리 상하지 않아서</b>'),
  ('8/2<br>제주도', '돔베고기', ("However, we got our energy back thanks to dombegogi.", "First, it was pork on a cutting board, not on a plate.", "Second, the meat was so soft!", "It means a cutting board in Jeju's language."), '더운 날 피곤 → 기운 회복 · <b>돼지고기</b>(소고기 ✘) · <b>도마</b> 위(접시 ✘) · 특별한 <b>생선 소스</b> · 돔베 = 도마'),
 ]) + '<div class="box"><b>4과 문법 위치</b> ① 동명사 주어·목적어: <span class="en"><b>Seeing</b> the blue ocean … <b>was</b> fantastic! / We enjoyed <b>walking</b> …</span> (주어 동명사 → 단수 was) ② 과거 불규칙: went · ate · found · heard · became · got · had ③ 동격 콤마: Jungnogwon<b>, a famous bamboo garden</b> / Tteokgalbi<b>, a Korean beef dish,</b><br><b class="trap">함정</b> 대통밥 = 대나무 <b>그릇</b>의 밥 · 충무김밥 속에 오징어 ✘ · 돔베고기 = 놀라운 점 <b>두 가지</b>(도마 · 부드러움)</div>')
P.append(top('심학중1 시험 직전 꼭 보고 갈 프린트 ③ 5과 El & Jo · 6과 자연에서 일하는 사람들', '이야기 흐름 · 사람 ↔ 직업 ↔ 하는 일') +
 '<h2>5과 본문 — 흐름 3단계</h2>' + table(['장면', '', '이 문장은 꼭!', '시험 포인트'], [
  ('❶ 봄', '달라짐', ("They even watered the plants together in the class because they could not reach the pots alone.", "Jo was taller than El, so Jo could water the plants alone.", "El felt smaller every day."), '반에서 <b>가장 작은</b> 둘 · 혼자 손이 안 닿아 함께 물 줌 → <b>Jo</b>가 커짐 → El은 점점 작아진 기분'),
  ('❷ 마지막 날', '꽃 없는 화분', ("It had the smallest plant with no flowers.", "\"I feel just like you, little plant,\" said El.", "In time, it'll grow and have beautiful flowers.", "\"You can have my zinnia plant,\" Jo said to El, \"I'll be at my grandma's all summer.\""), 'El = 마지막 화분 = <b>과꽃(aster)</b> · Jo는 여름 내내 할머니 댁 → <b>백일홍(zinnia)</b>을 El에게 · 나란히 심기'),
  ('❸ 여름 끝', '반전', ("All summer long, she cared for them.", "On the last day of summer, Jo came to El's house.", "There were flowers on the aster ... and El grew TALLER, TOO!"), 'El의 <b>집 정원</b>(학교 ✘) · 과꽃에 꽃 + <b>El도 키가 큼</b>'),
 ]) + '<div class="box mini"><b>5과 문법 위치</b> 비교·최상: the <b>smallest</b> students / <b>taller</b> than El / felt <b>smaller</b> · 과거 불규칙 grew · felt · ran · took · said · came · 접속사 because / so · <b>심경</b> 작아진 기분(속상) → 확신 없음 → 미소 → 기쁨</div>' +
 '<h2>6과 본문 — 세 사람</h2>' + table(['사람', '직업 · 장소', '이 문장은 꼭!', '시험 포인트'], [
  ('Nari', '해녀 · <b>거제</b>', ("In the morning, I check the tide and the weather.", "I wear a diving suit and swimming glasses to work in the water.", "I don't collect too much seafood.", "I believe that we should care about the ocean."), '아침에 <b>조수·날씨</b> 확인 · 잠수복 + 수경 · 해산물 <b>너무 많이 ✘</b> · 쓰레기 주움'),
  ('Jihan', '수의사 · <b>지리산</b> 야생 동물 보호 센터', ("I take care of sick wild animals in the center and send them back to their homes.", "Also, I often climb the mountain to look after wild animals like bears.", "I think that protecting wild animals is important."), '아픈 동물 돌봄 → 집으로 돌려보냄 · <b>곰</b> · 자기 직업이 자랑스러움'),
  ('Eun', '극지 과학자 · 노르웨이 <b>다산 기지</b>', ("I study the soil, seawater, and ice in the Arctic.", "This ship is stronger than other ships.", "It can break thick ice across the ocean.", "The Arctic Ocean has the answers to the climate crisis."), '토양·바닷물·얼음 연구 · <b>아라온호</b> = 더 튼튼, 두꺼운 얼음 깸 → 바닷물 표본 · 기후 위기의 해답'),
 ]) + '<div class="box mini"><b>6과 문법 위치</b> to부정사 부사적(목적): <b>to work</b> in the water / <b>to look after</b> wild animals / <b>to live</b> together ↔ 명사적: love <b>to work</b> · 접속사 that: I believe <b>that</b> … / I think <b>that</b> … / I hope <b>that</b> … · 동명사 주어: <b>protecting</b> wild animals <b>is</b> important</div>')
P.append(top('심학중1 시험 직전 꼭 보고 갈 프린트 ④ 문법 5가지', '4과 동명사 · 과거 · 5과 비교 · 6과 to부정사 · 접속사') +
 '<div class="two">'
 '<div class="box"><h3>① 동명사 (-ing = ~하는 것)</h3><ul><li>주어 <b>Seeing</b> the ocean <b>was</b> fantastic. → 단수 동사</li><li>목적어 enjoy · finish · stop · keep + <b>-ing</b></li><li>전치사 뒤 -ing: be good at <b>swimming</b> / thank you for <b>helping</b></li><li class="trap">enjoyed to walk ✘ · Seeing … were ✘</li></ul></div>'
 '<div class="box"><h3>② 과거시제 불규칙</h3><ul><li>go–went · eat–ate · find–found · hear–heard · become–became · get–got</li><li>grow–grew · feel–felt · run–ran · take–took · come–came · break–broke · bring–brought</li><li>부정·의문: didn\'t / Did + <b>동사원형</b></li><li class="trap">didn\'t went ✘ · Did you made ✘</li></ul></div>'
 '<div class="box"><h3>③ 비교급 · 최상급</h3><ul><li>A + 비교급 + than B: Jo was <b>taller</b> than El. / stronger than other ships</li><li>the + 최상급 + in/of: the <b>smallest</b> students in the class</li><li>big–bigger · heavy–heavier · good–better–best · 긴 말 more/most</li><li class="trap">more tall ✘ · the most small ✘</li></ul></div>'
 '<div class="box"><h3>④ to부정사 부사적</h3><ul><li><b>목적</b> ~하기 위해: I wear a diving suit to work in the water.</li><li><b>감정 원인</b> ~해서: I\'m happy to see you.</li><li><b>결과</b> ~해서 (결국) …하다: He grew up to be ~</li><li>명사적과 구별: love <b>to work</b>(~하는 것) / started <b>to eat</b></li></ul></div>'
 '<div class="box"><h3>⑤ 접속사</h3><ul><li><b>because</b> + 이유 · <b>so</b> + 결과: because they could not reach / so Jo could water</li><li>think · believe · hope + <b>that</b> + 주어 + 동사</li><li>when · after · before + 주어 + 동사: <b>After</b> we looked around, …</li><li class="trap">because of + 명사 / because + 문장</li></ul></div>'
 '<div class="box"><h3>⑥ 대화 표현 짝 맞추기</h3><ul><li>Would you like ~? → Yes, please. / No, thanks.</li><li>What\'s the matter? → I\'m worried about ~</li><li>걱정 들으면 → I\'m sorry to hear that. / Don\'t worry.</li><li>What should I do? → You should ~ / Why don\'t you ~?</li></ul></div>'
 '</div>')
P.append(top('심학중1 시험 직전 꼭 보고 갈 프린트 ⑤ 틀린 문장 → 바른 문장', '시험 보러 가기 전에 소리 내어 한 번씩') + '<h2>자주 틀리는 문장 — ✘ 보고 ✔로 고쳐 읽기</h2>' + fix([
 ('We enjoyed walk in the garden.', 'We enjoyed <b>walking</b> in the garden.', 'enjoy + -ing'),
 ('Seeing the blue ocean and the green islands were fantastic!', 'Seeing the blue ocean and the green islands <b>was</b> fantastic!', '동명사 주어 = 단수'),
 ('After we look around, we eat two local dishes.', 'After we <b>looked</b> around, we <b>ate</b> two local dishes.', '과거 일기'),
 ('There were only rice inside the seaweed.', 'There <b>was</b> only rice inside the seaweed.', 'rice = 셀 수 없음'),
 ('Fishermen started to eat it because of it did not go bad quickly.', '… <b>because</b> it did not go bad quickly.', 'because + 문장'),
 ('First, it was beef on a plate, not on a cutting board.', 'First, it was <b>pork</b> on a <b>cutting board</b>, not on a plate.', '내용'),
 ('El and Jo were the most small students in the class.', 'El and Jo were the <b>smallest</b> students in the class.', '최상급'),
 ('Jo was more tall than El.', 'Jo was <b>taller</b> than El.', '비교급'),
 ('Jo grows TALLER!', 'Jo <b>grew</b> TALLER!', '과거'),
 ('El didn\'t took the last pot.', 'El <b>took</b> the last pot. / El didn\'t <b>take</b> …', 'didn\'t + 원형'),
 ('I wear a diving suit to working in the water.', 'I wear a diving suit <b>to work</b> in the water.', 'to + 원형'),
 ('I think what protecting wild animals is important.', 'I think <b>that</b> protecting wild animals <b>is</b> important.', '접속사 that · 단수'),
 ('This ship is strong than other ships.', 'This ship is <b>stronger</b> than other ships.', 'than 앞 비교급'),
 ('I love dive and spending time in the beautiful sea.', 'I love <b>diving</b> and spending time in the beautiful sea.', '병렬'),
 ('What\'s the matter? — I\'m sorry to hear that.', '— I\'m worried about tomorrow\'s game.', '질문엔 걱정 말하기'),
 ('Would you like some cookies? — Yes, I would like.', '— Yes, please. / Sure.', '권유 대답'),
]) + '<div class="box"><b>시험장에서 마지막 3가지</b><br>① 4과는 <b>날짜 · 장소 · 음식 · 특징</b> 네 칸 짝 (대통밥=대나무 그릇 / 충무김밥=밥만·어부 / 돔베고기=도마·돼지고기) ② 5과는 <b>누가 커졌나</b>(봄 Jo → 여름 끝 El도), 꽃 이름 aster(El) · zinnia(Jo) ③ 6과는 <b>사람 ↔ 장소 ↔ 하는 일</b>, 그리고 to부정사 목적 vs 명사적</div>')
render(P, '심학중1_시험직전_꼭보고갈_통합프린트', '심학중1 시험 직전 통합 프린트'); print('ok')
