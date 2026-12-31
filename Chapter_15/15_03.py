def model(x):
    return x*0.01

samples = [-100,-50,0,25,50,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
