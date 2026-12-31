def model(x):
    return max(0,100-x)

samples = [0,20,40,60,80,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
