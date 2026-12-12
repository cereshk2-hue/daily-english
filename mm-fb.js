/* 미니모의고사 어휘 관문 — 저장소 연결 (Firebase / 데모)
   학생: 이름 + 6자리 학생 코드로 들어온다. 실제 확인은 firestore.rules 가 한다.
   선생님: 구글 계정으로 들어온다 (firestore.rules 의 선생님 이메일만 통과).
   firebase-config.js 의 apiKey 가 비어 있으면 '데모 모드' — 이 기기 브라우저에만 저장한다.

   Firestore 구조
     students/{이름}            { name, grade, code, active, created }      선생님이 등록
     links/{익명uid}            { sid, code, t }                            학생 로그인 표시
     mmdays/{이름}__{학년}__{날짜}  { sid, grade, date, r, set, attempts, ... } 하루 기록
     mmwrong/{이름}__{학년}       { sid, grade, w: { 단어키: {...} } }        누적 오답 (학생당 1문서 → 읽기 1번)
     live/{이름}                { sid, grade, stage, i, n, score, t }       실시간 현황 */

const SDK = 'https://www.gstatic.com/firebasejs/10.12.2/';
const CFG = window.FIREBASE_CONFIG || {};
const SEP = '__';
const okName = n => typeof n === 'string' && n.trim().length > 0 && n.length <= 20 && !/[\/.#$\[\]]|__/.test(n);
const newCode = () => String(Math.floor(Math.random() * 900000) + 100000);
const dayId = (sid, g, date) => sid + SEP + g + SEP + date;
const wrongId = (sid, g) => sid + SEP + g;

function err(code, msg) { const e = new Error(msg || code); e.code = code; return e; }

/* ---------------- Firebase ---------------- */
async function firebaseApi() {
  const [{ initializeApp }, A, F] = await Promise.all([
    import(SDK + 'firebase-app.js'), import(SDK + 'firebase-auth.js'), import(SDK + 'firebase-firestore.js')]);
  const app = initializeApp(CFG);
  const auth = A.getAuth(app);
  let db;
  try { db = F.initializeFirestore(app, { localCache: F.persistentLocalCache({ tabManager: F.persistentMultipleTabManager() }) }); }
  catch (e) { db = F.getFirestore(app); }
  const userReady = new Promise(r => { const off = A.onAuthStateChanged(auth, u => { off(); r(u); }); });
  const D = (...p) => F.doc(db, ...p);
  const denied = e => e && (e.code === 'permission-denied' || /permission/i.test(e.message || ''));

  async function anon() {
    await userReady;
    if (auth.currentUser && auth.currentUser.isAnonymous) return auth.currentUser;
    if (auth.currentUser) await A.signOut(auth);
    return (await A.signInAnonymously(auth)).user;
  }

  return {
    mode: 'firebase',
    /* ---- 학생 ---- */
    async session() {
      const u = await userReady; if (!u || !u.isAnonymous) return null;
      try {
        const l = await F.getDoc(D('links', u.uid)); if (!l.exists()) return null;
        const s = await F.getDoc(D('students', l.data().sid)); if (!s.exists()) return null;
        return { sid: s.id, name: s.data().name || s.id, grade: s.data().grade || '' };
      } catch (e) { if (denied(e)) return null; throw e; }   /* 코드가 바뀌었거나 중지된 학생 */
    },
    async login(name, code) {
      name = String(name || '').trim(); code = String(code || '').replace(/\D/g, '');
      if (!okName(name) || code.length !== 6) throw err('format');
      const u = await anon();
      try { await F.setDoc(D('links', u.uid), { sid: name, code, t: Date.now() }); }
      catch (e) { if (denied(e)) throw err('wrong'); throw e; }
      const s = await F.getDoc(D('students', name));
      return { sid: name, name: s.data().name || name, grade: s.data().grade || '' };
    },
    async logout() {
      const u = auth.currentUser;
      if (u && u.isAnonymous) { try { await F.deleteDoc(D('links', u.uid)); } catch (e) {} }
      await A.signOut(auth);
    },
    async load(sid, g) {
      const [w, q] = await Promise.all([
        F.getDoc(D('mmwrong', wrongId(sid, g))),
        F.getDocs(F.query(F.collection(db, 'mmdays'), F.where('sid', '==', sid), F.where('grade', '==', g)))]);
      const days = {}; q.forEach(d => { const v = d.data(); days[v.date] = v; });
      return { days, wrong: w.exists() ? (w.data().w || {}) : {} };
    },
    putDay: (sid, g, date, val) => F.setDoc(D('mmdays', dayId(sid, g, date)), { ...val, sid, grade: g, date }),
    putWrongs: (sid, g, map) => F.setDoc(D('mmwrong', wrongId(sid, g)), { sid, grade: g, w: map }, { merge: true }), /* 한 번 쓰기로 여러 단어 */
    live: (sid, g, obj) => F.setDoc(D('live', sid), { ...obj, sid, grade: g, t: Date.now() }, { merge: true }),

    /* ---- 선생님 ---- */
    async tSession() { const u = await userReady; return u && !u.isAnonymous ? (u.email || '') : null; },
    async tLogin() { const u = await A.signInWithPopup(auth, new A.GoogleAuthProvider()); return u.user.email || ''; },
    tLogout: () => A.signOut(auth),
    onStudents(cb, onErr) {
      return F.onSnapshot(F.collection(db, 'students'), s => cb(s.docs.map(d => ({ sid: d.id, ...d.data() }))), onErr);
    },
    async addStudent(name, grade) {
      name = String(name || '').trim(); if (!okName(name)) throw err('format');
      const ref = D('students', name);
      if ((await F.getDoc(ref)).exists()) throw err('exists');
      const code = newCode();
      await F.setDoc(ref, { name, grade: grade || '', code, active: true, created: Date.now() });
      return code;
    },
    async resetCode(sid) { const code = newCode(); await F.updateDoc(D('students', sid), { code, active: true }); return code; },
    setActive: (sid, on) => F.updateDoc(D('students', sid), { active: !!on }),
    setGrade: (sid, grade) => F.updateDoc(D('students', sid), { grade }),
    removeStudent: sid => F.deleteDoc(D('students', sid)),
    onDaysByDate(date, cb, onErr) {
      return F.onSnapshot(F.query(F.collection(db, 'mmdays'), F.where('date', '==', date)), s => cb(s.docs.map(d => d.data())), onErr);
    },
    onLive(cb, onErr) { return F.onSnapshot(F.collection(db, 'live'), s => cb(s.docs.map(d => d.data())), onErr); },
    async getWrong(sid, g) { const w = await F.getDoc(D('mmwrong', wrongId(sid, g))); return w.exists() ? (w.data().w || {}) : {}; },
    async getDays(sid, g) {
      const q = await F.getDocs(F.query(F.collection(db, 'mmdays'), F.where('sid', '==', sid), F.where('grade', '==', g)));
      return q.docs.map(d => d.data());
    }
  };
}

/* ---------------- 데모 (이 기기에만 저장) ---------------- */
function demoApi() {
  const K = 'mmdemo:v1', ME = 'mmdemo:me';
  const rd = () => { try { return JSON.parse(localStorage.getItem(K)) || {}; } catch (e) { return {}; } };
  const st = () => { const s = rd(); for (const k of ['students', 'days', 'wrong', 'live']) s[k] = s[k] || {}; return s; };
  const wr = s => { try { localStorage.setItem(K, JSON.stringify(s)); } catch (e) {} bump(); };
  const subs = new Set(); const bump = () => subs.forEach(f => { try { f(); } catch (e) {} });
  window.addEventListener('storage', e => { if (e.key === K) bump(); });
  setInterval(bump, 3000);
  const sub = f => { subs.add(f); f(); return () => subs.delete(f); };
  const clone = v => JSON.parse(JSON.stringify(v));
  return {
    mode: 'demo',
    async session() { const sid = localStorage.getItem(ME); const s = sid && st().students[sid]; return s && s.active ? { sid, name: s.name, grade: s.grade } : null; },
    async login(name, code) {
      name = String(name || '').trim(); code = String(code || '').replace(/\D/g, '');
      if (!okName(name) || code.length !== 6) throw err('format');
      const s = st();
      if (!Object.keys(s.students).length) { s.students[name] = { name, grade: '', code, active: true, created: Date.now() }; wr(s); } /* 미리보기: 첫 학생은 자동 등록 */
      const x = s.students[name]; if (!x || x.code !== code || !x.active) throw err('wrong');
      localStorage.setItem(ME, name); return { sid: name, name, grade: x.grade };
    },
    async logout() { localStorage.removeItem(ME); },
    async load(sid, g) {
      const s = st(), days = {};
      for (const id in s.days) { const v = s.days[id]; if (v.sid === sid && v.grade === g) days[v.date] = v; }
      return clone({ days, wrong: (s.wrong[wrongId(sid, g)] || {}).w || {} });
    },
    async putDay(sid, g, date, val) { const s = st(); s.days[dayId(sid, g, date)] = clone({ ...val, sid, grade: g, date }); wr(s); },
    async putWrongs(sid, g, map) { const s = st(), id = wrongId(sid, g); s.wrong[id] = s.wrong[id] || { sid, grade: g, w: {} }; Object.assign(s.wrong[id].w, clone(map)); wr(s); },
    async live(sid, g, obj) { const s = st(); s.live[sid] = { ...(s.live[sid] || {}), ...clone(obj), sid, grade: g, t: Date.now() }; wr(s); },
    async tSession() { return 'demo'; }, async tLogin() { return 'demo'; }, async tLogout() {},
    onStudents: cb => sub(() => cb(Object.entries(st().students).map(([sid, v]) => ({ sid, ...v })))),
    async addStudent(name, grade) { name = String(name || '').trim(); if (!okName(name)) throw err('format'); const s = st(); if (s.students[name]) throw err('exists'); const code = newCode(); s.students[name] = { name, grade: grade || '', code, active: true, created: Date.now() }; wr(s); return code; },
    async resetCode(sid) { const s = st(), code = newCode(); s.students[sid].code = code; s.students[sid].active = true; wr(s); return code; },
    async setActive(sid, on) { const s = st(); s.students[sid].active = !!on; wr(s); },
    async setGrade(sid, grade) { const s = st(); s.students[sid].grade = grade; wr(s); },
    async removeStudent(sid) { const s = st(); delete s.students[sid]; wr(s); },
    onDaysByDate: (date, cb) => sub(() => cb(Object.values(st().days).filter(v => v.date === date))),
    onLive: cb => sub(() => cb(Object.values(st().live))),
    async getWrong(sid, g) { return clone((st().wrong[wrongId(sid, g)] || {}).w || {}); },
    async getDays(sid, g) { return clone(Object.values(st().days).filter(v => v.sid === sid && v.grade === g)); }
  };
}

const api = CFG.apiKey ? firebaseApi().catch(e => { console.error('Firebase 연결 실패', e); throw e; }) : Promise.resolve(demoApi());
api.then(a => window.MMR && window.MMR(a), e => window.MMR && window.MMR(null, e));
