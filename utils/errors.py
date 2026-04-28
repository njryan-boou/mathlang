class LangError(Exception):
    pass


# ---- Frontend ----

class LexerError(LangError):
    pass

class ParserError(LangError):
    pass

class CompileError(LangError):
    pass


# ---- Runtime ----

class VMError(LangError):
    pass

class UndefinedNameError(VMError):
    pass

class WrongArgumentCount(VMError):
    pass

class NotCallableError(VMError):
    pass

class LangZeroDivisionError(VMError):
    pass