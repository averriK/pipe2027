---
name: studyplan
description: "Build or extend the study-plan books rendered with NGR from one base of blocks: the degree plans of a family of careers, the enrollment routes of each university, and one chapter per subject with the for-credit distance courses that teach it, their syllabus and their books, every fact quoted from a saved copy of the page that prints it. Use to open a branch (registry, master, cover), to add a university to the books (what to search, what to look at, how to add its blocks), to turn the catalogue of one route into a checked lot and join it, and to render the books. Do not use for non-credit courses, editorial prose, Git, publication without the owner's word, or to choose the careers, subjects, universities, titles or names of a branch, which the owner validates."
---

# Study plan

Second draft, of 2026-12-27, written in `pipe2027` from the work that built its BIO and CS
branches; not in the catalogue and not an approved procedure. `PROCEDENCIA.md` gives the
source of each rule; `PENDIENTE.md` what the draft leaves out and what waits for the owner.

## Human validation of inputs

Treat every task datum or decision assumed or inferred by the agent as invented
and invalid until the user explicitly validates it. Validation may cover a
value or an identified contract/source for this task; preserve prior explicit
validation. It does not approve decisions absent from that source. Existence,
valid syntax, defaults, examples, technical provenance or another agent's
choice do not supply human validation. Ask the concrete unresolved question
and wait before writing executable inputs or performing a dependent operation.
Read-only inspection and independent work may continue. Outputs computed from
human-validated inputs and method are results, not approval to fill missing
inputs. Examples illustrate mechanics and authorize no task values.

In this skill the owner validates, per branch, its alias and its title, the families of
careers its programs chapter compares, the universities whose plans and catalogues are read
and the list of subject chapters; for a new university, the university and the branch or
branches; and every commit, push, publication and delegation. The agent proposes the rest
and says so where it writes it: a university's key, label, place and routes, the chapter
and route of a course, chapter keys, the scope of a lot.

## The book

One project holds every branch. A branch is one book: a master in `_master/`, its cover, and
an alias in `manifest.json` that `ngr render` selects. The same chapters can belong to
several books. A fact lives once, under one of three keys:

- **Programs**, what to study: one chapter per branch, a section per family of careers and a
  tab per university, with the subjects of each degree plan.
- **Routes**, how one enters: one chapter for all branches, sections `Open`, `Graduate` and
  `Degrees`, a tab per university, and under the name of each route only the conditions
  that decide whether the course can be taken and the credit used.
- **Subjects**, one chapter per subject, with the sections `Courses`, `Syllabus` and
  `Bibliography`, a tab per university in each.

The unit of content is the **block**, `_chapters/<chapter>.<section>.<Key>.md`: what one
university contributes to one section, with no heading, no tab label and no `:::` line.
`params.yml` is the registry: `params.book.universities` (key and tab label; the key is the
prefix of that university's citation keys and the name of `bib/<Key>.bib`; the order of the
list is the order of the tabs) and `params.book.chapters` (key, title, optional `part`,
books, and sections with key and optional title). In the render `scripts/setup/book.R`
prints the sections of a chapter that have blocks, in the order of the registry, one tabset
each with a tab per university; `scripts/setup/chapters.R` writes the callers of `_book/`
and, in each `book` master, the chapter list and the `bib/<Key>.bib` of each university its
chapters cite. A block outside the registry stops `chapters.R` or the render with its file
name, and so does a chapter without blocks. New content therefore enters as blocks and
registry entries; the callers and the lists of the masters are never edited by hand.

## Rules of content

- **Credit.** Only distance courses that give university credit toward a degree or an
  official certification. A course without university credit is out. One case the owner
  decided: the for-credit sections of a university whose lectures run on a MOOC platform
  entered. Reading that case as a general rule waits for his word (`PENDIENTE.md`).
- **Seriousness.** A light course, a short course and a university without standing are
  failures of the search. Cost is not a requirement, and having to travel to sit an
  examination is not an impediment.
- **A fact is what a page prints.** Nothing is inferred, completed or translated from
  memory. Every line with a fact carries its citation key (the course line and the lines of
  one word or of a period carry none), and its text between quotes is the text of the page.
  An absence is not printed unless the source itself prints it.
