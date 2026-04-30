from quine_mccluskey import find_prime_implicants
from qm_chart import build_prime_implicant_chart
from qm_essential import find_essential_prime_implicants
from qm_cover import get_uncovered_minterms
from qm_petrick import apply_petrick_method
from qm_to_expression import terms_to_expression, terms_to_compact_expression


def remove_duplicate_terms(terms):
    """
    Removes duplicate QMTerm objects based on their bit pattern.
    """

    unique = []
    seen_bits = set()

    for term in terms:
        if term.bits not in seen_bits:
            unique.append(term)
            seen_bits.add(term.bits)

    return unique


def minimize_from_minterms(variables, minterms):
    """
    Minimizes a boolean function starting from variables and minterms.
    """

    if not minterms:
        return {
            "prime_implicants": [],
            "essential_prime_implicants": [],
            "additional_prime_implicants": [],
            "selected_terms": [],
            "minimized_expression": "FALSE",
            "minimized_expression_compact": "0"
        }

    if len(minterms) == 2 ** len(variables):
        return {
            "prime_implicants": [],
            "essential_prime_implicants": [],
            "additional_prime_implicants": [],
            "selected_terms": [],
            "minimized_expression": "TRUE",
            "minimized_expression_compact": "1"
        }

    prime_implicants = find_prime_implicants(minterms, len(variables))
    prime_implicants = remove_duplicate_terms(prime_implicants)

    chart = build_prime_implicant_chart(prime_implicants, minterms)
    essential_terms = find_essential_prime_implicants(chart)

    uncovered_minterms = get_uncovered_minterms(minterms, essential_terms)

    essential_bits = {term.bits for term in essential_terms}
    candidate_terms = [term for term in prime_implicants if term.bits not in essential_bits]

    if uncovered_minterms:
        additional_terms = apply_petrick_method(chart, uncovered_minterms, candidate_terms)
    else:
        additional_terms = []

    selected_terms = remove_duplicate_terms(essential_terms + additional_terms)

    minimized_expression = terms_to_expression(selected_terms, variables)
    minimized_expression_compact = terms_to_compact_expression(selected_terms, variables)

    return {
        "prime_implicants": prime_implicants,
        "essential_prime_implicants": essential_terms,
        "additional_prime_implicants": additional_terms,
        "selected_terms": selected_terms,
        "minimized_expression": minimized_expression,
        "minimized_expression_compact": minimized_expression_compact
    }