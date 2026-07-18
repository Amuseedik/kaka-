import random
import time

heroes = ["Бэтмен", "Флэш", "Железный человек", "Человек-паук"]
cars = ["Бэтмобиль", "Кроссовки-молнии", "Audi R8", "Паутинамобиль"]

speed = {
    "Бэтмобиль": 320,
    "Кроссовки-молнии": 700,
    "Audi R8": 330,
    "Паутинамобиль": 290
}

while True:
    print("\n==== ГАРАЖ СУПЕРГЕРОЯ ====")
    print("1 - Показать всех героев и машины")
    print("2 - Узнать скорость машины")
    print("3 - Устроить гонку")
    print("4 - Статистика гаража")
    print("5 - Быстрые машины (>300)")
    print("0 - Выход")

    try:
        menu = int(input("Выберите пункт: "))
    except:
        print("Введите число!")
        continue

    if menu == 1:
        print()
        for i, (hero, car) in enumerate(zip(heroes, cars), 1):
            print(i, "-", hero, "-", car)

    elif menu == 2:
        print("\nМашины:")
        for car in speed:
            print(car, "-", speed[car], "км/ч")

        name = input("Введите название машины: ")

        if name in speed:
            print("Скорость:", speed[name], "км/ч")
        else:
            print("Такой машины в гараже нет!")

    elif menu == 3:
        order = heroes.copy()
        random.shuffle(order)

        print("\nПорядок старта:")
        for h in order:
            print(h)

        print("\nОбратный отсчёт")
        for i in [3, 2, 1]:
            print(i)
            time.sleep(1)
        print("ПОЕХАЛИ!")

        result = {}

        for h in order:
            t = round(random.uniform(10, 20), 2)
            result[h] = t
            print(h, "-", t, "сек")
            time.sleep(0.5)

        finalists = random.sample(order, 2)
        print("\nВ финал вышли:")
        for h in finalists:
            print(h)

        winner = min(result, key=result.get)
        loser = max(result, key=result.get)

        print("\nПобедитель:", winner)

        best = min(result.values())
        worst = max(result.values())
        total = round(sum(result.values()), 2)
        diff = round(worst - best, 2)

    elif menu == 4:
        try:
            print("\nСтатистика:")
            print("Лучшее время:", best)
            print("Худшее время:", worst)
            print("Сумма всех кругов:", total)
            print("Среднее время:", round(total / len(result), 2))
            print("Победитель обогнал последнего на", diff, "сек")
            print("Победитель:", winner)
        except:
            print("Сначала проведите гонку!")

    elif menu == 5:
        print("\nБыстрые машины:")
        found = False
        for car in speed:
            if speed[car] > 300:
                print(car, "-", speed[car], "км/ч")
                found = True
        if not found:
            print("Нет таких машин.")

    elif menu == 0:
        print("Гараж закрывается.")
        break

    else:
        print("Нет такого пункта!")

