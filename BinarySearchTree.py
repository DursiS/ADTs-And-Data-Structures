from __future__ import annotations
from typing import Any
from python_ta.contracts import check_contracts


@check_contracts
class BinarySearchTree:
    """Binary Search Tree class.

    Attributes:
    - _root: The item stored at the root of the tree, or None
             if the tree is empty.
    - _left: The left subtree, or None if the tree is empty.
    - _right: The right subtree, or None if the tree is empty.

    Representation Invariants:
    - (self._root is None and self._left is None and self._right is None) or \
        (self._root is not None and isinstance(self._left, BinarySearchTree) \
        and isinstance(self._right, BinarySearchTree))
        # If self._root is None, then so are self._left and self._right.
        # This represents an empty BST.
        # If self._root is not None, then self._left and self._right
        # are BinarySearchTrees. This represents a non-empty BST.
    - (BST Property) If self is not empty, then all items in
      self._left are <= self._root, and all items in
      self._right are >= self._root.
    """

    _root: Any | None
    _left: BinarySearchTree | None
    _right: BinarySearchTree | None

    def __init__(self, root: Any | None) -> None:
        """Initialize a new BST containing only the given root value.

        If <root> is None, initialize an empty tree.
        """
        if root is None:
            self._root = None
            self._left = None
            self._right = None
        else:
            self._root = root
            self._left = BinarySearchTree(None)
            self._right = BinarySearchTree(None)

    def is_empty(self) -> bool:
        """Return True if this BST is empty.

        >>> bst2 = BinarySearchTree(None)
        >>> bst2.is_empty()
        True
        >>> bst3 = BinarySearchTree(10)
        >>> bst3.is_empty()
        False
        """
        return self._root is None

    # -------------------------------------------------------------------------
    # Standard Multiset methods (search)
    # -------------------------------------------------------------------------
    def __contains__(self, item: Any) -> bool:
        """Return whether <item> is in this BST.

        >>> bst1 = BinarySearchTree(3)
        >>> bst1._left = BinarySearchTree(2)
        >>> bst1._right = BinarySearchTree(5)
        >>> 3 in bst
        True
        >>> 5 in bst
        True
        >>> 2 in bst
        True
        >>> 4 in bst
        False
        """
        if self.is_empty():
            return False
        elif item == self._root:
            return True
        elif item < self._root:
            return item in self._left  # or, self._left.__contains__(item)
        else:
            return item in self._right  # or, self._right.__contains__(item)

    # -------------------------------------------------------------------------
    # Additional BST methods
    # -------------------------------------------------------------------------
    def __str__(self) -> str:
        """Return a string representation of this BST.

        This string uses indentation to show depth.
        """
        return self._str_indented(0)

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

    # -------------------------------------------------------------------------
    # Other methods
    # -------------------------------------------------------------------------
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

        Hint: carefully review the BST property!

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

        You should *not* need to sort the list yourself: instead, use the BST
        property and combine self._left.items() and self._right.items()
        in the correct order!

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
        - all items in this BST can be compared with <item>.

        As with BinarySearchTree.items, you should *not* need to sort the list
        yourself!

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

        i.e. it's left and right BSTs (if defined)
        are also recursively different.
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

    # -------------------------------------------------------------------------
    # Traversal
    # -------------------------------------------------------------------------

    def pre_order(self) -> list[Any]:
        """Pre-order traversal of the BST with no mutation.

        Traverse from root, left, right
        >>> bst.pre_order()
        [7, 3, 2, 5, 11, 9, 13]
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
        >>> bst.post_order()
        [2, 5, 3, 9, 13, 11, 7]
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
        >>> bst.in_order()
        [2, 3, 5, 7, 9, 11, 13]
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

    # -------------------------------------------------------------------------
    # Deletion
    # -------------------------------------------------------------------------

    def delete(self, item: Any) -> None:
        """Delete the first occurrence of <item> from this BinarySearchTree.
        Promote the next biggest item in its place.
        >>> bst.delete(3)
        >>> bst.in_order()
        [2, 5, 7, 9, 11, 13]
        """

        if self.is_empty():
            return
        elif self._root == item:
            self.delete_root()
        elif item > self._root:
            self._right.delete(item)
        else:
            self._left.delete(item)

    def delete_root(self) -> None:
        """Helper function to delete

        Delete the root of this binary search tree by
        swapping its root with an appropriate leaf.
        >>> bst.delete_root()
        >>> bst.__contains__(7)
        False
        """
        if self.is_empty():
            return

        left_empty = self._left.is_empty()
        right_empty = self._right.is_empty()

        if left_empty and right_empty:
            self._root = None
        elif not left_empty and right_empty:
            self._root = self._left._root
            self._right = self._left._right
            self._left = self._left._left
        elif left_empty and not right_empty:
            self._root = self._right._root
            self._left = self._right._left
            self._right = self._right._right
        else:
            # We have right and left non-empty
            # WLOG promote the maximum of left child
            self._root = self.extract_max()

    def extract_max(self) -> int:
        """Helper function to delete_root.

        Precondition:
        - not self.is_empty()

        Return and remove the BST with the maximum item.
        >>> bst.extract_max()
        13
        >>> bst.__contains__(13)
        False
        """

        if self._right.is_empty() and not self._left.is_empty():
            maximum = self._root
            self._root = self._left._root
            self._right = self._left._right
            self._left = self._left._left
            return maximum
        elif self._right.is_empty() and self._left.is_empty():
            maximum = self._root
            self._root, self._left, self._right = None, None, None
            return maximum
        else:
            tree = self._right
            while not tree._right.is_empty():
                tree = tree._right
            return tree.extract_max()

    def height(self) -> int:
        """Return the height of this BST.

        >>> BinarySearchTree(None).height()
        0
        >>> bst = BinarySearchTree(7)
        >>> bst.height()
        1
        >>> bst._left = BinarySearchTree(5)
        >>> bst.height()
        2
        >>> bst._right = BinarySearchTree(9)
        >>> bst.height()
        2
        """
        if self.is_empty():
            return 0
        elif self._left.is_empty() and self._right.is_empty():  # is a leaf
            return 1
        else:
            height = 1
            if self._left.height() >= self._right.height():
                height += self._left.height()
            else:
                height += self._right.height()
            return height

        # -------------------------------------------------------------------------
        # Rotations
        # -------------------------------------------------------------------------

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
        # Note: No recursion is needed for this!
        if self.is_empty():
            return
        else:
            pivot = self._left

            # Construct dummy tree
            rotated = BinarySearchTree(pivot._root)

            rotated._left = pivot._left

            right = BinarySearchTree(self._root)
            right._right = self._right
            right._left = pivot._right
            rotated._right = right

            # Paste dummy tree into pre-existing
            self._root = rotated._root
            self._right = rotated._right
            self._left = rotated._left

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
        # Note: No recursion is needed for this!

        if self.is_empty():
            return
        else:
            pivot = self._right

            rotated = BinarySearchTree(pivot._root)
            rotated._right = pivot._right

            left = BinarySearchTree(self._root)
            left._left = self._left
            left._right = pivot._left
            rotated._left = left

            self._root = rotated._root
            self._right = rotated._right
            self._left = rotated._left

    def is_balanced(self) -> bool:
        """Return iff this BST is balanced.

        Both the left and right subtrees are also balanced.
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

    def balance_bst(self) -> None:
        """Balance this BST by filling all depths as much as possible.

        Check height is log(n), for n is the amount of nodes.
        """
        if self.is_balance():
            return
        else:
            node_count = len(self.in_order())

            # keep rotating depending on how it's unbalanced until balanced.

    def build_from_list(self, items: list[int]) -> None:
        """Build a BST from a list of integers."""


def balanced_bst_order(n: int) -> list[int]:
    """Return a list of <n> integers, such that inserting them
    in that order will create a balanced BST.

    >>> balanced_bst_order()
    """
    raise NotImplementedError


bst = BinarySearchTree(7)
left = BinarySearchTree(3)
left._left = BinarySearchTree(2)
left._right = BinarySearchTree(5)
right = BinarySearchTree(11)
right._left = BinarySearchTree(9)
right._right = BinarySearchTree(13)
bst._left = left
bst._right = right

if __name__ == '__main__':
    import doctest

    doctest.testmod()

    import python_ta

    python_ta.check_all(
        config={'max-line-length': 100, 'disable': ['union-attr-error']}
    )
