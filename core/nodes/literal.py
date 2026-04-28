from .base import Node

class Number(Node):
    """AST node representing a numeric literal."""

    def __init__(self, value) -> None:
        self.value = value

    def evaluate(self, env):
        return self.value

    def __repr__(self) -> str:
        return str(self.value)


class Boolean(Node):
    """AST node representing a boolean literal."""

    def __init__(self, value) -> None:
        self.value = bool(value)

    def evaluate(self, env):
        return self.value

    def __repr__(self) -> str:
        return "true" if self.value else "false"


class String(Node):
    """AST node representing a string literal."""

    def __init__(self, value) -> None:
        self.value = value

    def evaluate(self, env):
        return self.value

    def __repr__(self) -> str:
        return f'"{self.value}"'