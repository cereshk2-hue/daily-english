# 12/4 발산중2 시험 세계관 원문판 — 비상(황종배) 7과(대화문 + 본문)·8과(본문). m1shwv/wv.py 복사
# 영어·해석은 앱 데이터(m2-visang-hwang-L7.js) 그대로. 칠할 말이 그 줄에 없거나, 외울 문장이 원문에 없으면 assert. 사용: python3 wv.py 7 | 8
import json, subprocess, html, os, sys
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m2-visang-hwang-L7.js');process.stdout.write(JSON.stringify(window.PKG))"]))
D = {d['id']: d['passage'] for d in P['days']}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from bs8dlg import DX; D.update(DX)   # 12/4 8과 대화문(HWP 자료, 앱엔 아직 없음)
E = lambda s: html.escape(s, quote=False)
def mark(en, hl):
    h = E(en)
    for w, cls in hl:
        x = E(w); assert x in h, (w, en); h = h.replace(x, '<b class="%s">%s</b>' % (cls, x), 1)
    return h
MK = ('❶', '❷', '❸', '❹', '❺', '❻')
L = {}
L['7'] = dict(
 title='7과 Food Brings Us Together', dlg=('v7a', 'v7b'), body=('d1', 'd2'), dsplit='7과 Listen & Number 1',
 HL_C={
  "Have you climbed Hallasan?": [("Have you climbed", 'k')], "No, I haven't. Have you?": [("No, I haven't.", 'k')], "No, but I'm going to go there": [("I'm going to go", 'g')],
  "That's cool. I hope you have": [("I hope you have a great time", 'v')], "What are you going to do this winter?": [("What are you going to do", 'g')],
  "I'm going to travel to Sydney.": [("Have you been there?", 'k')], "No, I haven't. What are your plans": [("No, I haven't.", 'k')],
  "I'm going to visit the Sydney Opera House": [("the Sydney Opera House", 'c')], "Sounds exciting!": [("Sounds exciting!", 'v')],
  "I'm watching Steve Kim's magic show.": [("Have you watched his show before?", 'k')], "Yes, I have. I really like his show.": [("Yes, I have.", 'k')],
  "Look at this card magic.": [("amazing", 'v')], "Yeah, he moves his hands really fast!": [("moves his hands really fast", 'c')],
  "Excuse me, I'd like to sign up": [("I'd like to sign up for", 'v')], "Have you taken a one-day class here before?": [("Have you taken", 'k')],
  "No, this is my first time.": [("this is my first time", 'k')], "I'm interested in experiencing foreign cultures.": [("interested in experiencing", 'g')],
  "Then, we have two Vietnamese culture classes.": [("One is", 'g'), ("the other is", 'g')], "Oh, I'd love to make a Vietnamese hat.": [("I'd love to make", 'v'), ("a Vietnamese hat", 'c')],
  "That's a great choice!": [("a lot of fun", 'v')], "Hi, Susan. I've made some hot dogs": [("I've made", 'g'), ("Would you like some?", 'k')],
  "Actually, I just had gimbap": [("Can I have them later?", 'k')], "Sure. I'll put them in the refrigerator.": [("in the refrigerator", 'c')],
  "Are you making spaghetti, Uncle David?": [("smells really good", 'g')], "Is it really tteokbokki? The sauce is white.": [("The sauce is white.", 'c')],
  "Yes. I've made a creamy one.": [("I've made", 'g'), ("Would you like some?", 'k')], "Okay, I'll try it.": [("I'll try it.", 'k')],
  "I'm so hungry, but it's only 10 a.m.": [("only 10 a.m.", 'c')], "Didn't you eat anything in the morning?": [("Didn't you eat anything", 'g')],
  "No. I woke up late, so I couldn't.": [("so I couldn't", 'g')], "I brought some sandwiches. Would you like some?": [("Would you like some?", 'k')],
  "Oh, that would be great.": [("that would be great", 'k')], "I'm making paella. I'm going to share": [("I'm going to share", 'g')],
  "It's a traditional Spanish rice dish": [("a traditional Spanish rice dish with seafood and vegetables", 'c')], "It smells nice.": [("smells nice", 'g')],
  "Would you like some?": [("Would you like some?", 'k')], "Yes, I'd like some. Wow, it tastes": [("Yes, I'd like some.", 'k'), ("tastes really good", 'g'), ("I'm sure", 'v')],
  "Thanks. I hope so.": [("I hope so.", 'v')]},
 KOK={
  '7과 Listen & Choose 1': "경험 묻기 <b>Have you + p.p. ~?</b> → <b>No, I haven't.</b> · 여자: 이번 주말 삼촌과 한라산에 갈 예정(be going to)",
  '7과 Listen & Choose 2': "겨울 계획: 남자 시드니 여행 → 가족과 오페라하우스 · <b>Have you been there?</b> 가 본 적 있니? → No, I haven't.",
  '7과 Listen & Choose 3': "Steve Kim 마술쇼 · <b>Have you watched ~ before?</b> → <b>Yes, I have.</b> · 카드 마술, 손이 아주 빠름",
  '7과 Watch & Guess': "원데이 클래스 처음(<b>this is my first time</b>) · 외국 문화 체험에 관심 → 베트남 수업 2개(<b>One is ~, the other is ~</b>) → 모자 만들기",
  '7과 Listen & Number 1': "음식 권하기 <b>Would you like some?</b> → 방금 김밥 먹음 → <b>Can I have them later?</b> · 냉장고에 넣어 둠",
  '7과 Listen & Number 2': "스파게티 ✘ → 크림 떡볶이(소스가 하얀색) · <b>I've made</b>(현재완료) · Would you like some? → <b>I'll try it.</b>",
  '7과 Listen & Number 3': "오전 10시인데 배고픔(늦잠 → 아침 못 먹음) · 샌드위치 권함 → <b>That would be great.</b>",
  '7과 Watch & Present': "Lucy: 파에야(해산물·채소 넣은 스페인 전통 쌀 요리) → 내일 학교 친구들과 나눠 먹을 예정 · <b>Yes, I'd like some.</b> · smell / taste + 형용사",
 },
 SUMC=('<tr><th>경험 묻기</th><td><b>Have you (ever) + p.p. ~?</b> → Yes, I have. / No, I haven\'t.</td></tr><tr><th>음식 권하기</th><td><b>Would you like some (~)?</b></td></tr>'
       '<tr><th>수락 / 거절</th><td>Yes, I\'d like some. / That would be great. / I\'ll try it. — No, thanks. / Can I have them later?</td></tr>',
       "Have you <b>been</b> to ~? 가 본 적 있니 (gone ✘) · smell / taste + <b>형용사</b>(good, nice)"),
 SIDE={'Minchan': '한국 · 김장 = 겨울 전 모여 김치 만들기 · 가족과 시간 보내기', 'Emil': '아제르바이잔 · 결혼식 플랫브레드(어깨 위 → 행운) · 공동체가 함께 구움',
       'Vivian': '싱가포르 · 호커 센터 = 거대한 음식 공동체 · 낯선 사람과 친구 되기'},
 HL_R={
  "Today, my family and I are at my grandmother's": [("to do gimjang", 'g')], "It is a Korean cultural tradition to get together": [("It is", 'g'), ("to get together", 'g'), ("before winter comes", 'c')],
  "Gimjang is more than making kimchi.": [("more than making", 'g')], "It's also about spending time with family.": [("spending time with family", 'c')],
  "It is always good to get together.": [("It is always good to get together.", 'g')], "Do you also have any special food traditions?": [("special food traditions", 'v')],
  "We also have this kind of cultural tradition": [("this kind of", 'v')], "Here's a picture from my aunt's wedding.": [("my aunt's wedding", 'c')],
  "Do you see the thing on her shoulder?": [("on her shoulder", 'c')], "It's a flatbread.": [("a flatbread", 'c')], "It is so big that it covers her shoulder.": [("so big that", 'g')],
  "We believe that putting the bread over": [("putting the bread over the shoulder brings", 'g'), ("good luck", 'c')], "A flatbread is made only from": [("is made", 'g'), ("flour, salt, and water", 'c')],
  "We eat this bread at every meal, but we make it bigger": [("make it bigger", 'g'), ("on special days", 'c')], "So, everyone in the community gets together": [("everyone in the community gets", 'g'), ("helps out", 'v')],
  "Baking the bread together makes our community stronger.": [("Baking the bread together makes", 'g'), ("our community stronger", 'g')],
  "Have you heard of hawker centers": [("Have you heard of", 'g')], "Hawkers are people who sell food": [("people who sell food on the street", 'g')],
  "They formed the hawker centers": [("have become", 'g'), ("a huge food community", 'c')], "These centers are so popular that": [("so popular that", 'g'), ("always full of people", 'c')],
  "There are all kinds of food": [("from Chinese noodles to Malaysian curry to Indonesian satay", 'v')], "My friends and I are from different countries.": [("from different countries", 'c')],
  "We all have different food tastes.": [("different food tastes", 'c')], "But at the hawker centers, we can always find": [("something we like", 'g')],
  "Sometimes, we share the tables with strangers": [("share the tables with strangers", 'c'), ("end up becoming", 'g')], "It is fun to enjoy the food with good people.": [("It is fun to enjoy", 'g')],
  "That's why I love this hawker culture.": [("That's why", 'v')]},
 LEG='<b class="c">빨간 밑줄</b> = 나라별 음식 문화 정보, <b class="v">초록</b> = 표현',
 MUST=[
  ("It is a Korean cultural tradition to get together and make a lot of kimchi before winter comes.", [("It is", 'g'), ("to get together", 'g')], "가주어 it ~ 진주어 to부정사"),
  ("It is always good to get together.", [("It is always good to get together", 'g')], "가주어 it"),
  ("It is so big that it covers her shoulder.", [("so big that", 'g')], "so ~ that … 너무 ~해서 …하다"),
  ("We believe that putting the bread over the shoulder brings good luck.", [("putting the bread over the shoulder brings", 'g')], "동명사 주어 + 단수 동사"),
  ("A flatbread is made only from flour, salt, and water.", [("is made", 'g')], "수동태 be made from"),
  ("Baking the bread together makes our community stronger.", [("Baking the bread together makes", 'g'), ("stronger", 'g')], "동명사 주어 · make + 목적어 + 형용사"),
  ("Hawkers are people who sell food on the street.", [("who sell", 'g')], "주격 관계대명사 who"),
  ("They formed the hawker centers and these centers have become a huge food community.", [("have become", 'g')], "현재완료"),
  ("These centers are so popular that they are always full of people.", [("so popular that", 'g')], "so ~ that"),
  ("Sometimes, we share the tables with strangers and end up becoming friends.", [("end up becoming", 'g')], "end up -ing 결국 ~하게 되다"),
  ("It is fun to enjoy the food with good people.", [("It is fun to enjoy", 'g')], "가주어 it"),
 ])
