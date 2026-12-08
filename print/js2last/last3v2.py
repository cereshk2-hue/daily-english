# 12/8 심학중1 시험 직전 프린트 v2 — 선생님 피드백: 대화문이 툭툭 끊겨 맥락이 안 보임 → 대화·본문 전체 + '이런 뜻 아니야' + 쓰면서 외우기
import lastlib; lastlib.render = lambda *a, **k: None
import last3                     # 문법·틀린 문장 쪽 재사용
from lastlib2 import *
D = days('m1-chunjae-so-L6'); P = []
WR = []
def lesson_dlg(t, sub, ids, hl, ctx, W, R):
    check_hl(D, ids, hl); WR.append((t.split(' ', 4)[-1].replace(' 전체', ''), R, 0)); return top(t, sub) + dlg(D, ids, hl, ctx) + warn(W)
def lesson_body(t, sub, ids, hl, W, R):
    check_hl(D, ids, hl); WR.append((t.split(' ', 4)[-1].split(' 전체')[0], R, 1)); return top(t, sub) + body(D, ids, hl) + warn(W)
P.append(lesson_dlg('심학중1 시험 직전 ① 4과 대화문 전체', '음식 권하기 · 주문 · 경험 묻기 — 형광펜 = 시험 표현', ['k4a', 'k4b'],
 [('Would you like some ice cream?', '①'), ("I'll have a kebab.", '②'), ('Would you like a drink?', ''), ('how was your trip', '③'), ('Sounds delicious!', '④'), ('some of them', '⑤'), ('Would you like some, Mina?', ''), ('It looks delicious.', '⑥'), ('Would you like some?', '')],
 {'대화 1': ('', '권유 → Yes, please. → 딸기 선택'), '대화 2': ('', "주문 표현 I'll have ~ · 음료는 오렌지 주스"), '대화 3': ('', 'How was ~? = 경험 묻기 → It was great.'), '대화 4': ('', '토요일 제빵 수업 → 만든 것을 권함'), '클립': ('', '단오 · 아빠와 수리취떡 · 수레바퀴 무늬')},
 [('①', 'Would you like ~?', '~을 좋아하니?', '~ 드실래요? (권유) → Yes, please. / No, thanks.'), ('②', "I'll have a kebab.", '케밥을 가지고 있을게', '케밥으로 할게요 (주문)'), ('③', 'How was your trip?', '여행은 어떻게 갔어?', '여행 어땠어? (경험 묻기)'),
  ('④', 'Sounds delicious!', '소리가 맛있다', '맛있겠다!'), ('⑤', 'some of them', '그 사람들 중 몇 명', '(만든 것들) 중 몇 개'), ('⑥', 'It looks delicious.', '맛있게 본다', '맛있어 보인다 (look + 형용사)')],
 [('Would you like some ice cream?', '아이스크림 드실래요?'), ('Yes, please. / No, thanks.', '네, 좋아요 / 아뇨, 괜찮아요'), ("I'll have a kebab.", '케밥으로 할게요'), ('Are you ready to order?', '주문하시겠어요?'), ('Sounds delicious!', '맛있겠다!')]))
P.append(lesson_body("심학중1 시험 직전 ② 4과 본문 전체 — William's Food Diary", '담양 7/25 · 통영 7/30 · 제주 8/2', ['L4a', 'L4b'],
 [('went well together', '①'), ("It wasn't like other types of gimbap.", '②'), ('on the side', '③'), ('go bad', '④'), ('got our energy back', '⑤'), ('thanks to', '⑥'), ('in two ways', '⑦'), ('Seeing the blue ocean and the green islands was fantastic!', ''), ('We enjoyed walking in the garden.', '')],
 [('①', 'went well together', '함께 잘 갔다', '함께 잘 어울렸다'), ('②', "It wasn't like ~", '그것은 ~을 좋아하지 않았다', '~와 같지 않았다 (like = ~처럼, 전치사)'), ('③', 'on the side', '옆쪽 자리에', '(반찬으로) 곁들여 · 김밥 안에 ✘'),
  ('④', 'go bad', '나쁘게 가다', '(음식이) 상하다'), ('⑤', 'got our energy back', '에너지를 뒤로 보냈다', '기운을 되찾았다'), ('⑥', 'thanks to ~', '~에게 감사하다', '~ 덕분에'), ('⑦', 'in two ways', '두 길로', '두 가지 면에서 (도마 · 부드러움)')],
 [('Seeing the blue ocean and the green islands was fantastic!', '동명사 주어 → was'), ('It wasn\'t like other types of gimbap.', '다른 김밥과 달랐다'), ('Long ago, fishermen in this town started to eat chungmugimbap because it did not go bad quickly.', '빨리 상하지 않아서'), ('First, it was pork on a cutting board, not on a plate.', '도마 위 돼지고기')]))
