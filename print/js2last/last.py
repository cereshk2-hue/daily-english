# 12/8 중산중2 시험 직전 '꼭 보고 갈' 통합 프린트 — 읽기만 하는 정리지 (6과 대화 · 7과 대화/본문 · 외부지문 · 8과 본문 · 문법 · 학습지 함정 · 틀린 문장→바른 문장)
# 영어 원문 문장은 앱 데이터(m2-donga-yoon-L7.js) 원문 대조(chk). 출력: /home/claude/out/js2last/중산중2_시험직전_꼭보고갈_통합프린트.pdf
import sys, html, re
sys.path.insert(0, '/home/claude/srcrepo/gen/jsw')
from common import chk
E = lambda s: html.escape(s, quote=False)
def O(*ss):  # 원문 문장(대조)
    chk(*ss); return ss
CSS = '''@page { size: A4; margin: 9mm 10mm 11mm }
* { box-sizing: border-box } body { font-family: 'Noto Sans CJK KR', sans-serif; color: #1d1b17; font-size: 8.9pt; line-height: 1.42; margin: 0 }
.pg { page-break-after: always } .pg:last-child { page-break-after: auto }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.5px solid #1d1b17; padding-bottom: 1.2mm; margin-bottom: 2.2mm }
.top b { font-size: 14pt } .top span { font-size: 8.2pt; color: #555 }
h2 { font-size: 10.6pt; margin: 2.4mm 0 1.2mm; padding: .8mm 2mm; background: #1d1b17; color: #fff; border-radius: 1.2mm; display: inline-block }
h3 { font-size: 9.4pt; margin: 1.8mm 0 .8mm; color: #9a3412 }
.en { font-family: 'Liberation Serif', 'Noto Serif CJK KR', serif; font-size: 9.6pt }
.ko { color: #555; font-size: 8pt }
table { width: 100%; border-collapse: collapse; margin: .6mm 0 1.6mm } td, th { border: 1px solid #bbb; padding: .9mm 1.5mm; vertical-align: top } th { background: #f1ede4; font-size: 8.4pt; text-align: left }
.trap { color: #b91c1c; font-weight: 700 } .ok { color: #15803d; font-weight: 700 }
.two { columns: 2; column-gap: 6mm } .two > * { break-inside: avoid }
.box { border: 1.5px solid #c2410c; border-radius: 1.5mm; padding: 1.4mm 2.4mm; margin: 1.2mm 0; break-inside: avoid }
.mini { font-size: 8pt } ul { margin: .4mm 0 .8mm 4.5mm; padding: 0 } li { margin: .3mm 0 }
.star { color: #c2410c } .tag { display: inline-block; font-size: 7.4pt; border: 1px solid #c2410c; color: #c2410c; border-radius: 1mm; padding: 0 1mm; margin-right: 1mm }
'''
def top(t, sub): return '<div class="top"><b>%s</b><span>%s</span></div>' % (t, sub)
def lines(*rows):  # (영어 원문, 우리말, 포인트)
    out = ['<table><tr><th style="width:52%">이 문장은 꼭!</th><th style="width:24%">뜻</th><th>시험 포인트</th></tr>']
    for en, ko, pt in rows:
        chk(re.sub('<[^>]+>', '', en)); out.append('<tr><td class="en">%s</td><td class="ko">%s</td><td class="mini">%s</td></tr>' % (en, ko, pt))
    return ''.join(out) + '</table>'
