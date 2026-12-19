from matrix import Matrix


def trace(matrix):
    """Вычисляет след матрицы.

    :param matrix.Matrix matrix: Квадратная матрица.
    :returns: Сумма элементов главной диагонали.
    :raises SystemExit: Матрица не квадратная.
    """
    if matrix.rows != matrix.cols:
        raise SystemExit(1)

    total = 0
    for i in range(matrix.rows):
        total += matrix.data[i][i]
    return total


def sort_matrices(matrices):
    """Сортирует матрицы по возрастанию следа.

    :param matrices: Список квадратных матриц.
    :returns: Новый список. Матрицы с одинаковым :func:`следом <trace>`
        сохраняют исходный порядок.
    :raises SystemExit: В списке есть неквадратная матрица.
    """
    return sorted(matrices, key=trace)


if __name__ == "__main__":
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[5, 6], [7, 8]])
    c = Matrix([[-3, 5], [2, 1]])
    d = Matrix([[5]])

    assert a.add(b).data == [[6, 8], [10, 12]]
    assert a.multiply(b).data == [[19, 22], [43, 50]]
    assert trace(a) == 5
    assert trace(c) == -2
    assert sort_matrices([b, a, c, d]) == [c, a, d, b]
    assert sort_matrices([]) == []
