import os
#import Path посмотртеть сюда в интернете

def simple_calculator():
    print("Калькулятор")
    
    num1_input = input("1. Введите число: ")
    num1 = float(num1_input)
    if num1.is_integer():
        num1 = int(num1)
    
    while True:
        operation = input("\nВыберите операцию (+, -, *, /): ")
        if operation in ['+', '-', '*', '/']:
            break
        elif operation.lower() == 'esc':
            return
        print("Неверная операция! Повторите или нажмите Esc")
    
    num2_input = input("3. Введите второе число: ")
    num2 = float(num2_input)
    if num2.is_integer():
        num2 = int(num2)
    
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 == 0:
            print("Ошибка: деление на ноль!")
            return
        result = num1 / num2
    
    if isinstance(result, float) and result.is_integer(): # type: ignore
        result = int(result)
    
    print(f"\n4. Результат: {num1} {operation} {num2} = {result}")   # type: ignore
    
    # разобраться почему os.getcwd() не работает через командую строку
    file_path = os.path.join(os.getcwd(), "calculator_log.txt")
    
    with open(file_path, "a", encoding="utf-8") as file:
        file.write(f"{num1} {operation} {num2} = {result}\n")  # type: ignore
    
    print(f"Операция сохранена в файл: {file_path}")

simple_calculator()