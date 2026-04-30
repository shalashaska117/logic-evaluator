from dataclasses import dataclass, field


@dataclass
class QMTerm:
    """
    Represents a term used in the Quine-McCluskey minimization process.

    Fields:
        bits      — binary pattern, possibly containing '-'
                    example: "0-1", "11-", "101"

        covers    — set of decimal minterms covered by this term
                    example: {1, 3}

        combined  — flag used during one combination pass
                    True if this term has been merged into a more general one
    """

    # bit representation of the term
    bits: str

    # set of minterm indices covered by this term
    covers: set = field(default_factory=set)

    # whether the term has been combined during the current pass
    combined: bool = False

    def count_ones(self):
        """
        Counts the number of literal '1' bits in the term.

        Example:
            "101-" -> 2
        """
        return self.bits.count('1')

    def literal_count(self):
        """
        Counts how many actual literals appear in this implicant.

        In a minimized implicant:
            - '1' means positive literal
            - '0' means negated literal
            - '-' means the variable is omitted

        Therefore, the number of literals is the number of positions
        that are not '-'.

        Example:
            "1-0"  -> 2
            "--1"  -> 1
            "---"  -> 0
        """
        return sum(1 for bit in self.bits if bit != '-')