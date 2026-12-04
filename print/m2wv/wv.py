# 12/4 중2 시험 세계관 원문판 — 중산중2 동아(윤정미) 6과(대화문)·7과(대화문+본문+외부지문)·8과(본문). 중1 l67.py와 같은 형식
# 영어·해석은 앱 데이터(m2-donga-yoon-L7.js) 그대로. 칠할 말이 그 줄에 없거나, 외울 문장이 원문에 없으면 assert. 사용: python3 wv.py 6 | 7 | 8
import json, subprocess, html, os, sys
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m2-donga-yoon-L7.js');process.stdout.write(JSON.stringify(window.PKG))"]))
D = {d['id']: d['passage'] for d in P['days']}
E = lambda s: html.escape(s, quote=False)
def mark(en, hl):
    h = E(en)
    for w, cls in hl:
        x = E(w); assert x in h, (w, en); h = h.replace(x, '<b class="%s">%s</b>' % (cls, x), 1)
    return h
MK = ('❶', '❷', '❸', '❹', '❺', '❻')
L = {}
L['6'] = dict(
 title='6과 대화문 (듣기 범위)', dlg=('k6a', 'k6b'), body=(), dsplit='6과 Listen Up',
 HL_C={
  "What kinds of books do you usually read?": [("What kinds of", 'k')], "Then, can you recommend a good sci-fi": [("can you recommend", 'k')],
  "How about The Time Machine?": [("How about", 'k'), ("I think it's the best.", 'v')],
  "What kinds of soft drinks": [("What kinds of", 'k')], "I usually drink apple soda": [("something else", 'g'), ("Can you recommend", 'k')],
  "Try a cherry soda.": [("Try", 'k')], "OK. I'll give it a try": [("give it a try", 'v')],
  "What kinds of movies do you like?": [("What kinds of", 'k')], "I like action movies.": [("my favorite", 'v')],
  "You didn't? It's really fun.": [("I strongly recommend it.", 'k')],
  "What kinds of magazines do you have?": [("What kinds of", 'k')], "We have all kinds of": [("all kinds of", 'v')],
  "I'm really interested in science.": [("interested in", 'v'), ("Can you recommend", 'k')], "Sure. You'll love this one": [("You'll love this one", 'k')],
  "Liam, can you please help me?": [("can you please help me", 'v')], "What kinds of books are you looking for": [("What kinds of", 'k'), ("looking for", 'v')],
  "I'm looking for books on famous people": [("who helped others", 'g'), ("write an essay", 'c')], "Who do you want to write about?": [("want to write about", 'g')],
  "I was thinking about Dr. Schweitzer": [("can you recommend someone else", 'k')], "What about Audrey Hepburn?": [("What about", 'k')],
  "I know she was a famous actor": [("to help others", 'g')], "She did a lot of volunteer work": [("volunteer work", 'c'), ("especially for children", 'c')],
  "The movie I'm going to introduce": [("The movie I'm going to introduce", 'g')], "It's a movie about a pianist": [("a pianist who loses his love for music", 'g')],
  "He moves to a small town": [("for a new start", 'c')], "There, he begins teaching": [("begins teaching", 'g'), ("finds his love for music again", 'c')],
  "This movie has great music": [("so I strongly recommend it", 'k')]},
 KOK={
  '6과 대화 1': "종류 묻기 <b>What kinds of ~ do you ...?</b> → 공상 과학 소설 · 추천 요청 <b>Can you recommend ~?</b> → <b>How about ~?</b> (The Time Machine)",
  '6과 대화 2': "평소엔 사과 소다 → 오늘은 <b>something else</b> · 추천 <b>Try</b> a cherry soda. → <b>give it a try</b> 한번 해 보다",
  '6과 대화 3': "액션 영화 · Spider-Man(남자는 안 봄) → <b>I strongly recommend it.</b> 강력 추천",
  '6과 대화 4': "<b>all kinds of</b> 모든 종류의 · 과학에 관심 → Teen's Science 추천 · <b>You'll love this one.</b>도 추천 표현",
  '6과 대화 5': "소미: 남을 도운 유명인 책 → 에세이 숙제 · Schweitzer 박사 말고 추천 → <b>Audrey Hepburn</b>(배우, 특히 아이들 위한 자원봉사) · <b>What about ~?</b> = How about ~?",
  '6과 Listen Up': "The Song of Love: 음악 사랑을 잃은 피아니스트 → 작은 마을에서 아이들 가르치며 되찾음 · 음악+감동 이야기 → <b>so I strongly recommend it</b>",
 },
 SUMC=('<tr><th>종류 묻기</th><td><b>What kinds of</b> + 복수명사 + do you like/read/have?</td></tr><tr><th>추천 요청</th><td><b>Can you recommend</b> ~ (for me)?</td></tr>'
       '<tr><th>추천하기</th><td>How about ~? / What about ~? / Try ~. / I strongly recommend it. / You\'ll love this one.</td></tr>',
       "<b>kinds of</b> 뒤엔 복수명사 · <b>something else</b>(else는 뒤에) · 추천받고 → I'll give it a try."),
 MUST=[
  ("What kinds of books do you usually read?", [("What kinds of", 'g')], "종류 묻기"),
  ("Then, can you recommend a good sci-fi novel for me?", [("can you recommend", 'g')], "추천 요청"),
  ("You didn't? It's really fun. I strongly recommend it.", [("I strongly recommend it.", 'g')], "추천하기"),
  ("I'm looking for books on famous people who helped others. I need to write an essay.", [("who helped others", 'g')], "주격 관계대명사 who"),
  ("I know she was a famous actor, but what did she do to help others?", [("to help others", 'g')], "to부정사(목적)"),
  ("It's a movie about a pianist who loses his love for music.", [("who loses", 'g')], "관계대명사 who + 단수동사"),
 ])
