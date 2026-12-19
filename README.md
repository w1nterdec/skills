<div align="center">

# skills · Agent Skills

**把工作流程沉淀成可复用的纪律，而不是每次重新交代。**

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-open_standard-2f7fb8)](https://agentskills.io/specification)
[![License](https://img.shields.io/badge/License-MIT-5aa9d6)](LICENSE)
[![Skills](https://img.shields.io/badge/Skills-4-8fc7e8)](#目录)

闭环迭代 · 审计 · 质检 · 交付

[目录](#目录) · [安装](#安装) · [展望](#展望) · [License](#license)

</div>

---

这是我日常与 AI agent 协作时沉淀的 **Agent Skills** 集合，遵循 [agentskills.io](https://agentskills.io/specification) 开放标准，同一份 skill 文件夹可在 Muse、Hermes、Claude Code、Codex 等支持该标准的 agent 间直接迁移。每个 skill 都来自一次真实的失败或返工，写的是**纪律**而不是技巧：先定案、再审计、后改进；证据先于结论；不凑数、不护短。

> 方向：让个人 agent 从「推信息」走向「真正跑事情」——流程先行，工具随后，数据留在自己的设备上。

## 目录

| Skill | 用途 | 触发场景 |
| --- | --- | --- |
| [closed-loop-iteration](skills/closed-loop-iteration/) | 提问定案 → 审计方案 → 审计后改进，至少三轮；含多 agent 辩论与站点质检变体、链接/Feed 检查脚本 | 优化迭代、质检、审计方案、辩论 |
| [browser-verification-blocks](skills/browser-verification-blocks/) | 浏览器任务被人机验证拦下时停手交接，不反复重试 | 验证码、人机验证、浏览器卡住 |
| [deliver-copyable-links-and-qr-codes](skills/deliver-copyable-links-and-qr-codes/) | 链接以可复制纯文本交付，QR 码方形且解码验证后才发 | 发链接、二维码、导入配置 |
| [verify-service-recommendations](skills/verify-service-recommendations/) | 推荐服务前先打开链接、查日期证据与兼容性，不拿榜单凑数 | 推荐、哪家好、靠谱吗 |

## 安装

用 skills CLI 安装（支持 75+ agent）：

```bash
npx skills add w1nterdec/skills
# 只装一个：
npx skills add w1nterdec/skills --skill closed-loop-iteration
```

手动安装：把 `skills/<name>/` 整个文件夹复制到你的 agent 的 skills 目录即可，例如：

```bash
# Muse
cp -r skills/closed-loop-iteration ~/workspace/custom-skills/
# Hermes
cp -r skills/closed-loop-iteration ~/.hermes/skills/
# Claude Code
cp -r skills/closed-loop-iteration ~/.claude/skills/
```

每个 skill 的 `SKILL.md` 带标准 YAML frontmatter（`name` 与目录一致、`description` 只写触发条件）；`skill.yaml` 是 Muse 本地格式的兼容双写，其他 agent 可忽略。

## 展望

- 闭环迭代补评估测试：用压力场景验证 skill 真的改变 agent 行为，而不是写了个寂寞。
- 质检脚本继续扩：结构化数据解析、统计数字复算，服务博客与主页的定期维护自动化。
- 新 skill 只在真实失败出现时新增——没有返工，就没有新纪律。

## License

[MIT](LICENSE)
