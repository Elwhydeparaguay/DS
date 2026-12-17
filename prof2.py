import sys, time

src = open('/data/data/com.termux/files/home/mf/solver/main.py').read().replace('\nmain()\n', '\n')
exec(src)

p = '.1.4.9.....6.......8.1...29.......925......4...7.2.6.1...8.2..4..2..3..6...5...1.'
cand = [FULL] * 81
for i, ch in enumerate(p):
    if ch != '.':
        cand[i] = PLACE[ord(ch) - 49]
propagate(cand)

# Which phase of propagate burns the time: singles loop vs hidden-singles loop?
singles = 0.0
hidden = 0.0
calls = 0

def p2(c):
    global singles, hidden, calls
    calls += 1
    while True:
        changed = False
        t = time.process_time()
        for i in range(81):
            ci = c[i]
            if not ci:
                singles += (time.process_time() - t) * 1000
                return False
            if ci & (ci - 1) == 0:
                nb = CLEAR[ci.bit_length() - 1]
                for j in PEERS[i]:
                    cj = c[j]
                    if cj & ci:
                        nv = cj & nb
                        if not nv:
                            singles += (time.process_time() - t) * 1000
                            return False
                        c[j] = nv
                        changed = True
        singles += (time.process_time() - t) * 1000
        t = time.process_time()
        for g in GROUPS:
            for v in range(9):
                b = PLACE[v]
                spot = -1
                n = 0
                for j in g:
                    cj = c[j]
                    if cj & b:
                        if cj == b:
                            n = 2
                            break
                        spot = j
                        n += 1
                if n == 0:
                    hidden += (time.process_time() - t) * 1000
                    return False
                if n == 1:
                    if c[spot] != b:
                        c[spot] = b
                        changed = True
        hidden += (time.process_time() - t) * 1000
        if not changed:
            return True

globals()['propagate'] = p2
c = cand[:]
t0 = time.process_time()
search(c)
tot = (time.process_time() - t0) * 1000
print('total', round(tot, 1), 'calls', calls, 'singles_ms', round(singles, 1), 'hidden_ms', round(hidden, 1))
