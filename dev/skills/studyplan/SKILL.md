---
name: studyplan
description: "Build or extend one branch of a study-plan book rendered with NGR: the degree plans of a family of careers, the enrollment routes of each university, and one chapter per subject with the for-credit distance courses that teach it, their syllabus and their books, every fact quoted from a saved copy of the page that prints it. Use to open a branch (registry, master, cover), to turn the catalogue of one university into a checked lot, to join a lot into the book, and to run the source registry and the render. Do not use for non-credit courses, editorial prose, Git, or to choose the careers, subjects, universities, titles or names of a branch, which the owner validates."
---

# Study plan

Draft of 2026-12-26, written in `pipe2027` from the work that built its BIO and
CS branches. It is not in the catalogue and no session has run it. `PROCEDENCIA.md`
gives the source of each rule; `PENDIENTE.md` lists what the draft leaves out and
what waits for the owner.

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

In this skill the owner validates, per branch: its alias and its title; the
families of careers its programs chapter compares; the universities whose plans
and catalogues are read; the list of subject chapters; and every commit, push
and delegation. The agent proposes the rest and says so where it writes it: the
chapter a course goes to, the route a course is listed under, chapter and
university keys, the scope of a lot.

## The book

One project holds every branch. A branch is one book: a master in `_master/`,
its cover, and an alias in `manifest.json` that `ngr render` selects. The same
chapters can belong to several books.

A fact lives once, under one of three keys:

- **Programs**, what to study: one chapter per family of careers, a section per
  career family and a tab per university, with the subjects of each degree plan.
- **Routes**, how one enters: one chapter for all branches, sections `Open`,
  `Graduate` and `Degrees`, a tab per university, and under the name of each
  route only the conditions that decide whether the course can be taken and the
  credit used.
- **Subjects**, one chapter per subject, with the sections `Courses`, `Syllabus`
  and `Bibliography`, a tab per university in each.

The unit of content is the **block**, `_chapters/<chapter>.<section>.<University>.md`:
what one university contributes to one section, with no heading, no tab label
and no `:::` line. `params.yml` is the registry: `params.book.universities`
(key and tab label; the key is the prefix of that university's citation keys
and the name of `bib/<University>.bib`) and `params.book.chapters` (key, title,
optional `part`, the books that carry it, and its sections with key and title).
`scripts/setup/book.R` prints each chapter from its blocks during the render,
sections and tabs in the order of the registry; `scripts/setup/chapters.R`
writes the callers of `_book/` and the chapter and bibliography lists of every
book master from the registry. A block of a chapter, section or university the
registry does not list stops the render with the file name.

New content therefore enters as blocks and registry entries. The callers and
the lists of the masters are never edited by hand.

## Rules of content

- **Credit.** Only distance courses that give university credit toward a degree
  or an official certification. A course without university credit is out.
  One case the owner decided: the for-credit sections of a university whose
  lectures run on a MOOC platform entered. Reading that case as a general rule
  waits for his word (`PENDIENTE.md`).
- **Seriousness.** A light course, a short course and a university without
  standing are failures of the search. Cost is not a requirement, and having to
  travel to sit an examination is not an impediment.
- **A fact is what a page prints.** Nothing is inferred, completed or
  translated from memory. Every line of a block carries its citation key and
  its text between quotes is the text of the page. An absence is not printed
  unless the source itself prints it.
- **The link leads to the item.** The URL of a key is the page of that course,
  program or book list, not a general page of the university. A copy that does
  not name the course's code or title is not that course's page.
- **Form.** No table with text in its cells. Lists only for real lists, one
  level. Titles are brief noun phrases without metadata; that reaches whatever
  works as a title inside a block. Tab labels of one or two words. The book is
  in English.
- **Unfinished subjects.** A subject with a single section is unfinished work
  to be finished, not a display decision. Whether a single university counts
  the same waits for the owner (`PENDIENTE.md`).
- **Names** come from the naming policy of the report family
  (`reports/README.md`, section 4): one or two short words that say what the
  thing is. Do not ask the owner what the policy answers.

## Open a branch

