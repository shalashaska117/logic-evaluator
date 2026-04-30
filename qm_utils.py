def to_binary_string(number, width):
    """
    Converts a decimal number into a binary string of fixed width.

    Example:
        to_binary_string(3, 4) -> "0011"

    Parameters:
        number — decimal integer
        width  — total number of bits

    Returns:
        binary string padded with leading zeros
    """
    return format(number, f'0{width}b')


def count_ones(bitstring):
    """
    Counts how many '1' characters appear in a bitstring.

    This is used to group terms in the Quine-McCluskey algorithm.

    Example:
        "1011" -> 3
    """
    return bitstring.count('1')


def differ_by_one_bit(a, b):
    """
    Checks whether two bitstrings differ in exactly one position.

    A valid combination is possible only if they differ in one bit.

    Example:
        "001" and "011" -> True
        "001" and "111" -> False
    """
    differences = 0

    for x, y in zip(a, b):
        if x != y:
            differences += 1

    return differences == 1


def combine_terms(a, b):
    """
    Combines two bitstrings that differ in exactly one position.

    The differing position is replaced by '-'.

    Example:
        "001" and "011" -> "0-1"

    Raises:
        ValueError if the terms differ in more than one position.
    """
    if not differ_by_one_bit(a, b):
        raise ValueError(f"Cannot combine '{a}' and '{b}'")

    combined = []

    for x, y in zip(a, b):
        if x == y:
            combined.append(x)
        else:
            combined.append('-')

    return ''.join(combined)