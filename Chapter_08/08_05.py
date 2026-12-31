def model(x):
    return 9.81*(x+0.4)

samples = [0,0.25,0.5,1,1.5,2]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
