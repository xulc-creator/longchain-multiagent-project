from multiagent_longchain.core.orchestrator import Orchestrator
from multiagent_longchain.llm.rule_based import RuleBasedLLM


def test_pipeline_runs():
    orchestrator = Orchestrator(llm=RuleBasedLLM())
    result = orchestrator.run("设计一个测试任务")
    assert "final_report" in result
    assert "memory_trace" in result
    assert "多 Agent 长链推理报告" in result["final_report"]