- **The link leads to the item.** The URL of a key is the page of that course, program or
  book list, not a general page of the university. A copy that does not name the course's
  code or title is not that course's page.
- **Form.** No table with text in its cells. Lists only for real lists, one level. Titles are
  brief noun phrases without metadata; that reaches whatever works as a title inside a
  block. Tab labels of one or two words. The book is in English.
- **Unfinished subjects.** A subject with a single section is unfinished work to be
  finished, not a display decision. Whether a single university counts the same waits for
  the owner (`PENDIENTE.md`).
- **Names** come from the naming policy of the report family (`reports/README.md`, section
  4): one or two short words that say what the thing is. Do not ask what the policy answers.

## Open a branch

1. Obtain from the owner the alias, the title and the families of careers.
2. Programs chapter. Read the degree plans of the universities the owner admits, one plan
   per tab, each subject line with its citation. This is "what to study before where": it
   comes before any course search.
3. Subject list. Group the subject lines of those plans by common subject into chapters: a
   chapter is a thematic axis that gathers closely related courses, never one chapter per
   course title. Give the owner the list with, for each proposed subject, how many plans
   carry it. His approval is conditional: every later catalogue is compared with the list,
   he is told what falls outside it and which axes are missing, and the list is audited by
   an independent agent, cost said first, before it is taken as final.
4. Registry. Add to `params.yml` the programs chapter, each subject chapter
   (`part: Subjects`, its books, the three sections) and any new university. Chapter keys
   are unique across branches.
5. Master and cover. Write `_master/book.<alias>.en.qmd` with the keys the other masters
   carry and at least one registry chapter between the cover and `_book/references.qmd`;
   write the cover `index.book.<alias>.en.qmd` with `title: "# <title> {.unnumbered}"`; add
   the artifact to `manifest.json` (alias, master, profile `book`, output path), with those
   values validated as the `ngr` skill requires. Then run `Rscript scripts/setup/chapters.R`.
6. Queue. List the enrollment routes of each university in the project's queue and order
   them; a route is discarded with its reason, not a university.

## Add a university

The owner names a university and the branch or branches it serves. What the project knows
is read first and not researched again; the work ends in registry entries and blocks.

### What the project knows

- The university's entry in `params.book.universities`, if it has one.
- Its blocks, `_chapters/*.<Key>.md`, and its references, `bib/<Key>.bib`, read with `grep`.
- The project's queue of routes, today `dev/SoT/deep-research/QUEUE.md`, with the routes
  left out with a reason and the routes studied without enough verification.
- `ledgers/hosts.csv`: the hosts that refused (`refused`) or need a browser (`browser`).
- Each route's index, `evidence/<route>/index.tsv`: a URL in it is not requested again.

### Owner and agent

The owner gives the university and the branch or branches. The agent proposes, and says it
is a proposal: the key, prefix of the university's citation keys and name of its `.bib`; the
tab label, one or two words by the naming policy; its place in `params.book.universities`,
which is the place of its tab; the routes it found; and the chapter of each course.

### What to search

1. **Degree plans**, for the programs chapter, only if the university has a career of the
   families of the branch: what to study comes before where.
2. **Routes.** First the names under which a university offers single distance courses with
   credit: extension or continuing education school; non-degree, visiting or special
   student; open enrollment; online engineering programs for professionals; single modules
   or subjects; graduate professional development. Then the routes that ask for a first
   degree, then the full online degrees: the sections `Open`, `Graduate` and `Degrees`.
3. **Catalogues.** For each route: the listing, the page of each course, the schedule of the
   term, the syllabus site and the bookstore.
4. **Hosts.** How each host answers: to `curl`, only to a browser, or with a refusal. The
   first request to a host not yet tried is a probe with `curl`.

### What to look at

- **Of each route**, the conditions that decide whether a course can be taken and its credit
  used: admission, study from abroad, language, examinations and their supervision, caps
  for non-degree students, recognition or transfer of the credit, enrollment dates. They
  belong to the route and are not repeated per course: a sentence a page of the route says
  of all its courses goes once, in `Routes`, and a fact of one course in that course's block.
