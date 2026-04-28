import unittest

from core.vm import VM
from repl.runner import run_program
from runtime.builtin import load_builtin


class RuntimeLoopTests(unittest.TestCase):
    def make_vm(self):
        env = {}
        load_builtin(env)
        return VM(env)

    def test_for_loop_descending_with_negative_step(self):
        vm = self.make_vm()
        run_program(
            "sum = 0\nfor i = 5 to 0 step -2 {\n    sum = sum + i\n}\nsum\n",
            vm,
            echo=False,
        )
        self.assertEqual(vm.env["sum"], 9)

    def test_for_loop_zero_step_runs_zero_times(self):
        vm = self.make_vm()
        run_program(
            "count = 0\nfor i = 0 to 5 step 0 {\n    count = count + 1\n}\ncount\n",
            vm,
            echo=False,
        )
        self.assertEqual(vm.env["count"], 0)


if __name__ == "__main__":
    unittest.main()
