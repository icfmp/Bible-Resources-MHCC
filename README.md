# Bible Resources — Matthew Henry's Concise Commentary

Dedicated editorial workspace for MHCC classic English, modern English, French (CCMH), and future translations. The central [Bible-Resources](https://github.com/icfmp/Bible-Resources) repository remains the distribution catalogue. Existing releases must remain available and unchanged.

## Editorial method

- One Markdown file per canonical chapter, using stable OSIS chapter identifiers. Modern English is the translation base; classic English is the mandatory theological and semantic comparison. Consult the historical PDF witness when readings differ or appear corrupt; never assume that a re-typeset PDF is a verified original printing.
- Translate natural contemporary language, without additions, omissions, doctrinal adaptation or summary. Review the full chapter independently of the first pass, recording decisions and preserving all section ranges, references, notes, headings and inline meaning. Commit completed cohorts directly with exact progress.
- The only working chapter Markdown files are under `editions/`, generated from the latest published OSIS with reversible markup/structure evidence. The superseded modern chapter corpus is retained verbatim in [Git history](https://github.com/icfmp/Bible-Resources-MHCC/tree/6523221873a7feb71fdca8e52fed907d82a8080a/archive/historical-modern/work/mhcc-modern/production/accepted), not duplicated in the current tree. The 1,189 superseded French XML chapter fragments are retained verbatim in [the pinned pre-cleanup snapshot](https://github.com/icfmp/Bible-Resources-MHCC/tree/64c42550df6fd3928fdf27a7c1ffa38bdc4543d9/editions/fr/editorial/manuscripts), not in the active tree. Do not mix versions or repeat completed French work.
- Generate OSIS only after a complete reviewed manuscript, then validate schema, content and structure; compile SWORD and verify native content, references, aliases, readers and package hashes. Publication requires explicit owner approval and verified central distribution.
- PDF chapter excerpts include whole source pages, including shared boundary pages. Preserve the full PDF SHA-256 and one-based page intervals; do not crop or re-encode. PDF reproduction rights and edition identity must be documented before redistribution.

## Migration status

The byte-verified source, historical manuscripts and module import is complete. Three current Markdown editions (3,567 chapters) passed complete parsed-XML inversion. Historical issue archive: 43 issues and 369 comments; open work is tracked in issues #2 and #3. The 1,189 historical PDF excerpts passed local page text/raster checks; the chapter PDFs are present in the public Git tree; modern presentation rights still require independent review. The full original and ZIP backup remain in an unpublished draft. Central distribution cutover and standalone SWORD release integration remain open in #1. No existing distribution assets have been deleted or replaced.

- [Editorial workflow](docs/TRANSLATION_WORKFLOW.md)
- [PDF chapter navigation and reproducible local extracts](witnesses/pdf/README.md)
- [Historical issue archive](archive/issues/INDEX.json)
- [Source import receipt](migration/IMPORT_RECEIPT.json) and [Markdown receipt](migration/MARKDOWN_RECEIPT.json)

## Source layout

The maintained classic reconstructed OSIS is in `sources/cleaned/`. Modern English and French derivative masters and editorial records live with their current manuscripts under `editions/en/modern/` and `editions/fr/`. The upstream compiled SWORD archive is pinned in `sources/original/PROVENANCE.json`; the original authoring OSIS has not been recovered and the upstream archive bytes are not retained in this tree. Historical receipts and published metadata may retain former paths; see `migration/SOURCE_LAYOUT.json`. No source text or published package bytes were changed by this relocation.

## Compiled modules

The exact published SWORD payloads and their release evidence are retained in `modules/mhcc/` (MHCC 1.1.0), `modules/mhcc-modern/` (HMCCModern 1.1.0), and `modules/mhcc-fr/` (CCMH 1.0.0). Directory names follow the MHCC edition naming convention; published SWORD IDs and central catalogue resource identifiers remain unchanged. The retained payloads are regression baselines, not original sources or editorial manuscripts. Remove them from Git only after independent release-based retrieval and regression verification are available and distribution integration is approved.
