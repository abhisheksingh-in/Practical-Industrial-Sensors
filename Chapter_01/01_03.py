def model(x):
    return round(x,1)

samples = [49.81,49.86,49.91,49.94,
           49.96,50.01,50.04,50.09]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