L['8'] = dict(
 title='8과 The Last Wild Race', dlg=('v8a', 'v8b'), body=('d3', 'd4'), dsplit='8과 Listen & Number 2-2',
 HL_C={
  "I can't believe the year is almost over.": [("I can't believe", 'v'), ("almost over", 'v')], "Me, too. But I'm excited about": [("excited about", 'g')],
  "We are coming to school early": [("to prepare for", 'g')], "Yeah, don't forget to bring balloons.": [("don't forget to bring", 'k')], "Don't worry, I won't.": [("I won't.", 'k')],
  "Ms. Park, can my friends and I use": [("can my friends and I use", 'k'), ("the music room", 'c')], "We are going to practice": [("practice for the class musical", 'c')],
  "You can use it, but don't forget to turn off": [("don't forget to turn off the lights", 'k'), ("when you leave", 'g')], "We won't. Thank you, Ms. Park.": [("We won't.", 'k')],
  "I'm going to the library to borrow": [("to borrow", 'g')], "Oh, then can you return these books": [("can you return", 'v')],
  "Don't forget to take your library card.": [("Don't forget to take", 'k'), ("your library card", 'c')], "I won't. Thank you.": [("I won't.", 'k')],
  "Is this your bag for the ski camp": [("the ski camp tomorrow", 'c')], "Yes, Dad. I finished packing.": [("finished packing", 'g')],
  "This is your first ski camp, right?": [("your first ski camp", 'c')], "Yeah, I'm so excited.": [("excited", 'g')], "How's the weather tomorrow?": [("How's the weather", 'v')],
  "It's going to be sunny, so I packed": [("so I packed", 'g')], "Good, and don't forget to put on sunscreen": [("don't forget to put on sunscreen", 'k')],
  "Don't worry, Dad. I won't.": [("I won't.", 'k')], "Welcome to Animal World.": [("Welcome to", 'v')], "Hello. Is it okay to feed the animals?": [("Is it okay to feed", 'k')],
  "Yes, you can feed the rabbits": [("Yes, you can", 'k'), ("at the Rabbit House", 'c')], "You can buy their food at the shop": [("at the shop in the Rabbit House", 'c')],
  "Excuse me, is it okay to eat snacks in the library?": [("is it okay to eat", 'k')], "You can't eat in the study room": [("You can't eat in the study room", 'k'), ("you can eat in the cafe", 'c')],
  "It's on the second floor.": [("on the second floor", 'c'), ("around the corner", 'v')], "Minsu, did you bring your jump rope today?": [("jump rope", 'v')],
  "Is it okay to borrow your jump rope?": [("Is it okay to borrow", 'k'), ("forgot to bring", 'g')], "Sure. But bring it back to me": [("bring it back", 'v'), ("before my P.E. class", 'c')],
  "Dad, there is a tennis match this Friday": [("there is", 'g'), ("this Friday", 'c')], "My favorite player, Sunny Kim. Is it okay to go": [("Is it okay to go and watch", 'k')],
  "Sure. When does it start?": [("When does it start?", 'g')], "It starts at 2 p.m.": [("at 2 p.m.", 'c')], "You know that you need to be quiet": [("You know that", 'g'), ("need to be quiet", 'c')],
  "Sarah, you should clean your room.": [("you should clean", 'v')], "Okay, Dad. I'll clean it after I finish reading": [("after I finish reading", 'g')],
  "Don't forget to open the window before you start.": [("Don't forget to open the window", 'k'), ("before you start", 'g')], "I won't, don't worry.": [("I won't", 'k')],
  "Excuse me, is it okay to have snacks in here?": [("is it okay to have snacks", 'k')], "No, it's not. You can't eat food in here.": [("No, it's not.", 'k')],
  "I see. Then, is it okay to drink water": [("is it okay to drink water", 'k')], "Yes, it's okay.": [("Yes, it's okay.", 'k')]},
 KOK={
  '8과 Listen & Number 1-1': "해야 할 일 알려 주기 <b>Don't forget to + 동사원형</b> → <b>I won't.</b> · 내일 학급 파티 준비 → 풍선 가져오기",
  '8과 Listen & Number 1-2': "허락 구하기 can I ~?(점심시간 음악실) → 학급 뮤지컬 연습 · 나갈 때 <b>불 끄는 것 잊지 마</b> → <b>We won't.</b>",
  '8과 Listen & Number 1-3': "책 빌리러 도서관(to borrow) → 엄마 책 반납 부탁 · <b>Don't forget to take your library card.</b>",
  '8과 Watch & Talk 1': "Kate 첫 스키 캠프 · 짐 다 쌈(finish + -ing) · 맑음 → 선글라스 · <b>don't forget to put on sunscreen</b> → I won't.",
  '8과 Listen & Number 2-1': "허가 요청 <b>Is it okay to + 동사원형?</b> → <b>Yes, you can</b> · 토끼 집에서 먹이 주기, 먹이는 토끼 집 상점",
  '8과 Listen & Number 2-2': "도서관 간식 → 스터디룸 ✘ 카페 ✔(2층, 계단은 모퉁이 돌아서) · 거절 <b>You can't ~</b>",
  '8과 Listen & Number 2-3': "줄넘기 빌려도 돼?(forgot to bring mine) → Sure · 체육 수업 전에 돌려주기(<b>bring it back</b>)",
  '8과 Watch & Talk 2': "금요일 테니스 경기(Sunny Kim) · <b>Is it okay to go and watch it?</b> → Sure · 오후 2시 · 경기 중 조용히(<b>You know that ~, right?</b>)",
  '8과 Wrap Up 1': "방 청소는 책 다 읽은 후 · 시작 전에 <b>창문 열기 잊지 마</b> → I won't.",
  '8과 Wrap Up 2': "간식 ✘(<b>No, it's not.</b>) · 물 ✔(<b>Yes, it's okay.</b>)",
 },
 SUMC=('<tr><th>해야 할 일 알려 주기</th><td><b>Don\'t forget to ~.</b> = Remember to ~. / Make sure to ~. → I won\'t.</td></tr>'
       '<tr><th>허가 요청</th><td><b>Is it okay to ~?</b> = Can[May] I ~? / Do you mind if I ~?</td></tr>'
       '<tr><th>답하기</th><td>Yes, it\'s okay. / Yes, you can. — No, it\'s not okay. / No, you can\'t.</td></tr>',
       "Don't forget to ~.에는 <b>I won't.</b>(= I won't forget) · Is it okay to + <b>동사원형</b>"),
 SEC={'❶': '칠레 남부 파타고니아 · 지구의 마지막 야생 지역 · 전 세계 팀 · 힘 + 팀워크'},
 HEAD={'What Is the Race Like?': '코스 500km 이상 · 매년 바뀜 · 하루 전에 공개 · 걷기·자전거·보트 · 자연 보호(불·쓰레기 ✘)',
       'What Are the Rules of the Race?': '4인 팀 = 남녀 최소 1명씩 · 건강 증명 · 로프·지도·응급 처치 테스트 · 모든 체크포인트 · 먼저 끝낸 팀 승리',
       'Join Us!': '흥미진진 + 의미 있는 여정 · 오늘 등록'},
 HL_R={
  "Do you know what the most challenging race": [("what the most challenging race in the world is", 'g')], "You should join us in Southern Patagonia": [("Southern Patagonia, Chile", 'c')],
  "It is one of the last wild areas on Earth!": [("one of the last wild areas", 'g')], "Every year, many teams from all over the world": [("from all over the world", 'v')],
  "For this race, you need not only strength but also teamwork.": [("not only strength but also teamwork", 'g')],
  "The race course is more than 500 kilometers": [("more than 500 kilometers", 'c'), ("changes every year", 'c')], "Do you know when the teams find out": [("when the teams find out", 'g')],
  "Just a day before the race!": [("Just a day before the race!", 'c')], "During the race, each team goes through": [("each team goes", 'g'), ("by doing", 'g')],
  "They walk on rough ground": [("walk on rough ground", 'c'), ("ride bikes on tough roads", 'c'), ("row boats on rapid water", 'c')], "The race is not just about sports.": [("not just about sports", 'v')],
  "The teams also need to take care of nature.": [("take care of nature", 'c')], "They must not make fires or leave trash": [("must not", 'g'), ("make fires or leave trash behind", 'c')],
  "Everyone should protect the natural": [("Everyone should", 'g')], "To join the event, all teams must follow": [("To join", 'g')],
  "For example, a team of four must have": [("at least one man and one woman", 'c')], "Every member must show that they are healthy.": [("Every member must show", 'g'), ("healthy", 'c')],
  "Also, each team must pass some tests": [("tests that check", 'g'), ("using ropes, reading maps, and giving first aid", 'g')],
  "This is important because the race is very tough": [("because", 'g'), ("be ready for", 'v')], "To finish the race, each team must reach": [("To finish", 'g'), ("reach every checkpoint", 'c')],
  "The first team to finish the race wins.": [("The first team to finish the race wins", 'g')], "Are you ready to experience": [("ready to experience", 'g')],
  "Don't miss out on this amazing adventure!": [("miss out on", 'v')], "This wild journey is not only exciting but also meaningful.": [("not only exciting but also meaningful", 'g')],
  "Sign up today and enjoy moments that will last": [("Sign up", 'v'), ("moments that will last a lifetime", 'g')]},
 LEG='<b class="c">빨간 밑줄</b> = 경주 정보(코스·규칙), <b class="v">초록</b> = 표현',
 MUST=[
  ("Do you know what the most challenging race in the world is?", [("what the most challenging race in the world is", 'g')], "간접의문문 의문사 + 주어 + 동사"),
  ("For this race, you need not only strength but also teamwork.", [("not only strength but also teamwork", 'g')], "not only A but also B"),
  ("It is one of the last wild areas on Earth!", [("one of the last wild areas", 'g')], "one of the + 복수명사"),
  ("Do you know when the teams find out the course for the year?", [("when the teams find out", 'g')], "간접의문문 when + 주어 + 동사"),
  ("During the race, each team goes through the wild by doing different activities.", [("each team goes", 'g'), ("by doing", 'g')], "each + 단수 동사 · by -ing"),
  ("They must not make fires or leave trash behind during the race.", [("must not", 'g')], "must not = 금지"),
  ("To join the event, all teams must follow a few rules.", [("To join", 'g')], "to부정사(목적)"),
  ("Every member must show that they are healthy.", [("Every member must show", 'g')], "every + 단수 · 접속사 that"),
  ("Also, each team must pass some tests that check their skills in using ropes, reading maps, and giving first aid.", [("tests that check", 'g')], "주격 관계대명사 that · 전치사 + 동명사"),
  ("The first team to finish the race wins.", [("to finish", 'g'), ("wins", 'g')], "to부정사(형용사적) · 주어 team → wins"),
  ("This wild journey is not only exciting but also meaningful.", [("not only exciting but also meaningful", 'g')], "not only A but also B"),
 ])
