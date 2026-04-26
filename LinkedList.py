from __future__ import annotations

from typing import Any


class _Node:
    """A Node within a LinkedList.
    This is an Abstract Class.

    Public Attributes:
        - next: The next thing this node points to

    Private Attributes:
        - _item: The value this node holds
    """

    next: _Node | None
    item: Any

    def __init__(self, item: Any) -> None:
        """Create a node."""
        self.next = None
        self.item = item


class LinkedList:
    """A LinkedList implementation for List.

    Private Attributes:
        - _first: The first item of the LinkedList
    """

    _first: _Node | None

    def __init__(self, lst: list[Any]) -> None:
        """Create a LinkedList."""
        if not lst:
            self._first = None
            return
        else:
            self._first = _Node(lst[0])
            curr = self._first
            for item in lst[1:]:
                curr.next = _Node(item)
                curr = curr.next

    def is_empty(self) -> bool:
        """Return whether this linked list is empty.

        >>> LinkedList([]).is_empty()
        True
        >>> LinkedList([1, 2, 3]).is_empty()
        False
        """
        return self._first is None

    def __str__(self) -> str:
        """Return a string representation of this list in the form
        '[item1 -> item2 -> ... -> item-n]'.

        >>> str(LinkedList([1, 2, 3]))
        '[1 -> 2 -> 3]'
        >>> str(LinkedList([]))
        '[]'
        """
        items = []
        curr = self._first
        while curr is not None:
            items.append(str(curr.item))
            curr = curr.next
        return '[' + ' -> '.join(items) + ']'

    def __len__(self) -> int:
        """Return the number of elements in this list.

        >>> lst = LinkedList([1, 2, 3])
        >>> len(lst)
        3
        """
        length, curr = 1, self._first
        while curr.next is not None:
            curr = curr.next
            length += 1
        return length

    def __contains__(self, item: Any) -> bool:
        """Return whether <item> is in this list.

        Use == to compare items.

        >>> lst = LinkedList([1, 2, 3])
        >>> 2 in lst #
        True
        >>> 4 in lst
        False
        """
        curr = self._first
        while curr is not None and curr.item != item:
            curr = curr.next

        if curr is None:
            return False
        else:  # Then curr.item == item
            return True

    def append(self, item: Any) -> None:
        """Append <item> to the end of this list.

        >>> lst = LinkedList([1, 2, 3])
        >>> str(lst)
        '[1 -> 2 -> 3]'
        >>> lst.append(4)
        >>> str(lst)
        '[1 -> 2 -> 3 -> 4]'
        """
        if self.is_empty():
            self._first = _Node(item)
        else:
            curr = self._first
            while curr.next is not None:
                curr = curr.next
            curr.next = _Node(item)  # We find the last node

    def __eq__(self, other: LinkedList) -> bool:
        """Return whether this Linkedlist and the other LinkedList are equal.

        >>> lst1 = LinkedList([1, 2, 3])
        >>> lst2 = LinkedList([])
        >>> lst1.__eq__(lst2)
        False
        >>> lst2.append(1)
        >>> lst2.append(2)
        >>> lst2.append(3)
        >>> lst1.__eq__(lst2)
        True
        """
        curr1, curr2 = self._first, other._first
        while curr1 is not None and curr2 is not None:
            if curr1.item != curr2.item:
                return False
            curr1, curr2 = curr1.next, curr2.next

        if curr1 is None and curr2 is None:
            return True
        return False  # One was shorter than the other.

    def _getitem_int(self, index: int) -> Any:
        """Helper function to __getitem__ when index is an integer."""

        if self.is_empty() or len(self) <= index:
            raise IndexError
        elif index >= 0:
            curr, i = self._first, 0
            while i < index:  # We already know it's a valid index, no worries
                curr = curr.next
                i += 1
            return curr.item
        else:  # Negative index
            positive_index = index + len(self)
            return self._getitem_int(positive_index)

    def _getitem_slice(self, index: slice) -> LinkedList:
        """Helper function to __getitem__ when index is a slice."""

        if self.is_empty():
            return LinkedList([])

        curr, lst, i = self._first, LinkedList([]), 0
        lst._first = _Node(curr.item)

        if index.start is None and index.stop is not None:
            while curr.next is not None and i < index.stop:
                curr, i = curr.next, i + 1

                if index.step is not None:
                    if i % index.step == 0:
                        lst.append(curr.item)
                else:
                    lst.append(curr.item)
            return lst

        elif index.stop is None and index.start is not None:
            while curr.next is not None:
                curr, i = curr.next, i + 1

                if index.step is not None:
                    if i % index.step == 0 and index.start <= i < len(self):
                        lst.append(curr.item)
                else:
                    if index.start <= i < len(self):
                        lst.append(curr.item)
            return lst

        elif index.start is None and index.stop is None:
            while curr.next is not None:
                curr = curr.next
                lst.append(curr.item)
            return lst

        else:  # Both are integers
            # Find the starting node, go into the rest and cut off the tail
            while curr.next is not None and i < index.start - 1:
                curr, i = curr.next, i + 1

            lst._first, prev = curr.next, None
            while i < index.stop:  # Stop index is exclusive
                curr, i, prev = curr.next, i + 1, curr
            prev.next = None
            return lst

    def __getitem__(self, index: int | slice) -> Any:
        """Return the item at position <index> in this list.

        Or return a slice of list from <slice.start> (inclusive) to
        <slice.stop> (exclusive), with step <slice.step>.

        Raise IndexError if <index> is >= the length of this list.

        Or if either <slice.start> < 0 or <slice.stop> >= len(self)
        If either is unspecified, slice the rest until the end of start
        of the list respectively.

        Preconditions:
        - index >= 0
        - 1 <= <index.stop> < len(self)
        - 0 <= <index.start> < len(self) - 1

        >>> linky = LinkedList([100, 4, -50, 13])
        >>> linky[2]
        -50
        >>> linky[100]
        Traceback (most recent call last):
        IndexError
        >>> linky[-2]
        -50
        >>> print(linky[1:3])
        [4 -> -50]
        """
        if isinstance(index, int):
            return self._getitem_int(index)
        else:
            return self._getitem_slice(index)

    def insert(self, index: int, item: Any) -> None:
        """Insert the given item at the given index in this list.
        Raise IndexError if index > len(self) or index < 0.

        >>> lst = LinkedList([1, 2, 10, 200])
        >>> lst.insert(2, 300)
        >>> str(lst)
        '[1 -> 2 -> 300 -> 10 -> 200]'
        >>> lst.insert(5, -1)
        >>> str(lst)
        '[1 -> 2 -> 300 -> 10 -> 200 -> -1]'
        >>> lst.insert(100, 2)
        Traceback (most recent call last):
        IndexError
        """
        if index > len(self) or index < 0:
            raise IndexError

        elif index == 0:  # Handles the empty list case too
            curr = self._first
            new_item = _Node(item)
            self._first = new_item
            new_item.next = curr

        else:  # Must be 0 < index <= len(self)
            i, curr, prev = 0, self._first, None
            while i < index:
                curr, prev = curr.next, curr
                i += 1
            new_node = _Node(item)
            prev.next = new_node  # prev won't be None as index > 0
            new_node.next = curr

    def index(self, item: Any) -> int:
        """Return the index of the first occurrence of <item> in this list.

        Raise ValueError if the <item> is not present.

        Use == to compare items.

        >>> lst = LinkedList([1, 2, 1, 3, 2, 1])
        >>> lst.index(1)
        0
        >>> lst.index(3)
        3
        >>> lst.index(148)
        Traceback (most recent call last):
        ValueError
        """

        if self.is_empty():
            raise ValueError
        if self._first.item == item:
            return 0

        curr, i = self._first, 0
        while curr.next is not None:
            curr = curr.next
            i += 1
            if curr.item == item:
                return i
        raise ValueError

    def pop(self, index: int = None) -> Any:
        """Remove and return the item at position <index>.
        Raise IndexError if index >= len(self) or index < 0.

        >>> lst = LinkedList([1, 2, 10, 200])
        >>> lst.pop(1)
        2
        >>> lst.pop(2)
        200
        >>> lst.pop(148)
        Traceback (most recent call last):
        IndexError
        >>> lst.pop(0)
        1
        >>> lst.pop()
        10
        """
        if index is None:
            index = len(self) - 1

        if index >= len(self) or index < 0 or self.is_empty():
            raise IndexError
        elif index == 0:
            popped = self._first
            self._first = popped.next
            return popped.item
        else:
            curr, prev, i = self._first, None, 0
            while i < index:
                curr, prev = curr.next, curr
                i += 1
            prev.next = curr.next  # prev won't be none as we handled i == 0
            return curr.item

    def remove(self, item: Any) -> None:
        """Remove the FIRST occurrence of <item> in this list.

        Raise ValueError if this list does not contain <item>.

        >>> lst = LinkedList([1, 2, 3, 4])
        >>> lst.remove(2)
        >>> str(lst)
        '[1 -> 3 -> 4]'
        >>> lst.remove(2)
        Traceback (most recent call last):
        ValueError
        >>> lst.remove(3)
        >>> str(lst)
        '[1 -> 4]'
        >>> lst.remove(4)
        >>> str(lst)
        '[1]'
        >>> lst.remove(1)
        >>> str(lst)
        '[]'
        >>> lst.remove(1)
        Traceback (most recent call last):
        ValueError
        """
        if self.is_empty():
            raise ValueError

        curr, prev, i = self._first, None, 0
        while curr.next is not None and curr.item != item:
            curr, prev = curr.next, curr
            i += 1

        if curr.next is None and curr.item != item:  # Never found anything
            raise ValueError
        elif prev is None:  # curr = self._first still
            self._first = curr.next
        else:
            prev.next = curr.next

    def count(self, item: Any) -> int:
        """Return the number of times <item> occurs in this list.

        Use == to compare items.

        >>> lst = LinkedList([1, 2, 1, 3, 2, 1])
        >>> lst.count(1)
        3
        >>> lst.count(2)
        2
        >>> lst.count(3)
        1
        """
        if self.is_empty():
            return 0

        curr, total = self._first, 0
        if curr.item == item:
            total = 1

        while curr.next is not None:
            if curr.item == item:
                total += 1
            curr = curr.next
        return total

    def index(self, item: Any) -> int:
        """Return the index of the first occurrence of <item> in this list.

        Raise ValueError if the <item> is not present.

        >>> lst = LinkedList([1, 2, 1, 3, 2, 1])
        >>> lst.index(1)
        0
        >>> lst.index(3)
        3
        >>> lst.index(148)
        Traceback (most recent call last):
        ValueError
        """
        if self.is_empty():
            raise ValueError

        curr, i = self._first, 0
        if curr.item == item:
            return 0

        while curr.next is not None and curr.item != item:
            i, curr = i + 1, curr.next

        if curr.item == item:
            return i
        raise ValueError

    def __setitem__(self, index: int, item: Any) -> None:
        """Store item at position <index> in this list.

        Raise IndexError if index >= len(self) or index < 0.
        Unless self.is_empty()

        >>> lst = LinkedList([1, 2, 3])
        >>> lst[0] = 100
        >>> lst[1] = 200
        >>> lst[2] = 300
        >>> str(lst)
        '[100 -> 200 -> 300]'
        """
        if self.is_empty() and index == 0:
            self._first = _Node(item)
        elif index < 0 or index >= len(self):
            raise IndexError
        else:
            curr, i = self._first, 0
            while i < index:  # We already know it's a valid index
                curr, i = curr.next, i + 1
            curr.item = item

    def remove_all(self, v: Any) -> None:
        """Remove all occurences of <v> from this linked list.
        >>> lst = LinkedList([2, 1, 3, 1, 4, 1])
        >>> lst.remove_all(1)
        >>> print(lst)
        [2 -> 3 -> 4]
        """


if __name__ == '__main__':
    import doctest

    doctest.testmod()