L['7'] = dict(
 title='7과 Seasonal Festivals Around the World', dlg=('k7a', 'k7b'), body=('d1', 'd2', 'exgy'), dsplit='7과 Listen Up', dextra='exgy',
 HL_C={
  "We can do face painting or play VR games.": [("Which do you like more?", 'k')], "I like face painting more.": [("I like face painting more.", 'k'), ("What about you?", 'v')],
  "I want to play VR games.": [("want to play", 'g')], "Playing VR games is OK, too.": [("Playing VR games is", 'g'), ("go play", 'v')],
  "They have tteokbokki": [("Which of the two do you like better?", 'k')], "I like tteokbokki much better.": [("much better", 'k')],
  "Then, let's order": [("looks delicious", 'g')],
  "Which do you like better, the T-shirt": [("Which do you like better", 'k')], "I like the T-shirt better.": [("I like the T-shirt better.", 'k')],
  "There is a nice picture": [("There is", 'g')],
  "Look! There are lots": [("There are lots of", 'g')], "Which do you like more, the red": [("Which do you like more", 'k')],
  "I like the yellow flowers more.": [("I like the yellow flowers more.", 'k')], "Why do you like them more?": [("Why", 'v')],
  "Hi, Jihan. What a surprise!": [("What a surprise!", 'v')], "Hey, Emma. Are you here to see": [("to see", 'g')],
  "Yes. I hear China": [("I hear", 'k'), ("participating", 'v')], "Of course, Korea, too.": [("at 7 p.m.", 'c')],
  "Yeah. Let's do something together": [("until then", 'v')], "I guess we can ride bikes": [("Which do you like more?", 'k')],
  "Going for a boat ride. I think": [("Going for a boat ride.", 'k'), ("more fun", 'g')],
  "Welcome to the ABC": [("Welcome to", 'v')], "Every year, we invite great chefs": [("from around the world", 'v')],
  "This year, we invited Mr. Kumar": [("a world-famous Indian chef", 'c')], "Then, don't miss his cooking class.": [("don't miss", 'g')],
  "You can also get his recipe book": [("for free", 'c')],
  "I'm sorry, but I can't.": [("I'm sorry, but I can't.", 'k'), ("an exam on Monday", 'c')],
  "No. I'll be home. I like studying": [("I like studying at home more than at the library.", 'k')],
  "How about this bag?": [("How about", 'k')], "It's too big.": [("too big", 'v')],
  "Not at all. It's big but": [("Not at all.", 'k'), ("big but very light", 'c')], "Really? Then, I'll take it.": [("I'll take it.", 'k')]},
 KOK={
  '7과 대화 1': "선호 묻기 <b>Which do you like more?</b> → <b>I like A more.</b> · 남자: VR 게임(세수 다시 하기 싫어서) → 결국 함께 <b>VR 게임</b> · 동명사 주어 <b>Playing ~ is</b>",
  '7과 대화 2': "<b>Which of the two do you like better?</b> → 떡볶이 <b>much better</b>(훨씬 — 비교급 강조) · 이유: 매운 음식 좋아함 → 떡볶이 주문",
  '7과 대화 3': "<b>Which do you like better, A or B?</b> → 티셔츠 · 이유: 축제 그림이 있어서",
  '7과 대화 4': "<b>Which do you like more, A or B?</b> → 노란 꽃 · 이유: 가장 좋아하는 색 · <b>There are lots of</b> + 복수",
  '7과 대화 5': "<b>What a surprise!</b> 뜻밖이야 · 불꽃놀이 <b>오후 7시</b>, 중국·이탈리아·미국 + <b>한국</b> · 그때까지 자전거 vs 보트 → <b>보트</b>(더 재미있을 것 같아서)",
  '7과 Listen Up': "ABC 세계 음식 축제 · 매년 세계 요리사 초대 · 올해: 인도 요리사 <b>Mr. Kumar</b> · 요리 수업 + 요리책 <b>무료</b>",
  '7과 Review · Listening 1': "주말 영화 제안 → <b>I'm sorry, but I can't.</b> 이유: 월요일 시험 · 도서관 ✘ <b>집</b>에서 공부하는 게 더 좋음",
  '7과 Review · Listening 2': "할머니 선물 · 가방: 크지만 <b>아주 가벼움</b> · <b>Not at all.</b> 전혀요 · <b>I'll take it.</b> 그걸로 살게요",
 },
 SUMC=('<tr><th>선호 묻기</th><td><b>Which do you like more/better, A or B?</b> / Which of the two do you like better?</td></tr>'
       '<tr><th>답하기</th><td>I like A more/better (than B). / Going for a boat ride.</td></tr><tr><th>강조</th><td><b>much</b> better (훨씬)</td></tr>',
       "more·better 둘 다 OK · 비교 대상은 <b>than</b> 뒤 · very better ✘ → <b>much</b> better"),
 HEAD={'Fallas Festival in Valencia, Spain': '봄맞이 · 3/15~19 · 거대 나무 조각상 파야 → 마지막 날 태움',
       'Midsummer Festival in Sweden': '여름 환영 · 6/19~25 사이 금 저녁~일 · 장대 장식+춤 · 해가 거의 안 짐',
       'Day of the Dead Festival in Mexico': '죽은 이 맞이 · 11/1~2 · 집에 제단, 묘지 파티, 해골 분장',
       'Fur Rondy Festival in Alaska, USA': '2월 말 겨울 축제 · 겨울 스포츠·전통 게임 · 순록 달리기',
       'Goyang International Flower Festival': '외부지문 · 매년 봄 일산호수공원 · 여러 나라 꽃, 꽃 쇼·콘서트'},
 HL_R={
  "People in Valencia celebrate": [("celebrate the coming of spring", 'c')], "This festival takes place": [("takes place", 'v'), ("from March 15 to 19", 'c')],
  "During the festival, people enjoy": [("parades and fireworks", 'c')], "The stars of the festival are fallas": [("giant wooden statues", 'c')],
  "You can find hundreds": [("hundreds of", 'g')], "Surprisingly, the fallas are burned": [("are burned", 'g'), ("on the last day", 'c')],
  "Burning them symbolizes": [("Burning them symbolizes", 'g'), ("saying goodbye", 'g')],
  "Winter in Sweden": [("long and dark", 'c'), ("so the people", 'g'), ("especially welcome summer", 'c')],
  "To celebrate the longest day": [("To celebrate", 'g'), ("the longest day of the year", 'g')], "They call it the Midsummer": [("call it the Midsummer festival", 'g')],
  "The festival starts on the Friday": [("between June 19 and 25", 'c')], "During the festival, people decorate": [("decorate a tall pole", 'c'), ("traditional dances", 'c')],
  "Because the sun hardly sets": [("hardly", 'g'), ("all night long", 'v')],
  "Many Mexicans believe that": [("believe that", 'g'), ("to meet", 'g')], "They call this day": [("call this day the Day of the Dead", 'g')],
  "To welcome dead people": [("To welcome", 'g'), ("on November 1 and 2", 'c')], "They believe it is important": [("it is important to remember", 'g')],
  "So, people set up altars": [("set up altars", 'c'), ("big parties in cemeteries", 'c')], "In some areas, people dress up": [("dress up like skeletons", 'c')],
  "At the end of February": [("one of the biggest winter festivals", 'g')], "During this festival, visitors": [("various winter sports", 'c'), ("Alaskan traditional games", 'c')],
  "They can also enjoy many special": [("such as", 'v'), ("the Running of the Reindeer", 'c')],
  "People who participate in this race": [("who participate", 'g'), ("faster than reindeer", 'g')], "Is it possible to do so?": [("Is it possible to do so?", 'g')],
  "Not really, but it doesn't matter.": [("it doesn't matter", 'v')],
  "Goyang International Flower Festival is held": [("is held", 'g'), ("every spring at Ilsan Lake Park", 'c')], "Many people visit the festival to see": [("to see", 'g')],
  "Visitors can also enjoy flower shows": [("flower shows, concerts, and fun activities", 'c')], "The festival is colorful and popular": [("popular with", 'v')],
  "It is wonderful to see": [("It is wonderful to see", 'g')]},
 LEG='<b class="c">빨간 밑줄</b> = 축제 정보(언제·무엇), <b class="v">초록</b> = 표현',
 MUST=[
  ("Burning them symbolizes saying goodbye to old things and hello to a new start.", [("Burning them symbolizes", 'g')], "동명사 주어 → 단수 동사"),
  ("Surprisingly, the fallas are burned on the last day of the festival.", [("are burned", 'g')], "수동태 be + p.p."),
  ("You can find hundreds of them all over the city.", [("hundreds of", 'g')], "hundreds of 수백의"),
  ("Winter in Sweden is long and dark, so the people there especially welcome summer.", [("so", 'g')], "so + 결과"),
  ("To celebrate the longest day of the year, they have a special festival.", [("To celebrate", 'g')], "to부정사(목적)"),
  ("They call it the Midsummer festival.", [("call it the Midsummer festival", 'g')], "call A B"),
  ("Because the sun hardly sets at this time of year in Sweden, people can enjoy the festival all night long.", [("hardly", 'g')], "hardly 거의 ~않다"),
  ("They call this day the Day of the Dead.", [("call this day the Day of the Dead", 'g')], "call A B"),
  ("They believe it is important to remember dead people.", [("it is important to remember", 'g')], "가주어 it ~ to부정사"),
  ("People who participate in this race wear fun costumes and try to run faster than reindeer.", [("who participate", 'g'), ("wear", 'g')], "주격 관계대명사 · 주어 People → wear"),
  ("Is it possible to do so?", [("Is it possible to do so?", 'g')], "가주어 it 의문문"),
  ("It is wonderful to see flowers from around the world.", [("It is wonderful to see", 'g')], "외부지문 · 가주어 it"),
 ])