P = []
# ───────── 1쪽: 대화문
P.append(top('중산중2 시험 직전 꼭 보고 갈 프린트 ① 대화문', '6과 종류 묻기·추천 · 7과 선호 묻기 · Listen Up · Review') +
 '<h2>6과 — 종류 묻기 · 추천하기</h2>' + lines(
  ('What kinds of books do you usually read?', '보통 어떤 종류의 책을 읽니?', '대답은 <b>종류</b>로 (sci-fi novels) — <span class="trap">Yes/No ✘ · 장소 ✘</span>'),
  ('Then, can you recommend a good sci-fi novel for me?', '좋은 공상 과학 소설 추천해 줄래?', 'recommend A for me / 대답 <b>How about ~?</b>'),
  ("I usually drink apple soda, but today, I want to try something else.", '오늘은 다른 걸 마셔 볼래', 'something else · 결국 <b>체리 소다</b> (I\'ll give it a try)'),
  ("You didn't? It's really fun. I strongly recommend it.", '안 봤어? 정말 재밌어. 강력 추천해', '소년은 Spider-Man을 <span class="trap">안 봤음</span>'),
  ("I'm really interested in science. Can you recommend a science magazine for me?", '과학 잡지 추천해 줄래?', '대답: You\'ll love this one, Teen\'s Science.'),
  ("I'm looking for books on famous people who helped others. I need to write an essay.", '남을 도운 유명인 책 · 에세이 숙제', '처음 생각 = 슈바이처 → 리암 추천 = <b>오드리 헵번</b>(봉사, 특히 아이들)'),
 ) + '<div class="box mini"><b>6과 Listen Up</b> 「The Song of Love」: 음악에 대한 사랑을 잃은 피아니스트 → <b>작은 마을(small town)</b>로 이사 → 아이들에게 음악을 가르치며 사랑을 <b>다시 찾음</b> · 좋은 음악 + 감동적인 이야기 → 강력 추천</div>' +
 '<h2>7과 — 선호 묻기 (Which ~ more / better?)</h2>' + lines(
  ('We can do face painting or play VR games. Which do you like more?', '페이스 페인팅 vs VR 게임', '소년 = VR (다시 세수하기 싫어서) → <b>결국 같이 VR</b>'),
  ('I like tteokbokki much better. I like spicy food.', '떡볶이가 훨씬 좋아. 매운 걸 좋아해', '<b>much</b> + 비교급 강조 (<span class="trap">very ✘</span>)'),
  ('Which do you like better, the T-shirt or the cap?', '티셔츠와 모자 중 뭐가 더 좋아?', '티셔츠 — 축제 그림이 있어서'),
  ('Why do you like them more?', '왜 그게 더 좋아?', '노란 꽃 — 노란색이 가장 좋아하는 색'),
  ("Going for a boat ride. I think it'll be more fun.", '보트 타기가 더 재밌을 것 같아', '지한 = 보트 · 불꽃놀이 7시 · 한국도 참가 · <b>What a surprise!</b> = 우연히 만남'),
 ) + '<div class="two mini"><div class="box"><b>7과 Listen Up</b> ABC 세계 음식 축제: 매년 세계 요리사 초청 · 올해 <b>인도</b> 요리사 쿠마르 · 요리 수업 · 요리책 <b>무료(for free)</b></div>'
   '<div class="box"><b>Review 1</b> 월요일 시험 → 주말에 <b>집</b>에서 공부 (I like studying at home more than at the library.)<br><b>Review 2</b> 할머니 선물: 크지만 <b>가벼운</b> 가방 (big but very light · perfect for older women)</div></div>'
 '<div class="box"><b class="trap">대화문 함정 3개</b> ① What kinds ~? / Which ~, A or B? 에 <span class="trap">Yes·No로 답하면 ✘</span> ② 선택은 <b>more / better</b> (둘 비교에 most ✘) ③ 비교급 강조는 <b>much</b> (very ✘)</div>')
