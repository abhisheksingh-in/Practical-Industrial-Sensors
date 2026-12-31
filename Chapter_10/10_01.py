def model(x):
    return round(4*600*x/360)

samples = [0,30,45,90,180,270,360]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
