# 12/8 중산중1 시험 직전 프린트 v2 — 대화·본문 전체 + '이런 뜻 아니야' + 쓰면서 외우기
import lastlib; lastlib.render = lambda *a, **k: None
import last1
from lastlib2 import *
D = days('m1-donga-yoon-L6'); P = []; WR = []; S = '중산중1 시험 직전'
def nm(t): return t.split(' ', 1)[1].split(' 전체')[0]
def L_dlg(t, sub, ids, hl, ctx, W, R):
    check_hl(D, ids, hl); WR.append((nm(t), R, 0)); return top('%s %s' % (S, t), sub) + dlg(D, ids, hl, ctx) + warn(W)
def L_body(t, sub, ids, hl, W, R, extra=''):
    check_hl(D, ids, hl); WR.append((nm(t), R, 1)); return top('%s %s' % (S, t), sub) + body(D, ids, hl) + extra + warn(W)
P.append(L_dlg('① 5과 대화문 전체', '금지 · 허락 — 형광펜 = 시험 표현', ['c5a', 'c5b'],
 [('you must not talk on the phone here', '①'), ("You don't have to.", '②'), ('Texting is OK.', ''), ('May I touch this golden bear?', '③'), ('No, you may not.', ''), ('Of course, but', '④'), ('Why not?', '⑤'), ('How about water?', '⑥'), ('Only bottled water is OK.', ''), ('Yes, you may, but you must not use the flash.', '⑦'), ('move on to', '⑧')],
 {'대화 1': ('', '통화 금지 → 끌 필요는 없음(문자는 OK)'), '대화 2': ('', '허락 요청 → 거절 → 방 안의 모든 것 금지'), '대화 3': ('', '영상실 허락 OK + 뛰기 금지(표지판)'), '대화 4': ('', '음식 금지 → 물은? → 병에 든 물만'), '대화 5': ('', '해바라기(반 고흐) 사진 OK · 플래시 금지(그림 손상) → 다음은 모네')},
 [('①', 'must not ~', '~하지 않아도 된다', '~하면 안 된다 (금지)'), ('②', "You don't have to.", '하면 안 돼요', '그럴 필요 없어요 (불필요)'), ('③', 'May I ~?', '~일지도 몰라?', '~해도 될까요? (허락 요청)'), ('④', 'Of course, but ~', '물론 안 돼', '물론 돼요, 하지만 ~ (허락 + 조건)'),
  ('⑤', 'Why not?', '왜 안 해? / 하자!', '왜 안 돼요? (이유 묻기)'), ('⑥', 'How about water?', '물은 어때? (기분)', '물은요? (되나요?)'), ('⑦', 'Yes, you may, but ~', '찍으면 안 돼', '찍어도 되지만 플래시는 금지'), ('⑧', 'move on to', '~로 이사 가다', '~로 넘어가다 (다음 순서)')],
 [('May I take a picture of it?', '사진 찍어도 될까요?'), ('Yes, you may. / No, you may not.', '돼요 / 안 돼요'), ('You must not run inside the museum.', '박물관 안에서 뛰면 안 돼요'), ("You don't have to.", '그럴 필요 없어요'), ('Only bottled water is OK.', '병에 든 물만 괜찮아요')]))
SUS = '<table class="mini" style="margin-top:1mm"><tr><th>용의자</th><th>키</th><th>머리</th><th>언어</th><th>눈</th><th>결론</th></tr>' + ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in [
 ('Andres Lozano', '176', 'long, black', 'Spanish, English', 'brown', '✘ 검은 머리·스페인어도·갈색 눈'), ('Larry Johnson', '173', 'long, brown', 'English', 'blue', '<b class="ok">✔ 범인</b> (170보다 조금 큼·긴 갈색·영어만·파란 눈)'),
 ('Tim Baker', '182', 'long, brown', 'English', 'green', '✘ 너무 큼·초록 눈'), ('Luca Ferez', '166', 'short, gray', 'Spanish', 'blue', '✘ 170보다 작음·짧은 회색·스페인어만')]) + '</table>'
P.append(L_body('② 5과 본문 전체 — Who Threw a Cake at the Monalisa?', '증인 4명 → 단서 4개(키·머리·언어·눈) → 범인', ['rv5'],
 [('eyewitnesses', '①'), ('turned around', '②'), ('a little taller than me', '③'), ('something fell off his head', '④'), ('ran after him', '⑤'), ('In fact', '⑥'), ('crime scene', ''), ('he just wanted the smallest one', '⑦'), ('so I remember him clearly', ''), ('He spoke only English.', ''), ('he had blue eyes', '')],
 [('①', 'eyewitness', '눈 검사하는 사람', '목격자'), ('②', 'turned around', '빙빙 돌았다', '뒤돌아보았다'), ('③', 'a little taller than me', '나보다 조금 작은', '나보다 조금 더 큰 (170cm보다 ↑)'), ('④', 'fell off his head', '머리를 다쳤다', '머리에서 떨어졌다 (= 가발)'),
  ('⑤', 'ran after him', '그 후에 달렸다', '그를 쫓아갔다'), ('⑥', 'In fact', '사실은 → 앞말 반복', '사실은 (반전: 늙지 않았다)'), ('⑦', 'the smallest one', '가장 작은 사람', '가장 작은 케이크 (one = cake)')],
 [('I\'m about 170 cm tall, and he was a little taller than me.', '비교급'), ('He was faster than me.', '비교급'), ('We had a lot of different cakes, but he just wanted the smallest one.', '최상급'), ('There was also a wheelchair near the painting, and I found a cake box next to the wheelchair.', 'There was')], SUS))
