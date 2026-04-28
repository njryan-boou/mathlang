# ManthLang

A small, expression-oriented interpreter written in Python. ManthLang supports arithmetic, variables, functions, control flow, and a built-in math library.

---

## Installation

**Requirements:** Python 3.10+

Clone the repo and install in editable mode:

```bash
git clone <your-repo-url>
cd manthlang
pip install -e .
```

This registers the `manth` command on your PATH.

---

## Usage

### Run a script

```bash
manth myprogram.math
```

### Start the interactive REPL

```bash
manth
```

### Other options

```bash
manth --version    # print version
manth --help       # show help
```

---

## Language Reference

### Arithmetic

```
2 + 3        # 5
10 - 4       # 6
3 * 7        # 21
20 / 4       # 5.0
2 ^ 10       # 1024
17 % 5       # 2
```

Operator precedence follows standard math rules. Use `()` to group.

### Variables

```
x = 10
y = x * 2
```

### Comparisons

```
x == y    # equal
x != y    # not equal
x < y
x <= y
x > y
x >= y
```

Comparisons return `1` (true) or `0` (false).

### Booleans

```
true
false
```

### Strings

```
"hello, world"
print("hello\nworld")    # escape sequences: \n \t \" \\
```

### Print

```
print(42)
print("hello")
print(x, y, z)    # multiple values, space-separated
```

### If / Else

```
if x > 0 {
    print("positive")
}

if x == 0 {
    print("zero")
} else {
    print("nonzero")
}
```

### While

```
i = 0
while i < 5 {
    print(i)
    i = i + 1
}
```

### For

```
for i = 1 to 5 {
    print(i)
}
```

With a custom step:

```
for i = 10 to 0 step -2 {
    print(i)
}
```

The loop runs while `i < end` (positive step) or `i > end` (negative step). A step of `0` runs zero times.

### Functions

Define with `f(x) = expr`:

```
square(x) = x ^ 2
square(4)    # 16
```

Multi-parameter:

```
add(a, b) = a + b
add(3, 7)    # 10
```

Functions can reference variables from the outer scope:

```
base = 100
offset(x) = x + base
offset(42)    # 142
```

### `ans`

`ans` always holds the result of the last expression:

```
100
ans + 1    # 101
ans * 2    # 202
```

---

## Built-in Functions

| Function | Description |
|---|---|
| `sqrt(x)` | Square root |
| `cbrt(x)` | Cube root |
| `abs(x)` | Absolute value |
| `floor(x)` | Round down |
| `ceil(x)` | Round up |
| `round(x)` | Round to nearest |
| `trunc(x)` | Truncate decimal |
| `sign(x)` | -1, 0, or 1 |
| `exp(x)` | e^x |
| `log(x)` | Natural log |
| `log2(x)` | Log base 2 |
| `log10(x)` | Log base 10 |
| `pow(x, y)` | x^y |
| `hypot(x, y)` | sqrt(x²+y²) |
| `sin(x)` | Sine (radians) |
| `cos(x)` | Cosine (radians) |
| `tan(x)` | Tangent (radians) |
| `asin(x)` | Arcsine |
| `acos(x)` | Arccosine |
| `atan(x)` | Arctangent |
| `atan2(y, x)` | Two-argument arctangent |
| `sinh(x)` | Hyperbolic sine |
| `cosh(x)` | Hyperbolic cosine |
| `tanh(x)` | Hyperbolic tangent |
| `degrees(x)` | Radians to degrees |
| `radians(x)` | Degrees to radians |
| `min(a, b)` | Minimum of two values |
| `max(a, b)` | Maximum of two values |
| `clamp(x, lo, hi)` | Clamp x between lo and hi |
| `factorial(n)` | n! |
| `gcd(a, b)` | Greatest common divisor |
| `lcm(a, b)` | Least common multiple |
| `isprime(n)` | 1 if prime, 0 otherwise |
| `print(...)` | Print values to stdout |

## Built-in Constants

| Constant | Value |
|---|---|
| `pi` | 3.14159… |
| `e` | 2.71828… |
| `tau` | 6.28318… |
| `inf` | Infinity |
| `phi` | 1.61803… (golden ratio) |

---

## REPL Tips

- Results are echoed automatically — no need for `print`
- `:debug` toggles bytecode disassembly mode
- `exit` quits

---

## Running Tests

```bash
python -m unittest discover -s tests -p "test_*.py"
```

---

## Version

`0.1.0`
