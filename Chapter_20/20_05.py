def model(x):
    return 180000/(20000*x/100-2000)

samples = [20,30,40,50,60,80,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
