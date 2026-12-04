# 12/4 중산중2 2학기 기말 적중예상 1·2회 — 1학기 2차 정기시험(선생님 사진) 문제 성향 그대로: 선택형 20(80점) + 논술형 5(20점), 번호별 유형·배점 같음
# 범위: 동아(윤정미) 6과 대화 · 7과 대화·본문 · 외부지문(고양) · 8과 본문. 지문은 앱 원문 줄 그대로 + 바꾼 곳만 S()(원문 조각 1회 assert)
import json, subprocess, re
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m2-donga-yoon-L7.js');process.stdout.write(JSON.stringify(window.PKG.days))"]))
D = {d['id']: d['passage'] for d in PK}
def Q(did, a, b, sp=False):
    out = []
    for k in range(a, b + 1):
        r = D[did][k]
        if r[0] == '#' or re.match(r'^[❶-❿]$', r[1]): continue
        out.append(('%s: %s' % (r[0], r[1])) if sp and r[0] else r[1])
    return out
def S(text, *subs):
    for old, new in subs:
        assert text.count(old) == 1, (old, text.count(old)); text = text.replace(old, new)
    return text
U = lambda lab, w: '<u>%s %s</u>' % (lab, w)
DLG = lambda ls: ''.join('<p class="dl">%s</p>' % l for l in ls)
P = lambda *ps: ''.join('<p>%s</p>' % p for p in ps)
C = '①②③④⑤'
PTS = [4, 3, 5, 5, 4, 3, 4, 5, 4, 4, 3, 3, 3, 4, 5, 3, 5, 4, 5, 4]
def X(core, notes, point): return (core, notes, point)
EX, WR = {}, {}
# ─────────────── 1회 ───────────────
k7b = '\n'.join(Q('k7b', 1, 9, True))
A = []
A.append(dict(src='7과 대화 5', grp='[1~2] 다음을 읽고 물음에 답하시오.', body=DLG(S(k7b, ('go for a boat ride. Which', 'go __(A)__ a boat ride. Which'), ('Going for a boat', 'Going __(A)__ a boat'), ("let's go for a boat", "let's go __(A)__ a boat")).split('\n')),
 stem='대화의 내용과 일치하는 것은?', en=False, ans=2,
 opts=['Emma는 지한이 불꽃놀이를 보러 올 것을 미리 알고 있었다.', '올해 불꽃놀이에는 중국, 이탈리아, 미국 세 나라만 참가한다.', '불꽃놀이는 오후 7시에 시작한다.', '지한은 자전거 타기가 보트 타기보다 더 재미있을 것이라고 생각한다.', '두 사람은 불꽃놀이가 끝난 뒤에 보트를 타기로 했다.'],
 ex=X("So, the fireworks start at 7 p.m. Right? → Yeah.", ["✘ What a surprise!(뜻밖이야) — 몰랐음", "✘ Don't forget Korea. → 한국도 참가", "✔ 오후 7시 시작", "✘ Going for a boat ride. I think it'll be more fun.", "✘ until then = 불꽃놀이 '전까지'"], "until then(그때까지)·What a surprise!·Don't forget ~ 같은 짧은 말이 함정")))
A.append(dict(src='7과 대화 5', stem='윗글의 빈칸 (A)에 공통으로 들어갈 말로 가장 적절한 것은?', body='', en=True, ans=1, opts=['in', 'for', 'on', 'to', 'with'], short=True,
 ex=X("go for a boat ride = 보트를 타러 가다", ["✘", "✔ go for a boat ride / Going for a boat ride", "✘", "✘", "✘"], "go for a walk / go for a ride — for 덩어리")))
A.append(dict(src='6·7과 대화 표현', stem='짝지어진 대화 중 가장 자연스럽지 <u>않은</u> 것은?', body='', en=True, ans=2,
 opts=['A: Which do you like more, tteokbokki or gimbap?<br>B: I like tteokbokki more. I like spicy food.', 'A: Can you recommend a good movie for me?<br>B: How about Spider-Man? It\'s really fun.',
       'A: What kinds of books do you usually read?<br>B: I usually read them at the library.', 'A: Why do you like the T-shirt better?<br>B: There is a nice picture of the festival on it.',
       "A: Let's go to the movies this weekend.<br>B: I'm sorry, but I can't. I have an exam on Monday."],
 ex=X("What kinds of ~? = 어떤 종류 → 종류로 답해야 함(sci-fi novels 등). 장소(at the library)는 ✘", ["✔ 선호 묻기 → more + 이유", "✔ 추천 요청 → How about ~?", "✘ 종류를 물었는데 장소로 답함", "✔ Why → 이유", "✔ 거절 + 이유"], "의문사(What kinds / Why / Which)에 맞는 대답인지")))
A.append(dict(src='7·8과 문법', stem='어법상 옳은 것은?', body='', en=True, ans=3,
 opts=['It is important remember dead people.', 'People call this day as the Day of the Dead.', 'I have seen a dinosaur last year.', 'It is wonderful to see flowers from around the world.', 'Eckels has just arrive in the jungle.'],
 ex=X("가주어 It + is + 형용사 + to부정사(진주어)", ["✘ remember → to remember", "✘ call A B (as ✘)", "✘ last year(과거 시점) + 현재완료 ✘ → I saw", "✔ It is wonderful to see ~", "✘ has just arrived (p.p.)"], "가주어 to부정사 · call A B · 현재완료 + 과거 시점 ✘")))
