
from utils.errors import LexerError


def tokenize(text):
    """
    Convert a math expression string into a list of (type, value) tokens.

    Numbers become ('NUM', float), identifiers become ('VAR', str),
    and operators/punctuation become tokens like ('PLUS', '+'), ('LPAREN', '('), etc.
    Raises ValueError on any unrecognized character.
    
    Example:
    x = 2
    tokenize("x = 2") -> [('VAR', 'x'), ('EQUAL', '='), ('NUM', 2.0)]
    
    tokenize("f(x) = x^2") -> [('VAR', 'f'), ('LPAREN', '('), ('VAR', 'x'), ('RPAREN', ')'), 
                ('EQUAL', '='), ('VAR', 'x'), ('POW', '^'), ('NUM', 2.0)]
    """
    tokens = []
    i = 0

    while i < len(text):
        c = text[i]

        if c == "#":
            while i < len(text) and text[i] != "\n":
                i += 1
            continue

        if c == "\n":
            tokens.append(("NEWLINE", "\n"))
            i += 1
            continue

        if c.isspace():
            i += 1
            continue

        if c == '"':
            i += 1
            chars = []

            while i < len(text) and text[i] != '"':
                if text[i] == "\\":
                    i += 1
                    if i >= len(text):
                        raise LexerError("Unterminated string literal")

                    esc = text[i]
                    if esc == "n":
                        chars.append("\n")
                    elif esc == "t":
                        chars.append("\t")
                    elif esc == '"':
                        chars.append('"')
                    elif esc == "\\":
                        chars.append("\\")
                    else:
                        chars.append(esc)
                else:
                    chars.append(text[i])
                i += 1

            if i >= len(text) or text[i] != '"':
                raise LexerError("Unterminated string literal")

            tokens.append(("STR", "".join(chars)))
            i += 1
            continue

        if c.isdigit() or c == ".":
            num = c
            i += 1

            while i < len(text) and (text[i].isdigit() or text[i] == "."):
                num += text[i]
                i += 1
            num = float(num)
            if num.is_integer():
                tokens.append(("NUM", int(num)))
            else:
                tokens.append(("NUM", float(num)))
            continue

        if c.isalpha():
            name = c
            i += 1

            while i < len(text) and text[i].isalnum():
                name += text[i]
                i += 1

            if name == "true":
                tokens.append(("BOOL", True))
                continue

            if name == "false":
                tokens.append(("BOOL", False))
                continue

            keywords = {
                "if": "IF",
                "else": "ELSE",
                "while": "WHILE",
                "for": "FOR",
                "to": "TO",
                "step": "STEP",
            }
            if name in keywords:
                tokens.append((keywords[name], name))
            else:
                tokens.append(("VAR", name))
            continue

        if c == "+":
            tokens.append(("PLUS", c))
        elif c == "*":
            tokens.append(("MUL", c))
        elif c == "^":
            tokens.append(("POW", c))
        elif c == "=":
            if i + 1 < len(text) and text[i + 1] == "=":
                tokens.append(("EQEQ", "=="))
                i += 1
            else:
                tokens.append(("EQUAL", c))
        elif c == "!":
            if i + 1 < len(text) and text[i + 1] == "=":
                tokens.append(("NEQ", "!="))
                i += 1
            else:
                raise LexerError(f"Unknown character '!' at position {i} — did you mean '!='?")
        elif c == "<":
            if i + 1 < len(text) and text[i + 1] == "=":
                tokens.append(("LE", "<="))
                i += 1
            else:
                tokens.append(("LT", c))
        elif c == ">":
            if i + 1 < len(text) and text[i + 1] == "=":
                tokens.append(("GE", ">="))
                i += 1
            else:
                tokens.append(("GT", c))
        elif c == "(":
            tokens.append(("LPAREN", c))
        elif c == ")":
            tokens.append(("RPAREN", c))
        elif c == ",":
            tokens.append(("COMMA", c))
        elif c == "-":
            tokens.append(("MINUS", c))
        elif c == "/":
            tokens.append(("DIV", c))
        elif c == "%":
            tokens.append(("MOD", c))
        elif c == "{":
            tokens.append(("LBRACE", c))
        elif c == "}":
            tokens.append(("RBRACE", c))
        else:
            snippet = text[max(0, i-5):i+6]
            pointer = " " * min(i, 5) + "^"
            raise LexerError(
                f"Unknown character '{c}' at position {i}\n"
                f"  {snippet}\n"
                f"  {pointer}"
            )

        i += 1

    return tokens