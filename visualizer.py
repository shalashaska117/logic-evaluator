def print_tree(node, indent=0, label="root"):
    """
    Prints the Abstract Syntax Tree (AST) in a readable, indented format.

    Each node is displayed with:
        - its role in the tree (root, left, right)
        - its type (operator, variable, or constant)
        - its value
    """

    # base case — nothing to print
    if node is None:
        return

    # determine how to display the node
    if node.is_variable():
        node_repr = f"VAR:{node.value}"

    elif node.is_constant():
        node_repr = f"CONST:{'TRUE' if node.value else 'FALSE'}"

    else:
        node_repr = f"OP:{node.value}"

    # print current node
    print(" " * indent + f"[{label}] {node_repr}")

    # recursively print children
    if node.left is not None:
        print_tree(node.left, indent + 4, "left ")

    if node.right is not None:
        print_tree(node.right, indent + 4, "right")