L['ex'] = dict(
 title='외부지문 1~4 (발산중 프린트)', dlg=(), body=('ex1', 'ex2', 'ex3', 'ex4'), split='Reading Material 3 · 외부지문 (발산중 프린트)', mustpage=True,
 SEC={'Reading Material 1 · 나라별 대화 방식 (스포츠 비유)': '일본 = 볼링(차례를 기다림, 끼어들지 않음) · 미국 = 농구(머뭇거리면 끼어듦) · 이탈리아 = 럭비(손짓, 자주 끊음 = 관심의 표시)',
      'Reading Material 2 · 우주 비행사의 사인 보험': '1960년대 우주 = 매우 위험 · 보험사가 생명 보험 거절 → 사인을 친구에게 → 발사일 소인 → 가족에게(사인 형태의 보험) · 무사 귀환'},
 HEAD={'The Great Bear and the Little Bear': '칼리스토(사냥 여신 도우미) + 제우스 → 아르카스 · 제우스 아내가 곰으로 → 아들이 쏘려 함 → 제우스가 둘 다 하늘에',
       'Lady Jane Grey, the Nine-Day Queen': '헨리 8세 이혼 → 개신교 국가 · 에드워드 6세(15세 사망) → 개신교도 제인 지명 · 가톨릭 메리가 군대 → 9일 만에 폐위 · 17세 처형'},
 HL_R={
  "Every country has its own unique": [("its own unique conversation style", 'c')], "You can compare the different styles to sports.": [("compare the different styles to sports", 'v')],
  "Japanese conversations are like bowling.": [("like bowling", 'c')], "Each person waits for their turn": [("Each person waits", 'g'), ("just like", 'v')],
  "Even if there are long pauses": [("Even if", 'g'), ("never break in", 'c')], "On the other hand, American conversations": [("On the other hand", 'v'), ("like basketball", 'c')],
  "When someone hesitates, another person interrupts.": [("When someone hesitates", 'g'), ("interrupts", 'c')], "It's like when basketball players steal": [("steal the ball", 'v')],
  "Italian conversations are like rugby.": [("like rugby", 'c')], "Just like rugby players, Italians use": [("use a lot of hand gestures", 'c'), ("interrupt others frequently", 'c')],
  "Interestingly, Italians tend to take": [("tend to take", 'g'), ("interruptions as a sign of interest", 'c'), ("rather than", 'g')],
  "The next time you talk with foreign friends": [("The next time", 'g'), ("remember that", 'g'), ("try to match", 'g')],
  "In the 1960s, going to space was": [("going to space was", 'g'), ("a new venture", 'v')], "It was incredibly dangerous.": [("incredibly dangerous", 'c')],
  "Many of the young men who wanted": [("Many of the young men who wanted", 'g'), ("had families", 'g')], "Besides worrying about training": [("Besides worrying", 'g'), ("were worried about", 'g')],
  "They wanted to make sure if they died": [("would be taken care of", 'g')], "However, insurance companies did not want": [("did not want to give", 'g'), ("life insurance policies", 'c')],
  "It was simply too risky.": [("too risky", 'c')], "The astronauts decided to use a creative way": [("decided to use", 'g'), ("a creative way to get money", 'g')],
  "They signed thousands of autographs": [("thousands of autographs", 'c')], "They knew that people liked to collect": [("knew that", 'g'), ("liked to collect", 'g')],
  "They gave the autographs to their friends.": [("gave the autographs to their friends", 'g')], "On the day of the launch, the friends took": [("to have the envelopes stamped", 'g'), ("with the date", 'c')],
  "Then, the envelopes were given": [("were given", 'g')], "It was life insurance in the form of autographs.": [("life insurance in the form of autographs", 'c')],
  "If the astronauts did not return": [("If", 'g'), ("could sell them", 'c')], "Thankfully, however, life insurance autographs were not needed.": [("were not needed", 'g')],
  "They walked on the moon and came home safely.": [("came home safely", 'c')], "They probably signed tens of thousands": [("tens of thousands", 'v'), ("for free", 'c')],
  "Every night, we can see the Great Bear": [("in the north sky", 'c')], "How did the bears end up among the stars?": [("end up", 'v')],
  "There is a sad story behind these stars.": [("a sad story", 'c')], "According to a Greek myth": [("According to", 'v'), ("called Callisto", 'g'), ("whose job was to help", 'g')],
  "Callisto was so beautiful that Zeus": [("so beautiful that", 'g'), ("fell in love with", 'v'), ("even though", 'g')], "From them, Arcas was born.": [("was born", 'g')],
  "As Arcas grew, the anger": [("As", 'g')], "One day, she happened to see Callisto": [("happened to see", 'g')],
  "She thought this was the perfect moment": [("to get back at", 'g'), ("for stealing", 'g')], "So she turned Callisto into an ugly bear.": [("turned Callisto into an ugly bear", 'c')],
  "Arcas grew up to be a strong hunter.": [("grew up to be", 'g')], "One day while hunting in the forest": [("while hunting", 'g'), ("ran into", 'v')],
  "How happy she was to see her son!": [("How happy she was", 'g')], "But Arcas didn't recognize his mother": [("didn't recognize", 'c'), ("got ready to shoot", 'g')],
  "At that moment, Zeus happened to see them.": [("happened to see", 'g')], "To save the woman he loved": [("To save", 'g'), ("the woman he loved", 'g'), ("turned Arcas into a bear, too", 'c')],
  "He placed both of them up in the night sky.": [("both of them", 'v')], "If you ever see the Great Bear": [("remember this sad story and wish them happiness", 'c')],
  "Wouldn't it be great to be a queen or king?": [("Wouldn't it be great to be", 'g')], "Although many people wish for this": [("Although", 'g'), ("not always great", 'c')],
  "Take the example of Lady Jane Grey": [("for only nine days", 'c')], "During Jane's lifetime, England was not stable.": [("not stable", 'c')],
  "Powerful families fought one another over religion.": [("fought one another over religion", 'c')], "Jane's great uncle was King Henry VIII.": [("great uncle", 'v')],
  "Henry wanted to divorce his first wife.": [("wanted to divorce", 'g')], "The Catholic religion did not allow this.": [("did not allow", 'g')],
  "So Henry rejected the Catholic religion.": [("rejected", 'v')], "He made England a Protestant nation.": [("made England a Protestant nation", 'g')],
  "Henry's only son, Edward VI, was raised Protestant.": [("was raised", 'g')], "When Henry died, Edward became king.": [("When Henry died", 'g')],
  "Edward was often sick, and he died": [("at the age of fifteen", 'c')], "In his will, he nominated Jane": [("nominated Jane as his successor", 'c')],
  "One reason for this was that Mary": [("was that", 'g'), ("while", 'g')], "Jane was named queen instead of Mary.": [("was named queen", 'g'), ("instead of", 'v')],
  "However, Mary had a lot of support": [("a lot of support from powerful Catholic families", 'c')], "She was able to raise a large army.": [("was able to raise", 'g')],
  "Jane's supporters left her out of fear.": [("out of fear", 'v')], "Jane was quickly abandoned in nine days": [("was quickly abandoned", 'g'), ("was proclaimed", 'g')],
  "At first, Mary did not want to harm Jane.": [("did not want to harm", 'g')], "But Jane's father fought against": [("fought against Queen Mary's army", 'c')],
  "Mary had no choice but to execute": [("had no choice but to execute", 'g')], "Jane was only seventeen years old.": [("only seventeen", 'c')]},
 LEG='<b class="c">빨간 밑줄</b> = 내용 핵심, <b class="v">초록</b> = 표현',
 MUST=[
  ("Each person waits for their turn, just like bowlers.", [("Each person waits", 'g')], "each + 단수 동사"),
  ("Even if there are long pauses during conversation, others never break in.", [("Even if", 'g')], "even if 비록 ~일지라도"),
  ("Interestingly, Italians tend to take interruptions as a sign of interest in the conversation rather than a lack of thoughtfulness.", [("tend to take", 'g'), ("interruptions as a sign", 'g'), ("rather than", 'g')], "tend to · take A as B · A rather than B"),
  ("The next time you talk with foreign friends, remember that they have their ways of \"playing ball\" and try to match them.", [("The next time", 'g'), ("remember that", 'g')], "the next time + 주어 + 동사 · 명령문"),
  ("In the 1960s, going to space was a new venture.", [("going to space was", 'g')], "동명사 주어 + 단수 동사"),
  ("Besides worrying about training, they were worried about their wives and children.", [("Besides worrying", 'g')], "besides + 동명사"),
  ("They wanted to make sure if they died, their families would be taken care of.", [("would be taken care of", 'g')], "수동태 be taken care of"),
  ("On the day of the launch, the friends took them to the post office to have the envelopes stamped with the date.", [("to have the envelopes stamped", 'g')], "have + 목적어 + p.p."),
  ("If the astronauts did not return from the moon, their families could sell them.", [("did not return", 'g'), ("could sell", 'g')], "If + 과거 → could"),
  ("According to a Greek myth, there was a beautiful woman called Callisto whose job was to help the hunting goddess.", [("called Callisto", 'g'), ("whose job", 'g')], "과거분사 수식 · 관계대명사 whose"),
  ("Callisto was so beautiful that Zeus, the king of the gods, fell in love with her even though he had a wife.", [("so beautiful that", 'g'), ("even though", 'g')], "so ~ that · even though"),
  ("Arcas grew up to be a strong hunter.", [("grew up to be", 'g')], "to부정사(결과)"),
  ("How happy she was to see her son!", [("How happy she was", 'g')], "감탄문 How + 형용사 + 주어 + 동사"),
  ("To save the woman he loved, Zeus turned Arcas into a bear, too.", [("To save", 'g'), ("turned Arcas into", 'g')], "to부정사(목적) · turn A into B"),
  ("Wouldn't it be great to be a queen or king?", [("Wouldn't it be great to be", 'g')], "가주어 it 의문문"),
  ("Although many people wish for this, it is not always great.", [("Although", 'g'), ("not always", 'g')], "although · 부분부정 not always"),
  ("He made England a Protestant nation.", [("made England a Protestant nation", 'g')], "make + 목적어 + 명사"),
  ("One reason for this was that Mary, his half-sister, was Catholic, while Jane was a Protestant.", [("was that", 'g'), ("while", 'g')], "보어 that절 · while 반면에"),
  ("Mary had no choice but to execute Jane and her father.", [("had no choice but to execute", 'g')], "have no choice but to ~할 수밖에 없다"),
 ])
