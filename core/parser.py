from core.nodes import *

from core.lexer import tokenize
from utils.errors import ParserError


class Parser:

    def __init__(self, tokens) -> None:
        self.tokens = tokens
        self.pos = 0

    # -------------------------
    # Core helpers
    # -------------------------

    def peek(self, offset=0):
        index = self.pos + offset
        return self.tokens[index] if index < len(self.tokens) else None

    def consume(self, expected=None):
        token = self.peek()

        if token is None:
            raise ParserError("Unexpected end of input")

        if expected and token[0] != expected:
            raise ParserError(f"Expected {expected}, got {token}")

        self.pos += 1
        return token

    def check(self, *types):
        tok = self.peek()
        return tok is not None and tok[0] in types

    def consume_if(self, *types):
        if self.check(*types):
            return self.consume()
        return None

    # -------------------------
    # Entry
    # -------------------------

    def parse(self):
        node = self.parse_statement()

        if self.peek() is not None:
            raise ParserError(f"Unexpected token: {self.peek()}")

        return node

    def parse_all(self):
        """Parse a sequence of newline-separated statements."""
        statements = []

        while self.consume_if("NEWLINE"):
            pass

        while self.peek() is not None:
            statements.append(self.parse_statement())

            if self.peek() is not None:
                if not self.consume_if("NEWLINE"):
                    raise ParserError(f"Expected newline between statements, got {self.peek()}")
                while self.consume_if("NEWLINE"):
                    pass

        return statements

    # -------------------------
    # Statements
    # -------------------------

    def parse_statement(self):
        """Handles function definitions and variable assignments, which have lower precedence than expressions."""

        # ---- If ----
        if self.check("IF"):
            return self.parse_if()

        # ---- While ----
        if self.check("WHILE"):
            return self.parse_while()

        # ---- For ----
        if self.check("FOR"):
            return self.parse_for()

        # ---- Function definition ----
        if self.check("VAR") and self.peek(1) and self.peek(1)[0] == "LPAREN":
            save = self.pos

            name = self.consume("VAR")[1]
            self.consume("LPAREN")

            params = []

            if self.check("VAR"):
                params.append(self.consume("VAR")[1])

                while self.consume_if("COMMA"):
                    params.append(self.consume("VAR")[1])

            if not self.check("RPAREN"):
                self.pos = save
                return self.parse_expression()

            self.consume("RPAREN")

            if self.consume_if("EQUAL"):
                body = self.parse_comparison()
                return FunctionDef(name, params, body)

            self.pos = save

        # ---- Assignment ----
        if self.check("VAR") and self.peek(1) and self.peek(1)[0] == "EQUAL":
            name = self.consume("VAR")[1]
            self.consume("EQUAL")
            value = self.parse_comparison()
            return Assign(name, value)

        return self.parse_comparison()

    def parse_block(self):
        """Parse { statement* } returning a list of AST nodes."""
        self.consume("LBRACE")

        while self.consume_if("NEWLINE"):
            pass

        statements = []

        while not self.check("RBRACE"):
            if self.peek() is None:
                raise ParserError("Expected '}' but reached end of input")
            statements.append(self.parse_statement())
            if not self.check("RBRACE"):
                if not self.consume_if("NEWLINE"):
                    raise ParserError(f"Expected newline or '}}' inside block, got {self.peek()}")
                while self.consume_if("NEWLINE"):
                    pass

        self.consume("RBRACE")
        return statements

    def parse_if(self):
        self.consume("IF")
        cond = self.parse_comparison()
        body = self.parse_block()

        # Save position in case there's no else — restore the NEWLINEs for parse_all
        save = self.pos
        while self.consume_if("NEWLINE"):
            pass

        if self.check("ELSE"):
            self.consume("ELSE")
            else_body = self.parse_block()
        else:
            self.pos = save
            else_body = None

        return IfNode(cond, body, else_body)

    def parse_while(self):
        self.consume("WHILE")
        cond = self.parse_comparison()
        body = self.parse_block()
        return WhileNode(cond, body)

    def parse_for(self):
        self.consume("FOR")
        name = self.consume("VAR")[1]
        self.consume("EQUAL")
        start = self.parse_comparison()
        self.consume("TO")
        end = self.parse_comparison()
        step = Number(1)
        if self.consume_if("STEP"):
            step = self.parse_comparison()
        body = self.parse_block()
        return ForNode(name, start, end, body, step)

    # -------------------------
    # Expression levels
    # -------------------------

    def parse_comparison(self):
        """Handles <, <=, >, >=, ==, != — lower precedence than arithmetic."""
        node = self.parse_expression()

        if self.check("LT", "LE", "GT", "GE", "EQEQ", "NEQ"):
            tok = self.consume()
            right = self.parse_expression()
            if tok[0] == "LT":
                return Less(node, right)
            elif tok[0] == "LE":
                return LessEqual(node, right)
            elif tok[0] == "GT":
                return Greater(node, right)
            elif tok[0] == "GE":
                return GreaterEqual(node, right)
            elif tok[0] == "EQEQ":
                return Equal(node, right)
            else:
                return NotEqual(node, right)

        return node

    def parse_expression(self):
        """Handles addition and subtraction, which have lower precedence than multiplication and division."""
        node = self.parse_term()

        while self.check("PLUS", "MINUS"):
            tok = self.consume()
            right = self.parse_term()

            if tok[0] == "PLUS":
                node = Add(node, right)
            else:
                node = Subtract(node, right)
                
                

        return node

    def parse_term(self):
        """Handles multiplication, division, and implicit multiplication (e.g. 2x), which have lower precedence than exponentiation."""
        node = self.parse_unary()

        while True:
            if self.consume_if("MUL"):
                node = Multiply(node, self.parse_unary())

            elif self.consume_if("DIV"):
                node = Divide(node, self.parse_unary())

            elif self.consume_if("MOD"):
                node = Modulo(node, self.parse_unary())

            elif self.is_factor_start(self.peek()):
                node = Multiply(node, self.parse_unary())

            else:
                break

        return node

    def parse_unary(self):
        if self.check("PLUS"):
            self.consume("PLUS")
            return Positive(self.parse_unary())

        if self.check("MINUS"):
            self.consume("MINUS")
            return Negate(self.parse_unary())

        return self.parse_power()

    def parse_power(self):
        """Handles exponentiation, which is right-associative and has higher precedence than unary minus."""
        node = self.parse_base()

        if self.check("POW"):
            self.consume("POW")
            node = Power(node, self.parse_unary())  # right-associative

        return node

    def parse_base(self):
        tok = self.peek()

        if tok is None:
            raise ParserError("Unexpected end of input")

        if tok[0] == "NUM":
            return Number(self.consume("NUM")[1])

        if tok[0] == "BOOL":
            return Boolean(self.consume("BOOL")[1])

        if tok[0] == "STR":
            return String(self.consume("STR")[1])

        if tok[0] == "VAR":
            name = self.consume("VAR")[1]

            if self.consume_if("LPAREN"):
                args = []

                if not self.check("RPAREN"):
                    args.append(self.parse_comparison())

                    while self.consume_if("COMMA"):
                        args.append(self.parse_comparison())

                self.consume("RPAREN")
                return FunctionCall(name, args)

            return Variable(name)

        if tok[0] == "LPAREN":
            self.consume("LPAREN")
            node = self.parse_comparison()
            self.consume("RPAREN")
            return node

        raise ParserError(f"Unexpected token: {tok}")

    # -------------------------
    # Helpers
    # -------------------------

    def is_factor_start(self, tok):
        return tok and tok[0] in ("NUM", "VAR", "LPAREN")


# -------------------------
# Convenience
# -------------------------

def parse(text):
    tokens = tokenize(text)
    return Parser(tokens).parse()


def parse_program(text):
    tokens = tokenize(text)
    return Parser(tokens).parse_all()