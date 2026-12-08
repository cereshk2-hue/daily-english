# 12/8 중산중1 시험 직전 '꼭 보고 갈' 통합 프린트 — 5·6·7과 대화 · 본문 · 학교 문법 프린트(No.14·9·3) 6가지 · 틀린 문장→바른 문장
from lastlib import *
P = []
P.append(top('중산중1 시험 직전 꼭 보고 갈 프린트 ① 대화문', '5과 금지·허락 · 6과 부탁 · 7과 장래 희망') +
 '<h2>5과 — 금지 · 허락 (May I ~? / must not)</h2>' + lines(
  ("Excuse me, but you must not talk on the phone here.", '여기서 통화하면 안 돼요', '대답 You don\'t have to.(끌 필요 없음) — <b>문자는 OK</b>'),
  ("No, you may not. You must not touch anything in this room.", '안 돼요. 아무것도 만지면 안 돼요', '허락 ✘ = <b>No, you may not.</b>'),
  ("Look at that sign. You must not run inside the museum.", '표지판 봐, 박물관에서 뛰면 안 돼', '영상실은 가도 됨(Of course) + 뛰지 마'),
  ("Only bottled water is OK.", '병에 든 물만 괜찮아요', '음식 ✘ · <b>병에 든 물만</b> OK'),
  ("Yes, you may, but you must not use the flash.", '찍어도 되지만 플래시는 안 돼요', 'Sunflowers by Van Gogh · 이유: 플래시가 그림을 <b>상하게</b> 함 · 다음은 <b>모네</b>'),
 ) + '<div class="box mini"><b class="trap">함정</b> must not(~하면 안 된다, 금지) ↔ <b>don\'t have to</b>(~할 필요 없다) · Yes, you may.(허락) 뒤에 must not이 오면 같은 것을 금지하는 게 아니라 <b>다른 것</b>(플래시)을 금지</div>' +
 '<h2>6과 — 부탁하기 (Can you please ~?)</h2>' + lines(
  ("Excuse me, but can you please close the door? The air conditioner is on.", '문 좀 닫아 줄래요? 에어컨이 켜져 있어요', '바로 닫음(right away)'),
  ("I'm sorry, but we don't use single-use plastic cups inside the café.", '매장 안에선 일회용 컵 안 써요', 'For here(매장) · 플라스틱 컵 요청 <b>거절</b>'),
  ("I'm really sorry, Dad, but I'm late for my class.", '죄송해요, 수업에 늦었어요', '부탁 <b>거절</b> → 아빠는 다른 사람에게'),
  ("Plogging. It means jogging and picking up trash at the same time.", '플로깅 = 조깅 + 쓰레기 줍기', '<b>토요일 오전 10~12시</b> · 알렉스: I\'ll think about it(아직 결정 ✘) · 쓰레기봉투 도와줌'),
 ) + '<h2>7과 — 장래 희망 · 관심 (be interested in)</h2>' + lines(
  ("I want to be a sports reporter.", '스포츠 기자가 되고 싶어', '민수 — <b>모든 종류</b>의 스포츠에 관심'),
  ("Yes, I am. I want to be a world-famous chef in the future!", '세계적인 요리사가 되고 싶어', '데이비드 — 피자·파스타(이탈리아 음식)'),
  ("I'm writing a song with this computer program.", '컴퓨터 프로그램으로 작곡 중', '호진 — 작곡가(songwriter)'),
  ("Thanks. I want to be a fashion designer. I'll make clothes for you someday.", '패션 디자이너가 되고 싶어', '제이콥'),
  ("I'm interested in making airplanes, not flying. I want to be an airplane engineer.", '조종이 아니라 만들기에 관심', '<b>루시 = 엔지니어</b> · 지호 = 조종사 · 먼저 <b>조종</b>, 그다음 만들기'),
 ))
