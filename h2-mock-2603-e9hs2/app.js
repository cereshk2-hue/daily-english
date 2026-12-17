/* 데일리 학습 패키지 엔진 — 과별 데이터(window.PKG)만 바꾸면 그대로 재사용
   탭: 오늘의 학습(DAY 세트, 순서대로·점수·문자) / 본문 / 유형별 연습(자유, 점수 미반영)
   이어하기: DAY 세트는 문제 하나 풀 때마다 저장 → 나갔다 와도 그 문제부터 */
(function () {
  'use strict';
  var P = window.PKG;
  /* Wrap-up 시험(P.tests): 오답 노트·시트 기록에서는 DAY처럼 다루려고 가짜 DAY를 붙인다 (P.days 뒤 번호) */
  var TESTS = P.tests || [], CIRC = '①②③④⑤';
  var TL = P.testLabel || 'Wrap-up'; /* 11/10 탭 이름을 교재마다 (중1 천재 4과: '실전 문제'). 시트 기록 이름은 그대로 'Wrap-up' */
  var TD = TESTS.map(function (t) { return { id: 'w:' + t.id, name: 'Wrap-up', range: t.short, steps: [{ title: t.title, type: 'mc', items: [] }], test: t }; });
  function DX(i) { return i < P.days.length ? P.days[i] : TD[i - P.days.length]; }
  function ALLD() { return P.days.concat(TD); }
  function dayById(id) { return ALLD().filter(function (x) { return x.id === id; })[0]; }
  function idxById(id) { return ALLD().findIndex(function (x) { return x.id === id; }); }
  /* 주요 문장 스크램블: 어법선택에 나온 문장(핵심 문법이 들어간 본문 문장)으로 스크램블을 만든다 (선생님 요청).
     문장이 3개보다 적으면 데이터의 원래 문장을 쓴다. 예전 기록의 '본문 스크램블' 점수는 migrate에서 이어 붙인다. */
  var HS = /^고/.test(P.school || '');
  function SKIP(i) { return i < (P.startAt || 0) || (P.skip || []).indexOf(P.days[i].id) >= 0; }
  P.days.forEach(function (d) {
    var nz = function (x) { return String(x).toLowerCase().replace(/[’‘`]/g, "'").replace(/\s+/g, ' ').trim(); };
    var unq = function (x) { return String(x).trim().replace(/^["“]/, '').replace(/["”]$/, '').trim(); };
    var lines = d.passage.filter(function (l) { return l[0] !== '#' && l[2] && !(/^[❶-❿]$/.test(l[1])); }), picked = [], exOf = {}, gapOf = {}, trapOf = {};
    /* 고등: 문장 전체 스크램블 대신 문법 포인트(어법선택 정답 자리) 3~4단어를 찾고, 문제 낼 때 그 둘레 6~8단어로 넓힌다(scrSpan) */
    var gapAt = function (q, t) {
      var m = /\{([^}|]*)\|[^}]*\}/.exec(q.s); if (!m) return null;
      var pre = nz(q.s.slice(0, m.index).replace(/\{([^}|]*)[^}]*\}/g, '$1')), full = nz(q.s.replace(/\{([^}|]*)[^}]*\}/g, '$1')).replace(/^\(|\)$/g, '').replace(/[.!?"]+$/, '');
      var T = nz(t), off = T.indexOf(full); if (off < 0) return null;
      var pos = off + (pre ? pre.length + (/\s$/.test(q.s.slice(0, m.index)) ? 1 : 0) : 0);
      var ws = T.slice(0, pos).split(' ').length - 1, n = nz(m[1]).split(' ').length, W = T.split(' ').length;
      var Wd = String(t).trim().split(/\s+/), FN = /^(a|an|the|of|to|in|on|at|for|with|by|from|our|their|my|your|his|her|its|and|or|but|that|as|some|any)$/i;
      var a = ws, b = Math.min(W - 1, ws + Math.min(n, 4) - 1), goal = Math.min(4, Math.max(3, n));
      var right = function () { return b < W - 1 && !/[,;:]$/.test(Wd[b]); };
      while (b - a + 1 < goal) { if (right()) b++; else if (a > 0) a--; else break; }
      if (b - a + 1 < 4 && FN.test(String(Wd[b]).replace(/[^a-z']/gi, '')) && right()) b++; /* 'to eat a' → 'to eat a sandwich' */
      return b - a + 1 >= 3 ? [a, b] : null;
    };
    d.steps.forEach(function (st) {
      if (st.type !== 'pick' || !/어법/.test(st.title)) return;
      st.items.forEach(function (q) {
        var f = nz(q.s.replace(/\{([^}|]*)[^}]*\}/, '$1')).replace(/^\(|\)$/g, '').replace(/[.!?"]+$/, '');
        lines.forEach(function (l, i) { var t = unq(l[1]), w = t.split(/\s+/).length; if (w >= 5 && w <= 24 && /[.!?]$/.test(t) && !/["“”]/.test(t) && nz(t).indexOf(f) >= 0) { if (picked.indexOf(i) < 0) picked.push(i); if (q.ex) exOf[i] = (exOf[i] ? exOf[i] + '\n\n' : '') + q.ex; if (!gapOf[i]) { gapOf[i] = gapAt(q, t); var tm = /\{([^}|]*)\|([^}]*)\}/.exec(q.s); if (gapOf[i] && tm) trapOf[i] = { ok: tm[1].trim(), no: tm[2].trim() }; } } });
      });
    });
    picked.sort(function (a, b) { return a - b; });
    if (picked.length > 7) { var keep = [], stepN = picked.length / 7; for (var k = 0; k < 7; k++) keep.push(picked[Math.floor(k * stepN)]); picked = keep; }
    d.steps.forEach(function (st) {
      if (st.type !== 'scramble' || st.items.some(function (q) { return q.chunks; })) return; /* 덩어리 스크램블(본문 완전정복)은 그대로 */
      st.title = '주요 문장 스크램블'; st.guide = HS ? '문법 포인트가 들어간 6~8단어가 비어 있어요. 카드 하나는 어법상 틀린 함정이에요! 우리말을 보고 바른 낱말만 순서대로 눌러 빈칸을 채우세요.' : '핵심 문법이 들어간 문장이에요. 우리말에 맞게 단어를 눌러 문장을 완성하세요.';
      if (picked.length >= 3) st.items = picked.map(function (i) { return { ko: unq(lines[i][2]), en: unq(lines[i][1]), gap: gapOf[i] || null, trap: trapOf[i] || null, ex: exOf[i] ? '이 문장의 문법 포인트\n' + exOf[i] : '' }; });
    });
  });
  var KEY = 'daily:' + P.id;
  /* 카톡 안 브라우저 감지: 기록이 지워질 수 있어 크롬·사파리로 열도록 안내 */
  var IN_APP = false; /* 카톡 안내 꺼짐: 대부분 카톡으로 학습 (선생님 요청) */
  var LINKS = {}; /* 예전 claude.ai 사본 주소는 더 쓰지 않음 → 지금 주소(GitHub)를 그대로 바깥 브라우저로 연다 */
  function hereURL() { return location.protocol === 'https:' ? location.origin + location.pathname : ''; }
  /* 브라우저가 저장 공간을 함부로 지우지 않도록 요청 */
  try { if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {}); } catch (e) {}
  var app = document.getElementById('app');
  var CIRC = '①②③④⑤⑥⑦⑧⑨⑩';
  var SHORT = { note: '해설', fixs: '문장고치기', gate: '한 판', multi: '모두고르기', hunt: '틀린곳', vocab: '어휘', tf: 'TF', verb: '동사변형', error: '오류찾기', order: '문장순서', scramble: '주요문장', mc: '문법', insert: '삽입', odd: '어색한문장', blank: '빈칸' };

  /* ---------- 저장 ---------- */
  /* 학생별 저장: 같은 기기(학원 아이패드)를 여러 학생이 써도 기록이 섞이지 않게 이름마다 따로 저장한다.
     daily:<단원>:<이름> = 그 학생 기록, daily:roster = 이 기기에서 쓴 이름 목록, daily:who = 마지막 학생 */
  function lsGet(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function roster() { try { return JSON.parse(lsGet('daily:roster')) || []; } catch (e) { return []; } }
  function addRoster(n) { var r = roster().filter(function (x) { return x !== n; }); r.unshift(n); lsSet('daily:roster', JSON.stringify(r.slice(0, 60))); }
  function dropRoster(n) { lsSet('daily:roster', JSON.stringify(roster().filter(function (x) { return x !== n; }))); if (lsGet('daily:who') === n) lsSet('daily:who', ''); }
  (function legacy() { /* 예전 방식(daily:<단원> 하나) 기록을 그 학생 이름 칸으로 옮긴다 */
    var old = lsGet(KEY); if (!old) return;
    try { var o = JSON.parse(old); if (o && o.name) { if (!lsGet(KEY + ':' + o.name)) lsSet(KEY + ':' + o.name, old); addRoster(o.name); if (!lsGet('daily:who')) lsSet('daily:who', o.name); } localStorage.removeItem(KEY); } catch (e) {}
  })();
  function load(n) { var o = null; if (n) { try { o = JSON.parse(lsGet(KEY + ':' + n)); } catch (e) {} } o = o || {}; o.days = o.days || {}; o.name = n || ''; if (n) legacyMerge(o); return o; }
  /* 모의고사를 번호별로 나누기 전(예전 DAY)의 완료 기록 → 새 번호에 '이전 완료'로 남김. P.legacy = { key: 예전 저장 이름(주소가 바뀐 경우), map: { 예전 DAY id: [새 번호 id…] } } */
  function legacyMerge(o) {
    var Lg = P.legacy, ver = Lg && Lg.v || 1; if (!Lg || !Lg.map || o.legacyDone === ver || (ver === 1 && o.legacyDone === true)) return;
    var src = o; if (Lg.key) { try { src = JSON.parse(lsGet(Lg.key + ':' + o.name)); } catch (e) { src = null; } }
    if (src && src.days) Object.keys(Lg.map).forEach(function (oid) {
      var od = src.days[oid]; if (!od) return;
      var ent = (od.history || []).slice(), c = 0, t = 0;
      Object.keys(od.scores || {}).forEach(function (k) { c += od.scores[k][0]; t += od.scores[k][1]; });
      if (od.finished) ent.push({ c: c, t: t, pct: t ? Math.round(c / t * 100) : 0, finished: od.finished, review: od.reviewDone || null });
      ent.forEach(function (e) { Lg.map[oid].forEach(function (nid) {
        var dd = P.days.filter(function (x) { return x.id === nid; })[0]; if (!dd) return;
        var nd = o.days[nid] || (o.days[nid] = { scores: {}, wrong: {}, started: null, finished: null, run: null, history: [], titles: dd.steps.map(function (x) { return x.title; }) });
        nd.history = nd.history || [];
        if (!nd.history.some(function (h) { return h.finished === e.finished; })) nd.history.push({ c: e.c, t: e.t, pct: e.pct, started: null, finished: e.finished, review: e.review || null, restored: true });
      }); });
    });
    o.legacyDone = ver;
  }
  var S = (function () { var r = roster(), w = lsGet('daily:who'); /* 이름이 하나뿐인 기기(학생 폰)는 바로 그 학생, 여럿이면(아이패드) 매번 고르게 */
    return r.length === 1 ? load(r[0]) : r.length > 1 ? load('') : load(w || ''); })();
  function useStudent(n) { S = load(n); addRoster(n); lsSet('daily:who', n); migrate(); save(); }
  var STORE_OK = (function () { try { var k = KEY + ':t'; localStorage.setItem(k, '1'); var ok = localStorage.getItem(k) === '1'; localStorage.removeItem(k); return ok && !/^file:/.test(location.protocol) || ok && !/\\Temp\\|\/Temp\//i.test(decodeURIComponent(location.pathname)); } catch (e) { return false; } })();
  function save() { if (!S.name) return; try { localStorage.setItem(KEY + ':' + S.name, JSON.stringify(S)); } catch (e) {} }
  /* 단계 구성이 바뀌어도(예: 일치·불일치 추가) 저장된 점수가 엉뚱한 단계로 가지 않게 단계 이름으로 다시 맞춘다.
     예전 기록에 단계 이름이 없으면 PKG.stepsBefore(예전 단계 이름 목록)를 기준으로 삼는다. */
  function migrate() {
    var changed = false;
    P.days.forEach(function (d) {
      var st = S.days[d.id]; if (!st) return;
      var cur = d.steps.map(function (x) { return x.title; });
      var old = (st.titles || P.stepsBefore || cur).map(function (t) { return t === '본문 스크램블' ? '주요 문장 스크램블' : t; });
      if (old.join('|') !== cur.join('|')) {
        var mv = function (o) { var n = {}; Object.keys(o || {}).forEach(function (k) { var j = cur.indexOf(old[k]); if (j >= 0) n[j] = o[k]; }); return n; };
        st.scores = mv(st.scores); st.wrong = mv(st.wrong);
        if (st.run) { var j = cur.indexOf(old[st.run.si]); if (j >= 0) st.run.si = j; else st.run = null; }
        changed = true;
      }
      if (!st.titles || st.titles.join('|') !== cur.join('|')) { st.titles = cur; changed = true; }
    });
    if (changed) save();
  }
  migrate();

  /* ---------- 선생님 구글 시트로 자동 기록 ----------
     ../config.js 의 window.SHEET_URL 로 보낸다. 못 보낸 건 기기에 모아 두었다가 다음에 다시 보낸다(인터넷 끊겨도 안전). */
  var SHEET = window.SHEET_URL || '', OUTK = 'daily:outbox', flushing = false;
  function outbox() { try { return JSON.parse(lsGet(OUTK)) || []; } catch (e) { return []; } }
  function devId() { var d = lsGet('daily:dev'); if (!d) { d = Math.random().toString(36).slice(2, 8); lsSet('daily:dev', d); } return d; }
  function report(kind, d, extra) {
    if (d && d.test) return reportTest(kind, d.test, extra);
    if (!SHEET || !S.name) return;
    try {
      var st = DS(d.id), g = dayProgress(d), w = [];
      d.steps.forEach(function (s, i) { var ws = st.wrong[i] || []; if (ws.length) w.push(stepShort(s) + '(' + ws.map(function (q) { return q.key; }).join(', ') + ')'); });
      var row = { t: Date.now(), kind: kind, name: S.name, unitId: P.id, school: P.school, unit: P.unit + ' ' + P.title, day: d.name, range: d.range,
        done: g.done, total: d.steps.length, c: g.c, tt: g.t, pct: pctOf(g.c, g.t), attempt: attemptNo(d), finished: !!g.finished,
        review: !g.finished ? '' : !wrongCount(d) ? '틀린 문제 없음' : st.reviewDone ? '완료' : '안 함', wrongN: wrongCount(d),
        started: st.started || 0, ended: st.finished || 0, mins: st.started && st.finished ? Math.max(1, Math.round((st.finished - st.started) / 60000)) : '',
        code: g.finished ? checkCode(d) : '', wrong: g.finished ? w.join(' / ') : '', weak: g.finished ? weakText(d) : '', dev: devId(), step: '', stepScore: '' };
      if (extra) Object.keys(extra).forEach(function (k) { row[k] = extra[k]; });
      var q = outbox(); q.push(row); lsSet(OUTK, JSON.stringify(q.slice(-300)));
    } catch (e) {}
    flush();
  }
  function flush() {
    if (!SHEET || flushing || !window.fetch) return;
    var q = outbox().slice(0, 40); if (!q.length) return;
    flushing = true;
    fetch(SHEET, { method: 'POST', mode: 'no-cors', keepalive: true, headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ k: window.SHEET_KEY || '', rows: q }) })
      .then(function () { var all = outbox(), sent = {}; q.forEach(function (r) { sent[r.t + r.name + r.kind] = 1; });
        lsSet(OUTK, JSON.stringify(all.filter(function (r) { return !sent[r.t + r.name + r.kind]; }))); flushing = false; if (outbox().length) setTimeout(flush, 500); },
        function () { flushing = false; });
  }
  try { window.addEventListener('online', flush); document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') flush(); }); } catch (e) {}

  /* ---------- 학생 명단 확인 ----------
     선생님 시트의 '학생명단' 탭(이름 · 학생 코드)에 있는 학생만 들어온다. 탭이 비어 있으면 예전처럼 누구나.
     한 번 확인된 학생은 이 기기에 기억(daily:pass) → 인터넷이 잠깐 안 돼도 공부 가능. 열 때마다 다시 확인해서
     선생님이 명단에서 지우면 다음에 열 때부터 막힌다. */
  var PASSK = 'daily:pass', GATE = lsGet('daily:gate') === '1', DENY = {};
  /* daily:pass = { 이름: { c: 코드, u: { 단원id: 확인 시각 } } } — 코드는 기기에 한 번만, 교재(단원)는 따로 확인 */
  function passes() { try { return JSON.parse(lsGet(PASSK)) || {}; } catch (e) { return {}; } }
  function myPass(n) { var x = passes()[n]; return x && x.c ? x : null; }
  function setPass(n, c, unitOk) { var p = passes(), x = p[n] && p[n].c ? p[n] : { c: c, u: {} };
    if (c == null) { delete p[n]; } else { x.c = c; x.u = x.u || {}; if (unitOk === true) x.u[P.id] = Date.now(); else if (unitOk === false) delete x.u[P.id]; p[n] = x; }
    lsSet(PASSK, JSON.stringify(p)); }
  function ncode(c) { return String(c == null ? '' : c).replace(/\D/g, '').replace(/^0+/, ''); }
  function needPass() { if (!GATE || !SHEET || !S.name) return false; var x = myPass(S.name); return !(x && x.u && x.u[P.id]); }
  function checkPass(n, c, reg) { /* → {gate, ok, why}. 시트가 아직 옛 코드면 gate:false. 연결이 안 되면 실패(reject) */
    var u = SHEET + (SHEET.indexOf('?') < 0 ? '?' : '&') + 'check=1&name=' + encodeURIComponent(n || '') + '&code=' + encodeURIComponent(ncode(c)) + '&school=' + encodeURIComponent(P.school || '') + (reg ? '&reg=1' : '') + '&_=' + Date.now();
    return fetch(u, { cache: 'no-store' }).then(function (r) { return r.text(); }).then(function (t) {
      var j = null; try { j = JSON.parse(t); } catch (e) {}
      if (!j || typeof j.gate !== 'boolean') j = { gate: false, ok: false };
      GATE = j.gate; lsSet('daily:gate', GATE ? '1' : '');
      return j;
    });
  }
  function applyCheck(n, c, j) { /* 결과를 기기에 기억 */
    if (!j.gate || !n) return;
    if (j.ok) { setPass(n, ncode(c), true); delete DENY[n]; }
    else if (j.why === 'unit') { setPass(n, ncode(c), false); DENY[n] = 'unit'; }
    else if (j.why === 'blocked') { setPass(n, null); DENY[n] = 'blocked'; }
    else { setPass(n, null); DENY[n] = 'code'; }
  }
  function gateSync() { /* 화면을 열 때: 명단이 켜졌는지, 지금 학생이 아직 명단에 있고 이 교재가 열려 있는지 */
    if (!SHEET || !window.fetch) return;
    var n = S.name, pc = n && myPass(n), was = GATE + '|' + needPass() + '|' + (DENY[n] || '');
    checkPass(n, pc ? pc.c : '').then(function (j) {
      if (pc) applyCheck(n, pc.c, j);
      if (was !== GATE + '|' + needPass() + '|' + (DENY[n] || '') && app.querySelector('.bnav, #nameform, #passform')) { var y = window.scrollY; home(); window.scrollTo(0, y); }
    }, function () {});
  }
  function tryEnter(n, c, msg, btn) {
    if (String(c || '').replace(/\D/g, '').length < 4) { msg.textContent = '학생 코드는 숫자 4자리예요. 처음이면 기억하기 쉬운 숫자 4자리를 정해 주세요.'; msg.hidden = false; return; }
    var old = btn.textContent; btn.disabled = true; btn.textContent = '확인 중…'; msg.hidden = true;
    checkPass(n, c, true).then(function (j) {
      btn.disabled = false; btn.textContent = old;
      applyCheck(n, c, j);
      if (!j.gate || j.ok) { useStudent(n); if (j.isNew) { S.newCode = String(c).replace(/\D/g, ''); save(); } home(); return; }
      if (j.why === 'unit') { useStudent(n); home(); return; } /* 코드는 맞음 → '열어 주지 않은 과제' 안내 화면 */
      msg.textContent = j.why === 'blocked' ? '지금은 이 이름으로 학습할 수 없어요. 선생님께 말씀드려 주세요.'
        : j.why === 'code' ? '이 이름은 다른 코드로 이미 등록돼 있어요. 내 코드를 잊었다면 선생님께 물어보세요.'
        : j.why === 'new' ? '처음 들어오는 이름이에요. 학생 코드는 숫자 딱 4자리로 만들어 주세요. (지금 ' + String(c || '').replace(/\D/g, '').length + '자리)' : '이름이나 학생 코드를 확인해 주세요.';
      msg.hidden = false;
    }, function () { btn.disabled = false; btn.textContent = old; msg.textContent = '인터넷 연결을 확인하고 다시 눌러 주세요.'; msg.hidden = false; });
  }

  setTimeout(flush, 800);
  function DS(id) { return S.days[id] || (S.days[id] = { scores: {}, wrong: {}, started: null, finished: null, run: null, titles: (P.days.filter(function (d) { return d.id === id; })[0] || { steps: [] }).steps.map(function (x) { return x.title; }) }); }

  /* ---------- 도구 ---------- */
  function E(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function shuffleDiff(a) { if (a.length < 2) return a.slice(); var s, n = 0; do { s = shuffle(a); n++; } while (s.join('\u0001') === a.join('\u0001') && n < 20); return s; }
  function norm(s) { return String(s).toLowerCase().replace(/[’‘`]/g, "'").replace(/\s+/g, ' ').trim(); }
  function strip(h) { return String(h).replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&'); }
  function cut(s, n) { s = String(s); return s.length > n ? s.slice(0, n) + '…' : s; }
  function $(sel) { return app.querySelector(sel); }
  /* 약한 유형(70% 미만)과 그 뒤 보충 연습 결과: 선생님 시트·결과 카드에 쓰인다 */
  function weakList(d) {
    var st = DS(d.id), out = [];
    d.steps.forEach(function (s, i) { var sc = st.scores[i]; if (!sc || sc[0] / sc[1] >= 0.7) return;
      var ex = (st.extra || {})[i] || [], last = ex[ex.length - 1], best = null;
      ex.forEach(function (x) { if (!best || x.c / x.t > best.c / best.t) best = x; });
      out.push({ i: i, s: s, sc: sc, n: ex.length, last: last, ok: !!best && best.c / best.t >= 0.7, best: best }); });
    return out;
  }
  function weakText(d) {
    return weakList(d).map(function (w) { return stepShort(w.s) + ' ' + w.sc[0] + '/' + w.sc[1] + ' → ' + (w.n ? '보충 ' + w.best.c + '/' + w.best.t + (w.ok ? ' ✓' : '') + (w.n > 1 ? ' (' + w.n + '번)' : '') + ' ' + fmtTime(w.last.at) : '보충 안 함'); }).join(' / ');
  }
  function stepShort(st) { return st.type === 'pick' ? st.title : st.type === 'mc' && /실전/.test(st.title) ? '실전' : st.type === 'mc' && /일치/.test(st.title) ? '일치' : st.type === 'mc' && /요약/.test(st.title) ? '요약문' : st.type === 'mc' && /대의/.test(st.title) ? '대의' : st.type === 'mc' && /어휘/.test(st.title) ? '어휘' : st.type === 'mc' && /순서/.test(st.title) ? '순서' : SHORT[st.type]; }
  var CARD = { fixs: '고치기', gate: '한 판', multi: '모두', hunt: '틀린곳', vocab: '단어', tf: 'T/F', verb: '동사', error: '오류', order: '순서', scramble: '스크램블', mc: '문법', insert: '삽입', odd: '어색', blank: '빈칸' };
  function cardLabel(st) { return st.type === 'pick' ? (/어법/.test(st.title) ? '어법' : '어휘') : st.type === 'mc' && /실전/.test(st.title) ? '실전' : st.type === 'mc' && /일치/.test(st.title) ? '일치' : st.type === 'mc' && /요약/.test(st.title) ? '요약' : CARD[st.type]; }
  function fmtTime(t) { var d = new Date(t); return (d.getMonth() + 1) + '/' + d.getDate() + ' ' + String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0'); }
  function top() { window.scrollTo(0, 0); }
  var TAB = 'today', SEL = 0;
  var HUBM = /[?&]hub=([A-Za-z0-9-]+)/.exec(location.search), FROM_HUB = HUBM ? HUBM[1] : '';
  try { if (FROM_HUB) sessionStorage.setItem('fromHub', FROM_HUB); else FROM_HUB = sessionStorage.getItem('fromHub') || ''; } catch (e) {} /* 본문·유형별 탭에서 고른 DAY */

  /* ---------- 문항 만들기 ---------- */
  /* 모의고사처럼 본문을 '#' 제목으로 나눈 세트: 문항마다 몇 번 지문인지 찾아서 q.src 에 붙인다.
     본문 문장이 들어 있는 문항은 자동으로 찾고, 단어·T/F·문법 문항은 데이터의 n(문항 번호)을 쓴다. */
  function sections(d) {
    var isSec = function (l) { return l[0] === '#' || (!l[0] && /^[❶-❿]$/.test(l[1]) && !l[2]); };
    if (!d || !d.passage.some(isSec)) return null;
    var out = [], cur = null;
    d.passage.forEach(function (l) { if (isSec(l)) out.push(cur = { label: l[0] === '#' ? l[1] : '본문 ' + l[1], text: '' }); else if (cur) cur.text += ' ' + norm(l[1]); });
    return out;
  }
  function filled(type, q) {
    var s = '';
    if (type === 'pick') s = q.s.replace(/\{([^}|]*)[^}]*\}/, '$1');
    else if (type === 'verb') s = q.s.replace('___', q.a[0]);
    else if (type === 'error') { var k = 0; s = q.s.replace(/\[\[(.+?)\]\]/g, function (a, b) { return k++ === q.w ? q.fix : b; }); }
    else if (type === 'blank') s = q.s.replace('____', q.opts[0]);
    else if (type === 'scramble') s = q.en;
    else if (type === 'hunt') s = q.s.replace(/\[\[([^|\]]*)\|([^\]]*)\]\]/g, '$2');
    else if (type === 'order' || type === 'insert') s = q.lines[0];
    else if (type === 'odd') s = q.lines[q.odd === 0 ? 1 : 0];
    return s;
  }
  /* 근거 문장: 본문에서 str 이 들어 있는 줄을 찾아 [영어, 해석, 찾은 부분] */
  function findLine(d, str) {
    var k = norm(str).replace(/[.!?"]+$/, ''); if (!k) return null;
    var l = d.passage.filter(function (x) { return x[0] !== '#' && x[2] && norm(x[1]).indexOf(k) >= 0; })[0];
    return l ? [l[1], l[2], str] : null;
  }
  function findLines(d, list) {
    var out = [], seen = {};
    [].concat(list || []).forEach(function (x) { var l = x && findLine(d, x); if (l && !seen[l[0]]) { seen[l[0]] = 1; out.push(l); } });
    return out;
  }
  /* 일치·불일치 등: box: ['❷'] → 그 본문 단락을 문제 아래 상자로 보여 준다 */
  function boxHTML(d, box) {
    var on = false, out = [];
    d.passage.forEach(function (l) {
      if (l[0] === '#' || (!l[0] && /^[❶-❿]$/.test(l[1]) && !l[2])) { on = box.indexOf(l[0] === '#' ? l[1] : l[1]) >= 0; return; }
      if (on) out.push(E((l[0] ? l[0] + ': ' : '') + l[1]));
    });
    return out.length ? '<span class="exam-box en">' + out.join(' ') + '</span>' : '';
  }
  /* 11/5 선생님: 단어 퀴즈도 맞히든 틀리든 그 단어가 본문 어디에 어떤 맥락으로 쓰였는지 문장+해석을 보여 준다.
     w[3](본문 속 표현)이 있으면 그걸로, 없으면 낱말 어간으로 본문에서 찾는다 */
  function vocabEv(d, w) {
    if (!d || !d.passage || !w) return [];
    if (w[3]) return findLines(d, w[3]);
    var raw = String(w[0] || '').replace(/\(.*?\)|~|…|\.\.\./g, ' ').replace(/\b[A-Z]\b/g, ' ').replace(/-ing\b/g, ' ').toLowerCase()
      .replace(/one's|oneself|someone|something|\bsb\b|\bsth\b/g, ' ').replace(/^\s*be\s+/, ' ');
    var toks = raw.split(/\s+/).filter(function (x) { return /^[a-z'-]+$/.test(x); });
    if (!toks.length || !toks.some(function (t) { return t.length > 2; })) return [];
    var pat = toks.map(function (t) {
      if (/e$/.test(t) && t.length > 2) return t.slice(0, -1) + '(?:e|es|ed|ing)';
      if (/[^aeiou]y$/.test(t)) return t.slice(0, -1) + '(?:y|ies|ied|ying)';
      if (t.length > 6) return t.replace(/[-']/g, '.') + '[a-z]*';
      return t.replace(/[-']/g, '.') + '(?:' + t.slice(-1) + ')?(?:s|es|ed|d|ing)?';
    }).join("(?:\\s+[a-z'-]+){0,3}?\\s+");
    var re = new RegExp('\\b' + pat + '\\b', 'i'), out = [];
    d.passage.some(function (l) { if (l[0] === '#' || !l[2]) return false; var m = re.exec(l[1]); if (m) out.push([l[1], l[2], m[0]]); return !!m; });
    return out;
  }
  function autoEv(d, type, q) {
    if (!/^(pick|verb|error|blank|insert)$/.test(type)) return [];
    var f = type === 'insert' ? q.lines[q.given] : filled(type, q);
    return findLines(d, norm(f).split(/(?<=[.!?]["']?)\s+/).map(function (x) { return x.replace(/[.!?"]+$/, ''); })).map(function (l) { return [l[0], l[1], '']; });
  }
  function srcOf(secs, type, q) {
    var n = type === 'vocab' ? q[2] : type === 'tf' ? q[3] : q.n, s = '';
    if (n != null) { var hit = secs.filter(function (x) { return x.label.indexOf(n + '번') === 0 || x.label === '본문 ' + n; })[0]; return hit ? hit.label : (/^\d+$/.test(n) ? n + '번' : '본문 ' + n); }
    s = filled(type, q) || (type === 'tf' ? q[4] || '' : '');
    if (type === 'mc' && q.box && q.box.length === 1) { var bx = secs.filter(function (x) { return x.label === q.box[0]; })[0]; if (bx) return bx.label; }
    /* 가장 긴 문장으로 찾는다 (Yes. / Sure. 같은 짧은 첫 문장은 여러 대화에 있어 엉뚱한 대화로 표시되던 문제) */
    s = norm(s).split(/(?<=[.!?]["']?)\s+/).map(function (x) { return x.replace(/[.!?"]+$/, ''); }).sort(function (a, b) { return b.length - a.length; })[0] || '';
    var f = s && secs.filter(function (x) { return x.text.indexOf(s) >= 0; })[0];
    if (f) return f.label;
    /* 본문 문장을 그대로 쓰지 않는 문항(단어·T/F·문법): 겹치는 낱말이 가장 많은 본문을 고른다. 애매하면 비워 둔다 */
    var probe = type === 'vocab' ? q[0] : type === 'tf' ? q[0] : type === 'mc' ? strip(String(q.q).replace(/<br>/g, ' ')) + ' ' + strip(q.opts[0]) : '';
    var STOP = /^(that|this|with|from|have|they|their|there|what|when|which|about|were|been|into|than|then|them|your|will|would|could|should|some|other|these|those|very|also|only|just|more|most|does|did|doing|being|after|before|because|while|where|people|things|thing|said)$/;
    var ws = (norm(probe).match(/[a-z][a-z'-]{2,}/g) || []).filter(function (w) { return type === 'vocab' || (w.length > 3 && !STOP.test(w)); }).map(function (w) { return w.slice(0, Math.max(4, Math.min(w.length, 6) - 1)); });
    if (!ws.length) return '';
    var sc = secs.map(function (x) { return { l: x.label, n: ws.filter(function (w) { return new RegExp('\\b' + w.replace(/[^a-z'-]/g, '')).test(x.text); }).length }; }).sort(function (a, b) { return b.n - a.n; });
    var need = type === 'vocab' ? 1 : 2;
    return sc[0].n >= need && (!sc[1] || sc[0].n > sc[1].n) ? sc[0].l : '';
  }
  /* 11/1 선생님: 문장순서 단계에서 영어 순서 전에 '① 우리말로 내용 흐름'(본문 해석 문장)을 먼저 맞춘다. 같은 단계 안이라 단계 번호·기록은 그대로 */
  function koNorm(x) { return String(x || '').replace(/<[^>]+>/g, '').replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, ' ').trim().toLowerCase(); }
  function koFlow(step, d, qs) {
    if (step.type !== 'order' || !d) return qs;
    var M = {}; (d.passage || []).forEach(function (l) { if (l[0] !== '#' && l[1] && l[2]) M[koNorm(l[1])] = l[2]; });
    var out = [];
    qs.forEach(function (q) {
      var kos = (q.lines || []).map(function (en) { return M[koNorm(en)]; });
      var good = kos.length > 1 && kos.every(Boolean) && kos.filter(function (k, i) { return kos.indexOf(k) === i; }).length === kos.length;
      if (good) out.push(Object.assign({ t: 'order', ko: true, lines: kos, pool: shuffleDiff(kos.map(function (_, j) { return j; })), key: q.key + ' 우리말', src: q.src, en: q.lines }, q.tries3 ? { tries3: 1, att: 0, round: 1, phase: 'play' } : {}));
      if (good) q.afterKo = true;
      out.push(q);
    });
    return out;
  }
  function gen(step, d) { VOC = vocabOf(d); return koFlow(step, d, genRaw(step, d)); }
  /* 스크램블 빈칸 고르기: 그날 핵심어휘·숙어가 들어 있는 곳을 중심으로 6~8단어 (8단어 이하 문장은 통째로) */
  var VOC = [];
  function vocabOf(d) {
    var out = []; ((d && d.steps) || []).forEach(function (st) { if (st.type !== 'vocab') return; st.items.forEach(function (w) {
      var t = String(w[0] || '').toLowerCase().replace(/\(.*?\)|~|…|\.\.\./g, ' ').replace(/one's|someone|something|sb|sth|a\/b|[a-z]\/[a-z]/g, ' ').split(/\s+/).filter(function (x) { return /^[a-z'-]+$/.test(x); });
      if (t.length && !(t.length === 1 && t[0].length < 4)) out.push(t); }); });
    return out;
  }
  var FW = /^(a|an|the|of|to|and|or|but|in|on|at|for|with|from|by|as|that|which|who|whom|whose|my|your|his|her|its|our|their|this|these|those|is|are|was|were|be|been|very|so|not|no|than|into|about|over|if|when|while|because|can|could|will|would|should|may|might|must|do|does|did|have|has|had|i|we|you|he|she|it|they)$/;
  function scrSpan(W, anc) {
    var n = W.length; if (n <= 8) return [0, n - 1];
    var L = n >= 14 ? 8 : n >= 11 ? 7 : 6, w = W.map(function (x) { return x.toLowerCase().replace(/[^a-z'-]/g, ''); });
    var stem = function (x) { return x.length > 5 ? x.slice(0, x.length - 2) : x.replace(/s$/, ''); };
    var best = null;
    VOC.forEach(function (ph) {
      for (var i = 0; i + ph.length <= n; i++) {
        var ok = ph.every(function (p, k) { var a = w[i + k]; return k === 0 || ph.length === 1 ? a.indexOf(stem(p)) === 0 : a === p || a.indexOf(stem(p)) === 0; });
        if (ok && ph.length <= 8) { var c = Math.abs(i + ph.length / 2 - n / 2); if (!best || ph.length > best.len || (ph.length === best.len && c < best.c)) best = { a: i, b: i + ph.length - 1, len: ph.length, c: c }; }
      }
    });
    if (anc && anc[0] >= 0 && anc[1] < n && anc[1] - anc[0] < 8) best = { a: anc[0], b: anc[1] }; /* 어법 포인트가 1순위 */
    var mid = best ? (best.a + best.b) / 2 : (n - 1) / 2, top = null;
    for (var len = 6; len <= 8; len++) for (var a0 = 0; a0 + len <= n; a0++) {
      var b0 = a0 + len - 1;
      if (best && (best.a < a0 || best.b > b0)) continue;           /* 핵심 표현은 꼭 안에 */
      var pen = Math.abs(len - L) * 0.6 + Math.abs((a0 + b0) / 2 - mid) * 0.15;
      if (FW.test(w[b0]) && !/[,.;:!?]$/.test(W[b0])) pen += 3;      /* a·the·of·and…로 끝나면 어색 */
      if (a0 > 0 && FW.test(w[a0 - 1]) && !/[,;:]$/.test(W[a0 - 1])) pen += 2; /* 바로 앞이 a·the·of…면 덩어리가 잘림 */
      if (a0 > 0 && /,$/.test(W[a0]) && !/[,;:]$/.test(W[a0 - 1])) pen += 2; /* 'all,'처럼 쉼표 낀 낱말로 시작 */
      if (a0 > 0 && /[,;:]$/.test(W[a0 - 1])) pen -= 0.8;            /* 쉼표 뒤에서 시작하면 자연스러움 */
      if (/[,;:]$/.test(W[b0]) || b0 === n - 1) pen -= 0.5;
      if (b0 < n - 1 && !/[,;:]$/.test(W[b0]) && !FW.test(w[b0 + 1])) pen += 1.2; /* 바로 뒤가 내용어면 표현 중간에서 잘린 것 */
      if (!top || pen < top.p) top = { p: pen, a: a0, b: b0 };
    }
    return top ? [top.a, top.b] : [0, Math.min(n, L) - 1];
  }
  function genRaw(step, d) {
    var secs = sections(d);
    if (!secs) return gen0(step);
    var lab = function (q, raw) {
      var src = srcOf(secs, step.type, raw); if (src) { q.src = src; q.key = src.split(' ')[0] + ' ' + q.key; }
      var ev = step.type === 'tf' ? raw[4] : raw.ev;
      if (ev) { q.ev = findLines(d, ev); q.evLabel = '근거 문장'; } else { q.ev = autoEv(d, step.type, raw); q.evLabel = '문장 해석'; }
      if (raw.box) q.prompt = String(q.prompt || '') + boxHTML(d, raw.box);
      if (/요약/.test(step.title)) q.num = true;
      if (raw.flow) { q.flow = raw.flow; q.flowOn = step.type === 'insert' ? raw.given : -1; }
      if (raw.per) q.per = raw.per.map(function (p, i) { return { o: raw.opts[i], ko: p[0], ev: findLines(d, p[1]), note: p[2] || '' }; });
      return q;
    };
    if (step.type === 'vocab') return gen0(step).map(function (q) { var w = step.items.filter(function (x) { return x[0] === q.key; })[0]; q = lab(q, w); var v = vocabEv(d, w); if (v.length) { q.ev = v; q.evLabel = '본문에서는 이렇게 쓰였어요'; } return q; });
    if (step.type === 'fixs' && step.one) return shuffle(step.items.slice()).map(function (it) { var q = gen0({ type: 'fixs', title: step.title, items: [it] })[0]; q.one = 1; q.items[0].no = ''; q.key = it.s.split(' ').slice(0, 5).join(' ') + '…'; return q; }); /* 12/5 한 문장씩 카드 */
    if (step.type === 'note') return gen0(step);
    if (step.type === 'fixs') return gen0(step); /* 11/28 문장 고쳐 쓰기: 25문장이 한 카드(라운드 진행) */
    var idx = step.items.map(function (_, i) { return i; });
    if (step.type !== 'order' && step.type !== 'gate') idx = shuffle(idx);
    return idx.map(function (i) {
      var q = gen0({ type: step.type, items: [step.items[i]] })[0];
      if (step.type === 'order') { q.key = '세트 ' + (i + 1); if (step.tries) { q.tries3 = 1; q.att = 0; q.round = 1; q.phase = 'play'; } } /* 11/19 3번 도전 → 오답 학습 → 처음부터 */
      return lab(q, step.items[i]);
    });
  }
  function gen0(step) {
    var t = step.type, it = step.items;
    if (t === 'vocab') {
      return shuffle(it).slice(0, step.quizN || it.length).map(function (w, i) {
        var ko2en = i % 3 === 2, others = shuffle(it.filter(function (x) { return x !== w; })).slice(0, 3);
        var ans = ko2en ? w[0] : w[1];
        return { t: 'choice', prompt: E(ko2en ? w[1] : w[0]), big: true, en: !ko2en, sub: ko2en ? '알맞은 영어 표현을 고르세요.' : '알맞은 뜻을 고르세요.',
          opts: shuffle([ans].concat(others.map(function (x) { return ko2en ? x[0] : x[1]; }))).map(E), ans: E(ans), key: w[0],
          ex: '정답 ▶ ' + w[0] + ' = ' + w[1] + (others.length ? '\n다른 보기 ▶ ' + others.map(function (x) { return x[0] + ' = ' + x[1]; }).join(' / ') : '') };
      });
    }
    if (t === 'pick') return shuffle(it).map(function (q) {
      var m = /\{([^}]*)\}/.exec(q.s), opts = m[1].split('|');
      return { t: 'pick', pre: q.s.slice(0, m.index), post: q.s.slice(m.index + m[0].length), opts: shuffle(opts), ans: opts[0], ex: q.ex, key: opts[0] };
    });
    if (t === 'gate') return it.map(function (ch, ci) { /* 11/16 한 판(어법 선택 덩어리): 괄호를 모두 맞혀야 100점, 아니면 0점 · 3번 도전 → 못 하면 틀린 문장만 해설과 연습 → 다시 3번 */
      return { t: 'gate', title: ch.title || ('덩이 ' + (ci + 1)), key: (step.title || '한 판') + ' · ' + (ch.title || ci + 1), round: 1, tries: 0, miss: [], phase: 'play',
        parts: ch.parts.map(function (p) { var segs = [], re = /\{([^}]*)\}/g, last = 0, m;
          while ((m = re.exec(p.s))) { segs.push({ x: p.s.slice(last, m.index) }); var o = m[1].split('|'); segs.push({ ans: o[0], opts: shuffle(o.slice()) }); last = m.index + m[0].length; }
          segs.push({ x: p.s.slice(last) }); return { segs: segs, ko: p.ko || '', ex: p.ex || '', ctx: !!p.ctx }; }) }; /* 11/26 ctx: 앞뒤 문맥 문장(괄호 없음, 흐리게) */
    });
    if (t === 'tf') return shuffle(it).map(function (q) { return { t: 'tf', s: q[0], ans: q[1], ex: q[2], key: q[0].split(' ').slice(0, 4).join(' ') + '…' }; });
    if (t === 'verb') return shuffle(it).map(function (q) { return { t: 'verb', s: q.s, v: q.v, a: q.a, ex: q.ex, ph: step.ph, key: q.v + '→' + q.a[0] }; });
    if (t === 'error') return shuffle(it).map(function (q) {
      var parts = [], re = /\[\[(.+?)\]\]/g, last = 0, m, k = 0;
      while ((m = re.exec(q.s))) { parts.push({ x: q.s.slice(last, m.index) }); parts.push({ x: m[1], mk: k++ }); last = re.lastIndex; }
      parts.push({ x: q.s.slice(last) });
      return { t: 'error', parts: parts, w: q.w, fix: q.fix, ex: q.ex, key: q.fix };
    });
    if (t === 'fixs') return [{ t: 'fixs', key: step.title || '문장 고쳐 쓰기', n: it.length, round: 1, todo: it.map(function (_, i) { return i; }), last: {}, okk: {}, firstOk: null, phase: 'play', msg: '',
      items: it.map(function (q, i) { return { no: q.no || (i + 1), s: q.s, a: q.a || null, ex: q.ex || '' }; }) }]; /* 11/28 문장 고쳐 쓰기(오류 찾기 학습지): 1차 전체 → 틀린 문장만 3번 더 → 정답·해설. 점수는 1차 */
    if (t === 'hunt') return it.map(function (q) { /* 11/3 틀린 곳 N개 찾아 고치기: s 안의 [[틀린 말|바른 말]] */
      var toks = [], errs = [], re = /\[\[([^|\]]*)\|([^\]]*)\]\]/g, last = 0, m;
      var words = function (x) { x.split(/\s+/).filter(Boolean).forEach(function (w) { toks.push({ x: w }); }); };
      while ((m = re.exec(q.s))) { words(q.s.slice(last, m.index)); errs.push({ no: m[1], ok: m[2], why: (q.why || [])[errs.length] || '' }); toks.push({ x: m[1], e: errs.length - 1 }); last = re.lastIndex; }
      words(q.s.slice(last));
      return { t: 'hunt', s: q.s, toks: toks, errs: errs, need: errs.length, n: errs.length * 2, label: q.label || '', ex: q.ex || '', key: (q.label || '') + ' 틀린 곳 ' + errs.length + '개' };
    });
    if (t === 'note') return it.map(function (x, i) { return { t: 'note', note: x, key: (x.title || '해설') + (it.length > 1 ? ' ' + (i + 1) : '') }; }); /* 12/17 해설 화면(형광·화살표 말풍선·결정적 문장) */
    if (t === 'order') return it.map(function (q, i) { return { t: 'order', lines: q.lines, pool: shuffleDiff(q.lines.map(function (_, j) { return j; })), key: q.ko ? '흐름 순서' : '세트 ' + (i + 1), ko: !!q.ko, kosum: !!q.ko }; });
    if (t === 'scramble') return shuffle(it).map(function (q) {
      var en = q.en.trim(), p = /[.!?]$/.test(en) ? en.slice(-1) : '', body = p ? en.slice(0, -1) : en, toks = body.split(/\s+/);
      if (q.chunks) { /* 11/3 본문 완전정복: 문장 전체를 의미 덩어리로 배열 (영작에 가까운 연습) */
        var ch = q.chunks.slice(), m3 = /^(.*?)([.!?]["”]?)$/.exec(ch[ch.length - 1]), pu = '';
        if (m3 && m3[1]) { ch[ch.length - 1] = m3[1]; pu = m3[2]; }
        return { t: 'scramble', ko: q.ko, toks: ch, pool: shuffleDiff(ch.map(function (_, j) { return j; })), punct: pu, ans: en, key: cut(q.ko, 14), ex: q.ex || '', chunk: true };
      }
      if (HS && toks.length >= 5) { /* 고등: 6~8단어 덩어리 배열 (11/1 선생님: 3~4단어는 너무 쉬움 → 핵심어휘·숙어가 든 6~8단어) */
        var W = en.split(/\s+/), g = q.gap;
        g = scrSpan(W, g); /* g(어법 포인트 3~4단어)가 있으면 그것을 중심에 두고 넓힌다 */
        var part = W.slice(g[0], g[1] + 1), post = W.slice(g[1] + 1).join(' '), m2 = /^(.*?)([.!?]["”]?)$/.exec(part[part.length - 1]);
        if (g[1] === W.length - 1 && m2 && m2[1]) { part[part.length - 1] = m2[1]; post = m2[2]; } /* 문장 끝 부호는 빈칸 밖에 */
        var toks2 = part.slice(), tex = '', low = function (x) { return String(x).toLowerCase().replace(/[^a-z']/g, ''); };
        if (q.trap && q.trap.no && !/\s/.test(q.trap.no) && /^[A-Za-z'-]+$/.test(q.trap.no) && part.some(function (x) { return low(x) === low(q.trap.ok.split(/\s+/)[0]); }) && !part.some(function (x) { return low(x) === low(q.trap.no); })) {
          toks2.push(q.trap.no); tex = '\n함정 카드 ▶ ' + q.trap.no + ' (어법상 틀린 형태, 바른 것은 ' + q.trap.ok + ')';
        }
        return { t: 'scramble', gap: true, ko: q.ko, pre: W.slice(0, g[0]).join(' '), post: post, toks: toks2, need: part.length, pool: shuffleDiff(toks2.map(function (_, j) { return j; })), punct: '', ans: part.join(' '), full: en, key: cut(q.ko, 14), ex: (q.ex || '') + tex };
      }
      return { t: 'scramble', ko: q.ko, toks: toks, pool: shuffleDiff(toks.map(function (_, j) { return j; })), punct: p, ans: en, key: cut(q.ko, 14), ex: q.ex || '' };
    });
    if (t === 'insert') return shuffle(it).map(function (q) {
      var rest = q.lines.filter(function (_, j) { return j !== q.given; });
      return { t: 'insert', given: q.lines[q.given], rest: rest, ans: q.given - 1, ex: q.ex, key: cut(q.lines[q.given], 22) };
    });
    if (t === 'odd') return shuffle(it).map(function (q) { return { t: 'odd', lines: q.lines, ans: q.odd, ex: q.ex, key: cut(q.lines[q.odd], 22) }; });
    if (t === 'blank') return shuffle(it).map(function (q) {
      return { t: 'choice', prompt: '<span class="en">' + E(q.s).replace('____', '<span class="blank" id="blank">&nbsp;</span>') + '</span>', fill: E(q.opts[0]),
        opts: shuffle(q.opts).map(E), ans: E(q.opts[0]), ex: q.ex, key: q.opts[0], optEn: true };
    });
    if (t === 'multi') return shuffle(it).map(function (q) { /* 알맞은 것 모두 고르기: 정답 1개~전부, 고른 것이 정답과 똑같아야 정답 */
      return { t: 'multi', prompt: q.q, opts: shuffle(q.opts), ans: q.ans.slice(), ex: q.ex, key: strip(q.ans.slice().sort().join(' / ')), sub: q.sub || '뜻이 같은(비슷한) 말을 <b>모두</b> 고르세요 · 정답은 1개 ~ 전부' }; });
    if (t === 'mc') return shuffle(it).map(function (q) { var ai = q.keep ? q.a : 0; return { t: 'choice', prompt: q.q, opts: q.keep ? q.opts.slice() : q.sort ? q.opts.slice().sort() : shuffle(q.opts), /* sort: 개수·기호 묶음은 차례대로 · keep: 시험지 ①~⑤ 순서 그대로(정답 번호 a) */ ans: q.opts[ai], ex: q.ex, key: strip(q.opts[ai]), num: !!q.keep, retry: !!q.retry }; });
    return [];
  }

  /* ---------- 진행 계산 ---------- */
  function dayProgress(d) {
    var st = DS(d.id), done = d.steps.filter(function (_, i) { return st.scores[i]; }).length, c = 0, t = 0;
    Object.keys(st.scores).forEach(function (k) { c += st.scores[k][0]; t += st.scores[k][1]; });
    var next = d.steps.findIndex(function (_, i) { return !st.scores[i]; });
    return { done: done, next: next, c: c, t: t, finished: done === d.steps.length };
  }
  function bridge(d, nowIdx) {
    var st = DS(d.id);
    return '<div class="bridge" style="--n:' + d.steps.length + '" aria-hidden="true">' + d.steps.map(function (_, i) {
      return '<i class="' + (st.scores[i] ? 'done' : i === nowIdx ? 'now' : '') + '"></i>';
    }).join('') + '</div>';
  }
  function daySwitch(id) {
    return '<div class="seg' + (P.pick ? ' pk' : '') + '" role="tablist" aria-label="' + (P.pick ? '번호' : 'DAY') + ' 고르기">' + P.days.map(function (d, i) {
      return '<button role="tab" aria-selected="' + (i === SEL) + '" class="' + (i === SEL ? 'on' : '') + '" data-sel="' + i + '">' + (inProgress(d) ? '<span class="seglock">' + LOCK + '</span>' : '') + E(d.name) + (P.pick ? '' : ' <small>' + E(d.range) + '</small>') + '</button>';
    }).join('') + '</div>';
  }
  /* 컨닝 방지: DAY 를 시작한 뒤 오답 학습까지 다 끝낼 때까지 그 DAY 의 본문·유형별 연습·다시 풀기를 잠근다 */
  var LOCK = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><rect x="3" y="7" width="10" height="7.5" rx="1.5" fill="currentColor"/><path d="M5.2 7V5a2.8 2.8 0 0 1 5.6 0v2" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>';
  function inProgress(d) { return false; } /* 학습 중 잠금 꺼짐 (선생님 요청) */
  function lockHTML(d, what) {
    var di = P.days.indexOf(d);
    return '<section class="card lockcard"><div class="lockicon">' + LOCK + '</div><h2>' + E(d.name) + ' ' + what + '은 잠시 잠겨 있어요</h2>' +
      '<p class="sub">문제를 푸는 중에는 ' + what + '을 볼 수 없어요. ' + E(d.name) + '를 오답 학습까지 끝내면 다시 열려요.</p>' +
      '<button class="btn" data-golock="' + di + '">' + (needReview(d) ? '오답 학습 하러 가기' : '이어서 풀기') + '</button></section>';
  }

  /* ---------- 홈 (탭) ---------- */
  /* 12/1 DAY 학생별 리셋: P.dayReset = [[DAY id, 리셋 시각(ms), [학생 이름…] 또는 null(전원)], …]
     → 그 시각 전에 시작한 기록이 있는 학생(이 기기)은 지금 기록을 'N회차'로 남기고 그 DAY를 처음부터 다시. 리셋 뒤에 다시 푼 기록은 그대로 둔다 */
  function dayResetCheck() {
    if (!S.name || !P.dayReset) return;
    var me = String(S.name).replace(/\s+/g, '');
    P.dayReset.forEach(function (r) {
      var d = P.days.filter(function (x) { return x.id === r[0]; })[0], at = +r[1];
      if (!d || !at) return;
      if (r[2] && !r[2].some(function (n) { n = String(n).replace(/\s+/g, ''); return n === me || (n.length === 2 && me.length === 3 && me.slice(1) === n); })) return; /* 이름만(서하) 적어도 성+이름(김서하)과 맞춤 */
      var st = S.days[d.id]; if (!st || (st.resetAt || 0) >= at) return;
      var t0 = st.started || st.finished || 0;
      if (t0 && t0 < at) { newAttempt(d); S.days[d.id].resetAt = at; save(); }
      else { st.resetAt = at; save(); }
    });
  }
  function home(tab) {
    try { dayResetCheck(); } catch (e) {}
    if (tab) TAB = tab;
    RS = null; top();
    var h = '<header class="htop' + (TAB === 'today' && S.name && !P.pick ? '' : ' flat') + '">' + (FROM_HUB ? '<a class="hublink" href="../' + FROM_HUB + '/">← 전체 목록</a>' : '') +
      '<div class="htop-bar"><span>' + E(P.school) + ' · ' + E(P.unit) + '</span>' +
      (S.name ? '<button class="htop-who" id="rename" title="학생 바꾸기"><span class="av">' + E(S.name.charAt(0)) + '</span>' + E(S.name) + '<small>바꾸기</small></button>' : '') + '</div>' +
      '<h1 class="en">' + E(P.title) + '</h1><p>' + E(P.exam) + ' 대비 · ' + P.days.length + (P.pick && !/^DAY/.test(P.days[0].name) ? '문항' : ' DAY') + '</p></header><div class="hbody' + (TAB === 'today' && S.name && !P.pick ? '' : ' flat') + '">';
    /* 카톡 안: 이 화면에 아직 기록이 없을 때만, 닫을 수 있는 작은 안내. 이미 카톡에서 풀던 학생은 그대로 이어서 하게 둔다 */
    if (IN_APP && !S.kakaoOk && !Object.keys(S.days).some(function (k) { return S.days[k] && S.days[k].started; })) h += '<div class="card" id="kakaonote" style="margin:0 0 16px"><b>처음이라면 크롬·사파리로 여는 걸 추천해요.</b> 이미 카톡에서 풀던 학생은 그대로 카톡에서 이어서 하면 돼요. ' +
      (hereURL() ? '<a class="btn ghost" style="margin:10px 0 6px;width:100%" target="_blank" rel="noopener" href="kakaotalk://web/openExternal?url=' + encodeURIComponent(hereURL()) + '">크롬·사파리로 열기</a>' : '') +
      '<span class="note" style="display:block">버튼이 안 되면 화면 오른쪽 아래(또는 위) <b>⋮ / ⋯ → 다른 브라우저로 열기</b>를 눌러 주세요. 늘 같은 곳(카톡 또는 브라우저)으로 들어와야 기록이 이어져요.</span><button class="link" id="kakaook" style="margin-top:6px">카톡에서 계속할게요 (닫기)</button></div>';
    if (!STORE_OK) h += '<p class="card" style="margin:0 0 16px;border-color:var(--bad);background:var(--bad-soft)"><b>이 화면에서는 기록이 저장되지 않아요.</b> 나갔다 들어오면 처음부터 시작해요. 선생님께 받은 링크를 크롬이나 사파리로 열어 주세요.</p>';
    if (!S.name) {
      var rs = roster();
      h += '<form class="card who" id="nameform" style="margin-bottom:16px"><label for="nm" style="flex-basis:100%;font-weight:600">' + (rs.length ? '누가 공부하나요? 내 이름을 눌러 주세요' : '이름을 먼저 적어 주세요') + '</label>' +
        (rs.length ? '<div class="whochips">' + rs.map(function (n) { return '<span class="whochip"><button type="button" class="btn ghost" data-who="' + E(n) + '">' + E(n) + '</button><button type="button" class="x" data-unwho="' + E(n) + '" aria-label="' + E(n) + ' 목록에서 빼기" title="목록에서 빼기(기록은 남아요)">×</button></span>'; }).join('') + '</div>' +
          '<span class="note" style="flex-basis:100%">내 이름이 없으면 아래에 새로 적어요. 같은 이름을 적으면 내 기록이 그대로 이어져요.</span>' : '') +
        '<span class="note" style="flex-basis:100%">선생님이 알아볼 수 있게 <b>한글 이름 전체</b>(예: 김민준)를 정확히 적어 주세요.</span><span class="note" id="nmbad" style="flex-basis:100%;color:var(--bad);font-weight:700" hidden>이름은 띄어쓰기 없이 한글로 적어 주세요. 예: 김민준</span>' +
        '<input id="nm" autocomplete="name" placeholder="예: 김민준" maxlength="12">' + (GATE ? '<input id="pc" inputmode="numeric" autocomplete="off" placeholder="숫자 4자리" maxlength="4" style="max-width:9em"><span class="note" style="flex-basis:100%;order:9">처음이면 <b>내가 정한 숫자 4자리</b>가 학생 코드가 돼요. 다른 기기에서 들어올 때 필요하니 꼭 기억하세요!</span>' : '') + '<button class="btn" type="submit">' + (rs.length ? '새 이름으로 시작' : '저장') + '</button></form>';
    }
    if (!S.name && GATE && SHEET) { app.innerHTML = h + '</div>'; bindHome(); var n0 = $('#nm'); if (n0) n0.focus(); return; } /* 명단이 켜져 있으면 이름·코드를 넣기 전엔 학습 화면을 보여 주지 않음 */
    if (needPass()) {
      var mp = myPass(S.name), deny = DENY[S.name];
      if (deny === 'blocked') h += '<form class="card who" id="passform" style="margin-bottom:16px"><p style="flex-basis:100%;margin:0;font-weight:600">지금은 ' + E(S.name) + ' 이름으로 학습할 수 없어요.</p><span class="note" style="flex-basis:100%">선생님께 말씀드려 주세요.</span>' +
        '<button class="link" type="button" id="notme" style="flex-basis:100%;text-align:left">다른 이름으로 들어가기</button></form></div>';
      else if (deny === 'unit') h += '<form class="card who" id="passform" style="margin-bottom:16px"><p style="flex-basis:100%;margin:0;font-weight:600">' + E(S.name) + ' 학생에게는 아직 열리지 않은 과제예요.</p>' +
        '<span class="note" style="flex-basis:100%">선생님이 열어 주시면 바로 들어올 수 있어요. 선생님께 말씀드려 주세요.</span>' +
        '<button class="btn ghost" type="button" id="recheck">다시 확인하기</button>' +
        '<button class="link" type="button" id="notme" style="flex-basis:100%;text-align:left">' + E(S.name) + ' 학생이 아니에요 (다른 이름으로)</button></form></div>';
      else if (mp && !deny) h += '<div class="card" id="passform" style="margin-bottom:16px"><p style="margin:0">확인하고 있어요…</p><span class="note">인터넷이 연결되어 있어야 해요.</span></div></div>';
      else h += '<form class="card who" id="passform" style="margin-bottom:16px"><label for="pc" style="flex-basis:100%;font-weight:600"><b>' + E(S.name) + '</b> 학생, <b>학생 코드 4자리</b>를 적어 주세요.</label>' +
        '<span class="note" style="flex-basis:100%">처음이면 지금 정한 숫자 4자리가 내 코드가 돼요. 이 기기에서는 다음부터 묻지 않아요.</span><span class="note" id="pcbad" style="flex-basis:100%;color:var(--bad);font-weight:700" hidden></span>' +
        '<input id="pc" inputmode="numeric" autocomplete="off" placeholder="숫자 4자리" maxlength="4"><button class="btn" type="submit">확인</button>' +
        '<button class="link" type="button" id="notme" style="flex-basis:100%;text-align:left">' + E(S.name) + ' 학생이 아니에요 (다른 이름으로)</button></form></div>';
      app.innerHTML = h; bindHome(); var pi = $('#pc'); if (pi) pi.focus();
      if (mp && !deny) gateSync();
      return;
    }
    var TABS = [['today', '오늘의 학습', '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>'], ['text', '본문', '<path d="M5 3h10l4 4v14H5z"/><path d="M9 12h6M9 16h4"/>'],
      ['types', '유형별 연습', '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>']];
    if (TESTS.some(function (t) { return !isBoss(t) && !isBimi(t) && !isExam(t); })) TABS.push(['test', TL, '<path d="M6 3h9l4 4v14H6z"/><path d="M9 13l2 2 4-4"/>']);
    if (TESTS.some(isBoss)) TABS.push(['boss', '끝판왕', '<path d="M12 3c1 3 4 4.5 4 8.5a4 4 0 0 1-8 0c0-2 1-3 1-3 .5 1.5 1.5 2 2 2 0-3-1-5 1-7.5z"/><path d="M8 21h8"/>']);
    if (TESTS.some(isExam)) TABS.push(['exam', P.examTitle || '실전기출', '<path d="M4 5h16v14H4z"/><path d="M8 9h8M8 13h8M8 17h5"/>']);
    if (TESTS.some(isBimi)) TABS.push(['bimi', '비밀노트 변형문제', '<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/><path d="M12 14v3"/>']);
    h += '<div class="stack">';
    if (TAB === 'test' && TESTS.length) h += testsHTML();
    if (TAB === 'boss' && TESTS.length) h += bossHTML();
    if (TAB === 'bimi' && TESTS.length) h += bimiHTML();
    if (TAB === 'exam' && TESTS.length) h += examHTML();
    if (TAB === 'today') h += todayHTML();
    if (TAB === 'text') h += '<h3 class="sech">본문</h3>' + daySwitch() + (inProgress(P.days[SEL]) ? lockHTML(P.days[SEL], '본문') : P.passLock && !DS(P.days[SEL].id).scores[0] ? '<section class="card"><b>먼저 실전 1문제를 풀어 보세요.</b><p class="note" style="margin:6px 0 0">문제를 풀고 나면 문장별 해석과 노트 정리용 핵심 문장이 여기에 열려요.</p></section>' : passageHTML(P.days[SEL]));
    if (TAB === 'types') h += '<h3 class="sech">유형별 연습</h3>' + daySwitch() + (inProgress(P.days[SEL]) ? lockHTML(P.days[SEL], '유형별 연습') : typesHTML(P.days[SEL]));
    h += '</div></div><nav class="bnav tabs' + (TABS.length > 6 ? ' seven' : TABS.length > 5 ? ' six' : TABS.length > 4 ? ' five' : TABS.length > 3 ? ' four' : '') + '" role="tablist">' + TABS.map(function (t) {
      return '<button role="tab" aria-selected="' + (TAB === t[0]) + '" class="' + (TAB === t[0] ? 'on' : '') + '" data-tab="' + t[0] + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true">' + t[2] + '</svg>' + t[1] + '</button>';
    }).join('') + '</nav>';
    app.innerHTML = h;
    bindHome();
  }

  /* ---------- Wrap-up 시험 ----------
     아래 탭 'Wrap-up'에서 고른다.
     종이 시험지와 같은 문항을 앱에서 풀고 제출 → 처음 제출한 점수가 선생님 시트(현황 'Wrap-up …' 줄)로 가고,
     틀린 문제는 오답 노트('Wrap-up …' 묶음)에 쌓인다. 다시 풀기는 연습이라 처음 점수는 바뀌지 않는다.
     서술형(kind: 'write'): 칸마다 자동 채점, 정해 둔 답과 다르면 '확인 필요'(review) → 선생님이 시트에서 답을 보고 확인. */
  var TV = null;
  /* 11/18 시험 리셋: P.testReset = [[시험 id, 리셋 시각(ms)], …] → 그 시각 전에 제출·입력한 답(이 기기)과 다른 기기 제출 표시를 지우고 처음부터 다시 '첫 제출'
     (중3 지학사: 다른 시험지 답을 잘못 입력한 7과 실전 변형 2회 · 너른터 8과 2세트). 리셋 뒤에 낸 답은 그대로 둔다 */
  function resetAt(t) { var r = (P.testReset || []).filter(function (x) { return x[0] === t.id; })[0]; return r ? +r[1] : 0; }
  /* 12/6 2차 응시: P.testRound = [[시험 id, 시각(ms), 회차]] → 그 전 제출(1차)은 지우지 않고 st.rounds에 점수로 남기고, 처음부터 다시 '첫 제출'.
     새 제출은 시트에 '… (2차)' 줄로 따로 가서 선생님이 1차·2차 점수를 둘 다 봄 (진도표도 2차 칸이 따로 생김: progress_map) */
  function roundOf(t) { var r = (P.testRound || []).filter(function (x) { return x[0] === t.id; }); return r.length ? r[r.length - 1] : null; }
  /* 12/6 회차는 학생마다: 이전 회차 기록(st.rounds)이 있으면 그다음 회차, 처음 보는 학생은 그냥 1차(꼬리표 없음) */
  function curRound(t) { var st = S.tests && S.tests[t.id]; return st && st.rounds && st.rounds.length ? st.rounds.length + 1 : 1; }
  function roundTag(t) { var n = curRound(t); return n > 1 ? ' (' + n + '차)' : ''; }
  function TST(t) {
    S.tests = S.tests || {};
    var st = S.tests[t.id], r = resetAt(t), rd = roundOf(t);
    if (st && rd && (st.roundSeen || 0) < +rd[1]) {
      var rs = st.rounds || (st.rounds = []), pn = rs.length + 1;
      if (st.first && st.first.at < +rd[1]) { rs.push({ n: pn, pct: pctOf(recScore(t, st.first), recMax(t, st.first)), at: st.first.at }); st.first = null; st.tries = []; delete st.rt; }
      else if (!st.first && st.remote && (st.remote.at || 0) < +rd[1]) { rs.push({ n: pn, pct: st.remote.pct, at: st.remote.at, remote: true }); }
      if (st.remote && (st.remote.at || 0) < +rd[1]) delete st.remote;
      if (st.draft && (st.draft.started || 0) < +rd[1]) st.draft = null;
      st.roundSeen = +rd[1]; save();
    }
    if (st && r && (st.resetAt || 0) < r) {
      if (st.first && st.first.at < r) { st.first = null; st.tries = []; }
      if (st.draft && (st.draft.started || 0) < r) st.draft = null;
      if (st.remote && (st.remote.at || 0) < r) delete st.remote;
      st.resetAt = r; save();
    }
    return st || (S.tests[t.id] = { draft: null, first: null, tries: [], resetAt: r || undefined, roundSeen: rd ? +rd[1] : undefined });
  }
  function testDay(t) { return TD.filter(function (x) { return x.test === t; })[0]; }
  function isW(it) { return it.kind === 'write'; }
  /* 11/11 '모두 고르기' 문항(정답이 여러 개): it.ans 가 배열 → 답안지에서 여러 개 눌러 고르고, 고른 것이 정답과 똑같아야 맞음 */
  function isM(it) { return Array.isArray(it.ans); }
  function inAns(it, i) { return isM(it) ? it.ans.indexOf(i) >= 0 : i === it.ans; }
  function picked(v, i) { return Array.isArray(v) ? v.indexOf(i) >= 0 : v === i; }
  function sameAns(it, v) { return isM(it) ? Array.isArray(v) && v.slice().sort().join() === it.ans.slice().sort().join() : v === it.ans; }
  function ansTxt(v, it) { var L = function (i) { return it ? oLab(it, i) : CIRC[i]; }; return v == null || (Array.isArray(v) && !v.length) ? '안 씀' : Array.isArray(v) ? v.slice().sort().map(L).join('') : L(v); }
  function isBoss(t) { return t.kind === 'boss'; } /* 11/2 요약문 끝판왕 챌린지: 아래 '끝판왕' 탭에 따로 (주말 도전) */
  /* 12/7 T/F 문항(opts ['T','F'] 등 2지): OMR 칸을 선택지 수만큼, 번호 대신 T/F 글자로 */
  function nOpt(it) { var n = (it.opts || []).length; return n >= 2 && n < 5 ? n : 5; }
  function oLab(it, i) { return nOpt(it) < 5 && /^(T|F|O|X)$/.test(it.opts[i]) ? it.opts[i] : CIRC[i]; }
  function oIdx(it) { var r = []; for (var i = 0; i < nOpt(it); i++) r.push(i); return r; }
  function isExam(t) { return t.kind === 'exam'; } /* 11/25 심학중1 실전기출(다른 학교 기출 25문항 세트): 아래 '실전기출' 탭에 따로 */
  function isBimi(t) { return t.kind === 'bimi'; } /* 11/11 중산고1 비밀노트 변형문제: 아래 '비밀노트 변형문제' 탭에 따로 (종이 시험지 + 답안지) */
  function tlOf(t) { return isBoss(t) ? '끝판왕' : isBimi(t) ? '비밀노트 변형문제' : isExam(t) ? (P.examTitle || '실전기출') : TL; }
  function listTab(t) { return isBoss(t) ? 'boss' : isBimi(t) ? 'bimi' : isExam(t) ? 'exam' : 'test'; }
  function hasW(t) { return t.items.some(isW); }
  function wnorm(s) { return norm(String(s || '').replace(/[“”]/g, '"')).replace(/[.\s]+$/, ''); }
  /* 12/5 서술형 채점 키: 대소문자·문장부호·따옴표·하이픈·화살표·원문자(ⓐ→a)·축약형(don't→do not) 차이는 같은 답으로 봄 → '선생님 확인' 없이 바로 점수에 포함 */
  function wkey(s) {
    s = String(s || '').toLowerCase().replace(/[’‘`´]/g, "'").replace(/[“”]/g, '"')
      .replace(/[ⓐ-ⓩ]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0x24d0 + 97); })
      .replace(/[Ⓐ-Ⓩ]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0x24b6 + 97); })
      .replace(/\bcan't\b/g, 'can not').replace(/\bcannot\b/g, 'can not').replace(/\bwon't\b/g, 'will not').replace(/\bshan't\b/g, 'shall not').replace(/n't\b/g, ' not')
      .replace(/'m\b/g, ' am').replace(/'re\b/g, ' are').replace(/'ve\b/g, ' have').replace(/'ll\b/g, ' will').replace(/'d\b/g, ' would').replace(/\blet's\b/g, 'let us')
      .replace(/\b(it|he|she|that|what|there|who|here|where|how)'s\b/g, '$1 is')
      .replace(/(->|=>|→|⇒|·|…)/g, ' ').replace(/[-–—_\/]/g, ' ').replace(/[.,!?;:"'()\[\]{}<>~]/g, ' ');
    return s.replace(/\s+/g, ' ').trim();
  }
  function wsame(x, v) { var a = wkey(x), b = wkey(v); return !!b && (a === b || a.replace(/ /g, '') === b.replace(/ /g, '')); }
  /* 12/6 bl.words = 조건의 단어 수(예: 두 단어로 쓸 것) → 쓴 단어 수가 다르면 오답 (축약형 I'm = 한 단어) */
  function wcount(v) { return String(v || '').trim().replace(/[.!?,]+$/, '').split(/\s+/).filter(function (x) { return x; }).length; }
  function wmatch(bl, v) { if (bl.words && wcount(v) !== bl.words) return false; return bl.ans.some(function (x) { return wsame(x, v); }) || (bl.chk || []).some(function (x) { return wsame(x, v); }); }
  function testQ(t, k, b) {
    var it = t.items[k];
    if (isW(it)) { var bl = it.blanks[b];
      return { t: 'verb', s: bl.s, v: bl.v, a: bl.ans.concat(bl.ans.map(function (x) { return x + '.'; })), ph: '답 쓰기', ex: '모범 답안 ▶ ' + it.model + '\n' + it.ex,
        key: t.short + ' ' + it.n + (bl.label ? ' ' + bl.label : ''), stepTitle: t.title, guide: '' }; }
    return { t: 'choice', prompt: '<div class="wq">' + (it.ctx ? '<details class="wctx" open><summary>지문</summary>' + it.ctx + '</details>' : '') +
        '<div class="wq-stem">' + it.n + '. ' + it.stem + '</div>' + it.body + '</div>',
      opts: it.opts.slice(), ans: it.opts[isM(it) ? it.ans[0] : it.ans], ex: '정답 ▶ ' + (isM(it) ? ansTxt(it.ans) : CIRC[it.ans] + ' ' + strip(it.opts[it.ans]) + (it.okos ? ' (' + it.okos[it.ans] + ')' : '')) + '\n' + it.ex + ((it.words || []).length ? '\n단어 ▶ ' + it.words.map(function (w) { return w[0] + ' ' + w[1]; }).join(' · ') : ''),
      key: t.short + ' ' + it.n + '번', num: true, fixed: true, optEn: it.en, stepTitle: t.title, guide: '' };
  }
  /* 채점: { score, max, c(선택형 맞은 수), mcN, wrong: [문항 번호(k)], wb: {'k_b': 'ok'|'no'|'chk'} } */
  function grade(t, a) {
    var r = { score: t.bonus || 0, max: t.bonus || 0, c: 0, mcN: 0, wrong: [], wb: {} }; /* 11/20 t.bonus: 종이로 안 푸는 부분(수능 듣기 등) 가산점 — 점수·만점에 같이 더함 */
    t.items.forEach(function (it, k) {
      r.max += it.pts;
      if (!isW(it)) { r.mcN++; if (sameAns(it, a[k])) { r.c++; r.score += it.pts; } else r.wrong.push(k); return; }
      var bad = false, used = {};
      it.blanks.forEach(function (bl, b) { /* 12/5 맞으면 ok, 아니면 no — '확인 필요'(점수 보류) 없음. it.anyOrder: (1)(2) 칸 순서를 바꿔 써도 인정 */
        var v = a[k + '_' + b], st = 'no', hit = -1;
        if (wkey(v)) { if (it.anyOrder) { it.blanks.forEach(function (b2, j) { if (hit < 0 && !used[j] && wmatch(b2, v)) hit = j; }); } else if (wmatch(bl, v)) hit = b; }
        if (hit >= 0) { used[hit] = 1; st = 'ok'; }
        r.wb[k + '_' + b] = st; if (st === 'ok') r.score += it.anyOrder ? it.blanks[hit].pts : bl.pts; else bad = true;
      });
      if (bad) r.wrong.push(k);
    });
    return r;
  }
  function regr(t, rec) { if (rec && rec.a && hasW(t)) { var g = grade(t, rec.a); rec.score = g.score; rec.max = g.max; rec.wb = g.wb; rec.wrong = g.wrong; rec.c = g.c; } return rec; } /* 12/5 예전 제출(서술형 '확인 필요')도 새 채점으로 다시 계산 */
  function recScore(t, rec) { regr(t, rec); return rec.score != null ? rec.score : rec.c * (t.items[0].pts || 5); }
  function recMax(t, rec) { return rec.max != null ? rec.max : t.items.reduce(function (n, it) { return n + it.pts; }, 0); }
  function noteKeys(t, k) { var it = t.items[k]; return isW(it) ? it.blanks.map(function (bl, b) { return bl.note ? b : -1; }).filter(function (b) { return b >= 0; }) : [null]; }
  function testLeft(t) { return []; } /* 11/1: Wrap-up은 종이로 풀고 시험지에 오답을 정리 → 오답 노트에 담지 않는다 */
  function testLeftOld(t) {
    var st = TST(t), d = testDay(t), out = []; if (!st.first) return out;
    st.first.wrong.forEach(function (k) {
      var wb = st.first.wb || {}, left = noteKeys(t, k).some(function (b) {
        if (b != null && wb[k + '_' + b] === 'ok') return false;
        var e = notes()[noteId(testQ(t, k, b), d)]; return !e || !e.ok; });
      if (left) out.push(k);
    });
    return out;
  }
  function noteAddTest(t, k, wb) {
    var d = testDay(t);
    noteKeys(t, k).forEach(function (b) {
      if (b != null && wb && wb[k + '_' + b] === 'ok') return;
      var q = testQ(t, k, b), id = noteId(q, d), e = notes()[id] || (notes()[id] = { id: id, d: d.id, wrong: 0, conf: false, ok: false, first: Date.now() });
      e.q = q; e.at = Date.now(); e.wrong++; e.ok = false; noteSend(e);
    });
  }
  function wText(t, rec) { /* 서술형 답과 채점 결과 (시트 '틀린 문제' 칸) */
    var out = [];
    t.items.forEach(function (it, k) { if (!isW(it)) return;
      it.blanks.forEach(function (bl, b) { var st = (rec.wb || {})[k + '_' + b]; if (st === 'ok') return;
        out.push(it.n.replace('서술형 ', '서') + (bl.label ? bl.label : '') + ' "' + cut(rec.a[k + '_' + b] || '', 60) + '" ' + (st === 'chk' ? '확인 필요' : '✗')); }); });
    return out.join(' / ');
  }
  function reportTest(kind, t, extra) {
    if (!SHEET || !S.name) return;
    try {
      var st = TST(t), f = st.first; if (!f) return;
      var left = testLeft(t), w = hasW(t), num = function (ks) { return ks.map(function (k) { return t.items[k].n; }).join(', '); };
      var mcw = f.wrong.filter(function (k) { return !isW(t.items[k]); }), ww = wText(t, f);
      var row = { t: Date.now(), kind: kind, name: S.name, unitId: P.id, school: P.school, unit: P.unit + ' ' + P.title, day: 'Wrap-up ' + t.short + roundTag(t), range: t.school,
        done: 1, total: 1, c: w ? recScore(t, f) : f.c, tt: w ? recMax(t, f) : t.items.length, pct: pctOf(recScore(t, f), recMax(t, f)), attempt: 1 + (st.tries || []).length, finished: true,
        review: !f.wrong.length ? '틀린 문제 없음' : '시험지에 정리', wrongN: 0,
        started: f.started || 0, ended: f.at, mins: f.started ? Math.max(1, Math.round((f.at - f.started) / 60000)) : '', code: '',
        wrong: (mcw.length ? '틀린 번호 ' + num(mcw) : '') + (ww ? (mcw.length ? ' · ' : '') + '서술형 ' + ww : '') + '',
        weak: '', dev: devId(), step: t.title + roundTag(t), stepScore: '' };
      if (extra) Object.keys(extra).forEach(function (k) { row[k] = extra[k]; });
      var q = outbox(); q.push(row); lsSet(OUTK, JSON.stringify(q.slice(-300)));
    } catch (e) {}
    flush();
  }
  function testState(t) { var st = TST(t); return st.first ? (testLeft(t).length ? 'rev' : 'done') : st.draft ? 'now' : 'wait'; }
  function testTag(t) { var st = TST(t), f = st.first, pre = curRound(t) > 1 ? curRound(t) + '차 ' : ''; return f ? pre + pctOf(recScore(t, f), recMax(t, f)) + '점' + (testLeft(t).length ? ' · 오답' : '') : st.draft ? pre + '푸는 중' : pre; }
  function testCardHTML(ti) {
    var t = TESTS[ti], st = TST(t), f = st.first, dr = st.draft, left = testLeft(t), n = t.items.length, w = hasW(t);
    var status = f ? '<b>' + pctOf(recScore(t, f), recMax(t, f)) + '점</b>' + (w ? '' : ' (' + f.c + '/' + n + ')') + ' · ' + fmtTime(f.at) + ' 제출' +
        (f.wrong.length ? ' · 틀린 문제 <b>' + f.wrong.length + '개</b> → 시험지에 정리' : ' · 만점!') +
        (f.wb && Object.keys(f.wb).some(function (k) { return f.wb[k] === 'chk'; }) ? '<br><small>서술형 일부는 선생님이 확인해요 (점수에 아직 안 들어감)</small>' : '')
      : !dr && st.remote ? '<b>다른 기기에서 제출 · ' + st.remote.pct + '점</b>' + (st.remote.c != null ? ' (' + st.remote.c + '/' + st.remote.tt + ')' : '') + (st.remote.at ? ' · ' + fmtTime(st.remote.at) : '') + '<br><small>결과 · 해설은 제출한 기기에서 볼 수 있어요</small>'
      : dr ? '<b>푸는 중</b> · ' + Object.keys(dr.a).filter(function (k) { return dr.a[k] !== '' && dr.a[k] != null && !(Array.isArray(dr.a[k]) && !dr.a[k].length); }).length + '칸 답함' : '아직 안 풀었어요';
    if (curRound(t) > 1) status = (st.rounds || []).map(function (x) { return x.n + '차 <b>' + x.pct + '점</b>'; }).concat([]).join(' · ') + ((st.rounds || []).length ? '<br>' : '') + '<b>' + curRound(t) + '차</b> · ' + status;
    if (rtOn(t)) status += '<br><b style="color:var(--bad)">틀린 ' + st.rt.wrong.length + '문제 다시 도전 중</b> · 다시 풀어야 정답·해설이 열려요';
    var btns = rtOn(t) ? '<button class="btn plank" data-tres="' + ti + '">틀린 문제 다시 도전하기</button>' : f ? '<button class="btn plank" data-tres="' + ti + '">결과 · 해설 보기</button>' +
        '<button class="btn ghost" data-tgo2="' + ti + '">' + (dr ? '연습 이어서 풀기' : '처음부터 다시 풀기 (연습)') + '</button>'
      : '<button class="btn plank" data-tgo2="' + ti + '">' + (dr ? '이어서 풀기' : '시험 시작하기') + '</button>';
    return '<section class="card day" style="margin-bottom:12px"><div class="eyebrow">' + E(t.school) + ' · ' + n + '문항' + (w ? ' (서술형 포함)' : '') + ' · ' + t.minutes + '분</div>' +
      '<h2 style="margin-top:4px">' + E(t.title) + '</h2>' +
      '<div class="status">' + status + '</div><div class="acts">' + btns + '</div></section>';
  }
  function testsHTML() {
    return '<h3 class="sech">' + TL + (/시험|문제/.test(TL) ? '' : ' 시험') + '</h3><p class="sub" style="margin:0 0 12px">종이 시험지 대신 여기에서 답을 입력해요. <b>처음 제출한 점수</b>가 선생님께 전달돼요. 틀린 문제는 해설을 보고 <b>시험지에 정리</b>해요 (오답 노트에는 담기지 않아요).</p>' +
      TESTS.map(function (t, ti) { return isBoss(t) || isBimi(t) || isExam(t) ? '' : testCardHTML(ti); }).join('');
  }
  function examHTML() {
    return '<h3 class="sech">' + E(P.examTitle || '실전기출') + '</h3><p class="sub" style="margin:0 0 12px">' + (P.examSub || '다른 학교에서 실제로 나온 <b>기출 문제</b>를 한 세트씩 묶었어요. 선생님이 나눠 준 시험지로 풀고, 여기에는 <b>답만</b> 입력해요. 시험지 번호 그대로 입력하면 돼요. <b>처음 제출한 점수</b>가 선생님께 전달돼요.') + '</p>' +
      TESTS.map(function (t, ti) { return isExam(t) ? testCardHTML(ti) : ''; }).join('');
  }
  function bimiHTML() {
    return '<h3 class="sech">비밀노트 변형문제</h3><p class="sub" style="margin:0 0 12px">선생님이 나눠 준 <b>비밀노트 변형문제</b> 시험지로 풀고, 여기에는 <b>답만</b> 입력해요. 시험지 번호 그대로 입력하면 돼요. <b>모두</b>라고 적힌 번호는 정답을 모두 골라요. 서술형은 시험지에 쓴 답을 그대로 옮겨 적어요. <b>처음 제출한 점수</b>가 선생님께 전달돼요.</p>' +
      TESTS.map(function (t, ti) { return isBimi(t) ? testCardHTML(ti) : ''; }).join('');
  }
  function bossHTML() {
    return '<h3 class="sech">요약문 끝판왕 챌린지</h3><p class="sub" style="margin:0 0 12px">한 주의 <b>마지막 날</b>에 도전하는 <b>최상위 난이도</b> 요약문 시험이에요. 지문 하나로 요약문 10개, 어휘를 꼬아 만든 선택지라 단어 뜻을 정확히 따져야 해요. 종이 시험지로 풀고 여기에는 답만 입력해요. <b>처음 제출한 점수</b>가 선생님께 전달돼요.</p>' +
      TESTS.map(function (t, ti) { return isBoss(t) ? testCardHTML(ti) : ''; }).join('');
  }
  function expHTML(it, my, wrong) { /* 정답 이유 · 선택지 해석 · 단어 뜻 · 문장 해석 (시험지에 옮겨 적기) */
    var o = it.okos || [];
    return '<p class="wex"><b>정답 ' + ansTxt(it.ans, it) + '</b> ' + E(it.ex) + '</p>' +
      '<ol class="wopts">' + it.opts.map(function (x, i) { return '<li class="' + (inAns(it, i) ? 'right' : picked(my, i) ? 'wrong' : '') + '"><span>' + CIRC[i] + '</span><span><span' + (it.en ? ' class="en"' : '') + '>' + x + '</span>' + (o[i] && strip(x) !== o[i] ? '<small class="wko">' + E(o[i]) + '</small>' : '') + '</span></li>'; }).join('') + '</ol>' +
      ((it.words || []).length ? '<div class="wwords"><b>단어</b>' + it.words.map(function (w) { return '<span><i class="en">' + E(w[0]) + '</i> ' + E(w[1]) + '</span>'; }).join('') + '</div>' : '') +
      ((it.kos || []).length ? '<details class="wkos"' + (wrong ? ' open' : '') + '><summary>문장 해석 (' + it.kos.length + '문장)</summary>' + it.kos.map(function (p) { return '<p><span class="en">' + E(p[0]) + '</span><small>' + E(p[1]) + '</small></p>'; }).join('') + '</details>' : '');
  }
  function startTest(ti) {
    var t = TESTS[ti], st = TST(t);
    if (rtOn(t)) return retryView(ti);
    if (!st.draft) { st.draft = { a: {}, started: Date.now(), retake: !!st.first }; save(); }
    TV = { ti: ti, armed: false }; examView();
  }
  /* 12/3 t.screen: 문제·지문을 화면에 보여 주는 실전 시험(안곡고2 모의고사 최종점검). 문항 {stem, body(HTML), opts} → 답 버튼 위에 표시 */
  function sqHTML(t, it) {
    if (!t.screen) return '';
    if (isW(it)) return '<div class="sq"><p class="sqstem"><b>' + it.n + '.</b> ' + it.stem + '</p>' + (it.body || '') + '</div>'; /* 12/4 화면 시험의 서술형: 문제·지문만(답은 아래 칸에) */
    return '<div class="sq"><p class="sqstem"><b>' + it.n + '.</b> ' + it.stem + '</p>' + (it.body || '') +
      '<ol class="sqopts">' + it.opts.map(function (x, i) { return '<li><span class="sqn">' + CIRC[i] + '</span><span' + (it.en ? ' class="en"' : '') + '>' + x + '</span></li>'; }).join('') + '</ol></div>';
  }
  function examView() { /* 답안지만: 문제는 종이 시험지로 풀고 여기에는 답만 입력 */
    RS = null; top();
    var t = TESTS[TV.ti], st = TST(t), dr = st.draft, a = dr.a, n = t.items.length;
    var filled = function (k) { var it = t.items[k]; return isW(it) ? it.blanks.every(function (_, b) { return wnorm(a[k + '_' + b]); }) : isM(it) ? (a[k] || []).length > 0 : a[k] != null; };
    var cnt = function () { return t.items.filter(function (_, k) { return filled(k); }).length; };
    var h = '<div class="topbar"><div class="row"><button class="xbtn" id="tquit" aria-label="나가기"><span aria-hidden="true">✕</span></button><span class="crumb"><b>' + E(t.title) + '</b>' +
      (dr.retake ? ' · 연습 (점수 그대로)' : ' · 답안지') + '</span><span class="qpill" id="tcount">' + cnt() + ' / ' + n + '</span></div></div>';
    h += '<div class="stack examwrap"><p class="note" style="margin:0">' + (dr.retake ? '처음 제출한 점수는 그대로 남아요. 연습으로 다시 풀어 보세요.'
      : (t.items.some(isM) ? '<b>모두</b>라고 적힌 번호는 정답을 <b>모두</b> 눌러요 (다시 누르면 취소). ' : '') + (t.screen ? '지문과 문제를 화면에서 읽고 문제 아래 번호를 눌러 답을 골라요. 고른 답은 바로 저장돼요. <b>제출하기</b>를 누르면 점수가 선생님께 전달되고, <b>틀린 번호만</b> 알려 줘요. 틀린 문제를 <b>한 번 더</b> 풀어 본 뒤에 정답과 해설이 열려요.' : t.retry ? '문제는 종이 시험지로 풀고, 여기에는 <b>답만</b> 입력해요. 고른 답은 바로 저장돼요. <b>제출하기</b>를 누르면 점수가 선생님께 전달되고, <b>틀린 번호만</b> 알려 줘요. 틀린 문제를 <b>한 번 더</b> 풀어 본 뒤에 정답과 해설이 열려요.'
        : '문제는 종이 시험지로 풀고, 여기에는 <b>답만</b> 입력해요. 고른 답은 바로 저장돼요. 다 입력하고 <b>제출하기</b>를 누르면 점수가 선생님께 전달되고, 해설이 나와요. 틀린 문제는 해설을 보고 시험지에 정리해요.')) + '</p>';
    h += '<section class="card omrsheet">' + t.items.map(function (it, k) {
      if (isW(it)) return sqHTML(t, it) + '<div class="orow w" id="tq' + k + '"><span class="onum">' + it.n.replace('서술형 ', '서') + '</span><div class="wins">' + (it.dir ? '<div class="wdir">' + it.dir + '</div>' : '') + it.blanks.map(function (bl, b) {
        return '<label class="win">' + (bl.label ? '<b>' + bl.label + '</b>' : '') + '<input class="en" data-tw="' + k + '_' + b + '" value="' + E(a[k + '_' + b] || '') + '" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="' + E(it.n) + (bl.label ? ' ' + bl.label : '') + ' 답 쓰기"></label>'; }).join('') + '</div></div>';
      return sqHTML(t, it) + '<div class="orow' + (isM(it) ? ' multi' : '') + '" id="tq' + k + '"><span class="onum">' + it.n + (isM(it) ? '<small>모두</small>' : '') + '</span><div class="obub' + (nOpt(it) < 5 ? ' tf' : '') + '">' + oIdx(it).map(function (i) {
        return '<button class="bub' + (picked(a[k], i) ? ' sel' : '') + '" data-tq="' + k + ':' + i + '" aria-label="' + it.n + '번 ' + oLab(it, i) + '" aria-pressed="' + picked(a[k], i) + '">' + oLab(it, i) + '</button>'; }).join('') + '</div></div>';
    }).join('') + '</section>' +
      '<p class="note" id="tleft" style="margin:0" hidden></p><button class="btn plank" id="tsubmit" style="width:100%">' + (dr.retake ? '채점하기 (연습)' : '제출하기') + '</button></div>';
    app.innerHTML = h;
    var upd = function () { $('#tcount').textContent = cnt() + ' / ' + n; $('#tleft').hidden = true; TV.armed = false; };
    $('#tquit').onclick = function () { TV = null; home(listTab(t)); };
    app.querySelectorAll('[data-tq]').forEach(function (b) { b.onclick = function () {
      var p = b.dataset.tq.split(':'), k = +p[0], i = +p[1];
      if (isM(t.items[k])) { var v = Array.isArray(dr.a[k]) ? dr.a[k] : [], j = v.indexOf(i); if (j < 0) v.push(i); else v.splice(j, 1); v.sort(); dr.a[k] = v; }
      else dr.a[k] = i;
      save();
      app.querySelectorAll('[data-tq^="' + k + ':"]').forEach(function (x) { var on = picked(dr.a[k], +x.dataset.tq.split(':')[1]); x.classList.toggle('sel', on); x.setAttribute('aria-pressed', on); });
      upd();
    }; });
    app.querySelectorAll('[data-tw]').forEach(function (inp) { inp.oninput = function () { dr.a[inp.dataset.tw] = inp.value; save(); upd(); }; });
    $('#tsubmit').onclick = function () {
      var miss = t.items.map(function (_, k) { return k; }).filter(function (k) { return !filled(k); }), tl = $('#tleft');
      if (miss.length && !TV.armed) {
        TV.armed = true; tl.hidden = false;
        tl.innerHTML = '<b style="color:var(--bad)">아직 ' + miss.length + '문항(' + miss.map(function (k) { return t.items[k].n + (isW(t.items[k]) ? '' : '번'); }).join(', ') + ')의 답을 안 썼어요.</b> 안 쓴 문제는 틀린 것으로 채점돼요. 그래도 제출하려면 한 번 더 누르세요.';
        $('#tq' + miss[0]).scrollIntoView({ block: 'center', behavior: 'smooth' });
        return;
      }
      submitTest();
    };
  }
  function submitTest() {
    var t = TESTS[TV.ti], st = TST(t), dr = st.draft, g = grade(t, dr.a);
    var rec = { at: Date.now(), started: dr.started, a: dr.a, c: g.c, t: g.mcN, score: g.score, max: g.max, wrong: g.wrong, wb: g.wb }, first = !st.first;
    if (first) st.first = rec; else (st.tries = st.tries || []).push(rec);
    st.draft = null;
    var rk = g.wrong.filter(function (k) { var it = t.items[k]; return !isW(it) || it.blanks.some(function (_, b) { return g.wb[k + '_' + b] === 'no'; }); });
    if (first && t.retry && rk.length) st.rt = { left: t.retry, total: t.retry, a: JSON.parse(JSON.stringify(dr.a)), wst: JSON.parse(JSON.stringify(g.wb)), wrong: rk, fixed: {}, hist: [], done: false };
    save();
    reportTest((isBoss(t) ? '끝판왕' : isBimi(t) ? '비밀노트' : isExam(t) ? '실전기출' : 'Wrap-up') + (first ? ' 제출' : ' 연습'), t, { stepScore: (first ? '' : '연습 ') + g.score + '/' + g.max + '점' });
    var ti = TV.ti; TV = null; testResult(ti, rec);
  }
  /* 11/27 다시 도전 (t.retry = 기회 수, 족보 OMR): 첫 제출 → 점수는 선생님께 그대로 가고, 틀린 '번호'만 알려 줌(정답 ✘) →
     틀린 문제만 다시 골라 채점 → 기회를 다 쓰거나 다 맞히면 정답·해설이 열림. 서술형은 다시 도전 대상 아님 */
  function rtOn(t) { var st = TST(t); return !!(t.retry && st.first && st.rt && !st.rt.done); }
  function retryView(ti) {
    RS = null; top();
    var t = TESTS[ti], st = TST(t), rt = st.rt, f = st.first, na = rt.na || (rt.na = {}), round = rt.total - rt.left + 2, last = rt.left === 1;
    var wst = rt.wst || (rt.wst = {});
    var nm = function (ks) { return ks.map(function (k) { return isW(t.items[k]) ? t.items[k].n : t.items[k].n + '번'; }).join(', '); };
    var badB = function (k) { return t.items[k].blanks.map(function (_, b) { return b; }).filter(function (b) { return wst[k + '_' + b] === 'no'; }); };
    var filled = function (k) { if (isW(t.items[k])) return badB(k).every(function (b) { return wnorm(na[k + '_' + b]); }); var v = na[k]; return Array.isArray(v) ? v.length > 0 : v != null; };
    var cnt = function () { return rt.wrong.filter(filled).length; };
    var prev = rt.hist.length ? rt.hist[rt.hist.length - 1] : null;
    var h = '<div class="topbar"><div class="row"><button class="xbtn" id="tquit" aria-label="나가기"><span aria-hidden="true">✕</span></button><span class="crumb"><b>' + E(t.title) + '</b> · 다시 도전 ' + round + '번째</span><span class="qpill" id="tcount">' + cnt() + ' / ' + rt.wrong.length + '</span></div></div>';
    h += '<div class="stack examwrap"><section class="card pop stack" style="gap:8px"><div class="eyebrow">' + E(tlOf(t)) + ' · 처음 점수 ' + pctOf(recScore(t, f), recMax(t, f)) + '점 (' + f.c + '/' + f.t + ') · 선생님께 전달됐어요</div>' +
      (prev && prev.fixed.length ? '<p class="note" style="margin:0"><b style="color:var(--ok)">✔ ' + prev.fixed.length + '문제를 다시 맞혔어요!</b> (' + nm(prev.fixed) + ')</p>' : prev ? '<p class="note" style="margin:0">이번에 다시 맞힌 문제는 없어요. 시험지를 한 번 더 꼼꼼히 읽어 봐요.</p>' : '') +
      '<p style="margin:0"><b style="color:var(--bad)">틀린 문제 ' + rt.wrong.length + '개</b> · ' + nm(rt.wrong) + '</p>' +
      '<p class="note" style="margin:0">정답은 아직 안 알려 줘요. ' + (t.screen ? '아래 문제들을 <b>다시 읽고</b> 답을 골라요. ' : '시험지에서 이 문제들을 <b>다시 풀고</b> 답을 골라요. ') + (last ? '<b>이번이 마지막 기회</b>예요. 채점하면 정답과 해설이 열려요.' : '기회가 ' + rt.left + '번 남았어요.') + ' 줄 그은 번호는 앞에서 골랐다가 틀린 답이에요.' + (rt.wrong.some(function (k) { return isW(t.items[k]); }) ? ' 서술형은 틀린 빈칸만 다시 써요.' : '') + '</p></section>';
    h += '<section class="card omrsheet">' + rt.wrong.map(function (k) {
      var it = t.items[k], old = rt.a[k];
      if (isW(it)) return sqHTML(t, it) + '<div class="orow w" id="tq' + k + '"><span class="onum">' + it.n.replace('서술형 ', '서') + '</span><div class="wins">' + (it.dir ? '<div class="wdir">' + it.dir + '</div>' : '') + badB(k).map(function (b) { var bl = it.blanks[b];
        return '<label class="win">' + (bl.label ? '<b>' + bl.label + '</b>' : '') + '<input class="en" data-rw="' + k + '_' + b + '" value="' + E(na[k + '_' + b] || '') + '" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="다시 쓰기"></label>' +
          '<small class="note" style="display:block;text-decoration:line-through">앞에서 쓴 답: ' + E(rt.a[k + '_' + b] || '(빈칸)') + '</small>'; }).join('') + '</div></div>';
      return sqHTML(t, it) + '<div class="orow' + (isM(it) ? ' multi' : '') + '" id="tq' + k + '"><span class="onum">' + it.n + (isM(it) ? '<small>모두</small>' : '') + '</span><div class="obub' + (nOpt(it) < 5 ? ' tf' : '') + '">' + oIdx(it).map(function (i) {
        var was = !isM(it) && picked(old, i);
        return '<button class="bub' + (picked(na[k], i) ? ' sel' : '') + (was ? ' was' : '') + '" data-rq="' + k + ':' + i + '" aria-label="' + it.n + '번 ' + oLab(it, i) + (was ? ' (앞에서 틀린 답)' : '') + '" aria-pressed="' + picked(na[k], i) + '">' + oLab(it, i) + '</button>'; }).join('') + '</div></div>';
    }).join('') + '</section><p class="note" id="tleft" style="margin:0" hidden></p><button class="btn plank" id="rsubmit" style="width:100%">' + (last ? '채점하고 해설 보기' : '다시 채점하기') + '</button></div>';
    app.innerHTML = h;
    var armed = false;
    $('#tquit').onclick = function () { home(listTab(t)); };
    app.querySelectorAll('[data-rq]').forEach(function (b) { b.onclick = function () {
      var p = b.dataset.rq.split(':'), k = +p[0], i = +p[1];
      if (isM(t.items[k])) { var v = Array.isArray(na[k]) ? na[k] : [], j = v.indexOf(i); if (j < 0) v.push(i); else v.splice(j, 1); v.sort(); na[k] = v; } else na[k] = i;
      save(); armed = false; $('#tleft').hidden = true;
      app.querySelectorAll('[data-rq^="' + k + ':"]').forEach(function (x) { var on = picked(na[k], +x.dataset.rq.split(':')[1]); x.classList.toggle('sel', on); x.setAttribute('aria-pressed', on); });
      $('#tcount').textContent = cnt() + ' / ' + rt.wrong.length;
    }; });
    app.querySelectorAll('[data-rw]').forEach(function (inp) { inp.oninput = function () { na[inp.dataset.rw] = inp.value; save(); armed = false; $('#tleft').hidden = true; $('#tcount').textContent = cnt() + ' / ' + rt.wrong.length; }; });
    $('#rsubmit').onclick = function () {
      var miss = rt.wrong.filter(function (k) { return !filled(k); }), tl = $('#tleft');
      if (miss.length && !armed) { armed = true; tl.hidden = false;
        tl.innerHTML = '<b style="color:var(--bad)">아직 ' + nm(miss) + '을(를) 안 했어요.</b> 그래도 채점하려면 한 번 더 누르세요.'; return; }
      var fixed = [], still = [];
      rt.wrong.forEach(function (k) { var it = t.items[k];
        if (isW(it)) { badB(k).forEach(function (b) { var key = k + '_' + b, v = wnorm(na[key]); if (v) rt.a[key] = na[key]; if (v && it.blanks[b].ans.some(function (x) { return wnorm(x) === v; })) wst[key] = 'ok'; });
          (badB(k).length ? still : fixed).push(k); return; }
        if (filled(k)) rt.a[k] = na[k]; (filled(k) && sameAns(it, na[k]) ? fixed : still).push(k); });
      fixed.forEach(function (k) { rt.fixed[k] = round; });
      rt.hist.push({ at: Date.now(), round: round, fixed: fixed, wrong: still });
      rt.wrong = still; rt.na = {}; rt.left--; if (!still.length || rt.left <= 0) rt.done = true;
      save();
      reportTest(tlOf(t) + ' 다시 도전', t, { stepScore: round + '번째 도전 ' + fixed.length + '개 더 맞힘' + (still.length ? ' · 남은 오답 ' + nm(still) : ' · 모두 맞힘') });
      if (rt.done) testResult(ti); else retryView(ti);
    };
  }
  function qtype(it) { /* 문항 유형: 발문으로 판별 (결과 카드의 유형별 결과) */
    if (isW(it)) return '서술형';
    var q = String(it.stem || '').replace(/<[^>]+>/g, '');
    var R = [[/요약/, '요약문'], [/영영풀이|낱말|어휘|문맥|뜻의 연결|우리말 뜻|단어의 쓰임|단어의 관계|뜻이 바르지|의미가 서로|설명하는 단어|바꿔 쓴|바꿔 쓸/, '어휘'], [/어법|쓰임|역할|문장의 형식|문법적|에 관한 아래의 설명|동명사|배열|영어로 옮길|원형과 과거형/, '어법·문법'],
      [/원급|비교급|최상급|옮긴 것|바꾼 것|there의 쓰임|가장 어린|가장 무거운/, '어법·문법'],
      [/순서/, '글의 순서'], [/주어진 문장|들어가기에/, '문장 삽입'], [/관계\s*없는|무관/, '무관한 문장'], [/대화의 연결/, '대화'], [/빈칸|들어갈 말/, '빈칸'], [/밑줄 친.*의미|함축/, '함축 의미'],
      [/주제|제목|요지|주장|목적/, '대의 파악'], [/일치|내용|답할 수 없는|언급되지|추론|옳은|설명으로|답한 것|이유로|비유|짝지은|알 수 없는|질문에 대한/, '내용 이해'], [/심경|분위기|감정/, '심경·분위기'], [/가리키는|지칭/, '지칭'], [/도표/, '도표']];
    for (var i = 0; i < R.length; i++) if (R[i][0].test(q)) return R[i][1];
    return '기타';
  }
  function testResult(ti, rec) {
    RS = null; top();
    var t = TESTS[ti], st = TST(t), f = st.first; rec = rec || f;
    if (rtOn(t) && rec === f) return retryView(ti);
    var RT = rec === f && st.rt && st.rt.done ? st.rt : null;
    var left = testLeft(t), practice = rec !== f, w = hasW(t), sc = recScore(t, rec), mx = recMax(t, rec), chk = Object.keys(rec.wb || {}).filter(function (k) { return rec.wb[k] === 'chk'; }).length;
    var h = '<div class="topbar"><div class="row"><button class="link" id="tback">← ' + tlOf(t) + ' 목록</button><span class="crumb">' + E(t.title) + ' · <b>결과</b></span></div></div><div class="stack examwrap">';
    /* 11/11 결과 카드: 원형 그래프(정답률) + 유형별 결과 + 틀린 유형 한 줄 — 캡처해서 학부모님께 보내기 좋게 */
    var score = pctOf(sc, mx), TY = {}, order = [];
    t.items.forEach(function (it, k) { var ty = qtype(it); if (!TY[ty]) { TY[ty] = { n: 0, c: 0, wn: [] }; order.push(ty); } TY[ty].n++;
      if (rec.wrong.indexOf(k) < 0) TY[ty].c++; else TY[ty].wn.push(isW(it) ? it.n : it.n + '번'); });
    var wty = order.filter(function (ty) { return TY[ty].wn.length; });
    h += '<section class="card pop stack tres" style="gap:10px"><div class="eyebrow">' + E(tlOf(t)) + ' · ' + (practice ? '연습 결과 · 처음 점수는 그대로예요' : '제출 완료 · 선생님께 전달돼요') + '</div>' +
      '<div class="tsum"><div class="donut" style="--p:' + score + '" role="img" aria-label="' + score + '점"><span><b>' + score + '</b>점</span></div>' +
      '<div class="tsum-r"><div class="tsum-name">' + E(S.name || '') + '</div><div class="tsum-t">' + E(t.title) + '</div><div class="note" style="margin:0">맞은 문제 <b>' + rec.c + ' / ' + rec.t + '</b>' + (w ? ' (선택형)' : '') + (t.bonus ? '<br><small>' + E(t.bonusNote || ('가산점 ' + t.bonus + '점 포함')) + '</small>' : '') + '<br>' + fmtTime(rec.at) + ' 제출</div></div></div>' +
      '<div class="ttypes">' + order.map(function (ty) { var x = TY[ty]; return '<span class="' + (x.wn.length ? 'no' : 'ok') + '">' + E(ty) + ' <b>' + x.c + '/' + x.n + '</b>' + (x.wn.length ? ' <small>' + E(x.wn.join('·')) + '</small>' : '') + '</span>'; }).join('') + '</div>' +
      (wty.length ? '<p class="twrong"><b>학습이 필요한 약한 유형</b> ' + wty.map(E).join(' · ') + '</p>' : '<p class="twrong ok"><b>모든 유형 통과</b></p>') +
      (chk ? '<p class="note" style="margin:0"><b>서술형 ' + chk + '칸은 선생님이 확인해요.</b> 정해 둔 답과 달라서 아직 점수에 넣지 않았어요.</p>' : '') +
      (practice ? '<p class="note" style="margin:0">처음 제출: ' + pctOf(recScore(t, f), recMax(t, f)) + '점 · ' + fmtTime(f.at) + '</p>' : '') +
      (RT ? '<p class="note" style="margin:0"><b>다시 도전</b> ' + (Object.keys(RT.fixed).length ? '다시 맞힘 ' + Object.keys(RT.fixed).map(function (k) { return isW(t.items[k]) ? t.items[k].n : t.items[k].n + '번'; }).join(', ') : '다시 맞힌 문제 없음') +
        (RT.wrong.length ? ' · <b style="color:var(--bad)">끝까지 틀림 ' + RT.wrong.map(function (k) { return isW(t.items[k]) ? t.items[k].n : t.items[k].n + '번'; }).join(', ') + '</b>' : ' · 결국 모두 맞혔어요!') + '</p>' : '') +
      (rec.wrong.length ? 
        '<p class="wguide"><b>시험지에 적어 오기</b> 틀린 문제마다 아래 해설을 보고 시험지에 ① 정답과 이유 ② 모르는 단어 뜻 ③ 문장 해석을 적어서 선생님께 내요.</p>' : '<p class="note" style="margin:0">모두 맞혔어요!</p>') +
      '</section>';
    h += '<h3 class="sech">문항별 정답과 해설</h3>' + t.items.map(function (it, k) {
      if (isW(it)) {
        var sts = it.blanks.map(function (_, b) { return (rec.wb || {})[k + '_' + b] || 'no'; }), allok = sts.every(function (s) { return s === 'ok'; });
        return '<details class="card wres' + (allok ? ' ok' : ' no') + '"' + (allok ? '' : ' open') + '><summary><span class="wmark">' + (allok ? '✔' : sts.indexOf('chk') >= 0 && sts.indexOf('no') < 0 ? '?' : '✗') + '</span><b>' + it.n + '</b> <span class="note">' + it.pts + '점</span></summary>' +
          '<div class="wq"><details class="wctx"><summary>문제 보기</summary><div class="wq-stem">' + it.stem + '</div>' + it.body + '</details><ul class="wmine">' + it.blanks.map(function (bl, b) {
            return '<li class="' + sts[b] + '">' + (bl.label ? '<b>' + bl.label + '</b> ' : '') + '<span class="en">' + E(rec.a[k + '_' + b] || '(안 씀)') + '</span> <i>' + ({ ok: '✔ ' + bl.pts + '점', no: '✗', chk: '선생님 확인' }[sts[b]]) + '</i></li>'; }).join('') + '</ul>' +
          '<p class="wex"><b>모범 답안</b> <span class="en">' + E(it.model) + '</span>\n' + E(it.ex) + '</p></div></details>';
      }
      var my = rec.a[k], ok = sameAns(it, my), rf = RT && RT.fixed[k];
      return '<details class="card wres' + (ok ? ' ok' : ' no') + '"' + (ok ? '' : ' open') + '><summary><span class="wmark">' + (ok ? '✔' : '✗') + '</span><b>' + it.n + '번</b> <span class="note">내 답 ' + ansTxt(my, it) + (RT && !ok ? ' → ' + (rf ? '다시 풀어 맞힘 ✔' : '다시 고른 답 ' + ansTxt(RT.a[k], it) + ' ✗') : '') + ' · 정답 ' + ansTxt(it.ans, it) + '</span></summary>' +
        '<div class="wq">' + expHTML(it, my, !ok) + '<details class="wctx"><summary>문제 보기</summary><div class="wq-stem">' + it.stem + '</div>' + (it.ctx ? it.ctx : '') + it.body + '</details></div></details>';
    }).join('') + '</div>';
    app.innerHTML = h;
    $('#tback').onclick = function () { home(listTab(t)); };
    var tn = $('#tnote'); if (tn) tn.onclick = function () { startNote('g:' + noteGroup(testDay(t))); };
  }

  /* ---------- 완료 도장 · 달력 (처음 화면) ---------- */
  var CAL = null, CALSEL = null;
  function ymd(t) { var d = new Date(t); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function events() {
    var ev = [];
    P.days.forEach(function (d) {
      hist(d).forEach(function (h, i) { if (h.finished) ev.push({ d: d, n: i + 1, t: h.finished, pct: h.pct, rev: !!h.review || h.c === h.t }); });
      var st = DS(d.id), g = dayProgress(d);
      if (st.finished) ev.push({ d: d, n: attemptNo(d), t: st.finished, pct: pctOf(g.c, g.t), rev: !needReview(d) });
    });
    return ev.sort(function (a, b) { return a.t - b.t; });
  }
  function stampHTML() {
    var ev = events(), now = new Date();
    if (!CAL) CAL = { y: now.getFullYear(), m: now.getMonth() };
    var h = '<section class="card stampcard"><div class="row" style="justify-content:space-between"><h2>완료 도장</h2><span class="stamp-sum">' +
      (ev.length ? '완료 <b>' + ev.filter(function (e) { return e.rev; }).length + '회</b>' + (ev.some(function (e) { return !e.rev; }) ? ' · 오답 남음 ' + ev.filter(function (e) { return !e.rev; }).length : '') + ' · 마지막 ' + fmtTime(ev[ev.length - 1].t).split(' ')[0] : '아직 찍힌 도장이 없어요') + '</span></div>';
    h += '<div class="stamps">' + P.days.map(function (d) {
      var mine = ev.filter(function (e) { return e.d === d; }), last = mine[mine.length - 1];
      if (!last) return '<div class="stamp empty"><small>' + E(d.name) + '</small><b>?</b><small>' + E(d.range) + '</small></div>';
      var pend = !last.rev;
      return '<div class="stamp' + (pend ? ' pend' : '') + '" title="' + E(mine.map(function (e) { return e.n + '회차 ' + e.pct + '점 ' + fmtTime(e.t); }).join(' / ')) + '">' +
        (mine.length > 1 ? '<i class="times">×' + mine.length + '</i>' : '') +
        '<small>' + E(d.name) + '</small><b>' + (pend ? '오답 남음' : '완료') + '</b><small>' + fmtTime(last.t).split(' ')[0] + ' · ' + last.pct + '점</small></div>';
    }).join('') + '</div>';
    return h + '</section>';
  }

  function lockBtn(d, why) { return '<button class="btn ghost locked" disabled aria-disabled="true"><span><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><rect x="3" y="7" width="10" height="7.5" rx="1.5" fill="currentColor"/><path d="M5.2 7V5a2.8 2.8 0 0 1 5.6 0v2" fill="none" stroke="currentColor" stroke-width="1.8"/></svg> ' + (attemptNo(d) + 1) + '회차 도전</span><small>' + E(why) + '</small></button>'; }
  /* 지금 할 DAY: 오답 학습 남은 DAY → 하던 DAY → 아직 안 끝낸 첫 DAY → 마지막 DAY */
  function focusIdx() {
    var i;
    for (i = 0; i < P.days.length; i++) if (needReview(P.days[i])) return i;
    for (i = 0; i < P.days.length; i++) { var d = P.days[i], g = dayProgress(d); if (!g.finished && (g.done || DS(d.id).run)) return i; }
    for (i = 0; i < P.days.length; i++) if (!SKIP(i) && !dayProgress(P.days[i]).finished && !prevDone(P.days[i])) return i; /* SKIP: 선생님이 건너뛰게 정한 DAY(startAt 앞 또는 skip 목록) */
    for (i = 0; i < P.days.length; i++) if (!dayProgress(P.days[i]).finished) return i;
    return P.days.length - 1;
  }
  var SEL_SET = false;
  function myStats() {
    var mins = 0, solved = 0, right = 0, done = 0;
    var dur = function (a, b) { return a && b && b > a ? Math.min((b - a) / 60000, 120) : 0; };
    P.days.forEach(function (d) {
      var st = DS(d.id), g = dayProgress(d);
      hist(d).forEach(function (x) { mins += dur(x.started, x.finished); solved += x.t || 0; right += x.c || 0; if (x.finished) done++; });
      mins += dur(st.started, st.finished); solved += g.t; right += g.c; if (g.finished && !needReview(d)) done++;
      Object.keys(st.extra || {}).forEach(function (k) { (st.extra[k] || []).forEach(function (x) { solved += x.t; right += x.c; }); });
    });
    return { mins: Math.round(mins), solved: solved, acc: solved ? Math.round(right / solved * 100) : 0, done: done };
  }
  function hm(m) { return m >= 60 ? Math.floor(m / 60) + '<i>시간</i> ' + (m % 60) + '<i>분</i>' : m + '<i>분</i>'; }
  function dayState(d) {
    var g = dayProgress(d), st = DS(d.id);
    if (needReview(d)) return 'rev';
    if (g.finished) return 'done';
    if (g.done || st.run) return 'now';
    return 'wait';
  }
  function pickGridHTML() { /* 모의고사: 번호를 골라서 학습 */
    var done = P.days.filter(function (d) { return dayState(d) === 'done' || prevDone(d); }).length;
    var isDay = /^DAY/.test(P.days[0].name);
    return '<h3 class="sech">' + (isDay ? 'DAY 고르기' : '문항 고르기') + ' <span>완료 ' + done + ' / ' + P.days.length + '</span></h3><p class="note" style="margin:-4px 0 10px">공부할 ' + (isDay ? 'DAY' : '번호') + '를 누르면 아래에 단계가 나와요. 순서는 자유예요.</p><div class="qgrid">' + P.days.map(function (d, di) {
      var s = dayState(d), g = dayProgress(d), prev = s === 'wait' && hist(d).some(function (x) { return x.restored; });
      var tag = s === 'done' ? '완료' + (hist(d).length ? ' ×' + (hist(d).length + 1) : '') : s === 'rev' ? '오답 남음' : s === 'now' ? g.done + '/' + d.steps.length + '단계' : prev ? '이전 완료' : SKIP(di) ? '건너뜀' : '';
      return '<button class="qt ' + s + (prev ? ' prev' : '') + (di === SEL ? ' sel' : '') + '" data-sel="' + di + '">' + (isDay ? '<small class="dk">DAY</small>' : '') + '<b>' + E(d.name.replace(/번$/, '').replace(/^DAY\s*/, '')) + '</b><small>' + E(d.range) + '</small><i>' + tag + '</i></button>';
    }).join('') + '</div>';
  }
  function todayHTML() {
    var h = '', fi = focusIdx(), fd = P.days[fi], fg = dayProgress(fd), fst = DS(fd.id), fstate = dayState(fd);
    if (!SEL_SET) SEL = fi;
    if (P.pick) {
      if (!SEL_SET) { var pi = P.days.findIndex(function (d) { var s = dayState(d); return s === 'now' || s === 'rev'; }); SEL = pi >= 0 ? pi : Math.max(0, P.days.findIndex(function (d, i) { return !SKIP(i) && dayState(d) !== 'done'; })); }
      var nTop = S.name && dailyPending(); if (nTop) { h += noteHTML(); setTimeout(noteSync, 0); } /* 오늘의 오답을 먼저 */
      h += pickGridHTML();
      var ms0 = myStats();
      h += '<div class="stats"><div class="stat"><small>누적 학습</small><b>' + hm(ms0.mins) + '</b></div><div class="stat"><small>푼 문제</small><b>' + ms0.solved + '<i>문제</i></b></div><div class="stat"><small>정답률</small><b>' + ms0.acc + '<i>%</i></b></div></div>';
      if (S.name && !nTop) { h += noteHTML(); setTimeout(noteSync, 0); }
      return h + dayDetailHTML();
    }
    var allDone = P.days.every(function (d) { return dayState(d) === 'done'; });
    var pct = Math.round(fg.done / fd.steps.length * 100);
    /* 오늘 할 학습 */
    var label = allDone ? '모든 DAY 완료' : fstate === 'rev' ? '마지막 단계: 오답 학습' : fstate === 'now' ? '이어서 할 학습' : '오늘 할 학습';
    var sub = allDone ? '수고했어요! 약한 유형을 보충하거나 2회차에 도전해 보세요.'
      : fstate === 'rev' ? '틀린 ' + wrongCount(fd) + '문제를 다시 풀면 결과를 보낼 수 있어요.'
      : fst.run ? '<b>' + E(fd.steps[fst.run.si].title) + '</b> ' + Math.min(fst.run.qi + 1, fst.run.qs.length) + '/' + fst.run.qs.length + '번에서 멈췄어요'
      : fg.done ? '다음 단계: <b>' + E(fd.steps[fg.next].title) + '</b>' : E(fd.story);
    var cta = allDone ? '<button class="btn cta" data-res="' + fi + '">결과 다시 보기</button>'
      : fstate === 'rev' ? '<button class="btn cta" data-rev="' + fi + '">오답 학습 하기 (' + wrongCount(fd) + '개) →</button>'
      : '<button class="btn cta" data-go="' + fi + '">' + (fstate === 'now' ? '이어서 하기' : '시작하기') + ' →</button>';
    var nTop2 = S.name && dailyPending(); if (nTop2) { h += noteHTML(); setTimeout(noteSync, 0); } /* 오늘의 오답을 먼저 */
    h += '<section class="card hero"><div class="hero-in"><div class="ring" style="--p:' + (allDone ? 100 : pct) + '"><div><b>' + (allDone ? '✓' : fg.done) + '</b><small>' + (allDone ? '완료' : '/ ' + fd.steps.length + '단계') + '</small></div></div>' +
      '<div class="hero-t"><div class="k">' + label + '</div><h2>' + E(fd.name) + ' · ' + E(fd.range) + '</h2><p>' + sub + '</p></div></div>' + cta + '</section>';
    /* 나의 학습 기록 */
    var ms = myStats();
    h += '<div class="stats"><div class="stat"><small>누적 학습</small><b>' + hm(ms.mins) + '</b></div><div class="stat"><small>푼 문제</small><b>' + ms.solved + '<i>문제</i></b></div><div class="stat"><small>정답률</small><b>' + ms.acc + '<i>%</i></b></div></div>';
    if (S.name && S.newCode) h += '<section class="card notecard" id="newcode" style="border-color:var(--accent)"><b>' + E(S.name) + ' 학생의 코드는 <span style="font-size:20px;letter-spacing:.1em">' + E(S.newCode) + '</span> 예요</b><span class="note">다른 기기나 학원 아이패드에서 들어올 때 필요해요. 꼭 기억하세요!</span><button class="btn ghost" id="codeok">기억했어요</button></section>';
    if (S.name && !nTop2) { h += noteHTML(); setTimeout(noteSync, 0); }
    /* 학습 진도 */
    h += '<h3 class="sech">학습 진도 <span>완료 ' + P.days.filter(function (d) { return dayState(d) === 'done' || prevDone(d); }).length + ' / ' + P.days.length + '</span></h3><div class="drows">' + P.days.map(function (d, di) {
      var g = dayProgress(d), st = DS(d.id), s = dayState(d), hs = hist(d);
      var line = s === 'done' ? pctOf(g.c, g.t) + '점 · ' + (st.finished ? fmtTime(st.finished).split(' ')[0] + ' 완료' : '완료') + (wrongCount(d) ? ' · 오답 학습 완료' : ' · 틀린 문제 없음')
        : s === 'rev' ? pctOf(g.c, g.t) + '점 · 오답 학습 ' + wrongCount(d) + '개 남음'
        : s === 'now' ? g.done + ' / ' + d.steps.length + '단계 진행 중' : E(d.story);
      var pv = prevDone(d), lh = pv ? hs[hs.length - 1] : null;
      if (pv) line = lh.pct + '점 · ' + (lh.finished ? fmtTime(lh.finished).split(' ')[0] + ' ' : '') + '다른 기기에서 완료';
      var skip = s === 'wait' && !pv && SKIP(di);
      if (skip) line = '선생님이 건너뛰도록 정했어요 · 눌러서 해도 돼요';
      var badge = pv ? '이전 완료' : skip ? '건너뜀' : { done: '완료' + (hs.length ? ' ×' + (hs.length + 1) : ''), rev: '오답 남음', now: '진행 중', wait: '시작 전' }[s];
      return '<button class="drow ' + s + (pv ? ' prev' : '') + (di === SEL ? ' sel' : '') + '" data-sel="' + di + '"><span class="dn"><small>DAY</small>' + E(d.name.replace(/^DAY\s*/, '')) + '</span>' +
        '<span class="dt"><b>' + E(d.range) + '</b><span>' + line + '</span>' + (s === 'now' ? '<span class="mini"><i style="width:' + Math.round(g.done / d.steps.length * 100) + '%"></i></span>' : '') + '</span><span class="badge">' + badge + '</span></button>';
    }).join('') + '</div>';
    h += dayDetailHTML();
    return h;
  }

  function dayDetailHTML() {
    var h = '';
    /* 약한 유형 보충 띠 */
    var wk = []; P.days.forEach(function (d, di) { if (dayState(d) !== 'done') return; weakList(d).forEach(function (w) { if (!w.ok) wk.push({ di: di, d: d, w: w }); }); });
    if (wk.length) h += '<div class="weakstrip"><div><b>약한 유형 보충 ' + wk.length + '개 남았어요</b><span>' + wk.slice(0, 3).map(function (x) { return E(x.d.name) + ' · ' + E(x.w.s.title) + ' ' + x.w.sc[0] + '/' + x.w.sc[1]; }).join(' · ') + '</span></div><button class="btn" data-weak="' + wk[0].di + ':' + wk[0].w.i + '">보충하기</button></div>';
    /* 고른 DAY 단계 */
    var d = P.days[SEL], di = SEL, g = dayProgress(d), st = DS(d.id), run = st.run;
    var hs = hist(d), hnote = hs.length ? '<br><small>' + attemptNo(d) + '회차 · 이전 기록 ' + hs.map(function (x, i) { return (i + 1) + '회차 ' + x.pct + '점'; }).join(', ') + '</small>' : '';
    var status = (needReview(d) ? '<b>문제 풀이 완료 · ' + pctOf(g.c, g.t) + '점</b> (' + g.c + '/' + g.t + ') · 틀린 ' + wrongCount(d) + '문제 남음<br><small>아래 <b>오답 학습 하기</b>로 틀린 문제를 모두 다시 맞히면 완료로 바뀌어요.</small>' : g.finished ? '<b>완료</b> · ' + g.c + '/' + g.t + ' (' + Math.round(g.c / g.t * 100) + '%)' + (st.finished ? ' · ' + fmtTime(st.finished) : '')
      : run ? '<b>' + E(d.steps[run.si].title) + ' ' + Math.min(run.qi + 1, run.qs.length) + '/' + run.qs.length + '번</b>에서 멈췄어요'
      : g.done ? '<b>' + g.done + '/' + d.steps.length + '단계</b> 건넜어요 · 다음: ' + E(d.steps[g.next].title) : '아직 시작 전') + hnote;
    h += '<h3 class="sech" id="daydetail">' + E(d.name) + ' 단계 <span>' + E(d.range) + '</span></h3><section class="card day">' +
      '<ol class="slist">' + d.steps.map(function (s, i) {
        var sc = st.scores[i], cls = sc ? 'd' : i === g.next ? 'n' : 'w', low = sc && sc[0] / sc[1] < 0.7, fix = null;
        if (low) (st.extra && st.extra[i] || []).forEach(function (x) { if (x.c / x.t >= 0.7 && (!fix || x.c / x.t > fix.c / fix.t)) fix = x; });
        if (fix) low = false; /* 빨간 단계도 다시 풀어 70%를 넘기면 빨간색을 지운다 */
        return '<li><button class="srow ' + cls + '" data-step="' + di + ':' + i + '"' + (cls === 'w' ? ' disabled' : '') + '><span class="ic">' + (sc ? '✓' : i + 1) + '</span><span class="sn">' + E(s.title) + '</span>' +
          '<span class="sc' + (low ? ' low' : '') + '">' + (sc ? sc[0] + '/' + sc[1] + (fix ? ' → ' + fix.c + '/' + fix.t + ' ✓' : '') : cls === 'n' ? (run && run.si === i ? '이어서' : '다음') : '') + '</span></button></li>';
      }).join('') + '</ol>' +
      '<p class="note" style="margin:8px 0 0">끝낸 단계를 누르면 다시 풀어 볼 수 있어요. 빨간 점수(70% 미만) 단계는 다시 풀어서 70%를 넘기면 ✓로 바뀌어요.</p>' +
      '<div class="status">' + status + '</div>' + weakBox(d, di) + '<div class="acts">' +
      (needReview(d) ? '<button class="btn plank" data-rev="' + di + '">오답 학습 하기</button>' + lockBtn(d, '오답 학습 후 열려요') : g.finished ? '<button class="btn" data-res="' + di + '">결과 보내기</button><button class="btn ghost" data-retry="' + di + '">' + (attemptNo(d) + 1) + '회차 도전</button>'
        : '<button class="btn" data-go="' + di + '">' + (g.done || run ? '이어서 하기' : '시작하기') + '</button>' + lockBtn(d, '다 끝내면 열려요')) +
      '</div>' + (g.finished && !needReview(d) ? '<p class="note retrynote" id="rn' + di + '" hidden>한 번 더 누르면 ' + (attemptNo(d) + 1) + '회차를 처음부터 시작해요. 지금 점수(' + pctOf(g.c, g.t) + '점)는 ' + attemptNo(d) + '회차 기록으로 남아요.</p>' : '') + '</section>';
    h += '<p class="note">기록은 이 기기에 이름별로 저장돼요. 같은 기기에서 같은 이름으로 들어오면 이어서 할 수 있어요.' + (SHEET ? ' 끝낸 단계는 선생님께도 자동으로 전달돼요.' : '') + '</p>';
    return h;
  }

  function weakBox(d, di) {
    if (!dayProgress(d).finished || needReview(d)) return '';
    var ws = weakList(d); if (!ws.length) return '';
    var all = ws.every(function (w) { return w.ok; }), left = ws.filter(function (w) { return !w.ok; }).length;
    return '<div class="weakbox' + (all ? ' wkdone' : '') + '"><b>' + (all ? '약한 유형 보충 완료 ✓' : '약한 유형 보충 연습 · ' + left + '개 남음') + '</b> <small>' + (all ? '모두 70%를 넘겼어요. 다시 눌러 더 연습해도 돼요.' : '끝까지 풀어서 70% 넘게 맞히면 ✓ · 선생님께 자동으로 전달돼요') + '</small><div class="weakbtns">' + ws.map(function (w) {
      return '<button class="btn ghost' + (w.ok ? ' wdone' : '') + '" data-weak="' + di + ':' + w.i + '">' + (w.ok ? '✓ ' : '') + E(stepShort(w.s)) + ' <small>' + w.sc[0] + '/' + w.sc[1] + (w.n ? ' → ' + w.best.c + '/' + w.best.t : '') + '</small></button>'; }).join('') + '</div></div>';
  }
  function passageHTML(d) {
    return '<section class="card"><div class="row" style="justify-content:space-between"><h2 class="en">' + E(P.title) + '</h2>' +
      '<button class="link" id="ptog">해석 숨기기</button></div><div class="script" id="script">' +
      d.passage.map(function (l) {
        if (!l[0] && /^[❶-❿]$/.test(l[1])) return '<div class="sec">본문 ' + l[1] + '</div>';
        if (l[0] === '#') return '<div class="sec">' + E(l[1]) + '</div>'; /* 모의고사: ['#', '18번 · 글의 목적', ''] */
        var stage = !l[0] && !P.prose;
        return '<div class="line' + (stage ? ' stage' : '') + '">' + (l[0] ? '<span class="sp' + (/^Troll/.test(l[0]) ? ' troll' : '') + '">' + E(l[0]) + '</span>' : '') +
          '<span class="t en">' + E(l[1]) + '</span><span class="k">' + E(l[2]) + '</span></div>';
      }).join('') + '</div></section>';
  }

  function typesHTML(d) {
    return '<p class="sub" style="margin:0">원하는 유형을 골라 자유롭게 연습해요. 여기서 푼 건 점수와 문자에 들어가지 않아요.</p>' +
      '<div class="typegrid">' + d.steps.map(function (s, i) {
        return '<button class="typebtn" data-free="' + i + '"><b>' + E(s.title) + '</b><small>' + (s.type === 'vocab' ? (s.quizN || s.items.length) : s.items.length) + '문항</small></button>';
      }).join('') + '</div>';
  }

  function bindHome() {
    app.querySelectorAll('[data-tgo2]').forEach(function (b) { b.onclick = function () { if (needName()) return; startTest(+b.dataset.tgo2); }; });
    app.querySelectorAll('[data-tres]').forEach(function (b) { b.onclick = function () { testResult(+b.dataset.tres); }; });
    app.querySelectorAll('[data-tnote]').forEach(function (b) { b.onclick = function () { startNote('g:' + noteGroup(TD[+b.dataset.tnote])); }; });
    var rg = $('#rsgo'); if (rg) rg.onclick = function () {
      var r = restoreFrom($('#rsin').value), msg = $('#rsmsg');
      if (r.err) { msg.textContent = r.err; msg.style.color = 'var(--bad)'; return; }
      home('today'); var m2 = $('#rsmsg'), dt = $('#restore');
      if (dt) dt.open = true;
      if (m2) { m2.textContent = r.added ? '완료 도장 ' + r.added + '개를 되살렸어요.' : '이미 다 들어 있는 기록이에요.'; m2.style.color = 'var(--ok)'; }
    };
    var ko = $('#kakaook'); if (ko) ko.onclick = function () { S.kakaoOk = true; save(); var n = $('#kakaonote'); if (n) n.remove(); };
    var f = $('#nameform');
    if (f) f.addEventListener('submit', function (e) { e.preventDefault(); var v = $('#nm').value.replace(/\s+/g, '').trim(); var bad = $('#nmbad');
      if (!/^[가-힣]{2,5}$/.test(v)) { bad.textContent = '이름은 띄어쓰기 없이 한글로 적어 주세요. 예: 김민준'; bad.hidden = false; $('#nm').focus(); return; }
      if (GATE && SHEET) { tryEnter(v, ($('#pc') || {}).value, bad, f.querySelector('[type=submit]')); return; }
      useStudent(v); home(); });
    var pf = $('#passform');
    if (pf && pf.tagName === 'FORM' && $('#pc')) pf.addEventListener('submit', function (e) { e.preventDefault(); tryEnter(S.name, $('#pc').value, $('#pcbad'), pf.querySelector('[type=submit]')); });
    var rc = $('#recheck'); if (rc) rc.onclick = function () { rc.disabled = true; rc.textContent = '확인 중…'; var mp = myPass(S.name);
      checkPass(S.name, mp ? mp.c : '').then(function (j) { applyCheck(S.name, mp ? mp.c : '', j); home(); }, function () { rc.disabled = false; rc.textContent = '인터넷 연결을 확인해 주세요'; }); };
    var nm = $('#notme'); if (nm) nm.onclick = function () { S = load(''); lsSet('daily:who', ''); home(); };
    app.querySelectorAll('[data-who]').forEach(function (b) { b.onclick = function () { useStudent(b.dataset.who); home(); gateSync(); }; });
    app.querySelectorAll('[data-unwho]').forEach(function (b) { b.onclick = function () {
      if (b.dataset.arm) { dropRoster(b.dataset.unwho); home(); return; }
      b.dataset.arm = '1'; b.textContent = '빼기?'; setTimeout(function () { delete b.dataset.arm; b.textContent = '×'; }, 2500); }; });
    var rn = $('#rename'); if (rn) rn.onclick = function () { S = load(''); lsSet('daily:who', ''); home(); var n = $('#nm'); if (n && !roster().length) n.focus(); };
    app.querySelectorAll('[data-caln]').forEach(function (b) { b.onclick = function () { var m = CAL.m + +b.dataset.caln; CAL = { y: CAL.y + Math.floor(m / 12), m: (m % 12 + 12) % 12 }; CALSEL = null; home(); }; });
    app.querySelectorAll('[data-cald]').forEach(function (b) { b.onclick = function () { CALSEL = CALSEL === b.dataset.cald ? null : b.dataset.cald; var y = window.scrollY; home(); window.scrollTo(0, y); }; });
    app.querySelectorAll('[data-tab]').forEach(function (b) { b.onclick = function () { home(b.dataset.tab); }; });
    app.querySelectorAll('[data-note]').forEach(function (b) { b.onclick = function () { startNote(b.dataset.note); }; });
    var ck = $('#codeok'); if (ck) ck.onclick = function () { delete S.newCode; save(); var c = $('#newcode'); if (c) c.remove(); };
    app.querySelectorAll('[data-sel]').forEach(function (b) { b.onclick = function () { SEL = +b.dataset.sel; SEL_SET = true; home(); if (TAB === 'today') { var dd = $('#daydetail'); if (dd) dd.scrollIntoView({ block: 'start' }); } }; });
    var needName = function () { if (S.name) return false; var n = $('#nm'); n.placeholder = '이름을 적어야 시작할 수 있어요'; n.focus(); top(); return true; };
    app.querySelectorAll('[data-go]').forEach(function (b) { b.onclick = function () { if (needName()) return; var di = +b.dataset.go, rn = DS(P.days[di].id).run; startStep(di, rn ? rn.si : dayProgress(P.days[di]).next); }; });
    app.querySelectorAll('[data-step]').forEach(function (b) { b.onclick = function () {
      if (needName()) return;
      var p = b.dataset.step.split(':'), di = +p[0], si = +p[1];
      if (DS(P.days[di].id).scores[si]) { if (inProgress(P.days[di])) { var nt = $('#lk' + di); if (nt) nt.hidden = false; return; } startFree(di, si, '다시 풀기'); } else startStep(di, si);
    }; });
    app.querySelectorAll('[data-retry]').forEach(function (b) { b.onclick = function () {
      if (needName()) return;
      var di = +b.dataset.retry, d = P.days[di];
      if (!b.dataset.armed) { b.dataset.armed = '1'; b.textContent = '한 번 더 누르면 시작'; b.classList.add('plank'); b.classList.remove('ghost'); $('#rn' + di).hidden = false; return; }
      newAttempt(d); startStep(di, 0);
    }; });
    app.querySelectorAll('[data-golock]').forEach(function (b) { b.onclick = function () {
      if (needName()) return;
      var di = +b.dataset.golock, d = P.days[di];
      if (needReview(d)) { retryWrong(di); return; }
      var rn = DS(d.id).run; startStep(di, rn ? rn.si : dayProgress(d).next);
    }; });
    app.querySelectorAll('[data-res]').forEach(function (b) { b.onclick = function () { result(+b.dataset.res); }; });
    app.querySelectorAll('[data-rev]').forEach(function (b) { b.onclick = function () { retryWrong(+b.dataset.rev); }; });
    app.querySelectorAll('[data-weak]').forEach(function (b) { b.onclick = function () { var p = b.dataset.weak.split(':'); startFree(+p[0], +p[1], '보충 연습'); }; });
    app.querySelectorAll('[data-free]').forEach(function (b) { b.onclick = function () { startFree(SEL, +b.dataset.free, '유형별 연습'); }; });
    var tg = $('#ptog'); if (tg) tg.onclick = function () { var sc = $('#script'), off = sc.classList.toggle('hide-ko'); tg.textContent = off ? '해석 보기' : '해석 숨기기'; };
  }

  /* ---------- 풀이 ---------- */
  var RS = null; /* { di, si, qs, qi, c, wrong, phase, answered, practice } practice: false | '다시 풀기' | '유형별 연습' | '오답 학습' */

  function saveRun() {
    if (RS.practice) return;
    var st = DS(DX(RS.di).id);
    st.run = { si: RS.si, qs: RS.qs, qi: RS.answered ? RS.qi + 1 : RS.qi, c: RS.c, wrong: RS.wrong, phase: RS.phase };
    save();
  }

  function startStep(di, si) {
    if (S.name && dailyPending()) { dailyGate(di, si); return; } /* 선생님: 지난 오답 15문제를 먼저 풀고 오늘 학습 */
    var d = P.days[di], st = DS(d.id), step = d.steps[si];
    if (!st.started) { st.started = Date.now(); save(); report('시작', d); }
    if (st.run && st.run.si === si) {
      var r = st.run;
      RS = { di: di, si: si, qs: r.qs, qi: r.qi, c: r.c, wrong: r.wrong || [], phase: r.phase, answered: false, practice: false };
      if (RS.qi >= RS.qs.length) { RS.qi = RS.qs.length - 1; finishStep(); return; }
    } else {
      RS = { di: di, si: si, qs: gen(step, d), qi: 0, c: 0, wrong: [], phase: step.type === 'vocab' ? 'study' : 'quiz', answered: false, practice: false };
      saveRun();
    }
    render();
  }

  function dailyGate(di, si) {
    RS = null; top();
    var nd = noteDay(), av = Object.keys(notes()).filter(function (id) { var e = notes()[id]; return canToday(e) && dayById(e.d) && !isTestNote(e); }).length, k = Math.min(DAILY - nd.n, av);
    app.innerHTML = '<div class="topbar"><div class="row"><button class="link" id="gback">← 처음 화면</button><span class="crumb">' + E(P.days[di].name + ' · ' + P.days[di].range) + '</span></div></div>' +
      '<div class="stack"><section class="card pop stack" style="gap:10px"><div class="eyebrow">오늘 학습 전에</div><h2 style="margin:0">먼저 오늘의 오답 ' + k + '문제부터 풀어요</h2>' +
      '<p class="note" style="margin:0">지난번까지 쌓인 오답을 풀어야 <b>' + E(P.days[di].name) + '</b> 학습을 시작할 수 있어요.' + (nd.n ? ' 오늘 ' + nd.n + '/' + DAILY + '문제 했어요.' : '') + '</p>' +
      '<button class="btn plank" id="gnote">오늘의 오답 ' + (nd.n ? '이어서 풀기' : k + '문제 풀기') + ' →</button></section></div>';
    $('#gback').onclick = function () { home('today'); };
    $('#gnote').onclick = function () { startNote('today'); };
  }

  function startFree(di, si, label) {
    var step = P.days[di].steps[si];
    var qs = gen(step, P.days[di]).map(function (q) { q.stepTitle = step.title; q.guide = step.guide; return q; });
    RS = { di: di, si: si, qs: qs, qi: 0, c: 0, wrong: [], phase: step.type === 'vocab' ? 'study' : 'quiz', answered: false, practice: label, back: label === '유형별 연습' ? 'types' : 'today' };
    render();
  }

  function header() {
    var d = DX(RS.di);
    var X = '<button class="xbtn" id="quit" aria-label="나가기"><span aria-hidden="true">✕</span></button>';
    var pill = RS.phase === 'quiz' && RS.qs.length ? '<span class="qpill">' + Math.min(RS.qi + 1, RS.qs.length) + ' / ' + RS.qs.length + '</span>' : '';
    var frac = RS.qs.length ? (RS.qi + (RS.answered ? 1 : 0)) / RS.qs.length : 0;
    if (RS.practice === '오답 학습') return '<div class="topbar"><div class="row">' + X + '<span class="crumb">' + E(d.name) + ' · <b>오답 학습</b> · 저장됨</span>' + pill + '</div><div class="pbar"><i style="width:' + Math.round(frac * 100) + '%"></i></div></div>';
    if (RS.practice) return '<div class="topbar"><div class="row">' + X + '<span class="crumb"><b>' + E(RS.practice) + '</b> · 점수에 안 들어가요</span>' + pill + '</div><div class="pbar"><i style="width:' + Math.round(frac * 100) + '%"></i></div></div>';
    return '<div class="topbar"><div class="row">' + X + '<span class="crumb">' + E(d.name) + ' · <b>' + (RS.si + 1) + ' / ' + d.steps.length + '단계</b> · 저장됨</span>' + pill + '</div>' +
      '<div class="pbar"><i style="width:' + Math.round((RS.si + frac) / d.steps.length * 100) + '%"></i></div></div>';
  }

  function render() {
    top();
    if (RS.practice === '오답 노트' && RS.qs[RS.qi] && RS.qs[RS.qi].dayIdx != null) RS.di = RS.qs[RS.qi].dayIdx;
    var d = DX(RS.di), q = RS.qs[RS.qi], step = d.steps[RS.si] || d.steps[0], h = header(), fromQ = RS.practice === '오답 학습' || RS.practice === '오답 노트';
    var title = q && q.stepTitle && fromQ ? q.stepTitle : step.title;
    var guide = q && q.guide && fromQ ? q.guide : step.guide;
    h += '<div class="stepk">' + (RS.practice ? E(RS.practice) + (RS.practice === '오답 노트' ? ' · ' + E(d.name + ' ' + d.range) : '') : 'STEP ' + (RS.si + 1)) + '</div><div class="stepname">' + E(title) + '</div><p class="guide">' + E(guide || (step.type === 'vocab' ? '단어와 뜻을 훑어보고 퀴즈를 시작하세요.' : '')) + '</p>';
    if (RS.phase === 'study') {
      h += '<div class="card"><div class="qno">' + step.items.length + '개 · 소리 내어 한 번씩 읽어 보세요' + (step.quizN ? ' (퀴즈는 ' + step.quizN + '개 무작위)' : '') + '</div><div class="wordlist">' +
        step.items.map(function (w) { return '<div class="w en">' + E(w[0]) + '</div><div class="m">' + E(w[1]) + '</div>'; }).join('') +
        '</div><div class="nextbar"><button class="btn" id="gostart">퀴즈 시작</button></div></div>';
      app.innerHTML = h; bindQuit(); $('#gostart').onclick = function () { RS.phase = 'quiz'; saveRun(); render(); }; return;
    }
    if (RS.phase === 'summary') { app.innerHTML = h + summaryHTML(); bindQuit(); bindSummary(); return; }
    h += '<div class="card pop" id="qcard">' + (q.src ? '<div class="src"><b>' + E(q.src.replace(/^(\d+번)/, '$1 지문')) + '</b></div>' : '') + qHTML(q) + '<div id="fb"></div></div>';
    app.innerHTML = h; bindQuit(); bindQ(q);
  }

  function bindQuit() { $('#quit').onclick = function () {
    try { /* 보충 연습을 중간에 나가도 충분히 풀었으면 푼 만큼 기록 (끝까지 안 풀어서 계속 빨간색인 문제) */
      if (RS && RS.phase === 'quiz' && (RS.practice === '보충 연습' || RS.practice === '다시 풀기' || RS.practice === '유형별 연습')) {
        var done = RS.qi + (RS.answered ? 1 : 0);
        if (done >= Math.min(10, Math.ceil(RS.qs.length / 2))) {
          var dx = P.days[RS.di], sx = DS(dx.id); sx.extra = sx.extra || {}; (sx.extra[RS.si] = sx.extra[RS.si] || []).push({ c: RS.c, t: done, at: Date.now(), part: true }); save();
          report(RS.practice, dx, { step: (RS.si + 1) + '. ' + dx.steps[RS.si].title, stepScore: RS.c + '/' + done + ' (중간까지)' });
        }
      }
      if (RS && RS.phase === 'quiz' && RS.practice === '오답 노트') { /* 오답 노트는 한 문제라도 풀었으면 푼 만큼 시트에 */
        var dn = RS.qi + (RS.answered ? 1 : 0), ndx = DX(RS.di);
        if (dn >= 1 && ndx && !ndx.test) report('오답 노트', ndx, { step: '오답 노트 ' + noteKeyName(RS.noteKey) + ' (중간까지)', stepScore: RS.c + '/' + dn });
      }
    } catch (e) {}
    home(RS && RS.practice === '유형별 연습' ? 'types' : 'today'); }; }

  /* ── 한 판(gate) ── */
  function gateCSS() {
    if (document.getElementById('gatecss')) return;
    var c = document.createElement('style'); c.id = 'gatecss';
    c.textContent = '.gs.ctx{color:var(--muted);font-size:.92em}.pool .chip.wrong{border-color:var(--bad);background:var(--bad-soft);color:var(--bad)}.gatebar{display:flex;justify-content:space-between;align-items:center;gap:8px;background:var(--accent-soft);color:var(--accent);border-radius:12px;padding:9px 12px;margin:0 0 8px;font-size:14px}.gatebar.bad{background:var(--bad-soft);color:var(--bad)}.gatebar.ok{background:var(--ok-soft);color:var(--ok)}' +
      '.gpara{line-height:2.15;font-size:15.5px}.gpara .gs{margin:0 0 10px}.gb{display:inline-flex;align-items:center;gap:2px;border:1.5px dashed var(--line);border-radius:10px;padding:1px 3px;margin:0 2px;white-space:nowrap}.gb i{font-style:normal;color:var(--muted);font-size:12px}' +
      '.gopt{font:inherit;font-size:14.5px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink);border-radius:8px;padding:1px 8px;line-height:1.6;cursor:pointer}.gopt.picked{border-color:var(--accent);background:var(--accent);color:var(--on-accent)}' +
      '.gopt.right{border-color:var(--ok);background:var(--ok-soft);color:var(--ok);font-weight:700}.gopt.wrong{border-color:var(--bad);background:var(--bad-soft);color:var(--bad);text-decoration:line-through}.gb.done{border-style:solid;border-color:var(--ok)}' +
      '.gko{display:none;font-family:inherit;font-size:13px;color:var(--muted);line-height:1.5;margin-top:2px}.gpara.showko .gko,.gpara.rev .gko{display:block}.gex{font-size:13px;line-height:1.55;background:var(--ok-soft);color:var(--ink);border-radius:8px;padding:6px 9px;margin-top:4px;font-family:inherit}' +
      '.gko-t{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:var(--muted);margin:0 0 6px}.gmsg{border-radius:12px;padding:10px 12px;margin:8px 0;font-size:14px;line-height:1.5}.gmsg.bad{background:var(--bad-soft);color:var(--bad)}';
    document.head.appendChild(c);
  }
  function gateCount(q) { var n = 0; q.parts.forEach(function (p) { p.segs.forEach(function (s) { if (s.opts) n++; }); }); return n; }
  function gateSent(p, pi, rev) {
    return '<p class="gs' + (p.ctx ? ' ctx' : '') + '">' + p.segs.map(function (s, si) { return s.opts ? '<span class="gb" data-g="' + pi + ':' + si + '">' + s.opts.map(function (o, oi) { return '<button class="gopt" data-o="' + oi + '">' + E(o) + '</button>'; }).join('<i>/</i>') + '</span>' : E(s.x); }).join('') +
      '<span class="gko">' + E(p.ko) + '</span>' + (rev ? '<span class="gex" hidden>' + E(p.ex ? '해설 ▶ ' + p.ex : '') + '</span>' : '') + '</p>';
  }
  function ordBar(q) { /* 11/19 문장 순서 3번 도전: 틀려도 어디가 틀렸는지 안 알려 줌 → 3번 다 틀리면 오답 학습(맞는 조각만 들어감) → 처음부터 다시 3번 */
    if (!q.tries3) return '';
    gateCSS();
    var nm = '덩이 ' + ((String(q.key || '').match(/\d+/) || [''])[0]) + (q.ko ? ' · 우리말' : ' · 영어');
    if (q.phase === 'review') return '<div class="gatebar bad"><b>3번 안에 통과하지 못했어요</b><span>' + q.round + '라운드</span></div>' +
      '<div class="guide" style="margin:0 0 8px">오답 학습: 이번엔 바른 순서대로 눌러 보세요. 맞는 조각을 누르면 바로 들어가고, 틀린 조각은 빨갛게 표시돼요. 모두 놓으면 다시 한 판(3번) 도전!</div>';
    return '<div class="gatebar"><b>한 판 · ' + E(nm) + '</b><span>도전 <b>' + (q.att + 1) + '</b> / 3' + (q.round > 1 ? ' · ' + q.round + '라운드' : '') + '</span></div>' +
      '<div class="guide" style="margin:0 0 6px">조각 <b>' + q.lines.length + '개</b>를 모두 바른 순서로 놓아야 <b>100점</b>, 하나라도 틀리면 <b>0점</b>이에요. 어디가 틀렸는지는 알려 주지 않아요. 3번 안에 통과해 보세요!</div>';
  }
  function gateHTML(q) {
    gateCSS();
    var nb = gateCount(q);
    if (q.phase === 'review') return '<div class="gatebar bad"><b>3번 안에 통과하지 못했어요</b><span>' + q.round + '라운드</span></div>' +
      '<div class="guide" style="margin:0 0 8px">틀린 곳이 있던 문장 <b>' + q.miss.length + '개</b>만 모았어요. 이번엔 고르면 바로 맞는지 알려 주고, 문장을 다 맞히면 해설이 나와요. 모두 맞히면 다시 한 판(3번) 도전!</div>' +
      '<div class="gpara en rev">' + q.miss.slice().sort(function (a, b) { return a - b; }).map(function (pi) { return gateSent(q.parts[pi], pi, true); }).join('') + '</div>' +
      '<div class="nextbar"><button class="btn" id="gre" disabled>다시 한 판 도전 (3번)</button></div>';
    return '<div class="gatebar"><b>한 판 · ' + E(q.title) + '</b><span>도전 <b id="gtry">' + (q.tries + 1) + '</b> / 3' + (q.round > 1 ? ' · ' + q.round + '라운드' : '') + '</span></div>' +
      '<div class="guide" style="margin:0 0 6px">괄호 <b>' + nb + '개</b>를 모두 맞혀야 <b>100점</b>, 하나라도 틀리면 <b>0점</b>이에요. 어디가 틀렸는지는 알려 주지 않아요. 3번 안에 통과해 보세요!</div>' +
      '<label class="gko-t"><input type="checkbox" id="gkot"> 해석 같이 보기</label>' +
      '<div class="gpara en" id="gpara">' + q.parts.map(function (p, pi) { return gateSent(p, pi, false); }).join('') + '</div>' +
      '<div id="gmsg"></div><div class="nextbar"><button class="btn" id="gchk" disabled>채점하기 (0/' + nb + ')</button></div>';
  }
  function gateBind(q, card) {
    function redraw() { card.innerHTML = gateHTML(q) + '<div id="fb"></div>'; gateBind(q, card); card.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
    if (q.phase === 'review') {
      var left = card.querySelectorAll('.gb').length;
      card.querySelectorAll('.gb').forEach(function (b) {
        var k = b.dataset.g.split(':'), sg = q.parts[+k[0]].segs[+k[1]];
        b.querySelectorAll('.gopt').forEach(function (o) { o.onclick = function () {
          if (b.classList.contains('done') || o.disabled) return;
          if (sg.opts[+o.dataset.o] !== sg.ans) { o.classList.add('wrong'); o.disabled = true; return; }
          o.classList.add('right'); b.classList.add('done'); b.querySelectorAll('.gopt').forEach(function (x) { x.disabled = true; }); left--;
          var ps = b.closest('.gs'); if (!ps.querySelector('.gb:not(.done)')) { var ge = ps.querySelector('.gex'); if (ge && ge.textContent) ge.hidden = false; }
          if (!left) { var gr = $('#gre'); gr.disabled = false; gr.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
        }; });
      });
      $('#gre').onclick = function () { q.phase = 'play'; q.round++; q.tries = 0; q.miss = []; saveRun(); redraw(); };
      return;
    }
    if (q.passed && !RS.answered) delete q.passed; /* 11/16: 오답 학습·이어 하기에서 지난번 '통과' 표시가 남아 보기가 안 눌리던 문제 */
    var sel = {}, nb = gateCount(q), chk = $('#gchk'), msg = $('#gmsg');
    function pickCount() { var n = Object.keys(sel).length; chk.textContent = '채점하기 (' + n + '/' + nb + ')'; chk.disabled = n !== nb; }
    card.querySelectorAll('.gb').forEach(function (b) { b.querySelectorAll('.gopt').forEach(function (o) { o.onclick = function () {
      if (RS.answered || q.passed) return;
      b.querySelectorAll('.gopt').forEach(function (x) { x.classList.toggle('picked', x === o); });
      sel[b.dataset.g] = +o.dataset.o; msg.innerHTML = ''; pickCount();
    }; }); });
    $('#gkot').onchange = function () { $('#gpara').classList.toggle('showko', this.checked); };
    chk.onclick = function () {
      if (RS.answered || chk.disabled || q.passed) return;
      var miss = [];
      q.parts.forEach(function (p, pi) { if (p.segs.some(function (sg, si) { return sg.opts && sg.opts[sel[pi + ':' + si]] !== sg.ans; })) miss.push(pi); });
      q.tries++; miss.forEach(function (pi) { if (q.miss.indexOf(pi) < 0) q.miss.push(pi); });
      if (!miss.length) {
        q.passed = true; chk.hidden = true;
        card.querySelectorAll('.gopt').forEach(function (x) { x.disabled = true; if (x.classList.contains('picked')) { x.classList.remove('picked'); x.classList.add('right'); } });
        $('#gpara').classList.add('showko');
        var first = q.round === 1, lines = q.parts.filter(function (p) { return !p.ctx; }).map(function (p, pi) { return (pi + 1) + ') ' + p.segs.filter(function (sg) { return sg.opts; }).map(function (sg) { return sg.ans; }).join(' / ') + (p.ex ? '  · ' + p.ex : ''); });
        answer(first, lines.join('\n'), '<b>100점! 통과</b> · ' + (first ? q.tries + '번째 도전에 통과했어요.' : q.round + '라운드 만에 통과했어요. (처음 3번 안에 못 해서 오답으로 남아요)'));
        return;
      }
      if (q.tries < 3) {
        saveRun();
        msg.className = 'gmsg bad'; msg.innerHTML = '<b>0점</b> · 틀린 곳이 있어요. 어디인지는 비밀! 처음부터 다시 골라 보세요. (남은 도전 ' + (3 - q.tries) + '번)';
        sel = {}; card.querySelectorAll('.gopt.picked').forEach(function (x) { x.classList.remove('picked'); }); pickCount();
        var gt = $('#gtry'); if (gt) gt.textContent = q.tries + 1;
        card.scrollIntoView({ block: 'start', behavior: 'smooth' });
        return;
      }
      q.phase = 'review'; saveRun(); redraw();
    };
  }
  function fxn(x) { return String(x || '').replace(/[’‘`]/g, "'").replace(/[“”]/g, '"').toLowerCase().replace(/[.,!?;:"]/g, ' ').replace(/\s+/g, ' ').trim(); }
  function fxOk(it, v) { return it.a ? v !== 'O' && it.a.some(function (x) { return fxn(x) === fxn(v); }) : v === 'O' || fxn(v) === fxn(it.s); }
  function fixsHTML(q) {
    gateCSS();
    if (!document.getElementById('fxcss')) { var c = document.createElement('style'); c.id = 'fxcss'; c.textContent = '.fxrow{border:1px solid var(--line);border-radius:12px;padding:9px 10px;margin:0 0 9px;background:var(--surface)}.fxq{font-size:15px;line-height:1.55;margin:0 0 6px}.fxq b{color:var(--accent);margin-right:6px}.fxa{display:flex;gap:6px;align-items:flex-start}.fxa textarea{flex:1;font:inherit;font-size:15px;line-height:1.5;border:1.5px solid var(--line);border-radius:9px;padding:6px 8px;background:var(--bg);color:var(--ink);resize:vertical;min-height:2.6em}.fxa textarea:disabled{opacity:.45}.fxo{flex:none;font:inherit;font-size:13.5px;border:1.5px solid var(--line);border-radius:9px;padding:6px 8px;background:var(--surface);color:var(--ink);cursor:pointer}.fxo[aria-pressed="true"]{border-color:var(--accent);background:var(--accent);color:var(--on-accent)}.fxprev{display:block;font-size:12.5px;color:var(--muted);margin-top:4px;text-decoration:line-through}.fxrow.ok{border-color:var(--ok)}.fxrow.no{border-color:var(--bad)}.fxans{font-size:14px;line-height:1.55;margin-top:4px}'; document.head.appendChild(c); }
    var bar = q.one ? (q.round === 1 ? '<b>틀린 곳이 있으면 고치고, 없으면 ○</b><span>틀리면 3번 더</span>' : '<b>다시 도전 ' + (q.round - 1) + ' / 3</b><span>정답은 아직 비밀</span>') :
      q.round === 1 ? '<b>1차 · 전체 ' + q.n + '문장</b><span>틀린 문장은 3번 더</span>' : '<b>다시 도전 ' + (q.round - 1) + ' / 3</b><span>틀린 ' + q.todo.length + '문장만</span>';
    return '<div class="gatebar' + (q.round > 1 ? ' bad' : '') + '">' + bar + '</div>' +
      (q.one ? '' : '<div class="guide" style="margin:0 0 8px">각 문장에서 어법이나 어휘가 틀린 부분을 <b>모두</b> 찾아 칸 안의 문장을 바르게 고쳐 쓰세요. 맞는 문장이면 <b>○</b>를 누르세요. 채점하면 <b>틀린 번호만</b> 알려 주고, 틀린 문장은 3번 더 풀 수 있어요. 정답은 끝나면 나와요.</div>') +
      (q.msg ? '<div class="gmsg bad">' + q.msg + '</div>' : '') +
      q.todo.map(function (i) { var it = q.items[i], lv = q.last[i], pre = lv && lv !== 'O' ? lv : it.s;
        return '<div class="fxrow" data-r="' + i + '"><div class="fxq en"><b>' + it.no + '</b>' + E(it.s) + '</div><div class="fxa"><textarea class="en" data-x="' + i + '" rows="2" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false">' + E(pre) + '</textarea>' +
          '<button class="fxo" data-o="' + i + '" aria-pressed="false">○ 맞는 문장</button></div>' + (lv != null ? '<span class="fxprev">앞에서 쓴 답: ' + E(lv === 'O' ? '○ (맞는 문장)' : lv) + '</span>' : '') + '</div>'; }).join('') +
      '<div class="nextbar"><button class="btn" id="fxchk">채점하기</button></div>';
  }
  function fixsBind(q, card) {
    function redraw() { card.innerHTML = fixsHTML(q) + '<div id="fb"></div>'; fixsBind(q, card); card.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
    var O = {};
    card.querySelectorAll('.fxo').forEach(function (b) { b.onclick = function () { if (RS.answered) return; var i = +b.dataset.o; O[i] = !O[i]; b.setAttribute('aria-pressed', O[i]); card.querySelector('[data-x="' + i + '"]').disabled = O[i]; }; });
    $('#fxchk').onclick = function () {
      if (RS.answered) return;
      var wrong = [];
      q.todo.forEach(function (i) { var v = O[i] ? 'O' : card.querySelector('[data-x="' + i + '"]').value.trim(); q.last[i] = v; if (fxOk(q.items[i], v)) q.okk[i] = q.round; else wrong.push(i); });
      if (q.round === 1) q.firstOk = q.n - wrong.length; if (q.round === 1 && q.one) q.first0 = q.last[0];
      if (wrong.length && q.round < 4) {
        q.todo = wrong; q.round++;
        q.msg = q.one ? '<b>아직 틀렸어요</b> — 정답은 비밀! 다시 고쳐 보세요. (남은 기회 ' + (5 - q.round) + '번)' : '<b>틀린 문장 ' + wrong.length + '개</b> · ' + wrong.map(function (i) { return q.items[i].no + '번'; }).join(', ') + ' — 정답은 아직 비밀! 다시 고쳐 쓰세요. (남은 기회 ' + (5 - q.round) + '번)';
        saveRun(); redraw(); return;
      }
      q.phase = 'done'; q.got = q.firstOk; q.msg = '';
      var ever = q.items.map(function (_, i) { return i; }).filter(function (i) { return q.okk[i] !== 1; });
      card.querySelector('#fxchk').hidden = true;
      card.querySelectorAll('.fxrow, .gmsg, .guide').forEach(function (r) { r.remove(); });
      var gb = card.querySelector('.gatebar'); if (gb) { gb.className = 'gatebar' + (q.firstOk === q.n ? ' ok' : ''); gb.innerHTML = '<b>끝 · 정답과 해설</b><span>1차 ' + q.firstOk + ' / ' + q.n + '</span>'; }
      var lines = ever.map(function (i) { var it = q.items[i]; return it.no + ') ' + (it.a ? it.a[0] : '○ 맞는 문장') + (it.ex ? '  · ' + it.ex : '') + (q.okk[i] ? '  (' + q.okk[i] + '차에 고침)' : '  ✗ 내 답: ' + (q.last[i] === 'O' ? '○' : q.last[i] || '(안 씀)')); });
      var tbl = '<div class="fxans">' + q.items.map(function (it, i) { var st = q.okk[i] === 1 ? '✔' : q.okk[i] ? '△ ' + q.okk[i] + '차' : '✗';
        return '<div class="fxrow ' + (q.okk[i] === 1 ? 'ok' : 'no') + '"><div class="fxq en"><b>' + it.no + '</b>' + st + ' ' + E(it.a ? it.a[0] : it.s + '  (○ 맞는 문장)') + '</div>' + (it.ex && q.okk[i] !== 1 ? '<small class="note">' + E(it.ex) + '</small>' : '') + '</div>'; }).join('') + '</div>';
      if (q.one) { var it1 = q.items[0], ok1 = q.okk[0], my = q.last[0];
        if (gb) gb.innerHTML = '<b>정답과 해설</b><span>' + (ok1 === 1 ? '처음에 맞힘 ✔' : ok1 ? ok1 + '차에 고침' : '끝까지 틀림') + '</span>';
        answer(ok1 === 1, '정답 ▶ ' + (it1.a ? it1.a[0] : '○ 맞는 문장 (틀린 곳 없음)') + (it1.ex ? '\n해설 ▶ ' + it1.ex : '') + (ok1 === 1 ? '' : '\n처음 쓴 답 ▶ ' + (q.first0 === 'O' ? '○' : q.first0 || '(안 씀)')),
          ok1 === 1 ? '처음에 맞혔어요!' : ok1 ? ok1 + '차에 고쳤어요 · 첫 시도가 틀려서 오답으로 기록돼요' : '끝까지 틀렸어요 · 정답을 꼭 확인!'); return; }
      answer(q.firstOk === q.n, lines.join('\n') || '모두 처음에 맞혔어요!', '1차 <b>' + q.firstOk + ' / ' + q.n + '</b>' + (ever.length ? ' · 다시 도전으로 고친 문장 ' + ever.filter(function (i) { return q.okk[i]; }).length + '개 · 끝까지 틀림 ' + ever.filter(function (i) { return !q.okk[i]; }).length + '개' : ' · 만점!') + tbl);
    };
  }
  /* 12/17 예비고2 모고 오답 숙제: 해설 화면 + 틀린 이유 */
  function noteCSS() {
    if (document.getElementById('notecss')) return;
    var c = document.createElement('style'); c.id = 'notecss';
    c.textContent = '.npara{line-height:1.85;font-size:15.5px;margin:0 0 10px}.npara .ns{display:block;margin:0 0 7px}.npara .nk{display:block;font-family:inherit;font-size:12.5px;color:var(--muted);line-height:1.45}' +
      '.npara mark{border-radius:5px;padding:0 3px;color:inherit}.npara mark.clue{background:#fef08a}.npara mark.key{background:#fdba74}.npara mark.trap{background:#e5e7eb;text-decoration:line-through}' +
      '.npara .ntag{display:inline-block;font-family:inherit;font-size:11px;font-weight:800;border-radius:6px;padding:0 5px;margin-right:4px;vertical-align:2px;background:var(--accent);color:var(--on-accent)}' +
      '.nchain{margin:6px 0 12px}.nb{position:relative;border:2px solid var(--accent);border-radius:14px;padding:8px 11px;background:var(--surface);font-size:14px;line-height:1.5}.nb b.k{display:inline-block;font-size:12px;border-radius:6px;padding:0 6px;margin-right:6px;background:var(--accent-soft);color:var(--accent)}' +
      '.nb.ans{border-color:var(--ok);background:var(--ok-soft)}.nb.trap{border-color:var(--bad);background:var(--bad-soft)}.narr{text-align:center;font-size:20px;line-height:1.1;color:var(--accent);margin:2px 0}' +
      '.ncrux{border:2px dashed var(--bad);border-radius:14px;padding:10px 12px;margin:10px 0}.ncrux .h{font-weight:800;color:var(--bad);font-size:13.5px;margin-bottom:4px}.ncrux .en{font-size:15.5px;line-height:1.6}.ncrux .cut{font-size:14px;color:var(--muted);margin:4px 0}.ncrux .cut i{font-style:normal;color:var(--accent);font-weight:800}.ncrux .ko{font-size:14px;margin:4px 0}.ncrux .why{font-size:13.5px;line-height:1.55;background:var(--accent-soft);border-radius:8px;padding:6px 9px}' +
      '.nopt{display:flex;gap:7px;align-items:flex-start;border-bottom:1px solid var(--line);padding:6px 0;font-size:14px;line-height:1.5}.nopt .tg{flex:none;font-size:12px;font-weight:800;border-radius:6px;padding:1px 6px;background:var(--bad-soft);color:var(--bad)}.nopt.ok .tg{background:var(--ok-soft);color:var(--ok)}' +
      '.nflow{border:1.5px solid var(--line);border-radius:14px;padding:8px 11px;margin:10px 0;font-size:14px;line-height:1.55}.nflow div{display:flex;gap:8px;margin:2px 0}.nflow b{flex:none;color:var(--accent);min-width:44px}.nflow .yj{border-top:1px dashed var(--line);margin-top:6px;padding-top:6px}' +
      '.ncrux u.s{text-decoration:none;border-bottom:3px solid #2563eb}.ncrux u.v{text-decoration:none;border-bottom:3px double #dc2626}.ncrux sub{font-size:10px;font-weight:800;color:#2563eb}.ncrux sub.v{color:#dc2626}.nsec{font-weight:800;font-size:14.5px;margin:12px 0 4px}' +
      '.nlegend{font-size:12px;color:var(--muted);margin:0 0 6px}.nlegend mark{border-radius:4px;padding:0 3px}.whyp{margin:8px 0 2px;font-size:14px}.whyp .chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.whyp button{border:1.5px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:5px 11px;font:inherit;font-size:13.5px;cursor:pointer}.whyp button.on{border-color:var(--accent);background:var(--accent);color:var(--on-accent)}';
    document.head.appendChild(c);
  }
  function expHTML(n) {
    noteCSS();
    var mk = function (s) { return E(s).replace(/\[\[(clue|key|trap)\|(.+?)\]\]/g, '<mark class="$1">$2</mark>'); };
    var h = '<div class="nlegend"><mark style="background:#fef08a">단서</mark> <mark style="background:#fdba74">정답 근거</mark> · 문장을 읽고 아래 화살표를 따라가요</div><div class="npara en">' +
      (n.para || []).map(function (p) { return '<span class="ns">' + (p.tag ? '<span class="ntag">' + E(p.tag) + '</span>' : '') + mk(p.en) + (p.ko ? '<span class="nk">' + E(p.ko) + '</span>' : '') + '</span>'; }).join('') + '</div>';
    h += '<div class="nchain">' + (n.chain || []).map(function (c, i) { return (i ? '<div class="narr">↓</div>' : '') + '<div class="nb' + (c.k === '정답' ? ' ans' : c.k === '함정' ? ' trap' : '') + '"><b class="k">' + E(c.k) + '</b>' + c.t + '</div>'; }).join('') + '</div>';
    if (n.opts) h += '<div class="nsec">정답은 왜 이것뿐일까</div>' + n.opts.map(function (o) { return '<div class="nopt' + (o.tag === '정답' ? ' ok' : '') + '"><span>' + E(o.n) + '</span><span class="tg">' + E(o.tag) + '</span><span>' + o.t + '</span></div>'; }).join('');
    if (n.flow) h += '<div class="nflow"><div><b>처음</b><span>' + n.flow[0] + '</span></div><div><b>중간</b><span>' + n.flow[1] + '</span></div><div><b>끝</b><span>' + n.flow[2] + '</span></div>' + (n.flow[3] ? '<div class="yj"><b>한 줄 요지</b><span>' + n.flow[3] + '</span></div>' : '') + '</div>';
    var sv = function (t) { return E(t).replace(/\[\[s\|(.+?)\]\]/g, '<u class="s">$1</u><sub>S</sub>').replace(/\[\[v\|(.+?)\]\]/g, '<u class="v">$1</u><sub class="v">V</sub>'); };
    if (n.crux) h += '<div class="ncrux"><div class="h">⚠ 막힌 문장 · 이 문장 해석 못 하면 못 풀어요</div><div class="en">' + sv(n.crux.en) + '</div>' + (n.crux.cut ? '<div class="cut">' + E(n.crux.cut).replace(/ \/ /g, ' <i>/</i> ') + '</div>' : '') + '<div class="ko">' + E(n.crux.ko) + '</div><div class="why">' + n.crux.why + '</div></div>';
    return h + '<div class="nextbar"><button class="btn" id="nok">다 읽었어요</button></div>';
  }
  var WHY = ['단어를 몰라서', '문장 해석이 안 돼서', '글 흐름을 놓쳐서', '선지 함정에 걸려서', '시간이 부족해서'];
  function whyPick(q) {
    noteCSS();
    var fb = $('#fb'), box = document.createElement('div'); box.className = 'whyp';
    box.innerHTML = '<b>왜 틀렸을까? (하나 눌러 주세요)</b><div class="chips">' + WHY.map(function (w, i) { return '<button type="button" data-w="' + i + '">' + w + '</button>'; }).join('') + '</div>';
    var nb = fb.querySelector('.nextbar'); fb.insertBefore(box, nb);
    box.querySelectorAll('button').forEach(function (b) { b.onclick = function () {
      box.querySelectorAll('button').forEach(function (x) { x.classList.toggle('on', x === b); });
      try { var d = DX(RS.di), st = DS(d.id); st.why = st.why || {}; st.why[q.key] = WHY[+b.dataset.w]; save();
        report('틀린 이유', d, { step: (RS.si + 1) + '. ' + (d.steps[RS.si] || {}).title + ' · ' + strip(String(q.prompt || '')).slice(0, 12), stepScore: WHY[+b.dataset.w] }); } catch (e) {}
    }; });
  }
  function qHTML(q) {
    if (q.t === 'note') return expHTML(q.note);
    if (q.t === 'fixs') return fixsHTML(q);
    if (q.t === 'choice') return (q.sub ? '<div class="guide" style="margin:0 0 6px">' + q.sub + '</div>' : '') +
      '<div class="prompt' + (q.big ? ' big' : '') + (q.en ? ' en' : '') + '">' + q.prompt + '</div>' +
      '<div class="opts' + (q.num ? ' num' : '') + '">' + q.opts.map(function (o, i) { return '<button class="opt' + (q.optEn ? ' en' : '') + '" data-i="' + i + '"><span class="ot">' + o + '</span></button>'; }).join('') + '</div>';
    if (q.t === 'multi') return '<div class="guide" style="margin:0 0 6px">' + q.sub + '</div><div class="prompt big">' + q.prompt + '</div>' +
      '<div class="opts">' + q.opts.map(function (o, i) { return '<button class="opt en" data-i="' + i + '" aria-pressed="false">' + E(o) + '</button>'; }).join('') + '</div>' +
      '<div class="nextbar"><button class="btn" id="mok" disabled>골랐어요 · 확인</button></div>';
    if (q.t === 'pick') return '<div class="prompt en">' + E(q.pre) + '<span class="blank" id="blank">?</span>' + E(q.post) + '</div>' +
      '<div class="opts two">' + q.opts.map(function (o, i) { return '<button class="opt en" data-i="' + i + '">' + E(o) + '</button>'; }).join('') + '</div>';
    if (q.t === 'gate') return gateHTML(q);
    if (q.t === 'tf') return '<div class="prompt en">' + E(q.s) + '</div><div class="opts two"><button class="opt tfbtn" data-v="1">T</button><button class="opt tfbtn" data-v="0">F</button></div>';
    if (q.t === 'verb') return '<div class="prompt en">' + E(q.s).replace('___', '<span class="blank" id="blank">&nbsp;</span>') + ' <span class="verbhint">(' + E(q.v) + ')</span></div>' +
      '<form class="typein" id="vf"><input id="vin" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="' + E(q.ph || '알맞은 형태로 쓰기') + '" aria-label="답 입력"><button class="btn" type="submit">확인</button></form>';
    if (q.t === 'error') return '<div class="prompt en">' + q.parts.map(function (p) {
      return p.mk == null ? E(p.x) : '<button class="mark" data-m="' + p.mk + '"><sup>' + CIRC[p.mk] + '</sup>' + E(p.x) + '</button>'; }).join('') + '</div>';
    if (q.t === 'hunt') return '<div class="huntbar"><b>' + E(q.label) + ' 틀린 곳 ' + q.need + '개</b><span id="hcnt">0 / ' + q.need + '</span></div>' +
      '<div class="guide" style="margin:0 0 6px">어법·어휘가 틀린 낱말을 <b>' + q.need + '개</b> 눌러 고르세요. 다시 누르면 취소돼요. 다 고르면 확인 → 고쳐 쓰기.</div>' +
      '<div class="prompt en para hunt" id="hpara">' + q.toks.map(function (w, i) { return '<button class="hw" data-h="' + i + '">' + E(w.x) + '</button>'; }).join(' ') + '</div>' +
      '<div id="hfix"></div><div class="nextbar"><button class="btn" id="hchk" disabled>확인</button></div>';
    if (q.t === 'insert') return '<div class="given"><span class="eyebrow">주어진 문장</span><span class="en">' + E(q.given) + '</span></div>' +
      '<div class="prompt en para">' + q.rest.map(function (l, j) { return E(l) + ' <button class="mark gap" data-m="' + j + '">' + CIRC[j] + '</button> '; }).join('') + '</div>';
    if (q.t === 'odd') return '<div class="prompt en para">' + q.lines.map(function (l, j) {
      return '<button class="sent" data-m="' + j + '"><sup>' + CIRC[j] + '</sup>' + E(l) + '</button>'; }).join(' ') + '</div>';
    if (q.t === 'order') return ordBar(q) + (q.kosum ? '<div class="flowtag ko1"><b>이야기 흐름 순서 맞추기</b> 한국말 카드를 글의 흐름대로 눌러요.</div>' : q.ko ? '<div class="flowtag ko1"><b>① 우리말로 내용 흐름 먼저</b> 해석을 꼼꼼히 읽고, 글의 내용이 이어지는 순서대로 눌러요.</div>'
        : q.afterKo ? '<div class="flowtag en2"><b>② 이제 영어 문장 순서</b> 방금 잡은 흐름대로 영어 문장을 배열해요.</div>' : '') +
      (q.tries3 && q.phase === 'review' ? '' : '<div class="guide" style="margin:0">누른 순서대로 아래에 쌓여요. 잘못 놓았으면 다시 눌러 빼세요.</div>') +
      '<div class="tray lines" id="tray"></div><div class="pool lines" id="pool">' + q.pool.map(function (j) { return '<button class="chip' + (q.ko ? ' kochip' : ' en') + '" data-j="' + j + '">' + E(q.lines[j]) + '</button>'; }).join('') + '</div>' +
      (q.tries3 ? '<div id="omsg"></div>' : '') +
      (q.tries3 && q.phase === 'review' ? '<div class="nextbar"><button class="btn" id="ore" disabled>다시 한 판 도전 (3번)</button></div><button id="chk" hidden></button>' : '<div class="nextbar"><button class="btn" id="chk" disabled>확인</button></div>');
    if (q.t === 'scramble' && q.gap) return '<div class="prompt"><span class="ko">우리말</span>' + E(q.ko) + '</div>' +
      '<div class="gapline en">' + E(q.pre) + ' <span class="tray inline" id="tray"></span> ' + E(q.post) + '</div><div class="pool" id="pool">' + q.pool.map(function (j) { return '<button class="chip en" data-j="' + j + '">' + E(q.toks[j]) + '</button>'; }).join('') + '</div>' +
      '<div class="nextbar"><button class="btn" id="chk" disabled>확인</button></div>';
    if (q.t === 'scramble') return '<div class="prompt"><span class="ko">우리말</span>' + E(q.ko) + '</div>' +
      '<div class="tray" id="tray"></div><div class="pool" id="pool">' + q.pool.map(function (j) { return '<button class="chip en" data-j="' + j + '">' + E(q.toks[j]) + '</button>'; }).join('') + '</div>' +
      (q.punct ? '<div class="note">문장 끝 부호 <b>' + E(q.punct) + '</b> 는 자동으로 붙어요.</div>' : '') +
      '<div class="nextbar"><button class="btn" id="chk" disabled>확인</button></div>';
    return '';
  }

  /* 11/10 빠르게 누르다 잘못 채점되는 일 막기
     - 문제가 뜬 직후 0.35초, 답한 직후 '다음' 0.5초는 누름을 무시(두 번 누름·Enter 두 번이 다음 문제로 넘어가는 것 방지)
     - P.confirmPick(동아 윤정미 중1 문법): 보기를 누르면 '선택'만 되고(다시 고르기 가능), 아래 '확인'을 눌러야 채점 */
  var QSHOWN = 0, ANSAT = 0;
  function confirmTap(card, sel, b, grade) {
    return function () {
      if (RS.answered || Date.now() - QSHOWN < 350) return;
      if (!P.confirmPick) { grade(); return; }
      card.querySelectorAll(sel).forEach(function (x) { x.classList.toggle('picked', x === b); x.setAttribute('aria-pressed', x === b); });
      var bar = $('#okbar');
      if (!bar) { bar = document.createElement('div'); bar.className = 'nextbar'; bar.id = 'okbar'; bar.innerHTML = '<button class="btn" id="okb">확인</button>'; card.appendChild(bar); }
      var okb = $('#okb'); okb.disabled = false;
      okb.onclick = function () { if (RS.answered) return; okb.disabled = true; bar.remove(); card.querySelectorAll(sel).forEach(function (x) { x.classList.remove('picked'); }); grade(); };
      okb.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    };
  }
  function bindQ(q) {
    var card = $('#qcard'); QSHOWN = Date.now();
    if (q.t === 'note') { var nk = $('#nok'); nk.onclick = function () { if (RS.answered) return; RS.answered = true; RS.c += 1; saveRun(); next(); }; return; }
    if (q.t === 'choice' || q.t === 'pick') card.querySelectorAll('.opt').forEach(function (b) { b.onclick = confirmTap(card, '.opt', b, function () {
      var o = q.opts[+b.dataset.i], ok = o === q.ans;
      if (q.retry && !ok && !q.tried) { /* 12/17 해설 보기 전에 한 번 더: 첫 답은 그대로 점수 */ q.tried = 1; b.classList.add('wrong'); b.disabled = true; saveRun();
        $('#fb').innerHTML = '<div class="feedback bad" role="status"><b class="tag">아쉬워요</b><div class="answer-line">정답은 아직 비밀! 해설 보기 전에 <b>한 번 더</b> 풀어 보세요. (점수는 처음 답으로 기록돼요)</div></div>'; QSHOWN = Date.now(); return; }
      var first = !q.tried; if (q.retry && q.tried) ok = false;
      card.querySelectorAll('.opt').forEach(function (x) { x.disabled = true; if (q.opts[+x.dataset.i] === q.ans) x.classList.add('right'); });
      if (o !== q.ans) b.classList.add('wrong');
      var bl = $('#blank');
      if (bl && (q.t === 'pick' || q.fill)) { if (q.t === 'pick') bl.textContent = q.ans; else bl.innerHTML = q.fill; bl.classList.add('ok'); }
      var second = q.retry && q.tried ? (o === q.ans ? '두 번째에 맞혔어요 → <b>실수</b>였을 가능성이 커요.' : '두 번째도 틀렸어요 → 해설을 천천히 읽어요.') : '';
      answer(ok, q.ex, second);
      if (q.retry && !first) whyPick(q);
    }); });
    if (q.t === 'multi') {
      var mok = $('#mok');
      card.querySelectorAll('.opt').forEach(function (b) { b.onclick = function () {
        if (RS.answered || Date.now() - QSHOWN < 350) return;
        var on = b.classList.toggle('picked'); b.setAttribute('aria-pressed', on);
        mok.disabled = !card.querySelector('.opt.picked');
      }; });
      mok.onclick = function () {
        if (RS.answered || mok.disabled) return;
        var pk = [].slice.call(card.querySelectorAll('.opt.picked')).map(function (x) { return q.opts[+x.dataset.i]; });
        var miss = q.ans.filter(function (a) { return pk.indexOf(a) < 0; }), extra = pk.filter(function (a) { return q.ans.indexOf(a) < 0; });
        var ok = !miss.length && !extra.length;
        card.querySelectorAll('.opt').forEach(function (x) { var o = q.opts[+x.dataset.i]; x.disabled = true; x.classList.remove('picked');
          if (q.ans.indexOf(o) >= 0) x.classList.add('right'); else if (pk.indexOf(o) >= 0) x.classList.add('wrong'); });
        mok.parentNode.remove();
        answer(ok, q.ex, '정답(' + q.ans.length + '개): <b class="en">' + E(q.ans.join(', ')) + '</b>' + (ok ? '' : (miss.length ? '<br>놓친 것: <span class="en">' + E(miss.join(', ')) + '</span>' : '') + (extra.length ? '<br>잘못 고른 것: <span class="en">' + E(extra.join(', ')) + '</span>' : '')));
      };
    }
    if (q.t === 'tf') card.querySelectorAll('.opt').forEach(function (b) { b.onclick = confirmTap(card, '.opt', b, function () {
      var v = b.dataset.v === '1', ok = v === q.ans;
      card.querySelectorAll('.opt').forEach(function (x) { x.disabled = true; if ((x.dataset.v === '1') === q.ans) x.classList.add('right'); });
      if (!ok) b.classList.add('wrong');
      answer(ok, q.ex);
    }); });
    if (q.t === 'verb') {
      var inp = $('#vin'); inp.focus({ preventScroll: true });
      $('#vf').addEventListener('submit', function (e) {
        e.preventDefault(); if (RS.answered) return;
        var v = norm(inp.value); if (!v) { inp.focus(); return; }
        var ok = q.a.some(function (a) { return norm(a) === v; });
        inp.disabled = true; inp.classList.add(ok ? 'right' : 'wrong'); this.querySelector('button').disabled = true;
        var bl = $('#blank'); bl.textContent = q.a[0]; bl.classList.add('ok');
        answer(ok, q.ex, ok ? '' : '정답: <b class="en">' + E(q.a.map(function (x) { return x.replace(/\.$/, ''); }).filter(function (x, i, A) { return A.indexOf(x) === i; }).join(' / ')) + '</b>');
      });
    }
    if (q.t === 'error') card.querySelectorAll('.mark').forEach(function (b) { b.onclick = confirmTap(card, '.mark', b, function () {
      if (RS.answered) return;
      var m = +b.dataset.m, ok = m === q.w;
      card.querySelectorAll('.mark').forEach(function (x) { x.disabled = true; if (+x.dataset.m === q.w) x.classList.add('right'); });
      if (!ok) b.classList.add('wrong');
      var wrongTxt = q.parts.filter(function (p) { return p.mk === q.w; })[0].x;
      answer(ok, q.ex, (ok ? '' : '틀린 곳은 <b>' + CIRC[q.w] + '</b> · ') + '<span class="en">' + E(wrongTxt) + ' → <span class="fix">' + E(q.fix) + '</span></span>');
    }); });
    if (q.t === 'gate') gateBind(q, card);
    if (q.t === 'fixs') fixsBind(q, card);
    if (q.t === 'hunt') {
      var sel = [], hchk = $('#hchk'), hcnt = $('#hcnt'), phase = 1;
      card.querySelectorAll('.hw').forEach(function (b) { b.onclick = function () {
        if (phase !== 1 || RS.answered) return;
        var i = +b.dataset.h, k = sel.indexOf(i);
        if (k >= 0) sel.splice(k, 1); else if (sel.length < q.need) sel.push(i); else return;
        b.classList.toggle('on', k < 0); hcnt.textContent = sel.length + ' / ' + q.need; hchk.disabled = sel.length !== q.need;
      }; });
      hchk.onclick = function () {
        if (phase === 1) {
          phase = 2; var found = 0;
          card.querySelectorAll('.hw').forEach(function (b) { var w = q.toks[+b.dataset.h], on = sel.indexOf(+b.dataset.h) >= 0; b.disabled = true;
            if (w.e != null) { b.classList.add(on ? 'right' : 'miss'); b.insertAdjacentHTML('afterbegin', '<sup>' + (w.e + 1) + '</sup>'); if (on) found++; } else if (on) b.classList.add('wrong'); });
          q.found = found;
          $('#hfix').innerHTML = '<div class="hfixh">찾은 곳 <b>' + found + ' / ' + q.need + '</b> · 이제 ' + q.need + '곳을 모두 바르게 고쳐 쓰세요' + (found < q.need ? ' (주황색은 놓친 곳)' : '') + '</div>' +
            q.errs.map(function (e, j) { return '<label class="hfix"><span class="no">' + (j + 1) + '</span><span class="en wr">' + E(e.no) + '</span> → <input class="en" data-f="' + j + '" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="고쳐 쓰기"></label>'; }).join('');
          hcnt.textContent = '찾기 ' + found + '/' + q.need; hchk.textContent = '채점하기'; hchk.disabled = false;
          var f0 = card.querySelector('[data-f]'); if (f0) f0.focus({ preventScroll: true });
          return;
        }
        if (RS.answered) return;
        var fixed = 0, lines = [];
        q.errs.forEach(function (e, j) { var inp = card.querySelector('[data-f="' + j + '"]'), ok1 = norm(inp.value).replace(/[.,!?]+$/, '') === norm(e.ok); inp.disabled = true; inp.classList.add(ok1 ? 'right' : 'wrong'); if (ok1) fixed++;
          lines.push((j + 1) + ') ' + e.no + ' → ' + e.ok + (e.why ? '  · ' + e.why : '') + (ok1 ? '' : '  ✗ 내 답: ' + (inp.value.trim() || '(안 씀)'))); });
        q.got = q.found + fixed; hchk.hidden = true;
        answer(q.got === q.n, lines.join('\n') + (q.ex ? '\n' + q.ex : ''), '찾기 <b>' + q.found + '/' + q.need + '</b> · 고치기 <b>' + fixed + '/' + q.need + '</b> → <b>' + q.got + '/' + q.n + '점</b>' +
          '<details class="hfull"><summary>바르게 고친 본문</summary><p class="en">' + E(filled('hunt', q)) + '</p></details>');
      };
    }
    if (q.t === 'insert' || q.t === 'odd') card.querySelectorAll('[data-m]').forEach(function (b) { b.onclick = function () {
      if (RS.answered) return;
      var m = +b.dataset.m, ok = m === q.ans;
      card.querySelectorAll('[data-m]').forEach(function (x) { x.disabled = true; if (+x.dataset.m === q.ans) x.classList.add('right'); });
      if (!ok) b.classList.add('wrong');
      if (q.t === 'insert') {
        var g = card.querySelector('.mark[data-m="' + q.ans + '"]');
        g.insertAdjacentHTML('afterend', ' <span class="inserted en">' + E(q.given) + '</span>');
      }
      answer(ok, q.ex, ok ? '' : '정답: <b>' + CIRC[q.ans] + '</b>');
    }; });
    if (q.t === 'order' || q.t === 'scramble') {
      var picked = [], tray = $('#tray'), pool = $('#pool'), chk = $('#chk'), lines = q.t === 'order';
      var label = function (j) { return lines ? q.lines[j] : q.toks[j]; };
      var draw = function () {
        tray.innerHTML = picked.map(function (j, k) { return '<button class="chip in' + (q.ko ? ' kochip' : ' en') + '" data-k="' + k + '">' + (lines ? '<span class="n">' + (k + 1) + '</span>' : '') + E(label(j)) + '</button>'; }).join('') +
          (!lines && q.punct && picked.length ? '<span class="punct">' + E(q.punct) + '</span>' : '');
        pool.querySelectorAll('.chip').forEach(function (c) { var u = picked.indexOf(+c.dataset.j) >= 0; c.classList.toggle('used', u); c.disabled = u || (q.need && picked.length >= q.need); });
        chk.disabled = picked.length !== (q.need || q.pool.length);
        tray.querySelectorAll('.chip').forEach(function (c) { c.onclick = function () { if (RS.answered) return; picked.splice(+c.dataset.k, 1); draw(); }; });
      };
      var redrawQ = function () { card.innerHTML = qHTML(q) + '<div id="fb"></div>'; bindQ(q); card.scrollIntoView({ block: 'start', behavior: 'smooth' }); };
      if (lines && q.tries3 && q.phase === 'review') {
        pool.querySelectorAll('.chip').forEach(function (c) { c.onclick = function () {
          if (RS.answered || c.disabled) return;
          if (+c.dataset.j !== picked.length) { c.classList.add('wrong'); setTimeout(function () { c.classList.remove('wrong'); }, 700); return; }
          picked.push(+c.dataset.j); draw(); tray.querySelectorAll('.chip').forEach(function (x) { x.onclick = null; });
          if (picked.length === q.pool.length) { var re = $('#ore'); re.disabled = false; re.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
        }; });
        $('#ore').onclick = function () { q.phase = 'play'; q.round++; q.att = 0; q.pool = shuffleDiff(q.pool); saveRun(); redrawQ(); };
        draw(); tray.querySelectorAll('.chip').forEach(function (x) { x.onclick = null; });
        return;
      }
      pool.querySelectorAll('.chip').forEach(function (c) { c.onclick = function () { if (RS.answered) return; picked.push(+c.dataset.j); draw(); }; });
      draw();
      chk.onclick = function () {
        if (RS.answered) return;
        var ok, extra;
        if (lines && q.tries3) {
          ok = picked.every(function (j, k) { return j === k; });
          if (!ok) {
            q.att++;
            if (q.att < 3) { q.pool = shuffleDiff(q.pool); saveRun(); redrawQ(); var om = $('#omsg'); om.className = 'gmsg bad'; om.innerHTML = '<b>0점</b> · 틀린 곳이 있어요. 어디인지는 비밀! 처음부터 다시 놓아 보세요. (남은 도전 ' + (3 - q.att) + '번)'; return; }
            q.phase = 'review'; saveRun(); redrawQ(); return;
          }
          tray.classList.add('right'); chk.hidden = true; tray.querySelectorAll('.chip').forEach(function (c) { c.disabled = true; });
          var first = q.round === 1;
          answer(first, q.ex || '', '<b>100점! 통과</b> · ' + (first ? (q.att + 1) + '번째 도전에 통과했어요.' : q.round + '라운드 만에 통과했어요. (처음 3번 안에 못 해서 오답으로 남아요)'));
          return;
        }
        if (lines) { ok = picked.every(function (j, k) { return j === k; }); extra = ok ? '' : '<b>바른 순서</b><ol style="margin:4px 0 0;padding-left:1.3em">' + q.lines.map(function (l, i) { return '<li' + (q.ko ? '' : ' class="en"') + '>' + E(l) + (q.ko && q.en ? '<br><small class="en" style="color:var(--muted)">' + E(q.en[i]) + '</small>' : '') + '</li>'; }).join('') + '</ol>'; }
        else { var built = picked.map(function (j) { return q.toks[j]; }).join(' ') + q.punct; ok = norm(built) === norm(q.ans); extra = ok ? '' : q.gap ? '정답: <span class="en">' + E(q.pre) + ' <b>' + E(q.ans) + '</b> ' + E(q.post) + '</span>' : '정답: <b class="en">' + E(q.ans) + '</b>'; }
        tray.classList.add(ok ? 'right' : 'wrong'); chk.hidden = true;
        tray.querySelectorAll('.chip').forEach(function (c) { c.disabled = true; });
        answer(ok, q.ex || '', extra);
      };
    }
  }

  function hl(l) { if (!l[2]) return E(l[0]); var i = l[0].toLowerCase().indexOf(String(l[2]).toLowerCase()); return i < 0 ? E(l[0]) : E(l[0].slice(0, i)) + '<b>' + E(l[0].slice(i, i + l[2].length)) + '</b>' + E(l[0].slice(i + l[2].length)); }
  function evLines(ls) { return ls.map(function (l) { return '<div class="ev-l"><span class="en">' + hl(l) + '</span><span class="ko">' + E(l[1]) + '</span></div>'; }).join(''); }
  function evHTML(q) {
    var h = '';
    if (q.flow) h += '<div class="ev"><div class="ev-h">글의 전개</div><ol class="flow">' + q.flow.map(function (f, i) {
      return '<li' + (i === q.flowOn ? ' class="on"' : '') + '>' + E(f) + (i === q.flowOn ? ' <small>← 주어진 문장</small>' : '') + '</li>'; }).join('') + '</ol></div>';
    if (q.per) h += '<div class="ev"><div class="ev-h">선택지 해설</div>' + q.per.map(function (p, i) {
      return '<div class="per-i' + (i === 0 ? ' ans' : '') + '"><div class="per-o"><b>' + (i === 0 ? '✓ 정답' : '✗') + '</b> <span' + (/[a-z]/i.test(p.o) ? ' class="en"' : '') + '>' + E(strip(p.o)) + '</span></div>' +
        (p.ko ? '<div class="per-ko">' + E(p.ko) + '</div>' : '') + (p.note ? '<div class="per-note">' + E(p.note) + '</div>' : '') +
        (p.ev.length ? '<div class="per-ev"><span class="ev-tag">근거</span>' + evLines(p.ev) + '</div>' : '') + '</div>';
    }).join('') + '</div>';
    else if (q.ev && q.ev.length) h += '<div class="ev"><div class="ev-h">' + E(q.evLabel || '근거 문장') + '</div>' + evLines(q.ev) + '</div>';
    return h;
  }
  function answer(ok, ex, extra) {
    if (RS.answered) return; RS.answered = true;
    var q = RS.qs[RS.qi];
    RS.c += q.n ? (q.got || 0) : ok ? 1 : 0; if (!ok) RS.wrong.push(q); /* 틀린 곳 찾기(hunt)는 찾기·고치기 한 곳당 1점 */
    var ne = null; try { ne = !ok ? noteAdd(q, 'wrong') : RS.practice === '오답 노트' ? noteAdd(q, 'ok') : noteEntry(q); } catch (e) {}
    if (RS.practice === '오답 노트') { var ndy = noteDay(); ndy.n++; if (ok) ndy.c++; save(); }
    if (ok && RS.practice && RS.practice !== '오답 학습') { try { var fd = DX(q.dayIdx != null ? q.dayIdx : RS.di); if (fd.test) throw 0; var fs = DS(fd.id); var fq = Object.assign({ stepTitle: curStepTitle() }, q); fs.fixed = fs.fixed || {}; fs.fixed[noteId(fq, fd)] = 1; fs.fixed[pairId(fq, fd)] = 1; save(); } catch (e) {} } /* 다시 풀기·보충·노트에서 다시 맞힌 문제 */
    if (RS.practice === '오답 학습') {
      if (!ok && RS.qi < RS.base) RS.fw = (RS.fw || 0) + 1;
      if (!ok) RS.qs.push(reshuffle(q));
      DS(DX(RS.di).id).review = { qs: RS.qs, qi: RS.qi + 1, c: RS.c, base: RS.base, fw: RS.fw || 0 }; save();
      if (ok && RS.qi === RS.qs.length - 1) markReviewDone(DX(RS.di), { n: RS.base, tries: RS.qs.length, at: Date.now(), first: RS.base - (RS.fw || 0) }, RS.base + '개 중 ' + (RS.base - (RS.fw || 0)) + '개 한 번에'); /* 마지막 문제를 맞힌 순간 완료 (마치기 버튼을 안 눌러도) */
    }
    saveRun();
    var last = RS.qi === RS.qs.length - 1;
    var fb = '<div class="feedback ' + (ok ? 'ok' : 'bad') + '" role="status"><b class="tag">' + (ok ? '정답!' : '아쉬워요') + '</b>' +
      (extra ? '<div class="answer-line">' + extra + '</div>' : '') + (ex ? '<div class="answer-line">' + E(ex) + '</div>' : '') + evHTML(q) + '</div>' +
      (!noteOk(q.stepTitle || (DX(RS.di).steps[RS.si] || {}).title) ? (ok ? '' : '<div class="notebar"><span>해설과 핵심 문장을 노트에 정리해 두세요. (오답 노트에는 어휘만 모여요)</span></div>') : ok ? '<div class="notebar"><button type="button" class="conf' + (ne && ne.conf ? ' on' : '') + '" id="conf" aria-pressed="' + !!(ne && ne.conf) + '">' + (ne && ne.conf ? '★ 헷갈려요 (오답 노트에 담김)' : '☆ 헷갈려요') + '</button><span>확신이 없었다면 눌러 두세요.</span></div>'
        : '<div class="notebar"><span class="in">📌 오답 노트에 담겼어요</span></div>') +
      '<div class="nextbar"><button class="btn" id="nx">' + (last ? (RS.practice === '오답 학습' ? '오답 학습 마치기' : '이 단계 마치기') : (RS.practice === '오답 학습' && !ok ? '다음 문제 (이 문제는 뒤에 다시 나와요)' : '다음 문제')) + '</button></div>';
    $('#fb').innerHTML = fb;
    var cf = $('#conf'); if (cf) cf.onclick = function () {
      var on = cf.classList.toggle('on'); if (on) noteAdd(q, 'conf'); else noteUnconf(q);
      cf.setAttribute('aria-pressed', on); cf.textContent = on ? '★ 헷갈려요 (오답 노트에 담김)' : '☆ 헷갈려요';
    };
    ANSAT = Date.now();
    var nx = $('#nx'); nx.onclick = function () { if (Date.now() - ANSAT < 500) return; next(); }; nx.focus({ preventScroll: true });
    nx.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  }

  function TOT() { return RS.qs.reduce(function (n, q) { return n + (q.n || 1); }, 0); }
  function next() {
    RS.answered = false;
    if (RS.qi < RS.qs.length - 1) { RS.qi++; render(); return; }
    finishStep();
  }

  function finishStep() {
    RS.answered = false;
    if (!RS.practice) {
      var d = DX(RS.di), st = DS(d.id), step = d.steps[RS.si];
      st.scores[RS.si] = [RS.c, TOT()];
      st.wrong[RS.si] = RS.wrong.map(function (q) { var c = JSON.parse(JSON.stringify(q)); c.stepTitle = step.title; c.guide = step.guide; return c; });
      st.run = null;
      if (dayProgress(d).finished && !st.finished) st.finished = Date.now();
      save();
      var wn = step.type === 'mc' && /실전/.test(step.title) && TOT() > 1 ? RS.wrong.map(function (q) { var m = /^\s*(\d+)\s*\./.exec(strip(q.prompt || '')); return m ? m[1] : ''; }).filter(String) : [];
      report(dayProgress(d).finished ? 'DAY 완료' : '단계 완료', d, { step: (RS.si + 1) + '. ' + step.title + (wn.length ? ' · 틀림 ' + wn.join('·') + '번' : ''), stepScore: RS.c + '/' + TOT() }); /* 리포트: 장문 몇 번 틀렸는지 */
    } else if (RS.practice === '오답 노트') {
      var nd = DX(RS.di); if (!nd.test) report('오답 노트', nd, { step: '오답 노트 ' + noteKeyName(RS.noteKey), stepScore: RS.c + '/' + TOT() });
    } else if (RS.practice !== '오답 학습') {
      var dx = DX(RS.di), sx = DS(dx.id); sx.extra = sx.extra || {}; (sx.extra[RS.si] = sx.extra[RS.si] || []).push({ c: RS.c, t: TOT(), at: Date.now() }); save();
      report(RS.practice === '보충 연습' ? '보충 연습' : RS.practice, dx, { step: (RS.si + 1) + '. ' + dx.steps[RS.si].title, stepScore: RS.c + '/' + TOT() });
    } else if (RS.practice === '오답 학습') {
      markReviewDone(DX(RS.di), { n: RS.base, tries: RS.qs.length, at: Date.now(), first: RS.base - (RS.fw || 0) }, RS.base + '개 중 ' + (RS.base - (RS.fw || 0)) + '개 한 번에');
    }
    RS.phase = 'summary'; render();
  }

  function summaryHTML() {
    var d = DX(RS.di), step = d.steps[RS.si], g = dayProgress(d);
    if (RS.practice === '오답 학습') return '<div class="card pop stack" style="gap:10px"><div class="eyebrow">오답 학습 끝</div>' +
      '<div class="score">' + RS.base + '<small>개 모두 맞혔어요</small></div><p class="note" style="margin:0">한 번에 맞힌 문제 ' + (RS.base - (RS.fw || 0)) + '개 · 총 ' + RS.qs.length + '번 풀었어요. 이제 선생님께 결과를 보낼 수 있어요.</p>' +
      '<div class="nextbar"><button class="btn plank" id="back">결과 보내러 가기</button></div></div>';
    var h = '<div class="card pop stack" style="gap:10px"><div class="eyebrow">' + E(step.title) + ' 끝' + (RS.practice ? ' · 점수에 안 들어가요' : '') + '</div>' +
      '<div class="score">' + RS.c + '<small> / ' + TOT() + '</small></div>';
    if (RS.wrong.length) h += '<div><div class="note" style="margin-bottom:4px">틀린 문제</div><ul class="wronglist">' + RS.wrong.map(function (q) { return '<li class="en">' + E(q.key) + '</li>'; }).join('') + '</ul></div>';
    h += '<div class="nextbar">';
    if (RS.practice) h += '<button class="btn ghost" id="again">한 번 더</button><button class="btn" id="back">돌아가기</button>';
    if (!RS.practice && g.finished) h = h.replace('<div class="nextbar">', '<p class="dayscore">DAY 풀이 점수 <b>' + pctOf(g.c, g.t) + '점</b> (' + g.c + '/' + g.t + ')' + (wrongCount(d) ? ' · 이제 틀린 ' + wrongCount(d) + '문제를 다시 풀어요' : '') + '</p><div class="nextbar">');
    if (RS.practice) {} else if (g.finished && wrongCount(d)) h += '<button class="btn plank" id="toreview">마지막 단계: 오답 학습 (' + wrongCount(d) + '개)</button>';
    else if (g.finished) h += '<button class="btn plank" id="tores">다 건넜어요! 결과 보기</button>';
    else h += '<button class="btn" id="tonext">다음 단계: ' + E(d.steps[g.next].title) + '</button>';
    return h + '</div></div>';
  }
  function bindSummary() {
    var di = RS.di, si = RS.si, pr = RS.practice, nk = RS.noteKey, b;
    if ((b = $('#tores'))) b.onclick = function () { result(di); };
    if ((b = $('#toreview'))) b.onclick = function () { retryWrong(di); };
    if ((b = $('#tonext'))) b.onclick = function () { startStep(di, dayProgress(P.days[di]).next); };
    if ((b = $('#back'))) b.onclick = function () { pr === '오답 학습' || (pr === '보충 연습' && dayProgress(P.days[di]).finished && !needReview(P.days[di])) ? result(di) : home(pr === '유형별 연습' ? 'types' : 'today'); };
    if ((b = $('#again'))) b.onclick = function () { pr === '오답 노트' ? startNote(nk) : startFree(di, si, pr); };
  }

  /* ---------- 결과 · 문자 ---------- */
  function message(d) {
    var st = DS(d.id), g = dayProgress(d), mins = st.started && st.finished ? Math.max(1, Math.round((st.finished - st.started) / 60000)) : null;
    var hs = hist(d), lines = ['[' + P.unit + ' ' + P.title + '] ' + d.name + ' 완료' + (hs.length ? ' (' + attemptNo(d) + '회차)' : ''), '이름: ' + S.name, '풀이 점수: ' + g.c + '/' + g.t + ' (' + pctOf(g.c, g.t) + '점)'];
    lines.push(d.steps.map(function (s, i) { var sc = st.scores[i]; return stepShort(s) + ' ' + sc[0] + '/' + sc[1]; }).join(', '));
    var w = [];
    d.steps.forEach(function (s, i) { var ws = st.wrong[i] || []; if (ws.length) w.push(stepShort(s) + '(' + ws.map(function (q) { return q.key; }).join(', ') + ')'); });
    lines.push(w.length ? '틀린 것: ' + w.join(' / ') : '틀린 것: 없음');
    if (w.length) lines.push(st.reviewDone ? '오답 학습 완료: ' + revText(st.reviewDone) : '오답 학습: 아직 안 함');
    if (weakList(d).length) lines.push('약한 유형: ' + weakText(d));
    if (hs.length) lines.push('이전 기록: ' + hs.map(histLine).join(' / '));
    lines.push((st.finished ? fmtTime(st.finished) : '') + (mins ? ' · ' + mins + '분 걸림' : '') + ' · 확인 코드 ' + checkCode(d));
    return lines.join('\n');
  }
  /* 확인 코드: 이름·단원·점수·완료 시각으로 만든 4자리. 점수를 고친 캡처는 코드가 맞지 않는다 */
  function checkCode(d) {
    var st = DS(d.id), str = [S.name, P.id, d.id, d.steps.map(function (_, i) { return (st.scores[i] || []).join('-'); }).join(','), st.finished || 0, st.reviewDone ? st.reviewDone.n + '-' + st.reviewDone.first : 0, (st.history || []).map(function (h) { return h.c + '/' + h.t + '@' + h.finished; }).join(';')].join('|'), h = 2166136261;
    for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
    var A = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', out = '';
    for (var k = 0; k < 4; k++) { out += A[h % A.length]; h = Math.floor(h / A.length); }
    return out;
  }
  /* 기록 코드: 이 단원에서 끝낸 모든 회차(날짜·점수·오답 학습)를 결과 메시지에 담는다.
     카톡 안 화면처럼 기록이 지워지는 곳에서도, 내가 보낸 결과 메시지를 붙여 넣으면 도장·달력이 되살아난다 */
  function b64e(str) { return btoa(unescape(encodeURIComponent(str))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function b64d(str) { str = str.replace(/-/g, '+').replace(/_/g, '/'); while (str.length % 4) str += '='; return decodeURIComponent(escape(atob(str))); }
  function fnv(str) { var h = 2166136261; for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; } return h.toString(36); }
  function recordCode() {
    var a = [];
    P.days.forEach(function (d, di) {
      hist(d).forEach(function (h) { if (h.finished) a.push([di, h.c, h.t, Math.round(h.finished / 60000), h.review ? h.review.n : 0, h.review && h.review.first != null ? h.review.first : -1]); });
      var st = DS(d.id), g = dayProgress(d);
      if (st.finished && g.finished) a.push([di, g.c, g.t, Math.round(st.finished / 60000), st.reviewDone ? st.reviewDone.n : 0, st.reviewDone && st.reviewDone.first != null ? st.reviewDone.first : -1]);
    });
    var body = JSON.stringify({ u: P.id, n: S.name, a: a });
    return 'R1' + fnv(body) + '.' + b64e(body);
  }
  function restoreFrom(text) {
    var m = /R1([0-9a-z]+)\.([A-Za-z0-9_-]+)/.exec(String(text || '').replace(/\s+/g, ''));
    if (!m) return { err: '기록 코드를 찾지 못했어요. 카톡에 보낸 결과 메시지를 통째로 복사해서 붙여 넣어 주세요.' };
    var body; try { body = b64d(m[2]); } catch (e) { return { err: '기록 코드가 잘렸어요. 메시지를 처음부터 끝까지 다시 복사해 주세요.' }; }
    if (fnv(body) !== m[1]) return { err: '기록 코드가 잘렸거나 바뀌었어요. 메시지를 다시 복사해 주세요.' };
    var o; try { o = JSON.parse(body); } catch (e) { return { err: '기록 코드를 읽지 못했어요.' }; }
    if (o.u !== P.id) return { err: '다른 단원의 결과예요. 이 단원(' + P.unit + ')에서 보낸 결과를 붙여 넣어 주세요.' };
    var added = 0;
    (o.a || []).forEach(function (x) {
      var d = P.days[x[0]]; if (!d) return;
      var st = DS(d.id), t = x[3] * 60000, hs = st.history || (st.history = []);
      var dup = hs.some(function (h) { return Math.round((h.finished || 0) / 60000) === x[3]; }) || (st.finished && Math.round(st.finished / 60000) === x[3]);
      if (dup) return;
      hs.push({ c: x[1], t: x[2], pct: pctOf(x[1], x[2]), started: null, finished: t, review: x[4] ? { n: x[4], first: x[5] >= 0 ? x[5] : null, tries: x[4] } : null, restored: true });
      hs.sort(function (p, q) { return p.finished - q.finished; });
      added++;
    });
    if (!S.name && o.n) S.name = o.n;
    save();
    return { added: added, name: o.n };
  }
  function smsHref(body) {
    var num = String(P.teacherPhone || '').replace(/[^0-9+]/g, '');
    var ios = /iPhone|iPad|iPod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    return 'sms:' + num + (ios ? '&' : '?') + 'body=' + encodeURIComponent(body);
  }
  function pctOf(c, t) { return t ? Math.round(c / t * 100) : 0; }
  function hist(d) { return DS(d.id).history || []; }
  function prevDone(d) { return dayState(d) === 'wait' && hist(d).some(function (x) { return x.restored; }); } /* 다른 기기·예전 기록으로 끝낸 DAY */
  function attemptNo(d) { return hist(d).length + 1; }
  function revText(rv) {
    if (rv.first == null) return rv.n + '개 모두 맞힘 (' + rv.tries + '번 풀이)';
    return '최종 100점 · ' + rv.n + '개 중 ' + rv.first + '개 한 번에 맞힘' + (rv.n > rv.first ? ' · ' + (rv.n - rv.first) + '개 재도전' : '');
  }
  function histLine(h, i) { return (i + 1) + '회차 ' + h.pct + '점 (' + h.c + '/' + h.t + (h.finished ? ', ' + fmtTime(h.finished) : '') + (h.review ? ', 오답 ' + h.review.n + '개 중 ' + (h.review.first != null ? h.review.first + '개 한 번에' : '모두 맞힘') : '') + ')'; }
  function newAttempt(d) {
    var old = DS(d.id), done = dayProgress(d), hs = (old.history || []).slice();
    if (done.finished) hs.push({ c: done.c, t: done.t, pct: pctOf(done.c, done.t), started: old.started, finished: old.finished, review: old.reviewDone || null });
    S.days[d.id] = { scores: {}, wrong: {}, started: null, finished: null, run: null, history: hs, titles: d.steps.map(function (x) { return x.title; }) }; save();
  }
  function wrongCount(d) { var st = DS(d.id); return d.steps.reduce(function (n, _, i) { return n + (st.wrong[i] || []).length; }, 0); }
  /* 오답 학습을 끝냈거나, 틀린 문제를 오답 노트에서 모두 다시 맞혔으면 오답 학습 완료로 본다 */
  function markReviewDone(d, rv, how) { var st = DS(d.id); if (st.reviewDone) return; st.reviewDone = rv; st.review = null; save(); try { report('오답 학습 완료', d, { stepScore: how }); } catch (e) {} }
  function needReview(d) {
    var st = DS(d.id);
    if (!dayProgress(d).finished || st.reviewDone || wrongCount(d) === 0) return false;
    var r = st.review; if (r && r.qs && r.qi >= r.qs.length) { markReviewDone(d, { n: r.base, tries: r.qs.length, at: Date.now(), first: r.base - (r.fw || 0) }, r.base + '개 중 ' + (r.base - (r.fw || 0)) + '개 한 번에'); return false; }
    var ws = []; d.steps.forEach(function (_, i) { (st.wrong[i] || []).forEach(function (q) { ws.push(q); }); });
    if (ws.length && ws.every(function (q) { var id = noteId(q, d), e = notes()[id]; return (e && (e.ok || e.hit >= 1)) || (st.fixed && (st.fixed[id] || st.fixed[pairId(q, d)])); })) { markReviewDone(d, { n: ws.length, tries: ws.length, at: Date.now(), first: null }, '틀린 ' + ws.length + '개를 다시 풀어 모두 맞힘'); return false; }
    return true;
  }
  /* ---------- 오답 노트 ----------
     S.note = { id: { id, d: DAY id, q: 문제 사본, wrong: 틀린 횟수, conf: 헷갈려요, ok: 노트에서 맞힘, at } }
     틀린 문제는 자동으로, 맞힌 문제도 '헷갈려요'를 누르면 담긴다. 과(교과서)·DAY(모의고사)별로 골라 다시 푼다. */
  function noteId(q, d) { return d.id + '|' + fnv([q.t, q.stepTitle || '', strip(q.prompt || q.s || q.ko || (q.lines || []).join('/') || ''), q.key || ''].join('|')); }
  function pairId(q, d) { return d.id + '|p|' + fnv([q.stepTitle || '', q.big ? String(q.key || '') : strip(q.prompt || q.s || q.ko || '') + '|' + (q.key || '')].join('|')); } /* 단어 카드: 영→한/한→영 방향이 바뀌어도 같은 문제 */
  function notes() { var m = S.note || (S.note = {}); if (!S.noteMoved && P.noteMove) { S.noteMoved = 1; if (moveNotes(m)) save(); } return m; }
  /* 11/5: DAY 를 다시 나누면(예: 모의고사 두세 지문 → 한 지문) 예전 DAY id 로 쌓인 오답이 고아가 되어 '오늘의 오답'에서 빠졌다.
     P.noteMove = { 예전 id: [새 id…] } → 문제 글과 본문이 가장 많이 겹치는 새 DAY 로 옮긴다 (문제 자체는 그대로) */
  function moveNotes(m) {
    var mv = P.noteMove, n = 0, words = function (s) { var o = {}; (String(s).toLowerCase().match(/[a-z']{3,}/g) || []).forEach(function (w) { o[w] = 1; }); return o; }, pw = {};
    Object.keys(m).forEach(function (id) { var e = m[id], to = e && mv[e.d]; if (!to || dayById(e.d)) return;
      var best = to[0];
      if (to.length > 1) { var qw = words(JSON.stringify(e.q || {})), bs = -1;
        to.forEach(function (nid) { var d = dayById(nid); if (!d) return; var w = pw[nid] || (pw[nid] = words((d.passage || []).map(function (l) { return l[1]; }).join(' '))), k = Object.keys(w).length || 1, c = 0;
          Object.keys(qw).forEach(function (x) { if (w[x]) c++; }); var sc = c / Math.sqrt(k); if (sc > bs) { bs = sc; best = nid; } }); }
      if (dayById(best)) { e.d = best; e.at = Math.max(e.at || 0, Date.now()); n++; try { noteSend(e); } catch (x) {} } });
    return n;
  }
  function curStepTitle() { var q = RS.qs[RS.qi], d = DX(RS.di); return q.stepTitle || (d.steps[RS.si] || {}).title || ''; }
  function noteEntry(q) { return notes()[q.noteId || noteId(Object.assign({ stepTitle: curStepTitle() }, q), DX(RS.di))]; }
  function noteAdd(q, kind) {
    var d = DX(RS.di), step = d.steps[RS.si] || {}, c = JSON.parse(JSON.stringify(q));
    c.stepTitle = q.stepTitle || step.title; c.guide = q.guide || step.guide; delete c.noteId; delete c.dayIdx;
    if (!noteOk(c.stepTitle)) return null;
    var id = q.noteId || noteId(c, d), e = notes()[id] || (notes()[id] = { id: id, d: d.id, wrong: 0, conf: false, ok: false, first: Date.now() });
    e.q = c; e.at = Date.now();
    /* 11/1: 오답 노트에서는 서로 다른 날 2번 맞혀야 빠진다 (같은 날 여러 번 맞혀도 1번) · 틀리면 처음부터 */
    if (kind === 'wrong') { e.wrong++; e.ok = false; e.hit = 0; e.hitDay = ''; } else if (kind === 'conf') { e.conf = true; e.ok = false; e.hit = 0; e.hitDay = ''; }
    else if (kind === 'ok') { var td = ymd(Date.now()); if (e.hitDay !== td) { e.hit = (e.hit || 0) + 1; e.hitDay = td; } if (e.hit >= NEED) { e.ok = true; e.conf = false; } }
    save(); noteSend(e); return e;
  }
  function noteUnconf(q) { var e = noteEntry(q); if (!e) return; e.conf = false; e.at = Date.now(); if (!e.wrong) { delete notes()[e.id]; noteSend(e, true); } else { if (RS.practice === '오답 노트' && (e.hit || 0) >= NEED) e.ok = true; noteSend(e); } save(); }
  /* 시트와 맞추기: 바뀐 노트는 보내고(daily:noteq 대기열), 학생이 들어오면 시트의 노트를 받아 합친다 → 어느 기기에서든 같은 노트 */
  var NQK = 'daily:noteq', nFlushing = false, nSynced = {};
  function noteQ() { try { return JSON.parse(lsGet(NQK)) || []; } catch (e) { return []; } }
  function noteSend(e, del) {
    if (!SHEET || !S.name || !e) return;
    var d = dayById(e.d) || P.days[0], q = e.q || {};
    var item = { name: S.name, unit: P.id, school: P.school, id: e.id, at: e.at || Date.now(), del: !!del, day: d.name + ' ' + d.range, group: noteGroup(d), step: q.stepTitle || '',
      text: cut(strip(q.prompt || q.s || q.ko || (q.lines || []).join(' / ') || q.key || ''), 200), wrong: e.wrong, conf: e.conf, ok: e.ok,
      data: del ? '' : JSON.stringify({ id: e.id, d: e.d, wrong: e.wrong, conf: e.conf, ok: e.ok, hit: e.hit || 0, hitDay: e.hitDay || '', at: e.at, first: e.first, q: e.q }) };
    var qq = noteQ().filter(function (x) { return !(x.name === item.name && x.unit === item.unit && x.id === item.id); }); qq.push(item);
    lsSet(NQK, JSON.stringify(qq.slice(-400))); setTimeout(noteFlush, 300);
  }
  function noteFlush() {
    if (!SHEET || nFlushing || !window.fetch) return;
    var qq = noteQ(); if (!qq.length) return;
    var batch = qq.slice(0, 15); nFlushing = true;
    fetch(SHEET, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ k: window.SHEET_KEY || '', notes: batch }) })
      .then(function () { var sent = {}; batch.forEach(function (x) { sent[x.name + x.unit + x.id + x.at + x.del] = 1; });
        lsSet(NQK, JSON.stringify(noteQ().filter(function (x) { return !sent[x.name + x.unit + x.id + x.at + x.del]; }))); nFlushing = false; if (noteQ().length) setTimeout(noteFlush, 500); },
        function () { nFlushing = false; });
  }
  try { window.addEventListener('online', noteFlush); } catch (e) {}
  var pSynced = {};
  function progressSync() { /* 11/11: 다른 기기에서 끝낸 DAY · 테스트를 시트 '현황'에서 받아 온다 (이름+코드 확인) */
    if (!SHEET || !S.name || !window.fetch || pSynced[S.name]) return;
    var who = S.name, pc = myPass(who); pSynced[who] = true;
    fetch(SHEET + (SHEET.indexOf('?') < 0 ? '?' : '&') + 'progress=1&name=' + encodeURIComponent(who) + '&code=' + encodeURIComponent(pc ? pc.c : '') + '&ut=' + encodeURIComponent(P.unit + ' ' + P.title) + '&_=' + Date.now(), { cache: 'no-store' })
      .then(function (r) { return r.text(); }).then(function (t) {
        var j = null; try { j = JSON.parse(t); } catch (e) {}
        if (!j || !j.ok || S.name !== who) return; /* 시트가 아직 옛 코드거나 코드가 틀리면 이번엔 그만 */
        if (applyProgress(j.rows || [])) { save(); if (app.querySelector('.drows, .qgrid, [data-tgo2]')) { var y = window.scrollY; home(); window.scrollTo(0, y); } }
      }, function () { pSynced[who] = false; });
  }
  function applyProgress(rows) { /* rows: [DAY, 진행, 점수, 완료 ms, 마지막 활동 ms] → 바뀐 게 있으면 true */
    var changed = false, mn = function (x) { return Math.round((x || 0) / 60000); };
    rows.forEach(function (r) {
      var name = String(r[0] || ''), prog = String(r[1] || ''), m = /(\d+)점(?:\s*\((\d+)\/(\d+)\))?/.exec(String(r[2] || '')), end = +r[3] || 0;
      if (!m || !end || !/^(완료|오답 학습 남음)$/.test(prog)) return;
      var pct = +m[1], c = m[2] != null ? +m[2] : null, tt = m[3] != null ? +m[3] : null;
      var rm = /^(.*) \((\d+)차\)$/.exec(name), rn = rm ? +rm[2] : 1, bn = rm ? rm[1] : name;
      var t = TESTS.filter(function (x) { return [x.short].concat(x.alias || []).some(function (a) { return 'Wrap-up ' + a === bn; }); })[0]; /* 12/3 이름을 바꾼 시험(alias = 예전 short)도 다른 기기 제출 기록 연결 */
      var rdx = t && roundOf(t);
      if (t && rn === 1 && rdx && end < +rdx[1]) { var t1 = TST(t), r1 = t1.rounds || (t1.rounds = []); /* 2차 응시 전에 다른 기기에서 낸 1차 → 1차 점수로 */
        if (!r1.some(function (x) { return x.n === 1; })) { r1.unshift({ n: 1, pct: pct, at: end, remote: true }); if (t1.remote && t1.remote.at < +rdx[1]) delete t1.remote; changed = true; } return; }
      if (t && rn < curRound(t)) { var tr = TST(t), rr = tr.rounds || (tr.rounds = []); if (!rr.some(function (x) { return x.n === rn; })) { rr.push({ n: rn, pct: pct, at: end, remote: true }); rr.sort(function (p, q) { return p.n - q.n; }); changed = true; } return; }
      if (t && rn > curRound(t)) return;
      if (t) { var ts = TST(t); if (ts.first || (ts.remote && ts.remote.at >= end) || end < resetAt(t) || (roundOf(t) && end < +roundOf(t)[1])) return;
        ts.remote = { pct: pct, c: c, tt: tt, at: end }; changed = true; return; }
      var d = P.days.filter(function (x) { return x.name === name; })[0]; if (!d) return;
      var st = DS(d.id), hs = st.history || (st.history = []);
      if ((st.finished && mn(st.finished) === mn(end)) || hs.some(function (h) { return mn(h.finished) === mn(end); })) return;
      if (dayProgress(d).finished && st.finished && st.finished > end) return; /* 이 기기에서 더 나중에 끝냄 */
      hs.push({ c: c != null ? c : 0, t: tt != null ? tt : 0, pct: pct, started: null, finished: end, review: null, restored: true });
      hs.sort(function (p, q) { return p.finished - q.finished; }); changed = true;
    });
    return changed;
  }
  function noteSync() {
    progressSync();
    if (!SHEET || !S.name || !window.fetch || nSynced[S.name]) return;
    var who = S.name, pc = myPass(who); nSynced[who] = true;
    fetch(SHEET + (SHEET.indexOf('?') < 0 ? '?' : '&') + 'notes=1&name=' + encodeURIComponent(who) + '&code=' + encodeURIComponent(pc ? pc.c : '') + '&unit=' + encodeURIComponent(P.id) + '&_=' + Date.now(), { cache: 'no-store' })
      .then(function (r) { return r.text(); }).then(function (t) {
        var j = null; try { j = JSON.parse(t); } catch (e) {}
        if (!j || !j.ok || S.name !== who) { if (!j || !j.ok) nSynced[who] = false; return; }
        var mine = notes(), seen = {}, changed = false;
        (j.notes || []).forEach(function (raw) { var e; try { e = JSON.parse(raw); } catch (x) { return; } if (!e || !e.id || !e.q) return; seen[e.id] = 1;
          var l = mine[e.id]; if (!l || (e.at || 0) > (l.at || 0)) { mine[e.id] = e; changed = true; } });
        if (P.noteMove && moveNotes(mine)) changed = true; /* 시트에서 받은 예전 DAY 오답도 새 DAY 로 */
        Object.keys(mine).forEach(function (id) { if (!seen[id]) noteSend(mine[id]); }); /* 이 기기에만 있던 노트는 시트로 */
        if (changed) { save(); var c = app.querySelector('.notecard'); if (c) { c.outerHTML = noteHTML(); app.querySelectorAll('[data-note]').forEach(function (b) { b.onclick = function () { startNote(b.dataset.note); }; }); } }
      }, function () { nSynced[who] = false; });
  }
  function noteKeyName(k) { return k === '*' ? '남은 문제 전체' : k === '**' ? '전체 복습' : k === 'today' ? '오늘의 오답' : String(k).replace(/^g:/, ''); }
  var NEED = P.noteNeed || 2; /* 서로 다른 날 이만큼 맞혀야 노트에서 빠짐 (고3 수능실전반: 3) */
  /* 11/6: P.noteOnly(단계 이름 정규식)가 있으면 그 단계 오답만 노트에 담는다 — 고3: 어휘만 (실전은 풀자마자 정답이 나와 다시 풀기 의미 없음) */
  function noteOk(title) { return !P.noteOnly || new RegExp(P.noteOnly).test(String(title || '')); }
  function canToday(e) { var td = ymd(Date.now()); return !e.ok && e.hitDay !== td && ymd(e.first || 0) !== td; } /* 오늘 이미 맞힌 문제는 내일 한 번 더 · 오늘 새로 생긴 오답은 내일부터 (그날은 DAY 오답 학습으로 풂) */
  function newToday(e) { return !e.ok && ymd(e.first || 0) === ymd(Date.now()); }
  var DAILY = 15; /* 오늘의 오답: 하루에 이만큼 (선생님: 하루 15개 풀고 시작) */
  function isTestNote(e) { var d = dayById(e.d); return !!(d && d.test); }
  function purgeTestNotes() { /* 예전에 담긴 Wrap-up 문제는 노트에서 지우고 시트에서도 지운다 */
    var m = notes(), n = 0; Object.keys(m).forEach(function (id) { var e = m[id]; if (isTestNote(e) || (P.noteOnly && e.q && !noteOk(e.q.stepTitle))) { delete m[id]; noteSend(e, true); n++; } }); if (n) save(); }
  function dailyPending() { try { purgeTestNotes(); } catch (e) {} var rem = Object.keys(notes()).filter(function (id) { var e = notes()[id]; return canToday(e) && dayById(e.d) && !isTestNote(e); }).length; return rem > 0 && noteDay().n < DAILY; }
  function noteDay() { var t = ymd(Date.now()); if (!S.noteDay || S.noteDay.d !== t) S.noteDay = { d: t, n: 0, c: 0 }; return S.noteDay; }
  function noteGroup(d) { if (d.test) return 'Wrap-up ' + d.range; var m = /(\d+)과/.exec(d.range || ''); return m ? m[1] + '과' : d.name; }
  function noteGroups() {
    var g = {}, order = [];
    Object.keys(notes()).forEach(function (id) { var e = notes()[id], di = idxById(e.d); if (di < 0 || isTestNote(e)) return;
      var k = noteGroup(DX(di)); if (!g[k]) { g[k] = { k: k, di: di, rem: 0, all: 0, label: /과$/.test(k) || DX(di).test ? k : k + ' (' + DX(di).range + ')' }; order.push(k); }
      g[k].all++; if (!e.ok) g[k].rem++; if (!e.ok && e.hit >= 1) g[k].chk = (g[k].chk || 0) + 1; if (canToday(e)) g[k].av = (g[k].av || 0) + 1; if (newToday(e)) g[k].nw = (g[k].nw || 0) + 1; if (di < g[k].di) g[k].di = di; });
    return order.map(function (k) { return g[k]; }).sort(function (a, b) { return a.di - b.di; });
  }
  function noteHTML() {
    try { purgeTestNotes(); } catch (e) {}
    var gs = noteGroups(), rem = gs.reduce(function (n, g) { return n + g.rem; }, 0), all = gs.reduce(function (n, g) { return n + g.all; }, 0),
      chk = gs.reduce(function (n, g) { return n + (g.chk || 0); }, 0), av = gs.reduce(function (n, g) { return n + (g.av || 0); }, 0), nw = gs.reduce(function (n, g) { return n + (g.nw || 0); }, 0);
    if (!all) return '<section class="card notecard"><div class="nc-h"><b>오답 노트</b><span>아직 비어 있어요</span></div><p class="note" style="margin:6px 0 0">틀린 문제와, 맞혔어도 <b>헷갈려요</b>를 누른 문제가 여기에 모여요. 시험 전이나 주말에 모아서 다시 풀어요.</p></section>';
    return '<section class="card notecard"><div class="nc-h"><b>오답 노트</b><span>남은 문제 <b>' + rem + '</b>개' + (chk ? ' (한 번 더 확인 ' + chk + ')' : '') + ' · 모은 문제 ' + all + '개</span></div>' +
      '<div class="nc-g">' + gs.map(function (g) { return '<button class="btn ghost" data-note="g:' + E(g.k) + '">' + E(g.label) + ' <b>' + (g.rem || '✓') + '</b></button>'; }).join('') + '</div>' +
      (rem && !av ? '<p class="note" style="margin:8px 0 0"><b>오늘 할 오답은 다 했어요 ✓</b> 오늘 맞힌 문제는 <b>' + (NEED > 2 ? '서로 다른 날 ' + NEED + '번' : '다른 날 한 번 더') + '</b> 맞혀야 노트에서 빠지고, 오늘 새로 틀린 문제는 <b>내일부터</b> 나와요.</p>' : '') +
      (av ? (function () { var nd = noteDay(), done = nd.n >= DAILY, k = Math.min(done ? DAILY : DAILY - nd.n, av);
          return (nd.n ? '<p class="note" style="margin:8px 0 4px">' + (done ? '<b>오늘의 오답 완료 ✓</b> ' : '오늘 ' + nd.n + '/' + DAILY + ' · ') + nd.n + '문제 풀고 ' + nd.c + '개 맞혔어요.' + (done ? '' : ' 이어서 풀어요.') + '</p>' : '<p class="note" style="margin:8px 0 4px"><b>오늘 학습 전에 오늘의 오답 ' + k + '문제부터!</b> 지난번까지 쌓인 오답에서 여러 번 틀린 문제부터 나와요. <b>서로 다른 날 2번</b> 맞히면 노트에서 빠져요.' + (nw ? ' (오늘 새로 틀린 ' + nw + '문제는 내일부터)' : '') + '</p>') +
            '<button class="btn plank" data-note="today">' + (done ? '오늘의 오답 ' + k + '문제 더 풀기' : nd.n ? '오늘의 오답 이어서 풀기 (' + k + '문제 남음)' : '오늘의 오답 ' + k + '문제 풀기') + '</button>' +
            (av > k ? '<button class="btn ghost" data-note="*" style="margin-top:8px">남은 문제 전체 다시 풀기 (' + av + ')</button>' : ''); })()
        : rem ? '' : '<p class="note" style="margin:8px 0 0">남은 문제를 다 맞혔어요! 시험 전에는 아래에서 전체를 다시 복습해 보세요.</p>') +
      (all > rem ? '<button class="link" data-note="**" style="margin-top:8px">맞힌 문제까지 전체 복습 (' + all + ')</button>' : '') + '</section>';
  }
  function startNote(key) {
    var es = Object.keys(notes()).map(function (id) { return notes()[id]; }).filter(function (e) { return !!dayById(e.d) && !isTestNote(e); });
    if (key === 'today') { /* 여러 번 틀린 것 → 오래된 것 → 헷갈려요만 누른 것 순으로 DAILY개, 푸는 순서는 DAY 순 */
      es = es.filter(canToday).sort(function (a, b) { return ((b.hit || 0) - (a.hit || 0)) || (b.wrong || 0) - (a.wrong || 0) || (a.first || 0) - (b.first || 0); }).slice(0, noteDay().n < DAILY ? DAILY - noteDay().n : DAILY);
    } else if (key === '*') es = es.filter(canToday);
    else if (key !== '**') { var k = key.replace(/^g:/, ''), inG = es.filter(function (e) { return noteGroup(dayById(e.d)) === k; }), r = inG.filter(canToday); es = r.length ? r : inG; }
    if (!es.length) return;
    var di0 = function (e) { return idxById(e.d); };
    es.sort(function (a, b) { return di0(a) - di0(b) || a.first - b.first; });
    var qs = es.map(function (e) { var q = reshuffle(e.q); q.noteId = e.id; q.dayIdx = di0(e); return q; });
    RS = { di: qs[0].dayIdx, si: 0, qs: qs, qi: 0, c: 0, wrong: [], phase: 'quiz', answered: false, practice: '오답 노트', back: 'today', noteKey: key };
    render();
  }
  function reshuffle(q) { q = JSON.parse(JSON.stringify(q)); if (q.t === 'gate') { q.round = 1; q.tries = 0; q.miss = []; q.phase = 'play'; delete q.passed; } if (q.t === 'fixs') { var fw = q.items.filter(function (_, i) { return (q.okk || {})[i] !== 1; }); if (q.phase === 'done' && fw.length) { q.items = fw; q.n = fw.length; } q.round = 1; q.todo = q.items.map(function (_, i) { return i; }); q.last = {}; q.okk = {}; q.firstOk = null; q.phase = 'play'; q.msg = ''; delete q.got; } /* 오답 학습: 처음에 틀린 문장만 */ if (q.t === 'order' || q.t === 'scramble') q.pool = shuffleDiff(q.pool); if (q.tries3) { q.att = 0; q.round = 1; q.phase = 'play'; } if (q.opts && !q.fixed) q.opts = shuffle(q.opts); return q; }
  /* 오답 학습: 틀린 문제를 모두 맞힐 때까지 다시 낸다. 끝내야 결과를 보낼 수 있다. 문제마다 저장돼 이어서 할 수 있다. */
  function retryWrong(di) {
    var d = P.days[di], st = DS(d.id);
    if (st.review && st.review.qs && st.review.qi < st.review.qs.length) {
      var r = st.review; RS = { di: di, si: 0, qs: r.qs, qi: r.qi, c: r.c, wrong: [], phase: 'quiz', answered: false, practice: '오답 학습', base: r.base, fw: r.fw || 0 };
    } else {
      var qs = []; d.steps.forEach(function (_, i) { (st.wrong[i] || []).forEach(function (q) { qs.push(reshuffle(q)); }); });
      RS = { di: di, si: 0, qs: qs, qi: 0, c: 0, wrong: [], phase: 'quiz', answered: false, practice: '오답 학습', base: qs.length };
      st.review = { qs: qs, qi: 0, c: 0, base: qs.length }; save();
    }
    render();
  }

  function result(di) {
    RS = null; top();
    var d = P.days[di], st = DS(d.id), g = dayProgress(d), msg = message(d), pct = Math.round(g.c / g.t * 100);
    var wrongN = wrongCount(d);
    if (needReview(d)) { retryWrong(di); return; }
    var h = '<div class="topbar"><div class="row"><button class="link" id="quit">← 처음 화면</button><span class="crumb">' + E(d.name) + ' · <b>결과</b></span></div>' + bridge(d, -1) + '</div>';
    var mins = st.started && st.finished ? Math.max(1, Math.round((st.finished - st.started) / 60000)) : null;
    var rv = st.reviewDone;
    /* 캡처 한 장에 다 들어가는 결과 카드 */
    h += '<div class="stack"><section class="rcard" id="rcard">' +
      '<div class="rc-top"><div><div class="rc-name">' + E(S.name) + '</div><div class="rc-unit">' + E(P.school) + ' · ' + E(P.unit) + '<br><b>' + E(d.name) + '</b> ' + E(d.range) + '</div></div>' +
      '<div class="rc-score"><small class="lbl">' + (hist(d).length ? attemptNo(d) + '회차 ' : '') + '풀이 점수</small><b>' + pct + '</b><span>점</span><small>' + g.c + ' / ' + g.t + '</small></div></div>' +
      '<div class="rc-grid">' + d.steps.map(function (s, i) { var sc = st.scores[i], low = sc[0] / sc[1] < 0.7;
        return '<div class="' + (low ? 'low' : '') + '"><span>' + E(cardLabel(s)) + '</span><b>' + sc[0] + '/' + sc[1] + '</b></div>'; }).join('') + '</div>' +
      '<div class="rc-review ' + (wrongN && !rv ? 'no' : 'ok') + '">' + (wrongN ? (rv ? '✓ 오답 학습 완료 → ' + revText(rv) : '✗ 오답 학습 안 함') : '✓ 틀린 문제 없음') + '</div>' +
      (weakList(d).length ? '<div class="rc-weak"><b>약한 유형 보충</b> ' + weakList(d).map(function (w) { return '<span class="' + (w.ok ? 'ok' : 'no') + '">' + E(stepShort(w.s)) + ' ' + (w.n ? w.best.c + '/' + w.best.t + (w.ok ? ' ✓' : '') + ' <small>' + fmtTime(w.last.at) + '</small>' : '안 함') + '</span>'; }).join('') + '</div>' : '') +
      (hist(d).length ? '<div class="rc-hist"><div class="rc-hist-h">이전 기록</div>' + hist(d).map(function (h, i) {
        return '<div><span>' + (i + 1) + '회차</span><b>' + h.pct + '점</b><small>' + h.c + '/' + h.t + (h.finished ? ' · ' + fmtTime(h.finished) : '') + (h.review ? ' · 오답 ' + h.review.n + '개' : '') + '</small></div>'; }).join('') + '</div>' : '') +
      '<div class="rc-foot"><span>' + (st.finished ? fmtTime(st.finished) + ' 완료' : '') + (mins ? ' · ' + mins + '분' : '') + '</span><span>확인 코드 <b>' + checkCode(d) + '</b></span></div>' +
      '</section><p class="note" style="margin:0;text-align:center">카드만 캡처하면 결과가 다 담겨요.</p>';
    var wl = weakList(d), wall = wl.length && wl.every(function (w) { return w.ok; });
    if (wl.length) h += '<section class="card stack" style="gap:10px"><h2>' + (wall ? '약한 영역 보충 완료 ✓' : '빨간 영역 다시 풀기') + '</h2><p class="note" style="margin:0">' + (wall ? '처음에 70% 미만이던 영역을 모두 다시 풀어 70%를 넘겼어요.' : '70% 미만인 영역이에요. 눌러서 끝까지 다시 풀면 기록이 선생님께 전달되고, 70%를 넘기면 ✓가 붙어요.') + '</p><div class="weakbtns">' +
      weakList(d).map(function (w) { return '<button class="btn ghost' + (w.ok ? ' wdone' : '') + '" data-weak="' + di + ':' + w.i + '">' + (w.ok ? '✓ ' : '') + E(w.s.title) + ' <small>' + w.sc[0] + '/' + w.sc[1] + (w.n ? ' → ' + w.best.c + '/' + w.best.t : '') + '</small></button>'; }).join('') + '</div></section>';
    h += '<section class="card stack" style="gap:12px"><h2>선생님께 결과 보내기</h2>' +
      '<button class="btn plank wide" id="kakao">카톡으로 보내기</button>' +
      '<p class="note" style="margin:0" id="kakaonote">누르면 공유 창이 열려요. <b>카카오톡 → 선생님 채팅방</b>을 고르고 전송을 누르세요.</p>' +
      '<a class="btn ghost wide" id="sms" href="' + E(smsHref(msg)) + '">문자로 보내기</a>' +
      '<p class="note" style="margin:0">문자앱이 열리면 <b>전송 버튼을 직접 눌러야</b> 보내져요.' + (P.teacherPhone ? ' 받는 번호: <b>' + E(P.teacherPhone) + '</b>' : '') +
      ' 둘 다 안 되면 아래 내용을 복사해서 카톡에 붙여 넣어 보내 주세요.</p>' +
      '<pre class="msg" id="msg">' + E(msg) + '</pre><button class="btn ghost" id="copy">결과 내용 복사</button></section>';
    h += '<section class="card stack" style="gap:10px"><h2>더 해 보기</h2>' +
      (wrongN ? '<p class="note" style="margin:0">오답 학습 완료 · ' + wrongN + '개를 모두 맞혔어요.</p>' : '<p class="note" style="margin:0">틀린 문제가 없어요.</p>') +
      '<button class="btn ghost" id="reset">' + (attemptNo(d) + 1) + '회차 다시 도전하기</button><p class="note" id="resetnote" hidden>다시 누르면 지금 점수(' + pct + '점)는 ' + attemptNo(d) + '회차 기록으로 남고, ' + (attemptNo(d) + 1) + '회차를 처음부터 시작해요.</p></section></div>';
    app.innerHTML = h;
    $('#quit').onclick = function () { home('today'); };
    app.querySelectorAll('[data-weak]').forEach(function (b) { b.onclick = function () { var p = b.dataset.weak.split(':'); startFree(+p[0], +p[1], '보충 연습'); }; });
    $('#kakao').onclick = function () {
      var btn = this, note = $('#kakaonote');
      var fallback = function () {
        var ok = function () { note.innerHTML = '<b>결과를 복사했어요.</b> 카카오톡을 열어 선생님 채팅방에 <b>붙여넣기</b> 하고 전송하세요.'; };
        var sel = function () { var r = document.createRange(); r.selectNodeContents($('#msg')); var x = getSelection(); x.removeAllRanges(); x.addRange(r); note.innerHTML = '아래 결과가 선택됐어요. <b>길게 눌러 복사</b>한 뒤 카카오톡 선생님 채팅방에 붙여넣기 하세요.'; };
        try { navigator.clipboard.writeText(msg).then(ok, sel); } catch (e) { sel(); }
      };
      if (navigator.share) navigator.share({ text: msg }).then(function () { note.innerHTML = '공유 창을 열었어요. 선생님 채팅방에서 <b>전송</b>까지 눌렀는지 확인하세요.'; }, function (e) { if (!e || e.name !== 'AbortError') fallback(); });
      else fallback();
    };
    $('#copy').onclick = function () {
      var btn = this, done = function () { btn.textContent = '복사했어요'; };
      var sel = function () { var r = document.createRange(); r.selectNodeContents($('#msg')); var s = getSelection(); s.removeAllRanges(); s.addRange(r); btn.textContent = '선택됐어요. 길게 눌러 복사하세요'; };
      try { navigator.clipboard.writeText(msg).then(done, sel); } catch (e) { sel(); }
    };
    var armed = false;
    $('#reset').onclick = function () {
      if (!armed) { armed = true; $('#resetnote').hidden = false; this.textContent = '한 번 더 누르면 초기화'; return; }
      newAttempt(d); home('today');
    };
  }

  if (/[?&]test\b/.test(location.search)) window.__dbg = function () { return RS; };
  if (/[?&]test\b/.test(location.search)) window.__rev = function (di) { var d = P.days[di], st = DS(d.id), w = []; d.steps.forEach(function (_, i) { (st.wrong[i] || []).forEach(function (q) { w.push([i, q.t, noteId(q, d), !!(st.fixed || {})[noteId(q, d)], strip(q.prompt || q.s || q.ko || '').slice(0, 40), q.key]); }); }); return { w: w, fixed: Object.keys(st.fixed || {}) }; };
  home();
  gateSync();
  setTimeout(noteFlush, 1500);
})();
