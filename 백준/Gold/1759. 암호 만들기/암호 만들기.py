import sys

C, L = map(int, sys.stdin.readline().strip().split())
s = list(sys.stdin.readline().strip().split())
s.sort()

include = [0] * L

cases = []

def promising(level, mo, ja):
    return mo+ja < C and level < L

def solve(level, mo, ja):
    if mo+ja == C and mo >= 1 and ja >= 2:
        cases.append(''.join(s[i] for i in range(L) if include[i]))
        return

    if(promising(level, mo, ja)):
        include[level] = 0
        solve(level+1, mo, ja)
        include[level] = 1

        if s[level] in ('a', 'e', 'i', 'o', 'u'):
            solve(level+1, mo+1, ja)
        else:
            solve(level+1, mo, ja+1)
        include[level] = 0


solve(0, 0, 0)
print('\n'.join(sorted(cases)))
