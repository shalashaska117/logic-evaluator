def print_prime_implicants(prime_implicants):
    """
    Prints the list of prime implicants in a readable format.

    Example:
        0-1   covers [1, 3]
        -11   covers [3, 7]
    """
    print("Prime implicants:")
    print()

    for term in prime_implicants:
        covered = sorted(term.covers)
        print(f"{term.bits:<10} covers {covered}")