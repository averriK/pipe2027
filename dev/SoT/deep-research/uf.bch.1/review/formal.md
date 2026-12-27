# BCH 4024 verification

BCH4024.md SHA-256 73beb341aa75b97f2720f047e7fa6e5d03b6dadaccc213c8ab92568fa0758a70. Reading order with one blank line between blocks.

- biochem.courses.UF.md acc691cb110c590424936b019811b298aabe0d5b3b5e73c7226845531c5c29f2
- biochem.syllabus.UF.md eb97caeac632636f99ba7c66509b03a6db537f7a20585f60dc7369b5f2ccf115
- routes.open.UF.md 4d489e3565fbcb2c81d869fd2aea362fa097d1ee259f8474fea42b354f402ecf
- references.add.bib 8db448771638a71e9c277b9e7924332ba19b928d3d68fb0866ae3a9138fc4e8f

Checks on the assembled text and its inputs

1. python3 -I -B checks/lot.py . dev/SoT/deep-research/uf.bch.1 evidence/uf.bch returned {'quotes': 26, 'elements': 7, 'failures': 0}. Every quoted fragment matched grep -Fn on the cited copy. For repeated strings use catalog.txt:23 and registrar.txt:31, as identified in provenance.md.
2. urls.tsv field 3 and evidence/uf.bch/index.tsv field 2 were equal in order. shasum -a 256 -c matched all 16 raw files to the index (SHA-256 d769a82191ccce45d439ebcca83d5877d5d622ad80d1f9d31751b3c5c7a36df2). The two redirected 404 responses are HTML, not syllabi. The PDF saved by fetch before its UTF-8 decoding error was extracted with pdftotext -layout. No citation relies on those files.
3. Pandoc markdown to plain text with --citeproc, bib/UF.bib, ../references.add.bib and --fail-if-warnings finished with exit 0. The rendered text contained no unresolved citations. No internal anchors, figures or equations occur. The three supplied files are English only. No bilingual comparison or book render is within this delegation.
4. LC_ALL=C grep -nc '[^ -~]' on BCH4024.md gave 0 matches (exit 1) after replacing the two quotations containing nonbreaking spaces with literal excerpts.
5. check_entities.py reported unsupported=0 and register=6 (exit 1). The terms are literal and their contexts are accounted for in provenance.md under Terms and register. The two application steps quoted as instructions are UF text required for enrollment, not new advice.
