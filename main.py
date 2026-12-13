import random
from input_utils import input_array_size
from menu import create_array_menu, functions_menu
from array_operations import view_array

def main():
    rows = None
    cols = None
    matrix = None

    while True:
        print("\n--- Главное меню ---")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            rows, cols = input_array_size()
            matrix = None
            print(f"Размер массива задан: {rows} строк, {cols} столбцов.")
        elif choice == "2":
            matrix = create_array_menu(rows, cols, matrix)
        elif choice == "3":
            view_array(matrix)
        elif choice == "4":
            functions_menu(matrix)
        elif choice == "5":
            print("Выход из программы.")
            break
        else:
            print("Некорректный ввод. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()
    