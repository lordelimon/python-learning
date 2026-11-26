# Запрашиваем числа
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))

# Запрашиваем действие (это будет строка, например, "+" или "-")
operation = input("Введите операцию (+, -, *, /, swag): ")

# Начинаем проверку: если operation равна "+", то...
if operation == "+":
    result = num1 + num2
    print("Результат:", result)

# Иначе, если operation равна "-", то...
elif operation == "-":
    result = num1 - num2
    print("Результат:", result)

elif operation =="swag":
    result = num1 ** num2 
    print("Результат", result)

# Иначе, если operation равна "*", то...
elif operation == "*":
    result = num1 * num2
    print("Результат:", result)

# Иначе, если operation равна "/", то...
elif operation == "/":
    # Добавляем проверку на деление на ноль, чтобы программа не упала с ошибкой
    if num2 == 0:
        print("Ошибка! На ноль делить нельзя.")
    else:
        result = num1 / num2
        print("Результат:", result)

# Если пользователь ввел что-то другое (например, "q" или пробел)
else:
    print("Неизвестная операция. Пожалуйста, используйте +, -, *, swag или /")