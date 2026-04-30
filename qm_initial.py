from qm_term import QMTerm
from qm_utils import to_binary_string


def create_initial_terms(minterms, num_vars):
    """
    Creates the initial list of Quine-McCluskey terms
    from the decimal minterms.

    Each minterm is converted into a fixed-width binary string.

    Example:
        minterms = [1, 3]
        num_vars = 3

    becomes:
        QMTerm("001", {1})
        QMTerm("011", {3})

    Parameters:
        minterms — list of decimal minterms
        num_vars — number of variables

    Returns:
        list of QMTerm objects
    """
    terms = []

    for minterm in minterms:
        bits = to_binary_string(minterm, num_vars)
        terms.append(QMTerm(bits=bits, covers={minterm}))

    return terms