FEST5 = [
 ('Ann<br><span class="ko">방문객</span>', '목격', ("I was looking at the Monalisa, and someone threw a cake at the painting.", "He was standing in front of a wheelchair.", "I'm about 170 cm tall, and he was a little taller than me."), '휠체어 앞의 노인 · 앤보다 <b>조금 더 큼</b>(170↑)'),
 ('Carlos<br><span class="ko">청소부</span>', '추격', ("An old man with gray hair was running away, and something fell off his head.", "It was his wig.", "He was faster than me.", "He was a young man with long brown hair."), '<b>가발</b> · 못 잡음 · 범인이 더 빠름 · 실제는 <b>긴 갈색 머리 젊은이</b>'),
 ('Diego<br><span class="ko">경비원</span>', '현장', ("There was also a wheelchair near the painting, and I found a cake box next to the wheelchair.", "The box was from Camila's Bakery."), '휠체어 옆 케이크 상자 = 카밀라 빵집'),
 ('Camila<br><span class="ko">빵집 주인</span>', '손님', ("He spoke only English.", "We had a lot of different cakes, but he just wanted the smallest one.", "We sold only one cake that day, so I remember him clearly.", "Oh, he had blue eyes."), '<b>영어만</b> · <b>가장 작은</b> 케이크 · 그날 하나만 팔아서 기억 · <b>파란 눈</b>'),
]
P.append(top('중산중1 시험 직전 꼭 보고 갈 프린트 ② 5과 · 6과 본문', 'Who Threw a Cake at the Monalisa? · Zero-Waste Challenge') +
 '<h2>5과 본문 — 증인 넷 → 범인 Larry Johnson</h2>' + table(['증인', '', '이 문장은 꼭!', '시험 포인트'], FEST5) +
 '<div class="box mini"><b>범인 = Larry Johnson</b> (173cm · long, brown · English · blue) — Andres(스페인어도·검은 머리·갈색 눈) · Tim(182cm·초록 눈) · Luca(166cm·짧은 회색·스페인어) ✘<br><b>문법 위치</b> 비교급 a little <b>taller</b> than / <b>faster</b> than · 최상급 the <b>smallest</b> · There <b>were</b> pieces of cake / There <b>was</b> a wheelchair · fell(fall의 과거)</div>' +
 '<h2>6과 본문 — 챌린지 4개</h2>' + table(['사람', '챌린지', '이 문장은 꼭!', '시험 포인트'], [
  ('Olivia', '01 음식물 줄이기', ("There were lots of leftovers, but we brought them home.", "The next day, I made a nice lunch out of them."), '외식 → 남은 음식 집으로 → <b>다음 날 점심</b> · 요리 아이디어는 <b>인터넷</b>'),
  ('Domingo', '02 재사용', ("I learned that reusing is important for zero-waste living.", "So, I decided to fix it and reuse it.", "I'm not very good at sewing, and I don't think that the bag looks perfect."), '새로 사려다 <b>고쳐 씀</b> · 바느질 <b>잘 못함</b> · 완벽하진 않지만 괜찮음'),
  ('Emma', '03 일회용 플라스틱 ✘', ("Instead, I walked to my favorite restaurant with a reusable container and picked up the food.", "I heard that plastic never goes away completely."), '오늘은 배달 ✘ → <b>다회용 용기</b>로 포장 · 플라스틱은 <b>절대</b> 안 사라짐'),
  ('Minsu', '04 재활용', ("I put them into the machine one by one, and I got some points in return.", "Well, I can use them like money."), '플라스틱·유리병 → 기계 → <b>포인트</b>(돈 ✘) · 돈처럼 씀'),
 ]) + '<div class="box mini"><b>6과 문법 위치</b> 접속사 that: I learned <b>that</b> … / I heard <b>that</b> … / I don\'t think <b>that</b> … · to부정사 명사적: I wanted <b>to buy</b> / I decided <b>to fix</b> · 지구는 sicker and sicker(점점 더 아파짐)</div>')