- **Of each course**, only what the source prints, each fact with the term it speaks of:
  delivery; term and section of the current offer; official page; prerequisites;
  examinations and laboratories; credits and level; duration; class hours and total
  workload when printed, telling class, laboratory and own work apart; credit destination
  when the course page prints it. Each fact is read in the passage that supports that
  course, route, term and condition: a page of one title can show another school or term.
- **Its syllabus**, in this order: the link of the course record; the syllabus site of the
  unit; the site of the department that teaches the course; the university bookstore for
  the books. A past term's syllabus is said as such. A course whose full syllabus is not
  public goes to `PENDING.md` with that reason and the sentence that says it.
- **Entry and exit**, by the rules of content. What does not enter goes to `PENDING.md`, or
  to the queue's routes left out with its reason; nothing is left out in silence.

### How to add

1. **Registry.** The university in `params.book.universities`: key, label and place.
2. **References.** `bib/<Key>.bib`, one entry per URL. A lot script continues the letters of
   its last key of the year (`readKeys` of `scripts/lot/copies.py`) and fails on a file
   without one: the references of the routes come first.
3. **Routes.** The blocks `_chapters/routes.<section>.<Key>.md`, by hand: under the name of
   each route in bold, its conditions as route conditions.
4. **Programs.** The programs block, if it has a degree plan of a family of the branch.
5. **Lots.** One lot per route and per branch, by "Add a lot".
6. **Sections.** A section a chapter lacks is added to `params.yml` before the render.
7. **Lists.** `Rscript scripts/setup/chapters.R`, from the root.

### What remains

Only the render and, with the owner's word, publication ("Render and publish").

## Add a lot

A lot is the catalogue of one route of one university for one branch, turned into candidate
blocks in a folder under the task's (here `dev/SoT/deep-research/<lot>/`) and checked first.

1. **Probe.** One request to the listing and one to a course page: what the page prints in a
   fixed place (code, title, credits, level, format, term and section, description,
   prerequisites, objectives, topics, books) and whether a URL exists per course.
2. **Scope.** `courses.tsv` in the lot folder, one row per course, tab separated: its
   chapter stems, separated by commas, and what identifies its page, in the columns that the
   docstring of its script gives. The assignment by title is the agent's and is recorded as
   such. Only the sections the page prints as distance sections enter; a course shown only
   on campus, cancelled or without credit goes to `PENDING.md`.
3. **Script, when the template is fixed.** One per catalogue, `scripts/lot/<catalogue>.py`,
   written after reading `code` and the language skill, on the model of the closest:
   `ucsd.py` (address from title and code), `berkeley.py` (address from a search for the
   code), `illinois.py` (a search service and one page per section), `jhu.py` (a CourseLeaf
   record per code), `uoc_plan.py` (a page a browser builds). It adds its own folder to the
   import path and takes from `copies.py` the requests (`fetch`, `browse`), the index, the
   text, the keys (`readKeys`, `nextSuffix`, `bibEntry`) and the outputs (`writeLot`), and
   from `block.py` the block of a course (`composeCourse`). It cites only the page of its
   course, or stops, or sends the course to `PENDING.md`; it copies only what the page
   prints in a fixed place, and what is missing goes to `PENDING.md`. A catalogue without a
   fixed template goes to a subagent, one small unit per agent, with no script file.
4. **Copies.** `evidence/<route>/`, outside Git and shared by the lots of the route: `raw/`
   as received, `text/` by `pandoc --sandbox -f html -t plain --wrap=none` after removing
   the `strong`, `b`, `em` and `i` tags, and `index.tsv`, one line per request (UTC date,
   URL, HTTP status or `browser`, final URL, file, bytes, SHA-256). `fetch` skips a URL the
   index holds; `browse` reads one only when the index lacks its browser copy. A final URL
   different from the one requested is another page and is not cited.
5. **Candidates.** `writeLot` writes them, named as their blocks, under `<lot>/_chapters/`,
   with `references.add.bib`, `PENDING.md` and `urls.tsv`; a run that adds no entry leaves
   `references.add.bib` as an earlier run wrote it. Forms are below.
