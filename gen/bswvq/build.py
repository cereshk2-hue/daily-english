# 12/4 발산중2 세계관 연장 — 전체 지문(7과 대화·본문, 8과 대화·본문, 외부지문 1~4) 내용 T/F + 문장 삽입
# 앱 DAY 3개(m2-visang-hwang-L7 맨 끝, id bq7·bq8·bqx, /* BSWVQ-DAYS */ 꼬리) + 인쇄 PDF(문제 + 정답·근거)
# 근거(ev)는 원문 줄에 글자 그대로 있어야 하고, 삽입 lines는 원문에서 이어진 줄이어야 함 → assert. 기존 삽입 문제(d1~d4·ex3·ex4·hx1~4)와 같은 '주어진 문장'은 피함
import json, re, subprocess, sys, os, html
path = '/home/claude/proj/data/m2-visang-hwang-L7.js'
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days))" % path]))
sys.path.insert(0, '/home/claude/srcrepo/print/bswv'); from bs8dlg import DX
D = {d['id']: d['passage'] for d in PK}; D.update(DX)
def lines(*ids): return [r for i in ids for r in D[i] if r[0] != '#' and r[1] not in ('❶', '❷', '❸', '❹', '❺', '❻')]
G = {'7d': ('7과 대화문', ('v7a', 'v7b')), '7r': ('7과 본문', ('d1', 'd2')), '8d': ('8과 대화문', ('v8a', 'v8b')), '8r': ('8과 본문', ('d3', 'd4')),
     'x1': ('외부지문 1 · 나라별 대화 방식', ('ex1',)), 'x2': ('외부지문 2 · 우주 비행사의 사인 보험', ('ex2',)), 'x3': ('외부지문 3 · 큰곰·작은곰자리', ('ex3',)), 'x4': ('외부지문 4 · 레이디 제인 그레이', ('ex4',))}
