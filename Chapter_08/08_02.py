def model(x):
    return 3*x/1000

samples = [750,800,850,900,950,1000]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
