# Learning Record 0005: AgentScope Middleware 与子 Agent 委派

## Context
学完第7课 AgentScope 核心 Agent 构建和工程底座，进入骨架篇最后一课。

## Content Covered
1. Middleware 五阶段管道：onAgent / onReasoning / onActing / onModelCall / onSystemPrompt
2. Onion（洋葱式）vs Transformer（变换式）两种 hook 类型
3. 内置 Middleware：OtelTracingMiddleware、TaskReminderMiddleware
4. 四种自定义 Middleware 模式：Timing、RateLimit、DynamicSystemPrompt、ModelFallback
5. 子 Agent 委派：三种声明方式（Workspace spec / 编程式 / general-purpose）
6. ISOLATED vs SHARED 工作区模式
7. 同步 vs 后台执行 + 自动反向通知机制
8. 子 Agent 流式事件转发（source 标记区分父子）
9. 三框架可扩展性横向对比（骨架篇收官总结）

## Key Insight
- Middleware 的设计哲学：能力叠加在推理循环关键时机上，不改写循环本身
- onSystemPrompt 是唯一的 Transformer 型 hook——串行接力变换 prompt，其余都是 Onion 型
- 自定义 middleware 始终跑在 Harness 内置之前，设计最外层优先
- 子 Agent 的"多 Agent"是通过工具实现的（agent_spawn），不是独立 API——这比 langchain4j-agentic 的 Builder DSL 更灵活但也更依赖 LLM 推理
- 后台任务自动反向通知机制是 AgentScope 的亮点：无需轮询，框架在下次推理前注入 system-reminder
- 子 Agent 流式转发（含 source 标记）让 UI 层可以区分并展示父子 Agent 的推理过程

## Phase 1 骨架篇完成
三个框架各走一遍核心 Agent 骨架，建立了统一的认知坐标系：

| 框架 | 构建方式 | 编排方式 | 工程底座 | 可扩展性 |
|------|---------|---------|---------|---------|
| Spring AI | ChatClient Builder | 5 Patterns 手写 | Spring Boot 生态 | Advisors 链 |
| LangChain4j | AI Services / @Agent | agentic DSL | 无（轻量） | AgentListener |
| AgentScope | ReActAgent / HarnessAgent | 子Agent委派（工具）| Workspace + State Store | Middleware 五阶段 |

## Practice Done
练习题：实现 LoggingMiddleware + 两个子 Agent spec 文件（reviewer, researcher），验证父子事件 source 标记

## Date
2026-07-21

## Related
- 第7课: AgentScope ReActAgent & HarnessAgent
- 第6课: langchain4j-agentic 工作流 DSL
- 下一阶段: Phase 2 专题篇（MCP、RAG、Structured Output、Streaming 等横向对比）
