# Managed Agents 技能

在项目目录执行以下命令，即可安装或更新七牛云 Managed Agents（原 AgentAPI）技能。

> 若本地曾安装过旧版 `agentapi` 技能，请先执行 `npx skills remove agentapi`（全局安装则加 `-g`）移除旧技能，再安装 `managed-agents`，避免新旧两个技能同时生效。

```sh
npx skills add qiniu/skills --skill managed-agents
npx skills update managed-agents
```

编码助手可根据任务选择 Portal 或 API 接入方式，并确定运行时和执行环境。具体接口、示例和术语说明见七牛开发者中心。[使用指南](SKILL.md) · [文档索引](references/INDEX.md)

## 交流与反馈

使用微信扫描下方二维码，加入七牛云 Managed Agents 交流群，讨论接入问题或反馈建议。

<img src="assets/developer-community.jpg" alt="七牛云 Managed Agents 交流群入群二维码" width="200" />