A.append(dict(src='8과 문법 · 현재완료', stem='밑줄 친 부분의 쓰임이 문맥상 옳은 것은?', body='', en=True, ans=1,
 opts=['I\'m hungry. I <u>have already eaten</u> lunch.', 'Mina isn\'t here. She <u>has gone</u> to Busan.', 'I don\'t know Paris well. I <u>have visited</u> it many times.',
       'I <u>have never seen</u> a T. rex. I saw one at the museum yesterday.', 'The room is dark. I <u>have just turned on</u> the light.'],
 ex=X("has gone to = 가 버려서 지금 여기 없음 → Mina isn't here와 맞음", ["✘ 이미 먹었는데 배고픔", "✔ has gone to(결과) = 지금 없음", "✘ 여러 번 가 봤는데 잘 모름", "✘ 본 적 없다 ↔ 어제 봤다", "✘ 막 불을 켰는데 어두움"], "현재완료 의미(경험·결과·완료)가 앞뒤 문장과 맞는지")))
d3 = ' '.join(Q('d3', 1, 22))
d3m = S(d3, ('Is it possible?" asked', 'Is ' + U('ⓐ', 'it') + ' possible?" asked'), ('take me there now', 'take me ' + U('ⓑ', 'there') + ' now'), ('he continued', U('ⓒ', 'he') + ' continued'),
        ('follow his instructions', 'follow ' + U('ⓓ', 'his') + ' instructions'), ('not leave it at', 'not leave ' + U('ⓔ', 'it') + ' at'), ('something unthinkable', 'something __(A)__'))
A.append(dict(src='8과 본문 ❶❷', grp='[6~8] 다음을 읽고 물음에 답하시오.', body=P(d3m), stem='윗글의 빈칸 (A)에 들어갈 말로 가장 적절한 것은?', en=True, ans=0, short=True,
 opts=['unthinkable', 'unchanged', 'ordinary', 'helpful', 'simple'],
 ex=X("작은 변화가 미래에 '상상할 수 없는' 일을 일으킬 수 있음(-thing + 형용사)", ["✔ something unthinkable", "✘ 변하지 않은 ✘", "✘ 평범한 ✘", "✘ 도움이 되는 ✘", "✘ 간단한 ✘"], "경고(must not, Do not touch) 다음 → 위험한 결과")))
A.append(dict(src='8과 본문 ❶❷', stem='윗글의 밑줄 친 ⓐ~ⓔ가 지칭하는 것으로 옳지 <u>않은</u> 것은?', body='', en=True, ans=2,
 opts=['ⓐ: seeing a dinosaur', 'ⓑ: the jungle of 60 million years ago', 'ⓒ: Travis', 'ⓓ: Travis', 'ⓔ: the path'],
 ex=X("\"This is Travis, your travel guide,\" he continued. → 말한 사람은 Mr. Parker", ["✔ 공룡을 보는 것이 가능한가", "✔ 6천만 년 전 정글", "✘ he = Mr. Parker (Travis를 소개하는 사람)", "✔ his instructions = 안내원 Travis의 지시", "✔ the path over there"], "소개하는 사람 ≠ 소개받는 사람")))
A.append(dict(src='8과 본문 ❶❷', stem='윗글에서 답을 찾을 수 <u>없는</u> 질문은?', body='', en=True, ans=4,
 opts=['Who is the founder of Time Travel?', 'How many other travelers were in the time machine?', 'When does the time machine leave?', 'What must the travelers not do in the jungle?', 'How much did Eckels pay for the trip?'],
 ex=X("여행 비용은 나오지 않아요.", ["✔ Mr. Parker", "✔ two other travelers", "✔ in 10 minutes", "✔ leave the path / touch anything", "✘ 언급 없음"], "숫자·비용 질문은 본문에 그 숫자가 있는지")))
d1 = ' '.join(Q('d1', 1, 16))
d1m = S(d1, ('Surprisingly, the fallas', '__(A)__, the fallas'), ('dark, so the people', 'dark, __(B)__ the people'), ('Because the sun hardly', '__(C)__ the sun hardly'))
A.append(dict(src='7과 본문 ❶❷', grp='[9~10] 다음을 읽고 물음에 답하시오.', body=P(d1m), stem='윗글의 내용과 일치하지 <u>않는</u> 것은?', en=True, ans=3,
 opts=['The Fallas festival celebrates the coming of spring.', 'The fallas are giant statues made of wood.', 'The fallas are burned on the last day of the festival.', 'In Sweden, the sun sets early during the Midsummer festival.', 'People dance around a tall pole during the Midsummer festival.'],
 ex=X("the sun hardly sets(거의 지지 않음) → 밤새 축제를 즐김", ["✔ celebrate the coming of spring", "✔ giant wooden statues", "✔ on the last day", "✘ hardly sets ↔ sets early", "✔ traditional dances around it(pole)"], "hardly = 거의 ~않다 (부정의 뜻)")))
A.append(dict(src='7과 본문 ❶❷', stem='윗글의 빈칸 (A)~(C)에 들어갈 표현으로 옳은 것은?', body='', en=True, ans=1, tbl=True,
 opts=['However ····· so ····· Because', 'Surprisingly ····· so ····· Because', 'Surprisingly ····· but ····· Although', 'However ····· but ····· Because', 'Unfortunately ····· so ····· Although'],
 ex=X("(A) 축제의 주인공을 '놀랍게도' 태움 (B) 겨울이 길고 어두움 → '그래서' 여름을 환영 (C) 해가 거의 안 지기 '때문에' 밤새 즐김", ["✘ (A) 대조 아님", "✔ Surprisingly – so – Because", "✘ (B)(C) ✘", "✘ (A)(B) ✘", "✘ (A)(C) ✘"], "원인 → 결과(so) / 이유(Because)")))