TF = {}   # 그룹: [(문장, T/F, 해석, 근거, 왜)]
TF['7d'] = [
 ("The woman has already climbed Hallasan.", False, '여자는 이미 한라산에 올라가 봤다.', "No, but I'm going to go there with my uncle this weekend.", '아직 안 가 봤고, 이번 주말에 삼촌과 갈 예정이에요.'),
 ("The man is going to visit the Sydney Opera House with his family.", True, '남자는 가족과 시드니 오페라하우스를 방문할 것이다.', "I'm going to visit the Sydney Opera House with my family.", ''),
 ("The woman has never watched Steve Kim's magic show.", False, '여자는 Steve Kim의 마술쇼를 본 적이 없다.', "Yes, I have. I really like his show.", '본 적 있고(Yes, I have.) 정말 좋아해요.'),
 ("The man has taken a one-day class at the place before.", False, '남자는 그곳에서 원데이 클래스를 들어 본 적이 있다.', "No, this is my first time.", '이번이 처음이에요.'),
 ("The man chooses the Vietnamese hat-making class.", True, '남자는 베트남 모자 만들기 수업을 고른다.', "Oh, I'd love to make a Vietnamese hat.", ''),
 ("Susan eats the hot dogs right away.", False, 'Susan은 핫도그를 바로 먹는다.', "Can I have them later?", '방금 김밥을 먹어서 나중에 먹겠다고 해요.'),
 ("Uncle David's tteokbokki has a white sauce.", True, 'David 삼촌의 떡볶이는 소스가 하얗다.', "The sauce is white.", ''),
 ("The woman didn't eat breakfast because she woke up late.", True, '여자는 늦게 일어나서 아침을 먹지 못했다.', "I woke up late, so I couldn't.", ''),
 ("Lucy is going to share the paella with her family tonight.", False, 'Lucy는 오늘 밤 가족과 파에야를 나눠 먹을 것이다.', "I'm going to share it with my friends at school tomorrow.", '내일 학교에서 친구들과 나눠 먹을 거예요.'),
 ("Paella is a traditional Spanish rice dish with seafood and vegetables.", True, '파에야는 해산물과 채소가 들어간 스페인 전통 쌀 요리이다.', "It's a traditional Spanish rice dish with seafood and vegetables.", ''),
]
TF['7r'] = [
 ("Minchan's family is doing gimjang at their own house.", False, '민찬이네 가족은 자기 집에서 김장을 하고 있다.', "at my grandmother's house to do gimjang", '할머니 댁에서 해요.'),
 ("Gimjang is a tradition of making a lot of kimchi before winter comes.", True, '김장은 겨울이 오기 전에 김치를 많이 만드는 전통이다.', "make a lot of kimchi before winter comes", ''),
 ("According to Minchan, gimjang is only about making kimchi.", False, '민찬이에 따르면 김장은 김치를 만드는 것일 뿐이다.', "Gimjang is more than making kimchi.", '김치 만들기 이상 — 가족과 시간을 보내는 것이기도 해요.'),
 ("Emil's picture is from his aunt's wedding.", True, 'Emil의 사진은 이모의 결혼식 사진이다.', "Here's a picture from my aunt's wedding.", ''),
 ("The flatbread is so small that it fits in her hand.", False, '플랫브레드는 아주 작아서 손에 들어간다.', "It is so big that it covers her shoulder.", '어깨를 덮을 만큼 커요.'),
 ("People in Azerbaijan believe the bread over the shoulder brings good luck.", True, '아제르바이잔 사람들은 어깨 위의 빵이 행운을 가져온다고 믿는다.', "putting the bread over the shoulder brings good luck", ''),
 ("A flatbread is made from flour, salt, water, and sugar.", False, '플랫브레드는 밀가루, 소금, 물, 설탕으로 만든다.', "A flatbread is made only from flour, salt, and water.", '밀가루·소금·물로만(only) 만들어요. 설탕 ✘'),
 ("People in Azerbaijan eat flatbread only on special days.", False, '아제르바이잔 사람들은 특별한 날에만 플랫브레드를 먹는다.', "We eat this bread at every meal", '매 끼니에 먹고, 특별한 날엔 더 크게 만들어요.'),
 ("Hawkers sell food on the street.", True, '호커는 길거리에서 음식을 판다.', "Hawkers are people who sell food on the street.", ''),
 ("Hawker centers are not very popular, so they are often empty.", False, '호커 센터는 인기가 별로 없어서 자주 비어 있다.', "These centers are so popular that they are always full of people.", '아주 인기 있어서 늘 사람들로 가득해요.'),
 ("Vivian and her friends all like the same kind of food.", False, 'Vivian과 친구들은 모두 같은 종류의 음식을 좋아한다.', "We all have different food tastes.", '음식 취향이 모두 달라요.'),
 ("At hawker centers, people sometimes become friends with strangers.", True, '호커 센터에서 사람들은 가끔 낯선 사람과 친구가 된다.', "share the tables with strangers and end up becoming friends", ''),
]
TF['8d'] = [
 ("The boy has to bring balloons for the class party.", True, '남자아이는 학급 파티를 위해 풍선을 가져와야 한다.', "don't forget to bring balloons", ''),
 ("The boy wants to use the music room after school.", False, '남자아이는 방과 후에 음악실을 쓰고 싶어 한다.', "during lunch time", '점심시간 동안 쓰고 싶어 해요.'),
 ("The boy's mom asks him to return some books for her.", True, '엄마는 아들에게 책을 대신 반납해 달라고 부탁한다.', "can you return these books for me?", ''),
 ("Kate has been to ski camp many times.", False, 'Kate는 스키 캠프에 여러 번 가 봤다.', "This is your first ski camp, right?", '이번이 첫 스키 캠프예요.'),
 ("Kate packed her sunglasses because it will be sunny.", True, 'Kate는 날씨가 맑을 거라서 선글라스를 챙겼다.', "It's going to be sunny, so I packed my sunglasses.", ''),
 ("At Animal World, visitors can feed the rabbits at the Rabbit House.", True, 'Animal World에서는 토끼 집에서 토끼에게 먹이를 줄 수 있다.', "you can feed the rabbits at the Rabbit House", ''),
 ("In the library, people can eat snacks in the study room.", False, '도서관 스터디룸에서는 간식을 먹을 수 있다.', "You can't eat in the study room", '스터디룸 ✘, 카페 ✔'),
 ("The cafe in the library is on the first floor.", False, '도서관 카페는 1층에 있다.', "It's on the second floor.", '2층에 있어요.'),
 ("Minsu has to get his jump rope back before his P.E. class.", True, '민수는 체육 수업 전에 줄넘기를 돌려받아야 한다.', "bring it back to me before my P.E. class", ''),
 ("The girl is going to watch the tennis match alone.", False, '여자아이는 테니스 경기를 혼자 보러 갈 것이다.', "Is it okay to go and watch it with my friends?", '친구들과 함께 보러 가요.'),
 ("In Wrap Up 2, the man is not allowed to eat food but can drink water.", True, 'Wrap Up 2에서 남자는 음식은 못 먹지만 물은 마실 수 있다.', "You can't eat food in here.", '간식 ✘ / 물은 Yes, it\'s okay.'),
]
TF['8r'] = [
 ("The Last Wild Race takes place in Southern Patagonia, Chile.", True, 'The Last Wild Race는 칠레 남부 파타고니아에서 열린다.', "You should join us in Southern Patagonia, Chile.", ''),
 ("Only teams from Chile can join the race.", False, '칠레 팀만 경주에 참가할 수 있다.', "many teams from all over the world join the race", '전 세계에서 온 많은 팀이 참가해요.'),
 ("For this race, strength is the only thing you need.", False, '이 경주에는 힘만 있으면 된다.', "you need not only strength but also teamwork", '힘뿐만 아니라 팀워크도 필요해요.'),
 ("The race course is the same every year.", False, '경주 코스는 매년 같다.', "it changes every year", '매년 바뀌어요.'),
 ("The teams find out the course just a day before the race.", True, '팀들은 경주 바로 하루 전에 코스를 알게 된다.', "Just a day before the race!", ''),
 ("During the race, teams ride bikes and row boats.", True, '경주 중에 팀들은 자전거를 타고 배를 젓는다.', "ride bikes on tough roads, and row boats on rapid water", ''),
 ("Teams can make fires during the race if it is cold.", False, '추우면 경주 중에 불을 피울 수 있다.', "They must not make fires or leave trash behind during the race.", '불을 피우면 안 돼요(must not).'),
 ("A team of four must have at least one man and one woman.", True, '4인 팀에는 적어도 남자 한 명, 여자 한 명이 있어야 한다.', "a team of four must have at least one man and one woman", ''),
 ("Team members don't need to show that they are healthy.", False, '팀원들은 건강하다는 것을 보여 줄 필요가 없다.', "Every member must show that they are healthy.", '모든 팀원이 건강을 보여 줘야 해요.'),
 ("Teams must pass tests on using ropes, reading maps, and giving first aid.", True, '팀들은 로프 사용, 지도 읽기, 응급 처치 테스트를 통과해야 한다.', "using ropes, reading maps, and giving first aid", ''),
 ("A team can finish the race without reaching every checkpoint.", False, '모든 체크포인트에 가지 않아도 경주를 끝낼 수 있다.', "each team must reach every checkpoint", '모든 체크포인트에 도달해야 해요.'),
 ("The team that finishes first is the winner.", True, '가장 먼저 끝낸 팀이 우승한다.', "The first team to finish the race wins.", ''),
]
TF['x1'] = [
 ("Every country has the same conversation style.", False, '모든 나라는 같은 대화 방식을 가지고 있다.', "Every country has its own unique conversation style.", '나라마다 독특한 방식이 있어요.'),
 ("In Japanese conversations, people wait for their turn like bowlers.", True, '일본인의 대화에서 사람들은 볼링 선수처럼 차례를 기다린다.', "Each person waits for their turn, just like bowlers.", ''),
 ("American conversations are compared to bowling.", False, '미국인의 대화는 볼링에 비유된다.', "American conversations are like basketball.", '미국 = 농구, 볼링은 일본이에요.'),
 ("In American conversations, another person interrupts when someone hesitates.", True, '미국인의 대화에서는 누군가 머뭇거리면 다른 사람이 끼어든다.', "When someone hesitates, another person interrupts.", ''),
 ("Italians rarely use hand gestures in conversation.", False, '이탈리아인들은 대화할 때 손짓을 거의 쓰지 않는다.', "Italians use a lot of hand gestures", '손짓을 많이 써요.'),
 ("Italians tend to see interruptions as a sign of interest.", True, '이탈리아인들은 끼어들기를 관심의 표시로 여기는 경향이 있다.', "take interruptions as a sign of interest", ''),
]
TF['x2'] = [
 ("In the 1960s, going to space was very safe.", False, '1960년대에 우주에 가는 것은 아주 안전했다.', "It was incredibly dangerous.", '믿을 수 없을 만큼 위험했어요.'),
 ("Many of the first astronaut candidates had families.", True, '최초의 우주 비행사 후보 중 많은 이들에게 가족이 있었다.', "Many of the young men who wanted to be the first astronauts had families.", ''),
 ("Insurance companies were happy to give the astronauts life insurance.", False, '보험 회사들은 우주 비행사들에게 기꺼이 생명 보험을 들어 주었다.', "insurance companies did not want to give life insurance policies", '들어 주고 싶어 하지 않았어요.'),
 ("The astronauts sold their autographs to fans to get money right away.", False, '우주 비행사들은 바로 돈을 받으려고 팬들에게 사인을 팔았다.', "They gave the autographs to their friends.", '사인을 친구들에게 주었어요(팔지 않음).'),
 ("On launch day, the envelopes were stamped with the date at the post office.", True, '발사일에 봉투에 우체국에서 날짜 소인이 찍혔다.', "to have the envelopes stamped with the date", ''),
 ("The autographs worked as life insurance for the families.", True, '그 사인들은 가족을 위한 생명 보험 역할을 했다.', "It was life insurance in the form of autographs.", ''),
 ("The families had to sell the autographs after the astronauts came back.", False, '우주 비행사들이 돌아온 뒤 가족들은 사인을 팔아야 했다.', "life insurance autographs were not needed", '무사히 돌아와서 필요 없었어요.'),
]
TF['x3'] = [
 ("The Great Bear and the Little Bear can be seen in the south sky.", False, '큰곰자리와 작은곰자리는 남쪽 하늘에서 볼 수 있다.', "in the north sky", '북쪽 하늘이에요.'),
 ("Callisto's job was to help the hunting goddess.", True, '칼리스토의 일은 사냥의 여신을 돕는 것이었다.', "whose job was to help the hunting goddess", ''),
 ("Zeus fell in love with Callisto because he didn't have a wife.", False, '제우스는 아내가 없어서 칼리스토와 사랑에 빠졌다.', "even though he had a wife", '아내가 있었는데도 사랑에 빠졌어요.'),
 ("Zeus' wife turned Callisto into a bear to get back at her.", True, '제우스의 아내는 복수하려고 칼리스토를 곰으로 바꿨다.', "to get back at Callisto for stealing her husband", ''),
 ("When Arcas met the bear, he knew that she was his mother.", False, '아르카스는 곰을 만났을 때 그 곰이 어머니라는 것을 알았다.', "Arcas didn't recognize his mother", '알아보지 못하고 쏘려고 했어요.'),
 ("Zeus turned Arcas into a bear to save Callisto.", True, '제우스는 칼리스토를 구하려고 아르카스를 곰으로 바꿨다.', "To save the woman he loved, Zeus turned Arcas into a bear, too.", ''),
 ("Zeus put only Callisto up in the night sky.", False, '제우스는 칼리스토만 밤하늘에 올려놓았다.', "He placed both of them up in the night sky.", '둘 다(both of them) 올려놓았어요.'),
]
TF['x4'] = [
 ("Lady Jane Grey was the queen of England for nine years.", False, '레이디 제인 그레이는 9년 동안 영국 여왕이었다.', "a queen of England for only nine days", '9년 ✘ → 겨우 9일'),
 ("During Jane's lifetime, powerful families fought over religion.", True, '제인이 살던 시대에 권력 있는 가문들이 종교를 두고 싸웠다.', "Powerful families fought one another over religion.", ''),
 ("King Henry VIII was Jane's father.", False, '헨리 8세는 제인의 아버지였다.', "Jane's great uncle was King Henry VIII.", '아버지 ✘ → 종조부(great uncle)'),
 ("Henry made England a Protestant nation.", True, '헨리는 영국을 개신교 국가로 만들었다.', "He made England a Protestant nation.", ''),
 ("Edward VI died at the age of fifteen.", True, '에드워드 6세는 15살에 죽었다.', "he died at the age of fifteen", ''),
 ("Edward chose Jane as his successor because she was Catholic.", False, '에드워드는 제인이 가톨릭 신자라서 후계자로 골랐다.', "while Jane was a Protestant", '메리가 가톨릭, 제인은 개신교도였어요.'),
 ("Mary had little support from powerful families.", False, '메리는 권력 있는 가문들의 지지를 거의 받지 못했다.', "Mary had a lot of support from powerful Catholic families.", '많은 지지를 받았어요.'),
 ("At first, Mary wanted to harm Jane.", False, '처음에 메리는 제인을 해치고 싶어 했다.', "At first, Mary did not want to harm Jane.", '처음엔 해치고 싶어 하지 않았어요.'),
 ("Jane was only seventeen years old when she died.", True, '제인은 죽을 때 겨우 17살이었다.', "Jane was only seventeen years old.", ''),
]
INS = {}   # 그룹: [(lines, given, 단서)]
INS['7d'] = [
 (["What are you cooking, Lucy?", "I'm making paella. I'm going to share it with my friends at school tomorrow.", "Oh, what is paella?", "It's a traditional Spanish rice dish with seafood and vegetables.", "It smells nice."], 3, "'파에야가 뭐야?' 바로 뒤에 파에야 설명이 와요."),
 (["Okay, I'll help you. What do you want to learn?", "I'm interested in experiencing foreign cultures.", "Then, we have two Vietnamese culture classes. One is hat-making and the other is traditional cooking.", "Oh, I'd love to make a Vietnamese hat."], 2, "외국 문화에 관심 → Then(그러면) 베트남 수업 두 개 → 모자를 고름"),
]
INS['7r'] = [
 (["What is gimjang?", "It is a Korean cultural tradition to get together and make a lot of kimchi before winter comes.", "Gimjang is more than making kimchi.", "It's also about spending time with family.", "It is always good to get together."], 1, "'김장이 뭘까?' 질문 바로 뒤에 김장의 뜻이 와요."),
 (["It's a flatbread.", "It is so big that it covers her shoulder.", "We believe that putting the bread over the shoulder brings good luck.", "A flatbread is made only from flour, salt, and water.", "We eat this bread at every meal, but we make it bigger on special days.", "So, everyone in the community gets together and helps out."], 4, "특별한 날엔 빵을 더 크게 만듦 → So(그래서) 공동체 모두가 모여 도움"),
 (["Hawkers are people who sell food on the street.", "They formed the hawker centers and these centers have become a huge food community.", "These centers are so popular that they are always full of people.", "There are all kinds of food, from Chinese noodles to Malaysian curry to Indonesian satay."], 2, "These centers = 앞 문장의 hawker centers"),
 (["My friends and I are from different countries.", "We all have different food tastes.", "But at the hawker centers, we can always find something we like.", "Sometimes, we share the tables with strangers and end up becoming friends."], 1, "취향이 다름 → But 호커 센터에선 늘 좋아하는 걸 찾음 (대조)"),
]
INS['8d'] = [
 (["Is this your bag for the ski camp tomorrow, Kate?", "Yes, Dad. I finished packing.", "This is your first ski camp, right?", "Yeah, I'm so excited.", "How's the weather tomorrow?", "It's going to be sunny, so I packed my sunglasses."], 4, "날씨 질문 바로 뒤에 '맑을 거예요'가 답으로 와요."),
 (["Excuse me, is it okay to eat snacks in the library?", "You can't eat in the study room, but you can eat in the cafe.", "I see. Where is it?", "It's on the second floor. The stairs are around the corner."], 2, "it = 카페 → 카페 이야기 뒤, '2층이에요' 앞"),
]
INS['8r'] = [
 (["The race course is more than 500 kilometers long and it changes every year.", "Do you know when the teams find out the course for the year?", "Just a day before the race!", "During the race, each team goes through the wild by doing different activities."], 1, "'언제 코스를 알까?' 질문 → 바로 뒤 '경주 하루 전!'이 답"),
 (["During the race, each team goes through the wild by doing different activities.", "They walk on rough ground, ride bikes on tough roads, and row boats on rapid water.", "The race is not just about sports.", "The teams also need to take care of nature."], 3, "스포츠만이 아니다 → also 자연도 돌봐야 함"),
]
INS['x1'] = [
 (["Japanese conversations are like bowling.", "Each person waits for their turn, just like bowlers.", "Even if there are long pauses during conversation, others never break in.", "On the other hand, American conversations are like basketball."], 2, "차례를 기다림 → 긴 멈춤에도 끼어들지 않음 → On the other hand(미국)"),
 (["On the other hand, American conversations are like basketball.", "When someone hesitates, another person interrupts.", "It's like when basketball players steal the ball.", "Italian conversations are like rugby."], 2, "It = 끼어들기 → 농구에서 공을 가로채는 것과 같음"),
]
INS['x2'] = [
 (["In the 1960s, going to space was a new venture.", "It was incredibly dangerous.", "Many of the young men who wanted to be the first astronauts had families.", "Besides worrying about training, they were worried about their wives and children."], 3, "they = 가족이 있는 젊은 남자들 → 아내와 아이들 걱정"),
 (["It was life insurance in the form of autographs.", "People really wanted their autographs.", "If the astronauts did not return from the moon, their families could sell them.", "Thankfully, however, life insurance autographs were not needed."], 2, "사람들이 사인을 원함 → 그래서 가족이 팔 수 있음(them = 사인) → however 필요 없었음"),
]
INS['x3'] = [
 (["Callisto was so beautiful that Zeus, the king of the gods, fell in love with her even though he had a wife.", "From them, Arcas was born.", "As Arcas grew, the anger of Zeus' wife also grew.", "One day, she happened to see Callisto in the forest."], 2, "아르카스 탄생 → 자라면서 아내의 분노도 커짐 → she(아내)가 칼리스토를 봄"),
 (["One day while hunting in the forest, he ran into a huge bear.", "How happy she was to see her son!", "But Arcas didn't recognize his mother and got ready to shoot her.", "At that moment, Zeus happened to see them."], 3, "쏘려는 순간(At that moment) 제우스가 봄"),
]
INS['x4'] = [
 (["Henry's only son, Edward VI, was raised Protestant.", "When Henry died, Edward became king.", "Edward was often sick, and he died at the age of fifteen.", "In his will, he nominated Jane as his successor."], 2, "왕이 됨 → 자주 아프고 15살에 죽음 → 유언장(will)"),
 (["However, Mary had a lot of support from powerful Catholic families.", "She was able to raise a large army.", "Jane's supporters left her out of fear.", "Jane was quickly abandoned in nine days, and Mary was proclaimed queen."], 2, "메리의 큰 군대 → 두려움에 제인 지지자들이 떠남 → 9일 만에 버림받음"),
]
OLD = set()
for d in PK:
    if d['id'] in ('bq7', 'bq8', 'bqx'): continue
    for s in d['steps']:
        if s['type'] == 'insert':
            for it in s['items']: OLD.add(it['lines'][it['given']])
