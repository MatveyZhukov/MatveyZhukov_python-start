# ДЗ 12, задача 7 «Равны и одинаковы» (средняя)
# Задачник, задача 3.12.7: https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p7
#
# Вводятся количество чисел, сами числа и ещё одно, новое число. Создайте список a из первых чисел, список b = a.copy() и c = a. Выведите три строки: a == b: …, a is b: …, a is c: …. Затем добавьте новое число в список через имя c и выведите списки a и b и снова a == b: ….
#
# Подсказка: is проверяет, что это один и тот же объект. Равное содержимое проверяет ==. Имена a и c ведут к одному списку.
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   3
#   1
#   2
#   3
#   4
# Вывод:
#   a == b: True
#   a is b: False
#   a is c: True
#   a: [1, 2, 3, 4]
#   b: [1, 2, 3]
#   a == b: False
#
# Пример 2
# Ввод:
#   0
#   7
# Вывод:
#   a == b: True
#   a is b: False
#   a is c: True
#   a: [7]
#   b: []
#   a == b: False

# Решение

number_of_numbers = int(input())
empty_list_a = []

for i in range(number_of_numbers):
    empty_list_a.append(int(input()))

b = empty_list_a.copy()
c = empty_list_a

print(f"a == b: {empty_list_a == b}")
print(f"a is b: {empty_list_a is b}")
print(f"a is c: {empty_list_a is c}")

new_num = int(input())
c.append(new_num)

print(f"a: {empty_list_a}")
print(f"b: {b}")
print(f"a == b: {empty_list_a == b}")

