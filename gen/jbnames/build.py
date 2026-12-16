# 12/3 족보 OMR 시험 이름을 자세하게 (선생님: "족보는 이름을 아주 디테일하게") → 데이터 파일 끝 /* JB-NAMES */ 꼬리 블록
# t.short(앱 카드·시트 기록 이름) = '족보 [종류] N과 단원명 (회차) · 문항수', t.alias = 예전 short(다른 기기 제출 기록 연결용, app.js applyProgress),
# t.jbLabel = 진도표 칸 작은 글씨(progress_map.py). 시험 id·문항은 그대로
import json, re, subprocess, sys
UNITS = ['m1-donga-yoon-L6', 'm1-chunjae-so-L6', 'm2-donga-yoon-L7', 'm2-visang-hwang-L7']
def load(u):
    js = "global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.tests))" % u
    return json.loads(subprocess.check_output(['node', '-e', js]))
def isjb(t):
    if re.search(r'cnt-\d+$|^m1dlgp-|fin-\d+$|^bsex-|^m2tw-|^bsw-|^bstf-|^jtf[123]-|^jsw[12]-|^m1sjw-|^prt[123]-|^m1tcl-|^djq-|^agx-|^jdsw-|^jdins-|^bossdjmix|^djoi2-', t['id']): return False   # 12/5 틀린 문장 개수(gcount)는 족보 이름 규칙 밖 — short 그대로
    pf = t['id'].split('-')[0]
    return (t.get('title') or '').startswith('족보') or (pf.endswith('jb') and pf != 'jb')
def name(t):
    ti = re.sub(r'\s+', ' ', t['title']).strip()
    q = re.search(r'(\d+)\s*문항\s*$', ti); q = q.group(1) + '문항' if q else ''
    m = re.match(r'족보 OMR · \[([^\]]+)\] 중\d 영어 (\d+)\.(.+?)(?:\((\d+)\))?_[^·]+· \d+문항$', ti)
    if m:
        kind, ln, title, part = m.groups()
        full = '족보 [%s] %s과 %s%s · %s' % (kind, ln, title.strip(), ' (%s)' % part if part else '', q)
        lab = '[%s] %s과%s' % (kind, ln, ' (%s)' % part if part else '')
        return full, lab
    m = re.match(r'족보 OMR · \[학교별 족보\] (\S+) 대비 중\d 2026년 2학기 기말고사 대비 (?:(\d)회 )?\(([^)]+)\) · \d+문항$', ti)
    if m: return '족보 [학교별 족보] %s 대비 2학기 기말%s (%s) · %s' % (m.group(1), ' %s회' % m.group(2) if m.group(2) else '', m.group(3), q), '[학교별] %s 기말 대비%s' % (m.group(1), ' %s회' % m.group(2) if m.group(2) else '')
    m = re.match(r'족보 OMR · (\d+)과 (.+?) \((\d+)\) \d+문항$', ti)
    if m: return '족보 %s과 %s (%s) · %s' % (m.group(1), m.group(2), m.group(3), q), '%s과 (%s)' % (m.group(1), m.group(3))
    m = re.match(r'족보 (\d+)과 유사문제 \(보충\) \d+문항$', ti)
    if m: return '족보 %s과 유사문제 (보충) · %s' % (m.group(1), q), '%s과 유사문제 (보충)' % m.group(1)
    m = re.match(r'족보 예상문제 유사문제 \(([^)]+)\) \d+문항$', ti)
    if m: return '족보 예상문제 유사문제 (%s) · %s' % (m.group(1), q), '예상문제 유사문제 (%s)' % m.group(1)
    m = re.match(r'작년 기출 형식 모의고사 \(([^)]+)\) \d+문항$', ti)
    if m: return '족보 작년 기출 형식 모의고사 (%s) · %s' % (m.group(1), q), '작년 기출 모의고사 (%s)' % m.group(1)
    raise SystemExit('이름 규칙 없음: ' + ti)
for u in UNITS:
    T = load(u); M = {}
    for t in T:
        if not isjb(t): continue
        old = t['short'] if t['short'] not in (t.get('alias') or []) else t['short']
        full, lab = name(t)
        alias = sorted(set((t.get('alias') or []) + ([t['short']] if t['short'] != full else [])))
        lab = re.sub(r' · \d+문항$', '', re.sub(r'^족보 ', '', full))   # 진도표 칸도 자세히(문항 수만 뺌)
        M[t['id']] = [full, lab, alias]
        print(u, t['id'], '|', full, '|', lab, '| 예전', alias)
    assert len({v[0] for v in M.values()}) == len(M)   # 이름이 겹치면 시트 기록이 섞임
    if 'emit' in sys.argv:
        p = '/home/claude/proj/data/%s.js' % u; src = open(p, encoding='utf-8').read()
        src = re.sub(r'\n?/\* JB-NAMES.*?/\* /JB-NAMES \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
        src += ('/* JB-NAMES: 12/3 족보 시험 이름 자세히 (gen/jbnames/build.py · short=앱·시트 이름, alias=예전 이름, jbLabel=진도표 칸) */\n'
                '(function(){var P=window.PKG,M=%s;(P.tests||[]).forEach(function(t){var m=M[t.id];if(!m)return;t.short=m[0];t.jbLabel=m[1];t.alias=m[2];});})();\n'
                '/* /JB-NAMES */\n') % json.dumps(M, ensure_ascii=False)
        open(p, 'w', encoding='utf-8').write(src)
