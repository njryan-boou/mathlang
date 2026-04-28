from .base import Node

class Add(Node):
    """AST node for addition."""

    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return self.left.evaluate(env) + self.right.evaluate(env)

    def __repr__(self) -> str:
        return f"({self.left} + {self.right})"
    

class Subtract(Node):
    """AST node for subtraction."""

    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return self.left.evaluate(env) - self.right.evaluate(env)

    def __repr__(self) -> str:
        return f"({self.left} - {self.right})"


class Multiply(Node):
    """AST node for multiplication."""

    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return self.left.evaluate(env) * self.right.evaluate(env)

    def __repr__(self) -> str:
        return f"({self.left} * {self.right})"
    

class Divide(Node):
    """AST node for division."""

    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return self.left.evaluate(env) / self.right.evaluate(env)

    def __repr__(self) -> str:
        return f"({self.left} / {self.right})"
    
    
class Negate(Node):
    """AST node for unary negation."""
    def __init__(self, value) -> None:
        self.value = value

    def evaluate(self, env):
        return -self.value.evaluate(env)

    def __repr__(self) -> str:
        return f"(-{self.value})"


class Modulo(Node):
    """AST node for modulo (remainder)."""

    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return self.left.evaluate(env) % self.right.evaluate(env)

    def __repr__(self) -> str:
        return f"({self.left} % {self.right})"


class Power(Node):
    """AST node for exponentiation."""

    def __init__(self, base, exponent) -> None:
        self.base = base
        self.exponent = exponent

    def evaluate(self, env):
        return self.base.evaluate(env) ** self.exponent.evaluate(env)

    def __repr__(self) -> str:
        return f"({self.base} ^ {self.exponent})"
    
class Positive(Node):
    """AST node for unary plus."""
    def __init__(self, value) -> None:
        self.value = value

    def evaluate(self, env):
        return +self.value.evaluate(env)

    def __repr__(self) -> str:
        return f"(+{self.value})"


class Less(Node):
    """AST node for < comparison. Returns 1 or 0."""
    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return int(self.left.evaluate(env) < self.right.evaluate(env))

    def __repr__(self) -> str:
        return f"({self.left} < {self.right})"


class Greater(Node):
    """AST node for > comparison. Returns 1 or 0."""
    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return int(self.left.evaluate(env) > self.right.evaluate(env))

    def __repr__(self) -> str:
        return f"({self.left} > {self.right})"


class Equal(Node):
    """AST node for == comparison. Returns 1 or 0."""
    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return int(self.left.evaluate(env) == self.right.evaluate(env))

    def __repr__(self) -> str:
        return f"({self.left} == {self.right})"


class NotEqual(Node):
    """AST node for != comparison. Returns 1 or 0."""
    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return int(self.left.evaluate(env) != self.right.evaluate(env))

    def __repr__(self) -> str:
        return f"({self.left} != {self.right})"


class LessEqual(Node):
    """AST node for <= comparison. Returns 1 or 0."""
    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return int(self.left.evaluate(env) <= self.right.evaluate(env))

    def __repr__(self) -> str:
        return f"({self.left} <= {self.right})"


class GreaterEqual(Node):
    """AST node for >= comparison. Returns 1 or 0."""
    def __init__(self, left, right) -> None:
        self.left = left
        self.right = right

    def evaluate(self, env):
        return int(self.left.evaluate(env) >= self.right.evaluate(env))

    def __repr__(self) -> str:
        return f"({self.left} >= {self.right})"