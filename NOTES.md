# Notes

## User Preferences
- 语言偏好：中文 + 官方文档（语言不限）
- 学习风格：理论 + 实战交替（每课学概念 → 动手练习）
- 技术水平：高级工程师（Java 生态）
- 职业方向：LLM Agent 开发工程师

## Curriculum Strategy (Confirmed 2026-07-20)
**两阶段策略：**

Phase 1 — 骨架篇（✅ 已完成 2026-07-21）：三个框架各走一遍核心 Agent 骨架
  Spring AI 2.x:    ✅ Tool → Memory → Advisors → 5 Patterns
  LangChain4j:      ✅ Tool → Memory → agentic 编排
  AgentScope Java:  ✅ ReActAgent → HarnessAgent → Middleware → 子Agent

Phase 2 — 专题篇（每专题三方横向对比）

  专题1:  Structured Output
  专题2:  Streaming
  专题3:  MCP
  专题4:  知识管理（RAG + LLM Wiki 两条路径）
  专题5:  Observability & Extensibility
  专题6:  Memory & Context Management
  专题7:  Testing & Evaluation
  专题8:  Security & HITL
  专题9:  Skills
  专题10: Planning & Task Decomposition
  专题11: Multimodal Agents
  专题12: 趋势与生态（轻量总览）
          - Agent Protocols (A2A / AG-UI)
          - Model Selection & Cost Optimization
          - Tool Design Patterns
          - Prompt Engineering 最佳实践
          - 其他按需补充

## Framework Priority
三个框架均为 Java 生态：
1. Spring AI 2.x+ —— Spring Boot 原生集成，企业级
2. LangChain4j —— Java 通用 LLM 框架，社区活跃
3. AgentScope Java 2.x —— 阿里达摩院，面向生产级 Agent 运行平台

## Framework Characteristics

### Spring AI 2.x
- ChatClient API（类似 RestClient/WebClient）
- Advisors 模式（拦截器链）
- @Tool 注解驱动
- 基于 Anthropic 论文的 5 种 Agent 模式

### LangChain4j
- 两层抽象：Low Level (ChatModel) / High Level (AI Services)
- langchain4j-agentic 模块：Sequential / Loop / Parallel / Conditional / ParallelMapper
- @Agent 注解 + AgenticScope 共享上下文
- AgentMonitor 可观测性（HTML 报告、树状调用追踪）

### AgentScope Java 2.x
- HarnessAgent: 面向生产，工作区 + 会话持久化 + 对话压缩 + 长记忆
- ReActAgent: 核心推理循环（裸 Agent）
- Middleware 五阶段管道（onAgent/onReasoning/onActing/onModelCall/onSystemPrompt）
- 多智能体：Pipeline / Supervisor / Handoffs / Subagents / Multi-Agent Debate
- 工程底座：Workspace (AGENTS.md)、Compaction、StateStore、Sandbox、HITL

## Lesson Design Notes
- 每课聚焦一个可操作的小目标（10-15 分钟）
- 概念先行，代码紧跟，每概念附一个可运行示例
- 多用对比表格进行跨框架比较
- 实战练习尽量用最小依赖跑起来
- 参考 Anthropic "Building Effective Agents" 作为架构设计指南
