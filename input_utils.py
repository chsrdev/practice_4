def input_array_size():
    while True:
        try:
            cols = int(input("Введите ширину массива (количество столбцов): "))
            rows = int(input("Введите высоту массива (количество строк): "))
            if cols > 0 and rows > 0:
                return rows, cols
            print("Ошибка: размеры должны быть положительными числами больше 0.")
        except ValueError:
            print("Ошибка: введите целые числа.")