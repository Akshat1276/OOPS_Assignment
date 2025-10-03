import ctypes
from typing import Iterable, Optional, TypeVar, Iterator

T = TypeVar('T')

class Vector:
    """
    Custom Vector implementation for IIT Roorkee Club Management System.
    Provides dynamic array functionality with automatic resizing.
    """
    
    def __init__(self, iterable: Optional[Iterable[T]] = None):
        self._n = 0            # Current number of elements
        self._capacity = 1     # Current capacity of the array
        self._A = self._make_array(self._capacity)
        if iterable:
            for item in iterable:
                self.append(item)

    def __len__(self) -> int:
        """Return the number of elements in the vector."""
        return self._n

    def __bool__(self) -> bool:
        """Return True if vector is not empty."""
        return self._n != 0

    def __getitem__(self, k: int) -> T:
        """Return element at index k."""
        if not 0 <= k < self._n:
            raise IndexError('Index out of bounds')
        return self._A[k]

    def __setitem__(self, k: int, value: T) -> None:
        """Set element at index k to value."""
        if not 0 <= k < self._n:
            raise IndexError('Index out of bounds')
        self._A[k] = value

    def __repr__(self) -> str:
        """Return string representation of vector."""
        return f"Vector([{', '.join(str(self._A[i]) for i in range(self._n))}])"

    def __iter__(self) -> Iterator[T]:
        """Return iterator for vector elements."""
        for i in range(self._n):
            yield self._A[i]

    def __contains__(self, item: T) -> bool:
        """Return True if item is in vector."""
        for i in range(self._n):
            if self._A[i] == item:
                return True
        return False

    def append(self, obj: T) -> None:
        """Add element to end of vector."""
        if self._n == self._capacity:
            self._resize(2 * self._capacity)
        self._A[self._n] = obj
        self._n += 1

    def insert(self, k: int, value: T) -> None:
        """Insert value at index k."""
        if not 0 <= k <= self._n:
            raise IndexError('Index out of bounds')
        if self._n == self._capacity:
            self._resize(2 * self._capacity)
        for j in range(self._n, k, -1):
            self._A[j] = self._A[j-1]
        self._A[k] = value
        self._n += 1

    def remove(self, value: T) -> None:
        """Remove first occurrence of value."""
        for k in range(self._n):
            if self._A[k] == value:
                for j in range(k, self._n-1):
                    self._A[j] = self._A[j+1]
                self._A[self._n-1] = None
                self._n -= 1
                return
        raise ValueError("Value not found")

    def pop(self) -> T:
        """Remove and return last element."""
        if self._n == 0:
            raise IndexError("Pop from empty vector")
        val = self._A[self._n-1]
        self._A[self._n-1] = None
        self._n -= 1
        return val

    def _resize(self, c: int) -> None:
        """Resize internal array to capacity c."""
        B = self._make_array(c)
        for k in range(self._n):
            B[k] = self._A[k]
        self._A = B
        self._capacity = c

    def _make_array(self, c: int):
        """Create new array of capacity c."""
        return (c * ctypes.py_object)()

    def copy(self) -> 'Vector[T]':
        """Return shallow copy of vector."""
        v = Vector()
        for i in range(self._n):
            v.append(self._A[i])
        return v

    def to_list(self) -> list:
        """Convert vector to Python list."""
        return [self._A[i] for i in range(self._n)]

    def index(self, value: T) -> int:
        """Return index of first occurrence of value."""
        for i in range(self._n):
            if self._A[i] == value:
                return i
        raise ValueError('Value not found')

    def extend(self, iterable: Iterable[T]) -> None:
        """Extend vector with elements from iterable."""
        for item in iterable:
            self.append(item)

    def clear(self) -> None:
        """Remove all elements from vector."""
        for i in range(self._n):
            self._A[i] = None
        self._n = 0

    def is_empty(self) -> bool:
        """Return True if vector is empty."""
        return self._n == 0