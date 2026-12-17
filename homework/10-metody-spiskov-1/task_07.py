# ДЗ 10, задача 7 «Два филиала» (средняя)
# Задачник, задача 3.10.7: https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p7
#
# Вводятся количество изделий первого филиала и их артикулы, затем то же для второго филиала. Соберите общий список: сначала изделия первого, потом второго. Выведите его и количество изделий: Всего: 5.
#
# Подсказка: extend() дописывает содержимое второго списка в конец первого.
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   2
#   11
#   12
#   3
#   21
#   22
#   23
# Вывод:
#   [11, 12, 21, 22, 23]
#   Всего: 5
#
# Пример 2
# Ввод:
#   0
#   1
#   5
# Вывод:
#   [5]
#   Всего: 1
#
# Пример 3
# Ввод:
#   1
#   7
#   0
# Вывод:
#   [7]
#   Всего: 1

# Решение

count_first = int(input())
first_branch = []
for i in range(count_first):
    first_branch.append(int(input()))

count_second = int(input())
second_branch = []
for s in range(count_second):
    second_branch.append(int(input()))

all_items = first_branch.copy()
all_items.extend(second_branch)

print(all_items)
print(f"Всего: {len(all_items)}")


