def model(x):
    return x/125

samples = [0,1,10,50,125,250,500]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
