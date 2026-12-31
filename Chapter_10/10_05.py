def model(x):
    return max(0,x-0.03)

samples = [0,0.01,0.03,0.05,0.08,0.1]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
