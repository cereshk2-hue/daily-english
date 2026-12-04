# 12/4 심학중1 시험 세계관 원문판 — 천재(소영순) 4·5·6과 (대화문 1쪽 + 본문 1쪽). m2wv/wv.py 복사, 본문 화자(6과) 머리글 추가
# 영어·해석은 앱 데이터(m1-chunjae-so-L6.js) 그대로. 칠할 말이 그 줄에 없거나, 외울 문장이 원문에 없으면 assert. 사용: python3 wv.py 4 | 5 | 6
import json, subprocess, html, os, sys
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m1-chunjae-so-L6.js');process.stdout.write(JSON.stringify(window.PKG))"]))
D = {d['id']: d['passage'] for d in P['days']}
E = lambda s: html.escape(s, quote=False)
def mark(en, hl):
    h = E(en)
    for w, cls in hl:
        x = E(w); assert x in h, (w, en); h = h.replace(x, '<b class="%s">%s</b>' % (cls, x), 1)
    return h
MK = ('❶', '❷', '❸', '❹', '❺', '❻')
L = {}
L['4'] = dict(
 title='4과 My Delicious Summer Trip', dlg=('k4a', 'k4b'), body=('L4a', 'L4b'),
 HL_C={
  "Would you like some ice cream?": [("Would you like some", 'k')], "Yes, please.": [("Yes, please.", 'k')], "Strawberry ice cream, please.": [("please", 'v')],
  "Hello. Are you ready to order?": [("Are you ready to order?", 'k')], "Yes, I'll have a kebab.": [("I'll have", 'k')], "Would you like a drink?": [("Would you like", 'k')],
  "Sure. Orange juice, please.": [("Sure.", 'k')], "Jane, how was your trip": [("how was your trip", 'v')], "It was great. I enjoyed the beautiful": [("enjoyed", 'g'), ("ate", 'g')],
  "What did you eat?": [("What did you eat?", 'g')], "I ate rice noodle soup.": [("had a lot of", 'g'), ("It was tasty.", 'v')],
  "How was your weekend, Jason?": [("How was your weekend", 'v')], "It was good. I went to a baking class": [("went to", 'g')], "Oh, what did you make?": [("what did you make?", 'g')],
  "I made apple pies": [("made", 'g')], "Sounds delicious!": [("Sounds delicious!", 'v')], "I brought some of them with me.": [("brought", 'g'), ("Would you like some", 'k')],
  "Sure. Wow, they're so good.": [("Sure.", 'k')], "Today is a traditional Korean holiday": [("a traditional Korean holiday", 'c')], "So I'm making surichwitteok": [("I'm making", 'g')],
  "It's rice cake with a wheel pattern.": [("with a wheel pattern", 'c')], "It looks delicious.": [("looks delicious", 'g')], "Would you like some?": [("Would you like some?", 'k')]},
 KOK={
  '4과 대화 1': "음식 권하기 <b>Would you like some ~?</b> → 수락 <b>Yes, please.</b> (거절 No, thanks.) · 딸기 / 초콜릿 중 → 딸기",
  '4과 대화 2': "주문 받기 <b>Are you ready to order?</b> → <b>I'll have ~.</b> (케밥) · <b>Would you like a drink?</b> → 오렌지 주스",
  '4과 대화 3': "<b>How was your trip?</b> · 베트남: 아름다운 자연 + 유명한 현지 음식 · 쌀국수(채소·고기 많음, 맛있음) · 과거형 enjoyed / ate",
  '4과 대화 4': "Jason: 토요일 제빵 수업 → 사과 파이·초콜릿 쿠키 · <b>Sounds + 형용사</b> · <b>Would you like some?</b> → <b>Sure.</b>",
  '4과 클립': "단오(한국 전통 명절) · 아빠와 수리취떡(바퀴 무늬 떡) 만들기 · <b>look + 형용사</b> · Would you like some?",
 },
 SUMC=('<tr><th>음식 권하기</th><td><b>Would you like some ~?</b> / Would you like a(n) ~?</td></tr><tr><th>수락 / 거절</th><td>Yes, please. / Sure. — No, thanks.</td></tr>'
       '<tr><th>주문</th><td>Are you ready to order? → <b>I\'ll have</b> ~.</td></tr>',
       "Would you like ~?에는 <b>Yes, please.</b> · 감각동사 sound/look + <b>형용사</b> (deliciously ✘)"),
 HEAD={'July 25': '담양 · 죽녹원 → 대통밥(대나무 향) + 떡갈비(부드럽고 달콤)', 'July 30': '통영 · 케이블카 → 충무김밥(김 안엔 밥만, 김치·매운 오징어는 옆에)',
       'August 2': '제주도 · 더운 날 지침 → 돔베고기(도마 위 돼지고기, 아주 부드러움)'},
 HL_R={
  "During the summer vacation, William traveled": [("traveled", 'g'), ("with his family", 'c')], "This is his food diary.": [("food diary", 'c')],
  "We went to Damyang and visited": [("went", 'g'), ("visited", 'g'), ("a famous bamboo garden", 'c')], "We enjoyed walking in the garden.": [("enjoyed walking", 'g')],
  "After we looked around, we ate": [("looked around", 'v'), ("ate", 'g')], "Daetongbap is rice in a bamboo bowl.": [("rice in a bamboo bowl", 'c')],
  "I loved its unique bamboo smell.": [("unique bamboo smell", 'c')], "Tteokgalbi, a Korean beef dish": [("soft and sweet", 'c')],
  "The dishes really went well together.": [("went well together", 'v')], "We visited Tongyeong and went up": [("by cable car", 'c')],
  "Seeing the blue ocean and the green islands was": [("Seeing", 'g'), ("was", 'g')], "Near the sea, we found": [("found", 'g')],
  "It wasn't like other types": [("wasn't like", 'g')], "There was only rice inside the seaweed.": [("There was", 'g'), ("only rice", 'c')],
  "Kimchi and spicy squid were on the side.": [("on the side", 'c')], "It was spicy but really delicious.": [("spicy but really delicious", 'c')],
  "I heard about the history": [("heard", 'g')], "Chungmu is an old name for Tongyeong.": [("an old name for Tongyeong", 'c')],
  "Long ago, fishermen in this town started to eat": [("started to eat", 'g'), ("did not go bad", 'g')],
  "Jeju-do is a beautiful island": [("a beautiful island", 'v')], "We went there on a very hot day": [("became tired", 'g')],
  "However, we got our energy back": [("got our energy back", 'v'), ("thanks to", 'v')], "It surprised me in two ways.": [("surprised", 'g'), ("in two ways", 'c')],
  "First, it was pork on a cutting board": [("on a cutting board, not on a plate", 'c')], "Second, the meat was so soft!": [("so soft", 'c')],
  "I had it with a special fish sauce": [("had", 'g'), ("a special fish sauce", 'c')], "Later, I learned about the meaning": [("learned", 'g')],
  "It means a cutting board in Jeju's language.": [("It means", 'v'), ("a cutting board", 'c')]},
 LEG='<b class="c">빨간 밑줄</b> = 음식·장소 정보, <b class="v">초록</b> = 표현',
 MUST=[
  ("During the summer vacation, William traveled around Korea with his family.", [("traveled", 'g')], "과거시제 -ed"),
  ("We enjoyed walking in the garden.", [("enjoyed walking", 'g')], "enjoy + 동명사"),
  ("After we looked around, we ate two local dishes, daetongbap and tteokgalbi.", [("looked", 'g'), ("ate", 'g')], "과거시제 · eat-ate"),
  ("Tteokgalbi, a Korean beef dish, was soft and sweet.", [("a Korean beef dish", 'g')], "동격(콤마) = 떡갈비 설명"),
  ("Seeing the blue ocean and the green islands was fantastic!", [("Seeing", 'g'), ("was", 'g')], "동명사 주어 + 단수 동사"),
  ("It wasn't like other types of gimbap.", [("wasn't like", 'g')], "be like ~와 같다 · 과거 부정"),
  ("Long ago, fishermen in this town started to eat chungmugimbap because it did not go bad quickly.", [("started to eat", 'g'), ("did not go bad", 'g')], "start + to부정사 · did not + 동사원형"),
  ("We went there on a very hot day, and we became tired.", [("went", 'g'), ("became", 'g')], "go-went · become-became + 형용사"),
  ("I had it with a special fish sauce, and the sauce was great, too.", [("had", 'g')], "have-had"),
 ])
