from node import Node


class Parser:
    """
    Recursive descent parser.

    Converts a token stream into an Abstract Syntax Tree (AST).

    Precedence order (lowest to highest):
        IFF, IMPLIES, OR, XOR, NOR, AND, NAND, NOT, atom

    Notes:
        - NOT is unary
        - IMPLIES is parsed as right-associative
        - atoms include variables, constants, and parenthesized expressions
    """

    def __init__(self, tokens):
        # full token sequence produced by the tokenizer
        self.tokens = tokens

        # current index inside the token sequence
        self.pos = 0

    def peek(self):
        """
        Returns the current token without consuming it.
        """
        return self.tokens[self.pos]

    def consume(self, expected_type):
        """
        Consumes the current token if it matches the expected type.

        Raises:
            ValueError if the token type is different from the expected one.
        """
        token = self.tokens[self.pos]

        if token.type != expected_type:
            raise ValueError(
                f"Expected {expected_type} at position {self.pos}, but got {token.type}"
            )

        self.pos += 1
        return token

    def parse(self):
        """
        Entry point of the parser.

        Parses the full expression and verifies that no unexpected
        tokens remain after the expression ends.
        """
        node = self.parse_iff()

        if self.peek().type != 'EOF':
            raise ValueError(f"Unexpected token at position {self.pos}: {self.peek()}")

        return node

    def parse_iff(self):
        """
        Parses IFF operators.

        IFF has the lowest precedence.
        """
        left = self.parse_implies()

        while self.peek().type == 'IFF':
            self.consume('IFF')
            right = self.parse_implies()
            left = Node('OP', 'IFF', left, right)

        return left

    def parse_implies(self):
        """
        Parses IMPLIES operators.

        IMPLIES is right-associative:
            A IMPLIES B IMPLIES C
        becomes:
            A IMPLIES (B IMPLIES C)
        """
        left = self.parse_or()

        if self.peek().type == 'IMPLIES':
            self.consume('IMPLIES')
            right = self.parse_implies()
            return Node('OP', 'IMPLIES', left, right)

        return left

    def parse_or(self):
        """
        Parses OR operators.
        """
        left = self.parse_xor()

        while self.peek().type == 'OR':
            self.consume('OR')
            right = self.parse_xor()
            left = Node('OP', 'OR', left, right)

        return left

    def parse_xor(self):
        """
        Parses XOR operators.
        """
        left = self.parse_nor()

        while self.peek().type == 'XOR':
            self.consume('XOR')
            right = self.parse_nor()
            left = Node('OP', 'XOR', left, right)

        return left

    def parse_nor(self):
        """
        Parses NOR operators.
        """
        left = self.parse_and()

        while self.peek().type == 'NOR':
            self.consume('NOR')
            right = self.parse_and()
            left = Node('OP', 'NOR', left, right)

        return left

    def parse_and(self):
        """
        Parses AND operators.
        """
        left = self.parse_nand()

        while self.peek().type == 'AND':
            self.consume('AND')
            right = self.parse_nand()
            left = Node('OP', 'AND', left, right)

        return left

    def parse_nand(self):
        """
        Parses NAND operators.
        """
        left = self.parse_not()

        while self.peek().type == 'NAND':
            self.consume('NAND')
            right = self.parse_not()
            left = Node('OP', 'NAND', left, right)

        return left

    def parse_not(self):
        """
        Parses unary NOT operators.

        Recursive structure allows nested negations such as:
            NOT NOT A
        """
        if self.peek().type == 'NOT':
            self.consume('NOT')
            operand = self.parse_not()
            return Node('OP', 'NOT', operand)

        return self.parse_atom()

    def parse_atom(self):
        """
        Parses atomic expressions.

        An atom can be:
            - a variable
            - a constant
            - a parenthesized expression
        """
        token = self.peek()

        # variable leaf
        if token.type == 'VAR':
            self.consume('VAR')
            return Node('VAR', token.value)

        # constant leaf
        if token.type == 'CONST':
            self.consume('CONST')
            return Node('CONST', token.value)

        # parenthesized subexpression
        if token.type == 'LPAREN':
            self.consume('LPAREN')
            node = self.parse_iff()
            self.consume('RPAREN')
            return node

        raise ValueError(f"Unexpected token at position {self.pos}: {token}")