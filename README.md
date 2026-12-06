# maintain-agent-instructions

跨设备、跨 AI 编码助手（Codex、Claude Code、Gemini CLI、Antigravity、T3 Code、Zed、Copilot、Hermes）的精简全局协作规则与同步工具。

## 一句话让 Agent 自动安装

在新设备上，把下面这句话直接发给任意 AI 助手（Codex / Claude Code / T3 Code / Antigravity 等）：

```text
请拉取公开仓库 https://github.com/akapril/maintain-agent-instructions 并按其中的 maintain-agent-instructions/SKILL.md 与 references/platforms.md，将 assets/shared-rules.md 同步到本机已安装的 AI 助手全局规则入口（注意同时检查 ~/.gemini/GEMINI.md 与 ~/.gemini/config/GEMINI.md），并把 maintain-agent-instructions 装入本地 Skill；然后检查本机是否安装了 magpie：若已安装，用 magpie library plugin import obra/superpowers 全局分发 superpowers，并仅启用 context7、deepwiki、fetch、magpie-web-search、magpie-memory（及 magpie-artifacts）核心 MCP；若未安装 magpie，则在当前助手安装 obra/superpowers 并配置 context7（https://mcp.context7.com/mcp）、deepwiki（https://mcp.deepwiki.com/mcp）与 fetch（uvx mcp-server-fetch）。完成后汇报实际改动与验证结果。
```

> 如果新设备启用了 Magpie 私有库同步，在开头加上“先让我输入凭证执行 `magpie github on github://akapril/<你的私有同步库>`，再……”即可。

## 目录结构

- `maintain-agent-instructions/SKILL.md`：评估、精简与跨端同步说明
- `maintain-agent-instructions/assets/shared-rules.md`：面向直接输出方案、减少冗长解释的共享全局规则模板
- `maintain-agent-instructions/references/platforms.md`：各客户端规则与 Skill 入口路径说明
- `maintain-agent-instructions/scripts/sync_rules.py`：仅更新 `<!-- shared-ai-rules:begin/end -->` 块的无损同步脚本

## 手动同步（备用）

```sh
git clone https://github.com/akapril/maintain-agent-instructions.git ~/.config/maintain-agent-instructions && \
python3 ~/.config/maintain-agent-instructions/maintain-agent-instructions/scripts/sync_rules.py --apply \
  ~/.config/maintain-agent-instructions/maintain-agent-instructions/assets/shared-rules.md \
  "$HOME/.codex/AGENTS.md" \
  "$HOME/.claude/CLAUDE.md" \
  "$HOME/.gemini/GEMINI.md" \
  "$HOME/.gemini/config/GEMINI.md"
```
