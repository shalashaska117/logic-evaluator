from qm_initial import create_initial_terms
from qm_combine import combine_once


def find_prime_implicants(minterms, num_vars):
    """
    Runs the iterative Quine-McCluskey combination process
    until no more combinations are possible.

    Parameters:
        minterms — list of decimal minterms
        num_vars — number of variables

    Returns:
        list of all prime implicants
    """

    # create the initial terms directly from the minterms
    current_terms = create_initial_terms(minterms, num_vars)

    # all prime implicants collected across all rounds
    all_prime_implicants = []

    while current_terms:
        next_terms, prime_implicants = combine_once(current_terms)

        # keep the prime implicants found in this round
        all_prime_implicants.extend(prime_implicants)

        # move to the next round
        current_terms = next_terms

    return all_prime_implicants