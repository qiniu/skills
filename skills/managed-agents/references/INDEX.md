# Managed Agents 文档索引

下列链接均为七牛开发者中心纯 Markdown 直达地址（零跳转），完整机器索引见 [llms.txt](https://developer.qiniu.com/products/managed-agents/llms.txt)。

## 产品动态

- [云端环境提供标准型、专业型、卓越型规格](https://developer.qiniu.com/products/managed-agents/cloud-environment-specs.md): Managed Agents 云端环境提供标准型、专业型、卓越型三种规格，默认使用标准型，按规格和运行时长计费。
- [Managed Agents 正式发布](https://developer.qiniu.com/products/managed-agents/managed-agents-officially-released.md): 七牛云 Managed Agents 正式发布，为企业 Agent 应用提供托管执行与管理能力。

## 产品简介

- [产品概述](https://developer.qiniu.com/products/managed-agents/overview.md): 理解 Managed Agents 的核心能力，选择 Portal 可视化使用或通过 API 集成到应用。
- [基本概念](https://developer.qiniu.com/products/managed-agents/concepts.md): 理解 Managed Agents 的智能体、运行时、工具、环境、会话和事件等基本概念及其关系。

## 快速入门

- [接入准备](https://developer.qiniu.com/products/managed-agents/access.md): 在 Managed Agents Portal 创建 API Key，选择服务区域并配置请求鉴权。
- [在 Portal 中构建](https://developer.qiniu.com/products/managed-agents/portal.md): 在 Managed Agents Portal 中配置和测试智能体，再通过 API 在应用中复用配置。
- [通过 API 构建](https://developer.qiniu.com/products/managed-agents/quickstart.md): 将 Managed Agents 集成到自有智能体产品或业务系统，通过 HTTP 或 SDK 配置智能体、运行任务并获取结果。
- [Managed Agents Skills](https://developer.qiniu.com/products/managed-agents/skills.md): Managed Agents Skills 为 Claude Code、Codex、Cursor 等编码助手提供七牛云 Managed Agents 的接入指南。

## 使用指南

- [运行时和模型](https://developer.qiniu.com/products/managed-agents/agent-configuration/runtime-and-models.md): 按任务选择 Managed Agents 的运行时、执行环境和模型，确认应用需要参与的步骤。
- [创建与管理智能体](https://developer.qiniu.com/products/managed-agents/agent-configuration/agent.md): 配置 Managed Agents 智能体的模型、运行时、系统提示、工具、MCP 服务器和 Agent Skills。
- [工具](https://developer.qiniu.com/products/managed-agents/agent-configuration/tools.md): 查看 Managed Agents 不同运行时提供的内置工具、MCP 工具和自定义工具能力。
- [MCP 连接器](https://developer.qiniu.com/products/managed-agents/agent-configuration/mcp.md): 将 MCP 服务器连接到 Managed Agents 云端智能体，配置外部工具、数据源和服务访问。
- [权限策略](https://developer.qiniu.com/products/managed-agents/agent-configuration/permissions.md): 配置 Managed Agents 工具调用的权限策略，决定哪些操作需要应用确认。
- [Agent Skills](https://developer.qiniu.com/products/managed-agents/agent-configuration/skills.md): 使用基于文件系统的 Agent Skills，为云端智能体添加可复用的领域工作流和上下文。
- [创建会话](https://developer.qiniu.com/products/managed-agents/sessions-and-tasks/session.md): 创建 Managed Agents 会话，固定智能体版本并配置执行环境、资源与凭证。
- [事件和事件流](https://developer.qiniu.com/products/managed-agents/sessions-and-tasks/events.md): 建立 Managed Agents 会话事件消费流程，判断执行结果、恢复事件历史，并处理运行中断、工具等待与用量。
- [会话操作](https://developer.qiniu.com/products/managed-agents/sessions-and-tasks/session-lifecycle.md): 读取、更新、归档和删除 Managed Agents 会话，掌握会话状态与生命周期操作。
- [定义结果](https://developer.qiniu.com/products/managed-agents/sessions-and-tasks/outcomes.md): 为 Managed Agents 会话定义可衡量的结果和评分标准，让智能体持续评估任务产物。
- [定时部署](https://developer.qiniu.com/products/managed-agents/sessions-and-tasks/scheduled-deployments.md): 创建 Managed Agents 定时部署，按固定时间自动启动会话并执行任务。
- [附加和下载文件](https://developer.qiniu.com/products/managed-agents/data-and-integrations/files.md): 为 Managed Agents 任务准备输入材料、补充文件、验收输出产物并清理文件对象。
- [构建持久记忆](https://developer.qiniu.com/products/managed-agents/data-and-integrations/memory.md): 选择跨会话资料的保存方式，配置记忆读写范围，并核对持久化结果、并发修改和历史版本。
- [访问 GitHub](https://developer.qiniu.com/products/managed-agents/data-and-integrations/github.md): 按代码审查、仓库修改和 Pull Request 交付任务选择 GitHub 接入方式、配置权限并验收结果。
- [Webhook 通知](https://developer.qiniu.com/products/managed-agents/data-and-integrations/webhooks.md): 在 Managed Agents Portal 配置资源事件通知，验证 Webhook 签名，并可靠处理重复投递与端点恢复。
- [凭证管理](https://developer.qiniu.com/products/managed-agents/data-and-integrations/vaults.md): 为会话配置第三方 MCP 身份，划分业务用户的授权范围，并验证凭证轮换与撤销。
- [配置云端环境](https://developer.qiniu.com/products/managed-agents/execution-environments/environment.md): 创建和管理 Managed Agents 云端环境，配置预装软件包、网络策略，并为会话提供独立的七牛云端沙箱。
- [云端沙箱参考](https://developer.qiniu.com/products/managed-agents/execution-environments/cloud-environments.md): 参考 Managed Agents 在七牛 LAS Sandbox 上使用的云端基础模板、软件包和运行环境信息。
- [自托管执行器](https://developer.qiniu.com/products/managed-agents/execution-environments/self-hosted.md): 将 Managed Agents 会话中的文件操作和命令执行交给自有基础设施，配置 worker、资源准备、隔离和运维。
- [自托管安全责任](https://developer.qiniu.com/products/managed-agents/execution-environments/self-hosted-security.md): 明确 Managed Agents 自托管模式的数据流、凭证权限、工作负载隔离与数据清理责任。
- [迁移到 Managed Agents](https://developer.qiniu.com/products/managed-agents/migration.md): 将现有的智能体循环和工具执行迁移到 Managed Agents 云端服务，了解资源映射与迁移步骤。

## API 文档

- [API 通用约定](https://developer.qiniu.com/products/managed-agents/api-conventions.md): 查阅 Managed Agents 公共 API 的认证、请求格式、资源范围和事件类型等通用约定。
- [OpenAPI 规范](https://developer.qiniu.com/products/managed-agents/openapi.md): 下载完整 Managed Agents OpenAPI 规范，并查阅公共 API 接口索引。

## SDK 下载

- [SDK 下载](https://developer.qiniu.com/products/managed-agents/sdk-download.md): 获取 Managed Agents 接入所用的 Anthropic SDK，按语言安装依赖，并查阅官方源码。

## 最佳实践

- [使用定时任务处理运营任务](https://developer.qiniu.com/products/managed-agents/handle-operational-tasks-with-scheduled-tasks.md): 电商平台每天上午需要核对前一天的订单流水与账务记录，输出差异清单，并把需人工跟进的异常推送到运营群。
- [使用 MCP、Skills 做代码审查助手](https://developer.qiniu.com/products/managed-agents/code-review-assistant.md): 某效能团队希望每个 Pull Request 在合并前都完成一次自动审查：读取完整仓库，检查缺陷、安全问题和团队规范，并把带文件与行号的结论直接提交到 PR。
- [使用自托管 worker 处理内网运维](https://developer.qiniu.com/products/managed-agents/sre-intelligent-o-m.md): 互联网公司的 SRE 团队每天处理来自生产环境的告警：先查日志，再比对发布和配置变更，最后检索内部运行手册。

## 术语表

- [术语表](https://developer.qiniu.com/products/managed-agents/glossary.md): 查询 Managed Agents 的常用中英文术语、简短定义与详细说明。