P.append(top("중산중1 시험 직전 꼭 보고 갈 프린트 ③ 7과 본문 Let's Make a Movie!", '영화를 만드는 사람들 · 직업 6개') +
 '<h2>7과 본문 — 누가 무슨 일?</h2>' + table(['사람', '직업', '이 문장은 꼭!', '시험 포인트'], [
  ('Jim Brown', '감독', ("Hi, I'm Jim Brown, the director of Happy Days.", "It's a movie about the friendship between Tom and his dog Max."), '배우 ✘ · 톰과 <b>개</b> 맥스의 우정'),
  ('Anna', 'location manager', ("I'm a location manager, and my job is to find perfect places for shooting.", "Of course, it is not easy, but I love my job."), '촬영 장소 찾기 · 쉽지 <b>않음</b> · 여행·도전 좋아함'),
  ('Peter', '촬영 감독', ("I'm in charge of all the cameras.", "To capture their happy moments, I'm going to use drones."), '모든 카메라 책임 · <b>드론</b>'),
  ('Jennifer', 'animal wrangler', ("I trained and took care of Max for a long time.", "So, I use hand signals to calm him."), '오래 훈련·돌봄 · 사람이 많으면 너무 흥분 → <b>손 신호</b>'),
  ('Emma', 'film editor', ("My work begins after the shooting is over.", "Storytelling skills are important for my job, so I read a lot."), '촬영이 <b>끝난 뒤</b> · 장면 순서 바꾸기·삭제 · 많이 읽음'),
  ('Chris', 'Foley artist', ("I create sound effects in my studio when recording on location is not easy.", "I made that sound with rice and a plastic container."), '현장 녹음 어려울 때 스튜디오 · 파도 소리 = <b>쌀 + 플라스틱 통</b>'),
 ]) + '<div class="box"><b>7과 문법 위치</b> ① to부정사 <b>부사적(목적)</b>: <span class="en">To capture … / to calm him / To create a better story</span> ↔ <b>명사적</b>: <span class="en">my job is to find …</span> — 섞어서 \'쓰임이 다른 것\' 단골<br>② 시간 부사절: <span class="en">My work begins <b>after</b> the shooting is over. / … <b>when</b> recording on location is not easy.</span></div>')
P.append(top('중산중1 시험 직전 꼭 보고 갈 프린트 ④ 학교 문법 프린트 6가지', 'No.14 비교·최상급 · No.9 There is/are · No.3 to부정사·접속사·시간 부사절') +
 '<div class="two">'
 '<div class="box"><h3>① 비교급 · 최상급</h3><ul><li>-er / -est · 긴 말 more / most · heavy → heavier · big → bigger</li><li>불규칙: good·well – <b>better – best</b> / bad – <b>worse – worst</b></li><li>than 앞 = 비교급 · the + 최상급 + in/of</li><li class="trap">more tall ✘ · goodest ✘ · bigest ✘</li></ul></div>'
 '<div class="box"><h3>② There is / There are</h3><ul><li>There <b>is</b> + 단수·셀 수 없는 것(water, cheese) / There <b>are</b> + 복수</li><li>과거 was / were · 의문 Is there ~? → Yes, there is. / No, there isn\'t.</li><li class="trap">There is five members ✘ · No, it isn\'t ✘</li></ul></div>'
 '<div class="box"><h3>③ to부정사 명사적 (~하는 것)</h3><ul><li>주어 To watch dramas <b>is</b> fun.(단수) · 목적어 want/decide/plan/hope <b>to</b> · 보어 My dream is <b>to</b> ~</li><li>to + <b>동사원형</b> · to + 장소 = 전치사(went to Paris)</li><li class="trap">finish·enjoy는 -ing (finish washing)</li></ul></div>'
 '<div class="box"><h3>④ 접속사 that · and</h3><ul><li>think·believe·hear·know·hope + <b>that</b> + 주어 + 동사 (생략 가능)</li><li>that boy / that car / about that = 지시사(접속사 ✘)</li><li>and 앞뒤 같은 모양: playing tennis and <b>drawing</b> pictures</li></ul></div>'
 '<div class="box"><h3>⑤ to부정사 부사적</h3><ul><li><b>목적</b> ~하기 위해: We recycle to reduce waste.</li><li><b>감정의 원인</b> ~해서: I\'m so glad to meet you.</li><li><b>결과</b>: The boy grew up to be a great musician.</li><li>형용사 수식: The quiz is fun to solve. / 형용사적: something to tell</li></ul></div>'
 '<div class="box"><h3>⑥ 시간 부사절 when · before · after</h3><ul><li>미래라도 <b>현재시제</b>: When Amy <b>arrives</b>, we will have dinner.</li><li class="trap">When she will come ✘ · until he will come ✘</li><li>When did ~? = 의문사(언제) / When I feel tired, … = 접속사</li><li>A, and then B = After A, B</li></ul></div>'
 '</div>')
