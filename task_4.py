from datetime import datetime

le = '==='
print(le, "КАЛЬКУЛЯТОР", le)
try:
    with open('calculator.log', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        if lines:
            print("\nпоследние 5 операций\n")
            for line in lines[-5:]:
                print(line.strip())
except FileNotFoundError:
    print("история операций пуста")

while True:
    print("\n1. операция\n", "2. очистить лог\n", "3. завершение программы\n")
    choice = input("введите номер: ")

    if choice == '1':
        try:
            num1 = float(input("первое число: "))
            num2 = float(input("второе число: "))
        except ValueError:
            print("введите число!")
            continue

        op = input("выберите опирацию (+, -, *, /): ")

        match op:
            case '+':
                res = num1 + num2
            case '-':
                res = num1 - num2
            case '*':
                res = num1 * num2
            case '/':
                if num2 == 0:
                    print("на 0 делить нельзя")
                    continue
                else:
                    res = num1 / num2
            case _:
                print("увы мой калькулятор не подразумевает такую операцию")
                continue

        print(f"{num1} {op} {num2} = {res}")

        with open('calculator.log', 'a', encoding='utf-8') as f:
            time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{time}] {num1} {op} {num2} = {res}\n")
        print("операция сохранена в calculator.log")

    elif choice == '2':
        with open('calculator.log', 'w', encoding='utf-8') as f:
            f.write('')
        print("история очищена")

    elif choice == '3':
        print("[программа завершена, можете ознакомится с лог-файлом]")
        break

    else:
        print("этого действия нет в программе")
        continue