class Memory:
    def __init__(self):
        self.history = []

    def add(self, role, message):
        self.history.append({"role": role, "message": message})

    def get_context(self, last_n=5):
        return self.history[-last_n:]