chk("I like studying at home more than at the library.")
# ───────── 2쪽: 7과 본문 + 외부지문
FEST = [
 ('Fallas<br><span class="ko">스페인 발렌시아</span>', '봄맞이 · 3월 15~19일', ('People in Valencia celebrate the coming of spring with the Fallas festival.', 'The stars of the festival are fallas, giant wooden statues.', 'Surprisingly, the fallas are burned on the last day of the festival.', 'Burning them symbolizes saying goodbye to old things and hello to a new start.'),
  '<b>나무</b>(wooden) 거대 조각상 · 수백 개(hundreds) · <b>마지막 날</b> 태움(첫날 ✘) · 상징 = 낡은 것과 작별 + 새 출발'),
 ('Midsummer<br><span class="ko">스웨덴</span>', '6월 19~25일 사이 금요일 저녁 ~ 일요일', ('Winter in Sweden is long and dark, so the people there especially welcome summer.', 'To celebrate the longest day of the year, they have a special festival.', 'Because the sun hardly sets at this time of year in Sweden, people can enjoy the festival all night long.'),
  '겨울이 길고 어두워서(<b>so</b>) · <b>가장 긴 날</b>(shortest ✘) · 꽃·잎으로 긴 기둥 장식 + 춤 · <b>hardly</b> = 거의 ~않다(hard ✘)'),
 ('Day of the Dead<br><span class="ko">멕시코</span>', '11월 1·2일 (이틀)', ('Many Mexicans believe that once a year dead people come back home to meet their family and friends.', 'They believe it is important to remember dead people.', 'In some areas, people dress up like skeletons and hold big parades.'),
  '<b>일 년에 한 번</b>(month ✘) 돌아옴 · 맞이하려고(To welcome) · <b>기억</b>(forget ✘) · 제단·묘지 파티 · 해골 분장 퍼레이드 · <b>call this day the Day of the Dead</b>'),
 ('Fur Rondy<br><span class="ko">미국 알래스카</span>', '2월 말 (겨울)', ('At the end of February, people in Alaska hold the Fur Rondy festival, one of the biggest winter festivals in the world.', 'People who participate in this race wear fun costumes and try to run faster than reindeer.', "Not really, but it doesn't matter.", 'Everyone is just having fun!'),
  '세계 최대 겨울 축제 중 하나 · 순록 달리기 · <b>People who participate</b>(participates ✘) · 순록보다 빠를까? <b>Not really</b> → 상관없다 = 그냥 즐김'),
]
rows = ''.join('<tr><td style="width:15%%"><b>%s</b></td><td style="width:15%%" class="mini">%s</td><td class="en" style="width:42%%">%s</td><td class="mini">%s</td></tr>' % (n, w, '<br>'.join(E(x) for x in O(*s)), t) for n, w, s, t in FEST)
P.append(top('중산중2 시험 직전 꼭 보고 갈 프린트 ② 7과 본문 · 외부지문', "Let's Enjoy Festivals · 고양국제꽃박람회") +
 '<h2>7과 본문 — 축제 4개 한눈에</h2><table><tr><th>축제</th><th>언제</th><th>이 문장은 꼭!</th><th>시험 포인트 · 함정</th></tr>' + rows + '</table>' +
 '<div class="box"><b>7과 본문 문법 위치</b> ① 가주어 It: <span class="en">They believe <b>it</b> is important to remember dead people.</span> · <span class="en">Is <b>it</b> possible to do so?</span> ② call A B: <span class="en">They <b>call</b> it <b>the Midsummer festival</b>.</span> / <span class="en">They <b>call</b> this day <b>the Day of the Dead</b>.</span> (as ✘)<br>'
 '③ 동명사 주어 단수: <span class="en"><b>Burning</b> them <b>symbolizes</b> …</span> ④ 연결어: <b>so</b>(결과) · <b>Because</b>(이유) · <b>To</b> welcome(목적) · <b>such as</b>(예시)</div>' +
 '<h2>외부지문 — 고양국제꽃박람회 (학교 프린트)</h2>' + lines(
  ('Goyang International Flower Festival is held every spring at Ilsan Lake Park.', '매년 봄, 일산 호수공원', '<b>봄</b>(가을 ✘) · <b>is held</b> = 열린다(수동)'),
  ('Many people visit the festival to see beautiful flowers from many countries.', '여러 나라의 아름다운 꽃', '<b>여러 나라</b>(한국 꽃만 ✘) · to see = 보기 위해'),
  ('Visitors can also enjoy flower shows, concerts, and fun activities.', '꽃 쇼 · 콘서트 · 체험 활동', '꽃 쇼<b>만</b> ✘'),
  ('The festival is colorful and popular with people of all ages.', '모든 연령에게 인기', 'of all ages = 나이 상관없이'),
  ('It is wonderful to see flowers from around the world.', '세계의 꽃을 보는 것은 멋지다', '<b>가주어 It</b> + to see'),
 ) + '<div class="box mini"><b>제목으로 딱:</b> Enjoy Flowers from Around the World in Goyang</div>')
