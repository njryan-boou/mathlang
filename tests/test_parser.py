import unittest

from core.nodes import (
    Add,
    Assign,
    Boolean,
    ForNode,
    FunctionDef,
    GreaterEqual,
    LessEqual,
    Multiply,
    Negate,
    Number,
    Positive,
    Power,
    String,
    Variable,
)
from core.parser import parse
from utils.errors import ParserError


class ParserTests(unittest.TestCase):
    def test_parse_unary_plus_assignment(self):
        node = parse("x = +1")
        self.assertIsInstance(node, Assign)
        self.assertEqual(node.name, "x")
        self.assertIsInstance(node.value, Positive)
        self.assertIsInstance(node.value.value, Number)
        self.assertEqual(node.value.value.value, 1)

    def test_parse_unary_minus_has_lower_precedence_than_power(self):
        node = parse("-2^2")
        self.assertIsInstance(node, Negate)
        self.assertIsInstance(node.value, Power)

    def test_parse_negative_exponent(self):
        node = parse("2^-3")
        self.assertIsInstance(node, Power)
        self.assertIsInstance(node.base, Number)
        self.assertEqual(node.base.value, 2)
        self.assertIsInstance(node.exponent, Negate)

    def test_parse_implicit_multiplication(self):
        node = parse("2x")
        self.assertIsInstance(node, Multiply)
        self.assertIsInstance(node.left, Number)
        self.assertEqual(node.left.value, 2)
        self.assertIsInstance(node.right, Variable)
        self.assertEqual(node.right.name, "x")

    def test_parse_function_definition(self):
        node = parse("f(x) = x + 1")
        self.assertIsInstance(node, FunctionDef)
        self.assertEqual(node.name, "f")
        self.assertEqual(node.params, ["x"])
        self.assertIsInstance(node.body, Add)

    def test_parse_raises_on_incomplete_expression(self):
        with self.assertRaises(ParserError):
            parse("1+")

    def test_parse_boolean_and_string_literals(self):
        bool_node = parse("true")
        self.assertIsInstance(bool_node, Boolean)
        self.assertTrue(bool_node.value)

        string_node = parse('"hello"')
        self.assertIsInstance(string_node, String)
        self.assertEqual(string_node.value, "hello")

    def test_parse_for_loop(self):
        node = parse("for i = 0 to 3 { i }")
        self.assertIsInstance(node, ForNode)
        self.assertEqual(node.name, "i")
        self.assertIsInstance(node.start, Number)
        self.assertEqual(node.start.value, 0)
        self.assertIsInstance(node.end, Number)
        self.assertEqual(node.end.value, 3)
        self.assertIsInstance(node.step, Number)
        self.assertEqual(node.step.value, 1)
        self.assertEqual(len(node.body), 1)

    def test_parse_for_loop_with_step(self):
        node = parse("for i = 10 to 0 step -2 { i }")
        self.assertIsInstance(node, ForNode)
        self.assertEqual(node.name, "i")
        self.assertIsInstance(node.step, Negate)

    def test_parse_less_equal_and_greater_equal(self):
        le = parse("1 <= 2")
        ge = parse("3 >= 2")
        self.assertIsInstance(le, LessEqual)
        self.assertIsInstance(ge, GreaterEqual)


if __name__ == "__main__":
    unittest.main()
