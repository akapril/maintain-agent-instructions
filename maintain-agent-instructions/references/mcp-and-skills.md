# 推荐的 MCP 与 Skill 精简组合

保持工具少而正交（全局不超过 3~5 个 MCP），避免挤占上下文或诱发模型冗余说明。

## 核心 MCP

| 作用 | 推荐项 | 说明 |
| --- | --- | --- |
| 最新框架/库文档 | `context7`（`https://mcp.context7.com/mcp`） | 防止接口幻觉，配合“核对一手资料”规则使用 |
| 开源仓库源码 | `deepwiki`（`https://mcp.deepwiki.com/mcp`） | 快速检索 GitHub 仓库结构与实现 |
| 网页正文抓取 | `fetch`（`uvx mcp-server-fetch`） | 读取指定文档或报错链接正文 |
| 联网搜索（按需 1 个） | `magpie-web-search` 或 `exa` | 仅保留一个搜索 MCP，不要同时叠多个同类搜索服务 |

### 避免全局挂载的重叠/高噪工具

- **原生 CLI 已有能力**：`sequential-thinking`、`git`、`filesystem`（直接用助手原生读写、终端与 `rg`/`git`/`gh`）。
- **按项目或调试期临时启用**：`playwright-mcp` / `chrome-devtools`（Web 联调二选一）、`postgres-mcp` / `sqlite-mcp`（数据库开发），以及特定设备工具（`windows`、`mobile` 等）。

## 推荐搭配 Skill

- **`maintain-agent-instructions`**：维护精简全局规则并跨客户端对齐。
- **`obra/superpowers`**：按需触发的工程化工作流（头脑风暴、分步计划、`git worktree` 隔离、TDD、子代理评审），适合复杂需求或重构；日常小改动保持直接动手。

## 若本机使用 Magpie

可通过 `magpie library` 统一分发上述核心 MCP 与 `magpie library plugin import obra/superpowers`，并用 `magpie github` / `magpie webdav` / `magpie backup` 做跨设备加密同步。
