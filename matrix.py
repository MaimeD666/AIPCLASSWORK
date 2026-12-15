class Matrix:
    """Матрица с числом строк ``rows`` и числом столбцов ``cols``."""
    def __init__(self, data):
        """Копирует строки из ``data``. Матрица должна быть непустой, а все строки одинаковой длины."""
        if len(data) == 0 or len(data[0]) == 0:
            raise SystemExit(1)

        self.rows = len(data)
        self.cols = len(data[0])
        self.data = []

        for row in data:
            if len(row) != self.cols:
                raise SystemExit(1)
            self.data.append(list(row))

    def add(self, other):
        """Складывает две матрицы одинакового размера и возвращает новую матрицу."""
        if self.rows != other.rows or self.cols != other.cols:
            raise SystemExit(1)

        result = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)

        return Matrix(result)

    def multiply(self, other):
        """Умножает матрицу на ``other`` справа. Число столбцов первой матрицы должно совпадать с числом строк второй."""
        if self.cols != other.rows:
            raise SystemExit(1)

        result = []
        for i in range(self.rows):
            row = []
            for j in range(other.cols):
                value = 0
                for k in range(self.cols):
                    value += self.data[i][k] * other.data[k][j]
                row.append(value)
            result.append(row)

        return Matrix(result)
