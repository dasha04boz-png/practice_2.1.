def read_file(): #чтение файла students.txt

    students = []
    with open('students.txt', 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                name, grades_str = line.split(':')
                grades = [int(g) for g in grades_str.split(',')]
                students.append((name, grades))
    return students

def calculate(grades): #расчёт среднего балла
    return sum(grades) / len(grades)

def filter_and_save(students): #фильтр и сохранение студентов с баллом больше 4.0
    filt = []
    best_stud = None
    best_scores = -1

    for name, grades in students:
        scores = calculate(grades)

        if scores > best_scores:
            best_scores = scores
            best_stud = (name, scores)

        if scores > 4.0:
            filt.append((name, grades))

    with open('result.txt', 'w', encoding='utf-8') as f:
        for name, grades in filt:
            grades_str = ','.join(map(str, grades))
            f.write(f"{name}:{grades_str}\n")

    return best_stud, len(filt)

def main():
    try:
        students = read_file()

        if not students: #моя перестраховка на лучай если прогу будут проверять не на прикреплённом файле в папке resource
            print("файл student.txt пуст")
            return

        best_stud, save_count = filter_and_save(students)

        print(f"\n {save_count} студентов со среднем баллом > 4.0 сохранены в новом файле result.txt")

        if best_stud:
            name, scores = best_stud
            print(f"\n студенты с наивысшим баллом: {name} ({scores:.2f})")

    except FileNotFoundError:
        print("файл students.txt нету, может вы не создали его?")
    except Exception as e:
        print(f"ошибка {e}")

if __name__ == "__main__":
    main()