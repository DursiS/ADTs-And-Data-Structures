from typing import Any


class Queue:
    """A queue ADT.
    Which follows First-In First-Out behaviour.

    Private Attributes:
        - _items: List of all items in the queue.
    """

    _items: list[Any]

    def __init__(self) -> None:
        """Create a Queue."""
        self._items = []

    def dequeue(self) -> Any:
        """Remove the last item of the Queue and return it."""
        return self._items.pop(0)

    def enqueue(self, item: Any) -> None:
        """Add an item to the front of the Queue."""
        self._items.append(item)

    def is_empty(self) -> bool:
        """Return whether the Queue is empty."""
        return not self._items


################################################################################
# Functions
################################################################################


def remove_all(queue: Queue) -> None:
    """Remove all items from <queue>.

    >>> my_queue = Queue()
    >>> my_queue.enqueue(1)
    >>> my_queue.enqueue(2)
    >>> my_queue.enqueue(3)
    >>> remove_all(my_queue)
    >>> my_queue.is_empty()
    True
    """
    while not queue.is_empty():
        queue.dequeue()


def remove_all_but_one(queue: Queue) -> None:
    """Remove all items from the given queue except the last one.

    Preconditions:
    - not queue.is_empty()

    >>> my_queue = Queue()
    >>> my_queue.enqueue(1)
    >>> my_queue.enqueue(2)
    >>> my_queue.enqueue(3)
    >>> remove_all_but_one(my_queue)
    >>> my_queue.is_empty()
    False
    >>> my_queue.dequeue()
    3
    >>> my_queue.is_empty()
    True
    """
    removed = None
    while not queue.is_empty():
        removed = queue.dequeue()
    queue.enqueue(removed)


def product(q: Queue) -> int:
    """Return the product of integers in the queue.

    Remove all items from the queue.

    Preconditions:
    - q contains only integers.

    >>> q = Queue()
    >>> q.enqueue(2)
    >>> q.enqueue(4)
    >>> q.enqueue(6)
    >>> product(q)
    48
    >>> q.is_empty()
    True
    """
    total = q.dequeue()
    while not q.is_empty():
        total *= q.dequeue()  # Order doesn't matter
    return total


def product_star(q: Queue) -> int:
    """Return the product of integers in the queue.

    Preconditions:
    - q contains only integers.

    >>> primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    >>> prime_line = Queue()
    >>> for prime in primes:
    ...     prime_line.enqueue(prime)
    ...
    >>> product_star(prime_line)
    6469693230
    >>> prime_line.is_empty()
    False
    """

    total, q2 = 1, Queue()
    while not q.is_empty():
        dequeued = q.dequeue()
        q2.enqueue(dequeued)
        total *= dequeued

    while not q2.is_empty():  # Put everything back
        q.enqueue(q2.dequeue())
    return total
