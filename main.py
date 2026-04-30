from tokenizer import tokenize
from logic_parser import Parser
from visualizer import print_tree
from truth_table import generate_truth_table
from minterms import get_minterms
from minimize import minimize_from_minterms
from qm_report import print_minimization_report
from minimality import analyze_minimality, print_minimality_report
from kmap import generate_kmap_data, print_kmap, get_kmap_minterms


def main():
    """
    Main entry point of the logical expression evaluator project.

    Full pipeline:
        1. read the input expression
        2. tokenize it
        3. parse it into an AST
        4. print the AST
        5. generate the truth table
        6. extract the minterms
        7. minimize the function with Quine-McCluskey + Petrick
        8. analyze whether the original expression is already minimal
        9. generate the Karnaugh map when supported

    The program is wrapped in a try/except block so that syntax
    or semantic errors are reported cleanly instead of crashing.
    """

    print("Logical Expression Evaluator")
    print()
    print("Supported operators:")
    print("  NOT, AND, OR, XOR, NAND, NOR, IMPLIES, IFF")
    print("Supported constants:")
    print("  TRUE, FALSE")
    print()
    print("Examples:")
    print("  A AND (B OR C)")
    print("  NOT A IMPLIES B")
    print("  A OR NOT A")
    print("  TRUE")
    print()

    # read the expression from the user
    expression = input("Enter a logical expression: ").strip()

    # reject empty input early
    if not expression:
        print()
        print("Error: empty expression.")
        return

    try:
        # ============================================================
        # 1. Tokenization
        # ============================================================

        # convert the raw input string into a token sequence
        tokens = tokenize(expression)

        print()
        print("=" * 60)
        print("TOKENS")
        print("=" * 60)

        for token in tokens:
            print(f"  {token}")

        # ============================================================
        # 2. Parsing
        # ============================================================

        # build the Abstract Syntax Tree from the token sequence
        parser = Parser(tokens)
        tree = parser.parse()

        print()
        print("=" * 60)
        print("ABSTRACT SYNTAX TREE")
        print("=" * 60)

        print_tree(tree)

        # ============================================================
        # 3. Truth Table
        # ============================================================

        print()
        print("=" * 60)
        print("TRUTH TABLE")
        print("=" * 60)
        print()

        generate_truth_table(tree, expression)

        # ============================================================
        # 4. Minterms
        # ============================================================

        # extract variables and minterms from the evaluated function
        variables, minterms = get_minterms(tree)

        print()
        print("=" * 60)
        print("MINTERMS")
        print("=" * 60)
        print(f"Variables: {variables}")
        print(f"Minterms : {minterms}")

        # ============================================================
        # 5. Minimization
        # ============================================================

        minimization_result = minimize_from_minterms(variables, minterms)

        print()
        print("=" * 60)
        print("MINIMIZATION")
        print("=" * 60)
        print()

        print_minimization_report(minimization_result)

        # explicit highlight of the compact algebraic form
        print()
        print("Compact minimized expression:")
        print(f"  {minimization_result['minimized_expression_compact']}")

        # ============================================================
        # 6. Minimality analysis
        # ============================================================

        minimality_report = analyze_minimality(tree)

        print()
        print("=" * 60)
        print("MINIMALITY ANALYSIS")
        print("=" * 60)
        print()

        print_minimality_report(minimality_report)

        # ============================================================
        # 7. Karnaugh Map
        # ============================================================

        print()
        print("=" * 60)
        print("KARNAUGH MAP")
        print("=" * 60)
        print()

        try:
            kmap_data = generate_kmap_data(tree)
            print_kmap(kmap_data)

            # optional consistency check:
            # compare minterms from the K-map with those from the truth table
            kmap_minterms = get_kmap_minterms(kmap_data)

            print()
            print("K-Map consistency check:")
            print(f"K-Map minterms : {kmap_minterms}")
            print(f"Truth minterms : {minterms}")

            if kmap_minterms == minterms:
                print("K-Map check passed.")
            else:
                print("Warning: K-Map minterms do not match truth table minterms.")

        except ValueError as error:
            # K-map is intentionally limited to supported variable counts
            print(error)

        print()
        print("=" * 60)
        print("ANALYSIS COMPLETED")
        print("=" * 60)

    except ValueError as error:
        # syntax or semantic errors raised by tokenizer/parser/evaluator
        print()
        print(f"Error: {error}")

    except Exception as error:
        # fallback protection for unexpected runtime issues
        print()
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()