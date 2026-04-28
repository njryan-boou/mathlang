from core.nodes import *
from utils.errors import CompileError

class Instr:
    def __init__(self, op, arg=None):
        self.op = op
        self.arg = arg

    def __repr__(self) -> str:
        return f"{self.op} {self.arg}" if self.arg is not None else self.op
    



class Compiler:
    def __init__(self) -> None:
        self.code = []
        self.temp_counter = 0

    def emit(self, op, arg=None) -> None:
        self.code.append(Instr(op, arg))

    def new_temp(self, prefix="__tmp"):
        name = f"{prefix}_{self.temp_counter}"
        self.temp_counter += 1
        return name

    def emit_jump(self, op):
        """Emit a jump with a placeholder target; return index for patching."""
        idx = len(self.code)
        self.emit(op, None)
        return idx

    def patch_jump(self, idx):
        """Patch a previously emitted jump to target the current end of code."""
        self.code[idx].arg = len(self.code)

    def compile_block(self, statements):
        """Compile a list of statements, discarding expression results with POP."""
        for node in statements:
            self.compile(node)
            if not isinstance(node, (Assign, FunctionDef, IfNode, WhileNode, ForNode)):
                self.emit("POP")

    def compile(self, node):
        if isinstance(node, Number):
            self.emit("PUSH", node.value)

        elif isinstance(node, Boolean):
            self.emit("PUSH", node.value)

        elif isinstance(node, String):
            self.emit("PUSH", node.value)

        elif isinstance(node, Variable):
            self.emit("LOAD", node.name)

        elif isinstance(node, Add):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("ADD")

        elif isinstance(node, Subtract):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("SUB")

        elif isinstance(node, Multiply):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("MUL")

        elif isinstance(node, Divide):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("DIV")

        elif isinstance(node, Modulo):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("MOD")

        elif isinstance(node, Power):
            self.compile(node.base)
            self.compile(node.exponent)
            self.emit("POW")

        elif isinstance(node, Negate):
            self.compile(node.value)
            self.emit("NEG")
            
        elif isinstance(node, Positive):
            self.compile(node.value)
            self.emit("POS")

        elif isinstance(node, Less):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("LT")

        elif isinstance(node, Greater):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("GT")

        elif isinstance(node, LessEqual):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("LE")

        elif isinstance(node, GreaterEqual):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("GE")

        elif isinstance(node, Equal):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("EQ")

        elif isinstance(node, NotEqual):
            self.compile(node.left)
            self.compile(node.right)
            self.emit("NEQ")
            
        elif isinstance(node, Assign):
            self.compile(node.value)
            self.emit("STORE", node.name)
            
        elif isinstance(node, FunctionDef):
            sub_compiler = Compiler()
            sub_code = sub_compiler.compile(node.body)
            sub_compiler.emit("RETURN")

            func = Function(node.params, sub_code)

            self.emit("PUSH_FUNC", func)
            self.emit("STORE", node.name)
            
        elif isinstance(node, FunctionCall):
            for arg in node.args:
                self.compile(arg)

            self.emit("CALL", (node.name, len(node.args)))

        elif isinstance(node, IfNode):
            self.compile(node.cond)
            jump_if_false = self.emit_jump("JUMP_IF_FALSE")

            self.compile_block(node.body)

            if node.else_body:
                jump_end = self.emit_jump("JUMP")
                self.patch_jump(jump_if_false)
                self.compile_block(node.else_body)
                self.patch_jump(jump_end)
            else:
                self.patch_jump(jump_if_false)

        elif isinstance(node, WhileNode):
            loop_start = len(self.code)
            self.compile(node.cond)
            jump_if_false = self.emit_jump("JUMP_IF_FALSE")
            self.compile_block(node.body)
            self.emit("JUMP", loop_start)
            self.patch_jump(jump_if_false)

        elif isinstance(node, ForNode):
            end_name = self.new_temp("__for_end")
            step_name = self.new_temp("__for_step")

            self.compile(node.start)
            self.emit("STORE", node.name)

            self.compile(node.end)
            self.emit("STORE", end_name)

            self.compile(node.step)
            self.emit("STORE", step_name)

            loop_start = len(self.code)

            self.emit("LOAD", step_name)
            self.emit("PUSH", 0)
            self.emit("GT")
            jump_if_not_positive = self.emit_jump("JUMP_IF_FALSE")

            self.emit("LOAD", node.name)
            self.emit("LOAD", end_name)
            self.emit("LT")
            jump_to_condition_ready = self.emit_jump("JUMP")

            self.patch_jump(jump_if_not_positive)

            self.emit("LOAD", step_name)
            self.emit("PUSH", 0)
            self.emit("LT")
            jump_if_not_negative = self.emit_jump("JUMP_IF_FALSE")

            self.emit("LOAD", node.name)
            self.emit("LOAD", end_name)
            self.emit("GT")
            jump_to_condition_ready_negative = self.emit_jump("JUMP")

            self.patch_jump(jump_if_not_negative)
            self.emit("PUSH", False)

            self.patch_jump(jump_to_condition_ready)
            self.patch_jump(jump_to_condition_ready_negative)

            jump_if_false = self.emit_jump("JUMP_IF_FALSE")

            self.compile_block(node.body)

            self.emit("LOAD", node.name)
            self.emit("LOAD", step_name)
            self.emit("ADD")
            self.emit("STORE", node.name)
            self.emit("JUMP", loop_start)

            self.patch_jump(jump_if_false)

        else:
            raise CompileError(f"Cannot compile node: {node}")

        return self.code