P.append(top('중산중1 시험 직전 꼭 보고 갈 프린트 ⑤ 틀린 문장 → 바른 문장', '시험 보러 가기 전에 소리 내어 한 번씩') + '<h2>자주 틀리는 문장 — ✘ 보고 ✔로 고쳐 읽기</h2>' + fix([
 ('Yes, you may. You must not take pictures.', 'No, you may not. You must not take pictures.', '허락 + 같은 것 금지 = 모순'),
 ("Can you please carry this box? — Yes, I can't.", '— Sure. No problem. / I\'m sorry, but …', 'Yes + 부정 ✘'),
 ('He was fast than me.', 'He was <b>faster</b> than me.', 'than 앞 비교급'),
 ('That movie is the goodest of the year.', 'That movie is the <b>best</b> of the year.', '불규칙'),
 ('Ann is more tall than the man.', 'Ann is <b>taller</b> than the man.', '짧은 말 -er'),
 ("There is five members in Yuna's family.", "There <b>are</b> five members in Yuna's family.", '복수 → are'),
 ('There was pieces of cake all over the painting.', 'There <b>were</b> pieces of cake all over the painting.', 'pieces(복수)'),
 ('To help others bring happiness.', 'To help others <b>brings</b> happiness.', 'to부정사 주어 = 단수'),
 ('My goal is become a doctor.', 'My goal is <b>to become</b> a doctor.', '보어 to부정사'),
 ('Did she finish to wash the dishes?', 'Did she finish <b>washing</b> the dishes?', 'finish + -ing'),
 ('I think what the book is fun.', 'I think <b>that</b> the book is fun.', '접속사 that'),
 ('She is good at playing tennis and draw pictures.', 'She is good at playing tennis and <b>drawing</b> pictures.', '병렬'),
 ('When Amy will arrive, we will have dinner.', 'When Amy <b>arrives</b>, we will have dinner.', '시간 부사절 현재'),
 ('Storytelling skills is important for my job.', 'Storytelling skills <b>are</b> important for my job.', '복수 주어'),
 ('My job are to find perfect places for shooting.', 'My job <b>is</b> to find perfect places for shooting.', '단수 주어'),
 ('He went to the store to buying milk.', 'He went to the store <b>to buy</b> milk.', 'to + 동사원형'),
]) + '<div class="box"><b>시험장에서 마지막 3가지</b><br>① 5과 범인 문제는 <b>키·머리·언어·눈</b> 네 칸을 하나씩 ② 6과는 <b>사람 ↔ 챌린지</b> 짝, 7과는 <b>사람 ↔ 직업 ↔ 하는 일</b> 짝 ③ to부정사 \'쓰임이 다른 것\'은 <b>~하는 것(명사) / ~하기 위해(부사) / ~할(형용사)</b> 셋으로 나눠 보기</div>')
for s in ("Yes, you may, but you must not use the flash.",): chk(s)
render(P, '중산중1_시험직전_꼭보고갈_통합프린트', '중산중1 시험 직전 통합 프린트'); print('ok')