for g, (name, ids) in G.items():
    L = [r[1] for r in lines(*ids)]; T = ' '.join(L)
    for st, tf, ko, ev, why in TF[g]:
        assert any(ev in l for l in L), (g, ev)
    for ls, gv, cl in INS[g]:
        assert 1 <= gv < len(ls), (g, ls[0])
        k = L.index(ls[0]); assert L[k:k + len(ls)] == ls, (g, ls)
        assert ls[gv] not in OLD, ('이미 있는 삽입', ls[gv])
C = '①②③④⑤⑥'
def tfit(st, tf, ko, ev, why):
    return [st, tf, ('정답 %s\n문장 해석 ▶ %s\n본문 ▶ %s' % ('T ✔' if tf else 'F ✘', ko, ev)) + ('' if tf else '\n왜 F일까? ▶ ' + why), None, ev]
def insit(ls, gv, cl): return {'lines': ls, 'given': gv, 'ex': '정답 ▶ %s번 자리\n단서 ▶ %s' % (C[gv - 1], cl)}
def psg(*gs):
    out = []
    for g in gs:
        out.append(['#', G[g][0], ''])
        out += [r for r in lines(*G[g][1])]
    return out
DAYS = [
 {'id': 'bq7', 'name': '', 'range': '세계관 확인 ① 7과 대화문·본문 — 내용 T/F + 문장 삽입', 'story': '세계관 원문판(7과)을 읽고 나서 내용이 머리에 남았는지 확인해요. T/F 22문항 + 문장 삽입 6문항.',
  'passage': psg('7d', '7r'),
  'steps': [{'type': 'tf', 'title': '① 7과 대화문 T/F', 'guide': '대화 내용과 맞으면 T, 다르면 F. 원문판을 덮고 풀어요.', 'items': [tfit(*x) for x in TF['7d']]},
            {'type': 'tf', 'title': '② 7과 본문 T/F', 'guide': '민찬·Emil·Vivian 이야기와 맞으면 T, 다르면 F.', 'items': [tfit(*x) for x in TF['7r']]},
            {'type': 'insert', 'title': '③ 7과 문장 삽입', 'guide': '주어진 문장이 들어갈 자리를 고르세요.', 'items': [insit(*x) for x in INS['7d'] + INS['7r']]}]},
 {'id': 'bq8', 'name': '', 'range': '세계관 확인 ② 8과 대화문·본문 — 내용 T/F + 문장 삽입', 'story': '세계관 원문판(8과)을 읽고 나서 확인해요. T/F 23문항 + 문장 삽입 4문항.',
  'passage': psg('8d', '8r'),
  'steps': [{'type': 'tf', 'title': '① 8과 대화문 T/F', 'guide': '대화 내용과 맞으면 T, 다르면 F.', 'items': [tfit(*x) for x in TF['8d']]},
            {'type': 'tf', 'title': '② 8과 본문 T/F', 'guide': 'The Last Wild Race 내용과 맞으면 T, 다르면 F.', 'items': [tfit(*x) for x in TF['8r']]},
            {'type': 'insert', 'title': '③ 8과 문장 삽입', 'guide': '주어진 문장이 들어갈 자리를 고르세요.', 'items': [insit(*x) for x in INS['8d'] + INS['8r']]}]},
 {'id': 'bqx', 'name': '', 'range': '세계관 확인 ③ 외부지문 1~4 — 내용 T/F + 문장 삽입', 'story': '외부지문 원문판을 읽고 나서 확인해요. T/F 29문항 + 문장 삽입 8문항.',
  'passage': psg('x1', 'x2', 'x3', 'x4'),
  'steps': [{'type': 'tf', 'title': '① 외부지문 1·2 T/F', 'guide': '나라별 대화 방식 · 우주 비행사의 사인 보험', 'items': [tfit(*x) for x in TF['x1'] + TF['x2']]},
            {'type': 'tf', 'title': '② 외부지문 3·4 T/F', 'guide': '큰곰·작은곰자리 · 레이디 제인 그레이', 'items': [tfit(*x) for x in TF['x3'] + TF['x4']]},
            {'type': 'insert', 'title': '③ 외부지문 문장 삽입', 'guide': '주어진 문장이 들어갈 자리를 고르세요.', 'items': [insit(*x) for x in INS['x1'] + INS['x2'] + INS['x3'] + INS['x4']]}]},
]
nT = sum(len(v) for v in TF.values()); nI = sum(len(v) for v in INS.values())
nTrue = sum(1 for v in TF.values() for x in v if x[1])
print('T/F', nT, '(T %d / F %d)' % (nTrue, nT - nTrue), '삽입', nI)
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* BSWVQ-DAYS.*?/\* /BSWVQ-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    src += ('/* BSWVQ-DAYS: 12/4 세계관 확인 T/F + 삽입 (gen/bswvq/build.py · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return ["bq7","bq8","bqx"].indexOf(d.id)<0;}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1);});})();\n'
            '/* /BSWVQ-DAYS */\n') % json.dumps(DAYS, ensure_ascii=False)
    open(path, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.days.slice(-4).map(d=>d.name+' '+d.id+' '+d.steps.map(s=>s.items.length).join('/')).join('\\n'))" % path]).decode())
