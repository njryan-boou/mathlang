from core.nodes import BuiltinFunction
from core.nodes import Function
from utils.errors import VMError, UndefinedNameError, WrongArgumentCount, NotCallableError, LangZeroDivisionError

class VM:
    def __init__(self, env, debug=False):
        self.stack = []
        self.env = env if env is not None else {}
        self.debug = debug
        
    def _disassemble(self, code):
        print("=== BYTECODE ===")
        for i, instr in enumerate(code):
            print(f"{i:04} | {instr}")
        print("================")
        
    def pop(self):
        if not self.stack:
            raise VMError("Stack underflow")
        return self.stack.pop()

    def push(self, value):
        self.stack.append(value)

    def run(self, code):
        self.stack.clear()

        if self.debug:
            self._disassemble(code)
            print("=== EXECUTION ===")
            
        pc = 0
        while pc < len(code):
            instr = code[pc]
            op = instr.op
            arg = instr.arg
            
            if self.debug:
                before = self.stack.copy()
                
            if op == "PUSH":
                self.push(arg)

            elif op == "LOAD":
                if arg not in self.env:
                    raise UndefinedNameError(f"'{arg}' is not defined — did you forget to assign it?")
                self.stack.append(self.env[arg])

            elif op == "ADD":
                b = self.pop()
                a = self.pop()
                self.push(a + b)

            elif op == "SUB":
                b = self.pop()
                a = self.pop()
                self.push(a - b)

            elif op == "MUL":
                b = self.pop()
                a = self.pop()
                self.push(a * b)

            elif op == "DIV":
                b = self.pop()
                a = self.pop()
                if b == 0:
                    raise LangZeroDivisionError("Division by zero")
                self.push(a / b)

            elif op == "MOD":
                b = self.pop()
                a = self.pop()
                self.push(a % b)

            elif op == "POW":
                b = self.pop()
                a = self.pop()
                self.push(a ** b)

            elif op == "NEG":
                a = self.pop()
                self.push(-a)
                
            elif op == "POS":
                a = self.pop()
                self.push(+a)

            elif op == "LT":
                b = self.pop()
                a = self.pop()
                self.push(1 if a < b else 0)

            elif op == "GT":
                b = self.pop()
                a = self.pop()
                self.push(1 if a > b else 0)

            elif op == "LE":
                b = self.pop()
                a = self.pop()
                self.push(1 if a <= b else 0)

            elif op == "GE":
                b = self.pop()
                a = self.pop()
                self.push(1 if a >= b else 0)

            elif op == "EQ":
                b = self.pop()
                a = self.pop()
                self.push(1 if a == b else 0)

            elif op == "NEQ":
                b = self.pop()
                a = self.pop()
                self.push(1 if a != b else 0)

            elif op == "POP":
                self.pop()

            elif op == "JUMP_IF_FALSE":
                cond = self.pop()
                if not cond:
                    pc = arg
                    continue

            elif op == "JUMP":
                pc = arg
                continue
                
            elif op == "STORE":
                self.env[arg] = self.pop()
                
            elif op == "PUSH_FUNC":
                self.push(arg)
                
            elif op == "RETURN":
                if not self.stack:
                    return None
                return self.pop()
                
            elif op == "CALL":
                name, argc = arg

                if name not in self.env:
                    raise UndefinedNameError(f"'{name}' is not defined — did you define it with f(x) = ...?")

                func = self.env[name]

                # pop arguments
                args = [self.pop() for _ in range(argc)]
                args.reverse()

                # Built-in function
                if isinstance(func, BuiltinFunction):
                    result = func.call(args, self.env)
                    self.push(result)
                    pc += 1
                    continue

                # User-defined function
                if isinstance(func, Function):
                    if len(args) != len(func.params):
                        raise WrongArgumentCount(
                            f"'{name}' expects {len(func.params)} argument(s) "
                            f"({', '.join(func.params)}), but got {len(args)}"
                        )
                    new_env = self.env.copy()

                    for param, value in zip(func.params, args):
                        new_env[param] = value

                    new_vm = VM(new_env, debug=self.debug)
                    result = new_vm.run(func.code)

                    self.push(result)
                    pc += 1
                    continue

                raise NotCallableError(f"'{name}' is a variable, not a function")

            else:
                raise VMError(f"Unknown instruction: {op}")
            
            if self.debug:
                print(
                    f"PC={pc:04} | {instr} | "
                    f"STACK: {before} → {self.stack}"
                )

            pc += 1
            
        if not self.stack:
            return None

        result = self.pop()

        if isinstance(result, (Function, BuiltinFunction)):
            raise NotCallableError("Function referenced but not called — did you forget the arguments, e.g. f(x)?")

        return result