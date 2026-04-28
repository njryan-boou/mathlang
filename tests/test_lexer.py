import unittest

from core.lexer import tokenize
from utils.errors import LexerError


class LexerTests(unittest.TestCase):
    def test_tokenize_basic_expression(self):
        tokens = tokenize("x = +12.5")
        self.assertEqual(
            tokens,
            [
                ("VAR", "x"),
                ("EQUAL", "="),
                ("PLUS", "+"),
                ("NUM", 12.5),
            ],
        )

    def test_tokenize_raises_on_unknown_character(self):
        with self.assertRaises(LexerError):
            tokenize("2 @ 3")

    def test_all_operators(self):
        tokens = tokenize("+ - * / % ^ ( ) , =")
        types = [t[0] for t in tokens]
        self.assertEqual(
            types,
            ["PLUS", "MINUS", "MUL", "DIV", "MOD", "POW", "LPAREN", "RPAREN", "COMMA", "EQUAL"],
        )

    def test_integer_stays_int(self):
        tokens = tokenize("42")
        self.assertEqual(tokens, [("NUM", 42)])
        self.assertIsInstance(tokens[0][1], int)

    def test_float_stays_float(self):
        tokens = tokenize("3.14")
        self.assertEqual(tokens, [("NUM", 3.14)])
        self.assertIsInstance(tokens[0][1], float)

    def test_multichar_identifier(self):
        tokens = tokenize("foo123")
        self.assertEqual(tokens, [("VAR", "foo123")])

    def test_whitespace_is_skipped(self):
        self.assertEqual(tokenize("1 + 2"), tokenize("1+2"))

    def test_string_and_boolean_tokens(self):
        tokens = tokenize('"hi" true false')
        self.assertEqual(tokens, [("STR", "hi"), ("BOOL", True), ("BOOL", False)])

    def test_for_tokens(self):
        tokens = tokenize("for i = 0 to 3 { i }")
        types = [t[0] for t in tokens]
        self.assertEqual(
            types,
            ["FOR", "VAR", "EQUAL", "NUM", "TO", "NUM", "LBRACE", "VAR", "RBRACE"],
        )

    def test_comparison_extension_tokens(self):
        tokens = tokenize("1 <= 2 3 >= 4")
        types = [t[0] for t in tokens]
        self.assertEqual(types, ["NUM", "LE", "NUM", "NUM", "GE", "NUM"])

    def test_for_step_tokens(self):
        tokens = tokenize("for i = 10 to 0 step -2 { i }")
        types = [t[0] for t in tokens]
        self.assertEqual(
            types,
            ["FOR", "VAR", "EQUAL", "NUM", "TO", "NUM", "STEP", "MINUS", "NUM", "LBRACE", "VAR", "RBRACE"],
        )


if __name__ == "__main__":
    unittest.main()
