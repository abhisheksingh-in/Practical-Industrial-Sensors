def model(x):
    return 2.4*x

samples = [750,800,850,900,950,1000]
for x in samples:
    print(f"{x:10g}  {model(x):12.6g}")