P.append(lesson_dlg('심학중1 시험 직전 ③ 5과 대화문 전체', '걱정 묻기 · 위로 · 제안 — 형광펜 = 시험 표현', ['k5a', 'k5b'],
 [('You look upset.', '①'), ("What's the matter?", '②'), ("don't worry", ''), ("I'm worried about my dog.", ''), ('these days', '③'), ("I'm sorry to hear that.", '④'), ("Why don't you", '⑤'), ("What's the matter, Bomin?", ''), ('I feel just like you', '⑥'), ('We all learn from our mistakes.', '⑦'), ('take away my worries', '⑧')],
 {'대화 1': ('', '화분을 깸 → 아빠는 화내지 않고 위로 · 같이 청소'), '대화 2': ('', '개가 잘 안 먹음 → 위로 + 동물 병원'), '대화 3': ('', '남동생 게임 → 제안(Why don\'t you ~?) → 주말 축구'), '대화 4': ('', '농구 경기 긴장 → 위로 → I feel better now.'), '클립': ('', '과테말라 · 베개 밑 걱정 인형 · 캠프 날 날씨 걱정')},
 [('①', 'You look upset.', '위로 올라가 보여', '속상해 보여'), ('②', "What's the matter?", '뭐가 물질이야? / 뭐가 중요해?', '무슨 일 있어? (걱정 묻기)'), ('③', 'these days', '이 날들', '요즘'), ('④', "I'm sorry to hear that.", '그걸 들어서 미안해', '그것참 안됐다 (위로 · 사과 ✘)'),
  ('⑤', "Why don't you ~?", '너는 왜 ~ 안 해?', '~하는 게 어때? (제안)'), ('⑥', 'I feel just like you', '나는 너를 좋아해', '나도 너랑 같은 기분이야'), ('⑦', 'learn from our mistakes', '실수를 배운다', '실수로부터 배운다'), ('⑧', 'take away my worries', '걱정을 가져가 버린다(뺏는다)', '걱정을 없애 준다')],
 [("What's the matter?", '무슨 일 있어?'), ("I'm worried about ~.", '~이 걱정돼'), ("I'm sorry to hear that.", '그것참 안됐다'), ("Don't worry. / You'll do better.", '걱정 마 / 더 잘할 거야'), ("Why don't you ~?", '~하는 게 어때?')]))
P.append(lesson_body('심학중1 시험 직전 ④ 5과 본문 전체 — El & Jo', '❶ 봄: Jo가 큼 → ❷ 마지막 날: 꽃 없는 과꽃 → ❸ 여름 끝: 꽃 + El도 큼', ['L5a', 'L5b'],
 [('reach the pots', '①'), ('reached for', '②'), ('care for it', '③'), ('In time', '④'), ('I feel just like you, little plant', '⑤'), ('She was not so sure.', '⑥'), ('side by side', '⑦'), ('El grew TALLER, TOO!', '⑧'), ('the smallest students', ''), ('Jo was taller than El', '')],
 [('①', 'reach the pots', '화분에 도착하다', '화분에 손이 닿다'), ('②', 'reached for', '~을 향해 도착했다', '~에 손을 뻗었다'), ('③', 'care for', '좋아하다', '돌보다 (= take care of)'), ('④', 'In time', '제시간에', '시간이 지나면'),
  ('⑤', 'I feel just like you', '너를 좋아해', '나도 너랑 똑같은 기분이야 (작고 꽃 없는)'), ('⑥', 'She was not so sure.', '그녀는 그렇게 확실했다', '그다지 확신하지 못했다'), ('⑦', 'side by side', '옆구리끼리', '나란히'), ('⑧', 'grew TALLER, TOO', 'Jo가 또 컸다', 'El도 키가 컸다 (반전)')],
 [('El and Jo were the smallest students in the class.', '최상급'), ('Jo was taller than El, so Jo could water the plants alone.', '비교급 + so'), ("In time, it'll grow and have beautiful flowers.", '시간이 지나면 자라서 아름다운 꽃을 피울 거야.||In time = 시간이 지나면'), ('There were flowers on the aster ... and El grew TALLER, TOO!', '결말')]))
