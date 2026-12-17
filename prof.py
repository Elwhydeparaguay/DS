import sys, time

src = open('/data/data/com.termux/files/home/mf/solver/main.py').read().replace('\nmain()\n', '\n')
exec(src)

p = '.1.4.9.....6.......8.1...29.......925......4...7.2.6.1...8.2..4..2..3..6...5...1.'
cand = [FULL] * 81
for i, ch in enumerate(p):
    if ch != '.':
        cand[i] = PLACE[ord(ch) - 49]
propagate(cand)

# count nodes by depth in a run that also records per-call propagate time
stats = {'nodes': 0, 'prop_ms': 0.0, 'prop_calls': 0}
orig = propagate

def p2(c):
    stats['prop_calls'] += 1
    t = time.process_time()
    r = orig(c)
    stats['prop_ms'] += (time.process_time() - t) * 1000
    return r

globals()['propagate'] = p2

c = cand[:]
t0 = time.process_time()
search(c)
tot = (time.process_time() - t0) * 1000
print('total ms', round(tot, 1), 'prop calls', stats['prop_calls'], 'prop ms', round(stats['prop_ms'], 1))