# ───────── 3쪽: 8과 본문
SC = [
 ('❶ 사무실', ('The big sign on the wall said, "NAME ANY YEAR IN THE PAST. WE TAKE YOU THERE."', 'There was a TV on the wall, and Mr. Keith, the new president, was on the news.', '"I\'ve always wanted to see a dinosaur. Is it possible?" asked Eckels.', '"To stay safe, you must follow his instructions."'),
  '파커 = <b>설립자(founder)</b> · 트래비스 = <b>여행 가이드</b> · 처음 대통령 = <b>키스</b> · 6천만 년 전 정글 · 타임머신 <b>10분 뒤</b> 출발'),
 ('❷ 타임머신', ('Inside the time machine, there were two other travelers.', 'He felt the machine moving under his feet.', 'You must not leave it at any time.', 'A little change here can cause something unthinkable in the future.'),
  '여행자 <b>두 명 더</b>(혼자 ✘) · 규칙: 길에서 벗어나지 마 · 아무것도 만지지 마 · <b>작은 변화 → 미래에 상상도 못 할 일</b> (= 주제)'),
 ('❸ 정글', ('The jungle was covered in fog.', 'It was very quiet.', '"I\'m so excited," said Eckels.', "I don't want you to do anything foolish."),
  '<b>안개 + 아주 조용</b>(맑고 시끄러움 ✘) · Eckels: excited · <b>want A to ~</b> · anything <b>foolish</b> · "I\'m not a fool"'),
 ('❹ 티라노', ("I've never seen such a huge thing.", '"Turn around, and walk quietly back to the machine."', 'Eckels turned around and started to run.', 'He was so terrified that he left the path by accident.'),
  '100m 앞 T. rex · <b>such a huge thing</b> · <b>조용히 걸어서</b> 가라 했는데 <b>뛰다가</b> 길을 벗어남 · <b>so ~ that</b> · 트래비스가 외침 → 공룡이 <b>듣고</b> 달려옴'),
 ('❺ 돌아옴', ('"You put all of us in danger," said Travis to Eckels in an angry voice.', '"I\'m sorry, but I didn\'t kill anything," said Eckels.', '"There\'s only a little mud on my shoes."'),
  '트래비스 = <b>화남</b> · 에클스: 아무것도 안 죽였다(인정 ✘) · 신발에 <b>진흙 조금</b> · 트래비스는 말없이 오래 쳐다봄(stared)'),
 ('❻ 현재', ('Everything looked the same, except the big sign on the wall.', 'Eckels was confused.', 'The new president was on the news, but it was not Mr. Keith.', 'In the mud on his right shoe, he found a small dead butterfly.'),
  '<b>간판 철자</b>가 바뀜(NAIM ANY YEER…) · confused → <b>more</b> confused → <b>shocked</b> · 대통령 = <b>키스가 아님</b> · <b>오른쪽</b> 신발 · 죽은 나비'),
]
rows = ''.join('<tr><td style="width:10%%"><b>%s</b></td><td class="en" style="width:52%%">%s</td><td class="mini">%s</td></tr>' % (n, '<br>'.join(E(x) for x in O(*s)), t) for n, s, t in SC)
P.append(top('중산중2 시험 직전 꼭 보고 갈 프린트 ③ 8과 본문 Time Travel', '장면 6개 · 꼭 나오는 문장 · 함정') +
 '<h2>8과 본문 — 장면별로 딱 이것만</h2><table><tr><th>장면</th><th>이 문장은 꼭!</th><th>시험 포인트 · 함정</th></tr>' + rows + '</table>' +
 '<div class="two"><div class="box"><b>에클스의 마음 변화</b><br>excited(❸) → scared · terrified(❹) → confused(❻) → shocked(❻ 끝)<br><span class="mini">❻ 빈칸 단골: "Eckels was ____." → <b>confused</b> (뒤에 He got <b>more</b> confused)</span></div>'
 '<div class="box"><b>주제 = 경고(❷)가 결말(❻)에서 그대로</b><br><span class="en">A little change here can cause something unthinkable in the future.</span><br><span class="mini">길을 벗어남 → 나비가 죽음 → 간판·대통령이 바뀜</span></div></div>'
 '<div class="box"><b>8과 본문 속 문법</b> 현재완료: <span class="en">I<b>\'ve always wanted</b> …</span>(계속) · <span class="en">We<b>\'ve just arrived</b> …</span>(완료) · <span class="en">I<b>\'ve never seen</b> …</span>(경험) · -thing + 형용사: <span class="en">anything <b>foolish</b> / something <b>unthinkable</b></span> · 지각동사: <span class="en">felt the machine <b>moving</b></span></div>')
