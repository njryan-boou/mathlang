import sys
import argparse

from repl.repl import start
from repl.runner import run_program
from core.vm import VM
from runtime.builtin import load_builtin
from utils.errors import LexerError, ParserError, CompileError, VMError

VERSION = "0.1.0"


def build_parser():
    parser = argparse.ArgumentParser(
        prog="manth",
        description="ManthLang interpreter",
    )
    parser.add_argument("file", nargs="?", help="Run a .math program file")
    parser.add_argument("--version", action="version", version=f"manth {VERSION}")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.file:
        path = args.file
        try:
            with open(path) as f:
                text = f.read()
        except OSError as e:
            print(f"[Error] Cannot open file: {e}")
            return 1

        env = {}
        load_builtin(env)
        vm = VM(env)

        try:
            run_program(text, vm, echo=False)
        except LexerError as e:
            print(f"[Lexer Error]\n{e}")
            return 1
        except ParserError as e:
            print(f"[Parse Error]\n{e}")
            return 1
        except CompileError as e:
            print(f"[Compile Error]\n{e}")
            return 1
        except VMError as e:
            print(f"[Runtime Error]\n{e}")
            return 1
        except Exception as e:
            print(f"[Internal Error]\n{e}")
            return 1

        return 0

    else:
        start()
        return 0
    
if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))