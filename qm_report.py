def print_minimization_report(result):
    """
    Prints a readable report of the minimization result.

    Parameters:
        result — dictionary returned by minimize_from_minterms()
    """

    print("Prime implicants:")
    if result["prime_implicants"]:
        for term in result["prime_implicants"]:
            print(f"  {term.bits:<10} covers {sorted(term.covers)}")
    else:
        print("  none")

    print()
    print("Essential prime implicants:")
    if result["essential_prime_implicants"]:
        for term in result["essential_prime_implicants"]:
            print(f"  {term.bits:<10} covers {sorted(term.covers)}")
    else:
        print("  none")

    print()
    print("Additional prime implicants selected by Petrick's Method:")
    if result["additional_prime_implicants"]:
        for term in result["additional_prime_implicants"]:
            print(f"  {term.bits:<10} covers {sorted(term.covers)}")
    else:
        print("  none")

    print()
    print("Selected terms:")
    if result["selected_terms"]:
        for term in result["selected_terms"]:
            print(f"  {term.bits:<10} covers {sorted(term.covers)}")
    else:
        print("  none")

    print()
    print("Minimized expression:")
    print(f"  {result['minimized_expression']}")