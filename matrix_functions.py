from array_operations import view_array

def func_6(matrix: list[list[int]]):
    print("\n[Функция 6] Сумма элементов каждой строки и каждого столбца:")
    for i, row in enumerate(matrix):
        print(f"Строка {i}: {sum(row)}")

    cols = len(matrix[0])
    for j in range(cols):
        col_sum = sum(matrix[i][j] for i in range(len(matrix)))
        print(f"Столбец {j}: {col_sum}")


def func_19(matrix: list[list[int]]):
    print("\n[Функция 19] Поменять местами первый и последний столбец:")
    if len(matrix[0]) < 2:
        print("В массиве всего один столбец — менять нечего.")
        return
    for row in matrix:
        row[0], row[-1] = row[-1], row[0]
    print("Первый и последний столбцы поменялись местами:")
    view_array(matrix)


def func_23(matrix: list[list[int]]):
    print("\n[Функция 23] Сумма элементов на главной диагонали:")
    diag_len = min(len(matrix), len(matrix[0]))
    diag_elements = [matrix[i][i] for i in range(diag_len)]
    print(f"Элементы главной диагонали: {diag_elements}")
    print(f"Сумма: {sum(diag_elements)}")


def func_29(matrix: list[list[int]]):
    print("\n[Функция 29] Замена элементов, меньших суммы первой строки:")
    first_row_sum = sum(matrix[0])
    print(f"Сумма элементов первой строки: {first_row_sum}")
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] < first_row_sum:
                matrix[i][j] = first_row_sum
    print("Обновлённый массив:")
    view_array(matrix)


def func_31(matrix: list[list[int]]):
    print("\n[Функция 31] Сумма положительных элементов в строках без нулей:")
    total = 0
    for i, row in enumerate(matrix):
        if 0 not in row:
            pos_sum = sum(x for x in row if x > 0)
            print(f"Строка {i} (без нулей): сумма положительных = {pos_sum}")
            total += pos_sum
        else:
            print(f"Строка {i} содержит 0 — пропускаем.")
    print(f"Общая сумма: {total}")

