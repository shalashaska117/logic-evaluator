def evaluate(node, values):
    """
    Evaluates a logical expression tree using the variable assignments
    provided in the values dictionary.

    Parameters:
        node   — current AST node
        values — dictionary mapping variable names to boolean values

    Returns:
        boolean result of the subtree

    Raises:
        ValueError if:
            - a variable has no assigned value
            - the AST is malformed
            - an operator is unknown
    """

    # safety check — a missing node indicates a malformed AST
    if node is None:
        raise ValueError("Cannot evaluate an empty node")

    # constant leaf — return its stored boolean value directly
    if node.is_constant():
        return node.value

    # variable leaf — retrieve the assigned value from the environment
    if node.is_variable():
        if node.value not in values:
            raise ValueError(f"Variable '{node.value}' has no assigned value")

        return values[node.value]

    # unary operator — NOT
    if node.value == 'NOT':
        if node.left is None:
            raise ValueError("Malformed AST: NOT node is missing its operand")

        operand = evaluate(node.left, values)
        return not operand

    # all remaining supported operators are binary
    if node.left is None or node.right is None:
        raise ValueError(f"Malformed AST: operator '{node.value}' requires two operands")

    left = evaluate(node.left, values)
    right = evaluate(node.right, values)

    if node.value == 'AND':
        return left and right

    if node.value == 'OR':
        return left or right

    if node.value == 'XOR':
        return left != right

    if node.value == 'NAND':
        return not (left and right)

    if node.value == 'NOR':
        return not (left or right)

    if node.value == 'IMPLIES':
        return (not left) or right

    if node.value == 'IFF':
        return left == right

    raise ValueError(f"Unknown operator in AST: '{node.value}'")