from __future__ import annotations
from typing import Any


class Tree:
    """A Tree ADT.

    Private Attributes:
        - _subtrees: The subtrees of this tree
        - _root: The value of this tree
    Representation Invariants:
        - if self._root is None, then len(self._subtrees) == 0

    """

    def __init__(self, root: Any, subtrees: list[Tree]) -> None:
        self._root = root
        if self._root is not None:
            self._subtrees = subtrees
        else:
            self._subtrees = []

    def insert(self, item: Any) -> None:
        """Insert an item into this tree as a subtree."""
        self._subtrees.append(Tree(item, []))

    def is_empty(self) -> bool:
        """Return True iff this Tree is empty."""
        return self._root is None

    def height(self) -> int:
        """Return the greatest distance between the root and any subtree."""

        if self.is_empty():
            return 0
        elif len(self._subtrees) == 0:
            return 1
        else:
            max_height = 0
            for subtree in self._subtrees:
                if subtree.height() > max_height:
                    max_height = subtree.height()
            return max_height + 1

    def remove(self, item: Any) -> bool:
        """Remove the first <item> in this Tree.
        Promote the left most subtree in its place.
        Return True iff item was present and removed.

        If this tree is empty or <item> does not appear,
        do nothing and return False.
        """

        if self.is_empty():
            return False
        elif isinstance(item, self._root) and self._root == item:
            if len(self._subtrees) == 0:
                self._root = None
            else:
                left_most, prev = self._subtrees[0], self
                while len(left_most._subtrees) != 0:
                    left_most, prev = left_most._subtrees[0], left_most
                self._root = left_most._root
                prev._subtrees = prev._subtrees[1:]
            return True
        else:
            for subtree in self._subtrees:
                if subtree.remove(item):
                    return True
            return False

    def items_at_depth(self, depth: int) -> list[Tree]:
        """Return a list of all the Trees at <depth>.

        The root counts as depth of 0.
        """

        if self.is_empty():
            return []
        elif depth == 0:
            return [self]
        else:
            lst = []
            for subtree in self._subtrees:
                lst.extend(subtree.items_at_depth(depth - 1))
            return lst

    def chop(self, depth: int) -> None:
        """Remove all the subtrees of the trees at <depth>.

        The root counts as depth of 0.
        """

        if self.is_empty():
            return None
        elif depth == 0:
            self._subtrees = []
            return None
        else:
            for subtree in self._subtrees:
                subtree.chop(depth - 1)
            return None

    def __len__(self) -> int:
        """Return the amount of nodes in this Tree.
        >>> t1 = Tree(3, [])
        >>> len(t1)
        1
        >>> t3 = Tree(-11, [Tree(-2, []), Tree(10, []), Tree(-30, [])])
        >>> len(t3)
        4
        """

        if self.is_empty():
            return 0
        elif len(self._subtrees) == 0:
            return 1
        else:
            length = 1
            for subtree in self._subtrees:
                length += len(subtree)
            return length

    def get_ith_item(self, idx: int) -> Any | None:
        """Return the ith item in this Tree from a post-order traversal.

        Return None if <idx> > len(self) or self.is_empty()

        >>> t1 = Tree(17, [])
        >>> t1.get_ith_item(0)
        17
        >>> t3 = Tree(-11, [Tree(-2, []), Tree(10, []), Tree(-30, [])])
        >>> t3.get_ith_item(0)
        -2
        >>> t3.get_ith_item(1)
        10
        >>> t3.get_ith_item(2)
        -30
        >>> t3.get_ith_item(3)
        -11
        """

        if self.is_empty() or idx >= len(self):
            raise None
        elif idx == len(self) - 1:
            return self._root
        else:
            for subtree in self._subtrees:
                if len(subtree) - 1 >= idx:
                    item = subtree.get_ith_item(idx)
                    if item is not None:
                        return item
                else:
                    idx -= len(subtree)
            return None

    def all_strings(self) -> list[str]:
        """Return a list containing all strings that occur along a path in this tree.
        A string s occurs along a path in a tree iff s[0] is the value at the root,
        s[1] is the value at one of the root’s children, s[2] is the value at one of
        that node’s children, and so on, and the last character in s is a leaf.
        No string occurs in an empty tree.

        Precondition: Each value in this tree is a string of length 1.

        >>> t = Tree(None, [])
        >>> t.all_strings()
        []

        >>> t = Tree('i', [Tree('t', []), Tree('n', []), Tree('f', [])])
        >>> t.all_strings()
        ['it', 'in', 'if']

        >>> tiny = Tree('r', [Tree('t', [])])
        >>> child1 = Tree('a', [tiny, Tree('t', []), Tree('d', [])])
        >>> child2 = Tree('r', [Tree('a', [Tree('m', [])])])
        >>> child3 = Tree('i', [])
        >>> t = Tree('p', [child1, child2, child3])
        >>> t.all_strings()
        ['part', 'pat', 'pad', 'pram', 'pi']
        """

        if self.is_empty():
            return []
        elif len(self._subtrees) == 0:
            return [self._root]
        else:
            lst = []
            for subtree in self._subtrees:
                substrings = subtree.all_strings()
                for item in substrings:
                    lst.append(self._root + item)
            return lst
