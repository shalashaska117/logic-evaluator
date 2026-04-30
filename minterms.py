import itertools
from evaluator import evaluate
from truth_table import get_variables


def get_minterms(tree):
    """
    Extracts the minterms of the logical expression.

    A minterm is the index of a truth table row for which
    the expression evaluates to True.

    The row index is interpreted as the binary number formed
    by the variable assignment, using the sorted variable order.

    Example with variables A, B, C:

        A B C = 0 1 1

    corresponds to binary 011, which is decimal 3.

    Parameters:
        tree — root node of the AST

    Returns:
        variables — sorted list of variable names
        minterms  — list of decimal indices where the expression is True
    """

    # collect variables in sorted order so the binary encoding
    # of each row is stable and predictable
    variables = sorted(get_variables(tree))

    # number of variables determines the number of truth table rows
    n = len(variables)

    # list of decimal row indices where the expression is True
    minterms = []

    # handle constant expressions (no variables)
    if n == 0:
        result = evaluate(tree, {})
        if result:
            return variables, [0]  # TRUE
        else:
            return variables, []   # FALSE

    # generate all possible True/False assignments
    for combination in itertools.product([False, True], repeat=n):

        # map each variable to its boolean value
        values = dict(zip(variables, combination))

        # evaluate the expression on this assignment
        result = evaluate(tree, values)

        # if the expression is true, convert the row to a decimal index
        if result:
            # convert booleans to a binary string like "011"
            bits = ''.join('1' if value else '0' for value in combination)

            # convert the binary string to decimal
            minterms.append(int(bits, 2))

    return variables, minterms