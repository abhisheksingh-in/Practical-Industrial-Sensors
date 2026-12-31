def model(x):
    return 0.041*(200-x)

samples = [0,10,20,25,30,40,50]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
