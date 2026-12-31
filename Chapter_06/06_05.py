def model(x):
    return 8*(1-x/100)

samples = [0,1,2,5,10,20]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
