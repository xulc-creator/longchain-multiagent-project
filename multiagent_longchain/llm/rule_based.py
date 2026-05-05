from typing import Any, Dict, Optional

from multiagent_longchain.llm.base import BaseLLM


class RuleBasedLLM(BaseLLM):
    """
    一个不依赖外部 API 的简化 LLM 替代器。

    它用于稳定演示：
    1. 多 Agent 协作流程
    2. 长任务拆解
    3. 批判与修正
    4. 最终报告生成

    后续可以把这个类替换成真实大模型调用。
    """

    def generate(self, prompt: str, context: Optional[Dict[str, Any]] = None) -> str:
        context = context or {}
        role = context.get("role", "assistant")

        if role == "planner":
            return self._plan(context.get("task", ""))
        if role == "researcher":
            return self._research(context.get("task", ""))
        if role == "critic":
            return self._critic(context.get("content", ""))
        if role == "executor":
            return self._execute(context.get("task_title", ""), context.get("objective", ""))
        if role == "synthesizer":
            return self._synthesize(context)

        return "未识别角色，无法生成内容。"

    def _plan(self, task: str) -> str:
        return f"""
1. 明确任务目标：分析「{task}」的核心目标、边界和最终交付物。
2. 拆解问题结构：把任务拆为背景理解、方案设计、执行步骤、验证标准和风险控制。
3. 收集必要信息：列出完成任务所需的数据、约束、工具、参考方法和评价指标。
4. 生成候选方案：给出至少两个可行路径，并说明各自优缺点。
5. 设计执行流程：把方案转化为可操作步骤，每一步都要有输入、处理和输出。
6. 进行批判审查：检查假设、遗漏、风险和评价方式是否充分。
7. 汇总最终报告：输出完整结论、实施路线和后续改进方向。
""".strip()

    def _research(self, task: str) -> str:
        return f"""
围绕任务「{task}」，建议补充以下信息：

- 背景层面：任务所属领域、典型痛点、已有方法和常见瓶颈。
- 数据层面：需要哪些输入数据，数据质量、规模、标注方式是否影响结果。
- 方法层面：需要哪些模块，每个模块承担什么功能，模块之间如何传递信息。
- 实验层面：需要主实验、消融实验、对比实验、复杂度分析和失败案例分析。
- 评价层面：需要明确成功标准，避免只给主观描述。
- 风险层面：关注实现成本、时间成本、依赖环境、结果不稳定和可复现性问题。
""".strip()

    def _critic(self, content: str) -> str:
        risks = []
        if "数据" not in content:
            risks.append("缺少数据来源或数据处理说明。")
        if "指标" not in content and "评价" not in content:
            risks.append("缺少可量化评价指标。")
        if "风险" not in content:
            risks.append("缺少风险分析。")
        if "消融" not in content:
            risks.append("缺少消融实验或模块有效性验证。")
        if not risks:
            risks.append("整体结构较完整，但仍建议补充失败案例和资源成本分析。")

        return "\n".join(f"- {r}" for r in risks)

    def _execute(self, title: str, objective: str) -> str:
        return f"""
### {title}

目标：{objective}

执行结果：
- 已将该步骤转化为可检查的输出。
- 已明确输入、处理过程和产出形式。
- 已补充必要的约束、风险和验证方式。
- 该步骤可以继续交给下游 Agent 汇总进最终报告。
""".strip()

    def _synthesize(self, context: Dict[str, Any]) -> str:
        task = context.get("task", "")
        tasks = context.get("tasks", [])
        research = context.get("research", "")
        critiques = context.get("critiques", [])

        lines = [
            "# 多 Agent 长链推理报告",
            "",
            "## 原始任务",
            "",
            task,
            "",
            "## 一、任务理解",
            "",
            "该任务属于复杂问题求解，需要先拆解目标，再补充背景信息，随后由执行 Agent 分步骤完成，最后通过 Critic Agent 审查漏洞并修正。",
            "",
            "## 二、ResearchAgent 背景补充",
            "",
            research,
            "",
            "## 三、PlannerAgent 长链任务拆解",
            "",
        ]

        for idx, t in enumerate(tasks, start=1):
            lines.extend([
                f"### Step {idx}: {t.title}",
                "",
                f"- 目标：{t.objective}",
                f"- 预期产出：{t.expected_output}",
                f"- 状态：{t.status.value}",
                "",
                t.result,
                "",
                "**Critic 审查意见：**",
                "",
                t.critique or "暂无问题。",
                "",
            ])

        lines.append("## 四、整体风险与改进建议")
        lines.append("")

        if critiques:
            lines.extend(critiques)
        else:
            lines.append("- 暂未发现严重风险。")

        lines.extend([
            "",
            "## 五、最终结论",
            "",
            "本系统通过 Planner、Researcher、Executor、Critic 和 Synthesizer 的协作，把复杂任务转化为可执行、可审查、可复盘的长链流程。最终输出不仅包含结果，还保留了中间计划、执行记录和审查意见，适合作为多 Agent 系统的基础模板。",
        ])

        return "\n".join(lines)
