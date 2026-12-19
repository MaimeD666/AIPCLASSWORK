from matrix import Matrix


class Vector(Matrix):
    """Вектор-столбец."""
    def __init__(self, data):
        """Записывает каждую координату в отдельную строку.

        :param data: Список координат.
        :raises SystemExit: Список пуст.
        """
        column = []
        for number in data:
            column.append([number])
        super().__init__(column)

    def multiply(self, other):
        """Вычисляет скалярное произведение двух векторов.

        :param other: Вектор той же длины или матрица.
        :returns: Для двух векторов — число. Для матрицы — результат
            :meth:`matrix.Matrix.multiply`.
        :raises SystemExit: Длины векторов различаются или размеры несовместимы.
        """
        if not isinstance(other, Vector):
            return super().multiply(other)

        if self.rows != other.rows:
            raise SystemExit(1)

        result = 0
        for i in range(self.rows):
            result += self.data[i][0] * other.data[i][0]
        return result
