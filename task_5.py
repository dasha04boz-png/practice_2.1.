import json
import os

def load_books():
    if not os.path.exists('library.json'):
        return []

    with open('library.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def save_books(books):
    with open('library.json', 'w', encoding='utf-8') as f:
        json.dump(books, f, ensure_ascii=False, indent=2)

def create_initial_books():
    if not os.path.exists('library.json'):
        initial_books = [
            {
                "id": 1,
                "title": "Мастер и Маргарита",
                "author": "Булгаков",
                "year": 1967,
                "available": True
            },
            {
                "id": 2,
                "title": "Преступление и наказание",
                "author": "Достоевский",
                "year": 1866,
                "available": True
            }
        ]
        save_books(initial_books)
        print("[файл library.json создан]")

def show_all_books(books):
    if not books:
        print("в библиотеке нет книг")
        return

    print("\n" + "-"*20)
    print(f"{'ID':<5} {'Название':<30} {'Автор':<20} {'Год':<6} {'Статус':<8}")
    print("-"*20)

    for book in books:
        status = "доступна" if book['available'] else "взята"
        print(f"{book['id']:<5} {book['title']:<30} {book['author']:<20} {book['year']:<6} {status}")
    print("-"*20)

def search_books(books):
    print("\n[поиск книг]\n1. по автору\n2. по названию")

    choice = input("1 или 2? ")

    found = []
    if choice == '1':
        query = input("введите автора: ").lower()
        found = [b for b in books if query in b['author'].lower()]
    elif choice == '2':
        query = input("введите название: ").lower()
        found = [b for b in books if query in b['title'].lower()]
    else:
        print("этого варианта нету")
        return

    if found:
        print(f"найдено {len(found)}")
        show_all_books(found)
    else:
        print("книга не найдена")

def add_book(books):
    print("[добавление книги]")

    if books:
        new_id = max([b['id'] for b in books]) + 1
    else:
        new_id = 1

    title = input("название: ")
    author = input("автор: ")

    while True:
        try:
            year = int(input("год издания: "))
            break
        except ValueError:
            print("год должен быть числом")

    new_book = {
        "id": new_id,
        "title": title,
        "author": author,
        "year": year,
        "available": True
    }

    books.append(new_book)
    save_books(books)
    print(f"книга '{title}' добавлена с id {new_id}")

def toggle_available(books):
    print("\n[изменение статуса]")

    try:
        book_id = int(input("введите id книги: "))
    except ValueError:
        print("id должен быть числовым")
        return

    for book in books:
        if book['id'] == book_id:
            book['available'] = not book['available']
            status = "доступна" if book['available'] else "взята"
            save_books(books)
            print(f"статус книги '{book['title']}' изменён на '{status}'")
            return

    print(f"книга с id {book_id} не найдена")

def delete_book(books):
    print("[удаление книги]")

    try:
        book_id = int(input("чтобы удалить книгу введите её id: "))
    except ValueError:
        print("id должен быть числовым")
        return

    for i, book in enumerate(books):
        if book['id'] == book_id:
            confirm = input(f"удалить книгу '{book['title']}'? (да/нет): ").lower()
            if confirm == 'да':
                books.pop(i)
                save_books(books)
                print("[книга удалена]")
            else:
                print("[удаление отменено]")
            return

    print(f"книга с id {book_id} не найдена")

def export_available(books):
    print("[экспорт доступных книг]")

    available = [b for b in books if b['available']]

    if not available:
        print("доступных книг для экспорта нету")
        return

    with open('available_books.txt', 'w', encoding='utf-8') as f:
        f.write("[список доступных книг]\n")
        f.write("-"*20 + "\n")
        for book in available:
            f.write(f"{book['id']}. {book['title']} - {book['author']} ({book['year']})\n")
        f.write("-"*20 + "\n")
        f.write(f"всего книг: {len(available)}")

    print(f"экспортировано {len(available)} книг в available_books.txt")

def main():
    print("[система учёта книг]")
    print("-"*20)

    create_initial_books()

    while True:
        books = load_books()

        print("\n[меню]")
        print("1. Просмотр всех книг")
        print("2. Поиск книг")
        print("3. Добавить книгу")
        print("4. Изменить статус")
        print("5. Удалить книгу")
        print("6. Экспорт доступных книг")
        print("7. Выход")

        choice = input("выберите действие (1-7): ")

        match choice:
            case '1':
                show_all_books(books)
            case '2':
                search_books(books)
            case '3':
                add_book(books)
            case '4':
                toggle_available(books)
            case '5':
                delete_book(books)
            case '6':
                export_available(books)
            case '7':
                print("[программа завершена]")
                break
            case _:
                print("введите число от 1 до 7")

        input("\n[нажмите enter для продолжения]")

if __name__ == "__main__":
    main()