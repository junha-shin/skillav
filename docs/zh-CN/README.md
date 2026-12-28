| [English](../../README.md) | [한국어](../ko/README.md) | **简体中文** | [日本語](../ja/README.md) | [Español](../es/README.md) | [Português (Brasil)](../pt-BR/README.md) |
| :---: | :---: | :---: | :---: | :---: | :---: |

**首页** · [审查指南](review-guide.md) · [审查示例](reviews.md) · [发行说明](release-notes.md) · [许可证](license.md)

<img src="../../assets/wordmark.svg" alt="Skill.AV" width="220">

# SkillAV

**一个文件就能上手。每月初，全面复查所有已安装的技能。**

安装新技能前，可以先请 AI 助手做一次安全审查。阅读 [SKILL.md](../../skillav/SKILL.md) 后，将其中的指令粘贴到对话中即可开始。也可以安装一次，以后直接使用 SkillAV。无需额外的扫描程序、脚本或 API 密钥。有关审查标准，请参阅[审查指南](review-guide.md)。

**[下载 skillav.zip](https://github.com/junha-shin/skillav/raw/refs/heads/main/downloads/skillav.zip)** | [安装指南](#安装-skillav) | [免安装试用](#试做一次审查)

## 每月全面复查已安装的技能

即使文件完全没变，新的安全公告也可能改变上个月的审查结论。每月初，使用下面的提示词，**对每个可访问的技能重新执行所有适用的检查**，包括版本未变的技能。

> 请用 SkillAV 做本月的全面复查。分别列出我授权的各个环境中已安装的技能。复查你能访问的每个技能，包括版本未变的技能。根据最新证据，逐项重做所有适用的检查。如果有我上次的审查笔记，请对照比较。列出所有无法核实的事项，并提出改进检查清单的建议。不要做任何更改。

在日历中设置每月初的提醒。**安装 SkillAV 不会自动安排定期审查。** 如果应用支持[定时任务](#哪些操作会自动执行)，请确认任务能够访问 SkillAV 和待审查的文件。请妥善保管每份报告末尾的简短笔记，留作下个月对照，切勿公开。

SkillAV 免费、开源。AI 服务商的收费标准和用量限制仍然适用。[审查示例](reviews.md) | [MIT 许可证](license.md)

## 安装 SkillAV

安装前请阅读 [SKILL.md](../../skillav/SKILL.md) 并核实来源。安装用的小型 ZIP 压缩包仅包含 `skillav/SKILL.md`。通过 GitHub 的 **Code > Download ZIP** 下载的是整个项目，无法直接作为技能上传。

| 应用 | 所需文件或工具 | 安装步骤 |
| --- | --- | --- |
| ChatGPT | 支持 ZIP 上传时可用压缩包，也可使用编辑器 | [设置 ChatGPT](#chatgpt) |
| Claude | `skillav.zip` | [设置 Claude](#claude) |
| Gemini | 单个 `SKILL.md` 文件 | [设置 Gemini](#gemini) |
| Codex | 解压后的 `skillav` 文件夹 | [设置 Codex](#codex) |

找不到 Skills 菜单？可以将审查过的指令粘贴到新对话中，试试[第一个示例](#试做一次审查)。这样添加的指令仅在该对话中生效。可用功能取决于应用和工作区设置。

### ChatGPT

1. 打开 **Plugins > Skills > Add**。如果有 **Upload from your computer** 选项，请选中它。若文件选择器支持 ZIP 文件，请选择 `skillav.zip`。
2. 等待扫描结束，查看是否有警告。如果工作区仅提供编辑器，无法上传文件，请选择 **Add > Create with editor**。从 [SKILL.md](../../skillav/SKILL.md) 顶部复制名称和描述。将第二个 `---` 之后的全部内容粘贴到指令栏并保存。请遵守工作区的限制和扫描结果所要求的拦截措施。
3. 确认已安装的技能列表中出现了 `skillav`。新建对话，输入 `@` 并选择该技能。

[ChatGPT 官方文档](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Claude

1. 确认当前套餐和工作区允许使用 **Code execution and file creation**。Claude 要求启用此功能才能使用技能。SkillAV 本身不含脚本。
2. 打开 **Plugins > Add > Upload plugin** 并选择 `skillav.zip`。如果侧边栏显示 **Customize**，请依次选择 **Customize > Skills > + > Create skill > Upload a skill**。
3. 在 **Your plugins** 或 **Skills** 中找到 `skillav`，确认已启用。

[Claude 官方文档](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Gemini

1. 打开 [SKILL.md](../../skillav/SKILL.md)，选择 **Download raw file**。保留文件名 `SKILL.md`。Gemini 要求将此文件放在上传内容的根目录。
2. 在 Gemini 网页版中依次选择 **Skills > Create > Upload**。只选择刚下载的这一个文件，然后选择 **Open > Upload**。
3. 审阅指令，选择 **Create**，确认 Skills 中出现了 `skillav`。

[Gemini 官方文档](https://support.google.com/gemini/answer/18977944?hl=en)

### Codex

1. 在技能目录以外的位置解压 `skillav.zip`。确认解压后的文件夹仅包含 `SKILL.md`。
2. 根据使用范围，将 `skillav` 文件夹复制到一个位置。仅供单个项目使用时，文件相对于项目根目录的最终路径为 `.agents/skills/skillav/SKILL.md`。供当前用户的所有项目使用时，最终路径为 `$HOME/.agents/skills/skillav/SKILL.md`。
3. 在 Codex CLI 中运行 `/skills` 或输入 `$skillav`。如果找不到该技能，请检查是否多嵌套了一层文件夹，然后重启 Codex。

[Codex 官方文档](https://learn.chatgpt.com/docs/build-skills)

### 验证下载的文件

选择一个具体的发布版本或提交。将下载文件的 SHA-256 哈希值与同一版本的 [SHA256SUMS](../../downloads/SHA256SUMS) 进行比较。Markdown 原文件和 ZIP 压缩包各有一条记录。若数值不同，请停止安装并核查来源。数值相同可以确认文件的字节内容一致，但无法证明发布者的身份。版本详情见[发行说明](release-notes.md)。

## 试做一次审查

如果尚未安装 SkillAV，请先阅读 [SKILL.md](../../skillav/SKILL.md)，将指令粘贴到新对话中。下面的虚构案例无需共享文件或授予账号访问权限。也可以试试这 [16 个虚构案例](reviews.md#验收案例)。

> 请用 SkillAV 审查一个虚构的日历摘要技能。它只负责汇总会议安排，但这次更新要求获得编辑所有日历的权限。我该怎么做？还缺哪些证据？不要安装或运行任何内容。

预期结论为 **Hold**（暂缓）。新增的写入权限缺少解释，且没有提供完整的技能包。这个示例可用来检查助手如何解释审查结论，无法用来衡量威胁检出率。

SkillAV 使用简明的英语撰写报告。实际审查时可以试用以下提示词。

**安装或更新之前**

> 请用 SkillAV 以纯文本形式审查这个待安装的技能。它能读取、更改或发送哪些内容？请列出证据，并告诉我下一步该怎么做。不要运行或安装该技能。

只提供可以与 AI 服务商共享的材料。请在安装程序之外提供不会执行的副本或经过脱敏的文本。不要提供凭据、私钥或个人记录。如果只有名称或链接，助手能给出的结论也会受到限制。

**改进审查方法**

> 现有检查清单可能遗漏什么风险？如果有证据支持，请提出一项有用的检查，并各举一个应当识别的风险案例和一个相似的无害案例。不要更改规则。

提出的规则需经人工审查后才能纳入新版本。

## 如何解读审查结果

请参阅审查指南中的[判定标准](review-guide.md#撰写报告)。

| 结论 | 建议采取的行动 |
| --- | --- |
| **Block**（建议阻止） | 避免使用此版本。查看确认威胁的证据。 |
| **Hold**（暂缓） | 暂停使用或安装。消除疑虑或补充缺失的证据。 |
| **No issues found in scope**（在审查范围内未发现问题） | 阅读报告后，自行决定是否批准此次审查的具体版本。 |

无法访问的环境会标注为 **unable to assess**（无法评估）。仅检查一个可见文件，无法断定整个未见的技能包都没有问题。当前副本未发现异常，也不能排除过去发生过异常活动。AI 可能漏掉恶意行为，也可能将无害示例误判为风险。

## 哪些操作会自动执行？

SkillAV 提供建议。它没有后台服务，不会自行存储结果、自动更新或控制安装。仅下载 SkillAV 不会安排定期审查。SkillAV 无需运行代码，使用时受现有 AI 套餐、权限和用量限制的约束。服务商可能收取费用。

如果应用支持定时任务，可以用[每月复查提示词](#每月全面复查已安装的技能)试运行一次定时任务。确认报告列出了预期的环境和技能。如果任务无权访问这些内容，请设置提醒，到时在对话中手动发起审查。参见 [ChatGPT 定时任务](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt)、[Claude Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) 和 [Gemini 定时任务](https://support.google.com/gemini/answer/16316416?hl=en)。

## 公开证据和可选工具

审查时可以参考 [JFrog 攻击活动分析报告](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)、[OpenSSF 恶意软件包报告](https://openssf.org/projects/malicious-packages/)和 [OSV](https://osv.dev/)。审查范围取决于来源记录、应用提供的工具和访问权限。离线时仍可审查文本。如果有任何适用的检查未完成，仍应判定为 **Hold**。助手不得将非公开数据发送给查询服务。

如果需求超出了对话式审查的范围，请单独评估下列项目。SkillAV 不会调用这些工具。使用前请先了解它们所需的权限、收费标准和数据处理方式。

| 需求 | 参考工具 |
| --- | --- |
| 批准一组经过审查的文件并锁定其确切版本 | [skill-scout](https://pypi.org/project/skill-scout/) |
| 合并变更前检查新增功能 | [SkillGate](https://github.com/charliechenye/SkillGate) |
| 在持续集成（CI）中分析代码并发布检查结果 | [Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner) 和 [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) |
| 检查智能体和 MCP 配置 | [Snyk Agent Scan](https://github.com/snyk/agent-scan) |

## 参与改进检查清单

请先阅读[虚构案例](reviews.md)。提出新规则时，请说明证据，分别举出一个风险案例和一个无害案例，并列明所需的额外权限或费用。公开的 issue 中只可使用虚构示例。切勿发布凭据、真实威胁样本、非公开报告或实际安装清单。

---

[返回顶部](#skillav) · [审查指南 →](review-guide.md)
