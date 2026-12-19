# ДЗ 14, задача 3 «Оценки по фамилиям» (базовая)
# Задачник, задача 3.14.3: https://python-theory-makarov.vercel.app/zadachnik/3-14/index.html#p3
#
# Вводится количество студентов, затем их фамилии (по одной в строке), затем столько же оценок. Для каждого студента выведите строку вида Орлов: 5.
#
# Подсказка: Фамилия и оценка одного студента стоят на одинаковых местах в своих списках.
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   3
#   Орлов
#   Лебедев
#   Воронова
#   5
#   4
#   3
# Вывод:
#   Орлов: 5
#   Лебедев: 4
#   Воронова: 3
#
# Пример 2
# Ввод:
#   1
#   Сидоров
#   2
# Вывод:
#   Сидоров: 2

# Решение

number_students = int(input())

surnames = []
for i in range(number_students):
    surnames.append(input())


grades = []
for s in range(number_students):
    grades.append(int(input()))

for f in range(number_students):
    print(f"{surnames[f]}: {grades[f]}")

