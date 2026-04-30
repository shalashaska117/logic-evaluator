import itertools


def get_variables(node):
    """
    Walks the AST recursively and collects all variable names.

    Returns:
        a set containing every variable found in the tree

    Notes:
        - constants such as TRUE and FALSE are ignored
        - only variable leaves contribute to the returned set
    """
    if node is None:
        return set()

    # variable leaf — contributes one variable name
    if node.is_variable():
        return {node.value}

    # constant leaf — contributes no variable
    if node.is_constant():
        return set()

    # operator node — collect from both subtrees
    return get_variables(node.left) | get_variables(node.right)


def expression_to_string(node):
    """
    Rebuilds a readable textual expression from an AST node.

    This is used to create column headers for intermediate operations.
    """

    # variable leaf
    if node.is_variable():
        return node.value

    # constant leaf
    if node.is_constant():
        return 'TRUE' if node.value else 'FALSE'

    # unary operator
    if node.value == 'NOT':
        return f"(NOT {expression_to_string(node.left)})"

    # binary operator
    return f"({expression_to_string(node.left)} {node.value} {expression_to_string(node.right)})"


def collect_subexpressions(node):
    """
    Collects all operator subexpressions in post-order.

    Post-order means:
        - first collect children
        - then collect the current node

    This follows the natural evaluation order.
    """
    if node is None or node.is_leaf():
        return []

    subexpressions = []

    subexpressions.extend(collect_subexpressions(node.left))
    subexpressions.extend(collect_subexpressions(node.right))
    subexpressions.append(node)

    return subexpressions


def evaluate_with_steps(node, values, steps):
    """
    Evaluates the AST recursively and stores the result
    of every operator subexpression in the steps dictionary.

    Parameters:
        node   — current AST node
        values — dictionary mapping variables to boolean values
        steps  — dictionary:
                 key   = textual form of a subexpression
                 value = boolean result of that subexpression

    Returns:
        boolean result of the current subtree
    """

    # constant leaf
    if node.is_constant():
        return node.value

    # variable leaf
    if node.is_variable():
        if node.value not in values:
            raise ValueError(f"Variable '{node.value}' has no assigned value")
        return values[node.value]

    # unary operator — NOT
    if node.value == 'NOT':
        operand = evaluate_with_steps(node.left, values, steps)
        result = not operand
        steps[expression_to_string(node)] = result
        return result

    # binary operators
    left = evaluate_with_steps(node.left, values, steps)
    right = evaluate_with_steps(node.right, values, steps)

    if node.value == 'AND':
        result = left and right

    elif node.value == 'OR':
        result = left or right

    elif node.value == 'XOR':
        result = left != right

    elif node.value == 'NAND':
        result = not (left and right)

    elif node.value == 'NOR':
        result = not (left or right)

    elif node.value == 'IMPLIES':
        result = (not left) or right

    elif node.value == 'IFF':
        result = left == right

    else:
        raise ValueError(f"Unknown operator: '{node.value}'")

    steps[expression_to_string(node)] = result
    return result


def generate_truth_table(tree, expression=None):
    """
    Generates and prints the full truth table for the logical expression.

    The table includes:
        - all variables
        - all intermediate operations in evaluation order
        - the final result

    The full root expression is not duplicated among intermediate columns.
    """

    # optional title
    if expression is not None:
        print(f"Expression: {expression}")
        print()

    # collect and sort variables
    variables = sorted(get_variables(tree))
    n = len(variables)

    # collect subexpressions in evaluation order
    subexpressions = collect_subexpressions(tree)

    # remove the root expression from intermediate columns,
    # because it is already represented by the RESULT column
    if subexpressions and subexpressions[-1] is tree:
        subexpressions = subexpressions[:-1]

    operation_labels = [expression_to_string(node) for node in subexpressions]

    header_parts = variables + operation_labels + ["RESULT"]
    column_widths = [max(6, len(part)) for part in header_parts]

    header = " | ".join(
        f"{part:^{width}}" for part, width in zip(header_parts, column_widths)
    )
    print(header)
    print("-" * len(header))

    # if there are no variables, there is only one evaluation row
    if n == 0:
        steps = {}
        final_result = evaluate_with_steps(tree, {}, steps)

        row_values = []

        for label in operation_labels:
            row_values.append("1" if steps[label] else "0")

        row_values.append("1" if final_result else "0")

        row = " | ".join(
            f"{value:^{width}}" for value, width in zip(row_values, column_widths[len(variables):])
        )
        print(row)
        return

    # normal case — generate all possible assignments
    for combination in itertools.product([False, True], repeat=n):
        values = dict(zip(variables, combination))

        steps = {}
        final_result = evaluate_with_steps(tree, values, steps)

        row_values = []

        # variable values
        for value in combination:
            row_values.append("1" if value else "0")

        # intermediate operation values
        for label in operation_labels:
            row_values.append("1" if steps[label] else "0")

        # final result
        row_values.append("1" if final_result else "0")

        row = " | ".join(
            f"{value:^{width}}" for value, width in zip(row_values, column_widths)
        )
        print(row)