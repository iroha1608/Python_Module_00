def ft_count_harvest_iterative():
    count = int(input("Days until harvest: "))
    r = range(1, count + 1)
    i = 0
    while i < count:
        print(f"Day {r[i]}")
        i += 1
    print("Harvest time!")
