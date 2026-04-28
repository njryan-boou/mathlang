import unittest

from core.compiler import Compiler
from core.nodes import Function
from core.parser import parse


class CompilerTests(unittest.TestCase):
    @staticmethod
    def to_op_arg(code):
        return [(instr.op, instr.arg) for instr in code]

    def test_compile_unary_plus_assignment(self):
        code = Compiler().compile(parse("x = +1"))
        self.assertEqual(
            self.to_op_arg(code),
            [
                ("PUSH", 1),
                ("POS", None),
                ("STORE", "x"),
            ],
        )

    def test_compile_negative_exponent(self):
        code = Compiler().compile(parse("2^-3"))
        self.assertEqual(
            self.to_op_arg(code),
            [
                ("PUSH", 2),
                ("PUSH", 3),
                ("NEG", None),
                ("POW", None),
            ],
        )

    def test_compile_function_definition_emits_push_func_and_store(self):
        code = Compiler().compile(parse("f(x) = x + 1"))
        self.assertEqual(code[0].op, "PUSH_FUNC")
        self.assertIsInstance(code[0].arg, Function)
        self.assertEqual(code[0].arg.params, ["x"])
        self.assertEqual(code[1].op, "STORE")
        self.assertEqual(code[1].arg, "f")

    def test_compile_boolean_and_string_literals(self):
        bool_code = Compiler().compile(parse("true"))
        self.assertEqual(self.to_op_arg(bool_code), [("PUSH", True)])

        string_code = Compiler().compile(parse('"hi"'))
        self.assertEqual(self.to_op_arg(string_code), [("PUSH", "hi")])

    def test_compile_for_loop_emits_jumps(self):
        code = Compiler().compile(parse("for i = 0 to 2 { i }"))
        ops = [instr.op for instr in code]
        self.assertEqual(
            ops,
            [
                "PUSH",
                "STORE",
                "PUSH",
                "STORE",
                "PUSH",
                "STORE",
                "LOAD",
                "PUSH",
                "GT",
                "JUMP_IF_FALSE",
                "LOAD",
                "LOAD",
                "LT",
                "JUMP",
                "LOAD",
                "PUSH",
                "LT",
                "JUMP_IF_FALSE",
                "LOAD",
                "LOAD",
                "GT",
                "JUMP",
                "PUSH",
                "JUMP_IF_FALSE",
                "LOAD",
                "POP",
                "LOAD",
                "LOAD",
                "ADD",
                "STORE",
                "JUMP",
            ],
        )

    def test_compile_less_equal_and_greater_equal(self):
        le_code = Compiler().compile(parse("1 <= 2"))
        ge_code = Compiler().compile(parse("3 >= 2"))
        self.assertEqual([instr.op for instr in le_code], ["PUSH", "PUSH", "LE"])
        self.assertEqual([instr.op for instr in ge_code], ["PUSH", "PUSH", "GE"])


if __name__ == "__main__":
    unittest.main()
