from typing import Any, Dict

from multiagent_longchain.agents.critic_agent import CriticAgent
from multiagent_longchain.agents.executor_agent import ExecutorAgent
from multiagent_longchain.agents.planner_agent import PlannerAgent
from multiagent_longchain.agents.researcher_agent import ResearchAgent
from multiagent_longchain.agents.synthesizer_agent import SynthesizerAgent
from multiagent_longchain.core.memory import MemoryStore
from multiagent_longchain.llm.base import BaseLLM


class Orchestrator:
    """
    多 Agent 协调器。

    工作流：
    1. ResearchAgent 先补充背景信息。
    2. PlannerAgent 进行长链任务拆解。
    3. ExecutorAgent 逐步执行每个子任务。
    4. CriticAgent 审查每个子任务结果。
    5. SynthesizerAgent 汇总最终报告。
    """

    def __init__(self, llm: BaseLLM):
        self.memory = MemoryStore()
        self.llm = llm

        self.researcher = ResearchAgent("ResearchAgent", llm, self.memory)
        self.planner = PlannerAgent("PlannerAgent", llm, self.memory)
        self.executor = ExecutorAgent("ExecutorAgent", llm, self.memory)
        self.critic = CriticAgent("CriticAgent", llm, self.memory)
        self.synthesizer = SynthesizerAgent("SynthesizerAgent", llm, self.memory)

    def run(self, task: str) -> Dict[str, Any]:
        self.memory.add_event("workflow_started", {"task": task})

        research = self.researcher.run(task)
        task_nodes = self.planner.run(task)

        all_critiques = []

        for node in task_nodes:
            executed_node = self.executor.run(node)
            critique = self.critic.run(executed_node.result)
            executed_node.critique = critique
            all_critiques.append(f"### {executed_node.title}\n{critique}")

        final_report = self.synthesizer.run(
            task=task,
            tasks=task_nodes,
            research=research,
            critiques=all_critiques,
        )

        self.memory.add_event("workflow_finished", {"task": task})

        return {
            "task": task,
            "final_report": final_report,
            "memory_trace": self.memory.to_json(),
        }