LN = sys.argv[1] if len(sys.argv) > 1 else '7'
cfg = L[LN]
def dlg(pid):
    out, cur = [], None
    for sp, en, ko in D[pid]:
        if sp == '#':
            if cur: out.append(cur)
            cur = {'t': en, 'rows': []}; continue
        hl = next((v for k, v in cfg['HL_C'].items() if en.startswith(k)), [])
        cur['rows'].append('<div class="ln"><span class="sp">%s</span><div><div class="en">%s</div><div class="ko">%s</div></div></div>' % (sp, mark(en, hl), E(ko)))
    out.append(cur); return out
KOR = {r[1]: r[2] for pid in cfg['dlg'] + cfg['body'] for r in D[pid]}
def must():
    mu = ''
    for en, hl, tag in cfg['MUST']:
        assert en in KOR, en
        mu += '<li><div class="en">%s</div><div class="ko">%s <span class="tg">%s</span></div></li>' % (mark(en, hl), E(KOR[en]), tag)
    return '<div class="box must%s">' % (' inl' if not cfg['body'] else '') + '<div class="bt">★ 꼭 외워야 하는 %s</div><ol>%s</ol></div>' % ('표현·문장' if not cfg['body'] else '문장 (주요 문법)', mu)
F = ''
if cfg['dlg']:
    used, hitc = set(), set()
    for b in sum((dlg(p) for p in cfg['dlg']), []):
        key = b['t'].rsplit(' · ', 1)[0]; used.add(key)
        if key == cfg.get('dsplit'): F += '\x00'
        F += '<div class="box"><div class="bt">%s</div>%s<div class="kok"><span>콕</span><div>%s</div></div></div>' % (E(b['t']), ''.join(b['rows']), cfg['KOK'][key])
    assert used == set(cfg['KOK']), used ^ set(cfg['KOK'])
    for pid in cfg['dlg']:
        for sp, en, ko in D[pid]:
            for k in cfg['HL_C']:
                if sp != '#' and en.startswith(k): hitc.add(k)
    assert hitc == set(cfg['HL_C']), set(cfg['HL_C']) - hitc
    F += ('<div class="box sum"><div class="bt">대화문 주요 표현 한눈에</div><table>' + cfg['SUMC'][0] + '</table><div class="kok"><span>함정</span><div>' + cfg['SUMC'][1] + '</div></div></div>')
    if not cfg['body']: F += must()
