import csv

file_name = "products.csv"

products = []

print("товары:")
with open(file_name, 'r', encoding='utf-8', newline="") as file: #открытие и чтение файла
    reader = csv.reader(file)
    for row in reader:
        print(row[0], ' - ', row[1], ' - ', row[2])

while True:
    choice = input("\n добавить товары? (да/нет): ").lower()

    if choice == 'да':
        name = input("что за товар? ")
        price = input("цена? ")
        lot = input("количество? ")

        with open(file_name, 'a', encoding='utf-8', newline="") as file: #дозапись и сохранение новой инфы от пользователя
            writer = csv.writer(file)
            writer.writerow([name, price, lot])

        print("товар добавлен")

    elif choice == 'нет':
        print("хорошо пока")
        break
    else:
        print("ошибка: введите с маленькой буквы да или нет")

print("файл обновлён")