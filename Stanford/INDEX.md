# Stanford University — MS programme curricula (Biomedical Data Science / Bioengineering / Computer Science)

**Academic year captured: 2025-2026.**
All Bulletin data comes from the Coursedog catalog `Ze5qRZHporR2eZjYDfDM`, whose programme records
carry `effectiveStartDate = 2025-08-01`. All ExploreCourses data is `academicYear=20252026`.
**Retrieved: 2026-07-21.** Every URL in this file was checked and returned HTTP 200 on that date.

---

## 0. Read this first — two things that are not what you would expect

### 0.1 "Biomedical Informatics" no longer exists under that name

Stanford renamed the degree. For 2025-2026 the programme is the
**MS in Biomedical Data Science (`BMDS-MS`)**, administered by the **Department of Biomedical Data
Science (DBDS)** in the School of Medicine.

| | Old record | Current record |
|---|---|---|
| Programme code | `BIOM-MS` | `BMDS-MS` |
| Name | Biomedical Informatics (MS) | Biomedical Data Science (MS) |
| Department code | `BIOMEDINFO` | `BIODATSCI` |
| Effective date | 2024-08-01 | 2025-08-01 |
| CIP code | 51.2706 | 51.2706 (unchanged) |

The subject code for courses changed in step: **`BIOMEDIN` → `BMDS`**. Querying ExploreCourses for
`BIOMEDIN` in `academicYear=20252026` returns **zero** courses; `BMDS` returns 66. Both programme
records are still served by the Bulletin, so both are captured here — but `BMDS-MS` is the live one.
Note some Bulletin requirement lists still contain a few stale `BIOMEDIN…` course references
(e.g. `BIOMEDIN220`, `BIOMEDIN273B`) alongside their renamed `BMDS…` equivalents.

### 0.2 There are no "programas analíticos" in the Argentine sense

US universities publish *degree requirements* + *course catalogue descriptions*, not per-course
analytical programmes. What is genuinely **not public** is listed in section 5.

---

## 1. What each programme requires (summary — all verified against the Bulletin record)

### 1.1 Biomedical Data Science (MS) — `BMDS-MS`, School of Medicine, dept. `BIODATSCI`

**45 units** minimum (programme and university). GPA 3.0 overall; ≥24 units letter-graded;
≥23 units at the 200 level or above. Delivered in three modes:

| Mode | Description | Research |
|---|---|---|
| **Academic** | Full-time, ~2 years, ≥50% of time on research | **Required** — written research paper approved by two faculty, incl. the Research Advisor |
| **Professional / Honors Cooperative (HCP)** | Part-time, working professionals, largely online, up to 5 years | Optional |
| **Coterminal** | Stanford undergraduates; same rules as Professional minus the employment requirement | Optional |

Structure (Academic + Coterminal):

- **Core, 12 units** (9 for HCP), all letter-graded — `BMDS 202`, `BMDS 212`, `BMDS 214`, `BMDS 215`.
  HCP is excused from `BMDS 212` (on-campus project class).
- **Computer Science / Statistics / Mathematics / Engineering, 18 units** — required within it:
  `CS 161`, `STATS 200`, and (`STATS 315A` **or** `CS 229`), plus a long approved elective list.
  ≤8 units pass/fail, ≤9 units below the 200 level. `CS 106A`/`CS 106B` do not count here.
- **Social and Ethical Issues, 4 units** — choose from an approved list.
- **Unrestricted electives** — whatever is needed to reach 45 units.
- **Academic MS research requirement** (Academic track only).

There are **no formal subplans/tracks**; depth comes from the elective plan approved by the advisor.

### 1.2 Bioengineering (MS) — `BIOE-MS`, School of Engineering, dept. `BIOENGR`

**45 units** minimum. **No thesis requirement.** All units letter-graded where offered; overall
GPA 3.0. Nominally completable in ~1 year (the Bulletin record says 2 years nominal length).
Joint School of Engineering / School of Medicine department.

The 45 units decompose exactly:

| Component | Units | Rule |
|---|---|---|
| Lab courses | ≥4 | at least 2 courses from the approved lab list |
| Quantitative courses | ≥6 | at least 2 courses |
| Biology or technical electives | ≥18 | at least 3 courses |
| Core seminars | 2 | `BIOE 393` **and** `MED 255` (both required) |
| Additional BioE courses 200+ | ≥9 | — |
| Unrestricted electives | 6 | — |
| **Total** | **45** | |

Students must file an advisor-approved **Program Proposal** in the first month of the first quarter.
Focus areas (biomedical computation, regenerative medicine/tissue engineering, molecular and cell
bioengineering, biomedical imaging, biomedical devices) are **advisory, not formal subplans** — they
are described on the department page, not encoded as Bulletin requirements.

