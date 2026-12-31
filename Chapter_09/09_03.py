def model(x):
    return 4*(1-x/100)

samples = [0,20,40,60,75,80,90]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