6. **Check.** From the root, `python3 -I -B scripts/check/lot.py . <lot> evidence/<route>`, zero
   failures before the join, run by the session that joins: the count reported by whoever
   compiled the lot, script or agent, is not evidence. It flags `FORM` (a heading, table or `:::` line, or an indented
   bullet), `NO-KEY` (a bullet or quote line not ending in its key), a key defined other than
   once, `NO-COPY` (a key whose URL has no copy in the index), `QUOTE not in` (a quote missing
   from the copy of a key of its line) and `ELEMENT in no page` (an element of a course
   bullet none of its pages prints; the code may have one to four words).
7. **Join.** From the root, `python3 -I -B scripts/lot/join.py . <lot>`. A course is its
   code, ending at the last of its first four words that holds a digit, or else its whole
   title. A candidate without a block becomes the block. In `courses` a bullet replaces the
   bullet of the same course in the same group of its route (verified, or under
   `**Candidates**`) or joins that group, a new route first; a course the lot verified leaves
   the Candidates of its route when a code names it. In `syllabus` and `bibliography` the
   candidate replaces what the block holds for the same courses. Each entry of
   `references.add.bib` goes to `bib/<Key>.bib`. It stops before writing on a key or URL
   already there (a second run is refused), on two bullets of one course under one route,
   and on a course in the other group that the lot lists under Candidates or that only its
   title names; it leaves a candidate of another section, such as `routes`, with
   `not joined:`. Those are joined by hand; then `Rscript scripts/setup/chapters.R`.
8. **Book check.** From the root, `python3 -I -B scripts/check/lines.py . ledgers/lines.csv`: it
   requests nothing and compares every cited line of `_chapters/` with the saved copies of
   its pages, those of the route folders and those of the registry run. It writes one row
   for each quote, each head of a bullet without quotes and each of its other elements,
   with `TRUE`, `FALSE` or no verdict and its reason. A `FALSE` the lot brought is
   corrected in the block before the route closes. The text of a registry PDF that has a
   text layer is saved once beside the copies, `evidence/sources/<date>/text/<Key>.txt`,
   with `pdf2md convert --no-ocr --raw-text-out`.
9. **Registry.** `Rscript scripts/check/sources.R <project> evidence/sources/<date>` requests once
   each page the book cites, compares every quoted text of the book with its page and
   writes `ledgers/sources.csv` and `ledgers/quotes.csv`. It is the run that says whether
   a page changed; it is not needed to join a lot.
10. **Render**, by "Render and publish".
11. **Close.** The zip of `evidence/<route>/` and its SHA-256 in the task state; the script
    in `scripts/lot/`, since a later run asks that catalogue again; the note on the subject
    list (what the catalogue lacks or carries outside it, doubtful assignments). Tell the
    owner which courses allow an enrollment decision, what is pending and why, and the cost.

## Render and publish

- Render from the root with the `ngr` skill and its render reference. With `--dry-run`,
  `ngr render --manifest manifest.json --only <alias>` validates the manifest and the
  selection; without it, it renders an alias of `manifest.json`.
- Read the exit code before the pages: a render that fails keeps the previous HTML.
- Search the output of the render for `Citeproc` warnings: each names a citation that no
  bibliography of the master defines, or a page's `@` without its backslash.
- Look at the product: the tab of the university in each section, no unresolved citation,
  no table, no nested list, the sidebar.
- Publish only with the owner's word, by the deploy reference of the `ngr` skill. A render
  does not authorize publication.

## Requests

- One attempt per URL. A refusal is never worked around: a 401 or 403, an empty answer to a
  client that identifies itself as a program, a CAPTCHA or a login. No changed client
  identification, no proxy, no third-party copy.
- Plain `curl` with its factory identification, no cookies, accounts or forms, through
  `fetch`: two seconds of pause before each request, more for a host that needs it. A
  request that `curl` cannot complete stops the run.
- A page a browser builds, and a host that refused the download, are read through `browse`:
  headless Chrome with a profile thrown away after the read, no account or login, no solved
  challenge, no change of its identification. A host that refuses `curl` goes to
  `ledgers/hosts.csv`; one that also refuses the browser is not requested again.
- A key or token printed in a page is not used. No request carries the owner's name, e-mail
  or project.

## Forms

