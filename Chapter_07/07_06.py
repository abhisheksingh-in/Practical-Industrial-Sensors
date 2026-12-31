a = [(0, 0), (10, 12), (40, 24), (60, 0)]
linear = hold = 0
for (t,q), (u,r) in zip(a, a[1:]):
    dt = (u-t)/60
    linear += (q+r)*dt/2
    hold += q*dt
print("linear L", linear)
print("held L", hold)
