Матрицы и векторы
=================

Матрицы
-------

.. automodule:: matrix
   :members:

Векторы
-------

.. automodule:: vector
   :members:

Сортировка по следу
-------------------

.. automodule:: sorting
   :members:

Пример
------

>>> from matrix import Matrix
>>> a = Matrix([[1, 2], [3, 4]])
>>> b = Matrix([[5, 6], [7, 8]])
>>> a.add(b).data
[[6, 8], [10, 12]]
>>> a.multiply(b).data
[[19, 22], [43, 50]]
>>> a.multiply(Matrix([[2], [1]])).data
[[4], [10]]
