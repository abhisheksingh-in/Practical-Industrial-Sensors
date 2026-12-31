for ma in [4, 8, 12, 16, 20, 21]:
    if not 4 <= ma <= 20:
        print(ma, "review status")
        continue
    frac = (ma - 4) / 16
    print(ma, 12 * frac, 10 * frac)
