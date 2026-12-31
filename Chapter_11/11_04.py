def model(x):
    return sum(v<x for v in
               [190,115,68,30,42,85,155])

samples = [30,50,70,90,110,130,160]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
