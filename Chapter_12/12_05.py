def model(x):
    return 60*120/x

samples = [50,75,100,150,200,300]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
