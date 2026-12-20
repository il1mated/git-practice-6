import numpy as np


def create_manual(rows, cols):
    matrix = np.zeros((rows, cols), dtype=int)
    print("\nВведите элементы матрицы:")
    for i in range(rows):
        for j in range(cols):
            while True:
                try:
                    matrix[i, j] = int(input(f"  Элемент [{i}][{j}]: "))
                    break
                except ValueError:
                    print("  Ошибка: введите целое число.")
    return matrix


def create_auto(rows, cols):
    matrix = np.random.randint(0, 101, size=(rows, cols))
    print("\nМатрица заполнена случайными числами от 0 до 100.")
    return matrix


def func_6(matrix):
    print("\nСуммы по строкам:")
    for i, row in enumerate(matrix):
        print(f"  Строка {i}: {sum(row)}")
    print("\nСуммы по столбцам:")
    for j in range(matrix.shape[1]):
        print(f"  Столбец {j}: {sum(matrix[:, j])}")


def func_21(matrix):
    col_sums = [sum(matrix[:, j]) for j in range(matrix.shape[1])]
    best_col = int(np.argmax(col_sums))
    print(f"\nСуммы столбцов: {col_sums}")
    print(
        f"Столбец с наибольшей суммой: {best_col} "
        f"(сумма = {col_sums[best_col]})"
    )


def func_22(matrix):
    total = int(np.sum(matrix[matrix % 2 == 0]))
    print(f"\nСумма всех чётных элементов: {total}")


def func_3(matrix):
    negatives = np.argwhere(matrix < 0)
    if len(negatives) == 0:
        print("\nОтрицательных элементов нет.")
    else:
        print("\nИндексы отрицательных элементов (строка, столбец):")
        for pos in negatives:
            print(f"  ({pos[0]}, {pos[1]}) -> {matrix[pos[0], pos[1]]}")


def func_17(matrix):
    result = np.sort(matrix, axis=0)
    print("\nМатрица после сортировки каждого столбца по возрастанию:")
    print(result)
    return result
