from dataclasses import dataclass


@dataclass
class Node:
    """
    Node — fundamental building block of the Abstract Syntax Tree (AST).

    Supported node types:
        - 'OP'    : logical operator node
        - 'VAR'   : variable leaf node
        - 'CONST' : boolean constant leaf node

    Fields:
        type  — category of the node
        value — operator name, variable name, or boolean value
        left  — left child
        right — right child
    """

    # type of node: 'OP', 'VAR', or 'CONST'
    type: str

    # stored value:
    #   - operator name such as 'AND', 'NOT'
    #   - variable name such as 'A'
    #   - boolean constant such as True / False
    value: object

    # left child — used by unary and binary operators
    left: 'Node' = None

    # right child — used only by binary operators
    right: 'Node' = None

    def is_leaf(self):
        """
        Returns True if the node is a leaf.

        Leaf nodes are:
            - variables
            - constants
        """
        return self.type in ('VAR', 'CONST')

    def is_variable(self):
        """
        Returns True if the node is a variable leaf.
        """
        return self.type == 'VAR'

    def is_constant(self):
        """
        Returns True if the node is a boolean constant leaf.
        """
        return self.type == 'CONST'

    def is_unary(self):
        """
        Returns True if the node is a unary operator.

        In this project, the only unary operator is NOT.
        """
        return self.type == 'OP' and self.value == 'NOT'

    def is_binary(self):
        """
        Returns True if the node is a binary operator.
        """
        return self.type == 'OP' and self.value != 'NOT'

    def __repr__(self):
        """
        Returns a readable string representation of the node.

        Examples:
            A
            TRUE
            (NOT A)
            (A AND B)
        """

        # variable leaf
        if self.is_variable():
            return self.value

        # constant leaf
        if self.is_constant():
            return 'TRUE' if self.value else 'FALSE'

        # unary operator
        if self.is_unary():
            return f"({self.value} {self.left})"

        # binary operator
        return f"({self.left} {self.value} {self.right})"