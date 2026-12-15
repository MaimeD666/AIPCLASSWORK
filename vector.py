from matrix import Matrix


class Vector(Matrix):
    """Вектор-столбец."""
    def __init__(self, data):
        """Записывает каждое число из списка ``data`` в отдельную строку."""
        column = []
        for number in data:
            column.append([number])
        super().__init__(column)

    def multiply(self, other):
        """Для двух векторов одинаковой длины возвращает их скалярное произведение. Для матрицы использует обычное матричное умножение."""
        if not isinstance(other, Vector):
            return super().multiply(other)

        if self.rows != other.rows:
            raise SystemExit(1)

        result = 0
        for i in range(self.rows):
            result += self.data[i][0] * other.data[i][0]
        return result
