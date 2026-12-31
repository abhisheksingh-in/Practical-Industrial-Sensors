k = 8 / 20**2
runs = [(20, 8), (30, 18), (30, 24)]
for flow, drop in runs:
    expected = k * flow**2
    extra = drop - expected
    print(flow, expected, extra)
