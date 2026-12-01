# 12/1 족보 중복 확인: 받은 족보 PDF가 이미 OMR로 만든 것과 같은지(제목 / 문항 내용) 검사
#  python3 jbcheck.py index            : /mnt/user-data/uploads 의 족보닷컴 PDF(꼬리표 I410-) 전부 → jbreg.json (제목, 문항별 지문 지문(指紋))
#  python3 jbcheck.py check a.pdf ...  : 새 PDF를 등록부와 대조 → 같은 제목 / 문항 겹침 비율 출력
import sys, os, re, json, subprocess, glob, hashlib
REG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jbreg.json')
def text(p):
    try: return subprocess.check_output(['pdftotext', '-layout', p, '-'], stderr=subprocess.DEVNULL).decode('utf-8', 'ignore')
    except Exception: return ''
def info(p):
    t = text(p)
    if 'I410-' not in t and '족보' not in t: return None
    t = t.split('정답 및 해설')[0]
    head = ''
    for ln in t.splitlines():
        m = re.search(r'\[([^\]]{2,20})\]\s*(\S.*?(?:\)|미|배|당|천재|비상|능률|지학사|YBM|금성)\S*)\s*$', ln.strip())
        if m: head = (m.group(1) + ' ' + m.group(2)).strip(); break
    if not head:
        for ln in t.splitlines()[:6]:
            if re.search(r'\d+\.\s*\S', ln) and ('_' in ln): head = ln.strip(); break
    # 문항 지문: 영어 문장만 모아 8단어 묶음(shingle) 해시
    words = re.findall(r"[A-Za-z']+", t)
    sh = set()
    for i in range(0, max(0, len(words) - 8)):
        sh.add(hashlib.md5(' '.join(w.lower() for w in words[i:i + 8]).encode()).hexdigest()[:10])
    qn = len(set(re.findall(r'(?m)^\s*(\d{1,2})\.\s', t)))
    return {'file': os.path.basename(p), 'head': head, 'qn': qn, 'sh': sorted(sh)}
def index():
    R = []
    for p in sorted(glob.glob('/mnt/user-data/uploads/*.pdf')):
        x = info(p)
        if x and x['sh']: R.append(x)
    json.dump(R, open(REG, 'w'), ensure_ascii=False)
    print('등록', len(R)); [print(' ', r['head'] or '(제목 못 읽음)', '·', r['file'][:60]) for r in R]
def check(ps):
    R = json.load(open(REG))
    for p in ps:
        x = info(p)
        if not x: print(p, '→ 족보 텍스트를 못 읽음(스캔본?) — 제목으로만 확인'); continue
        print('■', x['head'] or os.path.basename(p))
        hits = []
        for r in R:
            if r['file'] == os.path.basename(p): continue
            a, b = set(x['sh']), set(r['sh'])
            ov = len(a & b) / max(1, min(len(a), len(b)))
            same_head = x['head'] and r['head'] and re.sub(r'\s', '', x['head']) == re.sub(r'\s', '', r['head'])
            if ov >= 0.30 or same_head: hits.append((ov, same_head, r))
        hits.sort(key=lambda h: -h[0])
        if not hits: print('   새 족보 — 이전에 받은 족보와 겹치지 않음')
        for ov, sh_, r in hits[:5]: print('   ⚠ 겹침 %.0f%%%s · %s · %s' % (ov * 100, ' · 같은 제목' if sh_ else '', r['head'], r['file'][:50]))
if __name__ == '__main__':
    if sys.argv[1] == 'index': index()
    else: check(sys.argv[2:])
