import random

def create_array_manual(rows, cols):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            while True:
                try:
                    val = int(input(f"Введите элемент [{i}][{j}]: "))
                    row.append(val)
                    break
                except ValueError:
                    print("Ошибка: введите целое число.")
        matrix.append(row)
    return matrix


def create_array_auto(rows, cols):
    return [[random.randint(-100, 100) for _ in range(cols)] for _ in range(rows)]


def view_array(matrix):
    if matrix is None:
        print("Массив ещё не создан! Сначала выполните пункты 1 и 2.")
        return

    print("\n--- Текущий массив ---")
    for row in matrix:
        print(" ".join(f"{val:5d}" for val in row))