A.append(dict(src='7·8과 어휘', stem='동사와 그 명사형의 연결이 옳지 <u>않은</u> 것은?', body='', en=True, ans=4, short=True,
 opts=['celebrate - celebration', 'decorate - decoration', 'recommend - recommendation', 'instruct - instruction', 'arrive - arrivement'],
 ex=X("arrive의 명사형은 arrival", ["✔", "✔", "✔", "✔", "✘ arrival"], "-tion / -al 명사형")))
d2 = ' '.join(Q('d2', 1, 16))
d2m = S(d2, ('once a year', U('ⓐ', 'once a year')), ('set up altars', U('ⓑ', 'set up altars')), ('dress up like skeletons', U('ⓒ', 'dress up like skeletons')),
        ('Is it possible to do so?', U('ⓓ', 'Is it possible to do so?')), ("it doesn't matter", U('ⓔ', "it doesn't matter")), ('They believe it is important', 'They believe __(A)__ is important'))
A.append(dict(src='7과 본문 ❸❹', grp='[12~14] 다음을 읽고 물음에 답하시오.', body=P(d2m), stem='윗글의 빈칸 (A)에 들어갈 말로 옳은 것은?', en=True, ans=2, short=True, opts=['this', 'that', 'it', 'what', 'there'],
 ex=X("가주어 it ~ to remember dead people(진주어)", ["✘", "✘", "✔ it is important to remember", "✘", "✘"], "believe (that) 가주어 it + is + 형용사 + to부정사")))
A.append(dict(src='7과 본문 ❸❹', stem='윗글의 밑줄 친 ⓐ~ⓔ의 우리말 해석으로 옳은 것은?', body='', en=False, ans=3,
 opts=['ⓐ: 옛날 옛적에', 'ⓑ: 제단을 치우다', 'ⓒ: 해골을 좋아하다', 'ⓓ: 그렇게 하는 것이 가능할까?', 'ⓔ: 그것은 중요하다'],
 ex=X("Is it possible to do so? = 그렇게(순록보다 빨리 달리는 것) 하는 것이 가능할까?", ["✘ 일 년에 한 번", "✘ 제단을 차리다", "✘ 해골처럼 차려입다", "✔", "✘ 상관없다(중요하지 않다)"], "doesn't matter = 상관없다")))
A.append(dict(src='7과 본문 ❸❹', stem='윗글의 내용과 일치하는 것은?', body='', en=False, ans=1,
 opts=['멕시코 사람들은 죽은 사람들이 매달 집에 돌아온다고 믿는다.', '죽은 자의 날 축제는 11월 1일과 2일에 열린다.', '사람들은 묘지에 제단을 차리고 집에서 큰 파티를 한다.', 'Fur Rondy 축제는 2월 초에 열린다.', '순록 달리기에서 사람들은 순록보다 빨리 달린다.'],
 ex=X("To welcome dead people, Mexicans hold a festival on November 1 and 2.", ["✘ once a year(일 년에 한 번)", "✔", "✘ 집에 제단, 묘지에서 파티 (반대)", "✘ At the end of February(2월 말)", "✘ Not really(실제로는 못 이김)"], "장소 바꿔치기(집 ↔ 묘지)")))
A.append(dict(src='8과 문법', stem='어법상 옳은 것은?', body='', en=True, ans=4,
 opts=['I want to eat cold something.', 'She has lived in Seoul since five years.', 'I have lost my bag yesterday.', 'Is there interesting anything on TV?', 'Have you ever been to Spain?'],
 ex=X("Have you ever been to ~? = ~에 가 본 적 있니?(경험)", ["✘ something cold", "✘ for five years", "✘ yesterday → I lost", "✘ anything interesting", "✔"], "-thing + 형용사 · for 기간 / since 시점")))
A.append(dict(src='8과 본문 ❻', stem='빈칸에 들어갈 표현으로 가장 적절한 것은?', body='<div class="box">Eckels left the path and killed a small butterfly 60 million years ago.<br>Because of this, ______________________.</div>', en=True, ans=0,
 opts=['the spelling on the sign changed', 'everything in the present stayed the same', 'Mr. Keith became president again', 'the T. rex followed them home', 'Travis praised Eckels for his courage'],
 ex=X("돌아와 보니 간판의 철자가 바뀌고 대통령도 바뀜", ["✔ NAIM ANY YEER …", "✘ 바뀜", "✘ it was not Mr. Keith", "✘", "✘"], "작은 변화 → 미래(현재)가 바뀜")))
k6b = Q('k6b', 1, 9, True)
o17 = '<div class="box"><p class="dl">%s</p><p class="dl">(A) %s</p><p class="dl">(B) %s</p><p class="dl">(C) %s</p><p class="dl">(D) %s</p></div>' % (k6b[0], k6b[3], k6b[1], k6b[2], k6b[4])
rest = S('\n'.join(k6b[5:]), ('What about Audrey', 'What __ⓐ__ Audrey'), ('lot of volunteer work', 'lot of __ⓑ__ work'))
A.append(dict(src='6과 대화 5', grp='[17~18] 다음을 읽고 물음에 답하시오.', body=o17 + DLG(rest.split('\n')), stem='윗글의 (A)~(D)는 소미와 Liam의 대화이다. 소미의 첫 번째 말에 이어질 대화 순서로 가장 자연스러운 것은?', en=True, ans=2,
 opts=['(A) - (B) - (C) - (D)', '(B) - (A) - (C) - (D)', '(B) - (C) - (A) - (D)', '(C) - (B) - (D) - (A)', '(D) - (B) - (C) - (A)'],
 ex=X("도와줘 → (B) 어떤 종류의 책? → (C) 남을 도운 유명인, 에세이 → (A) 누구에 대해? → (D) 슈바이처 말고 추천해 줘", ["✘", "✘ (A) 질문 전에 에세이 이야기가 먼저", "✔ (B)-(C)-(A)-(D)", "✘", "✘"], "질문 → 대답 짝 찾기")))