### 1.3 Computer Science (MS) — `CS-MS`, School of Engineering, dept. `COMPUTSCI`

**45 units** minimum, of which **≥36 letter-graded**, GPA ≥3.0. Terminal professional degree
(does not lead to the PhD). 3 years / 9 non-summer quarters to complete. All courses numbered ≥100.
Units cannot be transferred from another institution.

| Component | Rule |
|---|---|
| **Foundations** | 5 areas — `CS 103`; probability (`CS 109`/`CME 106`/`EE 178`/`MS&E 220`/`STATS 116`); `CS 161`; `CS 107` or `CS 107E`; `CS 111`. Waivable on evidence of equivalent prior work. **Max 10 units may count.** |
| **Significant Software Implementation** | ≥1 course from a designated list |
| **Breadth** | 3 courses, each from a **different** area, ≥3 units each, letter grade: **A** Formal Foundations · **B** Learning and Modeling · **C** Systems · **D** People and Society |
| **Depth (specialization)** | **21 units** in one of nine specializations, letter grade, ≥3 units per course, ≤6 units of `CS 399` |
| **Electives** | technical, numbered >100, advisor-approved; ≤1 non-technical |

**The nine specializations** (each is a separate `…Subplan` requisite in the Bulletin record, each
structured as sections A/B/C… summing to ≥21 units):

1. Artificial Intelligence
2. Computational Biology
3. Computer and Network Security
4. Human-Computer Interaction
5. Information Management and Analytics
6. Software Theory
7. Systems
8. Theoretical Computer Science
9. Visual Computing

**Optional add-on:** *MS with Distinction in Research* — half-time research over three quarters,
≥3 further units of `CS 399`, and an approved research report. **Joint degrees:** MS/MBA with the
GSB, and JD/MS with the Law School (both documented in the requirements file).

The concrete artefact each student files is a **program sheet**, approved via **GIN**
(`gin.stanford.edu`) — see section 5.

---

## 2. File-by-file inventory

### 2.1 `biomedical-informatics/`

| File | What it is | Source |
|---|---|---|
| `BMDS-MS_degree-requirements.md` | **Primary.** Full 2025-26 degree requirements, every rule and course list resolved to real course codes + titles + units, plus programme overview, learning outcomes, advising expectations, credit policies. | https://bulletin.stanford.edu/programs/BMDS-MS |
| `BMDS-MS_bulletin-record.raw.json` | Unmodified Bulletin/Coursedog programme record behind the above. | `https://app.coursedog.com/api/v1/cm/stanford/programs/BMDS-MS-2025-08-01?catalogId=Ze5qRZHporR2eZjYDfDM` |
| `BMDS-MS_course-catalogue.md` / `.csv` | **375 courses** — every course named anywhere in the BMDS-MS requirement rules, with official description, units, grading, career, and parsed prerequisites. | Coursedog courses API (see §3) |
| `BMDS_explorecourses_2025-2026.md` / `.csv` | All **66** `BMDS` courses, with **which quarters they run in 2025-26 and who teaches them** (47 of 66 were scheduled). | `https://explorecourses.stanford.edu/search?view=xml-20200810&q=BMDS&academicYear=20252026` |
| `DBDS-dept_current-students-curriculum.md` | Department's own curriculum/elective/handbook page. Contains the full CS/Stats/Math/Eng elective list and unit rules. **Caveat: part of the curriculum text on this page applies to students admitted before 1 July 2018.** | https://dbds.stanford.edu/for-current-students/ |
| `BIOM-MS_degree-requirements_2024-25-legacy.md` | **Superseded** `BIOM-MS` "Biomedical Informatics (MS)" record (effective 2024-08-01). Kept to document the rename. | https://bulletin.stanford.edu/programs/BIOM-MS |
| `BIOM-MS_bulletin-record_2024-25-legacy.raw.json` | Raw JSON of the superseded record. | `https://app.coursedog.com/api/v1/cm/stanford/programs/BIOM-MS-2024-08-01?catalogId=Ze5qRZHporR2eZjYDfDM` |

### 2.2 `bioengineering/`

| File | What it is | Source |
|---|---|---|
| `BIOE-MS_degree-requirements.md` | **Primary.** Full 2025-26 degree requirements with all six unit categories and their complete approved-course lists. | https://bulletin.stanford.edu/programs/BIOE-MS |
| `BIOE-MS_bulletin-record.raw.json` | Unmodified Bulletin/Coursedog programme record. | `https://app.coursedog.com/api/v1/cm/stanford/programs/BIOE-MS-2025-08-01?catalogId=Ze5qRZHporR2eZjYDfDM` |
| `BIOE-MS_course-catalogue.md` / `.csv` | **255 courses** named in the BIOE-MS requirement rules, with official descriptions. | Coursedog courses API |
| `BIOE_explorecourses_2025-2026.md` / `.csv` | All **107** `BIOE` courses with 2025-26 terms and instructors (87 scheduled). | `https://explorecourses.stanford.edu/search?view=xml-20200810&q=BIOE&academicYear=20252026` |
| `BIOE-dept_MS-program-page.md` | Department page — states the informal focus areas and "no thesis requirement". | https://bioengineering.stanford.edu/academics-admission/graduate-programs/masters-program |

