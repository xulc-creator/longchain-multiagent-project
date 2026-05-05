from multiagent_longchain.agents.base_agent import BaseAgent


class CriticAgent(BaseAgent):
    def run(self, content: str) -> str:
        critique = self.llm.generate("", context={"role": "critic", "content": content})
        self.send("orchestrator", critique, {"stage": "critique"})
        self.memory.add_event("critique_completed", {"critique": critique})
        return critique
