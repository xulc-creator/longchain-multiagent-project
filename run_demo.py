import argparse
from pathlib import Path

from multiagent_longchain.core.orchestrator import Orchestrator
from multiagent_longchain.llm.rule_based import RuleBasedLLM


def main():
    parser = argparse.ArgumentParser(description="Run LongChain Multi-Agent Demo")
    parser.add_argument(
        "--task",
        type=str,
        default="设计一个用于多视角 3D 目标检测论文实验的完整方案，包含问题定义、方法拆解、实验设置、消融实验和风险分析。",
        help="A complex task for the multi-agent system.",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="outputs",
        help="Directory to save final report and memory trace.",
    )
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    orchestrator = Orchestrator(llm=RuleBasedLLM())
    result = orchestrator.run(args.task)

    report_path = output_dir / "final_report.md"
    trace_path = output_dir / "memory_trace.json"

    report_path.write_text(result["final_report"], encoding="utf-8")
    trace_path.write_text(result["memory_trace"], encoding="utf-8")

    print("\n===== FINAL REPORT =====\n")
    print(result["final_report"])
    print(f"\nSaved report to: {report_path}")
    print(f"Saved memory trace to: {trace_path}")


if __name__ == "__main__":
    main()
