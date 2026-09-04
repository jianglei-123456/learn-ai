# Resources

> 高质量、高信任度的学习资料。每个资源标注了与哪个框架/主题相关。

## Spring AI 2.x+

| 资源 | 类型 | 说明 |
|------|------|------|
| [Spring AI Reference Docs](https://docs.spring.io/spring-ai/reference/) | 官方文档 | 完整 API 参考，包含 ChatClient、Advisors、Tool Calling、MCP |
| [Spring AI Structured Output](https://docs.spring.io/spring-ai/reference/api/structured-output.html) | 官方文档 | 结构化输出总览（2.x 新结构）|
| [Spring AI Native 约束](https://docs.spring.io/spring-ai/reference/api/structured-output/native.html) | 官方文档 | useProviderStructuredOutput() 与 provider 限制 |
| [Spring AI 输出校验](https://docs.spring.io/spring-ai/reference/api/structured-output/validation.html) | 官方文档 | validateSchema() 响应侧重试机制 |
| [Spring AI ChatClient](https://docs.spring.io/spring-ai/reference/api/chatclient.html) | 官方文档 | .stream() 三种返回类型 + call/stream 模式 |
| [Spring AI ToolCallingAdvisor](https://docs.spring.io/spring-ai/reference/api/tools/tool-calling-advisor.html) | 官方文档 | 流式工具调用钩子（User-Controlled Streaming）|
| [Building Effective Agents (Spring AI)](https://docs.spring.io/spring-ai/reference/api/effective-agents.html) | 官方指南 | 基于 Anthropic 研究的 5 种 Agent 模式实现 |
| [Spring AI GitHub](https://github.com/spring-projects/spring-ai) | 源码 | Spring AI 框架源码 |
| [Spring AI Examples](https://github.com/spring-projects/spring-ai-examples) | 示例代码 | 官方示例，包含 agentic-patterns |
| [Spring AI for Beginners (Microsoft)](https://github.com/microsoft/Spring-AI-for-Beginners) | 教程 | 微软出品的 Spring AI 入门系列 |
| [AWS: Building agents with Spring AI](https://catalog.workshops.aws/java-spring-ai-agents) | Workshop | AWS 官方的 Spring AI Agent 工作坊 |

## LangChain4j

| 资源 | 类型 | 说明 |
|------|------|------|
| [LangChain4j Docs](https://docs.langchain4j.dev/) | 官方文档 | 完整文档，包含 intro, tutorials, integrations |
| [LangChain4j Structured Outputs](https://docs.langchain4j.dev/tutorials/structured-outputs) | 官方教程 | 结构化输出教程（ResponseFormat / JsonSchema）|
| [LangChain4j Response Streaming](https://docs.langchain4j.dev/tutorials/response-streaming) | 官方教程 | 流式输出（StreamingChatModel / TokenStream）|
| [LangChain4j Agents Tutorial](https://docs.langchain4j.dev/tutorials/agents) | 官方教程 | langchain4j-agentic 模块完整指南 |
| [LangChain4j GitHub](https://github.com/langchain4j/langchain4j) | 源码 | 核心框架源码 |
| [LangChain4j Examples](https://github.com/langchain4j/langchain4j-examples) | 示例代码 | 官方示例项目 |
| [LangChain4j Spring Boot](https://github.com/langchain4j/langchain4j-spring) | 集成 | Spring Boot Starter |
| [LangChain4j Discord](https://discord.com/invite/JzTFvyjG6R) | 社区 | 官方 Discord |

## AgentScope Java 2.x (阿里达摩院)

| 资源 | 类型 | 说明 |
|------|------|------|
| [AgentScope Java 2.x 文档](https://java.agentscope.io/v2/zh/docs/index.html) | 官方文档（中文） | 2.0 概览：Harness / 企业级部署 / 框架升级 |
| [AgentScope Java 2.x 快速开始](https://java.agentscope.io/v2/zh/docs/quickstart.html) | 官方文档（中文） | HarnessAgent 快速上手 |
| [AgentScope Java GitHub](https://github.com/agentscope-ai/agentscope-java) | 源码 | AgentScope Java 源码 |
| [AgentScope Java 多智能体](https://java.agentscope.io/v2/zh/docs/multi-agent/overview.html) | 官方文档 | Pipeline / Routing / Supervisor / Handoffs |
| [AgentScope Java 核心组件](https://java.agentscope.io/v2/zh/docs/building-blocks/agent.html) | 官方文档 | Agent / Message / Middleware / Model / Tool |
| [AgentScope Java 消息与事件](https://java.agentscope.io/v2/zh/docs/building-blocks/message-and-event.html) | 官方文档 | 流式事件类型与增量（start→delta→end）|
| [AgentScope Java Channel](https://java.agentscope.io/v2/zh/docs/harness/channel.html) | 官方文档 | SSE 对接 / ChatUiChannel / 多 Agent 路由 |
| [AgentScope Java Harness 架构](https://java.agentscope.io/v2/zh/docs/harness/architecture.html) | 官方文档 | Harness 工程化底座详解 |
| [AgentScope Workspace 工作区](https://java.agentscope.io/v2/zh/docs/harness/workspace.html) | 官方文档 | AGENTS.md/knowledge//MEMORY.md 目录机制 + system prompt 注入规则（LLM Wiki 模式）|
| [Anthropic: Effective Context Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | 官方工程博客 | just-in-time context / agentic search 范式 + Claude Code 混合检索实践（LLM Wiki 理论基石）|
| [AGENTS.md 标准](https://agents.md/) | 开放标准 | "README for agents"，6 万+ 项目采用的开放格式 |
| [AgentScope RAG 知识库总览](https://java.agentscope.io/v2/zh/integration/rag/overview.html) | 官方文档 | Knowledge 接口 + 五种实现选型（注意：文档站展示的 ragMode() 用法在 main 分支已废弃，以应用层三步为准）|
| [AgentScope Simple Knowledge](https://java.agentscope.io/v2/zh/integration/rag/simple.html) | 官方文档 | 自建链路：Reader 内置切分 + SplitStrategy + Embedding + 五种向量库 |
| [ApplicationLayerRagExample](https://github.com/agentscope-ai/agentscope-java/blob/main/agentscope-examples/documentation/src/main/java/io/agentscope/examples/documentation2/rag/ApplicationLayerRagExample.java) | 官方示例源码 | v2 推荐的应用层三步 RAG 模式（Retrieve→Build Prompt→Agent）|

## 理论基础

| 资源 | 类型 | 说明 |
|------|------|------|
| [Building Effective Agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents) | 研究文章 | Agent 设计核心原则——Workflow vs Agent |
| [ReAct: Synergizing Reasoning and Acting](https://arxiv.org/abs/2210.03629) | 论文 | ReAct 范式，Agent 推理里程碑 |
| [MCP Specification](https://spec.modelcontextprotocol.io/) | 规范 | Model Context Protocol 协议规范 |
