from menu import (
    show_main_menu,
    input_size,
    pause,
    show_create_menu,
    show_functions_menu,
)
from matrix_ops import (
    create_manual,
    create_auto,
    func_6,
    func_21,
    func_22,
    func_3,
    func_17,
)


def create_matrix(rows, cols, matrix):
    if rows == 0 or cols == 0:
        print("Сначала введите размер массива (пункт 1).")
        return matrix

    show_create_menu()
    choice = input("Выберите: ").strip()
    if choice == "1":
        return create_manual(rows, cols)
    if choice == "2":
        return create_auto(rows, cols)
    if choice != "3":
        print("Неверный способ создания массива.")
    return matrix


def apply_operation(matrix):
    if matrix is None:
        print("Сначала создайте массив (пункт 2).")
        return matrix

    show_functions_menu()
    choice = input("Выберите функцию: ").strip().lower()
    operations = {"a": func_6, "b": func_21, "c": func_22, "d": func_3}
    if choice == "e":
        return func_17(matrix)
    if choice in operations:
        operations[choice](matrix)
    elif choice != "0":
        print("Неверный выбор.")
    return matrix


def main():
    rows = cols = 0
    matrix = None

    while True:
        show_main_menu()
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            new_rows, new_cols = input_size()
            if matrix is not None and (new_rows, new_cols) != (rows, cols):
                matrix = None
                print("Размер изменён. Создайте новый массив (пункт 2).")
            rows, cols = new_rows, new_cols
            print(f"Размер задан: {rows} x {cols}")

        elif choice == "2":
            matrix = create_matrix(rows, cols, matrix)

        elif choice == "3":
            if matrix is None:
                print("Массив ещё не создан.")
            else:
                print("\nТекущий массив:")
                print(matrix)

        elif choice == "4":
            matrix = apply_operation(matrix)

        elif choice == "5":
            print("Выход.")
            break

        else:
            print("Неверный пункт меню.")

        pause()


if __name__ == "__main__":
    main()