R = ''
if cfg['body']:
    R, hit, last = '<div>', set(), ''
    for pid in cfg['body']:
        if pid == cfg.get('dextra'):
            R += '\x01'
        for sp, en, ko in D[pid]:
            if sp == '#':
                if en == cfg.get('split'): R += '</div>' + '\x00' + '<div>'
                R += '</div><div class="grp"><div class="sec">%s</div>' % E(en); last = 'sec'
                if en in cfg.get('SEC', {}): R += '<div class="who"><span class="clue">%s</span></div>' % cfg['SEC'][en]
                continue
            if en in MK:
                if en == cfg.get('split'): R += '</div>' + '\x00' + '<div>'; last = ''
                R += '</div><div class="grp"><div class="sec">%s</div>' % en; last = 'sec'
                if en in cfg.get('SEC', {}): R += '<div class="who"><span class="clue">%s</span></div>' % cfg['SEC'][en]
                continue
            if sp and sp in cfg.get('SIDE', {}):
                R += ('' if last in ('sec', 'h') else '</div><div class="grp">') + '<div class="who">%s<span class="clue">%s</span></div>' % (E(sp), cfg['SIDE'][sp]); last = 'h'
            if en in cfg.get('HEAD', {}):
                R += ('' if last == 'sec' else '</div><div class="grp">') + '<div class="who">%s <span class="wk">%s</span><span class="clue">%s</span></div>' % (E(en), E(ko), cfg['HEAD'][en]); last = 'h'; continue
            last = 'ln'
            hl = next(((k, v) for k, v in cfg['HL_R'].items() if en.startswith(k)), None)
            if hl: hit.add(hl[0])
            R += '<div class="ln"><div><div class="en">%s</div><div class="ko">%s</div></div></div>' % (mark(en, hl[1] if hl else []), E(ko))
    R += '</div>'
    if '\x01' in R:
        R, X = R.split('\x01'); R += '</div>'
        X = '<div class="box">' + X[len('</div>'):] + '</div>'
        F += X
    assert hit == set(cfg['HL_R']), set(cfg['HL_R']) - hit
    R += ('</div>\x00<div>' if cfg.get('mustpage') else '') + must()
