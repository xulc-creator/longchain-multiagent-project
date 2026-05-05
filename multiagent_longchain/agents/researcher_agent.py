from multiagent_longchain.agents.base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    def run(self, task: str) -> str:
        result = self.llm.generate("", context={"role": "researcher", "task": task})
        self.send("orchestrator", result, {"stage": "research"})
        self.memory.add_event("research_completed", {"task": task, "result": result})
        return result
