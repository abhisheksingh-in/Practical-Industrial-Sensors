counts = [65530, 4, 18, 65534, 2]
total = 0
for a,b in zip(counts, counts[1:]):
    step = (b-a+32768) % 65536 - 32768
    total += step
    print(a, b, step, total)
