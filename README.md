# skills

[![skills.sh](https://skills.sh/b/w1nterdec/skills)](https://skills.sh/w1nterdec/skills)

Agent Skills 集合，遵循 [agentskills.io](https://agentskills.io/specification) 开放标准，同一份文件夹可在 Muse、Hermes、Claude Code、Codex 间迁移——把协作纪律沉淀成可复用的流程，让个人 agent 从推信息走向真正跑事情。

## Quick Start

```bash
# 全装
npx skills add w1nterdec/skills

# 只装一个
npx skills add w1nterdec/skills --skill closed-loop-iteration

# 免安装试跑（不写入任何目录）
npx skills use w1nterdec/skills@closed-loop-iteration
```

## 目录

### 流程纪律

- **[closed-loop-iteration](skills/closed-loop-iteration/SKILL.md)** — 提问定案 → 审计方案 → 审计后改进，至少三轮往回推；含多 agent 立场辩论、红队与监督、站点质检变体和链接/Feed 检查脚本。触发：你说「闭环迭代」「辩论」「审计方案」「质检」或安排多轮优化时。

### 交付与验证

- **[browser-verification-blocks](skills/browser-verification-blocks/SKILL.md)** — 浏览器任务被人机验证拦下时停手交接，不反复重试、不换方式绕。触发：你说「验证码」「人机验证」「浏览器卡住了」，或任务停在验证页时。
- **[deliver-copyable-links-and-qr-codes](skills/deliver-copyable-links-and-qr-codes/SKILL.md)** — 链接以可复制纯文本写进正文交付，QR 码方形原图且解码验证后才发。触发：你说「把链接发我」「要二维码」，或上次交付的链接/二维码导入失败时。
- **[verify-service-recommendations](skills/verify-service-recommendations/SKILL.md)** — 推荐服务前先打开链接实测、查带日期的证据与客户端兼容性，不拿榜单凑数、不信自称年份。触发：你问「推荐」「哪家好」「靠谱吗」时。

### Agent 运维

- **[soul-repo-init](skills/soul-repo-init/SKILL.md)** — 读取并 init 一个 agent 的 soul/备份仓库：只读梳理结构、诊断 SOUL 缺什么、备升级稿与恢复清单；个人档案只确认存在不读内容，推送覆盖远程前先确认。触发：你说「读 soul」「init soul」「灵魂仓库」时。

<details>
<summary>手动安装（不用 CLI）</summary>

把 `skills/<name>/` 整个文件夹复制到对应 agent 的 skills 目录：

| Agent | 路径 |
| --- | --- |
| Muse | `~/workspace/custom-skills/<name>/` |
| Hermes | `~/.hermes/skills/<name>/` |
| Claude Code | `~/.claude/skills/<name>/` |

每个 skill 的 `SKILL.md` 带标准 YAML frontmatter（`name` 与目录一致、`description` 只写触发条件）；`skill.yaml` 是 Muse 本地格式的兼容双写，其他 agent 可忽略。

</details>

## License

[MIT](LICENSE)
