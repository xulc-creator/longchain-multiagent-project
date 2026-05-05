from multiagent_longchain.agents.base_agent import BaseAgent
from multiagent_longchain.core.task import TaskNode, TaskStatus


class ExecutorAgent(BaseAgent):
    def run(self, task_node: TaskNode) -> TaskNode:
        task_node.status = TaskStatus.IN_PROGRESS

        result = self.llm.generate(
            "",
            context={
                "role": "executor",
                "task_title": task_node.title,
                "objective": task_node.objective,
            },
        )

        task_node.result = result
        task_node.status = TaskStatus.DONE

        self.send("orchestrator", result, {
            "stage": "execution",
            "task_id": task_node.task_id,
            "task_title": task_node.title,
        })

        self.memory.add_event("task_executed", task_node.to_dict())
        return task_node
