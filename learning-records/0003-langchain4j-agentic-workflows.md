# Learning Record 0003: langchain4j-agentic 多 Agent 编排

## Context
学完第5课 LangChain4j AI Service 概述，进入第6课——langchain4j-agentic 工作流 DSL。

## Content Covered
1. @Agent 注解（升级版 AI Service）：outputKey + description
2. AgenticScope：Agent 间共享的键值对"黑板"
3. 五大工作流模式：Sequential（串联）/ Loop（迭代）/ Conditional（路由）/ Parallel / ParallelMapper
4. Sequential 实战：CreativeWriter → AudienceEditor → StyleEditor 流水线
5. Loop 实战：Scorer + Editor 迭代优化直到质量达标
6. Conditional 实战：Router 分类 + 专家 Agent 分派
7. AgentMonitor：树状调用追踪 + HTML 可视化报告
8. langchain4j-agentic vs Spring AI 五大模式对比

## Key Insight
- langchain4j-agentic 的核心设计哲学：**声明式编排 DSL**，每个 Builder 返回一个 Agent 可以嵌套组合
- AgenticScope 是整个编排体系的粘合剂——没有它就需要手动传参、ThreadLocal 或数据库中间表
- Loop 模式天然实现 Anthropic 的 Evaluator-Optimizer 模式：设置 exitCondition + maxIterations 双保险
- Conditional 没有注解——条件逻辑直接写在 `subAgents(condition, agent)` 代码中，比注解更灵活
- AgentMonitor 解决了多 Agent 系统最大的痛点：不可见性

## Practice Done
练习题：用 langchain4j-agentic 实现 EssayPipeline（Writer → GrammarChecker → ReviewLoop），生成 HTML 报告

## Date
2026-07-21

## Related
- 第5课: LangChain4j AI Service 概述
- 下一课: AgentScope Java 2.x —— ReActAgent & HarnessAgent
