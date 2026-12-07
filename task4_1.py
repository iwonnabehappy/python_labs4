import math

# 1. Квадраты первых 10 натуральных чисел
squares = [x ** 2 for x in range(1, 11)]
print("1.", squares)

# 2. Словарь дней недели
days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
days_dict = {day: i for i, day in enumerate(days, start=1)}
print("2.", days_dict)

# 3. Множество тегов в нижнем регистре
tags = ["Django", "FastAPI", "Numpy", "PYTHON", "Pandas", "FASTAPI", "Python", "random"]
tags_set = {tag.lower() for tag in tags}
print("3.", tags_set)

# 4. Только четные числа
numbers = [1, 3, 4, 87, 98, 15, 7, 4]
even_numbers = [num for num in numbers if num % 2 == 0]
print("4.", even_numbers)

# 5. Словарь факториалов от 1 до 5
factorials = {n: math.factorial(n) for n in range(1, 6)}
print("5.", factorials)
