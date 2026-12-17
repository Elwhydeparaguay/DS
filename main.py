import os, sys

FULL = 0x1FF
POP = bytes(bin(i).count('1') for i in range(512))
BIT = [0] * 512
for _i in range(9):
    BIT[1 << _i] = _i + 1

PEERS = []
for _i in range(81):
    _r, _c = _i // 9, _i % 9
    _b = (_r // 3) * 3 + _c // 3
    _u = []
    for _j in range(81):
        if _j == _i:
            continue
        _jr, _jc = _j // 9, _j % 9
        if _jr == _r or _jc == _c or (_jr // 3) * 3 + _jc // 3 == _b:
            _u.append(_j)
    PEERS.append(tuple(_u))

ROWS = [tuple(range(r * 9, r * 9 + 9)) for r in range(9)]
COLS = [tuple(range(c, 81, 9)) for c in range(9)]
BXS = [tuple((br + r) * 9 + bc + c for r in range(3) for c in range(3))
       for br in (0, 3, 6) for bc in (0, 3, 6)]
GROUPS = ROWS + COLS + BXS

PLACE = [1 << v for v in range(9)]
CLEAR = [(~b) & FULL for b in PLACE]


def main():
    inp_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    inp = None
    if os.path.isdir(inp_dir):
        fs = os.listdir(inp_dir)
        if fs:
            inp = os.path.join(inp_dir, fs[0])
    if inp is None:
        inp = sys.argv[1]
    with open(inp, 'rb') as f:
        lines = f.read().split(b'\n')
    t = int(lines[0])
    out = []
    cache = {}
    for i in range(1, t + 1):
        p = lines[i]
        r = cache.get(p)
        if r is None:
            r = solve(p.decode())
            cache[p] = r
        out.append(r)
    res = '\n'.join(out) + '\n'
    if os.path.isdir(out_dir):
        name = os.path.basename(inp)
        if not name.endswith('.in'):
            name = 'out'
        else:
            name = name[:-3] + '.out'
        p = os.path.join(out_dir, name)
    else:
        p = sys.argv[2]
    with open(p, 'w') as f:
        f.write(res)


def solve(s):
    cand = [FULL] * 81
    for i, ch in enumerate(s):
        if ch != '.':
            cand[i] = PLACE[ord(ch) - 49]
    if not propagate(cand):
        return s
    if search(cand):
        return ''.join(str(BIT[v]) for v in cand)
    return s


def propagate(cand):
    """Naked singles and hidden singles to a fixed point; False on contradiction."""
    while True:
        changed = False
        for i in range(81):
            ci = cand[i]
            if not ci:
                return False
            if ci & (ci - 1) == 0:
                nb = CLEAR[ci.bit_length() - 1]
                for j in PEERS[i]:
                    cj = cand[j]
                    if cj & ci:
                        nv = cj & nb
                        if not nv:
                            return False
                        cand[j] = nv
                        changed = True
        for g in GROUPS:
            o = 0
            for j in g:
                o |= cand[j]
            if o != FULL:
                return False
            for v in range(9):
                b = PLACE[v]
                if not o & b:
                    return False
                spot = -1
                n = 0
                for j in g:
                    cj = cand[j]
                    if cj & b:
                        if cj == b:
                            n = 2
                            break
                        spot = j
                        n += 1
                if n == 1 and cand[spot] != b:
                    cand[spot] = b
                    changed = True
        if not changed:
            return True


def search(cand):
    best = -1
    bestcount = 10
    for i in range(81):
        c = cand[i]
        n = POP[c]
        if n > 1 and n < bestcount:
            bestcount = n
            best = i
            if n == 2:
                break
    if best < 0:
        return True
    m = cand[best]
    while m:
        b = m & -m
        m ^= b
        nc = cand[:]
        nc[best] = b
        if propagate(nc) and search(nc):
            cand[:] = nc
            return True
    return False


main()
