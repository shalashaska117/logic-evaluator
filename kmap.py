from truth_table import get_variables
from evaluator import evaluate


def gray_code_1bit():
    """
    Returns the 1-bit Gray code ordering.
    """
    return ["0", "1"]


def gray_code_2bit():
    """
    Returns the 2-bit Gray code ordering.

    This is the standard order used in Karnaugh maps so that
    adjacent cells differ in only one bit.
    """
    return ["00", "01", "11", "10"]


def generate_kmap_data(tree):
    """
    Generates the raw data needed to build a Karnaugh map.

    Supported variable counts:
        - 2 variables
        - 3 variables
        - 4 variables
        - 0 variables (constant expressions)

    Returns:
        dictionary containing:
            variables
            row_vars
            col_vars
            rows
            cols
            grid

    Raises:
        ValueError if the number of variables is not supported.
    """

    variables = sorted(get_variables(tree))
    n = len(variables)

    # constant expression — no variables
    if n == 0:
        result = evaluate(tree, {})
        return {
            "variables": [],
            "row_vars": [],
            "col_vars": [],
            "rows": ["-"],
            "cols": ["-"],
            "grid": [[1 if result else 0]]
        }

    # 1-variable K-map is not standard in your project design
    if n == 1:
        raise ValueError("Karnaugh map is defined here only for 2, 3, or 4 variables")

    # 2-variable map:
    # rows = A
    # cols = B
    if n == 2:
        row_vars = [variables[0]]
        col_vars = [variables[1]]
        rows = gray_code_1bit()
        cols = gray_code_1bit()

    # 3-variable map:
    # rows = A
    # cols = BC in Gray order
    elif n == 3:
        row_vars = [variables[0]]
        col_vars = [variables[1], variables[2]]
        rows = gray_code_1bit()
        cols = gray_code_2bit()

    # 4-variable map:
    # rows = AB in Gray order
    # cols = CD in Gray order
    elif n == 4:
        row_vars = [variables[0], variables[1]]
        col_vars = [variables[2], variables[3]]
        rows = gray_code_2bit()
        cols = gray_code_2bit()

    else:
        raise ValueError("Karnaugh map is supported only for 2, 3, or 4 variables")

    grid = []

    # build the grid row by row
    for row_bits in rows:
        current_row = []

        for col_bits in cols:
            values = {}

            # assign row bits
            for var, bit in zip(row_vars, row_bits):
                values[var] = (bit == "1")

            # assign column bits
            for var, bit in zip(col_vars, col_bits):
                values[var] = (bit == "1")

            # evaluate expression on this assignment
            result = evaluate(tree, values)
            current_row.append(1 if result else 0)

        grid.append(current_row)

    return {
        "variables": variables,
        "row_vars": row_vars,
        "col_vars": col_vars,
        "rows": rows,
        "cols": cols,
        "grid": grid
    }


def print_kmap(kmap_data):
    """
    Prints a Karnaugh map in a readable textual grid format.
    """

    row_vars = "".join(kmap_data["row_vars"]) if kmap_data["row_vars"] else "-"
    col_vars = "".join(kmap_data["col_vars"]) if kmap_data["col_vars"] else "-"
    rows = kmap_data["rows"]
    cols = kmap_data["cols"]
    grid = kmap_data["grid"]

    print("Karnaugh Map:")
    print()

    header = f"{row_vars}\\{col_vars}".ljust(8)
    header += " ".join(f"{col:^5}" for col in cols)
    print(header)
    print("-" * len(header))

    for row_label, row_values in zip(rows, grid):
        line = f"{row_label:<8}"
        line += " ".join(f"{value:^5}" for value in row_values)
        print(line)


def get_kmap_minterms(kmap_data):
    """
    Extracts the minterms directly from the Karnaugh map grid.

    This is useful for consistency checks against the truth table
    and Quine-McCluskey pipeline.

    Returns:
        sorted list of minterm indices
    """

    variables = kmap_data["variables"]
    row_vars = kmap_data["row_vars"]
    col_vars = kmap_data["col_vars"]
    rows = kmap_data["rows"]
    cols = kmap_data["cols"]
    grid = kmap_data["grid"]

    # constant case — no variables
    if not variables:
        return [0] if grid[0][0] == 1 else []

    minterms = []

    for r, row_bits in enumerate(rows):
        for c, col_bits in enumerate(cols):
            if grid[r][c] == 1:
                assignments = {}

                for var, bit in zip(row_vars, row_bits):
                    assignments[var] = bit

                for var, bit in zip(col_vars, col_bits):
                    assignments[var] = bit

                full_bits = "".join(assignments[var] for var in variables)
                minterms.append(int(full_bits, 2))

    return sorted(minterms)