chk("We've just arrived in the jungle of 60 million years ago,", "something unthinkable in the future.")
# ───────── 4쪽: 문법 + 학습지 함정
P.append(top('중산중2 시험 직전 꼭 보고 갈 프린트 ④ 문법 · 학교 학습지 함정', '가주어 It · call A B · 현재완료 · -thing + 형용사 · 그 밖의 단골') +
 '<div class="two">'
 '<div class="box"><h3>① 가주어 It — 진주어 to부정사 <span class="tag">논술형</span></h3><span class="en">To keep a diary every day is not easy.<br>→ <b>It</b> is not easy <b>to keep</b> a diary every day.</span><ul>'
 '<li>It + is + 형용사(easy·difficult·possible·important·fun·exciting·dangerous·necessary) + <b>to + 동사원형</b></li><li><span class="trap">That ✘</span> · <span class="trap">to 빠짐 ✘</span> · <span class="trap">to + -ing ✘</span></li><li>It은 \'그것\' 아님 / 대명사 It(It is my phone)과 구별</li></ul></div>'
 '<div class="box"><h3>② call A B — A를 B라고 부르다</h3><span class="en">They call this day the Day of the Dead.</span><ul>'
 '<li>목적어는 <b>목적격</b>: call <b>her</b> Sunny (she ✘)</li><li><span class="trap">as ✘ · to ✘</span>: call <s>as</s> / called <s>to</s> him</li><li>"뭐라고 불러?" = <b>What</b> do you call ~? (How ✘)</li><li>목적어 하나뿐이면 \'전화하다\': I called him last night.</li></ul></div>'
 '<div class="box"><h3>③ 현재완료 have/has + p.p.</h3><table class="mini"><tr><th>완료</th><td>just · already · yet</td></tr><tr><th>경험</th><td>ever · never · before · once · twice</td></tr><tr><th>계속</th><td>for + 기간 · since + 시점 · How long · always</td></tr><tr><th>결과</th><td>has lost / <b>has gone to</b>(가서 없음)</td></tr></table><ul>'
 '<li><span class="trap">yesterday · ago · last ~ · When ~? + 현재완료 ✘</span> → 과거시제</li><li><b>have been to</b>(가 본 적) vs <b>have gone to</b>(가 버렸다)</li><li>의문 Has he finished ~? → Yes, he has. / No, he hasn\'t.</li><li><span class="trap">since five years ✘</span> → for five years</li></ul></div>'
 '<div class="box"><h3>④ -thing + 형용사 (+ to부정사)</h3><span class="en">I need something cold to drink.</span><ul><li>something · anything · nothing <b>뒤</b>에 형용사 (cold something ✘)</li><li>어순: -thing + 형용사 + <b>to부정사</b></li><li>보통 명사는 앞: such a <b>huge thing</b></li></ul></div>'
 '<div class="box"><h3>⑤ 그 밖의 단골</h3><ul><li><b>so</b> + 형용사 + that (너무 ~해서 …) / <b>such a</b> + 형용사 + 명사</li><li><b>want A to</b> ~: I don\'t want you <b>to do</b> anything foolish.</li><li>지각동사 feel + 목적어 + <b>-ing/원형</b></li><li><span class="trap">appear 수동 ✘</span>: A T. rex slowly <b>appeared</b>.</li><li>관계대명사 동사 수 일치: People who <b>participate</b></li></ul></div>'
 '<div class="box"><h3>⑥ 학습지 "논술형 나옴" 체크</h3><ul class="mini"><li>가주어로 바꿔 쓰기 · 배열 (It is fun to …)</li><li>call A B 영작 (We call our dog Max.)</li><li>현재완료 3단어 (have just returned · has just stopped · have been to)</li><li>-thing + 형용사 영작 (something cold / anything foolish)</li><li>so ~ that 배열 (Eckels was so terrified that …)</li></ul></div>'
 '</div>')
