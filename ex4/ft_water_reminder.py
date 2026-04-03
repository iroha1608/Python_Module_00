def ft_water_reminder():
    water = int(input("Days since last watering: "))
    if 2 < water:
        print("Water the plants!")
    elif 0 <= water <= 2:
        print("Plants are fine.")