A.append(dict(src='6과 대화 5', stem='윗글의 빈칸 ⓐ, ⓑ에 들어갈 말로 옳은 것은?', body='', en=True, ans=0, tbl=True,
 opts=['about ····· volunteer', 'about ····· office', 'for ····· volunteer', 'for ····· office', 'with ····· volunteer'],
 ex=X("ⓐ What about ~? = ~는 어때?(추천) ⓑ volunteer work 자원봉사", ["✔", "✘ ⓑ", "✘ ⓐ", "✘", "✘ ⓐ"], "What about / How about + 추천")))
A.append(dict(src='6·8과 문법', stem='어법상 옳지 <u>않은</u> 것은?', body='', en=True, ans=0,
 opts=["I don't want you do anything foolish.", "I'm looking for books on famous people who helped others.", 'He felt the machine moving under his feet.', "There's a time machine that leaves in 10 minutes.", 'The T. rex heard Travis and turned its head toward him.'],
 ex=X("want + 목적어 + to부정사 → want you to do", ["✘ to do", "✔ 사람 선행사 who", "✔ feel + 목적어 + -ing", "✔ 사물 선행사 that + 단수 동사", "✔ 동사 두 개(heard, turned) and로 연결"], "want / ask / tell + 목적어 + to부정사")))
A.append(dict(src='7과 대화 3', stem='상황을 참고할 때, 빈칸에 들어갈 말로 가장 적절한 것은?', body='<div class="box">(상황: 축제 기념품 가게에서 두 사람이 티셔츠와 모자를 보며 기념품을 고르고 있다.)<br>B: ______________________<br>G: I like the T-shirt better. There is a nice picture of the festival on it.</div>', en=True, ans=3,
 opts=['Where did you buy the T-shirt?', 'How much is the T-shirt?', "Why don't you buy a cap?", 'Which do you like better, the T-shirt or the cap?', 'What kinds of souvenirs do you like?'],
 ex=X("I like A better → 둘 중 선호 묻기(Which do you like better, A or B?)", ["✘", "✘", "✘", "✔", "✘ 종류 질문 → better와 안 맞음"], "better = 둘을 비교한 대답")))
EX[1] = A
WR[1] = [
 dict(n='논술형1', pts=3, stem='우리말 해석에 맞는 표현을 &lt;조건&gt;에 맞게 영어로 서술하시오. [3점]', body='<div class="box">We ______________ Max.<br>우리는 우리 개를 Max라고 부른다.</div><div class="cond">&lt;조건&gt; ◦ 3개 단어로 쓸 것 ◦ 반드시 동사 call을 활용할 것</div>',
      blanks=[('', ['call our dog'], False, 3)], model='call our dog', ex=X("call A B = A를 B라고 부르다 (as ✘)", ["We call our dog Max."], "call + 목적어 + 명사(보어)")),
 dict(n='논술형2', pts=4, stem='주어진 표현들을 &lt;조건&gt;에 맞게 배열하여 한 문장으로 서술하시오. [4점]', body='<div class="box">left / so / he / that / the path / terrified / Eckels / was / by accident</div><div class="cond">&lt;조건&gt; ◦ \'Eckels는 너무 겁에 질려서 실수로 길을 벗어났다.\'라는 의미를 전달할 것</div>',
      blanks=[('', ['Eckels was so terrified that he left the path by accident'], False, 4)], model='Eckels was so terrified that he left the path by accident.', ex=X("so + 형용사 + that + 주어 + 동사 = 너무 ~해서 …하다", ["Eckels was so terrified that he left the path by accident."], "so ~ that 결과")),
 dict(n='논술형3', pts=5, stem='다음 물음에 답하시오. [총 5점]<br>[3-1] 우리말 해석에 맞게 빈칸에 알맞은 말을 3단어로 쓰시오. [2점]<br>[3-2] 우리말 해석에 맞는 표현을 &lt;조건&gt;에 맞게 영어로 서술하시오. [3점]',
      body='<div class="box">[3-1] They ______________ to the present safely.<br>그들은 안전하게 현재로 막 돌아왔다.</div><div class="box">[3-2] ____________________________.<br>나는 무언가 차가운 것을 마시고 싶다.</div><div class="cond">&lt;조건&gt; ◦ 동사 want와 drink를 활용할 것 ◦ something과 cold를 활용할 것</div>',
      blanks=[('3-1', ["have just returned", "'ve just returned"], False, 2), ('3-2', ['I want to drink something cold'], False, 3)], model="3-1 have just returned / 3-2 I want to drink something cold.",
      ex=X("3-1 현재완료(완료) have just + p.p. 3-2 -thing + 형용사", ["They have just returned to the present safely.", "I want to drink something cold."], "현재완료 · something + 형용사")),
 dict(n='논술형4', pts=4, stem='주어진 문장을 &lt;조건&gt;에 맞게 같은 의미의 한 문장으로 서술하시오. [4점]', body='<div class="box">To run faster than reindeer is not possible.</div><div class="cond">&lt;조건&gt; ◦ 가주어 It을 활용할 것 ◦ 주어진 문장과 같은 의미를 전달할 것</div>',
      blanks=[('', ['It is not possible to run faster than reindeer'], False, 4)], model='It is not possible to run faster than reindeer.', ex=X("to부정사 주어 → 가주어 It + is + (not) 형용사 + to부정사", ["It is not possible to run faster than reindeer."], "가주어 It · 진주어 to부정사")),
 dict(n='논술형5', pts=4, stem='Eckels가 충격을 받은(was shocked) 가장 직접적인 이유를 우리말로 서술하시오. [4점]', body=P(' '.join(Q('d4', 25, 40))),
      blanks=[('', ['과거에서 길을 벗어나 나비를 죽인 작은 일 때문에 현재(간판 철자·대통령)가 바뀌었기 때문'], True, 4)],
      model='(예) 6천만 년 전 정글에서 길을 벗어나 작은 나비를 죽였는데, 그 작은 일 때문에 현재(간판 철자, 새 대통령)가 바뀌었다는 것을 알게 되었기 때문', ex=X("신발 진흙 속 죽은 나비 → 간판 철자·대통령이 바뀐 원인", ["채점 기준: ① 나비를 죽인 것(과거에서 길을 벗어남) ② 그 때문에 현재가 바뀜 — 둘 다 써야 만점"], "결과(바뀐 현재) + 원인(죽은 나비)을 함께")),
]
# ─────────────── 2회 ───────────────
B = []
k6b2 = S('\n'.join(Q('k6b', 1, 9, True)), ('Who do you want to write about?', 'Who do you want to write __(A)__?'), ('thinking about Dr.', 'thinking __(A)__ Dr.'), ('can write about her', 'can write __(A)__ her'))
B.append(dict(src='6과 대화 5', grp='[1~2] 다음을 읽고 물음에 답하시오.', body=DLG(k6b2.split('\n')), stem='대화의 내용과 일치하는 것은?', en=False, ans=1,
 opts=['소미는 수학 숙제를 하기 위해 책을 찾고 있다.', '소미는 다른 사람들을 도운 유명한 사람들에 관한 책을 찾고 있다.', '소미는 처음부터 Audrey Hepburn에 대해 쓰려고 했다.', 'Liam은 Dr. Schweitzer에 대해 써 보라고 추천했다.', '소미는 Audrey Hepburn이 배우였다는 사실을 몰랐다.'],
 ex=X("I'm looking for books on famous people who helped others.", ["✘ 에세이 숙제", "✔", "✘ 슈바이처를 생각하다가 추천받음", "✘ 소미가 슈바이처를 생각, Liam은 Audrey Hepburn 추천", "✘ I know she was a famous actor"], "누가 누구를 추천했는지")))
