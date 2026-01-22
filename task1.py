# Визначення класу Teacher
from dataclasses import dataclass, field
from copy import deepcopy


@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: set[str]
    assigned_subjects: set[str] = field(default_factory=set)


def create_schedule(subjects, teachers):
    # Зберігатиме обрані предмети
    chosen_teachers = []
    # Непокриті предмети
    uncovered_subjects = subjects.copy()

    # Coртуємо викладачів за віком
    teachers = sorted(deepcopy(teachers), key=lambda teacher: teacher.age)

    # Поки є непокриті предмети
    while uncovered_subjects:

        if len(teachers) == 0:
            return []

        # Знайдемо викладача, який може викладати найбільшу кількість непокритих предметів
        best_subset = max(
            teachers,
            key=lambda teacher: len(teacher.can_teach_subjects & uncovered_subjects),
        )

        covered = best_subset.can_teach_subjects & uncovered_subjects

        if len(covered) == 0:
            return []

        best_subset.assigned_subjects = covered

        # Додаємо цього викладача до списку обраних
        chosen_teachers.append(best_subset)

        # Видаляємо покриті предмети з множини непокритих
        uncovered_subjects -= covered
        teachers.remove(best_subset)

    return chosen_teachers


if __name__ == "__main__":
    # Множина предметів
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}
    # Створення списку викладачів
    teachers = [
        Teacher(
            first_name="Олександр",
            last_name="Іваненко",
            age=45,
            email="o.ivanenko@example.com",
            can_teach_subjects={"Математика", "Фізика"},
        ),
        Teacher(
            first_name="Марія",
            last_name="Петренко",
            age=38,
            email="m.petrenko@example.com",
            can_teach_subjects={"Хімія"},
        ),
        Teacher(
            first_name="Сергій",
            last_name="Коваленко",
            age=50,
            email="s.kovalenko@example.com",
            can_teach_subjects={"Інформатика", "Математика"},
        ),
        Teacher(
            first_name="Наталія",
            last_name="Шевченко",
            age=29,
            email="n.shevchenko@example.com",
            can_teach_subjects={"Біологія", "Хімія"},
        ),
        Teacher(
            first_name="Дмитро",
            last_name="Бондаренко",
            age=35,
            email="d.bondarenko@example.com",
            can_teach_subjects={"Фізика", "Інформатика"},
        ),
        Teacher(
            first_name="Олена",
            last_name="Гриценко",
            age=42,
            email="o.grytsenko@example.com",
            can_teach_subjects={"Біологія"},
        ),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(
                f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}"
            )
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)} \n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
