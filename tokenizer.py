from dataclasses import dataclass


@dataclass
class Token:
    """
    Represents one token produced by the tokenizer.

    Fields:
        type  — token category used by the parser
        value — original or normalized token value
    """
    type: str
    value: object


# operator keywords supported by the language
# longer keywords must appear before shorter conflicting ones
OPERATORS = [
    ('IMPLIES', 'IMPLIES'),
    ('NAND', 'NAND'),
    ('XOR', 'XOR'),
    ('NOR', 'NOR'),
    ('NOT', 'NOT'),
    ('AND', 'AND'),
    ('IFF', 'IFF'),
    ('OR', 'OR'),
]


def is_boundary(text, pos):
    """
    Checks whether a keyword ends at a valid token boundary.

    A valid boundary is:
        - the end of the string
        - or a non-alphabetic character

    This prevents incorrect matches such as:
        NOTA  -> NOT + A
    """
    return pos >= len(text) or not text[pos].isalpha()


def tokenize(expression):
    """
    Converts a logical expression string into a list of Token objects.

    Supported elements:
        - variables: single letters such as A, B, C
        - constants: TRUE, FALSE
        - operators: NOT, AND, OR, XOR, NAND, NOR, IMPLIES, IFF
        - parentheses: (, )

    Example:
        "A AND (B OR TRUE)"

    becomes:
        [
            Token('VAR', 'A'),
            Token('AND', 'AND'),
            Token('LPAREN', '('),
            Token('VAR', 'B'),
            Token('OR', 'OR'),
            Token('CONST', True),
            Token('RPAREN', ')'),
            Token('EOF', '')
        ]
    """

    tokens = []
    i = 0

    # normalize the input so keywords become case-insensitive
    text = expression.upper().strip()

    while i < len(text):
        # ignore whitespace
        if text[i].isspace():
            i += 1
            continue

        # left parenthesis
        if text[i] == '(':
            tokens.append(Token('LPAREN', '('))
            i += 1
            continue

        # right parenthesis
        if text[i] == ')':
            tokens.append(Token('RPAREN', ')'))
            i += 1
            continue

        # logical constants must be recognized before variables
        # otherwise TRUE would be tokenized as T, R, U, E
        if text[i:i+4] == 'TRUE' and is_boundary(text, i + 4):
            tokens.append(Token('CONST', True))
            i += 4
            continue

        if text[i:i+5] == 'FALSE' and is_boundary(text, i + 5):
            tokens.append(Token('CONST', False))
            i += 5
            continue

        # try all operator keywords
        matched = False

        for token_type, keyword in OPERATORS:
            if text[i:i+len(keyword)] == keyword and is_boundary(text, i + len(keyword)):
                tokens.append(Token(token_type, keyword))
                i += len(keyword)
                matched = True
                break

        if matched:
            continue

        # variables are single alphabetic letters
        if text[i].isalpha():
            tokens.append(Token('VAR', text[i]))
            i += 1
            continue

        # any remaining character is invalid in the language
        raise ValueError(f"Unknown character: '{text[i]}' at position {i}")

    # explicit end marker for the parser
    tokens.append(Token('EOF', ''))
    return tokens