B.append(dict(src='6과 대화 5', stem='윗글의 빈칸 (A)에 공통으로 들어갈 말로 가장 적절한 것은?', body='', en=True, ans=2, short=True, opts=['of', 'for', 'about', 'to', 'with'],
 ex=X("write about ~ / think about ~ = ~에 대해", ["✘", "✘", "✔", "✘", "✘"], "write about / think about")))
B.append(dict(src='6·7과 대화 표현', stem='짝지어진 대화 중 가장 자연스럽지 <u>않은</u> 것은?', body='', en=True, ans=2,
 opts=['A: Which of the two do you like better?<br>B: I like tteokbokki much better.', "A: Can you recommend a science magazine for me?<br>B: Sure. You'll love this one.",
       "A: Let's go to the movies this weekend.<br>B: I'm sorry, but I can. I have an exam.", "A: How about this bag?<br>B: It's too big. I think it'll be heavy, too.", 'A: Why do you like them more?<br>B: Well, yellow is my favorite color.'],
 ex=X("I'm sorry, but 뒤에는 거절(I can't)이 와야 함", ["✔", "✔", "✘ but I can't", "✔", "✔"], "사과 + but + 거절")))
B.append(dict(src='7·8과 문법', stem='어법상 옳은 것은?', body='', en=True, ans=0,
 opts=["I've visited Jeju three times.", 'It is easy learn English.', 'They call him as a hero.', 'I want new something.', 'When have you finished your homework?'],
 ex=X("현재완료(경험) + three times", ["✔", "✘ to learn", "✘ call him a hero", "✘ something new", "✘ When + 현재완료 ✘ → When did you finish"], "When과 현재완료는 같이 못 씀")))
B.append(dict(src='8과 문법 · 현재완료', stem='밑줄 친 부분의 쓰임이 문맥상 옳은 것은?', body='', en=True, ans=3,
 opts=['My dad <u>has gone</u> to Busan, so he is at home now.', 'We <u>have just finished</u> lunch, so we are very hungry.', 'She <u>has never eaten</u> pizza, so she knows its taste well.',
       'I <u>have lived</u> here since I was five, so I know this town well.', 'He <u>has lost</u> his phone, so he can call me now.'],
 ex=X("다섯 살부터 쭉 살아 옴(계속) → 이 동네를 잘 앎", ["✘ 가 버렸는데 집에 있음", "✘ 막 먹었는데 배고픔", "✘ 먹어 본 적 없는데 맛을 앎", "✔", "✘ 잃어버렸는데 전화 가능"], "현재완료 결과·경험이 so 뒤와 맞는지")))
d4 = ' '.join(Q('d4', 1, 23))
d4m = S(d4, ('"It ... is huge.', '"' + U('ⓐ', 'It') + ' ... is huge.'), ("want it to see you", 'want ' + U('ⓑ', 'it') + ' to see you'), ('its head toward him', 'its head toward ' + U('ⓒ', 'him')),
        ('put all of us in', 'put all of ' + U('ⓓ', 'us') + ' in'), ('mud on my shoes', 'mud on ' + U('ⓔ', 'my') + ' shoes'), ('He was so terrified that', 'He was so __(A)__ that'))
