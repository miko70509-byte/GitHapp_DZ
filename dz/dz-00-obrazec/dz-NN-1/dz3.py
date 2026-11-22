# Ввод
height = int(input("Рост, см: "))
age = int(input("Возраст: "))
answer = input("Со взрослым (да/нет): ")

# Проверки
is_tall_enough = height >= 120
is_old_enough = age >= 10
has_adult = answer == "да"
can_ride = is_tall_enough and (is_old_enough or has_adult)

# Вывод
print("Можно на аттракцион:", can_ride)

