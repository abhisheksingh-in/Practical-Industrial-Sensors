def model(x):
    return abs((x+50)%100-50)

samples = [0,25,50,75,90,100,110,125]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
