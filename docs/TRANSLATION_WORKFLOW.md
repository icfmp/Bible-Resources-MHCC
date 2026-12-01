# Markdown-first multilingual editorial workflow

## Current baseline

| Edition | Published version | Chapter Markdown | Prior editorial record |
| --- | --- | --- | --- |
| Classic English | 1.1.0 | editions/en/classic | icfmp/Bible-Resources#608–#610 |
| Modern English | 1.1.0 | editions/en/modern | icfmp/Bible-Resources#270 and #559 |
| French CCMH | 1.0.0 | editions/fr | icfmp/Bible-Resources#587 |

All three contain 1,189 chapters. French already has 2,378 completed translation/audit tasks in the imported progress ledger. Migration round-trip validation is not a new independent editorial audit. The original 1,189 historical modern Markdown manuscripts are preserved at the [pinned migration snapshot](https://github.com/icfmp/Bible-Resources-MHCC/tree/6523221873a7feb71fdca8e52fed907d82a8080a/archive/historical-modern/work/mhcc-modern/production/accepted); the obsolete duplicate corpus has been removed from the current tree. The 1,189 legacy French chapter XML fragments are preserved at [the pre-cleanup snapshot](https://github.com/icfmp/Bible-Resources-MHCC/tree/64c42550df6fd3928fdf27a7c1ffa38bdc4543d9/editions/fr/editorial/manuscripts); the current French Markdown and published OSIS remain authoritative. Only the chapter Markdown files directly under each edition directory form the active chapter corpus. The historical import workflow and script are retired to prevent reintroducing obsolete manuscripts.

## Work by chapter and cohort

1. Read paired current modern and classic Markdown by identical OSIS chapter ID. The modern edition is the translation base; classic is the mandatory meaning/theological witness. Use the historical PDF when uncertain; record exact page locators, source edition and discrepancies. Never silently adopt a conjectural reading.
2. Translate the complete modern manuscript into natural contemporary target language. Change only editable text inside numbered HTML comment slots. The comments are invisible in rendered Markdown; they provide deterministic reinjection, not content. Keep fixed context, references, range labels, headings, note ownership and formatting. Preserve any leading/trailing spacing needed by adjacent inline slots. Use the same slot order; never copy XML manually. Numeric verse-range labels and references require the same meaning and scope. If a necessary structural editorial change arises, record an explicit reviewed structural revision rather than bypassing the checker.
3. Review the target against both current English editions, chapter by chapter, checking doctrine, argument, nuance and scope. Distinguish same-editor audit from independent review. Historical ambiguities remain visible until approved corrections are justified. No omissions, additions, summaries, or doctrinal modernization.
4. Work by real cohorts. A cohort of 60 means 60 complete chapters before declaring completion. Load sources in smaller technical groups if needed; preserve one durable commit per completed cohort, with source pins, exact IDs, per-pass status, word/paragraph/reference counts, anomalies and next point of resume. Use low-level Git blobs and trees where appropriate. No pull request per cohort. A partial checkpoint is labeled as partial.
5. The modern Markdown skeleton is the structure contract for a new translation. The original OSIS templates are immutable reconstruction input, not editable manuscripts. The current French edition has its own existing structure and receipt; never overwrite it with a new modern skeleton. A new language needs separately reviewed target metadata/header and non-chapter material.

The three current OSIS masters are `sources/cleaned/mhcc.osis.xml`, `sources/derived/mhcc-modern.osis.xml`, and `sources/derived/mhcc-fr.osis.xml`. Historical witnesses remain in their documented evidence locations.

## Reconstruction and release

- `python scripts/chapter_markdown.py export` projects the three frozen published masters and verifies complete exact parsed-XML inversion in memory. It refuses to overwrite an edited manuscript.
- `python scripts/chapter_markdown.py reconstruct --template <reviewed-target-template> --template-sha <sha256> --manuscripts <edition-directory>` checks complete inventory and protected Markdown structure without writing OSIS.
- Only after all chapters are translated and audited and the header/non-chapter text is reviewed, use `--review-ledger <json> --output <new-candidate.osis.xml>`. The ledger binds template SHA-256, all reviewed manuscript hashes and explicit header/non-chapter approval. This produces a candidate only.
- Official OSIS schema, BRNP, full content/markup/reference inventory, SWORD compilation, native corpus verification, independent readers and package hashes remain separate release gates. Reuse central shared tooling at the pinned upstream commit; archived shared-toolchain scripts are evidence, not a fully standalone active toolchain.
- Explicit owner approval is required for substantive editorial revisions and publication. Keep the current catalogue and release assets untouched until central integration is verified. Do not mark the release complete before downloading and verifying the live public catalogue and full ZIP.

## Historical witness

The PDF full-file SHA-256 is pinned in witnesses/pdf/ANCHOR_DISPOSITIONS.json. Generate whole-page chapter extracts using scripts/pdf_witness.py; adjacent chapters may share the same source page. Keep exact page boundaries and source label anomalies in data, not silent text fixes. The re-typeset PDF has a public-domain statement for its writings; edition identity and rights of modern editorial components are not independently certified. The owner accepts the PDF as public-domain project material (2026-12-01). No further independent presentation-rights review is a migration prerequisite. This records the owner's determination, not a new independent legal certification; no additional publication is implied.

## Historical evidence and issues

migration/IMPORT_RECEIPT.json and migration/MARKDOWN_RECEIPT.json record source pins, file hashes, chapter counts and exact inverse validation. archive/issues/INDEX.json and per-issue JSON retain original issue bodies and comments. Open work is now tracked in this repository; old links remain valid. Existing generic shared tooling and central distribution responsibilities stay with Bible-Resources.
