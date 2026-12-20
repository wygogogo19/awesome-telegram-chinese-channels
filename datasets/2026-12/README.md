# QuSou Telegram Chinese Channel Index (2026-12)

**Snapshot 2026-12-18** · **18,270 rows** · **12 fields** · **CC BY 4.0**

[Dataset page](https://qusou.app/datasets/telegram-chinese-channel-index) · [Data hub](https://qusou.app/datasets) · [CSV.gz download](https://qusou.app/assets/datasets/qusou-telegram-chinese-channels-2026-12.csv.gz) · [Release v2026-12-dataset](https://github.com/wygogogo19/awesome-telegram-chinese-channels/releases/tag/v2026-12-dataset) · [Hugging Face Dataset](https://huggingface.co/datasets/wygogogo/qusou-telegram-chinese-channel-index) · [Kaggle Dataset](https://www.kaggle.com/datasets/morpheuswang8888/qusou-telegram-chinese-channel-index-2026-12) · [HF Storage Bucket](https://huggingface.co/buckets/wygogogo/qusou-telegram-chinese-channel-index)

---

## About

The **QuSou Telegram Chinese Channel Index (2026-12)** is a quality-gated directory snapshot of public Chinese-language Telegram channels and groups, published by [QuSou 趣搜](https://qusou.app/). It is intended for researchers, builders, and analysts who need a clean, machine-readable starting point for Chinese Telegram ecosystem discovery.

- **18,270 rows**: 18,097 public channels + 173 public groups
- **CC BY 4.0** — free to use, share, and adapt with attribution
- **Metadata only** — no message text, no private chats, no private group content, no user identities
- **Quality-gated subset** — not a raw dump of the full QuSou index

Context: as of 2026-12-19 14:03 (UTC+8, `/api/stats` snapshot), QuSou indexes 28.6万+ public Telegram channels & groups (286,568 entities) and 5,434万+ public posts (54,345,151 posts), according to exact `count(*)` values from the QuSou primary PostgreSQL database. These figures grow continuously; use the live site for current numbers. This release is the stable, clean subset suitable for open publication, not the whole index.

## Files

| File | Bytes | SHA-256 | Description |
| :--- | ---: | :--- | :--- |
| `qusou-telegram-chinese-channels-2026-12.csv.gz` | 1,570,103 | `574c1cda43029e8a095bd68c7d57aacbe2a2d8f80ebc3a72d85e2d5ecced2f8b` | Full dataset, gzip-compressed UTF-8 CSV, 18,270 data rows + header |
| `qusou-telegram-chinese-channels-2026-12.sample.csv` | 18,567 | `90a92d74ea144d69a3a8d551372a8f6008a87f2219b268652d12eb7f9446a596` | First 50 rows, uncompressed |
| `qusou-telegram-chinese-channels-2026-12.schema.json` | 2,045 | `dab1528884a344b72313b0b1b728c33157b8558943fdcdf3f1bb5317b15ebe8d` | JSON field dictionary and file metadata |
| `qusou-telegram-chinese-channels-2026-12.meta.json` | 3,177 | `a35ff7eb541d0cb6b5d2a9ae7c075a3d538219a15fa6130955738553ce6963ea` | Snapshot metadata, row counts, top categories, license, URLs |
| `SHA256SUMS` | — | — | Checksums for the four files above |
| `LICENSE` | — | — | License notice (CC BY 4.0) |

Verify downloads from the root of this directory:

```bash
sha256sum -c SHA256SUMS
```

## Quick start

```python
import pandas as pd

df = pd.read_csv("qusou-telegram-chinese-channels-2026-12.csv.gz")
print(df.shape)          # (18270, 12)
print(df["kind"].value_counts())
print(df.head())
```

```bash
# peek without loading everything into memory
gzip -dc qusou-telegram-chinese-channels-2026-12.csv.gz | head -5
```

DuckDB works directly on the gzip CSV:

```sql
SELECT kind, count(*) AS n, sum(members) AS members
FROM read_csv_auto('qusou-telegram-chinese-channels-2026-12.csv.gz')
GROUP BY kind;
```

## Fields

| # | Field | Type | Meaning |
| -: | :--- | :--- | :--- |
| 1 | `username` | string | Telegram public @username without the `@` prefix |
| 2 | `title` | string | Public channel/group display title at snapshot time |
| 3 | `kind` | string | `channel` or `group` |
| 4 | `members` | integer | Public `member_count` at snapshot time |
| 5 | `posts_indexed` | integer | Number of messages indexed by QuSou for this entity |
| 6 | `last_post_at` | string | Date of latest indexed post (`YYYY-MM-DD`); empty if unknown |
| 7 | `quality_score` | number | QuSou internal quality score (10–95); higher is better |
| 8 | `verified` | boolean | Telegram verified flag (`1`/`0`) |
| 9 | `categories` | string | Up to 2 QuSou category ids, semicolon-separated (e.g. `ai;code`) |
| 10 | `topics` | string | Up to 4 QuSou topic slugs, semicolon-separated |
| 11 | `description` | string | Cleaned public description (max 150 chars; promotional contacts removed) |
| 12 | `telegram_url` | string | `https://t.me/{username}` |

The canonical machine-readable dictionary is [`qusou-telegram-chinese-channels-2026-12.schema.json`](qusou-telegram-chinese-channels-2026-12.schema.json).

Notes:

- `quality_score` is **QuSou's internal** 10–95 score, **not** an official Telegram metric.
- `categories` and `topics` are derived by QuSou's taxonomy matching from title/description; they are convenience labels, not authoritative Telegram categories.
- `posts_indexed` and `last_post_at` reflect what QuSou had indexed at snapshot time; they are not lifetime totals for the entity.
- `members` is the public member count at snapshot time and changes over time.
- `verified` is `1` for Telegram-verified entities; only a handful of rows are verified.

## Scope & methodology

- **Inclusion**: entities with `nsfw=false`, a valid public username, and a passing `is_indexable_entity` quality gate (same gate as QuSou's sitemap): non-NSFW, safe text, member/activity thresholds, and related quality checks.
- **Exclusion**: NSFW channels, scam/spam or low-quality long-tail entities, private chats, private groups, bots (by design this release contains 0 bots), and any ordinary-user identity data.
- **Descriptions**: public channel descriptions are cleaned (`_clean_card_about`): promotional contact handles are stripped and text is truncated to 150 characters.
- **Snapshot**: built at 2026-12-18 17:42:24 (UTC+8) from the QuSou primary database; row count 18,270; kinds 18,097 channels / 173 groups.
- **Not included**: message text, post-level data, user-level data, full 286K-entity index, private or invite-only groups, or entities that fail the quality gate.

Full methodology: [qusou.app/methodology](https://qusou.app/methodology). API access to the live index: [qusou.app/developers](https://qusou.app/developers).

## License & attribution

This dataset is licensed under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)**:
<https://creativecommons.org/licenses/by/4.0/>

When you use, redistribute, or adapt the data, give appropriate credit, link to the license, and indicate if changes were made. The attribution QuSou requests is:

> **QuSou 趣搜** — https://qusou.app/datasets/telegram-chinese-channel-index (CC BY 4.0)

Example attribution line:

> Data: QuSou Telegram Chinese Channel Index (2026-12), QuSou 趣搜, https://qusou.app/datasets/telegram-chinese-channel-index, licensed under CC BY 4.0.

The repository's own documentation and curated channel lists are CC0-1.0; this dataset is CC BY 4.0. See [`LICENSE`](LICENSE).

## 引用 Citation

Plain text:

> QuSou 趣搜. (2026). *QuSou Telegram Chinese Channel Index (2026-12)* [Data set]. https://qusou.app/datasets/telegram-chinese-channel-index. CC BY 4.0.

BibTeX:

```bibtex
@misc{qusou2026telegramchannels,
  author       = {{QuSou 趣搜}},
  title        = {QuSou Telegram Chinese Channel Index (2026-12)},
  year         = {2026},
  month        = {dec},
  version      = {2026-12},
  publisher    = {QuSou},
  howpublished = {Open dataset},
  url          = {https://qusou.app/datasets/telegram-chinese-channel-index},
  note         = {Snapshot 2026-12-18; licensed under CC BY 4.0}
}
```

## Versioning

- Monthly snapshots are planned under `datasets/YYYY-MM/` and tagged `vYYYY-MM-dataset`.
- This release: **2026-12** · tag/release **`v2026-12-dataset`** · snapshot **2026-12-18**.
- File names keep the monthly suffix, so different releases can be stored side by side.
- If a correction is needed within a month, the dataset page and this README will document it; the SHA-256 in `SHA256SUMS` is the integrity anchor for this exact release.

## Related QuSou resources

- [Hugging Face Dataset](https://huggingface.co/datasets/wygogogo/qusou-telegram-chinese-channel-index) — Dataset Viewer, `load_dataset`, streaming
- [Hugging Face Storage Bucket](https://huggingface.co/buckets/wygogogo/qusou-telegram-chinese-channel-index) — object-storage download mirror
- [2026-12 Chinese Telegram ecosystem report](https://qusou.app/reports/2026-12) · [JISO / 极搜 alternative guide](https://qusou.app/topic/jisou-alternative)
- [Open data hub](https://qusou.app/datasets) — all current and planned datasets
- [Dataset page](https://qusou.app/datasets/telegram-chinese-channel-index) — methodology, preview, downloads, citation
- [Live directory](https://qusou.app/) — search 28.6万+ public channels & groups and 5,434万+ posts (2026-12-19 14:03 snapshot; grows continuously)
- [Remote MCP](https://qusou.app/mcp) — 14 read-only tools for agents, free daily quota
- [Methodology](https://qusou.app/methodology) · [Developers](https://qusou.app/developers) · [Main repository](https://github.com/wygogogo19/awesome-telegram-chinese-channels)

## Disclaimer & contact

This dataset contains only publicly available channel/group metadata at snapshot time. It is provided "as is", without warranty of completeness, accuracy, or fitness for a particular purpose; metrics such as member count and `posts_indexed` change over time. QuSou is not affiliated with Telegram. If you are a channel owner and want your public channel removed from future snapshots, or you spot an error, please open an issue in this repository or contact QuSou via [qusou.app/contact](https://qusou.app/contact).