### 2.3 `computer-science/`

| File | What it is | Source |
|---|---|---|
| `CS-MS_degree-requirements.md` | **Primary.** Foundations, Significant Software Implementation, Breadth areas A-D, Teaching/Research requirements, joint degrees, **and all nine specialization subplans with their full A/B/C course lists**. | https://bulletin.stanford.edu/programs/CS-MS |
| `CS-MS_bulletin-record.raw.json` | Unmodified Bulletin/Coursedog programme record. | `https://app.coursedog.com/api/v1/cm/stanford/programs/CS-MS-2025-08-01?catalogId=Ze5qRZHporR2eZjYDfDM` |
| `CS-MS_course-catalogue.md` / `.csv` | **323 courses** named in the CS-MS requirement rules (incl. all breadth and all nine subplans), with official descriptions. | Coursedog courses API |
| `CS_explorecourses_2025-2026.md` / `.csv` | All **365** `CS` courses with 2025-26 terms and instructors (217 scheduled). | `https://explorecourses.stanford.edu/search?view=xml-20200810&q=CS&academicYear=20252026` |
| `CS-dept_MS-requirements-pages.md` | Department's own statement of the MS rules — five pages concatenated: degree requirements, overall requirements, foundations, breadth, depth. The **Depth** page is where the "21 units" figure and the canonical list of nine specializations are stated. | https://www.cs.stanford.edu/masters-degree-requirements · https://www.cs.stanford.edu/ms-requirements-overall · https://www.cs.stanford.edu/ms-requirements-foundations · https://www.cs.stanford.edu/ms-requirements-breadth · https://www.cs.stanford.edu/ms-requirements-depth |
| `program-sheets-archived/` | **10 PDFs.** The per-specialization program sheets — the actual form a student fills in. **These are the archived 2022-23 set (plus 2021-22 AI, which has no 22-23 counterpart) — they are NOT the current year.** `psguide2223.pdf` is the "Guide to the MSCS Program Sheet" and explains how the sheet maps to the requirements. | https://www.cs.stanford.edu/masters-specializations/ms-program-sheets |

`program-sheets-archived/` contents: `psguide2223.pdf`, `MSCS-2023-CNS.pdf`,
`MSCS-2023-CompBio.pdf`, `MSCS-2023-HCI.pdf`, `MSCS-2023-IMA.pdf`, `MSCS-2023-RWC.pdf`,
`MSCS-2023-Software.pdf`, `MSCS-2023-Systems.pdf`, `MSCS-2023-Theory.pdf`, `MSCS-2022-AI.pdf`.
(`RWC` = Real-World Computing, a specialization name used in those years; the current nine-item list
uses *Visual Computing*.)

### 2.4 `syllabi/`

Twelve public course websites, saved as markdown with the source URL in each file. These are the
public front pages/outlines — assignments, lecture video and graded material sit on Canvas and are
not public.

| File | Course | Why it is here |
|---|---|---|
| `CS103_…`, `CS107_…`, `CS111_…`, `CS161_…` | CS 103, 107, 111, 161 | the four CS MS **Foundations** courses with public sites |
| `CS221_…` | CS 221 | required core of the **AI specialization** |
| `CS229_…`, `CS224N_…`, `CS231N_…` | CS 229, 224N, 231N | Breadth Area B / AI specialization mainstays |
| `CS273A_CS173A_…` | CS 273A / CS 173A | **required** course of the CS **Computational Biology** specialization |
| `CS279_…` | CS 279 / BIOE 279 | shared CS / BioE / biomedical computational-biology course |
| `BIODS220_BIOMEDIN220_…` | BIODS 220 / BIOMEDIN 220 | AI in Healthcare — BMDS elective |
| `BIOE220_…` | BIOE 220 / RAD 220 | BioE technical elective (course outline page) |

---

## 3. How the data was obtained (so it can be refreshed)

`bulletin.stanford.edu` is a Coursedog-hosted Nuxt SPA. Its server-rendered HTML lists required
courses only as **numeric ids**; the browser resolves them client-side. The two APIs behind it are
public but require browser-like headers (`Referer`/`Origin: https://bulletin.stanford.edu` plus a
normal `User-Agent`), otherwise they answer `{"error":"Unauthenticated"}`:

