# Bible Resources — Matthew Henry's Concise Commentary

Dedicated editorial workspace for MHCC classic English, modern English, French (CCMH), and future translations. The central [Bible-Resources](https://github.com/icfmp/Bible-Resources) repository remains the distribution catalogue. Existing releases must remain available and unchanged.

## Editorial method

- One Markdown file per canonical chapter, using stable OSIS chapter identifiers. Modern English is the translation base; classic English is the mandatory theological and semantic comparison. Consult the historical PDF witness when readings differ or appear corrupt; never assume that a re-typeset PDF is a verified original printing.
- Translate natural contemporary language, without additions, omissions, doctrinal adaptation or summary. Review the full chapter independently of the first pass, recording decisions and preserving all section ranges, references, notes, headings and inline meaning. Commit completed cohorts directly with exact progress.
- The only working chapter Markdown files are under `editions/`, generated from the latest published OSIS with reversible markup/structure evidence. The superseded modern chapter corpus is retained verbatim in [Git history](https://github.com/icfmp/Bible-Resources-MHCC/tree/6523221873a7feb71fdca8e52fed907d82a8080a/archive/historical-modern/work/mhcc-modern/production/accepted), not duplicated in the current tree. The 1,189 superseded French XML chapter fragments are retained verbatim in [the pinned pre-cleanup snapshot](https://github.com/icfmp/Bible-Resources-MHCC/tree/64c42550df6fd3928fdf27a7c1ffa38bdc4543d9/editions/fr/editorial/manuscripts), not in the active tree. Do not mix versions or repeat completed French work.
- Generate OSIS only after a complete reviewed manuscript, then validate schema, content and structure; compile SWORD and verify native content, references, aliases, readers and package hashes. Publication requires explicit owner approval and verified central distribution.
- PDF chapter excerpts include whole source pages, including shared boundary pages. Preserve the full PDF SHA-256 and one-based page intervals; do not crop or re-encode. PDF reproduction rights and edition identity must be documented before redistribution.

## Migration status

The byte-verified source, historical manuscripts and module import is complete. Three current Markdown editions (3,567 chapters) passed complete parsed-XML inversion. Historical issue archive: 43 issues and 369 comments; open work is tracked in issues #2 and #3. The 1,189 historical PDF excerpts passed local page text/raster checks; the chapter PDFs are present in the public Git tree; the owner accepts the PDF as public-domain project material (2026-12-01); no further rights investigation is a migration gate. The full original and ZIP backup remain in an unpublished draft. Central distribution cutover and standalone SWORD release integration remain open in #1. No existing distribution assets have been deleted or replaced.

- [Editorial workflow](docs/TRANSLATION_WORKFLOW.md)
- [PDF chapter navigation and reproducible local extracts](witnesses/pdf/README.md)
- [Historical issue archive](archive/issues/INDEX.json)
- [Source import receipt](migration/IMPORT_RECEIPT.json) and [Markdown receipt](migration/MARKDOWN_RECEIPT.json)

## Source layout

The maintained classic reconstructed OSIS is in `sources/cleaned/`. The current modern English and French OSIS masters are in `sources/derived/mhcc-modern.osis.xml` and `sources/derived/mhcc-fr.osis.xml`. Their Markdown manuscripts and editorial records remain in `editions/en/modern/` and `editions/fr/`. The upstream compiled SWORD archive is pinned in `sources/original/PROVENANCE.json`; the original authoring OSIS has not been recovered and the upstream archive bytes are not retained in this tree. Retrieval from the original URL failed the pinned SHA-256 comparison in run 46741775205; the differing archive was rejected. Owner decision (2026-12-01): do not pursue exact stock archive recovery further. Historical receipts and published metadata may retain former paths; see `migration/SOURCE_LAYOUT.json`. No source text or published package bytes were changed by this relocation.

## Compiled modules

`modules/mhcc/`, `modules/mhcc-modern/` and `modules/mhcc-fr/` retain module metadata and release evidence. Compiled binaries are retrieved from the pinned public releases on the central repository, verified against the exact ZIP and member hashes in [release payload receipt](migration/RELEASE_PAYLOAD_RECEIPT.json). Previous committed payloads remain in Git history. Published SWORD IDs and central catalogue resource identifiers are unchanged. Standalone publication integration remains pending.

## Repository integrity

`python scripts/check_repository_layout.py --receipt /tmp/layout-receipt.json` checks the frozen published source and manuscript hashes, active configuration paths, source/module layout and actual live central catalogue downloads. It is read-only and does not authorize publication. The original source status and historical witness rights remain separate concerns. Update the baseline pins only as part of an approved edition transition.
