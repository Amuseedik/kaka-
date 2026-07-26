# Задание 1.1
speeds = [180, 220, 195, 260, 150]

new_speeds = [round(x * 1.15) for x in speeds]

print(new_speeds)


# Задание 1.2
armor = [45, 90, 30, 75, 60, 95, 20]

new_armor = [x for x in armor if x > 50]

print(new_armor)


# Задание 2.1
fuel = lambda расхад, растояние: расхад * растояние / 100

result = fuel(8, 350)

print(result)


# Задание 2.2
to_miles = lambda x: round(x * 0.621371, 1)

print(to_miles(100))
print(to_miles(200))
print(to_miles(300))


# Задание 3.1
distances = [120, 340, 75, 500, 210]

miles = list(map(lambda x: round(x * 0.621371, 1), distances))

print(miles)


# Задание 3.2
names = ["Молния-X", "Феникс GT", "Ночная Тень", "Титан", "Вихрь"]

lengths = list(map(lambda x: len(x), names))

print(lengths)


# Задание 4.1
fuel = [80, 45, 20, 95, 60, 15, 100]

ready = list(filter(lambda x: x >= 50, fuel))

print(ready)


# Задание 4.2
speeds2 = [120, 340, 90, 410, 275, 60]

fast = list(filter(lambda x: x > 200, speeds2))

print(fast)


# Бонус
fleet = [
    ("Молня-X", 320, 85),
    ("Феник GT", 180, 40),
    ("Ночная Тенъ", 250, 95),
    ("Титан", 90, 100),
    ("Вихр", 410, 55)
]

result = [x[0] for x in fleet if x[1] > 200 and x[2] > 50]

print(result)