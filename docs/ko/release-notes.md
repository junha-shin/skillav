| [English](../en/release-notes.md) | **한국어** | [简体中文](../zh-CN/release-notes.md) | [日本語](../ja/release-notes.md) | [Español](../es/release-notes.md) | [Português (Brasil)](../pt-BR/release-notes.md) |
| :---: | :---: | :---: | :---: | :---: | :---: |

[홈](README.md) · [검토 지침](review-guide.md) · [검토 예시](reviews.md) · **릴리스 노트** · [라이선스](license.md)

# SkillAV v0.1.0 릴리스 노트

[SkillAV v0.1.0](https://github.com/junha-shin/skillav/releases/tag/v0.1.0)은 2026년 12월 28일에 공개한 첫 버전입니다. [설치 방법](README.md#skillav-설치하기)과 [가상 검토 사례 16개](reviews.md#판정과-설명을-확인하는-가상-사례-16개)를 함께 참고하세요.

## 주요 기능

- **파일 하나로 간편하게 시작하세요.** 새 스킬을 설치하기 전에 어떤 정보를 읽고, 변경하거나 외부로 보낼 수 있는지 AI 비서에게 검토를 요청하세요.
- **매월 초 모든 스킬을 다시 점검하세요.** [월간 점검 요청문](README.md#매월-초-전체-항목-재점검)을 사용하면 버전이 그대로인 스킬도 포함해 모든 스킬의 해당 항목을 최신 근거로 다시 확인합니다. 알림이나 예약 작업은 별도로 설정하세요.
- **점검 목록 개선**을 위해 기존 항목이 놓칠 수 있는 위험과 개선안을 제시합니다. 개선안을 채택할지는 사용자가 결정합니다.

## 설치 파일 선택

| 파일 | 사용 방법 |
| --- | --- |
| [skillav.zip](https://github.com/junha-shin/skillav/raw/refs/tags/v0.1.0/downloads/skillav.zip) | Claude와 ZIP 업로드를 지원하는 ChatGPT에서 사용합니다. Codex에서는 먼저 폴더의 압축을 풉니다. |
| [SKILL.md](https://github.com/junha-shin/skillav/blob/v0.1.0/skillav/SKILL.md) | Gemini나 스킬 편집기에서 사용할 때 **Download raw file**을 선택해 파일 하나만 받습니다. |
| [SHA256SUMS](https://github.com/junha-shin/skillav/blob/v0.1.0/downloads/SHA256SUMS) | 내려받은 파일의 SHA-256 해시를 같은 파일명의 값과 비교합니다. |

설치용 ZIP에는 `skillav/SKILL.md`만 들어 있습니다. 릴리스 페이지의 **Source code** 압축 파일에는 문서와 예시를 포함한 전체 프로젝트가 들어 있습니다.

## 검증 범위

SkillAV는 Markdown 파일 하나로 구성되며 실행 스크립트가 없습니다. 검토 결과와 조치를 제안하지만 안전을 보장하거나 설치를 직접 차단하거나 정기 점검을 자체적으로 예약하지 않습니다. 검토 보고서는 영어로 작성됩니다.

가상 사례는 기대하는 판정을 설명합니다. 실제 위협 탐지율을 측정한 결과는 없습니다. 설치 안내는 각 서비스의 공식 문서를 기준으로 작성했으며, 이 버전을 공개할 때 실제 플랫폼별 설치 테스트는 진행하지 않았습니다.

[MIT 라이선스 한국어 참고 번역](license.md)

---

[← 검토 예시](reviews.md) · [라이선스 →](license.md)
