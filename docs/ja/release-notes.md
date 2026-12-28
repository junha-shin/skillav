| [English](../en/release-notes.md) | [한국어](../ko/release-notes.md) | [简体中文](../zh-CN/release-notes.md) | **日本語** | [Español](../es/release-notes.md) | [Português (Brasil)](../pt-BR/release-notes.md) |
| :---: | :---: | :---: | :---: | :---: | :---: |

[ホーム](README.md) · [レビューガイド](review-guide.md) · [レビュー例](reviews.md) · **リリースノート** · [ライセンス](license.md)

# SkillAV v0.1.0 リリースノート

[SkillAV v0.1.0](https://github.com/junha-shin/skillav/releases/tag/v0.1.0) は、2026年12月28日に公開した最初のバージョンです。[インストール方法](README.md#skillav-をインストールする)と[16の架空の事例](reviews.md#判定と説明を確認する16の事例)もご覧ください。

## 主な機能

- **ファイル1つで手軽に開始。** スキルをインストールする前に、どの情報を読み取り、変更し、送信できるかを AI アシスタントに確認してもらえます。
- **毎月初めにインストール済みのすべてのスキルを再点検。** [毎月の点検依頼文](README.md#毎月初めにすべてのスキルを再点検する)を使えば、バージョンが変わっていないものも含め、最新の情報に基づいて該当する全項目を再確認できます。リマインダーや定期実行は別途設定してください。
- **チェックリストの改善。** 今の点検項目で見落としそうなリスクを質問できます。提案された変更を採用するかどうかは、ご自身で判断してください。

## ダウンロードするファイルを選ぶ

| ファイル | 使い方 |
| --- | --- |
| [skillav.zip](https://github.com/junha-shin/skillav/raw/refs/tags/v0.1.0/downloads/skillav.zip) | Claude または ZIP のアップロードに対応した ChatGPT にアップロードします。Codex では先にフォルダーを展開します。 |
| [SKILL.md](https://github.com/junha-shin/skillav/blob/v0.1.0/skillav/SKILL.md) | Gemini やスキルエディターで使う場合は **Download raw file** を選択します。 |
| [SHA256SUMS](https://github.com/junha-shin/skillav/blob/v0.1.0/downloads/SHA256SUMS) | ダウンロードしたファイルの SHA-256 ハッシュを、同じファイル名の欄にある値と照合します。 |

インストール用の ZIP に含まれるのは `skillav/SKILL.md` だけです。GitHub の **Source code** アーカイブには、ドキュメントや例を含むプロジェクト全体が入っています。

## 対応範囲と制限

SkillAV は Markdown ファイル1つで構成され、実行可能なスクリプトは含まれていません。推奨する対応を英語で示します。安全の保証、インストールの阻止、レビューの自動予約はできません。

例では想定される判定を示しています。脅威の検出率は測定していません。インストール手順は各サービスの公式ドキュメントに基づいています。このバージョンの公開時点では、実環境でのインストールテストは未実施でした。

[MIT ライセンス](license.md)

---

[← レビュー例](reviews.md) · [ライセンス →](license.md)
