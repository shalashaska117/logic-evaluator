def build_prime_implicant_chart(prime_implicants, minterms):
    """
    Builds the prime implicant chart.

    The chart maps each minterm to the list of prime implicants
    that cover it.

    Example:
        minterm 3 -> [term1, term2]

    Parameters:
        prime_implicants — list of QMTerm objects
        minterms         — list of decimal minterms

    Returns:
        dictionary where:
            key   = minterm
            value = list of prime implicants that cover that minterm
    """

    chart = {}

    for minterm in minterms:
        chart[minterm] = []

        for term in prime_implicants:
            if minterm in term.covers:
                chart[minterm].append(term)

    return chart


def print_prime_implicant_chart(chart):
    """
    Prints the prime implicant chart in a readable textual format.

    Example:
        1 -> ['0-1']
        3 -> ['0-1', '-11']
    """
    print("Prime implicant chart:")
    print()

    for minterm, terms in chart.items():
        labels = [term.bits for term in terms]
        print(f"{minterm:>3} -> {labels}")