B.append(dict(src='8과 본문 ❹❺', grp='[6~8] 다음을 읽고 물음에 답하시오.', body=P(d4m), stem='윗글의 빈칸 (A)에 들어갈 말로 가장 적절한 것은?', en=True, ans=4, short=True,
 opts=['excited', 'bored', 'relieved', 'proud', 'terrified'],
 ex=X("거대한 티라노 → 숨을 못 쉼, 도망침 → '겁에 질려서' 실수로 길을 벗어남", ["✘", "✘", "✘", "✘", "✔"], "I'm so scared / Get me out of here!")))
B.append(dict(src='8과 본문 ❹❺', stem='윗글의 밑줄 친 ⓐ~ⓔ가 지칭하는 것으로 옳지 <u>않은</u> 것은?', body='', en=True, ans=2,
 opts=['ⓐ: the T. rex', 'ⓑ: the T. rex', 'ⓒ: Eckels', 'ⓓ: Travis and the other travelers', "ⓔ: Eckels's"],
 ex=X("The T. rex heard Travis and turned its head toward him → him = Travis", ["✔", "✔ 티라노가 너를 보면 안 됨", "✘ him = Travis(소리친 사람)", "✔ 모두를 위험에 빠뜨림", "✔ Eckels의 신발"], "heard A and turned toward him → him = A")))
B.append(dict(src='8과 본문 ❹❺', stem='윗글에서 답을 찾을 수 <u>없는</u> 질문은?', body='', en=True, ans=0,
 opts=['How old was the T. rex?', 'How far away was the T. rex when it appeared?', 'What did Travis tell Eckels to do?', 'Why did Eckels leave the path?', 'What was on Eckels\'s shoes?'],
 ex=X("티라노의 나이는 나오지 않아요.", ["✘ 언급 없음", "✔ One hundred meters away", "✔ Turn around, and walk quietly back", "✔ so terrified", "✔ a little mud"], "본문에 숫자가 있는 것(100m)과 없는 것 구분")))
d2b = ' '.join(Q('d2', 1, 16))
d2bm = S(d2b, ('To welcome dead people', '__(A)__ welcome dead people'), ('So, people set up', '__(B)__, people set up'), ('events such as the Running', 'events __(C)__ the Running'))
B.append(dict(src='7과 본문 ❸❹', grp='[9~10] 다음을 읽고 물음에 답하시오.', body=P(d2bm), stem='윗글의 내용과 일치하지 <u>않는</u> 것은?', en=True, ans=3,
 opts=['Many Mexicans believe dead people come back home once a year.', 'The Day of the Dead festival is held on November 1 and 2.', 'In some areas, people wear skeleton costumes and hold parades.',
       'The Fur Rondy festival is one of the biggest summer festivals in the world.', 'People in the reindeer race wear fun costumes.'],
 ex=X("one of the biggest winter festivals", ["✔", "✔", "✔ dress up like skeletons", "✘ summer ↔ winter", "✔ wear fun costumes"], "one of the + 최상급 + 복수명사 — 계절 단어 확인")))
B.append(dict(src='7과 본문 ❸❹', stem='윗글의 빈칸 (A)~(C)에 들어갈 표현으로 옳은 것은?', body='', en=True, ans=0, tbl=True,
 opts=['To ····· So ····· such as', 'To ····· But ····· because of', 'For ····· So ····· such as', 'For ····· But ····· such as', 'To ····· So ····· because of'],
 ex=X("(A) ~하기 위해(To + 동사원형) (B) 죽은 이를 기억하는 게 중요 → 그래서 (C) ~와 같은(예시)", ["✔", "✘ (B)(C)", "✘ For + 동사원형 ✘", "✘", "✘ (C)"], "목적 to부정사 · 예시 such as")))
B.append(dict(src='7·8과 어휘', stem='동사와 그 명사형의 연결이 옳지 <u>않은</u> 것은?', body='', en=True, ans=3, short=True,
 opts=['explain - explanation', 'believe - belief', 'decide - decision', 'celebrate - celebratement', 'invite - invitation'],
 ex=X("celebrate의 명사형은 celebration", ["✔", "✔", "✔", "✘ celebration", "✔"], "-ation")))
d1b = ' '.join(Q('d1', 1, 16))
d1bm = S(d1b, ('takes place from', U('ⓐ', 'takes place') + ' from'), ('hundreds of them', U('ⓑ', 'hundreds of') + ' them'), ('Burning them symbolizes', U('ⓒ', 'Burning them symbolizes')),
         ('especially welcome summer', U('ⓓ', 'especially welcome summer')), ('hardly sets', U('ⓔ', 'hardly sets')), ('They call it the Midsummer', 'They call __(A)__ the Midsummer'))
B.append(dict(src='7과 본문 ❶❷', grp='[12~14] 다음을 읽고 물음에 답하시오.', body=P(d1bm), stem='윗글의 빈칸 (A)에 들어갈 말로 옳은 것은?', en=True, ans=1, short=True, opts=['them', 'it', 'its', 'that', 'they'],
 ex=X("They call it the Midsummer festival. (it = 그 특별한 축제)", ["✘ 복수 ✘", "✔", "✘ 소유격", "✘", "✘ 주격"], "call + 목적어(목적격) + 명사")))