# ── 인쇄 PDF (세계관 연장 · 문제지 + 정답·근거) ──
if 'pdf' in sys.argv:
    E = lambda s: html.escape(s, quote=False)
    q, a, n = '', '', 0
    for g in G:
        q += '<div class="sec">%s</div><div class="tfl">' % E(G[g][0]); a += '<div class="ah">%s</div>' % E(G[g][0])
        for st, tf, ko, ev, why in TF[g]:
            n += 1; q += '<div class="tf"><b>%d</b> %s <span class="box">T · F</span></div>' % (n, E(st))
            a += '<div class="ai"><b>%d %s</b> <span class="ev">%s</span>%s</div>' % (n, 'T' if tf else 'F', E(ev), '' if tf else ' <span class="why">→ ' + E(why) + '</span>')
        q += '</div>'
        for ls, gv, cl in INS[g]:
            n += 1
            # 자리: 남은 줄 사이마다 ①~ (첫 줄 앞은 없음), 마지막 줄 뒤에도 하나
            parts = [l for i, l in enumerate(ls) if i != gv]
            body = E(parts[0]) + ''.join(' <b class="slot">( %s )</b> %s' % (C[i], E(p)) for i, p in enumerate(parts[1:])) + ' <b class="slot">( %s )</b>' % C[len(parts) - 1]
            q += '<div class="ins"><b>%d</b> 주어진 문장이 들어갈 곳은? <div class="given">%s</div><div class="ib">%s</div></div>' % (n, E(ls[gv]), body)
            a += '<div class="ai"><b>%d 삽입 %s</b> <span class="why">%s</span></div>' % (n, C[gv - 1], E(cl))
    CSS = '''<style>@page{size:A4;margin:9mm 10mm}*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Noto Sans KR',sans-serif;color:#111;font-size:10.2pt}
.top{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;padding-bottom:1mm;margin-bottom:2mm}.top b{font-size:13pt}.top span{font-size:7.6pt;color:#555}
.guide{font-size:8pt;background:#fff7ed;border:.8px solid #f59e0b;border-radius:1mm;padding:.8mm 2mm;margin-bottom:2mm}
.cols{column-count:2;column-gap:5mm}.sec{font-weight:800;color:#0f766e;border-bottom:1px solid #0f766e;margin:2mm 0 1mm;font-size:11pt;break-after:avoid}
.tf{font-family:'Noto Serif',serif;font-size:10.6pt;line-height:1.35;margin:.8mm 0;break-inside:avoid;padding-right:14mm;position:relative}.tf b{font-family:'Noto Sans KR';color:#1d4ed8;margin-right:1mm}
.box{position:absolute;right:0;top:0;font-family:'Noto Sans KR';font-size:9pt;border:.7px solid #888;border-radius:1mm;padding:0 1mm;color:#555}
.ins{break-inside:avoid;margin:1.2mm 0;border:1px solid #333;border-radius:1.4mm;padding:1.4mm 2mm}.ins>b{color:#be123c}.given{font-size:10.6pt;font-family:'Noto Serif',serif;border:1px dashed #be123c;background:#fff7f7;padding:.8mm 1.5mm;margin:1mm 0;font-weight:700}
.ib{font-family:'Noto Serif',serif;font-size:10.6pt;line-height:1.42}.slot{font-family:'Noto Sans KR';color:#be123c}
.page{page-break-before:always}.ah{font-weight:800;color:#0f766e;margin:1.6mm 0 .6mm;font-size:9.4pt;break-after:avoid}.ai{font-size:9pt;line-height:1.35;margin:.4mm 0;break-inside:avoid}.ai b{color:#1d4ed8}.ev{font-family:'Noto Serif',serif;background:#fde68a}.why{color:#be123c}
</style>'''
    FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
    doc = ('<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>'
           '<div class="top"><b>세계관 확인 — 전체 지문 내용 T/F + 문장 삽입</b><span>발산중2 · 비상(황종배) 7·8과 대화문·본문 + 외부지문 1~4 · 이름 ________</span></div>'
           '<div class="guide"><b>이렇게 풀어요</b> ① 세계관 원문판을 덮고 풀기 ② T/F는 내용과 맞으면 T, 하나라도 다르면 F ③ 삽입은 대명사·연결어(it, this, also, but, then)를 단서로 ④ 정답·근거는 마지막 쪽, 틀린 것은 원문판에서 근거 문장 찾아 밑줄</div>'
           '<div class="cols">' + q + '</div><div class="page"><div class="top"><b>정답 · 근거</b><span>노란 칠 = 원문 근거 · 빨간 글씨 = F인 이유 / 삽입 단서</span></div><div class="cols">' + a + '</div></div></body></html>')
    OUT = '/home/claude/out/bswv/'; open(OUT + 'quiz.html', 'w', encoding='utf-8').write(doc)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + 'quiz.html'); pg.wait_for_timeout(1500)
        pg.pdf(path=OUT + '발산중2_세계관_확인문제_전체지문_TF_삽입.pdf', prefer_css_page_size=True, print_background=True); b.close()
    print('pdf ok', n)
