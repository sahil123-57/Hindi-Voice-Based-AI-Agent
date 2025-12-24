class Memory:
    def __init__(self):
        self.slots = {}

    def update(self, key, value):
        self.slots[key] = value

    def get(self, key):
        return self.slots.get(key)

    def is_complete(self):
        required = ["age", "income", "gender", "state"]
        return all(k in self.slots for k in required)