1. Obtain from the owner the alias, the title and the families of careers.
2. Programs chapter. Read the degree plans of the universities the owner
   admits, one plan per tab, each subject line with its citation. This is
   "what to study before where": it comes before any course search.
3. Subject list. Group the subject lines of those plans by common subject into
   chapters: a chapter is a thematic axis that gathers closely related courses,
   never one chapter per course title. Give the owner the list with, for each
   proposed subject, how many plans carry it. His approval is conditional:
   every later catalogue is compared with the list, he is told what falls
   outside it and which axes are missing, and the list is audited by an
   independent agent, cost said first, before it is taken as final.
4. Registry. Add to `params.yml` the programs chapter, each subject chapter
   (`part: Subjects`, its books, the three sections) and any new university.
   Chapter keys are unique across branches.
5. Master and cover. Write `_master/book.<alias>.en.qmd` with the keys the
   other masters carry and at least one registry chapter between the cover and
   `_book/references.qmd`; write the cover `index.book.<alias>.en.qmd` with
   `title: "# <title> {.unnumbered}"`; add the artifact to `manifest.json`
   (alias, master, profile `book`, output path), with those values validated as
   the `ngr` skill requires. Then run `Rscript scripts/setup/chapters.R`.
6. Queue. List the enrollment routes of each university (open to non-degree
   students, open to graduates, full degrees) and order them; a route is
   discarded with its reason, not a university.

## Add a lot

A lot is the catalogue of one route of one university, turned into candidate
blocks in its own folder and checked before it touches the book.

1. **Probe.** One request to the listing of the catalogue and one to a course
   page. Learn what the page prints in a fixed place: code, title, credits,
   level, format, term and section, description, prerequisites, objectives,
   topics, books. Learn whether a URL exists per course.
2. **Scope.** Write `courses.tsv` in the lot folder, one row per course: its
   chapter, or chapters separated by commas, and what identifies its page
   (code, slug or URL). The assignment by title is the agent's and is recorded
   as such. Only the
   sections the page prints as distance sections enter; a course shown only on
   campus, cancelled or without credit goes to `PENDING.md`.
3. **Script, when the template is fixed.** One script per catalogue requests
   each course page once, saves the copy and writes the candidates. It never
   cites a page that is not the page of its course: it stops, or it sends that
   course to `PENDING.md`. It runs with `python3 -I -B`, as every script that
   reads downloaded pages. It copies only what the page
   prints in a fixed place; what is missing goes to `PENDING.md`, and what it
   cannot classify to `notes.tsv`. A subagent is for a catalogue without a
   fixed template, one small unit per agent.
4. **Copies.** `evidence/<route>/`, outside Git: `raw/` as received, `text/`
   by `pandoc --sandbox -f html -t plain --wrap=none` after removing the
   `strong`, `b`, `em` and `i` tags, and `index.tsv` with one line per request
   (UTC date, URL, HTTP status, final URL, file, bytes, SHA-256). A URL in the
   index is not requested again. A final URL different from the one requested
   is another page and is not cited.
5. **Candidates**, named as their blocks under `<lot>/_chapters/`, plus
   `references.add.bib`, `PENDING.md` and `urls.tsv`. Forms are below.
6. **Check.** `python3 -I -B checks/lot.py . <lot> evidence/<route>`: block
   form, one definition per key, every quote in the copy of each key of its
   line, every element of a course bullet in the copy of one of its keys.
7. **Join.** `python3 -B scripts/lot/join.py . <lot>`, then
   `Rscript scripts/setup/chapters.R`. Today `join.py` serves new blocks and
   blocks whose course codes have two words: it identifies a course by the
   first two words of its bullet and, with courses that have no code, replaces
   the bullet of another course without notice. A new course bullet in a block
   that exists, and a route condition the pages print, are joined by hand.
8. **Registry.** `Rscript checks/sources.R <project> evidence/sources/<date>`
   requests once each page a new key cites and compares every quoted text of
   the book with its page; it writes `ledgers/sources.csv` and
   `ledgers/quotes.csv`.
9. **Render.** `ngr render --manifest manifest.json --only <aliases>`, after
   reading the `ngr` skill and its render reference. Then look at the product:
   the tab of the university in each section, no unresolved citation, no table,
   no nested list.
