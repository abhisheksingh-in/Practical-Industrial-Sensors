rows = [("A",1), ("A",3), ("A",3),
        ("A",2), ("B",1)]
seen = set()
total = 0
for key in rows:
    if key not in seen:
        total += 2
        seen.add(key)
    print(*key, total)
