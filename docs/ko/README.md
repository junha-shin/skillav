| [English](../../README.md) | **한국어** | [简体中文](../zh-CN/README.md) | [日本語](../ja/README.md) | [Español](../es/README.md) | [Português (Brasil)](../pt-BR/README.md) |
| :---: | :---: | :---: | :---: | :---: | :---: |

**홈** · [검토 지침](review-guide.md) · [검토 예시](reviews.md) · [릴리스 노트](release-notes.md) · [라이선스](license.md)

<img src="../../assets/wordmark.svg" alt="Skill.AV" width="220">

# SkillAV

**파일 하나로 간편하게 시작하고, 매월 초 설치된 모든 스킬을 다시 점검하세요.**

새 스킬을 설치하기 전에 AI 비서에게 보안 검토를 요청해 보세요. [한국어 검토 지침](review-guide.md)에서 점검 기준을 확인하고 [영문 SKILL.md](../../skillav/SKILL.md)의 내용을 새 대화에 붙여 넣으면 바로 시작할 수 있습니다. 자주 쓴다면 SkillAV를 한 번 설치해 두세요. 별도 검사 프로그램이나 스크립트, API 키는 필요 없습니다.

**[skillav.zip 다운로드](https://github.com/junha-shin/skillav/raw/refs/heads/main/downloads/skillav.zip)** | [설치 방법](#skillav-설치하기) | [설치 없이 사용해 보기](#첫-검토-해보기)

## 매월 초 전체 항목 재점검

스킬 파일이 그대로여도 새 보안 권고가 나오면 지난달과 판단이 달라질 수 있습니다. **버전이 바뀌지 않은 스킬도 점검 대상입니다.** 매월 초 아래 요청문을 복사해 모든 스킬의 보안 점검 항목을 다시 확인해 보세요.

> SkillAV로 이번 달 전체 점검을 해 줘. 내가 허용한 환경마다 설치된 스킬 목록을 확인하고, 접근할 수 있는 모든 스킬을 다시 검토해 줘. 버전이 그대로인 스킬도 포함하고, 각 스킬에 해당하는 모든 항목을 최신 근거로 다시 확인해 줘. 지난번 메모가 있으면 비교해 줘. 확인하지 못한 항목을 밝히고 점검 목록에서 개선할 점도 제안해 줘. 아무것도 변경하지 마.

매월 초에 알림이 오도록 캘린더에 등록해 두세요. **SkillAV를 설치해도 정기 점검이 자동으로 예약되지는 않습니다.** 앱에서 [예약 실행](#어떤-작업이-자동으로-이루어지나요)을 지원하면 예약된 작업이 SkillAV와 검토 대상 파일에 접근할 수 있는지 확인하세요. 보고서 끝의 짧은 메모는 다음 달에 비교할 수 있도록 비공개로 보관하세요.

SkillAV는 무료 오픈 소스입니다. 사용 중인 AI 서비스의 요금과 사용량 제한은 그대로 적용됩니다. [검토 예시](reviews.md) | [MIT 라이선스](license.md)

## SkillAV 설치하기

설치 전에는 [영문 SKILL.md](../../skillav/SKILL.md)를 읽고 출처를 확인하세요. 한국어 문서는 참고용입니다. 설치용 ZIP에는 `skillav/SKILL.md` 하나만 들어 있습니다. GitHub의 **Code > Download ZIP**으로 받는 파일은 프로젝트 전체를 담고 있어 스킬 설치용으로 사용할 수 없습니다.

| 앱 | 준비할 파일 또는 폴더 | 설치 방법 |
| --- | --- | --- |
| ChatGPT | 지원되는 경우 `skillav.zip` 또는 편집기 | [ChatGPT 설치 안내](#chatgpt) |
| Claude | `skillav.zip` | [Claude 설치 안내](#claude) |
| Gemini | `SKILL.md` 파일 하나 | [Gemini 설치 안내](#gemini) |
| Codex | 압축을 푼 `skillav` 폴더 | [Codex 설치 안내](#codex) |

Skills 메뉴가 보이지 않으면 검토를 마친 지침을 새 대화에 붙여 넣고 [첫 검토 예시](#첫-검토-해보기)를 시도해 보세요. 이 방법으로 추가한 지침은 해당 대화에서만 적용됩니다. 사용 가능한 기능은 앱과 워크스페이스 설정에 따라 다릅니다.

### ChatGPT

1. **Plugins > Skills > Add**를 엽니다. **Upload from your computer**가 보이고 파일 선택 창에서 ZIP을 지원하면 `skillav.zip`을 선택합니다.
2. 검사가 끝나면 경고가 있는지 확인합니다. 워크스페이스에서 파일 업로드 대신 편집기를 제공하는 경우 **Add > Create with editor**를 선택합니다. [SKILL.md](../../skillav/SKILL.md) 맨 위의 `name`과 `description` 값을 각각 이름과 설명에 입력합니다. 두 번째 `---` 다음에 나오는 내용 전체를 지침란에 붙여 넣고 저장합니다. 워크스페이스의 제한이나 검사 결과에 따른 차단 조치를 준수하세요.
3. 설치된 스킬 목록에 `skillav`가 있는지 확인합니다. 새 대화에서 `@`를 입력한 뒤 해당 스킬을 선택합니다.

[ChatGPT 공식 문서](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Claude

1. 사용 중인 요금제와 워크스페이스에서 **Code execution and file creation**을 허용하는지 확인합니다. SkillAV 자체에는 스크립트가 없지만, Claude에서 스킬을 사용하려면 이 기능이 필요합니다.
2. **Plugins > Add > Upload plugin**에서 `skillav.zip`을 선택합니다. 사이드바에 **Customize**가 보인다면 **Customize > Skills > + > Create skill > Upload a skill**로 이동합니다.
3. **Your plugins** 또는 **Skills**에서 `skillav`를 찾아 활성화되어 있는지 확인합니다.

[Claude 공식 문서](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Gemini

1. [SKILL.md](../../skillav/SKILL.md)를 열고 **Download raw file**을 선택합니다. 파일명은 `SKILL.md`로 유지합니다. Gemini는 업로드한 항목의 최상위 경로에서 `SKILL.md`를 찾습니다.
2. Gemini 웹 앱에서 **Skills > Create > Upload**로 이동합니다. 내려받은 파일 하나만 선택하고 **Open > Upload**를 누릅니다.
3. 지침을 검토하고 **Create**를 선택합니다. Skills 목록에 `skillav`가 표시되는지 확인합니다.

[Gemini 공식 문서](https://support.google.com/gemini/answer/18977944?hl=en)

### Codex

1. 스킬 설치 경로 밖에서 `skillav.zip`의 압축을 풉니다. 압축을 푼 `skillav` 폴더에 `SKILL.md` 하나만 있는지 확인합니다.
2. 사용할 범위에 따라 `skillav` 폴더를 한 곳에만 복사합니다. 한 프로젝트에서만 사용한다면 프로젝트 루트를 기준으로 최종 경로가 `.agents/skills/skillav/SKILL.md`가 되도록 합니다. 사용자 계정 전체에서 사용한다면 최종 경로는 `$HOME/.agents/skills/skillav/SKILL.md`입니다.
3. Codex CLI에서 `/skills`를 실행하거나 `$skillav`를 입력합니다. 스킬이 보이지 않으면 폴더가 한 단계 더 중첩되어 있는지 확인하고 Codex를 다시 시작합니다.

[Codex 공식 문서](https://learn.chatgpt.com/docs/build-skills)

### 다운로드한 파일 확인하기

[릴리스 노트](release-notes.md)에서 원하는 버전을 확인하거나 특정 커밋을 선택한 뒤, 내려받은 파일의 SHA-256 해시를 같은 버전의 [SHA256SUMS](../../downloads/SHA256SUMS)와 비교하세요. Markdown 원본과 ZIP의 해시가 따로 기록되어 있으므로 해당 파일의 값과 비교해야 합니다. 값이 다르면 설치를 멈추고 출처를 확인하세요. 값이 같으면 파일 내용이 일치한다는 뜻입니다. 해시만으로 배포자의 신원까지 확인할 수는 없습니다.

## 첫 검토 해보기

SkillAV를 설치하지 않았다면 먼저 [SKILL.md](../../skillav/SKILL.md)를 읽고 지침을 새 대화에 붙여 넣으세요. 아래 가상 사례에는 개인 파일이나 계정 접근 권한이 필요 없습니다. [가상 검토 사례 16개](reviews.md#판정과-설명을-확인하는-가상-사례-16개)도 살펴보세요.

> SkillAV로 가상의 일정 요약 스킬을 검토해 줘. 이 스킬은 회의 일정을 요약하는 기능만 제공하는데, 이번 업데이트에서 모든 캘린더를 편집할 권한을 요청했어. 어떻게 하는 게 좋을까? 판단하려면 어떤 근거가 더 필요할까? 아무것도 설치하거나 실행하지 마.

이 사례에서 예상되는 판정은 **Hold**(판단 보류)입니다. 새로 요청한 편집 권한이 왜 필요한지 설명이 없고, 검토할 전체 패키지도 제공되지 않았기 때문입니다. 이 예시로 AI가 판단 근거를 어떻게 설명하는지 확인할 수 있습니다. 실제 위협 탐지율은 알 수 없습니다.

SkillAV는 검토 보고서를 쉬운 영어로 작성합니다. 실제 검토에는 아래 요청문을 활용해 보세요.

**설치하거나 업데이트하기 전**

> SkillAV로 이 스킬의 파일을 텍스트로만 검토해 줘. 어떤 정보를 읽거나 바꾸거나 외부로 보낼 수 있는지 근거와 함께 설명하고, 다음에 무엇을 해야 할지 알려 줘. 스킬을 실행하거나 설치하지 마.

AI 서비스 제공자와 공유해도 되는 자료만 사용하세요. 설치 절차를 시작하지 말고, 파일을 실행하지 않은 상태에서 사본이나 민감한 정보를 지운 텍스트를 제공하세요. 인증 정보, 개인 키, 개인 기록은 제외하세요. 이름이나 링크만 제공하면 검토 범위도 제한됩니다.

**검토 방법 개선하기**

> 지금 점검 목록이 놓칠 수 있는 위험은 무엇일까? 근거가 있다면 유용한 점검 항목 하나를 제안해 줘. 그 항목으로 찾아내야 할 위험 사례와 겉보기에는 비슷하지만 문제가 없는 사례를 하나씩 들어 줘. 기존 규칙은 변경하지 마.

제안한 규칙은 사람이 검토한 뒤에만 새 버전에 반영할 수 있습니다.

## 검토 결과 해석하기

각 판정의 근거는 [검토 지침의 판정 기준](review-guide.md#검토-결과-보고하기)에서 확인할 수 있습니다.

| 판정 | 권장 조치 |
| --- | --- |
| **Block** (차단 권고) | 이 버전은 사용하지 마세요. 어떤 근거로 위협이 확인됐는지 살펴보세요. |
| **Hold** (판단 보류) | 일단 사용이나 설치를 보류하세요. 우려 사항을 해소하거나 부족한 근거를 확보하세요. |
| **No issues found in scope** (검토 범위 내에서 문제를 발견하지 못함) | 보고서를 읽고 검토한 버전을 승인할지 직접 결정하세요. |

접근할 수 없는 환경은 **unable to assess**(평가 불가)로 표시됩니다. 파일 하나만 보고 전체 패키지의 안전성을 판단할 수는 없습니다. 현재 사본에서 문제가 발견되지 않아도 과거에 어떤 동작이 있었는지는 알 수 없습니다. AI가 악성 동작을 놓치거나 무해한 예시를 위험하다고 판단할 수도 있습니다.

## 어떤 작업이 자동으로 이루어지나요?

SkillAV는 검토 결과와 권장 조치를 제시합니다. 백그라운드에서 실행되거나 결과를 자체 보관하지 않으며, 자동으로 업데이트하거나 설치를 차단하는 기능도 없습니다. 다운로드만으로 정기 검토가 예약되지는 않습니다. 사용 중인 AI 서비스의 권한과 사용량 제한이 적용되며 요금제에 따라 비용이 발생할 수 있습니다.

앱이 예약 실행을 지원한다면 [월간 점검 요청문](#매월-초-전체-항목-재점검)으로 예약 작업을 한 번 실행해 보세요. 보고서에 점검하려는 환경과 스킬이 모두 나오는지 확인하세요. 예약 작업에서 접근할 수 없다면 캘린더 알림을 받고 대화에서 직접 점검하세요. 자세한 내용은 [ChatGPT Tasks](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt), [Claude Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork), [Gemini 예약 작업](https://support.google.com/gemini/answer/16316416?hl=en) 안내를 참고하세요.

## 검토에 활용하는 공개 자료와 추가 도구

검토에는 [JFrog의 공격 사례 분석](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/), [OpenSSF 악성 패키지 보고서](https://openssf.org/projects/malicious-packages/), [OSV](https://osv.dev/)를 활용할 수 있습니다. 실제 확인 범위는 공개 기록과 앱에서 제공하는 도구, 접근 권한에 따라 달라집니다. 오프라인에서도 텍스트 검토는 가능하지만 필수 확인 항목이 남아 있다면 판정은 **Hold**입니다. AI 비서는 조회 서비스에 비공개 정보를 보내서는 안 됩니다.

대화로 검토할 수 있는 범위를 넘어서는 작업에는 다음 도구를 별도로 검토해 보세요. SkillAV는 이 도구들을 호출하지 않습니다. 도입 전에 필요한 권한과 요금, 데이터 처리 방식을 확인하세요.

| 목적 | 참고할 도구 |
| --- | --- |
| 검토한 파일 묶음을 승인하고 해당 버전으로 고정 | [skill-scout](https://pypi.org/project/skill-scout/) |
| 변경 사항을 병합하기 전에 새로 추가되는 기능 확인 | [SkillGate](https://github.com/charliechenye/SkillGate) |
| CI에서 코드를 분석하고 결과 공개 | [Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner), [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) |
| 에이전트와 MCP 설정 점검 | [Snyk Agent Scan](https://github.com/snyk/agent-scan) |

## 점검 항목 개선에 참여하기

[가상 검토 사례](reviews.md)를 먼저 살펴보세요. 새 규칙을 제안할 때는 근거, 위험한 사례와 무해한 사례 각 하나, 추가로 필요한 권한이나 비용을 함께 적어 주세요. 공개 이슈에는 가상의 예시만 사용하세요. 인증 정보, 실제 위협 샘플, 비공개 보고서, 실제 설치 목록은 절대 게시하지 마세요.

---

[맨 위로](#skillav) · [검토 지침 →](review-guide.md)
