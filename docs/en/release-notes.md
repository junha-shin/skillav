| **English** | [한국어](../ko/release-notes.md) | [简体中文](../zh-CN/release-notes.md) | [日本語](../ja/release-notes.md) | [Español](../es/release-notes.md) | [Português (Brasil)](../pt-BR/release-notes.md) |
| :---: | :---: | :---: | :---: | :---: | :---: |

[Home](../../README.md) · [Review guide](review-guide.md) · [Example reviews](../../examples/reviews.md) · **Release notes** · [License](license.md)

# SkillAV v0.1.0 release notes

[SkillAV v0.1.0](https://github.com/junha-shin/skillav/releases/tag/v0.1.0) is the first release, published on December 28, 2026. See the [installation guide](../../README.md#install-skillav) and [16 fictional cases](../../examples/reviews.md#acceptance-cases).

## Highlights

- **Start with one file.** Ask your AI assistant to check what a skill can read, change or send before you install it.
- **Recheck every installed skill at the start of each month.** Use the [monthly review prompt](../../README.md#monthly-review-of-all-installed-skills) to repeat all applicable checks with current evidence, even for unchanged versions. Set up a reminder or a scheduled task separately.
- **Improve the checklist.** Ask what the current checks might miss. You decide whether to adopt a proposed change.

## Choose a download

| File | How to use it |
| --- | --- |
| [skillav.zip](https://github.com/junha-shin/skillav/raw/refs/tags/v0.1.0/downloads/skillav.zip) | Upload it to Claude or to ChatGPT where ZIP uploads are available. For Codex, extract the folder first. |
| [SKILL.md](https://github.com/junha-shin/skillav/blob/v0.1.0/skillav/SKILL.md) | Select **Download raw file** for Gemini or a skill editor. |
| [SHA256SUMS](https://github.com/junha-shin/skillav/blob/v0.1.0/downloads/SHA256SUMS) | Compare the SHA-256 hash of your download with the entry for the same filename. |

The installation ZIP contains only `skillav/SKILL.md`. GitHub's **Source code** archives include the entire project, with documentation and examples.

## Scope and limitations

SkillAV contains one Markdown file and no executable scripts. It writes recommendations in English. It cannot guarantee safety, block installations or schedule reviews on its own.

The examples illustrate expected decisions. Detection rates have not been measured. The installation guide follows the providers' documentation. Live installation tests were pending when this version was released.

[MIT license](license.md)

---

[← Example reviews](../../examples/reviews.md) · [License →](license.md)