L['8'] = dict(
 title='8과 Time Travel', dlg=(), body=('d3', 'd4'), split='❺',
 SEC={'❶': '시작: Time Travel 사무실 · 간판 철자 정상 · 새 대통령 Keith · 6천만 년 전 공룡 보러 · 안내원 Travis 지시 따르기',
      '❷': '규칙: 길을 절대 벗어나지 말 것 · 아무것도 만지지 말 것 · 작은 변화 → 미래에 상상 못 할 일',
      '❸': '정글: 안개 · 고요 · Travis "침착하게, 어리석은 짓 하지 마"',
      '❹': '사건: 티라노 등장 → Eckels 겁에 질려 뛰다 실수로 길을 벗어남',
      '❺': '귀환 전: "우리 모두를 위험에 빠뜨렸다" · 신발에 진흙만 조금',
      '❻': '결말: 간판 철자 바뀜 · 대통령이 Keith 아님 · 진흙 속 죽은 나비'},
 HL_R={
  "Eckels walked into the office": [("walked into", 'v')], "The big sign on the wall said": [("NAME ANY YEAR IN THE PAST.", 'c')],
  "There was a TV on the wall": [("There was", 'g'), ("Mr. Keith, the new president", 'c')], "\"How can we help you?\" said Mr. Parker": [("the founder of Time Travel", 'c')],
  "\"I've always wanted to see": [("I've always wanted", 'g'), ("Is it possible?", 'v')], "\"We can take you back": [("take you back", 'v'), ("60 million years ago", 'c')],
  "\"You're lucky. There's a time machine": [("a time machine that leaves", 'g')], "\"This is Travis": [("your travel guide", 'c')],
  "\"To stay safe, you must follow": [("To stay safe", 'g'), ("must follow", 'g')],
  "Inside the time machine, there were": [("there were", 'g')], "He felt the machine moving": [("felt the machine moving", 'g')],
  "\"We've just arrived": [("We've just arrived", 'g')], "You must not leave it at any time.": [("must not", 'g'), ("leave it", 'c')],
  "Do not touch anything.": [("Do not touch anything.", 'c')], "You might kill something by accident.": [("might", 'g'), ("by accident", 'v')],
  "A little change here can cause": [("something unthinkable", 'g')],
  "The jungle was covered in fog.": [("was covered in", 'g')], "\"I'm so excited,\"": [("excited", 'g')],
  "I don't want you to do anything foolish": [("want you to do", 'g'), ("anything foolish", 'g')], "They all began to walk": [("began to walk", 'g')],
  "One hundred meters away": [("slowly appeared", 'v')], "\"It ... is huge. I've never seen": [("I've never seen", 'g'), ("such a huge thing", 'g'), ("scared", 'g')],
  "\"Sh ... quiet!\" Travis said angrily.": [("angrily", 'v'), ("want it to see", 'g')], "\"I can't breathe,\"": [("Get me out of here!", 'v')],
  "\"Don't panic, Eckels,\"": [("Don't panic", 'v')], "He was so terrified that": [("so terrified that", 'g'), ("left the path by accident", 'c')],
  "The T. rex heard Travis": [("turned its head toward", 'v')], "Then, it suddenly started to run": [("started to run", 'g'), ("with a loud roar", 'v')],
  "Travis and the other travelers returned safely": [("returned safely", 'v')], "\"You put all of us in danger,\"": [("put all of us in danger", 'g')],
  "\"There's only a little mud": [("a little mud", 'c')], "Travis stared at Eckels": [("without saying anything", 'g')],
  "Everything looked the same, except": [("looked the same", 'g'), ("except the big sign on the wall", 'c')], "The sign now said": [("NAIM ANY YEER EN THE PAST.", 'c')],
  "Eckels was confused.": [("confused", 'g')], "The new president was on the news, but": [("it was not Mr. Keith", 'c')],
  "\"What's going on?\" He got more confused.": [("got more confused", 'g')], "He sat down and looked closely": [("looked closely at", 'v')],
  "\"It's all because of this little thing?\"": [("because of", 'g')], "He was shocked.": [("shocked", 'g')],
  "In the mud on his right shoe": [("a small dead butterfly", 'c')]},
 LEG='<b class="c">빨간 밑줄</b> = 줄거리 단서(복선), <b class="v">초록</b> = 표현',
 MUST=[
  ("\"I've always wanted to see a dinosaur. Is it possible?\" asked Eckels.", [("I've always wanted", 'g')], "현재완료(계속)"),
  ("\"To stay safe, you must follow his instructions.\"", [("To stay safe", 'g'), ("must follow", 'g')], "to부정사(목적) · must + 동사원형"),
  ("He felt the machine moving under his feet.", [("felt the machine moving", 'g')], "feel + 목적어 + -ing"),
  ("\"We've just arrived in the jungle of 60 million years ago,\" Travis explained.", [("We've just arrived", 'g')], "현재완료(완료) just"),
  ("You must not leave it at any time.", [("must not", 'g')], "must not = 금지"),
  ("A little change here can cause something unthinkable in the future.\"", [("something unthinkable", 'g')], "-thing + 형용사"),
  ("The jungle was covered in fog.", [("was covered in", 'g')], "수동태 be covered in"),
  ("I don't want you to do anything foolish.\"", [("want you to do", 'g'), ("anything foolish", 'g')], "want + 목적어 + to부정사"),
  ("\"It ... is huge. I've never seen such a huge thing. I'm so scared,\" said Eckels.", [("I've never seen", 'g'), ("such a huge thing", 'g')], "현재완료(경험) · such a + 형 + 명"),
  ("He was so terrified that he left the path by accident.", [("so terrified that", 'g')], "so ~ that … 너무 ~해서 …"),
  ("\"You put all of us in danger,\" said Travis to Eckels in an angry voice.", [("put all of us in danger", 'g')], "put A in danger"),
  ("Everything looked the same, except the big sign on the wall.", [("looked the same", 'g')], "look + 형용사"),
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
            if sp == '#': R += '</div><div class="grp"><div class="sec">%s</div>' % E(en); last = 'sec'; continue
            if en in MK:
                if en == cfg.get('split'): R += '</div>' + '\x00' + '<div>'; last = ''
                R += '</div><div class="grp"><div class="sec">%s</div>' % en; last = 'sec'
                if cfg.get('SEC'): R += '<div class="who"><span class="clue">%s</span></div>' % cfg['SEC'][en]
                continue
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
FS = {'6': (11.0, 10.0), '7': (10.2, 9.6), '8': (10.4, 9.4)}[LN]
if len(sys.argv) > 3: FS = (float(sys.argv[2]), float(sys.argv[3]))
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wv.css')).read().replace('FS1', str(FS[0])).replace('FS2', str(FS[1]))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
SUB = '중산중2 · 동아(윤정미) ' + cfg['title']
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
OUT = '/home/claude/out/m2wv/'; os.makedirs(OUT, exist_ok=True)
name = '중산중2_시험세계관_동아%s과_원문판.pdf' % LN
open(OUT + 'l%s.html' % LN, 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123})
    pg.goto('file://' + OUT + 'l%s.html' % LN); pg.wait_for_timeout(1500)
    print(no, 'overflow', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect();var m=0;[...c.querySelectorAll('*')].forEach(e=>{var q=e.getBoundingClientRect();m=Math.max(m,q.right-r.right,q.bottom-r.bottom)});return Math.round(m)})"),
          'free', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect(),m=0;[...c.children].forEach(e=>{var q=e.getBoundingClientRect();if(q.left>r.left+r.width/2-5)m=Math.max(m,q.bottom)});return Math.round(r.bottom-m)})"))
    pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True); b.close()
