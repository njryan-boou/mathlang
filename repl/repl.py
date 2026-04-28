from core.vm import VM
from repl.runner import run_line
from runtime.builtin import load_builtin
from utils.errors import LexerError, ParserError, CompileError, VMError

def start():
    env = {}
    load_builtin(env)
    vm = VM(env, debug=False)

    while True:
        try:
            line = input(">>> ")

            if line.strip() == "exit":
                print("Goodbye!")
                break

            if line.strip() == ":debug":
                vm.debug = not vm.debug
                print(f"Debug {'on' if vm.debug else 'off'}")
                continue

            run_line(line, vm)

        except LexerError as e:
            print(f"[Lexer Error]\n{e}")
        except ParserError as e:
            print(f"[Parse Error]\n{e}")
        except CompileError as e:
            print(f"[Compile Error]\n{e}")
        except VMError as e:
            print(f"[Runtime Error]\n{e}")
        except Exception as e:
            print(f"[Internal Error]\n{e}")