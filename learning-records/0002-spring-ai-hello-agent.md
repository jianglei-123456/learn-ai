# Learning Record 0002: Spring AI 2.x 第一个 Agent

## Context
学完第1课的三框架对比，进入第2课——Spring AI 2.x 实操。

## Content Covered
1. Maven 依赖配置（BOM + starter）
2. ChatClient 基础使用（prompt → call → content）
3. @Tool 注解定义工具（getCurrentDateTime + setAlarm）
4. ToolCallingAdvisor 自动闭环（6 步流程）
5. Advisors 概念简介（ChatMemory / RAG / Logger）
6. 多工具组合调用的 Agent 模式

## Key Insight
- @Tool 的 description 是模型判断"何时用工具"的唯一依据——这是 Agent 开发中最容易被低估的设计点
- ChatClient 自动注册 ToolCallingAdvisor，开发者只需传入工具对象
- 模型不直接访问工具代码，安全性由应用程序控制

## Practice Done
用户尝试创建 WeatherAgent（getWeather + getCurrentDateTime 双工具组合）

## Date
2026-07-20