P.append(L_dlg('③ 6과 대화문 전체', '부탁하기 · 수락/거절 — 형광펜 = 시험 표현', ['c6a', 'c6b'],
 [('can you please close the door?', '①'), ("I'll close it right away.", '②'), ('For here or to go?', '③'), ("I'm sorry, but we don't use single-use plastic cups", '④'), ('People are so forgetful.', '⑤'), ('Sure. No problem.', '⑥'), ("I'm really sorry, Dad, but I'm late for my class.", ''), ('Excuse me?', '⑦'), ('at the same time', ''), ("I'll think about it.", '⑧'), ('By the way', '⑨')],
 {'대화 1': ('', '부탁(에어컨 켜짐) → 바로 수락'), '대화 2': ('', '매장 → 플라스틱 컵 부탁 → 거절(일회용 ✘)'), '대화 3': ('', '물 안 잠금 → 부탁 → 수락'), '대화 4': ('', '상자 부탁 → 거절(수업 늦음) → 아빠는 다른 사람에게'), '대화 5': ('', '플로깅 = 조깅 + 쓰레기 줍기 · 토 10~12시 · 가입은 보류 · 쓰레기봉투 부탁은 수락')},
 [('①', 'Can you please ~?', '~할 수 있니? (능력)', '~해 줄래요? (부탁)'), ('②', 'right away', '오른쪽으로 멀리', '바로, 즉시'), ('③', 'For here or to go?', '여기 또는 가라?', '드시고 가세요, 가져가세요?'), ('④', "I'm sorry, but ~", '미안해요 (사과)', '죄송하지만 안 돼요 (거절)'), ('⑤', 'forgetful', '잊어도 되는', '잘 잊어버리는'),
  ('⑥', 'Sure. No problem.', '문제없어? (질문)', '물론, 해 줄게 (수락)'), ('⑦', 'Excuse me?', '실례합니다', '뭐라고? (다시 말해 줘)'), ('⑧', "I'll think about it.", '할게! (수락)', '생각해 볼게 (아직 결정 ✘)'), ('⑨', 'By the way', '길가에서', '그런데 (화제 전환)')],
 [('Can you please close the door?', '문 좀 닫아 줄래요?'), ('Sure. No problem.', '물론이죠'), ("I'm sorry, but I'm late for my class.", '미안하지만 수업에 늦었어요'), ('It means jogging and picking up trash at the same time.', '조깅 + 쓰레기 줍기'), ("I'll think about it.", '생각해 볼게')]))
P.append(L_body('④ 6과 본문 전체 — Zero-Waste Challenge', 'Olivia 음식물 · Domingo 재사용 · Emma 일회용 플라스틱 · Minsu 재활용', ['rv6'],
 [('getting sicker and sicker', '①'), ('ate out', '②'), ('leftovers', '③'), ('made a nice lunch out of them', '④'), ('FYI', '⑤'), ('I thought again', '⑥'), ('I guess it\'s all right.', '⑦'), ('never goes away completely', '⑧'), ('in return', '⑨'), ('I can use them like money', '⑩')],
 [('①', 'getting sicker and sicker', '조금 아프다', '점점 더 아파지고 있다'), ('②', 'ate out', '밖에 나가서 다 먹었다', '외식했다'), ('③', 'leftovers', '왼쪽 것들', '남은 음식'), ('④', 'made ~ out of them', '밖에서 만들었다', '그것들로 ~을 만들었다'), ('⑤', 'FYI', '—', '참고로 (For Your Information)'),
  ('⑥', 'I thought again', '또 생각났다', '다시 생각했다 (새로 사지 않음)'), ('⑦', "I guess it's all right.", '완벽하다', '괜찮은 것 같다 (완벽하진 않음)'), ('⑧', 'never goes away completely', '완전히 가 버린다', '절대 완전히 없어지지 않는다'), ('⑨', 'in return', '돌아와서', '그 대가로'), ('⑩', 'like money', '돈을 좋아한다', '돈처럼 (like = ~처럼)')],
 [('There were lots of leftovers, but we brought them home.', 'There were'), ('I learned that reusing is important for zero-waste living.', '접속사 that'), ('So, I decided to fix it and reuse it.', 'to부정사 명사적'), ('I heard that plastic never goes away completely.', '접속사 that')]))