B.append(dict(src='7과 본문 ❶❷', stem='윗글의 밑줄 친 ⓐ~ⓔ의 우리말 해석으로 옳은 것은?', body='', en=False, ans=2,
 opts=['ⓐ: 자리를 차지하다', 'ⓑ: 수십 개의', 'ⓒ: 그것들을 태우는 것은 상징한다', 'ⓓ: 특별한 여름을 맞이한다', 'ⓔ: 힘들게 진다'],
 ex=X("Burning them(동명사 주어) symbolizes ~ = 그것들을 태우는 것은 ~을 상징한다", ["✘ 열리다", "✘ 수백 개의", "✔", "✘ 특히 여름을 환영한다", "✘ 거의 지지 않는다"], "hundreds(수백) · hardly(거의 ~않다)")))
B.append(dict(src='7과 본문 ❶❷', stem='윗글의 내용과 일치하는 것은?', body='', en=False, ans=3,
 opts=['Fallas 축제는 여름이 오는 것을 축하한다.', 'Fallas는 도시의 한 곳에만 세워진다.', '하지 축제 동안 사람들은 긴 장대를 눈과 얼음으로 장식한다.', '하지 축제는 6월 19일과 25일 사이의 금요일 저녁에 시작한다.', '스웨덴에서는 이 시기에 해가 일찍 져서 밤에 축제를 즐긴다.'],
 ex=X("The festival starts on the Friday evening between June 19 and 25", ["✘ spring(봄)", "✘ all over the city", "✘ flowers and green leaves", "✔", "✘ hardly sets(거의 안 짐)"], "계절·장소·재료 바꿔치기")))
B.append(dict(src='7·8과 문법', stem='어법상 옳은 것은?', body='', en=True, ans=4,
 opts=['There is wrong something with my computer.', 'I have finished my homework two hours ago.', 'We call our dog as Max.', 'He has been to China last year.', 'It is not easy for me to wake up early.'],
 ex=X("가주어 It + is + 형용사 + for 목적격 + to부정사", ["✘ something wrong", "✘ ago → I finished", "✘ call our dog Max", "✘ last year → He went", "✔"], "현재완료는 ago·last year와 함께 쓰지 않음")))
gy = ' '.join(Q('exgy', 2, 6))
B.append(dict(src='외부지문 · 고양국제꽃박람회', stem='다음 글의 내용과 일치하지 <u>않는</u> 것은?', body=P('<b>Goyang International Flower Festival</b><br>' + gy), en=False, ans=1,
 opts=['이 축제는 매년 봄에 열린다.', '방문객들은 주로 한국의 꽃만 볼 수 있다.', '축제는 일산 호수공원에서 열린다.', '방문객들은 꽃 쇼와 콘서트도 즐길 수 있다.', '이 축제는 모든 연령대의 사람들에게 인기가 있다.'],
 ex=X("flowers from many countries / from around the world → 여러 나라의 꽃", ["✔ every spring", "✘ 여러 나라의 꽃", "✔ at Ilsan Lake Park", "✔ flower shows, concerts", "✔ popular with people of all ages"], "many countries ↔ 한국만 — 범위 바꿔치기")))
k7b2 = Q('k7b', 1, 9, True)
o17b = '<div class="box"><p class="dl">%s</p><p class="dl">(A) %s</p><p class="dl">(B) %s</p><p class="dl">(C) %s</p><p class="dl">(D) %s</p></div>' % (k7b2[0], k7b2[2], k7b2[1], k7b2[4], k7b2[3])
rest2 = S('\n'.join(k7b2[5:]), ('together until then', 'together __ⓐ__ then'), ("it'll be more fun", "it'll be __ⓑ__ fun"))
B.append(dict(src='7과 대화 5', grp='[17~18] 다음을 읽고 물음에 답하시오.', body=o17b + DLG(rest2.split('\n')), stem='윗글의 (A)~(D)는 Emma와 지한의 대화이다. Emma의 첫 번째 말에 이어질 대화 순서로 가장 자연스러운 것은?', en=True, ans=0,
 opts=['(B) - (A) - (D) - (C)', '(B) - (D) - (A) - (C)', '(C) - (A) - (B) - (D)', '(A) - (B) - (D) - (C)', '(D) - (B) - (A) - (C)'],
 ex=X("뜻밖이야 → (B) 너도 불꽃놀이 보러? → (A) 응, 중국·이탈리아·미국 참가 → (D) 한국도 잊지 마 → (C) 물론 한국도, 7시 시작 맞지?", ["✔", "✘ (D)는 (A) 다음", "✘", "✘ (A)가 먼저 ✘", "✘"], "Don't forget Korea. ↔ Of course, Korea, too.")))
B.append(dict(src='7과 대화 5', stem='윗글의 빈칸 ⓐ, ⓑ에 들어갈 말로 옳은 것은?', body='', en=True, ans=2, tbl=True,
 opts=['since ····· more', 'until ····· most', 'until ····· more', 'since ····· most', 'after ····· most'],
 ex=X("ⓐ until then = 그때(7시)까지 ⓑ it'll be more fun 더 재미있을 것", ["✘ ⓐ", "✘ ⓑ 최상급 ✘(둘 비교)", "✔", "✘", "✘"], "둘 중 비교 → 비교급 more")))
B.append(dict(src='6·7·8과 문법', stem='어법상 옳지 <u>않은</u> 것은?', body='', en=True, ans=4,
 opts=['Playing VR games is OK, too.', 'They call this day the Day of the Dead.', "I've never seen such a huge thing.", 'Everyone is just having fun!', 'It is important remember dead people.'],
 ex=X("가주어 it ~ to부정사 → to remember", ["✔ 동명사 주어 + 단수", "✔ call A B", "✔ 현재완료 경험", "✔ Everyone + 단수", "✘ to remember"], "가주어 It 뒤 진주어는 to부정사")))