L['5'] = dict(
 title='5과 Share Your Joys and Worries', dlg=('k5a', 'k5b'), body=('L5a', 'L5b'),
 HL_C={
  "You look upset. What's the matter?": [("look upset", 'g'), ("What's the matter?", 'k')], "I broke a flower pot": [("broke", 'g'), ("I'm sorry", 'v')],
  "Oh, don't worry. It's okay.": [("don't worry", 'k'), ("It's okay.", 'k')], "Isaac, are you okay?": [("are you okay?", 'v')],
  "I'm worried about my dog.": [("I'm worried about", 'k')], "I'm sorry to hear that.": [("I'm sorry to hear that.", 'k'), ("needs to go", 'g')],
  "I'm worried about my little brother.": [("I'm worried about", 'k'), ("too much", 'v')], "Why don't you play with him outside?": [("Why don't you", 'k')],
  "You are right. I'll play soccer": [("You are right.", 'v'), ("on weekends", 'v')], "What's the matter, Bomin?": [("What's the matter", 'k')],
  "I'm too nervous about": [("too nervous about", 'k')], "I feel just like you, but we practiced a lot.": [("I feel just like you", 'v'), ("practiced", 'g')],
  "I missed the ball many times": [("missed", 'g'), ("I'm worried about", 'k')], "Don't worry. We all learn from": [("Don't worry.", 'k'), ("learn from our mistakes", 'v'), ("do better", 'g')],
  "Thanks, Eric. I feel better now.": [("I feel better", 'g')], "Hi, I'm Maria from Guatemala.": [("from Guatemala", 'c')],
  "In my country, many children have worry dolls.": [("worry dolls", 'c')], "I tell her about my worries and keep her": [("under my pillow", 'c')],
  "Now I'm worried about the weather": [("I'm worried about", 'k'), ("the weather on my camp day", 'c')], "During the night, she will take away": [("take away my worries", 'v')]},
 KOK={
  '5과 대화 1': "걱정 묻기 <b>What's the matter?</b> (You look upset.) · 화분을 깸 → 위로 <b>Don't worry. It's okay.</b> 정원을 같이 치우자",
  '5과 대화 2': "<b>I'm worried about</b> my dog (요즘 잘 안 먹음) → <b>I'm sorry to hear that.</b> · 동물 병원에 가 봐야 함",
  '5과 대화 3': "남동생이 게임을 너무 많이 함 → 제안 <b>Why don't you ~?</b> (밖에서 같이 놀기) → 주말마다 축구",
  '5과 대화 4': "보민: 내일 농구 경기 긴장(지난 경기에 공을 여러 번 놓침) → Eric: <b>Don't worry.</b> 실수에서 배움, 더 잘할 거야 · <b>feel better</b>",
  '5과 클립': "과테말라 Maria · 걱정 인형에게 걱정을 말하고 베개 밑에 → 밤새 걱정을 가져감 · 지금 걱정: 다음 주 캠핑 날 날씨",
 },
 SUMC=('<tr><th>걱정 묻기</th><td><b>What\'s the matter?</b> / Are you okay? / You look upset.</td></tr><tr><th>걱정 말하기</th><td><b>I\'m worried about</b> ~. / I\'m (too) nervous about ~.</td></tr>'
       '<tr><th>위로</th><td>Don\'t worry. / It\'s okay. / I\'m sorry to hear that. / You\'ll do better.</td></tr><tr><th>제안</th><td><b>Why don\'t you</b> + 동사원형 ~?</td></tr>',
       "worried <b>about</b> + 명사 · I'm sorry to hear that. = 안됐구나(사과 ✘)"),
 SEC={'❶': '처음: El과 Jo는 반에서 가장 작음 · 함께 물 주기 → 봄에 Jo가 더 커짐 · El은 점점 작아지는 기분',
      '❷': '학교 마지막 날: 꽃 화분 가져가기 → El은 꽃 없는 가장 작은 식물(과꽃) · Jo의 백일홍과 나란히 심기로',
      '❸': '여름 끝: 과꽃에 꽃이 핌 · El도 키가 컸다!'},
 HL_R={
  "El and Jo were the smallest students": [("the smallest", 'g')], "They were always together.": [("always together", 'c')],
  "They even watered the plants together": [("could not reach", 'g'), ("alone", 'c')], "However, in the spring, something was DIFFERENT.": [("something was DIFFERENT", 'c')],
  "Jo grew TALLER!": [("TALLER", 'g')], "Jo was taller than El, so": [("taller than", 'g'), ("so Jo", 'g')], "El felt smaller every day.": [("felt smaller", 'g')],
  "On the last day of school, Mr. Diaz said": [("care for it", 'v'), ("over the summer", 'v')], "All the students ran to the window.": [("ran", 'g')],
  "El's classmates reached for the pots": [("reached for", 'v'), ("over tiny El", 'c')], "They took all the pots with colorful flowers.": [("took", 'g')],
  "El took the last pot.": [("the last pot", 'c')], "It had the smallest plant with no flowers.": [("the smallest plant", 'g'), ("with no flowers", 'c')],
  "\"I feel just like you, little plant,\"": [("feel just like you", 'v')], "Mr. Diaz looked at El and said": [("an aster plant", 'c'), ("In time", 'v')],
  "\"But it's just a little green plant,\"": [("just a little green plant", 'c')], "She was not so sure.": [("not so sure", 'v')],
  "\"You can have my zinnia plant,\"": [("my zinnia plant", 'c'), ("all summer", 'v')], "\"I'll plant my aster and your zinnia side by side,\"": [("side by side", 'v')],
  "\"They'll be good friends": [("just like us", 'c')], "El smiled.": [("smiled", 'g')],
  "El planted the flowers in her garden.": [("planted", 'g')], "All summer long, she cared for them.": [("All summer long", 'v'), ("cared for", 'v')],
  "On the last day of summer, Jo came": [("came", 'g')], "El and Jo ran to the garden and suddenly stopped.": [("suddenly stopped", 'g')],
  "Something was DIFFERENT!": [("DIFFERENT", 'c')], "There were flowers on the aster": [("There were", 'g'), ("grew TALLER, TOO", 'g')]},
 LEG='<b class="c">빨간 밑줄</b> = 줄거리 단서, <b class="v">초록</b> = 표현',
 MUST=[
  ("El and Jo were the smallest students in the class.", [("the smallest", 'g')], "최상급 the + -est"),
  ("They even watered the plants together in the class because they could not reach the pots alone.", [("because", 'g'), ("could not reach", 'g')], "because + 이유 · could not + 동사원형"),
  ("Jo was taller than El, so Jo could water the plants alone.", [("taller than", 'g')], "비교급 + than"),
  ("El felt smaller every day.", [("felt smaller", 'g')], "feel + 형용사(비교급)"),
  ("It had the smallest plant with no flowers.", [("the smallest plant", 'g')], "최상급"),
  ("Mr. Diaz looked at El and said, \"That's an aster plant. In time, it'll grow and have beautiful flowers.\"", [("it'll grow and have", 'g')], "will + 동사원형 and 동사원형"),
  ("\"They'll be good friends — just like us!\" said Jo.", [("just like us", 'g')], "like = ~처럼"),
  ("There were flowers on the aster ... and El grew TALLER, TOO!", [("There were", 'g'), ("grew TALLER", 'g')], "There were + 복수 · grow + 비교급"),
 ])
