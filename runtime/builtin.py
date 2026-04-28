import math
from core.nodes import BuiltinFunction


def _to_lang_text(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _lang_print(*args):
    print(" ".join(_to_lang_text(arg) for arg in args))

def load_builtin(env):
    env.update({
        # --- Trig ---
        "sin":       BuiltinFunction(math.sin, 1),
        "cos":       BuiltinFunction(math.cos, 1),
        "tan":       BuiltinFunction(math.tan, 1),
        "asin":      BuiltinFunction(math.asin, 1),
        "acos":      BuiltinFunction(math.acos, 1),
        "atan":      BuiltinFunction(math.atan, 1),
        "atan2":     BuiltinFunction(math.atan2, 2),
        "sinh":      BuiltinFunction(math.sinh, 1),
        "cosh":      BuiltinFunction(math.cosh, 1),
        "tanh":      BuiltinFunction(math.tanh, 1),
        "degrees":   BuiltinFunction(math.degrees, 1),
        "radians":   BuiltinFunction(math.radians, 1),

        # --- Roots / powers / logs ---
        "sqrt":      BuiltinFunction(math.sqrt, 1),
        "cbrt":      BuiltinFunction(lambda x: x ** (1/3) if x >= 0 else -((-x) ** (1/3)), 1),
        "exp":       BuiltinFunction(math.exp, 1),
        "log":       BuiltinFunction(math.log, 1),
        "log2":      BuiltinFunction(math.log2, 1),
        "log10":     BuiltinFunction(math.log10, 1),
        "pow":       BuiltinFunction(math.pow, 2),
        "hypot":     BuiltinFunction(math.hypot, 2),

        # --- Rounding ---
        "abs":       BuiltinFunction(abs, 1),
        "floor":     BuiltinFunction(math.floor, 1),
        "ceil":      BuiltinFunction(math.ceil, 1),
        "round":     BuiltinFunction(round, 1),
        "trunc":     BuiltinFunction(math.trunc, 1),
        "sign":      BuiltinFunction(lambda x: 0 if x == 0 else (1 if x > 0 else -1), 1),

        # --- Min / max / clamp ---
        "min":       BuiltinFunction(min, 2),
        "max":       BuiltinFunction(max, 2),
        "clamp":     BuiltinFunction(lambda x, lo, hi: max(lo, min(hi, x)), 3),

        # --- Number theory ---
        "factorial": BuiltinFunction(math.factorial, 1),
        "gcd":       BuiltinFunction(math.gcd, 2),
        "lcm":       BuiltinFunction(lambda a, b: abs(int(a) * int(b)) // math.gcd(int(a), int(b)) if a and b else 0, 2),
        "isprime":   BuiltinFunction(lambda n: int(n > 1 and all(n % i for i in range(2, int(n**0.5) + 1))), 1),

        # --- Constants ---
        "pi":  math.pi,
        "e":   math.e,
        "tau": math.tau,
        "inf": math.inf,
        "phi": (1 + math.sqrt(5)) / 2,

        # --- State ---
        "ans": 0,
        "print": BuiltinFunction(_lang_print, arity=None, returns_value=False),
    })