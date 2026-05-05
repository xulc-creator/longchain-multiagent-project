from typing import List

from multiagent_longchain.agents.base_agent import BaseAgent
from multiagent_longchain.core.task import TaskNode


class SynthesizerAgent(BaseAgent):
    def run(
        self,
        task: str,
        tasks: List[TaskNode],
        research: str,
        critiques: List[str],
    ) -> str:
        report = self.llm.generate(
            "",
            context={
                "role": "synthesizer",
                "task": task,
                "tasks": tasks,
                "research": research,
                "critiques": critiques,
            },
        )
        self.send("user", report, {"stage": "final"})
        self.memory.add_event("final_report_created", {"report": report})
        return report