B.append(dict(src='7과 대화 4', stem='상황을 참고할 때, 빈칸에 들어갈 말로 가장 적절한 것은?', body='<div class="box">(상황: 꽃 축제에서 빨간 꽃과 노란 꽃이 가득한 꽃밭을 보며 두 사람이 이야기한다.)<br>B: ______________________<br>G: Well, yellow is my favorite color.</div>', en=True, ans=4,
 opts=['What color is your bag?', 'How many flowers are there?', 'Where can I buy flowers?', 'When did you plant the flowers?', 'Why do you like the yellow flowers more?'],
 ex=X("Well, yellow is my favorite color. = 이유 → Why ~?", ["✘", "✘", "✘", "✘", "✔"], "이유 대답 → Why 질문")))
EX[2] = B
WR[2] = [
 dict(n='논술형1', pts=3, stem='우리말 해석에 맞는 표현을 &lt;조건&gt;에 맞게 영어로 서술하시오. [3점]', body='<div class="box">The machine ______________.<br>기계가 방금 멈췄다.</div><div class="cond">&lt;조건&gt; ◦ 3개 단어로 쓸 것 ◦ 반드시 동사 stop을 활용할 것</div>',
      blanks=[('', ['has just stopped'], False, 3)], model='has just stopped', ex=X("현재완료(완료) has just + p.p. (주어 단수 → has, stop → stopped)", ["The machine has just stopped."], "just는 have와 p.p. 사이")),
 dict(n='논술형2', pts=4, stem='주어진 표현들을 &lt;조건&gt;에 맞게 배열하여 한 문장으로 서술하시오. [4점]', body='<div class="box">is / it / the fireworks / to / exciting / watch</div><div class="cond">&lt;조건&gt; ◦ \'불꽃놀이를 보는 것은 신난다.\'라는 의미를 전달할 것</div>',
      blanks=[('', ['It is exciting to watch the fireworks'], False, 4)], model='It is exciting to watch the fireworks.', ex=X("가주어 It + is + 형용사 + to부정사", ["It is exciting to watch the fireworks."], "가주어 It")),
 dict(n='논술형3', pts=5, stem='다음 물음에 답하시오. [총 5점]<br>[3-1] 우리말 해석에 맞게 빈칸에 알맞은 말을 3단어로 쓰시오. [2점]<br>[3-2] 우리말 해석에 맞는 표현을 &lt;조건&gt;에 맞게 영어로 서술하시오. [3점]',
      body='<div class="box">[3-1] I ______________ Sweden.<br>나는 스웨덴에 가 본 적이 있다.</div><div class="box">[3-2] ____________________________.<br>그는 어떤 어리석은 일도 하지 않았다.</div><div class="cond">&lt;조건&gt; ◦ anything과 foolish를 활용할 것 ◦ 동사 do를 활용하여 5단어로 쓸 것</div>',
      blanks=[('3-1', ['have been to', "'ve been to"], False, 2), ('3-2', ["He didn't do anything foolish"], False, 3)], model="3-1 have been to / 3-2 He didn't do anything foolish.",
      ex=X("3-1 현재완료(경험) have been to 3-2 anything + 형용사", ["I have been to Sweden.", "He didn't do anything foolish."], "have been to(가 본 적 있다) · -thing + 형용사")),
 dict(n='논술형4', pts=4, stem='주어진 두 문장을 &lt;조건&gt;에 맞게 한 문장으로 서술하시오. [4점]', body='<div class="box">Eckels felt the machine.<br>It was moving under his feet.</div><div class="cond">&lt;조건&gt; ◦ 지각동사 felt를 활용할 것 ◦ \'Eckels는 기계가 발밑에서 움직이는 것을 느꼈다.\'라는 의미를 전달할 것</div>',
      blanks=[('', ['Eckels felt the machine moving under his feet', 'Eckels felt the machine move under his feet'], False, 4)], model='Eckels felt the machine moving under his feet.', ex=X("지각동사 feel + 목적어 + -ing(동사원형)", ["Eckels felt the machine moving(move) under his feet."], "지각동사 + 목적어 + -ing / 원형")),
 dict(n='논술형5', pts=4, stem='Travis가 여행객들에게 길을 벗어나지 말고 아무것도 만지지 말라고 한 가장 직접적인 이유를 우리말로 서술하시오. [4점]', body=P(' '.join(Q('d3', 17, 22))),
      blanks=[('', ['실수로 무언가를 죽일 수 있고, 과거의 작은 변화가 미래에 상상할 수 없는 일을 일으킬 수 있기 때문'], True, 4)],
      model='(예) 실수로 무언가를 죽일 수 있고, 과거에서 생긴 작은 변화가 미래에 상상할 수 없는 일을 일으킬 수 있기 때문', ex=X("You might kill something by accident. A little change here can cause something unthinkable in the future.", ["채점 기준: ① 실수로 무언가를 죽일 수 있음 ② 작은 변화가 미래에 큰(상상 못 할) 일을 일으킴 — 둘 다 써야 만점"], "명령 바로 뒤 문장이 이유")),
]
from collections import Counter
for k in (1, 2):
    assert len(EX[k]) == 20 and sum(PTS) == 80 and sum(w['pts'] for w in WR[k]) == 20
    for it in EX[k]: assert len(it['opts']) == 5 and len(it['ex'][1]) == 5, it['stem']
    print(k, '회', ''.join(C[i['ans']] for i in EX[k]), dict(Counter(C[i['ans']] for i in EX[k])))
