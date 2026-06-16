import sys


def lagrange_basis(x_nodes: list[float], i: int, x: float) -> float:
    result = 1.0
    xi = x_nodes[i]
    for j, xj in enumerate(x_nodes):
        if j != i:
            result *= (x - xj) / (xi - xj)
    return result


def lagrange_interpolate(x_nodes: list[float], y_nodes: list[float], x: float) -> float:
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        result += y_nodes[i] * lagrange_basis(x_nodes, i, x)
    return result


def input_int(prompt: str, min_val: int = None, max_val: int = None) -> int:
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  Ошибка: введите целое число.")
            continue
        if min_val is not None and value < min_val:
            print(f"  Ошибка: значение должно быть не меньше {min_val}.")
            continue
        if max_val is not None and value > max_val:
            print(f"  Ошибка: значение должно быть не больше {max_val}.")
            continue
        return value


def input_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Ошибка: введите вещественное число.")


def input_nodes(n: int) -> tuple[list[float], list[float]]:
    """Считывает n узловых точек (x_i, y_i) с проверкой уникальности x_i."""
    x_nodes: list[float] = []
    y_nodes: list[float] = []
    print(f"\nВведите {n} узловых точек (x и y через пробел или по одному):")
    i = 0
    while i < n:
        x = input_float(f"  x[{i}] = ")
        if x in x_nodes:
            print(f"  Ошибка: x = {x} уже используется. Значения x должны быть различными.")
            continue
        y = input_float(f"  y[{i}] = ")
        x_nodes.append(x)
        y_nodes.append(y)
        i += 1
    return x_nodes, y_nodes


def print_table(x_nodes: list[float], y_nodes: list[float]) -> None:
    col_w = 15
    sep = "+" + ("-" * col_w + "+") * 2
    print(sep)
    print(f"|{'i':^{col_w}}|{'x_i':^{col_w}}|")
    print(f"|{'':^{col_w}}|{'y_i':^{col_w}}|")
    print(sep)
    for i, (x, y) in enumerate(zip(x_nodes, y_nodes)):
        print(f"|{i:^{col_w}}|{x:^{col_w}.6g}|")
        print(f"|{'':^{col_w}}|{y:^{col_w}.6g}|")
        print(sep)


def try_plot(x_nodes: list[float], y_nodes: list[float]) -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np

        x_min = min(x_nodes) - 1
        x_max = max(x_nodes) + 1
        xs = np.linspace(x_min, x_max, 500)
        ys = [lagrange_interpolate(x_nodes, y_nodes, xi) for xi in xs]

        plt.figure(figsize=(8, 5))
        plt.plot(xs, ys, label="Многочлен Лагранжа", color="royalblue")
        plt.scatter(x_nodes, y_nodes, color="red", zorder=5, label="Узловые точки")
        plt.title("Интерполяция многочленом Лагранжа")
        plt.xlabel("x")
        plt.ylabel("L(x)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("lagrange_plot.png", dpi=150)
        print("\nГрафик сохранён в файл: lagrange_plot.png")
    except ImportError:
        print("\n(Для построения графика установите matplotlib: pip install matplotlib)")


def main() -> None:
    print("=" * 50)
    print("  Интерполяция многочленом Лагранжа")
    print("=" * 50)

    n = input_int("\nВведите количество узловых точек (n+1, минимум 2): ", min_val=2, max_val=20)

    x_nodes, y_nodes = input_nodes(n)

    print("\nТаблица узловых точек:")
    print_table(x_nodes, y_nodes)

    print("\nВычисление значений многочлена.")
    print("(Введите 'q' для выхода)\n")

    while True:
        raw = input("Введите x для вычисления L(x): ").strip()
        if raw.lower() == "q":
            break
        try:
            x_val = float(raw)
        except ValueError:
            print("  Ошибка: введите вещественное число или 'q' для выхода.")
            continue
        result = lagrange_interpolate(x_nodes, y_nodes, x_val)
        print(f"  L({x_val}) = {result:.8f}\n")

    try_plot(x_nodes, y_nodes)

    print("\nРабота программы завершена.")


if __name__ == "__main__":
    main()
