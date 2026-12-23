# Optional utilities

Use these only when a concrete file/metadata check benefits from deterministic assistance. The boundary is simple: a helper may answer a question that has a mechanical answer (does this identifier resolve, did this number change, is this interval ordered, does this row have a locator). Whether prose is clear, calibrated, well ordered or free of tics is judged by reading ([prose register](prose-register.md)), and no helper output should be used to decide it. The normal workflow is manual source reading, reasoning, editing and cold review. No script or particular file layout is mandatory for publication work. Commands are examples; replace `<skill-dir>` with the directory containing SKILL.md and use actual project paths.

The core helpers use Python 3.10+ and the standard library. Optional Excel readback uses openpyxl. Three utilities can contact public services. Identifier verification looks up public identifiers under the [verification contract](identifier-verification.md). The weekly `check_update.py` reads this skill's public version number. The optional figure search reads a public index and a selected public topic. Keep manuscript content, patient records and unpublished images local.

## Choose a tool for a specific need

| Need | Optional helper | What it cannot establish |
|---|---|---|
| Find design examples | [Gallery search](#find-published-figures) | What the artwork actually shows, scientific validity or permission to reuse |
| Inspect a PDF at its intended width | [Color and grayscale proof](#proof-a-figure-at-print-width) | Whether labels fit, measurements agree or the figure reads correctly |
| Start reusable records | `init_publication_package.py --repo-root . --profile lean` | Scientific facts; completed work |
| Compare protected file anchors | `revision_invariants.py --source original.md --revised revision.md` | Meaning in prose, group assignments in complex displays, or citation scope |
| Check public DOI/PMID identity | `verify_identifiers.py --input manuscript/literature_register.csv --fail-on-quarantine` | Claim support or complete publication-status review |
| Find citation candidates in a manuscript | `manuscript_citations.py draft.docx` or `draft.md` (add `--context` for manuscript wording) | Complete coverage, ambiguous numeric markers, uncited claims, or support |
| Recover evidence at a known location | `source_readback.py report.md --lines 12 15`, `source_readback.py results.csv --cell C4`, or `source_readback.py appendix.xlsx --sheet 'Adjusted models' --cell C4 --header-row 2` | Whether the chosen location, unit, population, or interpretation is correct |
| Check citation relationships | `citation_audit.py --claim-register manuscript/claim_register.csv --literature-register manuscript/literature_register.verified.csv` | Truth of a supported flag; entailment or manuscript-wide coverage |
| Check extraction record structure | `extraction_audit.py --input manuscript/extraction_ledger.csv` | Accuracy/authenticity of quotes or values |
| Check numeric sanity | `results_audit.py --input manuscript/results_ledger.csv` | Model validity; exact P/CI compatibility; cross-artifact reconciliation |
| Catch prose/file patterns | `publication_qc.py --file manuscript.md --observational` | Scientific quality, reader understanding, authorship or readiness |

The identifier helper writes a complete reconciled register without changing input. Use that output explicitly downstream or deliberately promote reviewed records, preserving provenance. It does not mark claim support. No-identifier sources and real metadata variants can be checked manually.

## Find published figures

Run from the publication skill directory. When a new design would benefit from references and network use is appropriate, search by [scientific purpose](scientific-figure-conception.md). Start with a broad public topic such as `clinical`, `brain`, `imaging`, `survival` or `heatmap`. Compare an overview (`hero`) with results. Use a DOI in the local filter to find other figures from the same paper in that sample.

```bash
python3 scripts/figure_precedents.py --list-topics --contains clinical
python3 scripts/figure_precedents.py --topic clinical --section results --limit 4
python3 scripts/figure_precedents.py --topic clinical --contains 10.1038/s41586-026-10925-6
python3 scripts/figure_precedents.py --input saved-topic.json --section hero
```

Only a listed public slug enters a topic request. `--contains` filters the returned metadata locally. Avoid sensitive terms even in command history. The offline input is a saved [topic response](https://daydayup-xq.github.io/cns-paper-figure-gallery/api/v1/search/topics/clinical.json). No image is fetched. The gallery may return a small ranked sample. Compare the sample size, section count and matches before interpreting an empty list. On failure, use a local exemplar or go directly to the original literature.

Open the relevant artwork and legend separately. The gallery's palette is a lead, with no guaranteed role or pixel shares. To match an existing study, prefer colors mapped by name in the study code. If exact color area matters for an authorized flat PNG, measure the specified region locally. For example, this optional Pillow snippet reports the most frequent exact colors after compositing onto white.

```python
from PIL import Image

with Image.open("reference.png") as source:
    layer = source.convert("RGBA")
    image = Image.new("RGB", layer.size, "white")
    image.paste(layer, mask=layer.getchannel("A"))
    counts = image.getcolors(maxcolors=image.width * image.height)
    for count, rgb in sorted(counts, reverse=True)[:10]:
        print("#%02X%02X%02X" % rgb, f"{100 * count / (image.width * image.height):.2f}%")
```

The denominator here is the entire image, including background and type. Name any crop or exclusions. Antialiasing, compression and color conversion can split one swatch across many values. Avoid inferring group frequency, deliberate color allocation or stain intensity from these counts.

## Proof a figure at print width

```bash
python3 scripts/figure_proof.py assets/recovery-example.pdf --width-mm 178 --out-dir proof-wide
python3 scripts/figure_proof.py assets/recovery-compact.pdf --width-mm 89 --out-dir proof-column
```

The helper uses local Poppler tools (`pdfinfo`, `pdffonts`, `pdftoppm`). Supply a single-page PDF and a new directory. It reports dimensions, scaling and font embedding, then saves color and grayscale previews at 144 dpi. Unknown font status can mean outlined text or an image-only page. The reported scale multiplies the original text size. At half width an 8-point label becomes 4 points. Display zoom varies, so also check the actual page layout. Use the original export for submission. Without Poppler, inspect the source PDF and a grayscale proof in an available viewer or describe the unverified checks.

## Existing package support

The initializer defaults to five lean files and skips existing files. Optional evidence/review/revision/submission profiles and fields are described in [schemas](schemas.md). `--overwrite` means intentional reinitialization with timestamped backups, not normal revision. It refuses writes through symlinks or outside the chosen project subdirectory.

For a project already using this suite's named layout, `publication_qc.py --repo-root . --package-dir manuscript --stage scaffold|draft|submission` checks expected files/columns and publication text. Scaffold permits blank templates; draft/submission reject very short empty-like core files. These thresholds belong to the helper's package convention; do not lengthen a short legitimate artifact to pass them. Use `--file` or manual checks for other structures. A claim that names a result ID requires the corresponding ledger even when that file is absent. An external claim requires an identifiable literature row. Packages containing only local claims can omit the literature register.

`--require-claim-register` requires at least one claim. `--require-literature-integrity` makes missing source links and undocumented extraction provenance blocking findings. A documented exception for an unavailable quote still prompts manual inspection. For detailed recorded support/status checks use the standalone citation auditor's optional `--strict` (`--submission` alias), with extraction/results paths if linked. Neither helper inspects actual source passages for entailment. `--fail-on-warn` is available when intentionally useful; it is never the default scientific standard.

## Audit outputs and failure behavior

Citation, extraction and results auditors accept `--json` and emit schema_version, audit, errors, warnings, findings and scope to stdout. They never overwrite ledgers. Exit 0 means no implemented blocking finding; 1 means findings (including handled input errors); 2 is invalid CLI usage. Read the reported scope and warnings. Strict mode checks additional recorded support/provenance, not human authorization or scientific certification.

- Citation audit detects duplicate/blank IDs, invalid states, unsupported/contradicted content, unverified identities and orphan source/extraction/result links. A missing literature file is acceptable for wholly local claims. Strict checks also compare recorded source versions. Use a separate row for each evidence link and group related rows with a shared claim group ID.
- Extraction audit checks IDs/status/missingness, source anchors, short quotes or explicit documented exceptions, and declared derived-value provenance. A legacy `not_found` entry with no value prompts a check of source access. A strict audit of a header-only extraction or results ledger reports that it examined no rows.
- Results audit checks counts, interval order, measure scales and P-value syntax. Record an explicitly unbounded lower or upper interval endpoint as `-Inf` or `Inf`. Leave an unreported bound blank. A negative raw ratio estimate is an error. A reported ratio of zero or infinity, an estimate outside its interval, or an approximate probability interval extending beyond the parameter range prompts source review. In strict mode, a numeric result row must contain a reported value. For a named effect such as a ratio, mean difference or regression coefficient, recording only its denominator leaves the effect unreported. A count can be a complete result in its own right. When all effect estimates, intervals and P values are unavailable, use `result_state=not_estimable`, `not_reported`, or `suppressed` with an explanation in `notes`. Counts can still be recorded when available for disclosure. A declared derived result needs a locator for its calculation.
- Revision comparison inventories numeric entries in simple Markdown pipe tables by first-column row label and column heading. Swapped arm values or inequalities can be located even when the document-wide numbers are identical. Moving intact rows or columns preserves those associations. Rows containing inline code or escaped pipes need direct inspection. Reconcile unlabeled or hierarchical tables, prose assignments and citation placement by reading the sources.
- QC reads UTF-8 text. For Word or PDF, extract the publication text first and inspect the rendered original separately. QC prints findings in file mode and writes `qc_report.md` in package mode unless `--no-write-report` is supplied.

Malformed files, absent tools, provider outages and incomplete sources do not prevent careful manual work on supported content. Distinguish a tool error from a scientific contradiction. Never fabricate a quote, statistic, status or declaration to make a check pass.
