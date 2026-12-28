<img src="assets/wordmark.svg" alt="Skill.AV" width="220">

# SkillAV

**Should I still trust the skills I installed last month?**

SkillAV helps your AI assistant review a skill before you install it, recheck skills you already use, and suggest ways to improve the review. An unchanged skill can deserve a different decision when a new advisory comes out.

SkillAV is free and open source. Its only file is a readable Markdown document. It needs no separate scanner, API key or background service. Your AI provider's plan and usage limits still apply.

**[Download skillav.zip](https://github.com/junha-shin/skillav/raw/refs/heads/main/downloads/skillav.zip)** | [Read SKILL.md](skillav/SKILL.md) | [Example reviews](examples/reviews.md) | [MIT license](LICENSE)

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

Pick a specific release or commit. Compare the SHA-256 of your download with [SHA256SUMS](downloads/SHA256SUMS) from the same revision. The two entries cover the raw Markdown file and the ZIP separately. If the values differ, stop and check the source. A match confirms the bytes, but cannot establish who published them.

## Try a review

Start with this fictional case. It needs no private files or account access.

> Use SkillAV to review a fictional calendar summary skill. Its only job is to summarize meetings. An update now requests permission to edit every calendar. What should I do, and what evidence is missing? Do not install or run anything.

Expect **Hold**. The new write permission needs an explanation, and the full package is missing. This example checks how the assistant explains a decision. It cannot measure how often it detects threats.

SkillAV writes reports in plain English. Try these prompts for real reviews.

**Before you install or update**

> Use SkillAV to review this proposed skill as text. What could it read, change or send? Show the evidence and tell me what to do next. Do not run or install it.

Supply only material you can share with your AI provider. Use an inert copy or redacted text, outside the host's installer. Skip credentials, private keys and personal records. If you only have a name or a link, expect a limited answer.

**Once a month**

> Use SkillAV to recheck all installed skills you can access in the environments I authorize. Include unchanged versions. Compare with my last note, check current advisories where permitted, and list anything you could not verify. Review the checklist too. Make no changes.

Keep the short note from the end of each report privately. Paste it next time. Even if the files have not changed, a newly disclosed problem in a dependency can change the decision.

**Improve the review itself**

> What risk could the current checklist miss? Suggest one useful check if the evidence supports it. Give an example it should catch and a similar harmless case. Do not change the rules.

A proposed rule stays a proposal. A human reviews it before it becomes part of a new version.

## How to read a result

| Decision | What to do |
| --- | --- |
| **Block** | Avoid using this version. Review the evidence of a confirmed threat. |
| **Hold** | Pause. Resolve a concern or supply the missing evidence. |
| **No issues found in scope** | Read the report and decide whether to approve this exact version. |

An inaccessible environment is **unable to assess**. A scan of one visible file cannot clear an entire unseen package. A clean copy today cannot rule out earlier activity. AI can miss malicious behavior or flag harmless examples.

## What runs automatically?

SkillAV makes recommendations. It has no background service, storage, automatic updates or installation controls. Downloading it does not schedule reviews. Its code-free design works within your existing AI plan, permissions and usage limits. Your provider may charge for access.

Use a recurring calendar reminder by default. If your host supports scheduling, try the monthly prompt once and check that the scheduled run can see both SkillAV and the intended files. If it cannot, use a reminder. See [ChatGPT tasks](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt), [Claude Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) and [Gemini schedules](https://support.google.com/gemini/answer/16316416?hl=en).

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
