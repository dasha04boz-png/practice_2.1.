def create_file():
    print("введите любые 5 строчек:")
    lines = []

    for a in range(1, 6):
        line = input(f"строка {a}: ")
        lines.append(line)

    with open('text.txt', 'w', encoding='utf-8') as f:
        for line in lines:
            f.write(line + '\n')
    print("файл готов")

def analyze():
    with open('text.txt', 'r', encoding='utf-8') as f:
        lines = [line.rstrip('\n') for line in f.readlines()]

    lcount = len(lines)
    wcount = sum(len(line.split()) for line in lines)
    long = max(lines, key=len) if lines else ""

    return lcount, wcount, long

def print_result(count, words, long):
    print("=== реультат ===")
    print(f"1. кол-во строк: {count}")
    print(f"2. кол-во слов: {words}")
    print(f"3. самая длинная строка '{long}' (состоит из {len(long)} символов)")

def save_file(count, words, long):
   with open('text.txt', 'a', encoding='utf-8') as f:
       f.write("~"*20 + "\n")
       f.write("=== реультат ===\n")
       f.write(f"1. кол-во строк: {count}\n")
       f.write(f"2. кол-во слов: {words}\n")
       f.write(f"3. самая длинная строка '{long}' (состоит из {len(long)} символов) \n")
       f.write("~"*20)
   print("\nрезультат был сохранён в файле text.txt")

def main():
    while True:
        try:
            create_file()

            lcount, wcoun, long = analyze()
            print_result(lcount, wcoun, long)

            save_file(lcount, wcoun, long)

            while True:
                choice = input("ввести ещё текст и проанализировать? (да/нет): ").lower()
                if choice in ['да', 'нет']:
                    break
                print("введите да или нет (с маленькой буквы)")

            if choice == 'нет':
                print("пока")
                break

        except Exception as e:
            print(f"ошибка: {e}")

            while True:
                choice = input("попробовать ещё раз? (да/нет): ").lower()
                if choice in ['да', 'нет']:
                    break
                print("введите да или нет (с маленькой буквы)")

            if choice == 'нет':
                print("пока")
                break

if __name__ == "__main__":
    main()