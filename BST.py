from __future__ import annotations
from typing import Any


class BinarySearchTree:
    """Binary Search Tree class.

    Private Attributes:
        - _root: The value of this BST
        - _left: The left subtree of this BST
        - _right: The right subtree of this BST

    Representation Invariants:
        - If self._root is None, self._right and self._left are None
        - If self._root is not None, self._right and self._left are
          BinarySearchTrees as well.
    (BST Property)
        - All items in self._left <= self._root <= items in self._right
        - All items in self need to be comparable types
    """

    def __init__(self, item: Any | None) -> None:
        if item is None:
            self._root = None
            self._left = None
            self._right = None
        else:
            self._root = item
            self._left = BinarySearchTree(None)
            self._right = BinarySearchTree(None)

    def __eq__(self, other: object) -> bool:
        """Return whether all the items in this BST are the same as <other>.

        Return False if <other> is not a BST.

        >>> b1 = BinarySearchTree(3)
        >>> b2 = BinarySearchTree(3)
        >>> b1 == b2
        True
        >>> b1.insert(4)
        >>> b1 == b2
        False
        """

        if not isinstance(other, BinarySearchTree):
            return False
        elif len(self) != len(other):
            return False
        elif isinstance(self._root, type(other._root)):
            if self._root == other._root:
                return True
            return False
        elif not isinstance(self._root, type(other._root)):
            return False
        else:
            return (
                self._right == other._right
                and self._left == other._left
                and self._root == other._root
            )

    def __contains__(self, item: Any) -> bool:
        """Return True iff this BST contains <item>, False otherwise.
        >>> bst = BinarySearchTree(10)
        >>> bst.insert(3)
        >>> bst.insert(20)
        >>> 3 in bst
        True
        """
        if self.is_empty():
            return False
        elif self._root == item:
            return True
        else:
            return item in self._left or item in self._right

    def __len__(self) -> int:
        """Return how many nodes are in this BST.

        >>> bst = BinarySearchTree(10)
        >>> bst.insert(3)
        >>> bst.insert(20)
        >>> len(bst)
        3
        """
        if self.is_empty():
            return 0
        elif self._right.is_empty() and self._left.is_empty():
            return 1
        else:
            return 1 + len(self._right) + len(self._left)

    def maximum(self) -> int | None:
        """Return the maximum number in this BST, or None if this BST is empty.

        >>> BinarySearchTree(None).maximum() is None   # Empty BST
        True
        >>> BinarySearchTree(10).maximum()
        10
        >>> bst = BinarySearchTree(7)
        >>> bst.maximum()
        13
        """
        if self.is_empty():
            return None
        elif self._right.is_empty():
            return self._root
        else:
            maximum = self._root
            rt = self._right.maximum()

            if rt is not None and maximum is not None and rt > maximum:
                maximum = rt
            return maximum

    def count(self, item: Any) -> int:
        """Return the number of occurrences of <item> in this BST.

        >>> BinarySearchTree(None).count(148)  # An empty BST
        0
        >>> bst.count(7)
        1
        >>> bst.count(3)
        1
        >>> bst.count(100)
        0
        """
        occur = 0
        if self.is_empty():
            return 0
        elif self._root == item:
            occur += 1

        occur += self._right.count(item)
        occur += self._left.count(item)
        return occur

    def items(self) -> list:
        """Return all the items in the BST in sorted order.

        >>> BinarySearchTree(None).items()  # An empty BST
        []
        >>> bst.items()
        [2, 3, 5, 7, 9, 11, 13]
        """
        lst = []
        if self.is_empty():
            return lst
        else:
            lst.extend(self._left.items())
            lst.append(self._root)
            lst.extend(self._right.items())
        return lst

    def smaller(self, item: Any) -> list:
        """Return all the items in this BST strictly smaller than <item>.

        The items are returned in sorted order.

        Preconditions:
            - all items in this BST can be compared with <item>

        >>> bst = BinarySearchTree(7)
        >>> left = BinarySearchTree(3)
        >>> left._left = BinarySearchTree(2)
        >>> left._right = BinarySearchTree(5)
        >>> right = BinarySearchTree(11)
        >>> right._left = BinarySearchTree(9)
        >>> right._right = BinarySearchTree(13)
        >>> bst._left = left
        >>> bst._right = right
        >>> bst.smaller(6)
        [2, 3, 5]
        >>> bst.smaller(13)
        [2, 3, 5, 7, 9, 11]
        """

        items, lst = self.items(), []
        for x in items:
            if x < item:
                lst.append(x)
        return lst

    def copy(self) -> BinarySearchTree:
        """Return a deep copy of the BinarySearchTree in the same order.

        >>> t = bst.copy()
        >>> t.in_order() == bst.in_order()
        True
        """

        if self.is_empty():
            return BinarySearchTree(None)
        elif self._right.is_empty() and self._left.is_empty():
            return BinarySearchTree(self._root)
        else:
            tree = BinarySearchTree(self._root)
            tree._left = self._left.copy()
            tree._right = self._right.copy()
            return tree

    def pre_order(self) -> list[Any]:
        """Pre-order traversal of the BST with no mutation.

        Traverse from root, left, right
        """

        if self.is_empty():
            return []
        elif self._right.is_empty() and self._left.is_empty():
            return [self._root]
        else:
            lst = [self._root]
            if not self._left.is_empty():
                lst.extend(self._left.pre_order())
            if not self._right.is_empty():
                lst.extend(self._right.pre_order())
            return lst

    def post_order(self) -> list[Any]:
        """Post-order traversal of the BST.

        Traverse from left, right, root
        """

        if self.is_empty():
            return []
        elif self._right.is_empty() and self._left.is_empty():
            return [self._root]
        else:
            lst = []
            if not self._left.is_empty():
                lst.extend(self._left.post_order())
            if not self._right.is_empty():
                lst.extend(self._right.post_order())
            lst.append(self._root)
            return lst

    def in_order(self) -> list[Any]:
        """In-order Traversal of the BST.

        Traverse from left, root, right
        """

        if self.is_empty():
            return []
        elif self._right.is_empty() and self._left.is_empty():
            return [self._root]
        else:
            lst = []
            if not self._left.is_empty():
                lst.extend(self._left.in_order())
            lst.append(self._root)
            if not self._right.is_empty():
                lst.extend(self._right.in_order())
            return lst

    def is_balanced(self) -> bool:
        """Return iff this BST is balanced,
        and both the left and right subtrees are also balanced.
        """

        if self._root is None:
            return True
        r_empty, l_empty = self._right.is_empty(), self._left.is_empty()

        if r_empty and l_empty:
            return True
        elif (r_empty and not l_empty) or (not r_empty and l_empty):
            return False
        else:
            if self._right.is_balanced() and self._left.is_balanced():
                if self._right.height() == self._left.height():
                    return True
            return False

    def insert(self, item: Any) -> None:
        """Insert <item> into this tree.

        Does not change positions of any other values.

        >>> bst = BinarySearchTree(10)
        >>> bst.insert(3)
        >>> bst.insert(20)
        >>> bst._root
        10
        >>> bst._left._root
        3
        >>> bst._right._root
        20
        """
        if self.is_empty():
            self._root = item
            self._left = BinarySearchTree(None)
            self._right = BinarySearchTree(None)
        elif self._root <= item:
            if not self._right.is_empty():
                self._right.insert(item)
            else:
                self._right._root = item
                self._right._right = BinarySearchTree(None)
                self._right._left = BinarySearchTree(None)
        else:  # item < self._root so it goes in the left subtree
            if not self._left.is_empty():
                self._left.insert(item)
            else:
                self._left._root = item
                self._left._right = BinarySearchTree(None)
                self._left._left = BinarySearchTree(None)

    def delete(self, item: Any) -> None:
        """Remove first occurrence of <item> from this BST
        for an in-order traversal.

        Do nothing if <item> is not in the BST."""

        if self.is_empty():
            return None
        elif self._right.is_empty() and self._left.is_empty():
            if self._root == item:
                self.delete_root()
        else:
            if item <= self._root:
                self._left.delete(item)
            else:
                self._right.delete(item)
        return None

    def height(self) -> int:
        """Return the greatest distance from root to any leaf."""

    def is_empty(self) -> bool:
        """Return whether this BST is empty.

        >>> bst = BinarySearchTree(None)
        >>> bst.is_empty()
        True
        >>> bst = BinarySearchTree(10)
        >>> bst.is_empty()
        False
        """
        return self._root is None

    def extract_max(self) -> BinarySearchTree:
        """Helper function to delete_root.

        Return the max value of the left subtree.

        Precondition: not self._left.is_empty()
        """
        if self._right.is_empty():
            max_item = self._root
            self._root, self._left, self._right = (
                self._left._root,
                self._left._left,
                self._left._right,
            )
            return max_item
        else:
            return self._right.extract_max()

    def delete_root(self) -> None:
        """Remove the root of this tree.

        Preconditions:
        - not self.is_empty()
        """
        if self._left.is_empty() and self._right.is_empty():
            self._root = None
            self._left = None
            self._right = None

        elif self._left.is_empty():
            # Promote the right subtree.
            self._root, self._left, self._right = (
                self._right._root,
                self._right._left,
                self._right._right,
            )
        elif self._right.is_empty():
            # Promote the left subtree.
            self._root, self._left, self._right = (
                self._left._root,
                self._left._left,
                self._left._right,
            )
        else:
            self._root = self._left.extract_max()

    def _str_indented(self, depth: int) -> str:
        """Return an indented string representation of this BST.

        The indentation level is specified by the <depth> parameter.
        """
        if self.is_empty():
            return ''
        else:
            answer = depth * '  ' + str(self._root) + '\n'
            answer += self._left._str_indented(depth + 1)
            answer += self._right._str_indented(depth + 1)
            return answer

    def __str__(self) -> str:
        """Return a string representation of this BST.

        This string uses indentation to show depth.
        """
        return self._str_indented(0)

    def kth_smallest(self, k: int) -> Any | None:
        """Return the kth smallest element in this BST or
        None if this BST does not have at least k elements.

        >>> BinarySearchTree(None).kth_smallest(1) is None   # Empty BST
        True
        >>> BinarySearchTree(10).kth_smallest(0)
        10
        >>> bst = BinarySearchTree(7)
        >>> left = BinarySearchTree(3)
        >>> left._left = BinarySearchTree(3)
        >>> left._right = BinarySearchTree(5)
        >>> right = BinarySearchTree(11)
        >>> right._left = BinarySearchTree(9)
        >>> right._right = BinarySearchTree(13)
        >>> bst._left = left
        >>> bst._right = right
        >>> bst.kth_smallest(2)
        5
        >>> bst.kth_smallest(3)
        7
        >>> bst.kth_smallest(5)
        11
        """

        if k < 0 or k >= len(self) or self.is_empty():
            return None
        elif k == 0:
            return self._root
        else:  # By BST property both must exist
            if k + 1 > len(self._left):
                if k == len(self._left):
                    return self._root
                else:
                    return self._right.kth_smallest(k - len(self._left) - 1)
            else:
                return self._left.kth_smallest(k)

    def rotate_right(self) -> None:
        """Rotate the BST clockwise.

        >>> bst = BinarySearchTree(7)
        >>> left = BinarySearchTree(3)
        >>> right = BinarySearchTree(11)
        >>> left._left = BinarySearchTree(2)
        >>> left._right = BinarySearchTree(5)
        >>> bst._left = left
        >>> bst._right = right
        >>> print(bst)
        7
          3
            2
            5
          11
        <BLANKLINE>
        >>> bst.rotate_right()
        >>> print(bst)
        3
          2
          7
            5
            11
        <BLANKLINE>
        >>> bst.rotate_right()
        >>> print(bst)
        2
          3
            7
              5
              11
        <BLANKLINE>
        """
        if self.is_empty() or self._left.is_empty():
            return None

        root, pivot = self._root, self._left

        self._root = pivot._root
        new_left = pivot._left
        new_right = BinarySearchTree(root)
        new_right._right = self._right
        new_right._left = pivot._right

        self._left, self._right = new_left, new_right
        return None

    def rotate_left(self) -> None:
        """Rotate the BST counter-clockwise.

        >>> bst = BinarySearchTree(7)
        >>> left = BinarySearchTree(3)
        >>> left._left = BinarySearchTree(2)
        >>> left._right = BinarySearchTree(5)
        >>> right = BinarySearchTree(11)
        >>> right._left = BinarySearchTree(9)
        >>> right._right = BinarySearchTree(13)
        >>> bst._left = left
        >>> bst._right = right
        >>> print(bst)
        7
          3
            2
            5
          11
            9
            13
        <BLANKLINE>
        >>> bst.rotate_left()
        >>> print(bst)
        11
          7
            3
              2
              5
            9
          13
        <BLANKLINE>
        >>> bst.rotate_left()
        >>> print(bst)
        13
          11
            7
              3
                2
                5
              9
        <BLANKLINE>
        """
        if self.is_empty() or self._right.is_empty():
            return None

        root, pivot = self._root, self._right

        self._root = pivot._root
        new_right = pivot._right
        new_left = BinarySearchTree(root)
        new_left._left = self._left
        new_left._right = pivot._left

        self._left, self._right = new_left, new_right
        return None

    def items_between(self, lower: int, upper: int) -> list[int]:
        """Return a list of all items in this BinarySearchTree that are between
        <lower> and <upper> inclusive.

        The items are returned in non-increasing order.

        Preconditions:
            - lower <= upper
            - This BinarySearchTree contains only integers

        >>> bst = BinarySearchTree(10)
        >>> bst._left = BinarySearchTree(6)
        >>> bst._left._left = BinarySearchTree(5)
        >>> bst._left._right = BinarySearchTree(8)
        >>> bst._right = BinarySearchTree(14)
        >>> bst._right._left = BinarySearchTree(14)
        >>> bst._right._right = BinarySearchTree(18)
        >>> bst._right._right._left = BinarySearchTree(17)
        >>> bst._right._right._right = BinarySearchTree(21)
        >>> bst.items_between(8, 17)
        [17, 14, 14, 10, 8]
        """

        if self.is_empty():
            return []
        elif self._root > upper:
            return self._left.items_between(lower, upper)
        elif self._root < lower:
            return self._right.items_between(lower, upper)
        else:
            lst = [self._root]
            return (
                self._left.items_between(lower, upper)
                + lst
                + self._right.items_between(lower, upper)
            )

    def increase_by(self, value: int) -> None:
        """Increase all values in self by <value>.
        Do nothing if self.is_empty()

        Precondition: All values of self must be integers.
        """

        if self.is_empty():
            return None
        elif self._left.is_empty() and self._right.is_empty():
            self._root += value
        else:
            self._right.increase_by(value)
            self._root += value
            self._left.increase_by(value)
        return None
