class FakeModel:
    def ask(self, role, prompt, memory):
        return f"(🤖 Réponse simulée) Tu as demandé : {prompt}"
