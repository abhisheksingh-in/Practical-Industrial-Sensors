def model(x):
    return 21-12-0.02*(250+x)

samples = [0,50,100,150,200,250,300]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
