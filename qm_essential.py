def find_essential_prime_implicants(chart):
    """
    Finds all essential prime implicants from the prime implicant chart.

    A prime implicant is essential if it is the only implicant covering
    at least one minterm.

    Parameters:
        chart — dictionary:
                minterm -> list of prime implicants covering it

    Returns:
        list of essential prime implicants without duplicates
    """

    essential = []
    seen_bits = set()

    for minterm, covering_terms in chart.items():
        if len(covering_terms) == 1:
            term = covering_terms[0]

            if term.bits not in seen_bits:
                essential.append(term)
                seen_bits.add(term.bits)

    return essential