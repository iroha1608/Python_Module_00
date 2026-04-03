def ft_plant_age():
    age = int(input("Enter plant age days: "))
    if 60 < age:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
