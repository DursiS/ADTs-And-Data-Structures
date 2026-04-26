from typing import Any


class EmptyStackError:
    """Give feedback when calling pop() on a empty stack."""

    def __str__(self) -> str:
        return "You called pop() on a empty stack."


class Stack:
    """Simple list implementation of a Stack ADT.
    Which follows First-In First-Out behaviour.

    Private Attributes:
        - _items: The items of the stack
    """

    _items: list[Any]

    def __init__(self) -> None:
        self._items = []

    def is_empty(self) -> bool:
        """Return whether the stack is empty."""
        return not self._items

    def pop(self) -> Any:
        """Remove the first item of the stack and return it. (Last-Out)

        Precondition: the stack is non-empty
        """
        if self.is_empty():
            return EmptyStackError
        else:
            return self._items.pop()

    def push(self, item: Any) -> None:
        """Add an item to the front of the stack. (First-In)"""
        self._items.append(item)


################################################################################
# Functions
################################################################################


def peek(stack: Stack) -> Any | None:
    """Return the top item on <stack>.

    If the stack is empty, return None.

    >>> my_stack = Stack()
    >>> my_stack.push(1)
    >>> my_stack.push(2)
    >>> peek(my_stack)
    2
    >>> my_stack.pop()
    2
    """
    if stack.is_empty():
        return None

    peeked = stack.pop()
    stack.push(peeked)
    return peeked


def reverse_top_two(my_stack: Stack) -> None:
    """Reverse the top two elements on <stack>.

    Preconditions:
    - <stack> has at least two items.

    >>> my_stack = Stack()
    >>> my_stack.push(1)
    >>> my_stack.push(2)
    >>> reverse_top_two(my_stack)
    >>> my_stack.pop()
    1
    >>> my_stack.pop()
    2
    >>> my_stack.is_empty()
    True
    """
    one = my_stack.pop()
    two = my_stack.pop()
    my_stack.push(one)
    my_stack.push(two)


def add_in_order(stack: Stack, lst: list) -> None:
    """
    Add all items in <lst> to <stack>, so that when items are removed from
    <stack>, they are returned in <lst> order.

    Preconditions:
    - stack.is_empty()

    >>> my_stack = Stack()
    >>> my_lst = [1, 1]
    >>> add_in_order(my_stack, my_lst)
    >>> my_results = []
    >>> my_results.append(my_stack.pop())
    >>> my_results.append(my_stack.pop())
    >>> my_lst == my_results
    True
    >>> my_stack.is_empty()
    True
    """
    for i in range(len(lst)):
        stack.push(lst[len(lst) - i - 1])


def remove_big(s: Stack) -> None:
    """Remove the items in <stack> that are greater than 5.

    Do not change the relative order of the other items.

    >>> s = Stack()
    >>> s.push(1)
    >>> s.push(29)
    >>> s.push(8)
    >>> s.push(4)
    >>> remove_big(s)
    >>> s.pop()
    4
    >>> s.pop()
    1
    >>> s.is_empty()
    True
    """
    s2 = Stack()
    while not s.is_empty():
        popped = s.pop()
        if not popped > 5:
            s2.push(popped)

    while not s2.is_empty():
        (s.push(s2.pop()))


def double_stack(s: Stack) -> Stack:
    """Return a new stack that contains two copies of every item in <stack>.
    Leaving the previous stack unchanged.

    >>> s = Stack()
    >>> s.push(1)
    >>> s.push(29)
    >>> new_stack = double_stack(s)
    >>> s.pop()
    29
    >>> s.pop()
    1
    >>> s.is_empty()
    True
    >>> new_items = []
    >>> new_items.append(new_stack.pop())
    >>> new_items.append(new_stack.pop())
    >>> new_items.append(new_stack.pop())
    >>> new_items.append(new_stack.pop())
    >>> sorted(new_items)
    [1, 1, 29, 29]
    """
    s2, lst = Stack(), []
    while not s.is_empty():
        popped = s.pop()
        lst.append(popped)
        lst.append(popped)

    for i in range(len(lst) - 1, -1, -1):  # Must be of even length
        s2.push(lst[i])
        if i % 2 == 0:
            s.push(lst[i])

    return s2
