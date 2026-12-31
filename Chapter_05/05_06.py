from math import exp
def probe(t, tau):
    return 80 - 60*exp(-t/tau)
for t in [0, 4, 10, 20, 60, 120]:
    a, b = probe(t, 4), probe(t, 20)
    print(t, round(a, 2), round(b, 2))
