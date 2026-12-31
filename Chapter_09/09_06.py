for phase in range(5):
    times = range(phase, 16, 5)
    high = [t for t in times if 2 <= t < 6]
    print(phase, high, bool(high))
