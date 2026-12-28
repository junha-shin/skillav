# Keep the six editions in sync

English is the source for each page. Use these filenames when recording a review.

| Page | English source | File in each translation folder |
| --- | --- | --- |
| Home | [README.md](README.md) | `README.md` |
| Review guide | [Review guide](docs/en/review-guide.md) | `review-guide.md` |
| Examples | [Example reviews](examples/reviews.md) | `reviews.md` |
| Release | [Release notes](docs/en/release-notes.md) | `release-notes.md` |
| License | [License](docs/en/license.md) | `license.md` |

Translation folders are [한국어](docs/ko/README.md), [简体中文](docs/zh-CN/README.md), [日本語](docs/ja/README.md), [Español](docs/es/README.md) and [Português (Brasil)](docs/pt-BR/README.md).

## For every documentation update

1. Update the English source first. Compare the review guide with [SKILL.md](skillav/SKILL.md) and the license page with [LICENSE](LICENSE). Keep the original install file, release downloads and legal text unchanged when translating. The translated pages are references.
2. Review the English diff against **all five** editions. Edit every affected passage. Compare each section in order, including examples, caveats, prompts and table rows. Check the meaning of negation, the scope of each permission and any new claims. If an English edit has no effect on a translation, note the reason in the pull request.
3. Run `python3 -I docs/check_docs.py` from the repository root with Python 3.10 or newer. The check lists stale page pairs. It compares menus, headings, tables, commands, prompts, version numbers, case decisions, local file paths, section anchors and external URL targets. It runs offline with the Python standard library.
4. In GitHub Preview, follow language links in both directions and check the top and bottom menus. Open the public reference links in the English pages to confirm they still lead to the intended sources. All translations must use the same HTTPS destinations. Never send unpublished text to a checking service. Document any inaccessible source in the pull request.
5. After reviewing each pair, use `--record` with its language code and filename. For a change to the English home page, after completing the five comparisons, run the following command.

```sh
python3 -I docs/check_docs.py --record ko README.md --record zh-CN README.md --record ja README.md --record es README.md --record pt-BR README.md
```

For a translation-only correction, record only that edition and page, for example `python3 -I docs/check_docs.py --record ko review-guide.md`. A record can be saved while other pages are pending. The check will continue to fail until all pending reviews are complete.

6. Run `python3 -I docs/check_docs.py` again. Commit the updated pages and [translation review records](docs/translation-reviews.json) together. Include the reviewed languages, meaning checks and link results in the pull request. Wait for **Documentation parity** to pass before merging.

## What to confirm by reading

- **Home** — one-file setup, all four installation paths and prompts, a complete monthly recheck including unchanged skills, separate scheduling, English reports and no guarantee of safety.
- **Guide** — limits on access and disclosure, evidence gaps, the order and scope of the three decisions, and the need for approval of the exact version.
- **Examples** — the May and June reviews, the proposed check, and the evidence, decision and next action for each of the 16 cases. Preserve the English decision labels.
- **Release** — version, date, three download links, file layout, scope and test limitations.
- **License** — attribution, permissions including sublicensing, conditions and disclaimer. Label translations as unofficial and retain the link to the original.

The [workflow](.github/workflows/docs.yml) checks all 30 pages on each push and pull request. A change to either side invalidates the saved SHA-256 pair. The records identify which texts were compared. They cannot prove that a translation is accurate, that a person reviewed it or that an external site is available. Review those points directly. These maintenance files stay outside the installable skill.
