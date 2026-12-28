| [English](../en/release-notes.md) | [한국어](../ko/release-notes.md) | **简体中文** | [日本語](../ja/release-notes.md) | [Español](../es/release-notes.md) | [Português (Brasil)](../pt-BR/release-notes.md) |
| :---: | :---: | :---: | :---: | :---: | :---: |

[首页](README.md) · [审查指南](review-guide.md) · [审查示例](reviews.md) · **发行说明** · [许可证](license.md)

# SkillAV v0.1.0 发行说明

[SkillAV v0.1.0](https://github.com/junha-shin/skillav/releases/tag/v0.1.0) 是首个版本，发布于 2026 年 12 月 28 日。请参阅[安装指南](README.md#安装-skillav)和 [16 个虚构案例](reviews.md#验收案例)。

## 主要功能

- **一个文件就能上手。** 安装新技能前，请 AI 助手检查该技能能读取、更改或发送哪些内容。
- **每月初全面复查所有已安装的技能。** 使用[每月复查提示词](README.md#每月全面复查已安装的技能)，根据最新证据逐项重做所有适用的检查，包括版本未变的技能。提醒或定时任务需另行设置。
- **改进检查清单。** 询问现有检查可能遗漏哪些风险。是否采纳改进建议由您决定。

## 选择下载文件

| 文件 | 使用方法 |
| --- | --- |
| [skillav.zip](https://github.com/junha-shin/skillav/raw/refs/tags/v0.1.0/downloads/skillav.zip) | 上传至 Claude 或支持 ZIP 上传的 ChatGPT。使用 Codex 时，请先解压文件夹。 |
| [SKILL.md](https://github.com/junha-shin/skillav/blob/v0.1.0/skillav/SKILL.md) | 如需在 Gemini 或技能编辑器中使用，请选择 **Download raw file** 下载单个文件。 |
| [SHA256SUMS](https://github.com/junha-shin/skillav/blob/v0.1.0/downloads/SHA256SUMS) | 将下载文件的 SHA-256 哈希值与同名文件对应的值进行比较。 |

安装用的 ZIP 压缩包仅包含 `skillav/SKILL.md`。GitHub 的 **Source code** 压缩包包含整个项目，包括文档和示例。

## 适用范围和局限

SkillAV 仅包含一个 Markdown 文件，没有可执行脚本。它用英语提供建议，无法保证安全、阻止安装或自行安排定期审查。

示例用于说明预期结论。尚未测量威胁检出率。安装指南依据各服务商的官方文档编写。此版本发布时，尚未在各平台上进行实际安装测试。

[MIT 许可证](license.md)

---

[← 审查示例](reviews.md) · [许可证 →](license.md)
