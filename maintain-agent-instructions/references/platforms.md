# 客户端与设备

## Skill 安装

保留 `maintain-agent-instructions` 整个目录和内部结构。以下路径用的是目标设备当前用户的家目录。同一个客户端只需一处安装。

| 客户端 | 常用用户级 Skill 目录 |
| --- | --- |
| Codex | `~/.agents/skills/`。Codex 用户配置目录下的个人 Skill 也可按该版本惯例管理。 |
| Claude Code | `~/.claude/skills/`。个人 Skill 可用 `/maintain-agent-instructions` 调用。 |
| Gemini CLI | `~/.gemini/skills/` 或 `~/.agents/skills/`。可用 `/skills list` 查看。 |

macOS 和 Linux 的 `~` 是用户主目录。Windows 对应 `%USERPROFILE%`，PowerShell 中可用 `$env:USERPROFILE`。WSL 及远程代理用实际运行助手的环境路径。Codex 可用 `$maintain-agent-instructions` 显式调用。

[Codex Skill 文档](https://learn.chatgpt.com/docs/build-skills) · [Claude Code Skill 文档](https://code.claude.com/docs/en/skills) · [Gemini CLI Skill 文档](https://geminicli.com/docs/cli/skills/)

## 查找全局规则

这些是默认入口。动手前核对目标机上的覆盖项、实际助手实例和版本支持。

| 助手 | 用户级规则 |
| --- | --- |
| Codex | `$CODEX_HOME/AGENTS.md`，默认 `~/.codex/AGENTS.md`。有效的 `AGENTS.override.md` 优先。 |
| Claude Code | `~/.claude/CLAUDE.md`，以实际 `CLAUDE_CONFIG_DIR` 为准。独立配置需要单独确认。 |
| Gemini CLI | `~/.gemini/GEMINI.md`。同一文件可能同时含助手保存的个人记忆。 |
| Antigravity / T3 Code | Antigravity 内核（`agy`）与 T3 Code 的 Antigravity 运行时通常读取 `~/.gemini/config/GEMINI.md`；T3 Code 切到 Codex 运行时，会通过 `shadow` 软链复用 `~/.codex/AGENTS.md`。 |
| Zed Agent | `~/.config/zed/AGENTS.md`，Windows 通常是 `%APPDATA%/Zed/AGENTS.md`。Zed 内运行的外部助手使用自身入口。 |
| Copilot | `~/.copilot/copilot-instructions.md`。VS Code 的入口取决于所选助手运行时。 |
| Hermes Agent | 主实例全局沟通规则可放在 `~/.hermes/SOUL.md` 的附加块。自定义实例使用各自的 `HERMES_HOME`。保留现有身份设定。 |

T3 Code 等宿主中，先确认选用的运行时及环境，例如 Codex、Claude Code 或 Antigravity（注意核对 `~/.gemini/GEMINI.md` 与 `~/.gemini/config/GEMINI.md` 是否同时存在）。遇到 DeepSeek Harness 或 Magpie 管理的变体，可核对对应版本的文档和本机配置，避免沿用其他设备的默认路径。

[Codex 指令](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Claude Code 指令与记忆](https://code.claude.com/docs/en/memory) · [Gemini CLI 上下文](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md) · [Zed 指令](https://zed.dev/docs/ai/instructions) · [VS Code 指令](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) · [Hermes SOUL.md](https://hermes-agent.nousresearch.com/docs/guides/use-soul-with-hermes) · [Magpie Library](https://usemagpie.ai/docs/library)

## 用同步脚本核对

脚本只处理传入或探测到的 Markdown 文件。以下是在 Skill 目录内运行的示例，Windows 可将 `python3` 换成 `py -3`，路径用 PowerShell 的 `$env:USERPROFILE` 展开。

```sh
# 自动探测本机已安装客户端的标准入口并检查差异
python3 scripts/sync_rules.py assets/shared-rules.md --discover

# 或显式指定目标（加 --existing 可跳过本机未安装目录）
python3 scripts/sync_rules.py assets/shared-rules.md "$HOME/.codex/AGENTS.md" "$HOME/.claude/CLAUDE.md" --existing
```

检查结果为 0 表示一致，1 表示有差异，2 表示输入或文件错误。执行同一条命令并加 `--apply` 可在授权范围内写入。首次加入共享块前处理冲突的旧规则。脚本在目标不存在时可以创建文件，也可以更新已有块，保留块外内容。

## 复核参考

[Codex 自定义说明和定期检查建议](https://learn.chatgpt.com/docs/customization/overview#when-to-update-agents-md) · [中文共享指令模板](https://notes.psiqaq.cn/agents/prompt/agents) · [社区规则与预设](https://github.com/Small-tailqwq/codex-agents-lab)
