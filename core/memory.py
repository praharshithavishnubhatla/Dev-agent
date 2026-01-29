class AgentMemory:
    def __init__(self):
        self.context = {}

    def store(self, key, value):
        self.context[key] = value

    def get(self, key, default=None):
        return self.context.get(key, default)

    def clear(self):
        self.context.clear()
