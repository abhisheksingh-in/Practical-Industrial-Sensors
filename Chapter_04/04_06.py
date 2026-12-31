from statistics import mean, stdev
from math import hypot
a = [50.3, 50.5, 50.4, 50.4]
err = mean(a) - 50
repeat = stdev(a) / len(a)**0.5
u = hypot(repeat, 0.12/2, 0.04)
print(f"error {err:.3f} C")
print(f"expanded {2*u:.3f} C")
print("accept", abs(err) + 2*u <= 1)
