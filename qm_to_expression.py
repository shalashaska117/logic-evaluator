def term_to_expression(term, variables):
    """
    Converts a QMTerm bit pattern into a logical expression string
    using the verbose form with AND / OR / NOT.

    Example:
        bits = "1-0"
        variables = ['A', 'B', 'C']

    becomes:
        (A AND NOT C)
    """

    literals = []

    for bit, variable in zip(term.bits, variables):
        if bit == '1':
            literals.append(variable)

        elif bit == '0':
            literals.append(f"NOT {variable}")

        # '-' means the variable is omitted

    if not literals:
        return "TRUE"

    if len(literals) == 1:
        return literals[0]

    return "(" + " AND ".join(literals) + ")"


def terms_to_expression(terms, variables):
    """
    Converts a collection of QM terms into a verbose minimized expression.

    Example:
        (A AND B) OR (A AND NOT C)
    """

    expressions = [term_to_expression(term, variables) for term in terms]

    if not expressions:
        return "FALSE"

    if len(expressions) == 1:
        return expressions[0]

    return " OR ".join(expressions)


def term_to_compact_expression(term, variables):
    """
    Converts a QMTerm bit pattern into compact Boolean algebra notation.

    Rules:
        - '1' -> variable in positive form
        - '0' -> variable followed by apostrophe
        - '-' -> variable omitted

    Example:
        bits = "1010"
        variables = ['A', 'B', 'C', 'D']

    becomes:
        AB'CD'
    """

    literals = []

    for bit, variable in zip(term.bits, variables):
        if bit == '1':
            literals.append(variable)

        elif bit == '0':
            literals.append(f"{variable}'")

        # '-' means the variable is omitted

    # all variables eliminated -> constant true
    if not literals:
        return "1"

    return "".join(literals)


def terms_to_compact_expression(terms, variables):
    """
    Converts a collection of QM terms into compact Boolean algebra notation.

    Example:
        AB + AC' + BCD

    Notes:
        - sum terms are joined with '+'
        - FALSE is represented as 0
        - TRUE is represented as 1
    """

    expressions = [term_to_compact_expression(term, variables) for term in terms]

    if not expressions:
        return "0"

    if len(expressions) == 1:
        return expressions[0]

    return " + ".join(expressions)