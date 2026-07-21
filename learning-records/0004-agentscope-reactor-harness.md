# Learning Record 0004: AgentScope Java 2.x —— ReActAgent & HarnessAgent

## Context
学完 LangChain4j 骨架篇（第5-6课），进入第三个框架 AgentScope Java 2.x。

## Content Covered
1. AgentScope 2.0 三大支柱：Harness 工程化、企业级分布式部署、核心抽象升级
2. 两层抽象：ReActAgent（裸引擎）vs HarnessAgent（生产就绪）
3. ReActAgent 核心 API：builder + model + toolkit + stateStore
4. Toolkit 集中管理工具 + MCP 客户端
5. HarnessAgent 工程能力：workspace、compaction、session persistence
6. RuntimeContext：per-call 元数据 + 多租户隔离（userId, sessionId）
7. 事件流式输出：streamEvents + AgentEventType 类型化事件
8. 三框架 Agent 构建方式横向对比

## Key Insight
- AgentScope 的定位是"运行平台"而非"构建工具"——工程底座和推理引擎深度耦合
- Toolkit 的理念与 Spring AI / LangChain4j 截然不同：集中管理 vs 分散注册
- RuntimeContext 是 AgentScope 的杀手特性——同一实例多租户隔离，天然支持无状态水平扩展
- Compaction 是 AgentScope 独有能力：自动压缩 + 长期事实提取到 MEMORY.md
- HarnessAgent 自带"重量"但换来的是一整套生产基础设施——不做玩具

## Practice Done
练习题：搭建 HarnessAgent 天气助手，多会话隔离验证

## Date
2026-07-21

## Related
- 第6课: langchain4j-agentic 工作流 DSL
- 下一课: AgentScope Middleware 与多智能体
