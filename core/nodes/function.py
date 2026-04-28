from .base import Node
from utils.errors import WrongArgumentCount, NotCallableError, UndefinedNameError, VMError

class BuiltinFunction:
    def __init__(self, func, arity=None, returns_value=True):
        self.func = func
        self.arity = arity
        self.returns_value = returns_value

    def call(self, args, env):
        if self.arity is not None and len(args) != self.arity:
            raise WrongArgumentCount(
                f"Expected {self.arity} arguments, got {len(args)}"
            )

        result = self.func(*args)

        if self.returns_value:
            return result
        return None
    

class Function:
    """
    Runtime representation of a user-defined function.

    Stores the parameter names and compiled bytecode. Execution is
    handled entirely by the VM's CALL opcode.
    """

    def __init__(self, params, code) -> None:
        self.params = params
        self.code = code

    def __repr__(self):
        return f"<Function params={self.params}>"


class FunctionDef(Node):
    """
    AST node for defining a named function (e.g. f(x) = x^2).

    When evaluated, it wraps the params and body into a Function object
    and stores it in env under the function's name. Returns None.
    """

    def __init__(self, name, params, body) -> None:
        self.name = name
        self.params = params
        self.body = body
        
    def evaluate(self, env) -> None:
        raise VMError("FunctionDef should be compiled, not evaluated directly")

    def __repr__(self) -> str:
        return f"{self.name}({', '.join(self.params)}) = {self.body}"


class FunctionCall(Node):
    """
    AST node for calling a function with arguments.

    Looks up the function name in env, evaluates each argument,
    and delegates to Function.call().
    """
    def __init__(self, name, args) -> None:
        self.name = name
        self.args = args

    def evaluate(self, env):
        if self.name not in env:
            raise UndefinedNameError(f"Undefined function: {self.name}")

        func = env[self.name]

        values = [arg.evaluate(env) for arg in self.args]

        # User-defined function
        if isinstance(func, Function):
            return func.call(values, env)

        # Built-in function
        if isinstance(func, BuiltinFunction):
            return func.call(values, env)

        # Anything else is invalid
        raise NotCallableError(f"{self.name} is not callable")

    def __repr__(self) -> str:
        return f"{self.name}({', '.join(map(str, self.args))})"