FS = {'7': (11.2, 10.1), '8': (11.0, 10.8), 'ex': (10.6, 10.0)}[LN]
if len(sys.argv) > 3: FS = (float(sys.argv[2]), float(sys.argv[3]))
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wv.css')).read().replace('FS1', str(FS[0])).replace('FS2', str(FS[1]))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
SUB = '발산중2 · 비상(황종배) ' + cfg['title']
no = '외부지문' if LN == 'ex' else cfg['title'][:2]
pages = ''
if cfg['dlg']:
    pages += ('<div class="page"><div class="top"><b>' + no + ' 대화문 — 원문으로 읽고, 표현 콕!</b><span>' + SUB + '</span></div>'
      '<div class="guide"><b>이렇게 공부해요</b> ① 대화를 소리 내어 끝까지 읽기 ② 작은 해석은 막힐 때만 보기 ③ <b class="k">노란 표현</b>을 가리고 말해 보기 ④ <b>콕</b>에서 시험 포인트 확인</div>'
      '<div class="cols">' + F.split('\x00')[0] + '</div></div>')
    for part in F.split('\x00')[1:]:
        pages += ('<div class="page"><div class="top"><b>' + no + ' 대화문 (이어서)</b><span>' + SUB + '</span></div><div class="cols">' + part + '</div></div>')
