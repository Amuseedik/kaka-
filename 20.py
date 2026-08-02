# import time
#
# numbers = [14, 7, 5, 4, 99, 55, 34, 43, 12, 85]
#
# start = time.time()
#
# n = len(numbers)
# i = 0
#
#
# while i < n - 1:
#     j = 0
#     while j < n - 1 - i:
#         if numbers[j] > numbers[j + 1]:
#             numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
#         j += 1
#     i += 1
#
# end = time.time()
#
#
# even_numbers = []
#
# i = 0
# while i < len(numbers):
#     if numbers[i] % 2 == 0:
#         even_numbers.append(numbers[i])
#     i += 1
#
# print("Отсортированный список:", numbers)
# print("Длина списка:", len(numbers))
# print("Второй по величине элемент:", numbers[-2])
# print("Четные числа:", even_numbers)
# print("Время сортировки:", end - start, "секунд")
# heroes = {"Бэтмен": 40, "Флэш": 75, "Халк": 60}
#
# name = input("Введите имя героя: ")
#
# if name in heroes:
#     print("очки:", heroes[name])
# else:
#     heroes[name] = 0
#     print("Герой добавлен с 0 очков.")
#
# print("c  ловарь героев:")
# for hero, points in heroes.items():
#     print(hero, "", points)
#
#
# max_hero = ""
# max_points = -1
#
# for hero, points in heroes.items():
#     if points > max_points:
#         max_points = points
#         max_hero = hero
#
# print("герой с наибольшим количеством очков:")
# print(max_hero, "", max_points)
#
#
# sum_points = 0
#
# for points in heroes.values():
#     sum_points += points
#
# average = sum_points / len(heroes)
# print("среднее количество очков:", round(average, 2))

