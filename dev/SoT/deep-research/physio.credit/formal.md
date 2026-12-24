# Comprobaciones formales: candidate.md

Candidato: `candidate.md`, 63 líneas, 3637 bytes, SHA-256 `bda9a5b2006bd37718c9a4a0467ac0117ad578ed2911dae33f37f9ae59cf4724`. Línea de base: `baseline.md`, SHA-256 `b39fb3513c805f0f3df8fd4d3fd9a103324d30b6c5e3cbb0b4ed8f3f021913d5`, igual a `_chapters/physio.credit.md`. Todas las comprobaciones se ejecutaron en esta sesión sobre esos bytes.

## Ejecutadas
- ASCII: `LC_ALL=C grep -n -P '[^\x00-\x7F]' candidate.md` no devuelve ninguna línea (salida 1).
- Pandoc 3.15: `pandoc -f markdown -t native candidate.md -o /dev/null` y `pandoc -f markdown+smart -t native candidate.md -o /dev/null` terminan con salida 0 y sin avisos. El árbol tiene 30 `citationId`, igual a las 30 claves de los 29 corchetes del texto.
- Claves: las 16 claves distintas del candidato (Harvard2026c, Harvard2026d, Harvard2026f, Harvard2026j, Harvard2026k, JHU2026b, JHU2026e, OSU2026a, OSU2026c, OSU2026d, UCLA2026c, UCSD2026a, UCSD2026b, UF2026c, UF2026d, UF2026h) aparecen cada una una vez como entrada de `bib/references.bib`. Ninguna clave nueva; Harvard2026k ya existía y entra en este fragmento.
- Referencias cruzadas: ningún `@sec-`, `@fig-`, `@tbl-` ni `@eq-` en el candidato ni en la línea de base.
- Citas textuales: cada pasaje entre comillas aparece literal en su copia con `grep -F`; tres coinciden después de normalizar el espacio duro (U+00A0) a espacio: `harvard-hes-credit-level.txt:59`, `jhu-ep-abe-courses.txt:15`, `jhu-ep-admission.txt:52`.
- Entidades: `check_entities.py` con las 16 copias citadas; 0 siglas, 0 nombres y 0 números sin fuente; 7 banderas de registro, resueltas en `provenance.md` (S5, S10, S11, S12, S15, S23, S25, S26). Informe: `candidate.entities.txt`.
- Diferencias con la línea de base (`diff baseline.md candidate.md`): cambian solo las líneas de los hallazgos H1 a H4 (base 7, 9, 11, 13, 19, 21, 23, 39, 41, 47); el resto queda byte a byte.
- Identidad de las copias: SHA-256 de cada copia citada igual al de su miembro `physiology-credit/<nombre>` en `evidence/physiology-credit.zip` (zip `7aa14aa975a0689cc75965174a667396fa4226a2c45f0aea76a1bcb424d75128`):
  - `harvard-cb-e65c.txt` `ac3b3e48b7c247890c7f33fb615592da2b4100d720b27bc62e2ca75eba808ce4`
  - `harvard-cb-e65c.html` `5807c48b3b10cc29a33ad11b7faf30a6e8c198bcc50dc7a4fa65d9eccd893f0d`
  - `harvard-cb-e163.txt` `245e83156a0608a19dc48aebff4eb33092d65580ed98d841678ed553cb324e3a`
  - `harvard-cb-program-tbs.txt` `3305328318bdefcd68d6ecb632346f246dce6e8adc3d1a03170e2f6421697cf8`
  - `harvard-hes-take-a-course.txt` `120a195135e39f5a7b78311b6cbc6e3322904b578354533faa885411fb30f7c3`
  - `harvard-hes-credit-level.txt` `6e576d296fdb6370c2bf76783403bd62c34e03daa64e20f197df2051f507fb69`
  - `jhu-ep-abe-courses.txt` `6ad6c77693488a97cee49311c506f57d710e7b752c9882000766ae9207dea6da`
  - `jhu-ep-admission.txt` `ffa1175984a71106057b319d6545b5693065ba7e90d7cc59ab800c08b79014a4`
  - `uf-msol-nondegree.txt` `7a4a842ca6c2372c2c4b25e8c088dd609d818427da4647dc236e8b4e65670a58`
  - `uf-gms6440-syllabus.md` `d83807d80862d8154274ec1922292862ba27905c603b0930343eeb99c7c49fa2`
  - `uf-gms6474-syllabus.md` `281bcd14774357fe31a900c0ec5093c193ca74f1e3fd68b6086d34a336bc94f4`
  - `ucsd-biol-x40340.txt` `ca7cbf18db57749fc4d37bfb736b1890c16c195ed02c2fea23b6f4c31509e601`
  - `ucsd-academic-information.txt` `a1964c8414c24b7528a9d5383710935a9d5b663bd2c587e02e314d361c3cd700`
  - `ucla-physci-xl3.txt` `31a17ef5060e1b5f9b04bfa46b2f3b53e0dd3bdc25946f6b884a893dd45955e9`
  - `osu-ecampus-bi254.txt` `93c1ab936904348d963a48eac9cafc99058106f6439b8c08ed9f19184f1ecbde`
  - `osu-ecampus-ap-micro.txt` `9a54e10db33ce406020165cc70bcc8ef83c22e7f6ca424c40ceaaf9f9bf9fb71`
  - `osu-ecampus-nondegree.txt` `793fc35a6f0f6af3f9cabc479b1d1f074435a3c6547d1d8577e8d74e5f1fdef5`

## No ejecutadas, con su razón
- Pandoc `--citeproc` y knit de los llamadores: el estado del hijo dice "Sin Git y sin render". La presencia de cada clave se comprobó con grep en `bib/references.bib`.
- Secuencia de identificadores entre inglés y español: no aplica; la entrega es solo en inglés (owner, "Solo inglés").
