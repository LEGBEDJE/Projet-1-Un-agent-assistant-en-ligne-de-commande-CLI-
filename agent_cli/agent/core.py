class CLIAgent:
    def __init__(self, model, state, memory, role):
        self.model = model
        self.state = state
        self.memory = memory
        self.role = role

    def run(self):
        if not self.state.user_input:
            print("😅 Rien à faire.")
            self.state.done = True
            return

        response = self.model.ask(
            role=self.role,
            prompt=self.state.user_input,
            memory=self.memory.history
        )

        self.state.response = response
        self.memory.add(self.state.user_input, response)
        self.state.done = True