10. **Close.** A zip of `evidence/<route>/` with its SHA-256 in the task state;
    the catalogue's script in `scripts/lot/`, because a later run asks that
    catalogue again; the note on the subject list
    (what the catalogue lacks, what it carries outside the list, doubtful
    assignments). Tell the owner which courses already allow an enrollment
    decision, what stayed pending and why, and the measured cost.

## Requests

- One attempt per URL. A refusal is never worked around: a 401 or 403, an empty
  answer to a client that identifies itself as a program, a CAPTCHA or a login.
  No changed client identification, no proxy, no third-party copy. A refused
  host goes to `ledgers/hosts.csv` and is not requested again.
- Plain `curl` with its factory identification, no cookies, accounts or forms;
  a pause between requests to one host, longer after a request that did not
  complete. A request that `curl` cannot complete is recorded and the run
  stops.
- A public page built with JavaScript is read with a browser only with the
  owner's word, and its host is recorded as such. A key or token printed in a
  page is not used.
- No request carries the owner's name, e-mail or project.

## Forms

- **Course bullet**, under the name of the route in bold:
  `- <code> <title>, <credits>, <level>, <format>, <term> [@Key]`, each element
  as the source prints it. A course whose distance delivery, enrollment by that
  route or credit destination the pages do not print goes under
  `**Candidates**`. Credits the page does not print are a line of
  `PENDING.md`, not a reason for `**Candidates**`.
- **Syllabus block**, per course: the line `**<code> <title>**` and under it
  the facts the source prints, with no label and no period. A single fact is a
  paragraph, `"<text of the source>" [@Key]`, in this order: description,
  prerequisites, meetings, sections and laboratories, credit destination,
  workload, and the sentence with which the source says the full syllabus is
  for registered students. The facts that are a list come after, each class
  under a line of one word (`Objectives`, `Examinations`, `Grading`,
  `Topics`), one item per line of the source: `- "<text>" [@Key]`. The period
  is printed once, in the course bullet of `Courses`; a line with the period
  goes before a group of facts only when the course has facts of more than
  one.
- **Bibliography block**, per course: the course line and, for each class the
  source distinguishes, a line of one word (`Required`, `Recommended`,
  `Optional` or `Listed`, as the source says) and under it one item per book,
  `- "<line of the source: author, title, edition, publisher, ISBN>" [@Key]`.
  No period.
- `composeCourse` of `scripts/lot/block.py` owns these two forms: a lot script
  hands it each fact as class, period and text with its citation.
- **Route condition**: `- <condition in a few words>: "<quote>" [@Key]`.
- **Bibliography entry**: `@online{<University><year><letters>, author, title,
  url, urldate}`, the title as the page gave it, one entry per URL, the letters
  continuing after the last key of `bib/<University>.bib`.
- **Pending line**: `- <code> <title> — <what is missing> — <reason> — <URL>`.

## What the checks prove

A green `checks/lot.py` and a clean registry prove that each quoted text is in
the copy of its page. They do not prove that the page is the right page for the
course, that codes, credits and terms outside quotes are right, or that a PDF
or a JavaScript page says what the book says: those are read by the agent in
the passage that supports that course, that route and that term. An audit of
links, of the registry script or of the hierarchy of a master is done by an
independent agent, read-only, without network, with its cost stated first.

## Cost and executors

- Say the expected cost, the executor and the model to the owner before every
  delegation, and wait. Measure the first unit of each step in the session
  transcript before scaling, and tell him the measured cost. If a step passes
  twice the expected cost, stop and tell him why.
- A catalogue with a fixed template is done by script from a small context.
  A long single-context agent re-reads everything on every call.
- Nobody audits what it produced.
- When two sessions share the checkout, one writes the task state and the other
  makes targeted edits to it; each tells the other before it touches `bib/`,
  `_chapters/` or the index, and stages only its own paths.

## Boundaries

This skill does not write editorial prose (`writing`), render rules (`ngr`),
code style (`code` and the language skill), transitions of existing scripts
(`sot`), task state (`continuity`) or Git (`git`); it composes with them. It
does not select five key books per course, feed Zotero or run oracle. It does
not watch a branch for changed or new courses: that operation is not built.