P.append(lesson_dlg('심학중1 시험 직전 ⑤ 6과 대화문 전체', '관심 말하기 · 조언 구하기/하기 — 형광펜 = 시험 표현', ['k6a', 'k6b'],
 [("I'm interested in eco-friendly cars.", '①'), ('Me, too.', ''), ("I'm interested in upcycling.", ''), ('What should I do?', '②'), ('You should collect new ideas', '③'), ("What's it about", '④'), ("I'm interested in making movies about nature.", ''), ('is giving a speech', '⑤'), ("I'm interested in forests", ''), ('you should not touch them', ''), ('throw away trash', '⑥')],
 {'대화 1': ('', '표지판 → 친환경 자동차 → 둘 다 관심 (Me, too)'), '대화 2': ('', '헌 청바지·셔츠로 직접 만든 가방 → 업사이클링 → 웹사이트'), '대화 3': ('', '앱 디자이너 꿈 → What should I do? → You should ~'), '대화 4': ('', '사막 야생 동물 영화 → Amy 관심 → Linda Han 강연'), '클립': ('', '산림 감시원 Jake · 만지지 말기 · 쓰레기 버리지 말기')},
 [('①', "I'm interested in ~", '나는 ~에게 흥미롭다(재미있는 사람)', '나는 ~에 관심 있다 (in + 명사/-ing)'), ('②', 'What should I do?', '나는 뭘 했어?', '어떻게 해야 할까? (조언 구하기)'), ('③', 'You should ~', '너는 ~할 수 있어', '~하는 게 좋겠어 (조언)'),
  ('④', "What's it about?", '그거 어디쯤이야?', '무슨 내용이야?'), ('⑤', 'is giving a speech', '연설을 선물하는 중', '강연을 한다'), ('⑥', 'throw away', '멀리 던지다', '버리다')],
 [("I'm interested in ~.", '~에 관심 있어'), ('What should I do?', '어떻게 해야 할까?'), ('You should ~.', '~하는 게 좋겠어'), ("What's it about?", '무슨 내용이야?'), ("Don't throw away trash.", '쓰레기 버리지 마')]))
P.append(lesson_body('심학중1 시험 직전 ⑥ 6과 본문 전체 — 자연에서 일하는 사람들', 'Nari 해녀(거제) · Jihan 수의사(지리산) · Eun 극지 과학자(노르웨이)', ['d1', 'd2'],
 [('to work in the water', '①'), ("I don't collect too much seafood.", '②'), ('care about', '③'), ('send them back', '④'), ('look after', '⑤'), ("I'm proud of my job.", '⑥'), ('keep an eye on', '⑦'), ('Thanks to Araon', '⑧'), ('I think that protecting wild animals is important.', '')],
 [('①', 'to work in the water', '물속에서 일하는 것', '물속에서 일하기 위해 (목적)'), ('②', "don't collect too much", '아주 많이 채집한다', '너무 많이 채집하지 않는다'), ('③', 'care about', '돌보다', '~에 신경 쓰다, 관심 갖다'), ('④', 'send them back', '뒤로 보내다', '(집으로) 돌려보내다'),
  ('⑤', 'look after', '뒤를 보다', '돌보다'), ('⑥', "I'm proud of ~", '~이 부끄럽다', '~이 자랑스럽다'), ('⑦', 'keep an eye on', '한쪽 눈을 두다', '계속 지켜보다'), ('⑧', 'Thanks to ~', '~에게 고마워', '~ 덕분에')],
 [('I wear a diving suit and swimming glasses to work in the water.', 'to부정사 목적'), ('I believe that we should care about the ocean.', '접속사 that'), ('I think that protecting wild animals is important.', '동명사 주어 → is'), ('This ship is stronger than other ships.', '비교급')]))
def wpage(part, n):
    return top('심학중1 시험 직전 %s 쓰면서 외우자 (%d/2)' % (n, part + 1), '뜻을 가리고 영어로 두 번씩 — 다 쓰면 소리 내어 한 번') + ''.join(writeS(D, R, '%s — 핵심 문장' % t) if b else write(R, '%s — 주요 표현' % t) for t, R, b in WR[part * 3:part * 3 + 3])
P.append(wpage(0, '⑦')); P.append(wpage(1, '⑧'))
P.append(last3.P[3].replace('꼭 보고 갈 프린트 ④', '⑨')); P.append(last3.P[4].replace('꼭 보고 갈 프린트 ⑤', '⑩'))
render(P, '심학중1_시험직전_꼭보고갈_통합프린트', '심학중1 시험 직전 통합 프린트'); print('ok')