- **Programmes** — `https://app.coursedog.com/api/v1/cm/stanford/programs/{CODE}-{EFFECTIVE_DATE}?catalogId=Ze5qRZHporR2eZjYDfDM`
  Requirements live in `requisites.requisitesSimple[].rules[]`.
- **Courses** — `https://app.coursedog.com/api/v1/cm/stanford/courses/search/$filters?catalogId=Ze5qRZHporR2eZjYDfDM&skip=0&limit=50000&effectiveDatesRange=2025-08-01,2025-08-01`
  26,806 course records (~110 MB). The join key is **`courseGroupId`**, which is exactly the numeric
  id used inside the programme requirement rules. A few rules still reference the older
  **`deprecatedCourseGroupId`** (alphanumeric, e.g. `T9OxtxfEgriM00bTMeP2` = `CS 244C`), so both keys
  must be indexed or a handful of courses will fail to resolve.
- **Field labels** — `https://app.coursedog.com/api/v1/stanford/general/programTemplate/questions`
  maps the opaque `customFields` keys (e.g. `A3i6E` → "Program Overview").

**ExploreCourses** has a genuinely public XML API needing no headers:
`https://explorecourses.stanford.edu/search?view=xml-20200810&q={SUBJECT}&academicYear=20252026`
(the subject/department list is at `https://explorecourses.stanford.edu/?view=xml-20200810`).
It carries what Coursedog does not: **term-by-term scheduling and instructor names.**

---

## 4. Verified vs inferred

**Verified** (read directly out of an official Stanford source, all HTTP 200):

- every unit count, requirement rule and course list in the three `*_degree-requirements.md` files;
- every course code, title, units, grading and description in the `*_course-catalogue.*` files;
- terms and instructors in the `*_explorecourses_2025-2026.*` files;
- the nine CS specializations and the 21-unit Depth figure (Bulletin subplans **and** the CS
  department Depth page agree);
- the `BIOM-MS` → `BMDS-MS` / `BIOMEDIN` → `BMDS` rename (both programme records fetched; the
  ExploreCourses subject query for `BIOMEDIN` in 2025-26 returns zero courses);
- BioE's "no thesis requirement" (department page **and** Bulletin programme overview agree).

**Inferred / interpreted — treat with care:**

- **Prerequisites** in the catalogue CSV/MD are *parsed with a regular expression* out of the free-text
  description. The unmodified description is always reproduced alongside; trust that over the parsed
  field. Some descriptions merge "Recommended:" into the preceding sentence without punctuation.
- The BioE unit table sums to exactly 45; the Bulletin states the per-category minima but does not
  itself present the arithmetic.
- "Focus areas" in Bioengineering are described on the department website as examples, not as
  Bulletin-encoded subplans — calling them "tracks" would overstate them.
- Course counts per programme (375 / 255 / 323) are counts of **distinct courses named in that
  programme's requirement rules**. They are not "courses a student takes", and the same course
  appears in several categories.
- `RWC` (Real-World Computing) in the archived program sheets does not appear in the current
  nine-specialization list; the mapping between the archived sheets and today's specializations is
  not one-to-one.

---

## 5. What is genuinely NOT public

- **Per-course syllabi.** Most live on **Canvas** (`canvas.stanford.edu`) behind SUNet ID. The class
  sites captured in `syllabi/` are the public shell; grading breakdowns, problem sets, lecture notes
  and recordings are gated. Several courses have no public site at all — `web.stanford.edu/class/bioe214`,
  `.../bioe300b`, `.../bioe301p` and `.../cs155` resolve to directory listings whose only contents are
  a `restricted/` folder. The DBDS page itself notes its core-course websites "may need SUNet ID to view".
- **Current-year CS MS program sheets.** The department moved them into **GIN** (`gin.stanford.edu`),
  which requires authentication. Only the archived 2021-22 / 2022-23 PDFs remain publicly downloadable —
  the page hosting them is literally titled "Archived MS Program Sheets", and its "earlier program
  sheets" link (`https://bulletin.stanford.edu/ms-cs-program-sheet-archive`) is **dead (404)**.
- **DBDS Student Handbook.** Linked from the department page but served through an Adobe Acrobat
  cloud viewer (`https://acrobat.adobe.com/id/urn:aaid:sc:US:82bdcce0-ac3e-4fde-bffc-301b24cafdb4`),
  which returns an HTML viewer rather than a fetchable PDF. Not downloaded.
- **Bioengineering MS handbook.** No public MS-specific handbook PDF was found; the department page
  defers to the Stanford Bulletin for degree and course requirements.
- **The Bulletin's own "Depth in Discipline" requisite for CS-MS**, and the "Teaching / Research or
  Project / Language / Subplan" requisites for BIOE-MS and BMDS-MS, exist in the record but carry
  `showInCatalog: false` and no rules — they are not published, and are therefore omitted from the
  rendered markdown. Their substance appears instead in the narrative sections.
