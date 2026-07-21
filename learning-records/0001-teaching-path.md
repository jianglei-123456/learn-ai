# Learning Record 0001: 教学路径确立

## Context
用户是高级工程师（Java 生态），希望在 LLM Agent 开发方向建立职业竞争力。经过四轮提问和资料收集，确定教学路径。

## Decision
从三个主流 Java Agent 框架入手——Spring AI 2.x+、LangChain4j、AgentScope Java 2.x。

学习顺序：Spring AI → LangChain4j → AgentScope Java。

## Rationale
- 三个框架均为 Java 生态，用户零语言切换成本
- Spring AI 与 Spring Boot 基础直接衔接，学习成本最低
- LangChain4j 作为对比，理解不同设计哲学和编排灵活性
- AgentScope Java 2.x 提供最完整的生产级 Agent 平台视角（workspace、compaction、state store、sandbox、HITL）
- 重点参考 Anthropic "Building Effective Agents" 作为架构设计指南

## Correction (2026-07-20)
- 初始版本误将 AgentScope 描述为 Python 框架
- 用户纠正：AgentScope Java 2.x 是阿里达摩院开发的 Java Agent 平台
- 已根据官方文档 (java.agentscope.io/v2/zh/docs/) 更新所有教学材料

## Consequence
- 三个框架全 Java 生态，教学一致性更好
- AgentScope Java 的 Harness 工程化能力（workspace、compaction、session 持久化）是独特差异化价值
- 每课聚焦 10-15 分钟可完成的小目标
- 课堂含自检测验 + 跨框架横向对比

## Date
2026-07-20