L['6'] = dict(
 title='6과 Heroes in Nature', dlg=('k6a', 'k6b'), body=('d1', 'd2'),
 HL_C={
  "Look at the sign. We can see many": [("eco-friendly cars", 'v')], "Oh, I'm interested in eco-friendly cars.": [("I'm interested in", 'k')], "Me, too.": [("Me, too.", 'v')],
  "Let's go see them.": [("Let's go see", 'v')], "These bags look pretty.": [("look pretty", 'g')], "Yes, I made them with old jeans": [("with old jeans and shirts", 'c')],
  "That's cool. I'm interested in upcycling.": [("I'm interested in", 'k')], "Then visit our website.": [("visit our website", 'c')],
  "Welcome. Do you want to try our app": [("want to try", 'g')], "Yes. Wow, your app is very interesting.": [("very interesting", 'v')],
  "I want to become an app designer. What should I do?": [("want to become", 'g'), ("What should I do?", 'k')], "You should collect new ideas": [("You should", 'k')],
  "Did you see this movie, Amy?": [("Did you see", 'g')], "I didn't see it. What's it about": [("What's it about", 'v')], "It's about wild animals in deserts.": [("wild animals in deserts", 'c')],
  "I'm interested in making movies about nature.": [("I'm interested in making", 'k')], "Then you should learn from movie directors.": [("you should", 'k'), ("giving a speech", 'g')],
  "Hi, my name is Jake, and I'm a forest ranger.": [("a forest ranger", 'c')], "I'm interested in forests, so I became": [("I'm interested in", 'k'), ("so I became", 'g')],
  "Do you want to protect trees": [("want to protect", 'g')], "Then you should not touch them.": [("you should not", 'k')], "And don't throw away trash": [("don't throw away", 'k')]},
 KOK={
  '6과 대화 1': "관심 말하기 <b>I'm interested in ~.</b> (친환경 차) → <b>Me, too.</b> · Let's go see them.",
  '6과 대화 2': "오래된 청바지·셔츠로 만든 가방 · <b>I'm interested in</b> upcycling → 웹사이트 방문 권유",
  '6과 대화 3': "앱 Eco Friends · 앱 디자이너가 되고 싶음 → 조언 구하기 <b>What should I do?</b> → <b>You should</b> 새 아이디어 모으기 + 프로그래밍 배우기",
  '6과 대화 4': "사막 야생 동물 영화 · Amy: 자연 영화 만들기에 관심(<b>interested in making</b>) → <b>You should</b> 감독에게 배우기 · Linda Han 대강당 연설",
  '6과 클립': "산림 경비원 Jake(숲에 관심) · 숲 보호: 나무·동물 <b>만지지 말기(should not)</b> + 쓰레기 버리지 말기",
 },
 SUMC=('<tr><th>관심 말하기</th><td><b>I\'m interested in</b> + 명사 / -ing</td></tr><tr><th>조언 구하기</th><td><b>What should I do?</b></td></tr>'
       '<tr><th>조언하기</th><td><b>You should</b> ~. / You should not ~. / Don\'t ~.</td></tr>',
       "interested in <b>-ing</b> (to make ✘) · should + <b>동사원형</b> · should not = ~하면 안 된다"),
 SIDE={'Nari': '거제 해녀 · 해산물 채집 · 너무 많이 안 캠 · 쓰레기 줍기', 'Jihan': '지리산 야생 동물 보호 센터 수의사 · 치료 후 집으로 · 곰 돌보러 산에',
       'Eun': '북극 다산 기지 과학자 · 토양·바닷물·얼음 연구 · 쇄빙선 아라온호'},
 HL_R={
  "Some people love to work in nature.": [("love to work", 'g')], "They work in the sea, mountains, or even": [("the Arctic", 'c')], "Let's meet them and listen": [("Let's meet", 'v')],
  "I am a haenyeo in Geoje.": [("a haenyeo in Geoje", 'c')], "I dive in the water and collect seafood.": [("collect seafood", 'c')],
  "In the morning, I check the tide": [("check the tide and the weather", 'c')], "I wear a diving suit": [("to work", 'g')],
  "I love diving and spending time": [("love diving and spending", 'g')], "I don't collect too much seafood.": [("too much", 'c')], "This is good for the ocean.": [("good for", 'v')],
  "These days, I see a lot of trash": [("so I pick", 'g'), ("up the trash", 'c')], "I believe that we should care about": [("believe that", 'g'), ("should care about", 'g')],
  "I am a vet at the wild animal care center": [("a vet", 'c')], "I take care of sick wild animals": [("take care of", 'v'), ("send them back", 'c')],
  "Also, I often climb the mountain to look after": [("to look after", 'g')], "I'm proud of my job.": [("proud of", 'v')],
  "I think that protecting wild animals is important.": [("think that", 'g'), ("protecting wild animals is", 'g')], "We should keep an eye on them": [("keep an eye on", 'v'), ("to live together", 'g')],
  "My name is Eun, and I am an Arctic scientist.": [("an Arctic scientist", 'c')], "I work at the Arctic Dasan Station": [("in Norway", 'c')],
  "I study the soil, seawater, and ice": [("the soil, seawater, and ice", 'c')], "I often travel on the special ship, Araon.": [("the special ship, Araon", 'c')],
  "This ship is stronger than other ships.": [("stronger than", 'g')], "It can break thick ice across the ocean.": [("break thick ice", 'c')],
  "Thanks to Araon, I can collect seawater samples.": [("Thanks to", 'v')], "The Arctic Ocean has the answers": [("the answers to the climate crisis", 'c')],
  "I hope that my work can help": [("hope that", 'g')]},
 LEG='<b class="c">빨간 밑줄</b> = 직업·하는 일, <b class="v">초록</b> = 표현',
 MUST=[
  ("I wear a diving suit and swimming glasses to work in the water.", [("to work", 'g')], "to부정사(목적) ~하기 위해"),
  ("I love diving and spending time in the beautiful sea.", [("love diving and spending", 'g')], "love + 동명사"),
  ("These days, I see a lot of trash in the water, so I pick up the trash.", [("so I pick", 'g')], "so + 결과"),
  ("I believe that we should care about the ocean.", [("believe that", 'g'), ("should care", 'g')], "접속사 that · should + 동사원형"),
  ("Also, I often climb the mountain to look after wild animals like bears.", [("to look after", 'g')], "to부정사(목적)"),
  ("I think that protecting wild animals is important.", [("think that", 'g'), ("protecting wild animals is", 'g')], "접속사 that · 동명사 주어 + is"),
  ("We should keep an eye on them and their homes to live together.", [("should keep", 'g'), ("to live", 'g')], "should + 동사원형 · to부정사(목적)"),
  ("This ship is stronger than other ships.", [("stronger than", 'g')], "비교급 + than"),
  ("I hope that my work can help the Earth.", [("hope that", 'g')], "접속사 that"),
 ])
