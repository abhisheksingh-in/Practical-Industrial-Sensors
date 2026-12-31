rows = [(20,450), (25,500),
        (30,550), (30,594)]
for t, raw in rows:
    ref = raw / (1 + .02*(t-25))
    print(t, raw, round(ref, 1))
