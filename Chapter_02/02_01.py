def model(x):
    return 5*x/(10+x)

samples = [1,2,5,10,20,50,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
