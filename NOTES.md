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

Phase 2 — 专题篇（每专题三方横向对比）当前进度：专题1 ✅，专题2 ✅，专题3 ✅，专题4 ✅（2026-09-02），专题5 ✅ 完成（2026-09-03，三课+参考文档）

  专题1:  Structured Output ✅ 完成（2026-08-26）
          - 第9课 Spring AI：三条路径坐标系 + entity() + 可靠性开关
          - 第10课 LangChain4j：声明式契约 + 自动降级 + 防幻觉全可选
          - 第11课 AgentScope：双路径机制 + 工具冲突坑 + 收官对比表
          - 参考文档 reference/structured-output.html 已完成

  专题2:  Streaming ✅ 完成（2026-08-27）
          - 第12课 Spring AI（08-26）：三种流坐标系 + .stream() 模式 + 流式工具多轮循环
          - 第13课 LangChain4j（08-27）：回调驱动双层架构 + 工具五阶段回调 + TokenStream/.start()
          - 第14课 AgentScope（08-27）：彻底事件流 + start→delta→end + 事件类型全图 + 收官对比表
          - 参考文档 reference/streaming.html 已完成（含三框架总表）

  专题3:  MCP ✅ 完成（2026-08-27）
          - 第15课 Spring AI（08-27）：USB 类比心智模型 + Client/Server 角色 + 三种传输 + ToolCallbackProvider 零代码接入 + Windows cmd.exe/c 坑
          - 第16课 LangChain4j（08-27）：显式四步组装（Transport→McpClient→Provider→Service）+ 四种 Transport（含 Docker/WebSocket）+ toolNameMapper 冲突治理
          - 第17课 AgentScope（08-27）：Toolkit 统一容器 + 三步接入 + mcp__server__tool 前缀 + readOnlyHint 权限集成 + 收官对比表
          - 第18课 Java MCP Server（08-27·加课）：角色翻转 + JSON-RPC 本质 + @McpTool 注解路径 + 官方 SDK 路径 + curl/Inspector/客户端闭环验证 + HTTP 无认证安全警告 + Stdio 协议补全（stdin/stdout 工作原理、Claude Desktop 接入、System.out 污染坑）
          - 参考文档 reference/mcp.html 已完成（含 Server 部分）

  专题4:  知识管理（RAG + LLM Wiki）
          - 第19课 Spring AI RAG（08-27）：小抄心智模型 + ETL 三步（Reader→Splitter→VectorStore）+ QuestionAnswerAdvisor + topK/阈值调参 + 模块化 RAG 四模块 + "不知道"防幻觉测试
          - 第20课 LangChain4j RAG（09-01）：ContentRetriever 是接口不是库 + Loader/Parser 双层解耦 + TextSegment 切分 + EmbeddingStoreIngestor 一键入库 + AiServices 服务组合（非管线拦截）+ RetrievalAugmentor 五组件 + maxResults/minScore 调参 + Result<String>.sources() 来源追溯
          - 第21课 AgentScope RAG（09-02）：应用层三步（Retrieve→Build Prompt→Agent）+ 演进谱系（GENERIC Hook→AGENTIC 工具→应用层，内置 rag 包已废弃·源码验证）+ Knowledge 接口仅两方法 + 五种实现可替换（Simple/百炼/Dify/HayStack/RAGFlow）+ Reader 内置切分 SplitStrategy 四策略 + Mono 响应式 + 多模态 RAG + KnowledgeRetrievalTools 检索即工具 + 收官对比表（三框架总表填满）
          - 第22课 LLM Wiki（09-02）：两条知识路径（向量RAG vs 文件Wiki）+ Anthropic just-in-time context 三论据（渐进式披露/索引过期/混合策略）+ AGENTS.md 标准 + AgentScope Workspace 原生实现（knowledge/ 入口全文+路径清单、每轮重拼立即生效、MEMORY.md 预算 8000、用户级覆盖）+ Spring AI/LangChain4j 手搓三要素 + 混合策略决策表
          - ✅ 专题4 完成（RAG 三课 + LLM Wiki 一课）
          - 参考文档 reference/rag.html + reference/llm-wiki.html 已完成

  专题5:  Observability & Extensibility（进行中，2026-09-03 开课）
          统一坐标系：观测 = 扩展点的第一应用，三框架三种范式
          - Spring AI：自动埋点（Micrometer Observation 零代码，Boot 生态原生）
          - LangChain4j：手动回调（ChatModelListener 显式注册）
          - AgentScope：事件流全量输出（消费侧自选，观测即审计）
          - 第23课 Spring AI（09-03）：嵌套观测链心智模型 + 七处自动埋点（ChatClient/Advisor/ChatModel/Tool/VectorStore）+ gen_ai.* OTel 语义约定 + 低基数/高基数分流铁律 + 内容开关默认全关 + traceparent 传播 + 流式 ForkJoinPool 丢 HTTP span 坑
          - 第24课 LangChain4j（09-03）：Listener=手动装表心智模型 + ChatModelListener 三回调（onRequest/onResponse/onError + 三上下文对象）+ 无内置计时需 attributes 手动测 + 四种注册姿势（builder listeners / registerListener / addListener 包装含 EmbeddingStore+ContentRetriever / SPI）+ 回调不得阻塞铁律（同步同线程，流式在 I/O worker 且先于 onCompleteResponse）+ 重试不重触发 + AI Service 事件层（实验性，invocationId 关联，含 ToolExecuted/Guardrail 事件）+ AgentMonitor HTML 报告（拓扑树+waterfall，按 memoryId 查执行）+ micrometer-metrics/observation 模块（gen_ai.* 对齐 Spring）
          - 第25课 AgentScope（09-03）：事件流=飞行记录仪心智模型（观测是主干非旁路）+ 观测视角事件地图（ModelCall 含 token/ToolResult 终态 SUCCESS-ERROR-INTERRUPTED-DENIED/GenerateReason 退出原因一等公民）+ 三层关联键（replyId→blockId/toolCallId→source 路径=多智能体调用树）+ 事件流重建 Msg 官方保证（审计回放/StateStore 一份两用）+ Middleware 五阶段自定义埋点 + 收官对比表（11 维三框架总表）+ 选型结论（Boot 栈→Spring AI/深度定制→LC4j/审计回放→AgentScope/生产可混合）
          - ✅ 专题5 完成（三课 + reference/observability.html，第23-24课已练完 09-03）
          - 三框架对比轴：默认程度（自动 vs 手动 vs 全量）/ 观测对象覆盖 / 关联键设计 / 生产对接 / 敏感内容开关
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
