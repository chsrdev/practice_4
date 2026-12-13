import random

def create_array_manual(rows: int, cols: int):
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


def create_array_auto(rows: int, cols: int):
    return [[random.randint(0, 100) for _ in range(cols)] for _ in range(rows)]


def view_array(matrix: list[list[int]]):
    if matrix is None:
        print("Массив ещё не создан! Сначала выполните пункты 1 и 2.")
        return

    print("\n--- Текущий массив ---")
    for row in matrix:
        print(" ".join(f"{val:5d}" for val in row))
