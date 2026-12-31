def model(x):
    return x*60*32/1000

samples = [1,5,10,25,50,100]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
