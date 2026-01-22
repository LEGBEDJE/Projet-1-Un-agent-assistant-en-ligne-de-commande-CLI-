from agent.core import CLIAgent
from agent.state import AgentState
from agent.memory import AgentMemory
from agent.model import FakeModel

ROLE = """
Tu es un assistant pédagogique.
Tu expliques simplement.
Tu es concis.
"""

state = AgentState()
memory = AgentMemory()
model = FakeModel()

state.user_input = input("💬 Pose ta question : ")

agent = CLIAgent(
    model=model,
    state=state,
    memory=memory,
    role=ROLE
)

agent.run()

print("\n🤖 Réponse de l'agent :")
print(state.response)
