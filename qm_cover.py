def get_covered_minterms(terms):
    """
    Computes the set of minterms covered by a collection of prime implicants.

    Parameters:
        terms — iterable of QMTerm objects

    Returns:
        set of covered minterms
    """

    covered = set()

    for term in terms:
        covered |= term.covers

    return covered


def get_uncovered_minterms(minterms, selected_terms):
    """
    Computes which minterms remain uncovered after selecting some implicants.

    Parameters:
        minterms       — list of all required minterms
        selected_terms — iterable of already selected QMTerm objects

    Returns:
        sorted list of uncovered minterms
    """

    covered = get_covered_minterms(selected_terms)
    return sorted(set(minterms) - covered)