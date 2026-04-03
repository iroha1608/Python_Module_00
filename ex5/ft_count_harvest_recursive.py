def ft_count_harvest_recursive():
    def count_recursive(current, count):
        if count < 1:
            return
        print(f"Day {current}")
        count_recursive(current + 1, count - 1)
    count = int(input("Days until harvest: "))
    count_recursive(1, count)
    print("Harvest time!")
