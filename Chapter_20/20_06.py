plans = [("fill",24000,18000,2000),
         ("count",9000,7500,800),
         ("motor",30000,21000,4000)]
for name,start,gross,cost in plans:
    for share in (1,.6):
        net = 3*(gross*share-cost)-start
        print(name, share, round(net))
