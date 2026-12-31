def model(x):
    return (200-x)/(200+x)

samples = [10,30,60,90,120,150,180]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
