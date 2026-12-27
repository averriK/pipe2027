# UW route checks

Candidate routes.md SHA-256 fb6f1940a50462239c3a32f4ff20968358c12ecf91a58a98700f7df3701a0991.
Graduate SHA-256 c6f46c7e67af8e78f0010b2587c5e2c0c625dae90167023b583d47ecf3cd6beb.
Degrees SHA-256 c408fc9b30f9fa33b2033cfafe30049458ba5f46c0c58e7caa297877c2672011.

- python3 -I -B checks/lot.py . dev/SoT/deep-research/uw.certificates.1 evidence/uw.certificates returned {'quotes': 34, 'elements': 0, 'failures': 0}. Only route additions qualify. No course bullet was submitted.
- grep -Fn matched all quoted fragments on individual lines of the corresponding text copy. ASCII scan returned no matches outside printable ASCII.
- Pandoc parsed the concatenation as Markdown and resolved citations with bib/UW.bib and references.add.bib without warnings. No equations, cross-references, translated twin or generated labels occur in this lot. Book assembly and rendering belong to the coordinator.
- check_entities.py returned unsupported=0 register=13. Each token is accounted for in routes.provenance.md.
