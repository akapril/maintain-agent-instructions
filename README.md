# maintain-agent-instructions

跨设备、跨 AI 编码助手（Codex、Claude Code、Gemini CLI、Antigravity、T3 Code、Zed、Copilot、Hermes）的精简全局协作规则与同步工具。

## 一句话让 Agent 自动安装

在新设备上，把下面这句话直接发给任意 AI 助手（Codex / Claude Code / T3 Code / Antigravity 等）：

```text
请拉取公开仓库 https://github.com/akapril/maintain-agent-instructions 并按其中的 maintain-agent-instructions/SKILL.md 与 references/platforms.md，用 scripts/sync_rules.py --discover --apply 将 assets/shared-rules.md 同步到本机已安装的 AI 助手全局规则入口，并把 maintain-agent-instructions 装入本地 Skill；随后参考 references/mcp-and-skills.md 在当前助手安装 obra/superpowers，并配置 context7、deepwiki 与 fetch 三个基础 MCP（若已有则保留不重复）。完成后汇报实际改动与验证结果。
```

> 若该设备也使用 [Magpie](https://usemagpie.ai)，直接用 `magpie github on github://akapril/<私有同步库>` 或 `magpie restore` 同步 MCP、`superpowers` 与模型配置，再只执行全局规则同步即可。

## 目录结构

- `maintain-agent-instructions/SKILL.md`：评估、精简与跨端同步说明
- `maintain-agent-instructions/assets/shared-rules.md`：面向直接输出方案、减少冗长解释的共享全局规则模板
- `maintain-agent-instructions/references/platforms.md`：各客户端规则与 Skill 入口路径说明（含 Antigravity / T3 Code）
- `maintain-agent-instructions/references/mcp-and-skills.md`：精简核心 MCP 与 `superpowers` 推荐组合
- `maintain-agent-instructions/scripts/sync_rules.py`：仅更新 `<!-- shared-ai-rules:begin/end -->` 块的无损同步脚本（支持 `--discover` 与 `--existing`）

## 手动同步（备用）

```sh
git clone https://github.com/akapril/maintain-agent-instructions.git ~/.config/maintain-agent-instructions && \
python3 ~/.config/maintain-agent-instructions/maintain-agent-instructions/scripts/sync_rules.py \
  ~/.config/maintain-agent-instructions/maintain-agent-instructions/assets/shared-rules.md \
  --discover --apply
```
