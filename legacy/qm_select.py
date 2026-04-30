def select_additional_prime_implicants(prime_implicants, essential_terms, minterms):
    """
    Selects additional prime implicants to cover the minterms
    that remain uncovered after choosing the essential ones.

    This implementation uses a greedy strategy:
        at each step, choose the implicant that covers the largest
        number of still-uncovered minterms.

    Parameters:
        prime_implicants — list of all prime implicants
        essential_terms  — list of already selected essential implicants
        minterms         — list of all minterms that must be covered

    Returns:
        list of additional prime implicants
    """

    already_covered = set()
    for term in essential_terms:
        already_covered |= term.covers

    uncovered = set(minterms) - already_covered

    additional_terms = []

    essential_bits = {term.bits for term in essential_terms}
    candidates = [term for term in prime_implicants if term.bits not in essential_bits]

    while uncovered:
        best_term = None
        best_coverage = set()

        for term in candidates:
            current_coverage = term.covers & uncovered

            if len(current_coverage) > len(best_coverage):
                best_term = term
                best_coverage = current_coverage

        if best_term is None:
            raise ValueError("Could not cover all minterms with the available prime implicants")

        additional_terms.append(best_term)
        uncovered -= best_coverage
        candidates.remove(best_term)

    return additional_terms