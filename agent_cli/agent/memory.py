class AgentMemory:
    def __init__(self):
        self.history = []

    def add(self, user_input, response):
        self.history.append({
            "user": user_input,
            "agent": response
        })