P.append(L_dlg('⑤ 7과 대화문 전체', '장래 희망 · 관심 — 형광펜 = 시험 표현', ['c7a', 'c7b'],
 [('What do you want to be in the future', '①'), ("I'm interested in all kinds of sports.", '②'), ('They look delicious.', '③'), ('world-famous chef', ''), ("It's awesome.", ''), ("I'm really interested in writing songs.", ''), ('I love to make clothes.', ''), ("why don't we try this?", '④'), ('It looks like fun!', '⑤'), ('How about you, Lucy?', '⑥'), ("I'm interested in making airplanes, not flying.", '⑦'), ('and then', '')],
 {'대화 1': ('', '민수 — 스포츠 기자 (모든 종류의 스포츠)'), '대화 2': ('', '데이비드 — 세계적인 요리사 (이탈리아 음식)'), '대화 3': ('', '호진 — 작곡가 (컴퓨터 프로그램으로 작곡)'), '대화 4': ('', '제이콥 — 패션 디자이너 (옷 만들기)'), '대화 5': ('', '지호 = 조종사 · 루시 = 엔지니어 → 먼저 조종, 그다음 만들기')},
 [('①', 'What do you want to be?', '뭘 원하니?', '뭐가 되고 싶니? (장래 희망)'), ('②', 'all kinds of', '모든 친절한', '모든 종류의'), ('③', 'They look delicious.', '맛있게 본다', '맛있어 보여 (look + 형용사)'), ('④', "Why don't we ~?", '우리 왜 안 해?', '우리 ~하는 게 어때? (제안)'),
  ('⑤', 'It looks like fun!', '재미를 좋아해 보여', '재미있어 보여 (look like + 명사)'), ('⑥', 'How about you?', '넌 어떻게 지내?', '너는? (같은 질문 돌려주기)'), ('⑦', 'making airplanes, not flying', '조종에 관심', '만들기에 관심, 조종 ✘ → 엔지니어')],
 [('What do you want to be in the future?', '장래 희망 묻기'), ('I want to be a sports reporter.', '~가 되고 싶어'), ("I'm interested in ~.", '~에 관심 있어'), ('Are you interested in fashion?', '관심 묻기'), ("Why don't we try this?", '이거 해 보는 게 어때?')]))
P.append(L_body("⑥ 7과 본문 전체 — Let's Make a Movie!", '감독 · 장소 섭외 · 촬영 감독 · 동물 조련사 · 편집자 · 폴리 아티스트', ['rv7'],
 [('my job is to find perfect places for shooting', '①'), ('I like to travel and enjoy challenges.', ''), ("I'm in charge of all the cameras.", '②'), ('To capture their happy moments', '③'), ('gets too excited', '④'), ('to calm him', '⑤'), ('My work begins after the shooting is over.', '⑥'), ('To create a better story', ''), ('when recording on location is not easy', '⑦'), ("Doesn't it sound real?", '⑧')],
 [('①', 'my job is to find ~', '찾기 위해', '내 일은 ~을 찾는 것 (명사적)'), ('②', 'in charge of', '~을 충전하다', '~을 맡고 있는, 책임지는'), ('③', 'To capture ~', '포착하는 것은', '포착하기 위해 (부사적·목적)'), ('④', 'gets too excited', '너무 신나서 좋다', '너무 흥분한다 (문제 상황)'),
  ('⑤', 'to calm him', '그를 부르기 위해', '그를 진정시키기 위해'), ('⑥', 'after the shooting is over', '총 쏜 뒤', '촬영이 끝난 뒤에'), ('⑦', 'on location', '위치 위에서', '현장에서 (야외 촬영지)'), ('⑧', "Doesn't it sound real?", '진짜 소리가 안 나지?', '진짜 같지 않아요? (= 진짜 같죠?)')],
 [("I'm a location manager, and my job is to find perfect places for shooting.", 'to부정사 명사적'), ("To capture their happy moments, I'm going to use drones.", 'to부정사 부사적'), ('My work begins after the shooting is over.', '시간 부사절'), ('I made that sound with rice and a plastic container.', '쌀 + 플라스틱 통')]))
def wpage(part, n):
    return top('%s %s 쓰면서 외우자 (%d/2)' % (S, n, part + 1), '뜻을 가리고 영어로 두 번씩 — 다 쓰면 소리 내어 한 번') + ''.join(writeS(D, R, '%s — 핵심 문장' % t) if b else write(R, '%s — 주요 표현' % t) for t, R, b in WR[part * 3:part * 3 + 3])
P.append(wpage(0, '⑦')); P.append(wpage(1, '⑧'))
P.append(last1.P[3].replace('꼭 보고 갈 프린트 ④', '⑨')); P.append(last1.P[4].replace('꼭 보고 갈 프린트 ⑤', '⑩'))
render(P, '중산중1_시험직전_꼭보고갈_통합프린트', '중산중1 시험 직전 통합 프린트'); print('ok')
