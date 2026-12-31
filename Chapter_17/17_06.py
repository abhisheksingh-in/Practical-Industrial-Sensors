rows = [(50,1.7),(50,2.4),(60,1.9),
        (80,2.9),(80,3.0),(80,3.1)]
run = 0
for n,(load,y) in enumerate(rows, 1):
    r = y - (.8+.018*load)
    run = run+1 if r > .5 else 0
    print(n, round(r,2), run == 2)
