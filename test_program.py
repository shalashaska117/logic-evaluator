from tokenizer import tokenize
from logic_parser import Parser
from evaluator import evaluate
from minterms import get_minterms
from minimize import minimize_from_minterms
from minimality import analyze_minimality
from kmap import generate_kmap_data, get_kmap_minterms


def parse_expression(expression):
    """
    Tokenizes and parses an expression into an AST.

    This helper is used by all tests so that every test follows
    the same pipeline used by the main program.
    """
    tokens = tokenize(expression)
    parser = Parser(tokens)
    return parser.parse()


def run_single_test(expression, expected_minterms=None, expected_minimized=None):
    """
    Runs a complete test on one logical expression.

    The test checks:
        - tokenization
        - parsing
        - evaluation through minterms
        - minimization
        - minimality analysis
        - Karnaugh map consistency, when supported

    Parameters:
        expression         — logical expression to test
        expected_minterms  — optional expected list of minterms
        expected_minimized — optional expected compact minimized expression
    """

    print("=" * 70)
    print(f"Testing: {expression}")
    print("=" * 70)

    # parse expression into AST
    tree = parse_expression(expression)

    # extract minterms from truth table evaluation
    variables, minterms = get_minterms(tree)

    print(f"Variables: {variables}")
    print(f"Minterms : {minterms}")

    # check expected minterms if provided
    if expected_minterms is not None:
        assert minterms == expected_minterms, (
            f"Wrong minterms for {expression}. "
            f"Expected {expected_minterms}, got {minterms}"
        )

    # minimize expression
    minimization = minimize_from_minterms(variables, minterms)

    print(f"Minimized verbose: {minimization['minimized_expression']}")
    print(f"Minimized compact: {minimization['minimized_expression_compact']}")

    # check expected compact minimized expression if provided
    if expected_minimized is not None:
        assert minimization["minimized_expression_compact"] == expected_minimized, (
            f"Wrong minimization for {expression}. "
            f"Expected {expected_minimized}, got {minimization['minimized_expression_compact']}"
        )

    # run minimality analysis
    minimality = analyze_minimality(tree)

    print(f"Original cost : {minimality['original_cost']}")
    print(f"Minimal cost  : {minimality['minimized_cost']}")
    print(f"Is minimal    : {minimality['is_minimal']}")

    # check Karnaugh map consistency when available
    try:
        kmap_data = generate_kmap_data(tree)
        kmap_minterms = get_kmap_minterms(kmap_data)

        assert kmap_minterms == minterms, (
            f"K-map minterms mismatch for {expression}. "
            f"Expected {minterms}, got {kmap_minterms}"
        )

        print("K-map check   : passed")

    except ValueError:
        # K-map is supported only for selected variable counts
        print("K-map check   : skipped")

    print("Test result   : passed")
    print()


def run_error_test(expression):
    """
    Tests that an invalid expression correctly raises an error.

    This is useful for checking syntax validation.
    """

    print("=" * 70)
    print(f"Testing invalid expression: {expression}")
    print("=" * 70)

    try:
        parse_expression(expression)

    except ValueError as error:
        print(f"Correctly rejected with error: {error}")
        print("Test result   : passed")
        print()
        return

    raise AssertionError(f"Expression should have failed but was accepted: {expression}")


def run_all_tests():
    """
    Runs all program tests.

    These tests cover:
        - constants
        - variables
        - unary operators
        - binary operators
        - tautologies
        - contradictions
        - minimization
        - invalid syntax
    """

    # constants
    run_single_test("TRUE", expected_minterms=[0], expected_minimized="1")
    run_single_test("FALSE", expected_minterms=[], expected_minimized="0")

    # simple variables
    run_single_test("A", expected_minterms=[1], expected_minimized="A")
    run_single_test("NOT A", expected_minterms=[0], expected_minimized="A'")

    # basic binary operators
    run_single_test("A AND B", expected_minterms=[3], expected_minimized="AB")
    run_single_test("A OR B", expected_minterms=[1, 2, 3], expected_minimized="B + A")
    run_single_test("A XOR B", expected_minterms=[1, 2])

    # implication and biconditional
    run_single_test("A IMPLIES B", expected_minterms=[0, 1, 3])
    run_single_test("A IFF B", expected_minterms=[0, 3])

    # tautology and contradiction
    run_single_test("A OR NOT A", expected_minterms=[0, 1], expected_minimized="1")
    run_single_test("A AND NOT A", expected_minterms=[], expected_minimized="0")

    # expression with three variables
    run_single_test("A AND (B OR C)", expected_minterms=[5, 6, 7])

    # expression with four variables
    run_single_test("A OR B XOR (C NAND D)")

    # invalid syntax tests
    run_error_test("A A")
    run_error_test("A AND")
    run_error_test("AND A")
    run_error_test("(A OR B")

    print("=" * 70)
    print("ALL TESTS PASSED")
    print("=" * 70)


if __name__ == "__main__":
    run_all_tests()