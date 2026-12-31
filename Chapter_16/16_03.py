def model(x):
    return 100*(x/100)**3

samples = [0,5,10,20,40,60,80]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
