Классы и функции
================

:class:`~matrix.Matrix` · :class:`~vector.Vector` · :func:`~sorting.trace` · :func:`~sorting.sort_matrices`

Классы
------

.. automodule:: matrix
   :members:
   :show-inheritance:

.. automodule:: vector
   :members:
   :show-inheritance:

Функции
-------

.. automodule:: sorting
   :members: trace, sort_matrices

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
>>> from sorting import trace, sort_matrices
>>> trace(a)
5
>>> [trace(m) for m in sort_matrices([b, a])]
[5, 13]
