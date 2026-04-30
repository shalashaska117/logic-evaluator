def remove_duplicate_solutions(solutions):
    """
    Removes duplicate solution sets while preserving logical equivalence.

    Each solution is represented as a set of implicant bitstrings.
    Since sets are not hashable, each one is converted to a sorted tuple
    to detect duplicates.

    Parameters:
        solutions — list of sets of implicant bitstrings

    Returns:
        list of unique solution sets
    """

    unique = []
    seen = set()

    for solution in solutions:
        key = tuple(sorted(solution))

        if key not in seen:
            seen.add(key)
            unique.append(solution)

    return unique


def remove_supersets(solutions):
    """
    Removes non-minimal solutions that are supersets of smaller solutions.

    Example:
        {'P1', 'P2'} and {'P1', 'P2', 'P3'}

    The second one is worse because it contains every implicant of the first
    plus one extra, so it can be discarded immediately.

    Parameters:
        solutions — list of sets of implicant bitstrings

    Returns:
        list of reduced solutions
    """

    reduced = []

    for current in solutions:
        is_superset = False

        for other in solutions:
            # skip self-comparison
            if current == other:
                continue

            # if current strictly contains another valid solution,
            # then current is not minimal
            if current > other:
                is_superset = True
                break

        if not is_superset:
            reduced.append(current)

    return reduced


def multiply_sums(product, new_sum):
    """
    Multiplies the current Petrick product by one additional sum.

    In Petrick's method:
        (A + B)(C + D)

    is expanded into:
        AC + AD + BC + BD

    Here each product term is represented as a set of implicant identifiers.

    Parameters:
        product — list of current product terms
                  each product term is a set of implicant bitstrings

        new_sum — list of implicant bitstrings appearing in the next sum

    Returns:
        list of expanded product terms
    """

    expanded = []

    for existing_term in product:
        for implicant_bits in new_sum:
            # union means: add one implicant to the current combination
            combined = set(existing_term)
            combined.add(implicant_bits)
            expanded.append(combined)

    # simplify after every multiplication step
    expanded = remove_duplicate_solutions(expanded)
    expanded = remove_supersets(expanded)

    return expanded


def solution_cost(solution, bit_to_term):
    """
    Computes the cost of one Petrick solution.

    Cost is measured using two criteria:
        1. number of implicants
        2. total number of literals

    This allows choosing:
        - the solution with the fewest implicants
        - and, among ties, the one with the fewest literals

    Parameters:
        solution    — set of implicant bitstrings
        bit_to_term — dictionary mapping bitstrings to QMTerm objects

    Returns:
        tuple:
            (number_of_implicants, total_number_of_literals)
    """

    number_of_implicants = len(solution)
    total_literals = 0

    for bits in solution:
        total_literals += bit_to_term[bits].literal_count()

    return (number_of_implicants, total_literals)


def apply_petrick_method(chart, uncovered_minterms, candidate_terms):
    """
    Applies Petrick's Method to find the optimal additional prime implicants
    needed to cover the remaining uncovered minterms.

    Parameters:
        chart             — dictionary:
                            minterm -> list of prime implicants covering it

        uncovered_minterms — iterable of minterms still not covered
        candidate_terms    — list of prime implicants allowed for selection
                             (usually the non-essential ones)

    Returns:
        list of QMTerm objects representing the optimal additional implicants
    """

    # quick lookup from bitstring to QMTerm
    # this assumes that each prime implicant bit pattern is unique
    bit_to_term = {term.bits: term for term in candidate_terms}

    # build the Petrick expression as a product of sums
    #
    # example:
    #   m1 -> [P1, P2]
    #   m2 -> [P2, P3]
    #
    # becomes:
    #   (P1 + P2)(P2 + P3)
    sums = []

    for minterm in uncovered_minterms:
        covering_terms = []

        for term in chart[minterm]:
            # only include terms that are allowed as candidates
            if term.bits in bit_to_term:
                covering_terms.append(term.bits)

        # if no candidate can cover a required minterm, minimization fails
        if not covering_terms:
            raise ValueError(
                f"No candidate prime implicant can cover uncovered minterm {minterm}"
            )

        sums.append(covering_terms)

    # special case — nothing to cover
    if not sums:
        return []

    # initialize the product with the first sum:
    #   (P1 + P2) -> [{P1}, {P2}]
    product = [{bits} for bits in sums[0]]

    # multiply by the remaining sums one by one
    for new_sum in sums[1:]:
        product = multiply_sums(product, new_sum)

    # choose the best solution according to:
    #   1. fewest implicants
    #   2. fewest total literals
    best_solution = min(product, key=lambda solution: solution_cost(solution, bit_to_term))

    # convert the chosen bitstrings back into QMTerm objects
    selected_terms = [bit_to_term[bits] for bits in sorted(best_solution)]

    return selected_terms