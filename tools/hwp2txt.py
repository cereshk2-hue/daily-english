# 최소 HWP5 텍스트 추출기 (OLE 복합 문서 → BodyText/SectionN → PARA_TEXT). 사용: python3 hwp2txt.py file.hwp
import struct, sys, zlib
def ole(path):
    d = open(path, 'rb').read()
    ss = 1 << struct.unpack_from('<H', d, 30)[0]; mss = 1 << struct.unpack_from('<H', d, 32)[0]
    nfat, dir0, cutoff, mini0, nmini, difat0, ndifat = struct.unpack_from('<I I 4x I I I I I', d, 44)
    sec = lambda i: d[512 + i * ss: 512 + (i + 1) * ss]
    difat = list(struct.unpack_from('<109I', d, 76))
    x = difat0
    while x not in (0xFFFFFFFE, 0xFFFFFFFF) and ndifat:
        s = sec(x); difat += list(struct.unpack_from('<%dI' % (ss // 4 - 1), s)); x = struct.unpack_from('<I', s, ss - 4)[0]; ndifat -= 1
    fat = []
    for f in difat[:nfat]: fat += list(struct.unpack_from('<%dI' % (ss // 4), sec(f)))
    def chain(st):
        out = []
        while st < 0xFFFFFFFA: out.append(st); st = fat[st]
        return out
    rd = lambda st: b''.join(sec(i) for i in chain(st))
    dirs = rd(dir0); ents = []
    for k in range(len(dirs) // 128):
        e = dirs[k * 128:(k + 1) * 128]; nl = struct.unpack_from('<H', e, 64)[0]
        name = e[:max(0, nl - 2)].decode('utf-16le'); typ = e[66]
        left, right, child = struct.unpack_from('<III', e, 68); start, size = struct.unpack_from('<IQ', e, 116)
        ents.append(dict(name=name, typ=typ, left=left, right=right, child=child, start=start, size=size))
    root = ents[0]; ministream = rd(root['start'])
    minifat = []
    for i in chain(mini0) if nmini else []: minifat += list(struct.unpack_from('<%dI' % (ss // 4), sec(i)))
    def mrd(st, size):
        out = b''
        while st < 0xFFFFFFFA: out += ministream[st * mss:(st + 1) * mss]; st = minifat[st]
        return out[:size]
    def get(e): return mrd(e['start'], e['size']) if e['size'] < cutoff else rd(e['start'])[:e['size']]
    # 경로 이름 → 엔트리
    paths = {}
    def walk(i, pre):
        if i == 0xFFFFFFFF or i >= len(ents): return
        e = ents[i]; walk(e['left'], pre); walk(e['right'], pre)
        p = pre + '/' + e['name']; paths[p] = e
        if e['typ'] in (1, 5): walk(e['child'], p)
    walk(root['child'], '')
    return paths, get
def text(path):
    P, get = ole(path)
    hdr = get(P['/FileHeader']); comp = struct.unpack_from('<I', hdr, 36)[0] & 1
    secs = sorted([k for k in P if k.startswith('/BodyText/Section')], key=lambda k: int(k.split('Section')[1]))
    out = []
    for k in secs:
        b = get(P[k])
        if comp: b = zlib.decompress(b, -15)
        i = 0
        while i < len(b):
            h = struct.unpack_from('<I', b, i)[0]; tag = h & 0x3FF; size = h >> 20; i += 4
            if size == 0xFFF: size = struct.unpack_from('<I', b, i)[0]; i += 4
            if tag == 67:
                t = b[i:i + size]; s = ''; j = 0
                while j < len(t):
                    c = struct.unpack_from('<H', t, j)[0]
                    if c in (1, 2, 3, 11, 12, 14, 15, 16, 17, 18, 21, 22, 23): j += 16; continue   # 확장 컨트롤(8 wchar)
                    if c in (4, 5, 6, 7, 8, 9, 19, 20): j += 16; s += '\t' if c == 9 else ''; continue
                    if c in (10, 13): s += '\n'; j += 2; continue
                    if c == 24 or c == 30: s += '-'; j += 2; continue
                    if c == 31: s += ' '; j += 2; continue
                    if c < 32: j += 2; continue
                    s += chr(c); j += 2
                out.append(s.rstrip('\n'))
            i += size
    return '\n'.join(out)
if __name__ == '__main__':
    sys.stdout.buffer.write(text(sys.argv[1]).encode('utf-16','surrogatepass').decode('utf-16','replace').encode('utf-8'))
