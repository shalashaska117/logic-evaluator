from qm_term import QMTerm


def can_combine(a, b):
    """
    Checks whether two QM terms can be combined.

    Two terms can be combined if they differ in exactly one position,
    and all other positions are identical, including '-'.

    Examples:
        "001" and "011"   -> True
        "0-1" and "0-0"   -> True
        "0-1" and "1-0"   -> False
    """
    differences = 0

    for x, y in zip(a.bits, b.bits):
        if x != y:
            differences += 1

    return differences == 1


def merge_bits(bits_a, bits_b):
    """
    Merges two compatible bit patterns into a more general one.

    The single differing position is replaced by '-'.

    Example:
        "001" and "011" -> "0-1"
    """
    merged = []

    for x, y in zip(bits_a, bits_b):
        if x == y:
            merged.append(x)
        else:
            merged.append('-')

    return ''.join(merged)


def combine_once(terms):
    """
    Performs one combination pass of the Quine-McCluskey algorithm.

    Terms are compared pairwise. If two terms can be combined,
    they are merged into a new term with one more '-' position.

    Terms that are not combined during this pass are prime implicants
    for this round.

    Parameters:
        terms — list of QMTerm objects

    Returns:
        new_terms         — list of merged terms for the next round
        prime_implicants  — list of terms that could not be combined
    """

    # reset the combined flag before starting the pass
    for term in terms:
        term.combined = False

    new_terms = []
    seen = set()

    # compare every pair of terms
    for i in range(len(terms)):
        for j in range(i + 1, len(terms)):

            first = terms[i]
            second = terms[j]

            if can_combine(first, second):
                merged_bits = merge_bits(first.bits, second.bits)
                merged_covers = first.covers | second.covers

                # mark both original terms as combined
                first.combined = True
                second.combined = True

                # avoid duplicates in the next round
                key = (merged_bits, tuple(sorted(merged_covers)))
                if key not in seen:
                    seen.add(key)
                    new_terms.append(QMTerm(bits=merged_bits, covers=merged_covers))

    # terms not combined in this pass become prime implicants
    prime_implicants = [term for term in terms if not term.combined]

    return new_terms, prime_implicants