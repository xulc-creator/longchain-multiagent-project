# LongChain Multi-Agent Project

一个适合学习、改造和展示的 **长链推理 + 多 Agent 协作** Python 项目。

## 项目功能

输入一个复杂任务，系统会让多个 Agent 协作完成：

1. `PlannerAgent`：拆解复杂任务，生成长期任务链。
2. `ResearchAgent`：补充背景信息和候选方案。
3. `CriticAgent`：审查漏洞、风险和不合理假设。
4. `ExecutorAgent`：执行每一步子任务。
5. `SynthesizerAgent`：汇总结果，生成最终报告。
6. `MemoryStore`：记录全过程，支持复盘。
7. `Orchestrator`：协调多个 Agent 按流程协作。

> 注意：本项目展示的是“可解释的长链任务分解与协作轨迹”，不会输出模型的隐藏思维链。  
> 程序会保存结构化计划、理由摘要、审查意见和执行结果。

## 安装

```bash
cd longchain_multiagent_project
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

项目默认使用内置 `RuleBasedLLM`，无需 API key。

## 快速运行

```bash
python run_demo.py
```

自定义任务：

```bash
python run_demo.py --task "设计一个用于卫星影像变化检测的实验方案，要求包含数据、模型、指标和消融实验"
```

运行后生成：

```text
outputs/final_report.md
outputs/memory_trace.json
```

## 项目结构

```text
longchain_multiagent_project/
├── multiagent_longchain/
│   ├── agents/
│   ├── core/
│   ├── llm/
│   └── tools/
├── examples/
├── tests/
├── run_demo.py
├── requirements.txt
└── README.md
```

## 简历项目描述

**LongChain Multi-Agent Reasoning System**

设计并实现一个基于多 Agent 协作的长链任务推理系统。系统通过 Planner、Researcher、Critic、Executor、Synthesizer 五类 Agent 完成复杂任务拆解、信息补充、方案审查、步骤执行与最终报告生成。项目实现了结构化消息传递、任务状态管理、记忆追踪、反思批判机制和可复盘报告导出，适合作为 LLM Agent 系统、AI 工作流编排和复杂任务自动化的基础框架。

## 可扩展方向

1. 接入真实 LLM API。
2. 增加 Web 搜索工具。
3. 增加代码执行工具。
4. 增加向量数据库记忆。
5. 增加图形化界面。
6. 增加多轮人类反馈。
7. 改成论文实验助手、科研综述助手、数据分析助手或代码审查助手。