LN = sys.argv[1] if len(sys.argv) > 1 else '4'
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
            if sp == '#': R += '</div><div class="grp"><div class="sec">%s</div>' % E(en); last = 'sec'; continue
            if en in MK:
                if en == cfg.get('split'): R += '</div>' + '\x00' + '<div>'; last = ''
                R += '</div><div class="grp"><div class="sec">%s</div>' % en; last = 'sec'
                if cfg.get('SEC'): R += '<div class="who"><span class="clue">%s</span></div>' % cfg['SEC'][en]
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
    R += must()
FS = {'4': (11.4, 10.8), '5': (11.2, 11.2), '6': (11.4, 11.2)}[LN]
if len(sys.argv) > 3: FS = (float(sys.argv[2]), float(sys.argv[3]))
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wv.css')).read().replace('FS1', str(FS[0])).replace('FS2', str(FS[1]))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
SUB = '심학중1 · 천재(소영순) ' + cfg['title']
no = cfg['title'][:2]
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
OUT = '/home/claude/out/m1shwv/'; os.makedirs(OUT, exist_ok=True)
name = '심학중1_시험세계관_천재%s과_원문판.pdf' % LN
open(OUT + 'l%s.html' % LN, 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123})
    pg.goto('file://' + OUT + 'l%s.html' % LN); pg.wait_for_timeout(1500)
    print(no, 'overflow', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect();var m=0;[...c.querySelectorAll('*')].forEach(e=>{var q=e.getBoundingClientRect();m=Math.max(m,q.right-r.right,q.bottom-r.bottom)});return Math.round(m)})"),
          'free', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect(),m=0;[...c.children].forEach(e=>{var q=e.getBoundingClientRect();if(q.left>r.left+r.width/2-5)m=Math.max(m,q.bottom)});return Math.round(r.bottom-m)})"))
    pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True); b.close()
