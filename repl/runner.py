import json

from core.parser import parse, parse_program
from core.compiler import Compiler
from core.vm import VM
from utils.errors import LangError


def _format_output(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        return json.dumps(value)
    return value

def run_line(line, vm, echo=True):
    try:
        node = parse(line)

        compiler = Compiler()
        code = compiler.compile(node)

        result = vm.run(code)

        if result is not None and echo:
            vm.env["ans"] = result
            print(_format_output(result))

        if result is not None:
            vm.env["ans"] = result

        return result

    except LangError as e:
        raise type(e)(f"  {line}\n  {e}") from None


def run_program(text, vm, echo=False):
    try:
        nodes = parse_program(text)
    except LangError as e:
        raise type(e)(f"  {e}") from None

    for node in nodes:
        compiler = Compiler()
        code = compiler.compile(node)
        result = vm.run(code)

        if result is not None and echo:
            vm.env["ans"] = result
            print(_format_output(result))

        if result is not None:
            vm.env["ans"] = result