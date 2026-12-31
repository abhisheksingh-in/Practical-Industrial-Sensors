def model(x):
    return 20*300/(300-x)

samples = [0,1,2,5,10,15]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