- **Course bullet**, under the name of the route in bold:
  `- <code> <title>, <credits>, <level>, <format>, <term> [@Key]`, each element as the source
  prints it, `[@Key1; @Key2]` when they come from different pages. A course whose distance
  delivery, enrollment by that route or credit destination the pages do not print goes
  under `**Candidates**`; credits the page does not print are a line of `PENDING.md`, not a
  reason for `**Candidates**`.
- **Syllabus block**, per course: the line `**<code> <title>**` and under it the facts the
  source prints, with no label. A single fact is a paragraph, `"<text>" [@Key]`, in this
  order: description, prerequisites, meetings, sections and laboratories, credit destination,
  workload, and the sentence by which the source keeps the full syllabus for registered
  students. List facts come after, each class under a line of one word (`Objectives`,
  `Examinations`, `Grading`, `Topics`), one item per line of the source: `- "<text>" [@Key]`.
- **Bibliography block**, per course: the course line and, for each class the source
  distinguishes, a line of one word (`Required`, `Mandatory`, `Recommended`, `Optional`,
  `Resources` or `Listed`, as the source says) and under it one item per book,
  `- "<line of the source: author, title, edition, publisher, ISBN>" [@Key]`.
- **Period**, once, in the course bullet of `Courses`; in a syllabus or bibliography block a
  period line precedes each group of facts only when the course has facts of more than one.
  `composeCourse` of `scripts/lot/block.py` owns these two forms: a lot script hands it each
  fact as class (`Topic` for a topic), period and cited text, in block order; it adds no key.
- **A page's `@`**, when it is text and not a citation, is written `\@`: the render reads `@`
  and a word as a citation (on 2026-12-27, "Citeproc: citation Bookstore-Purchasing not
  found"). `scripts/check/sources.R` drops a backslash before punctuation when it compares a quote
  with its page; `scripts/check/lot.py` compares the quote as written, and no lot script writes the
  backslash yet (`PENDIENTE.md`).
- **Route condition**: `- <condition in a few words>: "<quote>" [@Key]`.
- **Bibliography entry**: `@online{<Key><year><letters>, author, title, url, urldate}`, the
  title as the page gave it, one entry per URL, the letters continuing after the last key of
  `bib/<Key>.bib` (after `z` come `aa`, `ab`).
- **Pending line**: `- <code> <title> — <what is missing> — <reason> — <URL>`.

## What the checks prove

A green `scripts/check/lot.py` proves that each quoted text of the lot is in the copy of its page
and that each element of its course bullets is printed in one of their pages.
`scripts/check/lines.py` proves both for the whole book against the copies already saved, and a
clean registry proves that the pages still print what the book quotes. Three things get no
verdict: a cited line that neither quotes nor is a bullet; the words of a line outside
its quotes, such as the label before a quoted date; and a line whose page has no readable
copy (a host that refuses, a scanned PDF). A value the page prints beside its label is
written that way ("Units 4.0", "(4)" after the title). A value the page prints in a table
cell is written with the word of its column header ("6 ECTS", "CRN 60857") and comes out
`FALSE`, because a comparison of strings cannot tie a cell to its column: that class is
known and is not rewritten. None of the checks proves that the page is the right page for the course, that an
element a page prints belongs to that course and term, or that a PDF or a JavaScript page
says what the book says: those are read by the agent in the passage that supports that
course, that route and that term. An audit of links, of the registry script or of the hierarchy of a master is
done by an independent agent, read-only, without network, with its cost stated first.

## Cost and executors

- Before every delegation tell the owner the expected cost, the executor and the model, and
  wait. Measure the first unit of each step in the session transcript before scaling and tell
  him the measured cost; if a step passes twice the expected cost, stop and tell him why.
- A catalogue with a fixed template is done by script from a small context. A long
  single-context agent re-reads everything on every call.
- Nobody audits what it produced.
- When two sessions share the checkout, one writes the task state and the other makes
  targeted edits to it; each tells the other before it touches `bib/`, `_chapters/` or the
  index, and stages only its own paths.

## Boundaries

This skill does not write editorial prose (`writing`), render or publication rules (`ngr`),
code style (`code` and the language skill), transitions of existing scripts (`sot`), task
state (`continuity`) or Git (`git`); it composes with them. It does not select five key
books per course, feed Zotero or run oracle. It does not watch a branch for changed or new
courses: that operation is not built.
