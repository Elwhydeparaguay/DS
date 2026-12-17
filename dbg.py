import os, sys
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'main.py')).read()
src = src.replace('\nmain()\n', '\n')
exec(src)
s = open('/data/data/com.termux/files/home/mf/work/ex1-brief/in/ex1-brief.in').read().split('\n')[1]
cand = [FULL] * 81
for i, ch in enumerate(s):
    if ch != '.':
        cand[i] = 1 << (ord(ch) - 49)
print('clues', sum(1 for c in cand if c & (c - 1) == 0))
ok = propagate(cand)
print('prop ok', ok)
print('unsolved', sum(1 for c in cand if c & (c - 1)))
print(''.join(str(BIT[v]) if v & (v - 1) == 0 else '.' for v in cand))
