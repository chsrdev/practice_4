from matrix_functions import func_19, func_23, func_29, func_31, func_6
from array_operations import create_array_manual, create_array_auto

def functions_menu(matrix: list[list[int]]):
    if matrix is None:
        print("Массив ещё не создан! Сначала выполните пункты 1 и 2.")
        return

    while True:
        print("\n--- Выполнение функций (Вариант 1) ---")
        print("а. [№6] Вычислить сумму элементов каждого столбца и строки")
        print("б. [№19] Поменять местами первый и последний столбец")
        print("в. [№23] Найти сумму элементов на главной диагонали")
        print("г. [№29] Заменить элементы, меньшие суммы 1-й строки, на эту сумму")
        print("д. [№31] Сумма положительных элементов в строках без нулей")
        print("е. Назад")

        choice = input("Выберите пункт (а-е): ").strip().lower()

        if choice in ("а", "a"):
            func_6(matrix)
        elif choice in ("б", "b"):
            func_19(matrix)
        elif choice in ("в", "v"):
            func_23(matrix)
        elif choice in ("г", "g"):
            func_29(matrix)
        elif choice in ("д", "d"):
            func_31(matrix)
        elif choice in ("е", "e"):
            break
        else:
            print("Некорректный ввод. Введите букву от а до е.")


def create_array_menu(rows: int, cols: int, current_matrix: list[list[int]]):
    if rows is None or cols is None:
        print("Сначала задайте размер массива (пункт 1)!")
        return current_matrix

    while True:
        print("\n--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически (случайные числа от 0 до 100)")
        print("3. Назад")

        sub_choice = input("Выберите способ создания: ").strip()

        if sub_choice == "1":
            matrix = create_array_manual(rows, cols)
            print("Массив успешно заполнен вручную.")
            return matrix
        elif sub_choice == "2":
            matrix = create_array_auto(rows, cols)
            print("Массив успешно заполнен случайными числами.")
            return matrix
        elif sub_choice == "3":
            return current_matrix
        else:
            print("Некорректный ввод. Введите число от 1 до 3.")