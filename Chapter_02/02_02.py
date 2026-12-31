def model(x):
    return min(5,max(0,2.5+0.25*x))

samples = [-12,-10,-5,0,5,10,12]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
