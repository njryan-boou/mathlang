import io
import unittest
from contextlib import redirect_stdout

from core.vm import VM
from repl.runner import run_line, run_program
from runtime.builtin import load_builtin


class PrintingTests(unittest.TestCase):
    def make_vm(self):
        env = {}
        load_builtin(env)
        return VM(env)

    def test_run_program_does_not_echo_expressions(self):
        vm = self.make_vm()
        out = io.StringIO()

        with redirect_stdout(out):
            run_program("1 + 1\nprint(3)\n", vm)

        self.assertEqual(out.getvalue(), "3\n")

    def test_run_line_echoes_expression_value(self):
        vm = self.make_vm()
        out = io.StringIO()

        with redirect_stdout(out):
            run_line("2 + 2", vm)

        self.assertEqual(out.getvalue(), "4\n")

    def test_boolean_printing_uses_language_style(self):
        vm = self.make_vm()
        out = io.StringIO()

        with redirect_stdout(out):
            run_line("true", vm)
            run_line("print(true)", vm)

        self.assertEqual(out.getvalue(), "true\ntrue\n")

    def test_string_echo_is_quoted_but_print_is_raw(self):
        vm = self.make_vm()
        out = io.StringIO()

        with redirect_stdout(out):
            run_line('"hello"', vm)
            run_line('print("hello")', vm)

        self.assertEqual(out.getvalue(), '"hello"\nhello\n')


if __name__ == "__main__":
    unittest.main()
