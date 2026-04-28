from .base import Node
from utils.errors import UndefinedNameError

class Variable(Node):
    """AST node that looks up a name in the environment dict."""

    def __init__(self, name) -> None:
        self.name = name

    def evaluate(self, env):
        if self.name not in env:
            raise UndefinedNameError(f"'{self.name}' is not defined")
        return env[self.name]

    def __repr__(self):
        return self.name


class Assign(Node):
    """AST node for variable assignment (e.g. x = 5). Stores the result in env."""

    def __init__(self, name, value) -> None:
        self.name = name
        self.value = value

    def evaluate(self, env):
        result = self.value.evaluate(env)
        env[self.name] = result
        return result

    def __repr__(self) -> str:
        return f"{self.name} = {self.value}"