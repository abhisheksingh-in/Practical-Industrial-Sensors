from math import sin, cos, pi, hypot
t = [i/400 for i in range(400)]
y = [2*sin(50*pi*s)+.4*cos(150*pi*s)
     for s in t]
for f in (25, 50, 75):
    a = [2*pi*f*s for s in t]
    c = sum(v*cos(r) for v,r in zip(y,a))
    d = sum(v*sin(r) for v,r in zip(y,a))
    print(f, round(2*hypot(c,d)/len(t), 3))
