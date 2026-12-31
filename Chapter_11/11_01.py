def model(x):
    return 1000*x/1600

samples = [40,60,80,100,120,160]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
