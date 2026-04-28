from utils.errors import UndefinedNameError

class Env(dict):
    def __init__(self, parent=None):
        super().__init__()
        self.parent = parent

    def get(self, key):
        if key in self:
            return self[key]
        if self.parent:
            return self.parent.get(key)
        raise UndefinedNameError(key)