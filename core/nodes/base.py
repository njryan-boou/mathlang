class Node:
    """
    Base class for all AST nodes.

    Every node must implement evaluate(env), which walks the tree and
    returns a numeric result. `env` is a dict mapping variable/function names to values.
    """

    def evaluate(self, env: dict):
        raise NotImplementedError