# Ввод
age = int(input("Возраст: "))

# Проверки
is_child = age < 18
is_senior = age >= 65
has_discount = is_child or is_senior

# Вывод
print("Льготный билет:", has_discount)
print("Полный билет:", not has_discount)

