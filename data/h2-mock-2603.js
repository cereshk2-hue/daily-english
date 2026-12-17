/* 12/17 예비고2 학습방 · 2026년 3월 고2 전국연합학력평가 18~45번 (한 지문 = 하루)
   선생님: 모의고사를 보고 틀린 문제에 해당하는 DAY를 숙제로 — 1) 번호별 어휘 테스트 2) 실전 문항(해설 보기 전 한 번 더 + 틀린 이유)
   3) 해설(형광 · 단서→근거→정답 화살표 말풍선 · 이 문장 해석 못 하면 못 푸는 문장) 4) 한국말 흐름 순서 맞추기 5) 이해 확인 5문항(같은 지문만)
   생성: gen/m2603 (샘플 18번 먼저) */
window.PKG = {
  id: 'h2-mock-2603',
  school: '고2 모의고사(2026년 3월 학평·예비고2)',
  unit: '18~45번',
  pick: true,
  title: 'March 2026 Mock Test',
  titleKo: '예비고2 · 2026년 3월 고2 학력평가 (틀린 번호 숙제)',
  exam: '모의고사',
  prose: true,
  teacherPhone: '',
  days: [
  { id: 'm18', name: 'DAY 18', range: '18번', story: '18 글의 목적 · 지하 주차장 보수 공사 안내', passage: [['#', '18번 · 글의 목적', ''],
    ['', 'Dear Members of the City Sports Center,', '시립 스포츠 센터 회원 여러분께,'],
    ['', 'We greatly appreciate your continued use of our sports center.', '저희 스포츠 센터를 계속 이용해 주셔서 대단히 감사드립니다.'],
    ['', 'As previously announced, we will be conducting essential maintenance on our underground parking lot.', '이전에 공지한 대로, 저희는 지하 주차장에 대한 필수 보수 작업을 실시할 예정입니다.'],
    ['', 'As a result, the underground parking facility will be unavailable from April 1st to April 7th.', '그 결과, 지하 주차 시설은 4월 1일부터 4월 7일까지 이용하실 수 없습니다.'],
    ['', 'During this period, we kindly ask you to use the temporary outdoor parking lot located across from the main entrance.', '이 기간 동안, 정문 맞은편에 위치한 임시 야외 주차장을 이용해 주시기를 정중히 요청드립니다.'],
    ['', 'We are committed to completing the work as quickly as possible.', '저희는 가능한 한 빨리 작업을 마치기 위해 최선을 다하겠습니다.'],
    ['', 'We sincerely apologize for any inconvenience this may cause and appreciate your patience and cooperation.', '이로 인해 생길 수 있는 불편에 대해 진심으로 사과드리며, 여러분의 인내와 협조에 감사드립니다.']],
    steps: [
    { type: 'vocab', title: '번호별 어휘 테스트', quizN: 12, items: [['appreciate', '감사하다', 18], ['continued', '계속되는', 18], ['as previously announced', '이전에 공지한 대로', 18], ['conduct', '실시하다, 수행하다', 18], ['essential', '필수적인', 18], ['maintenance', '보수, 유지 관리', 18], ['underground', '지하의', 18], ['facility', '시설', 18], ['unavailable', '이용할 수 없는', 18], ['temporary', '임시의', 18], ['located across from', '~의 맞은편에 위치한', 18], ['entrance', '입구', 18], ['be committed to -ing', '~하는 데 전념하다', 18], ['sincerely', '진심으로', 18], ['inconvenience', '불편', 18], ['patience', '인내', 18], ['cooperation', '협조', 18]] },
    { type: 'mc', title: '지문 풀기', guide: '프린트로 푼 문항을 한 번 더 풀어 봐요. 답을 고르면 바로 해설이 나와요.', items: [
      { q: '18. 다음 글의 목적으로 가장 적절한 것은?<br><span class="en">Dear Members of the City Sports Center,<br>We greatly appreciate your continued use of our sports center. As previously announced, we will be conducting essential maintenance on our underground parking lot. As a result, the underground parking facility will be unavailable from April 1st to April 7th. During this period, we kindly ask you to use the temporary outdoor parking lot located across from the main entrance. We are committed to completing the work as quickly as possible. We sincerely apologize for any inconvenience this may cause and appreciate your patience and cooperation.</span>',
        opts: ['① 스포츠 센터의 주차 관리 직원 채용을 공고하려고', '② 공사 지연으로 인한 휴관 기간 연장을 공지하려고', '③ 무단 주차 시 차량이 견인될 수 있음을 경고하려고', '④ 새로운 차량 등록 시스템의 도입 일정을 안내하려고', '⑤ 주차장 보수 공사 기간 중 임시 주차장 이용을 요청하려고'], keep: true, a: 4,
        ex: '정답 ⑤ · we kindly ask you to use the temporary outdoor parking lot(임시 야외 주차장을 이용해 달라) = 글의 목적. ② 휴관이 아니라 지하 주차장만 못 씀 · ③ 견인 경고 없음 · ①④ 언급 없음' }] },
    { type: 'note', title: '해설 · 왜 이게 답일까', guide: '형광 문장을 읽고, 화살표를 따라 단서 → 근거 → 정답으로 내려가요.', items: [
      { title: '18번 해설',
        para: [
          { en: 'We greatly appreciate your continued use of our sports center.', ko: '센터를 계속 이용해 줘서 감사 — 편지 첫 인사(흘려 읽어도 돼요)' },
          { tag: '단서 1', en: 'As previously announced, we will be conducting [[clue|essential maintenance on our underground parking lot]].', ko: '지하 주차장 보수 공사를 한다 → 무슨 일이 생기는지' },
          { tag: '단서 2', en: 'As a result, the underground parking facility will be [[clue|unavailable from April 1st to April 7th]].', ko: '4월 1~7일 지하 주차장을 못 쓴다 → 그럼 어떻게 하라는 걸까?' },
          { tag: '정답 근거', en: 'During this period, [[key|we kindly ask you to use the temporary outdoor parking lot]] located across from the main entrance.', ko: '그 기간에 임시 야외 주차장을 써 달라고 요청 = 글을 쓴 이유' },
          { en: 'We are committed to completing the work as quickly as possible.', ko: '빨리 끝내겠다는 다짐' },
          { en: 'We sincerely apologize for any inconvenience this may cause and appreciate your patience and cooperation.', ko: '사과와 감사 — 편지 마무리 인사' }],
        chain: [
          { k: '단서', t: '<span class="en">essential maintenance on our underground parking lot</span><br>→ 지하 주차장 <b>보수 공사</b>를 한다' },
          { k: '단서', t: '<span class="en">unavailable from April 1st to April 7th</span><br>→ 그 기간 지하 주차장을 <b>못 쓴다</b>' },
          { k: '근거', t: '<span class="en"><b>we kindly ask you to</b> use the temporary outdoor parking lot</span><br>→ <b>ask you to ~</b> = 요청 표현 = 목적 문제의 정답 문장!' },
          { k: '정답', t: '⑤ 주차장 보수 공사 기간 중 <b>임시 주차장 이용을 요청</b>하려고' },
          { k: '함정', t: '② <b>휴관</b> 기간 연장 ✘ — 센터가 닫는 게 아니라 <b>지하 주차장만</b> 못 써요 · 공사 <b>지연</b>도 없어요' }],
        opts: [
          { n: '①', tag: '없는 말', t: '주차 관리 <b>직원 채용</b> — 지문에 전혀 없어요' },
          { n: '②', tag: '반대', t: '<b>휴관</b> 기간 연장 — 센터는 그대로, 지하 주차장만 못 써요. 공사 <b>지연</b>도 없어요' },
          { n: '③', tag: '없는 말', t: '무단 주차 시 <b>견인</b> 경고 — 언급 없음' },
          { n: '④', tag: '없는 말', t: '새 차량 <b>등록 시스템</b> 도입 — 언급 없음' },
          { n: '⑤', tag: '정답', t: '보수 공사 기간 중 <b>임시 주차장 이용 요청</b> — <span class="en">we kindly ask you to use the temporary outdoor parking lot</span>' }],
        flow: ['인사 + 지하 주차장 보수 공사 알림', '4월 1~7일 지하 주차장 이용 불가 → 임시 야외 주차장 이용 요청', '빨리 끝내겠다는 다짐 + 사과·감사', '공사 기간에는 임시 야외 주차장을 이용해 주세요.'],
        crux: { en: 'During this period, [[s|we]] kindly [[v|ask]] you to use the temporary outdoor parking lot located across from the main entrance.',
          cut: 'During this period / we kindly ask you / to use the temporary outdoor parking lot / located across from the main entrance.',
          ko: '이 기간 동안, 정문 맞은편에 위치한 임시 야외 주차장을 이용해 주시기를 정중히 요청드립니다.',
          why: '<b>ask you to V</b> = ~해 달라고 요청하다 → 목적 문제에서 가장 강한 신호예요. <b>located across from ~</b>는 앞의 parking lot을 뒤에서 꾸며요(과거분사: ~에 위치한). 이 문장을 \'주차장 위치 안내\'로만 읽으면 ①④ 같은 엉뚱한 선지에 끌려요.' } }] },
    { type: 'order', title: '흐름 순서 맞추기', guide: '한국말 카드를 글의 흐름대로 눌러요.', items: [
      { ko: true, lines: ['센터를 계속 이용해 줘서 고맙다고 인사한다', '지하 주차장 보수 공사를 한다고 알린다', '4월 1일~7일에는 지하 주차장을 쓸 수 없다', '그동안 정문 맞은편 임시 야외 주차장을 써 달라고 요청한다', '빨리 끝내겠다고 약속하고 불편에 사과한다'] }] },
    { type: 'mc', title: '이해 확인', guide: '같은 지문을 제대로 이해했는지 확인해요.', items: [
      { q: '이 글을 한 문장으로 바르게 요약한 것은?', opts: ['Members should park in a temporary outdoor lot while the underground lot is being repaired.', 'The sports center will close for a week because of repair work.', 'Members who park illegally will have their cars towed away.', 'The sports center is looking for workers to manage its parking lot.'], ex: '정답 ▶ 지하 주차장 보수 중에는 임시 야외 주차장 이용. 센터 휴관(②)이 아니에요.' },
      { q: '<span class="en">we kindly ask you to use the temporary outdoor parking lot</span> 의 뜻으로 알맞은 것은?', opts: ['임시 야외 주차장을 이용해 달라고 정중히 요청한다', '임시 야외 주차장이 곧 문을 닫는다고 알린다', '야외 주차장을 이용하면 요금을 받는다고 안내한다', '야외 주차장 공사에 협조해 달라고 부탁한다'], ex: '정답 ▶ ask you to V = ~해 달라고 요청하다 · temporary = 임시의' },
      { q: '다음 문장이 글의 내용과 맞으면 O, 틀리면 X를 고르세요.<br><span class="en">The underground parking lot cannot be used for about a week.</span>', opts: ['O', 'X'], keep: true, a: 0, ex: '정답 ▶ O · April 1st to April 7th = 약 일주일 동안 unavailable(이용 불가)' },
      { q: '<span class="en">During <b>this period</b></span> 에서 this period가 가리키는 것은?', opts: ['4월 1일부터 4월 7일까지', '센터가 처음 문을 연 때부터 지금까지', '공사가 끝난 뒤 일주일', '회원 가입 기간'], ex: '정답 ▶ 바로 앞 문장의 from April 1st to April 7th(지하 주차장을 못 쓰는 기간)' },
      { q: '빈칸에 들어갈 말로 알맞은 것은?<br><span class="en">The underground parking facility will be ________ from April 1st to April 7th.</span>', opts: ['unavailable', 'temporary', 'essential', 'located'], ex: '정답 ▶ unavailable(이용할 수 없는) · 보수 공사의 결과(As a result)' }] }
    ] }
  ]
};