if cfg['body']:
    pages += ('<div class="page p2"><div class="top"><b>' + no + ' 본문 — 원문으로 읽고, 핵심·문법 콕!</b><span>' + SUB + '</span></div>'
      '<div class="guide"><b>이렇게 공부해요</b> ① 본문을 처음부터 끝까지 소리 내어 읽기 ② <b class="g">노란 칠</b> = 문법, ' + cfg['LEG'] + ' ③ 빨간 콕 한 줄 말해 보기 ④ 맨 아래 ★ 문장은 꼭 외우기</div>'
      '<div class="cols">' + R.split('\x00')[0] + '</div></div>')
    for part in R.split('\x00')[1:]:
        pages += ('<div class="page p2"><div class="top"><b>' + no + ' 본문 (이어서)</b><span>' + SUB + '</span></div><div class="cols">' + part + '</div></div>')
doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>' + pages + '</body></html>'
OUT = '/home/claude/out/bswv/'; os.makedirs(OUT, exist_ok=True)
name = '발산중2_시험세계관_외부지문1-4_원문판.pdf' if LN == 'ex' else '발산중2_시험세계관_비상%s과_원문판.pdf' % LN
open(OUT + 'l%s.html' % LN, 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123})
    pg.goto('file://' + OUT + 'l%s.html' % LN); pg.wait_for_timeout(1500)
    print(no, 'overflow', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect();var m=0;[...c.querySelectorAll('*')].forEach(e=>{var q=e.getBoundingClientRect();m=Math.max(m,q.right-r.right,q.bottom-r.bottom)});return Math.round(m)})"),
          'free', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect(),m=0;[...c.children].forEach(e=>{var q=e.getBoundingClientRect();if(q.left>r.left+r.width/2-5)m=Math.max(m,q.bottom)});return Math.round(r.bottom-m)})"))
    pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True); b.close()
