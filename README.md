| **English** | [한국어](docs/ko/README.md) | [简体中文](docs/zh-CN/README.md) | [日本語](docs/ja/README.md) | [Español](docs/es/README.md) | [Português (Brasil)](docs/pt-BR/README.md) |
| :---: | :---: | :---: | :---: | :---: | :---: |

**Home** · [Review guide](docs/en/review-guide.md) · [Example reviews](examples/reviews.md) · [Release notes](docs/en/release-notes.md) · [License](docs/en/license.md)

<img src="assets/wordmark.svg" alt="Skill.AV" width="220">

# SkillAV

**Start with one file. Recheck every installed skill at the start of each month.**

Ask your AI assistant to review a skill before you install it. Read [SKILL.md](skillav/SKILL.md), then paste the instructions into a chat or install SkillAV once. No separate scanner, scripts or API key required. See the [review guide](docs/en/review-guide.md) for the criteria.

**[Download skillav.zip](https://github.com/junha-shin/skillav/raw/refs/heads/main/downloads/skillav.zip)** | [Installation guide](#install-skillav) | [Try it without installing](#try-a-review)

## Monthly review of all installed skills

A new security advisory can change last month's decision even if the files are identical. At the start of each month, use this prompt to repeat **every applicable check for every accessible skill**, including unchanged versions.

> Use SkillAV for a full monthly review. List the installed skills in each environment I authorize. Review every skill you can access, including unchanged versions. Repeat all applicable checks with current evidence. Compare with my last note if available. List anything you could not verify and suggest improvements to the checklist. Make no changes.

Set a calendar reminder for the start of each month. **Installing SkillAV does not schedule reviews.** If your app supports [scheduled tasks](#what-runs-automatically), check that the task can access the skill and the files. Save the short note at the end of each report privately for next month.

SkillAV is free and open source. Your AI provider's fees and usage limits still apply. [Example reviews](examples/reviews.md) | [MIT license](docs/en/license.md)

## Install SkillAV

Read [SKILL.md](skillav/SKILL.md) and verify the source before installing it. The small ZIP contains only `skillav/SKILL.md`. GitHub's **Code > Download ZIP** includes the whole project and will not work as a skill upload.

| App | What to use | Where to start |
| --- | --- | --- |
| ChatGPT | ZIP if supported, or the editor | [ChatGPT setup](#chatgpt) |
| Claude | `skillav.zip` | [Claude setup](#claude) |
| Gemini | The single `SKILL.md` file | [Gemini setup](#gemini) |
| Codex | The extracted `skillav` folder | [Codex setup](#codex) |

No Skills menu? You can paste the reviewed instructions into a new chat and use the [first example](#try-a-review). They apply to that conversation. Available features depend on your app and workspace settings.

### ChatGPT

1. Open **Plugins > Skills > Add**. Choose **Upload from your computer** if available. Select `skillav.zip` if the file picker accepts ZIP files.
2. Wait for the scan and review any warnings. If your workspace offers the editor instead of file uploads, select **Add > Create with editor**. Copy the name and description from the top of [SKILL.md](skillav/SKILL.md). Paste everything after the second `---` into the instructions and save. Respect any workspace restrictions or blocked results.
3. Check that `skillav` appears in your installed skills. In a new chat, type `@` and select it.

[ChatGPT documentation](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Claude

1. Check that your plan and workspace allow **Code execution and file creation**. Claude requires this feature for skills. SkillAV itself contains no scripts.
2. Open **Plugins > Add > Upload plugin** and select `skillav.zip`. If the sidebar shows **Customize**, use **Customize > Skills > + > Create skill > Upload a skill**.
3. Find `skillav` under **Your plugins** or **Skills** and check that it is enabled.

[Claude documentation](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Gemini

1. Open [SKILL.md](skillav/SKILL.md) and select **Download raw file**. Keep the filename `SKILL.md`. Gemini expects the file at the top level of the upload.
2. On the Gemini web app, select **Skills > Create > Upload**. Select the single file, then **Open > Upload**.
3. Review the instructions, select **Create**, and check that `skillav` appears in Skills.

[Gemini documentation](https://support.google.com/gemini/answer/18977944?hl=en)

### Codex

1. Extract `skillav.zip` outside your skills directory. Verify that the extracted folder contains only `SKILL.md`.
2. Copy the `skillav` folder to one location. For one project, the final path is `.agents/skills/skillav/SKILL.md` under the project root. For your user account, it is `$HOME/.agents/skills/skillav/SKILL.md`.
3. In Codex CLI, run `/skills` or type `$skillav`. If the skill is missing, check for an extra folder level and restart Codex.

[Codex documentation](https://learn.chatgpt.com/docs/build-skills)

### Verify a download

Pick a specific release or commit. Compare the SHA-256 of your download with [SHA256SUMS](downloads/SHA256SUMS) from the same revision. The two entries cover the raw Markdown file and the ZIP separately. If the values differ, stop and check the source. A match confirms the bytes, but cannot establish who published them. See the [release notes](docs/en/release-notes.md) for version details.

## Try a review

If you have not installed SkillAV, read [SKILL.md](skillav/SKILL.md) and paste the instructions into a new chat first. Try this fictional case without sharing files or granting account access. You can also try the [16 fictional cases](examples/reviews.md#acceptance-cases).

> Use SkillAV to review a fictional calendar summary skill. Its only job is to summarize meetings. An update now requests permission to edit every calendar. What should I do, and what evidence is missing? Do not install or run anything.

Expect **Hold**. The new write permission needs an explanation, and the full package is missing. This example checks how the assistant explains a decision. It cannot measure how often it detects threats.

SkillAV writes reports in plain English. Try these prompts for real reviews.

**Before you install or update**

> Use SkillAV to review this proposed skill as text. What could it read, change or send? Show the evidence and tell me what to do next. Do not run or install it.

Supply only material you can share with your AI provider. Use an inert copy or redacted text, outside the host's installer. Skip credentials, private keys and personal records. If you only have a name or a link, expect a limited answer.

**Improve the review itself**

> What risk could the current checklist miss? Suggest one useful check if the evidence supports it. Give an example it should catch and a similar harmless case. Do not change the rules.

A proposed rule stays a proposal. A human reviews it before it becomes part of a new version.

## How to read a result

See the [decision criteria](docs/en/review-guide.md#report) in the review guide.

| Decision | What to do |
| --- | --- |
| **Block** | Avoid using this version. Review the evidence of a confirmed threat. |
| **Hold** | Pause. Resolve a concern or supply the missing evidence. |
| **No issues found in scope** | Read the report and decide whether to approve this exact version. |

An inaccessible environment is **unable to assess**. A scan of one visible file cannot clear an entire unseen package. A clean copy today cannot rule out earlier activity. AI can miss malicious behavior or flag harmless examples.

## What runs automatically?

SkillAV makes recommendations. It has no background service, storage, automatic updates or installation controls. Downloading it does not schedule reviews. Its code-free design works within your existing AI plan, permissions and usage limits. Your provider may charge for access.

If your app supports scheduling, try the [monthly review prompt](#monthly-review-of-all-installed-skills) once as a scheduled task. Confirm that the report lists the expected environments and skills. If the task cannot access them, use a reminder and run the review in a chat. See [ChatGPT tasks](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt), [Claude Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) and [Gemini schedules](https://support.google.com/gemini/answer/16316416?hl=en).

## Public evidence and optional tools

The review can use [JFrog's campaign report](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/), [OpenSSF malicious package reports](https://openssf.org/projects/malicious-packages/) and [OSV](https://osv.dev/). Coverage depends on source records, host tools and permission. Offline text review is useful. Missing applicable checks still mean **Hold**. The assistant must not send private data to a lookup service.

For needs beyond a chat review, evaluate these projects separately. SkillAV never invokes them. Check their permissions, pricing and data handling first.

| Need | Further reading |
| --- | --- |
| Approve and pin an exact file set | [skill-scout](https://pypi.org/project/skill-scout/) |
| Check new capabilities before merging a change | [SkillGate](https://github.com/charliechenye/SkillGate) |
| Analyze code and publish findings in CI | [Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner) and [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) |
| Inspect agent and MCP configurations | [Snyk Agent Scan](https://github.com/snyk/agent-scan) |

## Help improve the checks

Start with the [fictional cases](examples/reviews.md). For a proposed rule, describe the evidence, one risky case, one harmless case, and the extra access or cost. Use only synthetic examples in public issues. Never post credentials, live samples, private reports or real inventories.

---

[Back to top](#skillav) · [Review guide →](docs/en/review-guide.md)