# ───────── 5쪽: 틀린 문장 → 바른 문장 (읽기만)
FIX = [
 ('It is important remember dead people.', 'It is important <b>to remember</b> dead people.', '진주어 to + 동사원형'),
 ('That is exciting to watch the fireworks.', '<b>It</b> is exciting to watch the fireworks.', '가주어는 It'),
 ('They call it as the Midsummer festival.', 'They call it the Midsummer festival.', 'call A B (as ✘)'),
 ('Her friends call she Sunny.', 'Her friends call <b>her</b> Sunny.', '목적격'),
 ('How do you call this bird in English?', '<b>What</b> do you call this bird in English?', 'What'),
 ('I have seen the movie yesterday.', 'I <b>saw</b> the movie yesterday.', '과거 시점 → 과거'),
 ('When have you arrived?', 'When <b>did</b> you <b>arrive</b>?', 'When + 과거'),
 ('She has lived here since five years.', 'She has lived here <b>for</b> five years.', '기간 for'),
 ('Did you ever seen a musical?', '<b>Have</b> you ever seen a musical?', '현재완료 의문'),
 ('Eckels has just arrive in the jungle.', 'Eckels has just <b>arrived</b> in the jungle.', 'have + p.p.'),
 ('I want to eat sweet something.', 'I want to eat something <b>sweet</b>.', '-thing + 형용사'),
 ('Do you have to read anything interesting?', 'Do you have anything <b>interesting to read</b>?', '-thing + 형용사 + to'),
 ("I don't want you do anything foolish.", "I don't want you <b>to do</b> anything foolish.", 'want A to'),
 ('A huge dinosaur was appeared.', 'A huge dinosaur <b>appeared</b>.', 'appear 수동 ✘'),
 ('People who participates in this race wear fun costumes.', 'People who <b>participate</b> in this race wear fun costumes.', '선행사 People(복수)'),
 ('I like the yellow flowers very more.', 'I like the yellow flowers <b>much</b> more.', '비교급 강조 much'),
 ('Which do you like more, winter or summer? — Yes, I do.', '— I like winter more.', '선택 의문문 Yes ✘'),
 ('The sun hard sets at this time of year.', 'The sun <b>hardly</b> sets at this time of year.', 'hardly = 거의 ~않다'),
]
rows = ''.join('<tr><td class="en"><span class="trap">✘</span> %s</td><td class="en"><span class="ok">✔</span> %s</td><td class="mini">%s</td></tr>' % (E(a), b, c) for a, b, c in FIX)
P.append(top('중산중2 시험 직전 꼭 보고 갈 프린트 ⑤ 틀린 문장 → 바른 문장', '시험 보러 가기 전에 소리 내어 한 번씩') +
 '<h2>자주 틀리는 문장 18개 — 왼쪽 ✘ 보고 오른쪽 ✔로 고쳐 읽기</h2><table><tr><th style="width:42%">✘ 이렇게 쓰면 틀림</th><th style="width:42%">✔ 바른 문장</th><th>이유</th></tr>' + rows + '</table>' +
 '<div class="box"><b>시험장에서 마지막 3가지</b><br>① 밑줄·빈칸 문제는 <b>바로 앞뒤 문장</b>이 근거 (more confused · Not really · You left the path)<br>② 개수형은 문장마다 <b>✔/✘ 표시</b>하고 세기<br>③ 내용 일치는 <b>숫자·요일·계절·누가</b>를 바꿔치기한 선지부터 지우기 (spring · last day · November 1·2 · end of February · right shoe)</div>')
if __name__ == '__main__':
    out = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join('<div class="pg">%s</div>' % p for p in P))
    import os
    OUT = '/home/claude/out/js2last'; os.makedirs(OUT, exist_ok=True)
    open(OUT + '/last.html', 'w', encoding='utf-8').write(out)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + '/last.html'); pg.wait_for_timeout(400)
        pg.pdf(path=OUT + '/중산중2_시험직전_꼭보고갈_통합프린트.pdf', format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
               footer_template='<div style="width:100%;text-align:center;font-size:7.5pt">중산중2 시험 직전 통합 프린트 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>', margin={'top': '9mm', 'bottom': '11mm', 'left': '10mm', 'right': '10mm'})
        b.close()
    print('ok')
