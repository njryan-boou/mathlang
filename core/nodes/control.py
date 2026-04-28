from .base import Node


class IfNode(Node):
    """AST node for if/else blocks."""
    def __init__(self, cond, body, else_body=None) -> None:
        self.cond = cond
        self.body = body          # list of nodes
        self.else_body = else_body  # list of nodes or None

    def __repr__(self) -> str:
        if self.else_body:
            return f"(if {self.cond} then {self.body} else {self.else_body})"
        return f"(if {self.cond} then {self.body})"


class WhileNode(Node):
    """AST node for while loops."""
    def __init__(self, cond, body) -> None:
        self.cond = cond
        self.body = body  # list of nodes

    def __repr__(self) -> str:
        return f"(while {self.cond} do {self.body})"


class ForNode(Node):
    """AST node for for loops: for i = start to end { ... }."""

    def __init__(self, name, start, end, body, step=None) -> None:
        self.name = name
        self.start = start
        self.end = end
        self.body = body
        self.step = step

    def __repr__(self) -> str:
        if self.step is None:
            return f"(for {self.name} = {self.start} to {self.end} do {self.body})"
        return f"(for {self.name} = {self.start} to {self.end} step {self.step} do {self.body})"
