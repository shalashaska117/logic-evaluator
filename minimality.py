from tokenizer import tokenize
from logic_parser import Parser
from minimize import minimize_from_minterms
from minterms import get_minterms
from normalize import normalize_to_basic_ops


def count_literals(node):
    """
    Counts the total number of literals in the AST.

    A literal is:
        - a variable such as A
        - a negated variable such as NOT A

    Constants TRUE and FALSE do not count as literals.
    """

    if node is None:
        return 0

    if node.is_variable():
        return 1

    if node.is_constant():
        return 0

    if node.value == 'NOT':
        return count_literals(node.left)

    return count_literals(node.left) + count_literals(node.right)


def count_or_terms(node):
    """
    Counts the number of top-level OR terms in the expression.
    """

    if node is None:
        return 0

    if node.type == 'OP' and node.value == 'OR':
        return count_or_terms(node.left) + count_or_terms(node.right)

    return 1


def expression_cost(tree):
    """
    Computes the structural cost of an expression.

    Returned tuple:
        (number_of_or_terms, number_of_literals)
    """
    return (
        count_or_terms(tree),
        count_literals(tree)
    )


def parse_expression(expression):
    """
    Tokenizes and parses a textual expression into an AST.
    """
    tokens = tokenize(expression)
    parser = Parser(tokens)
    return parser.parse()


def analyze_minimality(original_tree):
    """
    Analyzes whether the original logical expression is already minimal.

    The original expression is first normalized so that only
    AND / OR / NOT remain. This makes the comparison meaningful
    against the minimized SOP-style result.
    """

    variables, minterms = get_minterms(original_tree)
    minimization_result = minimize_from_minterms(variables, minterms)
    minimized_expression = minimization_result["minimized_expression"]

    # normalize the original expression before measuring its cost
    normalized_original_tree = normalize_to_basic_ops(original_tree)

    # parse the minimized expression into an AST
    minimized_tree = parse_expression(minimized_expression)

    original_cost = expression_cost(normalized_original_tree)
    minimized_cost = expression_cost(minimized_tree)

    is_minimal = (original_cost <= minimized_cost)

    return {
        "variables": variables,
        "minterms": minterms,
        "original_cost": original_cost,
        "minimized_cost": minimized_cost,
        "minimized_expression": minimized_expression,
        "minimized_expression_compact": minimization_result["minimized_expression_compact"],
        "is_minimal": is_minimal
    }


def print_minimality_report(report):
    """
    Prints a readable summary of the minimality analysis.
    """

    print("Minimality analysis:")
    print()

    print(f"Variables           : {report['variables']}")
    print(f"Minterms            : {report['minterms']}")
    print()

    print(f"Original cost       : {report['original_cost']}")
    print(f"Minimized cost      : {report['minimized_cost']}")
    print()

    print(f"Minimized expression: {report['minimized_expression']}")
    print(f"Compact form        : {report['minimized_expression_compact']}")
    print()

    if report["is_minimal"]:
        print("The original expression is already minimal or more compact than the minimized SOP form.")
    else:
        print("The original expression is NOT minimal compared to the minimized SOP form.")