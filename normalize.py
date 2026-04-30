from node import Node


def clone(node):
    """
    Creates a deep copy of an AST node.
    """

    if node is None:
        return None

    return Node(
        node.type,
        node.value,
        clone(node.left),
        clone(node.right)
    )


def normalize_to_basic_ops(node):
    """
    Rewrites the AST so that only these operators remain:
        - NOT
        - AND
        - OR

    Rewritten operators:
        NAND, NOR, XOR, IMPLIES, IFF
    """

    if node is None:
        return None

    # leaves remain unchanged
    if node.is_leaf():
        return clone(node)

    # first normalize children recursively
    left = normalize_to_basic_ops(node.left)
    right = normalize_to_basic_ops(node.right)

    # basic operators already allowed
    if node.value == 'NOT':
        return Node('OP', 'NOT', left)

    if node.value == 'AND':
        return Node('OP', 'AND', left, right)

    if node.value == 'OR':
        return Node('OP', 'OR', left, right)

    # NAND(A, B) = NOT(A AND B)
    if node.value == 'NAND':
        return Node('OP', 'NOT', Node('OP', 'AND', left, right))

    # NOR(A, B) = NOT(A OR B)
    if node.value == 'NOR':
        return Node('OP', 'NOT', Node('OP', 'OR', left, right))

    # IMPLIES(A, B) = (NOT A) OR B
    if node.value == 'IMPLIES':
        return Node('OP', 'OR', Node('OP', 'NOT', left), right)

    # IFF(A, B) = (A AND B) OR ((NOT A) AND (NOT B))
    if node.value == 'IFF':
        same_true = Node('OP', 'AND', left, right)
        same_false = Node('OP', 'AND', Node('OP', 'NOT', clone(left)), Node('OP', 'NOT', clone(right)))
        return Node('OP', 'OR', same_true, same_false)

    # XOR(A, B) = (A AND (NOT B)) OR ((NOT A) AND B)
    if node.value == 'XOR':
        left_only = Node('OP', 'AND', clone(left), Node('OP', 'NOT', clone(right)))
        right_only = Node('OP', 'AND', Node('OP', 'NOT', clone(left)), clone(right))
        return Node('OP', 'OR', left_only, right_only)

    raise ValueError(f"Unknown operator during normalization: '{node.value}'")