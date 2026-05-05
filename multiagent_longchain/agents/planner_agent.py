from typing import List

from multiagent_longchain.agents.base_agent import BaseAgent
from multiagent_longchain.core.task import TaskNode


class PlannerAgent(BaseAgent):
    def run(self, task: str) -> List[TaskNode]:
        plan_text = self.llm.generate("", context={"role": "planner", "task": task})
        self.send("orchestrator", plan_text, {"stage": "planning"})

        raw_steps = [line.strip() for line in plan_text.splitlines() if line.strip()]
        task_nodes = []

        for step in raw_steps:
            clean = step
            if ". " in clean:
                clean = clean.split(". ", 1)[1]

            title = clean.split("：", 1)[0] if "：" in clean else clean[:20]
            objective = clean
            expected_output = f"完成「{title}」的结构化说明。"

            task_nodes.append(TaskNode(
                title=title,
                objective=objective,
                expected_output=expected_output,
            ))

        self.memory.add_event("plan_created", {
            "task": task,
            "steps": [t.to_dict() for t in task_nodes],
        })

        return task_nodes
